"""Owned, loopback-only Ollama runtime for the manually selected dual-GPU mode."""
from __future__ import annotations

import asyncio
import json
import math
import os
import socket
import subprocess
import threading
import time
from pathlib import Path

import httpx
import psutil

from .config import CompanionConfig
from .dual_profiles import DualProfile, EXTRA_DUAL_PROFILES, registered_model
from .model_policy import GpuSnapshot, detect_game_processes, probe_nvidia_gpus


class _AdoptedProcess:
    """Minimal Popen interface for an identity-checked server from a prior UI."""

    def __init__(self, process: psutil.Process) -> None:
        self.process = process
        self.pid = process.pid

    def poll(self):
        return None if self.process.is_running() else 1


class DualGpuRuntime:
    GUARD_INTERVAL_SECONDS = 20.0
    EXTRA_LIMITS_MIB = (16 * 1024, 7168)
    # Measured on the configured 16 GB + 8 GB cards. The old 86/14 split
    # crowded out Windows/compute buffers on the primary card at 32K context.
    TENSOR_SPLIT = "75,25"
    BATCH_TOKENS = 128
    # One MTP token keeps the draft context within the 5.5 GiB secondary cap.
    # Do not inherit Ollama's changing default (currently four draft tokens).
    DRAFT_TOKENS = 1

    def __init__(self, config: CompanionConfig, runtime_dir: Path | None) -> None:
        self.config = config
        self.runtime_dir = runtime_dir
        self.profile_id = "standard"
        self._active_tag: str | None = None
        self._baseline: tuple[int, int] | None = None
        self.process: subprocess.Popen | _AdoptedProcess | None = None
        self._lock = threading.RLock()
        self.last_error = ""
        self.last_warning = ""
        self._last_guard_at = float("-inf")
        self.marker = runtime_dir / "dual_ollama_process.json" if runtime_dir else None
        self.log_path = runtime_dir / "dual-ollama.log" if runtime_dir else None
        self._recover()

    @property
    def owned(self) -> bool:
        with self._lock:
            return self.process is not None and self.process.poll() is None

    @property
    def url(self) -> str:
        # Never accept an arbitrary executable, host or port from the mobile API.
        return "http://127.0.0.1:11436"

    @property
    def limits_mib(self) -> tuple[int, int]:
        return self.EXTRA_LIMITS_MIB if self.extra_profile else (16 * 1024, 5632)

    @property
    def extra_profile(self) -> DualProfile | None:
        return EXTRA_DUAL_PROFILES.get(self.profile_id)

    @property
    def model(self) -> str:
        return self.profile_model(self.extra_profile) if self.extra_profile else self.config.dual_model

    def profile_model(self, profile: DualProfile) -> str:
        # A local installation must not change the tag under a running server.
        if self.profile_id == profile.id and self._active_tag:
            return self._active_tag
        registration = registered_model(self.runtime_dir, profile)
        return registration[1] if registration else profile.model

    @property
    def tensor_split(self) -> str:
        return self.extra_profile.split if self.extra_profile else self.TENSOR_SPLIT

    @property
    def batch_tokens(self) -> int:
        return self.extra_profile.batch if self.extra_profile else self.BATCH_TOKENS

    @property
    def draft_tokens(self) -> int:
        return self.extra_profile.draft if self.extra_profile else self.DRAFT_TOKENS

    def extra_installed(self, profile: DualProfile) -> bool:
        return registered_model(self.runtime_dir, profile) is not None

    def capacity_error(self, snapshot: GpuSnapshot, profile: DualProfile | None = None) -> str:
        """Preview an optional profile without changing the running one."""
        profile = profile or self.extra_profile
        if not profile:
            return ""
        try:
            devices = self.devices(snapshot)
        except RuntimeError as exc:
            return str(exc)
        ai, gaming = profile.required_mib()
        if self.profile_model(profile) == profile.vision_model:
            ai += profile.projector_mib  # CUDA0: projector plus image compute buffer.
        for device, limit, required in zip(devices, self.EXTRA_LIMITS_MIB, (ai, gaming)):
            free = max(0, min(device.free_vram_mib, limit - device.effective_used_vram_mib))
            if free < required:
                return (f"VRAM insuficiente en GPU {device.index}: faltan "
                        f"{math.ceil(required - free)} MiB ({free} MiB disponibles "
                        f"de {math.ceil(required)} necesarios).")
        return ""

    def devices(self, snapshot: GpuSnapshot):
        if not snapshot.available:
            raise RuntimeError("No puedo comprobar la VRAM de ambas GPU.")
        ai = snapshot.for_uuid(self.config.ai_gpu_uuid)
        gaming = snapshot.for_uuid(self.config.gaming_gpu_uuid)
        if not ai.available or not gaming.available or len(ai.devices) != 1 or len(gaming.devices) != 1:
            raise RuntimeError("No encuentro las dos GPU configuradas.")
        if ai.devices[0].uuid.casefold() == gaming.devices[0].uuid.casefold():
            raise RuntimeError("El modo Dual necesita dos GPU distintas.")
        return ai.devices[0], gaming.devices[0]

    def budget_error(self, snapshot: GpuSnapshot) -> str:
        try:
            devices = self.devices(snapshot)
        except RuntimeError as exc:
            return str(exc)
        for device, limit in zip(devices, self.limits_mib):
            # Count ALL dedicated memory on the card, including Windows/other apps.
            # This is deliberately stricter than counting only Arfoxia's allocation.
            if device.effective_used_vram_mib > min(limit, device.total_vram_mib):
                return (f"Límite de VRAM excedido en GPU {device.index}: "
                        f"{device.effective_used_vram_mib}/{limit} MiB; libera el modo Dual manualmente.")
            if device.free_vram_mib < 128:
                return f"Sin margen de VRAM en GPU {device.index}; libera el modo Dual manualmente."
        return ""

    def environment(self, snapshot: GpuSnapshot) -> dict[str, str]:
        ai, gaming = self.devices(snapshot)
        environment = {
            key: value for key, value in os.environ.items()
            if not key.upper().startswith(("LLAMA_ARG_", "OLLAMA_", "GGML_"))
        }
        environment.update({
            "CUDA_VISIBLE_DEVICES": f"{ai.uuid},{gaming.uuid}",
            "OLLAMA_HOST": self.url,
            "OLLAMA_MODELS": os.environ.get("OLLAMA_MODELS", str(Path.home() / ".ollama/models")),
            "OLLAMA_MAX_LOADED_MODELS": "1",
            "OLLAMA_NUM_PARALLEL": "1",
            "OLLAMA_KEEP_ALIVE": "-1",
            "OLLAMA_FLASH_ATTENTION": "1",
            "OLLAMA_KV_CACHE_TYPE": "q8_0",
            "OLLAMA_SCHED_SPREAD": "true",
            "OLLAMA_NO_CLOUD": "true",
            "OLLAMA_NOPRUNE": "true",
            "OLLAMA_VULKAN": "false",
            "OLLAMA_LOAD_TIMEOUT": "10m",
            # All transformer layers stay on GPU. Leave room for KV, compute,
            # the visual projector and the desktop, not just the weight files.
            "LLAMA_ARG_FIT": "off",
            "LLAMA_ARG_SPLIT_MODE": "layer",
            "LLAMA_ARG_TENSOR_SPLIT": self.tensor_split,
            "LLAMA_ARG_CACHE_RAM": "0",
            "LLAMA_ARG_CTX_CHECKPOINTS": "0",
        })
        if profile := self.extra_profile:
            registration = registered_model(self.runtime_dir, profile)
            if not registration:
                raise RuntimeError(f"{profile.label} no está instalado en la biblioteca Dual.")
            store, tag = registration
            environment["OLLAMA_MODELS"] = str(store)
            if tag == profile.vision_model:
                # Leave space for four attachments, tool history and generation.
                environment["LLAMA_ARG_IMAGE_MAX_TOKENS"] = "1536"
        return environment

    def options(self) -> dict:
        return {"num_ctx": self.context_tokens, "num_gpu": 999,
                "num_batch": self.batch_tokens, "draft_num_predict": self.draft_tokens,
                "temperature": 1.0, "top_p": 0.95,
                "top_k": 20, "min_p": 0.0, "presence_penalty": 0.0,
                "repeat_penalty": 1.0,
                "num_predict": self.extra_profile.prediction if self.extra_profile else 16384}

    @property
    def context_tokens(self) -> int:
        if self.extra_profile:
            return self.extra_profile.context
        return self.standard_context_tokens

    @property
    def standard_context_tokens(self) -> int:
        return max(4096, min(32768, int(self.config.dual_context_tokens)))

    def _recover(self) -> None:
        if not self.marker or not self.marker.exists():
            return
        try:
            data = json.loads(self.marker.read_text(encoding="utf-8"))
            profile_id = data.get("profile", "standard")
            if profile_id != "standard" and profile_id not in EXTRA_DUAL_PROFILES:
                raise ValueError("Invalid Dual profile")
            process = psutil.Process(int(data["pid"]))
            if (abs(process.create_time() - float(data["created"])) < 0.1
                    and os.path.normcase(process.exe()) == os.path.normcase(data["exe"])
                    and process.name().casefold() == "ollama.exe"
                    and process.cmdline()[1:] == ["serve"]
                    and process.environ().get("OLLAMA_HOST") == self.url):
                # Keep a successfully loaded model resident across UI restarts.
                # A PID alone is never enough to adopt or terminate a process.
                self.process = _AdoptedProcess(process)
                self.profile_id = profile_id
                if profile := self.extra_profile:
                    self._active_tag = (profile.vision_model if data.get("model") == profile.vision_model
                                        else profile.model)
                return
        except (OSError, ValueError, KeyError, psutil.Error):
            pass
        self.marker.unlink(missing_ok=True)

    @staticmethod
    def _terminate_tree(process: psutil.Process) -> None:
        try:
            children = process.children(recursive=True)
            process.terminate()
            for child in children:
                try:
                    child.terminate()
                except psutil.Error:
                    pass
            _, alive = psutil.wait_procs([process, *children], timeout=3)
            for item in alive:
                try:
                    item.kill()
                except psutil.Error:
                    pass
        except psutil.Error:
            pass

    def stop_sync(self, reason: str = "") -> None:
        with self._lock:
            process, self.process = self.process, None
            self._active_tag = None
            self._baseline = None
            if reason:
                self.last_error = reason
            if process is not None and process.poll() is None:
                try:
                    self._terminate_tree(psutil.Process(process.pid))
                except psutil.Error:
                    pass
            if self.marker:
                self.marker.unlink(missing_ok=True)

    async def stop(self) -> None:
        await asyncio.to_thread(self.stop_sync)

    async def start(self, executable: str, *, profile_id: str = "standard") -> None:
        if profile_id != "standard" and profile_id not in EXTRA_DUAL_PROFILES:
            raise RuntimeError("Perfil Dual desconocido.")
        if self.owned:
            if self.profile_id != profile_id:
                raise RuntimeError("Libera el servidor Dual antes de cambiar de modelo.")
            return
        game = await asyncio.to_thread(detect_game_processes, self.config.game_processes)
        if game.active or game.error:
            raise RuntimeError("El modo Dual solo está disponible si no hay juegos activos y la comprobación funciona.")
        snapshot = await asyncio.to_thread(probe_nvidia_gpus)
        self.profile_id = profile_id
        self._active_tag = None
        self._baseline = None
        environment = self.environment(snapshot)
        if error := self.capacity_error(snapshot):
            raise RuntimeError(error)
        if self.extra_profile:
            self._baseline = tuple(device.effective_used_vram_mib for device in self.devices(snapshot))
        try:
            with socket.socket() as probe:
                probe.bind(("127.0.0.1", 11436))
        except OSError as exc:
            raise RuntimeError("El puerto privado 11436 está ocupado; no modificaré ese proceso.") from exc
        log = None
        try:
            if self.log_path:
                self.log_path.parent.mkdir(parents=True, exist_ok=True)
                log = self.log_path.open("a", encoding="utf-8")
            with self._lock:
                self.last_error = ""
                self._active_tag = self.model
                self.last_warning = ""
                self._last_guard_at = float("-inf")
                self.process = subprocess.Popen(
                    [executable, "serve"], env=environment, stdin=subprocess.DEVNULL,
                    stdout=log or subprocess.DEVNULL, stderr=subprocess.STDOUT,
                    creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0), shell=False,
                )
                if self.marker:
                    self.marker.parent.mkdir(parents=True, exist_ok=True)
                    owned = psutil.Process(self.process.pid)
                    self.marker.write_text(json.dumps({"pid": owned.pid,
                        "created": owned.create_time(), "exe": owned.exe(),
                        "profile": self.profile_id, "model": self.model}), encoding="utf-8")
            async with httpx.AsyncClient(timeout=2, trust_env=False) as client:
                for _ in range(120):
                    if not self.owned:
                        raise RuntimeError("El servidor Dual se ha detenido.")
                    try:
                        response = await client.get(f"{self.url}/api/version")
                        response.raise_for_status()
                        return
                    except httpx.HTTPError:
                        await asyncio.sleep(0.25)
            raise RuntimeError("Ollama Dual no respondió a tiempo.")
        except BaseException:
            self.stop_sync()
            raise
        finally:
            if log:
                log.close()

    def guard(self) -> str:
        """Advisory, shared 20-second sampling window, even during chat/loading."""
        with self._lock:
            now = time.monotonic()
            if now - self._last_guard_at < self.GUARD_INTERVAL_SECONDS:
                return self.last_warning
            self._last_guard_at = now
            self.last_warning = self._check_guard()
            return self.last_warning

    def _check_guard(self) -> str:
        if not self.owned:
            return "El servidor Dual no está activo."
        game = detect_game_processes(self.config.game_processes)
        if game.active or game.error:
            return "Juego detectado o comprobación no disponible; libera Dual manualmente antes de jugar."
        error = self.budget_error(probe_nvidia_gpus())
        if error:
            return error
        return self.cpu_offload_error()

    def cpu_offload_error(self) -> str:
        # Ollama may retry a vision projector on CPU. Reject that fallback too.
        try:
            with self._lock:
                if self.process is None:
                    return "El servidor Dual se ha detenido."
                for child in psutil.Process(self.process.pid).children(recursive=True):
                    if "--no-mmproj-offload" in child.cmdline():
                        return "El proyector visual intentó usar CPU; revisa el modo Dual."
        except psutil.Error:
            return "No puedo verificar los procesos del modo Dual."
        return ""

    async def preload(self) -> None:
        async with httpx.AsyncClient(timeout=httpx.Timeout(900, connect=5), trust_env=False) as client:
            if self.extra_profile and self.model == self.extra_profile.vision_model:
                details = await client.post(f"{self.url}/api/show", json={"model": self.model})
                details.raise_for_status()
                if "vision" not in details.json().get("capabilities", []):
                    raise RuntimeError("Ollama no reconoce el proyector de visión del perfil Dual.")
            loading = asyncio.create_task(client.post(f"{self.url}/api/generate", json={
                "model": self.model, "prompt": "", "stream": False,
                "keep_alive": -1, "options": self.options(),
            }))
            try:
                while not loading.done():
                    warning = await asyncio.to_thread(self.guard)
                    # The optional models have not been activated yet. Abort
                    # this provisional load if it starts competing for a GPU.
                    if self.extra_profile and warning:
                        raise RuntimeError(warning)
                    await asyncio.wait({loading}, timeout=self.GUARD_INTERVAL_SECONDS)
                (await loading).raise_for_status()
                models = (await client.get(f"{self.url}/api/ps")).json().get("models", [])
                model = next((item for item in models if item.get("name") == self.model), {})
                if not model.get("size") or model.get("size_vram", 0) < model["size"] * 0.995:
                    raise RuntimeError("Ollama no cargó el 100 % del modelo en GPU; no usaré RAM para las capas.")
                # Loading is transactional: never accept a CPU-offloaded model.
                # Budget/game warnings, however, never evict a resident model.
                error = await asyncio.to_thread(self.cpu_offload_error)
                if error:
                    raise RuntimeError(error)
                if self.extra_profile and self._baseline is not None:
                    game = await asyncio.to_thread(detect_game_processes, self.config.game_processes)
                    if game.active or game.error:
                        raise RuntimeError("No puedo activar el perfil Dual: juego detectado o comprobación no disponible.")
                    snapshot = await asyncio.to_thread(probe_nvidia_gpus)
                    if error := self.budget_error(snapshot):
                        raise RuntimeError(error)
                    if any(device.effective_used_vram_mib - before < 256
                           for device, before in zip(self.devices(snapshot), self._baseline)):
                        raise RuntimeError("No se pudo verificar carga del modelo en ambas GPU.")
            except BaseException as exc:
                self.stop_sync(str(exc))
                raise
            finally:
                loading.cancel()
                await asyncio.gather(loading, return_exceptions=True)
