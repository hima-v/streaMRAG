"""The minimal_v2 memory frame marks the image position with <<IMAGE>>. Qwen2-VL places the image there;
models that always put images first (Nemotron, vLLM client) must drop the marker, never show it."""
from __future__ import annotations

from pathlib import Path
from types import SimpleNamespace

from PIL import Image

from streamrag.config import CONFIG_DIR
from streamrag.models.base import IMAGE_MARK


def test_marker_is_in_minimal_v2_frame_and_shared():
    assert IMAGE_MARK in (CONFIG_DIR / "memory" / "frame_minimal_v2.txt").read_text(encoding="utf-8")
    # qwen2_vl needs qwen_vl_utils (GPU machine only), so check its source instead of importing it
    src = (Path(__file__).parents[1] / "src" / "streamrag" / "models" / "qwen2_vl.py").read_text(encoding="utf-8")
    assert f'IMAGE_MARK = "{IMAGE_MARK}"' in src           # same marker as models.base


def test_vllm_client_strips_marker_and_keeps_image_first():
    from streamrag.models.vllm_client import VLLMClient
    sent = {}

    def create(**kw):
        sent.update(kw)
        return SimpleNamespace(choices=[SimpleNamespace(message=SimpleNamespace(content=" ok "))])

    c = object.__new__(VLLMClient)
    c.name, c.cfg = "fake", {"hf_id": "fake"}
    c.client = SimpleNamespace(chat=SimpleNamespace(completions=SimpleNamespace(create=create)))
    out = c.generate(f"NEW ITEM E01: photo.\n{IMAGE_MARK}\nReply with JSON.", images=[Image.new("RGB", (4, 4))])
    content = sent["messages"][-1]["content"]
    assert out == "ok" and content[0]["type"] == "image_url"
    assert IMAGE_MARK not in content[-1]["text"] and "Reply with JSON." in content[-1]["text"]
