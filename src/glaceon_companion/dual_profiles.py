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
    weight_mib: int
    # Full attention layers × KV heads × head width × K/V × 34/32 bytes (Q8_0).
    kv_mib_per_1k: float


EXTRA_DUAL_PROFILES = {
    profile.id: profile for profile in (
        DualProfile("obliterated", "Qwen 3.8 27B Obliterated", "arfoxia-qwen38-obliterated:q4km",
                    16384, "72,28", 128, 0, 4096, 16033, kv_mib_per_1k=34),
        DualProfile("qwen4", "Qwen 4 35B-A3B · compacto", "arfoxia-qwen4-35b:compact",
                    16384, "69,31", 64, 0, 2048, 19447, kv_mib_per_1k=10.625),
    )
}


def has_model_manifest(store: Path, tag: str) -> bool:
    name, version = tag.split(":", 1)
    return any(
        (store / directory / registry / "library" / name / version).is_file()
        for directory, registry in (
            ("manifests", "registry.ollama.ai"),
            ("manifests-v2", "ollama.com"),
        )
    )


def extra_model_store(runtime_dir: Path | None, profile: DualProfile) -> Path | None:
    if runtime_dir is None:
        return None
    try:
        setup = json.loads((runtime_dir / "dual-model-library.json").read_text(encoding="utf-8"))
        path = Path(setup["store"])
        if (path.is_absolute()
                and setup["models"].get(profile.id) == profile.model
                and has_model_manifest(path, profile.model)):
            return path
    except (OSError, ValueError, TypeError, KeyError, AttributeError):
        pass
    return None
