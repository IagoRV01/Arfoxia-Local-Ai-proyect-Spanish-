"""Download/import optional Dual weights to an isolated local Ollama store.

Run from the project venv. This never loads a model, changes the primary
library, or restarts Arfoxia. Partial downloads can be resumed.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import shutil
import socket
import subprocess
import tempfile
import time
from pathlib import Path

import httpx
import psutil

from glaceon_companion.config import default_data_dir
from glaceon_companion.dual_profiles import EXTRA_DUAL_PROFILES, has_model_manifest

SOURCES = {
    "obliterated": (
        "https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATED-GGUF/resolve/"
        "dbbce297ddae630724fe47ca14107659497f03de/Qwen3.8-27B-OBLITERATED.Q4_K_M.gguf",
        16810715360,
        "a554c3727f11eb110542b5c4e2828a80f2085987d9a22e9da39b8f44b7970e83",
    ),
    "qwen4": (
        "https://huggingface.co/aretaic/Qwen4-35B-A3B-19GiB-GGUF/resolve/"
        "ed2224cd17442f1959c0e431dfc0848aa170a57e/w3c_t2_1900_zero_iq2_bal.gguf",
        20390980640,
        "27221519f187f6e189d1bd00c32b57a958e2b27ca85a9bd892ac31893b3115b9",
    ),
}
PROJECTORS = {
    "obliterated": (
        "https://huggingface.co/mradermacher/Qwen3.8-27B-OBLITERATED-GGUF/resolve/"
        "dbbce297ddae630724fe47ca14107659497f03de/Qwen3.8-27B-OBLITERATED.mmproj-Q8_0.gguf",
        629247520,
        "91da8f7f084120ec4023defdc36064ebe863e09feda65dc6c74874d57bc238d8",
    ),
    "qwen4": (
        "https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/"
        "3260a77d6f04ad2a5b227b1915b6a1d148140fad/mmproj-F16.gguf",
        899283200,
        "3805de49141d2695d7d399ec67766b9f9d9b5f7b00050c1f3e78b3793be77ac6",
    ),
}
HOST = "127.0.0.1"
PORT = 11438
BASE = f"http://{HOST}:{PORT}"
CHUNK = 16 * 1024**2
GIB = 1024**3
NO_WINDOW = getattr(subprocess, "CREATE_NO_WINDOW", 0)


def fetch_weights(directory: Path, profile: str, *, projector: bool = False) -> Path:
    url, size, expected_sha = (PROJECTORS if projector else SOURCES)[profile]
    if projector:
        profile = f"{profile}-mmproj"
    weights = directory / f"{profile}.gguf"
    partial = directory / f"{profile}.gguf.part"
    if not weights.exists():
        offset = partial.stat().st_size if partial.exists() else 0
        if offset > size:
            raise RuntimeError(f"Tamaño inesperado en {partial}; conserva el archivo para revisarlo.")
        if shutil.disk_usage(directory).free < (size - offset) + size + 4 * GIB:
            raise RuntimeError(f"No hay espacio para el resto de {profile}, su importación y 4 GiB de margen.")
        print(f"{profile}: descargando desde {offset / GIB:.2f} de {size / GIB:.2f} GiB.", flush=True)
        with httpx.Client(follow_redirects=True, timeout=45) as client, partial.open("ab") as output:
            while offset < size:
                end = min(size - 1, offset + CHUNK - 1)
                for attempt in range(3):
                    try:
                        with client.stream("GET", url, headers={
                            "Range": f"bytes={offset}-{end}", "Accept-Encoding": "identity",
                        }) as response:
                            response.raise_for_status()
                            if response.status_code != 206 or response.headers.get("content-range") != f"bytes {offset}-{end}/{size}":
                                raise RuntimeError("El origen no devolvió el rango solicitado; se conserva la descarga parcial.")
                            data = bytearray()
                            for block in response.iter_raw():
                                data.extend(block)
                                if len(data) > end - offset + 1:
                                    raise RuntimeError("El rango descargado excede el tamaño esperado.")
                        if len(data) != end - offset + 1:
                            raise RuntimeError("Rango incompleto; se conserva la descarga parcial.")
                        break
                    except httpx.HTTPError as error:
                        if attempt == 2:
                            raise RuntimeError(f"Descarga interrumpida ({type(error).__name__}); vuelve a ejecutar para reanudar.") from None
                        time.sleep(2**attempt)
                output.write(data)
                output.flush()
                if offset // (512 * 1024**2) != (end + 1) // (512 * 1024**2):
                    print(f"{profile}: {(end + 1) / GIB:.2f} / {size / GIB:.2f} GiB.", flush=True)
                offset = end + 1
        candidate = partial
    else:
        candidate = weights
    if candidate.stat().st_size != size:
        raise RuntimeError(f"Tamaño incorrecto en {candidate}. No se importó nada.")
    with candidate.open("rb") as source:
        if hashlib.file_digest(source, "sha256").hexdigest() != expected_sha:
            raise RuntimeError(f"SHA-256 incorrecto en {candidate}. No se importó nada.")
    if candidate == partial:
        partial.rename(weights)
    return weights


def create_vision(client: httpx.Client, key: str, projector: Path) -> None:
    """Reuse the exact local model blob; never import a second language model."""
    tag = EXTRA_DUAL_PROFILES[key].vision_model
    model_digest = "sha256:" + SOURCES[key][2]
    vision_digest = "sha256:" + PROJECTORS[key][2]
    client.head(f"{BASE}/api/blobs/{model_digest}").raise_for_status()
    url = f"{BASE}/api/blobs/{vision_digest}"
    if client.head(url).status_code == 404:
        with projector.open("rb") as source:
            client.post(url, content=source, timeout=180,
                        headers={"Content-Length": str(projector.stat().st_size)}).raise_for_status()
    client.head(url).raise_for_status()
    client.post(f"{BASE}/api/create", timeout=300, json={
        "model": tag, "stream": False,
        "files": {"base.gguf": model_digest, "mmproj.gguf": vision_digest},
    }).raise_for_status()


def import_model(executable: str, store: Path, weights: Path, tag: str, *, vision_key: str = "") -> None:
    if shutil.disk_usage(store).free < weights.stat().st_size + 4 * GIB:
        raise RuntimeError("No hay espacio suficiente para importar el GGUF conservando el margen libre.")
    with socket.socket() as probe:
        probe.bind((HOST, PORT))
    environment = {
        key: value for key, value in os.environ.items()
        if not key.upper().startswith(("OLLAMA_", "LLAMA_ARG_", "GGML_"))
    }
    environment.update(
        OLLAMA_HOST=BASE, OLLAMA_MODELS=str(store), OLLAMA_NO_CLOUD="true",
        OLLAMA_NOPRUNE="true", CUDA_VISIBLE_DEVICES="-1", OLLAMA_VULKAN="false",
    )
    with tempfile.TemporaryDirectory(prefix="arfoxia-import-") as temp:
        # Ollama resolves the filename relative to the Modelfile. The source
        # lives beside the real Modelfile used below, without copying weights.
        with tempfile.NamedTemporaryFile(
            dir=weights.parent, prefix="arfoxia-", suffix=".Modelfile",
            mode="w", encoding="utf-8", delete=False,
        ) as spec:
            spec.write(f"FROM ./{weights.name}\n")
        try:
            with (Path(temp) / "ollama.log").open("w+b") as log:
                server = subprocess.Popen(
                    [executable, "serve"], env=environment, stdin=subprocess.DEVNULL,
                    stdout=log, stderr=subprocess.STDOUT, creationflags=NO_WINDOW,
                )
                try:
                    with httpx.Client(trust_env=False, timeout=3) as client:
                        for _ in range(60):
                            if server.poll() is not None:
                                raise RuntimeError("No se pudo iniciar el importador privado de Ollama.")
                            try:
                                if any(c.laddr == (HOST, PORT) and c.status == psutil.CONN_LISTEN
                                       for c in psutil.Process(server.pid).net_connections(kind="tcp")):
                                    client.get(f"{BASE}/api/version").raise_for_status()
                                    break
                            except httpx.HTTPError:
                                pass
                            time.sleep(0.5)
                        else:
                            raise RuntimeError("No se pudo verificar el servidor de importación.")
                        if vision_key:
                            if not has_model_manifest(store, tag):
                                create_vision(client, vision_key, weights)
                        else:
                            subprocess.run(
                                [executable, "create", tag, "-f", spec.name], env=environment,
                                creationflags=NO_WINDOW, check=True, timeout=1800,
                            )
                        response = client.post(f"{BASE}/api/show", json={"model": tag})
                        response.raise_for_status()
                        if vision_key and "vision" not in response.json().get("capabilities", []):
                            raise RuntimeError("Ollama no reconoce el proyector visual; se mantiene el perfil anterior.")
                        if not has_model_manifest(store, tag):
                            raise RuntimeError("El modelo no aparece en la biblioteca Dual.")
                finally:
                    if server.poll() is None:
                        server.terminate()
                        server.wait(timeout=10)
        finally:
            Path(spec.name).unlink(missing_ok=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--directory", type=Path, required=True, help="Carpeta dedicada para los GGUF y la biblioteca Dual.")
    parser.add_argument("--profile", choices=(*SOURCES, "all"), default="all")
    parser.add_argument("--vision", action="store_true", help="Añade el proyector nativo al GGUF local.")
    parser.add_argument("--ollama", default=shutil.which("ollama"))
    args = parser.parse_args()
    if not args.ollama:
        parser.error("No se encuentra Ollama. Indica --ollama con la ruta a ollama.exe.")
    directory = args.directory.resolve()
    store = (directory / "store").resolve()
    primary = Path(os.environ.get("OLLAMA_MODELS", Path.home() / ".ollama/models")).resolve()
    if directory == Path(directory.anchor) or primary in (directory, store, *store.parents) or store in primary.parents:
        parser.error("Usa una carpeta dedicada, separada de la biblioteca de Ollama principal.")
    directory.mkdir(parents=True, exist_ok=True)
    receipt = default_data_dir() / "dual-model-library.json"
    receipt.parent.mkdir(parents=True, exist_ok=True)
    lock = receipt.with_suffix(".installing")
    with lock.open("x", encoding="utf-8") as lock_file:
        lock_file.write(str(os.getpid()))
    try:
        if receipt.is_file():
            registration = json.loads(receipt.read_text(encoding="utf-8"))
            if Path(registration["store"]).resolve() != store:
                raise RuntimeError("Ya hay una biblioteca Dual registrada en otra carpeta.")
        else:
            registration = {"store": str(store), "models": {}}
        store.mkdir(exist_ok=True)
        for key in SOURCES if args.profile == "all" else (args.profile,):
            profile = EXTRA_DUAL_PROFILES[key]
            previous = registration["models"].get(key)
            if (previous in (profile.model, profile.vision_model) and has_model_manifest(store, previous)
                    and (not args.vision or previous == profile.vision_model)):
                print(f"{profile.label}: ya importado.", flush=True)
                continue
            if not has_model_manifest(store, profile.model):
                weights = fetch_weights(directory, key)
                print(f"{profile.label}: SHA-256 verificado; importando sin usar las GPU.", flush=True)
                import_model(args.ollama, store, weights, profile.model)
            if args.vision:
                projector = fetch_weights(directory, key, projector=True)
                import_model(args.ollama, store, projector, profile.vision_model, vision_key=key)
            registration["models"][key] = profile.vision_model if args.vision else profile.model
            with tempfile.NamedTemporaryFile(dir=receipt.parent, delete=False,
                                             mode="w", encoding="utf-8") as temporary:
                json.dump(registration, temporary, ensure_ascii=False)
            Path(temporary.name).replace(receipt)
            print(f"{profile.label}: instalado. La carga en ambas GPU se verifica al activar el perfil.", flush=True)
    finally:
        lock.unlink(missing_ok=True)


if __name__ == "__main__":
    main()
