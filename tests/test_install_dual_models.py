import hashlib
import runpy
from pathlib import Path

import httpx
import pytest


@pytest.fixture
def installer(monkeypatch):
    fetch = runpy.run_path(
        str(Path(__file__).resolve().parents[1] / "scripts" / "install_dual_models.py")
    )["fetch_weights"]
    monkeypatch.setitem(fetch.__globals__, "CHUNK", 4)
    monkeypatch.setitem(fetch.__globals__, "GIB", 1)
    return fetch


def test_download_resumes_and_publishes_only_after_sha256(tmp_path, monkeypatch, installer):
    url = "https://weights.example/fixture.gguf"
    payload = b"GGUF01234567"
    monkeypatch.setitem(installer.__globals__, "SOURCES", {
        "qwen4": (url, len(payload), hashlib.sha256(payload).hexdigest())
    })
    partial = tmp_path / "qwen4.gguf.part"
    partial.write_bytes(payload[:4])
    requested = []

    def serve(request):
        begin, end = map(int, request.headers["range"].removeprefix("bytes=").split("-"))
        requested.append((begin, end))
        return httpx.Response(206, headers={"Content-Range": f"bytes {begin}-{end}/{len(payload)}"},
                              stream=httpx.ByteStream(payload[begin:end + 1]))

    original = httpx.Client
    monkeypatch.setattr(httpx, "Client", lambda **kw: original(transport=httpx.MockTransport(serve), **kw))
    assert installer(tmp_path, "qwen4").read_bytes() == payload
    assert not partial.exists()
    assert requested == [(4, 7), (8, 11)]


def test_bad_sha_stays_partial(tmp_path, monkeypatch, installer):
    monkeypatch.setitem(installer.__globals__, "SOURCES", {"qwen4": ("", 4, "0" * 64)})
    partial = tmp_path / "qwen4.gguf.part"
    partial.write_bytes(b"GGUF")
    with pytest.raises(RuntimeError, match="SHA-256"):
        installer(tmp_path, "qwen4")
    assert partial.read_bytes() == b"GGUF"
    assert not (tmp_path / "qwen4.gguf").exists()
