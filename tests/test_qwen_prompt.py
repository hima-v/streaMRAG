
import ast
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, MagicMock

import pytest
from PIL import Image


MODEL_PATH = (
    Path(__file__).resolve().parents[1]
    / "src"
    / "streamrag"
    / "models"
    / "qwen2_vl.py"
)


class FakeInputs(dict):
    def __init__(self):
        super().__init__()
        self.input_ids = SimpleNamespace(shape=(1, 4))

    def to(self, device):
        return self


@pytest.fixture
def qwen():
    # Extract the actual generate method without importing
    # heavy model dependencies or loading model weights.
    tree = ast.parse(MODEL_PATH.read_text(encoding="utf-8"))

    cls = next(
        node for node in tree.body
        if isinstance(node, ast.ClassDef)
        and node.name == "Qwen2VL"
    )

    method = next(
        node for node in cls.body
        if isinstance(node, ast.FunctionDef)
        and node.name == "generate"
    )

    method.decorator_list = []

    marker = next(
        node for node in tree.body
        if isinstance(node, ast.Assign)
        and any(
            isinstance(target, ast.Name)
            and target.id == "IMAGE_MARK"
            for target in node.targets
        )
    )

    module = ast.Module(
        body=[marker, method],
        type_ignores=[],
    )

    vision_mock = Mock(return_value=(None, None))

    namespace = {
        "Image": Image,
        "process_vision_info": vision_mock,
    }

    exec(
        compile(module, str(MODEL_PATH), "exec"),
        namespace,
    )

    processor = Mock()
    processor.apply_chat_template.return_value = "prompt"
    processor.return_value = FakeInputs()
    processor.batch_decode.return_value = [" generated response "]

    model = Mock()
    model.generate.return_value = MagicMock()

    instance = SimpleNamespace(
        cfg={},
        device="cpu",
        processor=processor,
        model=model,
    )

    def generate(*args, **kwargs):
        return namespace["generate"](
            instance, *args, **kwargs
        )

    def messages():
        return processor.apply_chat_template.call_args.args[0]

    return SimpleNamespace(
        generate=generate,
        messages=messages,
        processor=processor,
        model=model,
        vision_mock=vision_mock,
    )


def test_image_inserted_at_marker(qwen):
    image = Image.new("RGB", (8, 8))

    qwen.generate(
        "MEMORY\nNEW ITEM E01\n<<IMAGE>>\nReply JSON.",
        images=[image],
    )

    content = qwen.messages()[-1]["content"]

    assert [c["type"] for c in content] == [
        "text", "image", "text"
    ]

    assert content[0]["text"] == "MEMORY\nNEW ITEM E01\n"
    assert content[1]["image"] is image
    assert content[2]["text"] == "\nReply JSON."


def test_legacy_prompt_preserves_image_first(qwen):
    image = Image.new("RGB", (8, 8))

    qwen.generate(
        "Original memory prompt.",
        images=[image],
    )

    content = qwen.messages()[-1]["content"]

    assert [c["type"] for c in content] == [
        "image", "text"
    ]

    assert content[0]["image"] is image
    assert content[1]["text"] == "Original memory prompt."


def test_multiple_images_at_marker(qwen):
    first = Image.new("RGB", (8, 8))
    second = Image.new("RGB", (8, 8))

    qwen.generate(
        "Before<<IMAGE>>After",
        images=[first, second],
    )

    content = qwen.messages()[-1]["content"]

    assert [c["type"] for c in content] == [
        "text", "image", "image", "text"
    ]

    assert content[1]["image"] is first
    assert content[2]["image"] is second


def test_marker_removed_without_images(qwen):
    qwen.generate("Before<<IMAGE>>After")

    content = qwen.messages()[-1]["content"]

    assert content == [
        {"type": "text", "text": "BeforeAfter"}
    ]


def test_text_only_legacy_prompt(qwen):
    qwen.generate("Text-only question.")

    content = qwen.messages()[-1]["content"]

    assert content == [
        {"type": "text", "text": "Text-only question."}
    ]


def test_system_message_preserved(qwen):
    image = Image.new("RGB", (8, 8))

    qwen.generate(
        "Before<<IMAGE>>After",
        images=[image],
        system="You are a memory agent.",
    )

    messages = qwen.messages()

    assert len(messages) == 2

    assert messages[0] == {
        "role": "system",
        "content": "You are a memory agent.",
    }

    assert messages[1]["role"] == "user"


def test_legacy_video_handling(qwen):
    frame = Image.new("RGB", (8, 8))

    qwen.generate(
        "Describe this video.",
        frames=[frame],
    )

    content = qwen.messages()[-1]["content"]

    assert [c["type"] for c in content] == [
        "video", "text"
    ]

    assert len(content[0]["video"]) == 2
    assert content[0]["video"][0] is frame
    assert content[0]["video"][1] is frame
    assert content[0]["fps"] == 1.0


def test_legacy_image_and_video_order(qwen):
    image = Image.new("RGB", (8, 8))
    frame = Image.new("RGB", (8, 8))

    qwen.generate(
        "Describe the evidence.",
        images=[image],
        frames=[frame],
    )

    content = qwen.messages()[-1]["content"]

    assert [c["type"] for c in content] == [
        "image", "video", "text"
    ]


def test_marker_with_image_and_video(qwen):
    image = Image.new("RGB", (8, 8))
    frame = Image.new("RGB", (8, 8))

    qwen.generate(
        "Before<<IMAGE>>After",
        images=[image],
        frames=[frame],
    )

    content = qwen.messages()[-1]["content"]

    assert [c["type"] for c in content] == [
        "video", "text", "image", "text"
    ]

    assert content[2]["image"] is image


def test_generation_pipeline_preserved(qwen):
    result = qwen.generate(
        "Test prompt.",
        max_new_tokens=64,
    )

    assert result == "generated response"

    qwen.vision_mock.assert_called_once_with(
        qwen.messages()
    )

    qwen.model.generate.assert_called_once_with(
        max_new_tokens=64,
        do_sample=False,
    )

    qwen.processor.batch_decode.assert_called_once()
