"""Fixed selectors for Dual. Only the local installer can register model files."""
from dataclasses import dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class DualProfile:
    id: str
    label: str
    model: str
    context: int
    split: str
    batch: int
    draft: int
    prediction: int
    # CUDA buffers in AI/gaming order. Split targets are not byte percentages.
    weight_mib: tuple[float, float]
    kv_mib_per_1k: tuple[float, float]
    overhead_mib: int = 384
    projector_mib: int = 0

    @property
    def vision_model(self) -> str:
        return self.model + "-vision"

    def required_mib(self) -> tuple[float, float]:
        ai, gaming = self.weight_mib
        ai_cache, gaming_cache = self.kv_mib_per_1k
        return (ai + ai_cache * self.context / 1024 + self.overhead_mib,
                gaming + gaming_cache * self.context / 1024 + self.overhead_mib)


EXTRA_DUAL_PROFILES = {
    profile.id: profile for profile in (
        # 43/21 repeating layers, output on gaming. The 16K Q8 cache
        # spans 10/6 attention layers; allow for recurrent and compute buffers.
        DualProfile("obliterated", "Qwen 3.8 27B Obliterated", "arfoxia-qwen38-obliterated:q4km",
                    16384, "65,35", 128, 0, 4096, (9403, 5686),
                    kv_mib_per_1k=(340 / 16, 204 / 16), overhead_mib=640, projector_mib=864),
        # Measured 25/15 repeating layers + output on gaming. Input embeddings
        # stay in CUDA_Host. Include both attention and indexer Q8 caches.
        DualProfile("qwen4", "Qwen 4 35B-A3B · compacto", "arfoxia-qwen4-35b:compact",
                    16384, "59,41", 64, 0, 4096, (10143, 5867),
                    kv_mib_per_1k=((102 + 25.5) / 16, (68 + 17) / 16), overhead_mib=512, projector_mib=1120),
    )
}

EXTRA_DUAL_TAGS = frozenset(
    tag for profile in EXTRA_DUAL_PROFILES.values() for tag in (profile.model, profile.vision_model)
)


def has_model_manifest(store: Path, tag: str) -> bool:
    name, version = tag.split(":", 1)
    return any(
        (store / directory / registry / "library" / name / version).is_file()
        for directory, registry in (
            ("manifests", "registry.ollama.ai"),
            ("manifests-v2", "ollama.com"),
        )
    )


def registered_model(runtime_dir: Path | None, profile: DualProfile) -> tuple[Path, str] | None:
    if runtime_dir is None:
        return None
    try:
        setup = json.loads((runtime_dir / "dual-model-library.json").read_text(encoding="utf-8"))
        path = Path(setup["store"])
        tag = setup["models"].get(profile.id)
        if (path.is_absolute() and tag in (profile.model, profile.vision_model)
                and has_model_manifest(path, tag)):
            return path, tag
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        pass
    return None
