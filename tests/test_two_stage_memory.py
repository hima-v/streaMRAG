"""Two-stage memory agent (profile minimal_v3): perceive the item alone, then edit memory from text."""
import json

import pytest
from PIL import Image

from scripts import run_experiment as runner
from streamrag.memory.agent import Memory, MemLine, MemoryAgent, run_memory_pass


ITEM_TIME = {"E01": "00:01", "E02": "00:02"}
STRATEGY = "Keep one short note per room; merge repeated views."


class RecordingVLM:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.calls = []

    def generate(self, prompt, images=None, max_new_tokens=None):
        self.calls.append({"prompt": prompt, "images": images, "max_new_tokens": max_new_tokens})
        return next(self.responses)


def frames(profile="minimal_v3"):
    pf = runner.profile_files(profile, "m3bench")
    return runner.read_cfg(pf["memory_frame"]), runner.read_cfg(pf["perception_frame"])


def image_item(tmp_path, item_id="E02", text=None):
    path = tmp_path / f"{item_id}.jpg"
    Image.new("RGB", (8, 8)).save(path)
    return {"item_id": item_id, "step": 2, "source": "robot camera keyframe", "time_str": ITEM_TIME[item_id],
            "text": text, "frames": [{"path": str(path)}]}


def memory():
    return Memory([MemLine("m1", "Bedroom: wardrobe, floor clock left of it.", ["E01"])], next_id=2)


def test_profile_has_both_frames():
    pf = runner.profile_files("minimal_v3", "m3bench")
    assert pf["perception_frame"] == "memory/perceive_minimal_v3.txt"
    assert pf["memory_frame"] == "memory/frame_minimal_v3.txt"
    for key in ["seed_strategy", "seed_harness", "strategy_frame", "harness_frame"]:
        assert pf[key] == runner.profile_files("minimal_v2", "m3bench")[key]
    assert "memory/perceive_minimal_v3.txt" in runner.prompt_versions("minimal_v3", "m3bench")
    assert "perception_frame" not in runner.profile_files("minimal_v2", "m3bench")


def test_edit_frame_offers_all_operations_without_prefilled_empty_lists():
    edit_frame, perception_frame = frames()
    assert "{strategy}" in edit_frame and "{observation}" in edit_frame
    assert "<<IMAGE>>" not in edit_frame
    assert "ONE memory note" not in edit_frame
    assert '"update": []' not in edit_frame and '"delete": []' not in edit_frame
    assert perception_frame.count("<<IMAGE>>") == 1
    assert "{strategy}" not in perception_frame and "{memory}" not in perception_frame


def test_perceive_then_edit(tmp_path):
    edit_frame, perception_frame = frames()
    edits = {"add": [], "update": [{"id": "m1", "text": "Bedroom: wardrobe, floor clock; laptop on bed.",
                                    "sources": ["E01", "E02"]}], "delete": []}
    vlm = RecordingVLM(["A laptop  on a bed\nwith a checkered blanket.", json.dumps(edits)])
    agent = MemoryAgent(vlm, STRATEGY, 512, edit_frame, reject_duplicates=True,
                        perception_frame=perception_frame)

    mem, log = agent.step(memory(), image_item(tmp_path), set(ITEM_TIME), ITEM_TIME)

    perceive_call, edit_call = vlm.calls
    # Stage 1 sees the image and the item only.
    assert len(perceive_call["images"]) == 1
    assert STRATEGY not in perceive_call["prompt"]
    assert "floor clock" not in perceive_call["prompt"]
    assert perceive_call["max_new_tokens"] == agent.perception_max_new_tokens
    # Stage 2 is text only: strategy + memory + the (whitespace-normalised) observation.
    assert edit_call["images"] is None
    assert STRATEGY in edit_call["prompt"]
    assert "m1 [src E01 @00:01] Bedroom" in edit_call["prompt"]
    assert "observation: A laptop on a bed with a checkered blanket." in edit_call["prompt"]
    # The strategy's update is applied.
    assert [(l.id, l.sources) for l in mem.lines] == [("m1", ["E01", "E02"])]
    assert log["perception"]["observation"] == "A laptop on a bed with a checkered blanket."


def test_item_without_image_skips_perception(tmp_path):
    edit_frame, perception_frame = frames()
    item = {**image_item(tmp_path, text="Stella: I'm back."), "frames": []}
    vlm = RecordingVLM([json.dumps({"add": [{"text": "Stella says she is back.", "sources": ["E02"]}],
                                    "update": [], "delete": []})])
    agent = MemoryAgent(vlm, STRATEGY, 512, edit_frame, perception_frame=perception_frame)

    mem, log = agent.step(memory(), item, set(ITEM_TIME), ITEM_TIME)

    assert len(vlm.calls) == 1
    assert "observation: (no image)" in vlm.calls[0]["prompt"]
    assert "text: Stella: I'm back." in vlm.calls[0]["prompt"]
    assert log["perception"] == {"skipped": "no image"}
    assert mem.lines[-1].text == "Stella says she is back."


def test_duplicate_retry_reuses_observation(tmp_path):
    edit_frame, perception_frame = frames()
    copy = json.dumps({"add": [{"text": "Bedroom: wardrobe, floor clock left of it.", "sources": ["E02"]}],
                       "update": [], "delete": []})
    fresh = json.dumps({"add": [{"text": "Laptop on the bed.", "sources": ["E02"]}], "update": [], "delete": []})
    vlm = RecordingVLM(["A laptop on a bed.", copy, fresh])
    agent = MemoryAgent(vlm, STRATEGY, 512, edit_frame, reject_duplicates=True,
                        perception_frame=perception_frame)

    mem, log = agent.step(memory(), image_item(tmp_path), set(ITEM_TIME), ITEM_TIME)

    assert len(vlm.calls) == 3                      # one perception, two edit attempts
    assert all(c["images"] is None for c in vlm.calls[1:])
    assert "observation: A laptop on a bed." in vlm.calls[2]["prompt"]
    assert [l.text for l in mem.lines][-1] == "Laptop on the bed."


def test_single_stage_unchanged_without_perception_frame(tmp_path):
    pf = runner.profile_files("minimal_v2", "m3bench")
    vlm = RecordingVLM([json.dumps({"add": [{"text": "Laptop on the bed.", "sources": ["E02"]}],
                                    "update": [], "delete": []})])
    agent = MemoryAgent(vlm, STRATEGY, 512, runner.read_cfg(pf["memory_frame"]))

    _, log = agent.step(memory(), image_item(tmp_path), set(ITEM_TIME), ITEM_TIME)

    assert len(vlm.calls) == 1
    assert len(vlm.calls[0]["images"]) == 1
    assert "perception" not in log


def test_run_memory_pass_forwards_perception_frame(tmp_path):
    edit_frame, perception_frame = frames()
    stream = {"items": [{**image_item(tmp_path, "E01"), "step": 1}]}
    vlm = RecordingVLM(["A bedroom.", json.dumps({"add": [{"text": "Bedroom.", "sources": ["E01"]}],
                                                  "update": [], "delete": []})])

    snaps = run_memory_pass(vlm, STRATEGY, stream, 512, tmp_path / "run", edit_frame, progress=lambda m: None,
                            perception_frame=perception_frame)

    assert len(vlm.calls) == 2
    assert snaps[-1]["lines"][0]["text"] == "Bedroom."
    logged = json.loads((tmp_path / "run" / "memory_log.json").read_text())
    assert logged[0]["perception"]["observation"] == "A bedroom."


def setup_for(dataset, experiment, **overrides):
    from types import SimpleNamespace
    args = {k: None for k in runner.OVERRIDABLE}
    args.update(dataset=dataset, config=None, experiment=experiment, iterations=None,
                memory_method=None, eviction_policy=None, reject_duplicates=None)
    args.update(overrides)
    return runner.load_setup(SimpleNamespace(**args))


@pytest.mark.parametrize("dataset, experiment", [
    ("m3bench", "transfer5_frames"),
    ("m3bench", "transfer5_frames_v3"),
    ("m3bench", "transfer5"),
    ("m3bench", "transfer5_qwen_memory_frames"),
    ("disastervqa", "short5"),
    ("disastervqa", "short5_qwen_population"),
    ("disastervqa", "short5_qwen_source_aware"),
    ("disastervqa", "short5_qwen_nli_prompt"),
])
def test_minimal_v3_is_the_default_profile(dataset, experiment):
    assert setup_for(dataset, experiment)["profile"] == "minimal_v3"


@pytest.mark.parametrize("experiment, profile", [
    ("short5_qwen_memory", "minimal"),           # duplicate-memory ablation: profiles stay pinned
    ("short5_qwen_image_fix", "minimal_v2"),
    ("short5_qwen_dedup", "minimal"),
    ("short5_qwen_combined_fix", "minimal_v2"),
])
def test_ablation_profiles_stay_pinned(experiment, profile):
    assert setup_for("disastervqa", experiment)["profile"] == profile


def test_cli_profile_still_overrides_the_default():
    assert setup_for("disastervqa", "short5_qwen_population", profile="minimal_v2")["profile"] == "minimal_v2"
