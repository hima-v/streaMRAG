
import json

from streamrag.memory.agent import (
    Memory,
    MemLine,
    MemoryAgent,
    apply_edits,
    normalize_memory_text,
)


ITEM_TIME = {
    "E01": "00:01",
    "E02": "00:02",
    "E03": "00:03",
}

DELIVERED = set(ITEM_TIME)

ITEM = {
    "item_id": "E03",
    "step": 3,
    "source": "test",
    "time_str": "00:03",
    "text": "A rescue vehicle is visible.",
    "frames": [],
}


class MockVLM:
    def __init__(self, responses):
        self.responses = iter(responses)
        self.prompts = []

    def generate(self, prompt, images=None, max_new_tokens=None):
        self.prompts.append(prompt)
        return next(self.responses)


def make_memory():
    return Memory(
        lines=[
            MemLine("m1", "Flooded streets.", ["E01"]),
            MemLine("m2", "Damaged buildings.", ["E02"]),
        ],
        next_id=3,
    )


def addition(text, sources=None):
    return {
        "text": text,
        "sources": sources if sources is not None else ["E03"],
    }


def response(*additions):
    return json.dumps({
        "add": list(additions),
        "update": [],
        "delete": [],
    })


def test_normalize_memory_text():
    assert normalize_memory_text(
        "  FLOODED   streets. \n"
    ) == "flooded streets."


def test_reject_duplicate_existing_memory():
    memory = make_memory()
    original = memory.copy()

    result, problems = apply_edits(
        memory,
        {"add": [addition("Flooded streets.")]},
        DELIVERED,
        reject_duplicates=True,
    )

    assert result == original
    assert memory == original
    assert result.next_id == 3
    assert len(problems) == 1
    assert problems[0].startswith("duplicate add rejected:")


def test_reject_case_and_whitespace_duplicates():
    result, problems = apply_edits(
        make_memory(),
        {"add": [addition(" FLOODED   STREETS. ")]},
        DELIVERED,
        reject_duplicates=True,
    )

    assert len(result.lines) == 2
    assert len(problems) == 1


def test_reject_duplicates_within_same_batch():
    result, problems = apply_edits(
        make_memory(),
        {
            "add": [
                addition("Rescue vehicle visible."),
                addition("Rescue vehicle visible."),
            ]
        },
        DELIVERED,
        reject_duplicates=True,
    )

    assert len(result.lines) == 3
    assert result.lines[-1].text == "Rescue vehicle visible."
    assert result.next_id == 4
    assert len(problems) == 1


def test_preserve_unique_additions():
    result, problems = apply_edits(
        make_memory(),
        {
            "add": [
                addition("Flooded streets."),
                addition("Rescue vehicle visible."),
            ]
        },
        DELIVERED,
        reject_duplicates=True,
    )

    assert len(result.lines) == 3
    assert result.lines[-1].text == "Rescue vehicle visible."
    assert result.lines[-1].sources == ["E03"]
    assert len(problems) == 1


def test_duplicate_rejection_disabled_by_default():
    result, problems = apply_edits(
        make_memory(),
        {"add": [addition("Flooded streets.")]},
        DELIVERED,
    )

    assert len(result.lines) == 3
    assert problems == []


def test_duplicate_rejection_preserves_provenance():
    result, problems = apply_edits(
        make_memory(),
        {
            "add": [
                addition("Flooded streets."),
                addition("Unsupported observation.", ["E99"]),
            ]
        },
        DELIVERED,
        reject_duplicates=True,
    )

    assert len(result.lines) == 2
    assert result.lines[0].sources == ["E01"]
    assert "E99" not in result.sources()
    assert len(problems) == 2


def test_duplicate_index_after_delete():
    result, problems = apply_edits(
        make_memory(),
        {
            "delete": ["m1"],
            "add": [addition("Flooded streets.")],
        },
        DELIVERED,
        reject_duplicates=True,
    )

    assert len(result.lines) == 2
    assert result.lines[-1].id == "m3"
    assert result.lines[-1].sources == ["E03"]
    assert problems == []


def test_agent_retries_after_duplicate():
    memory = make_memory()

    vlm = MockVLM([
        response(addition("Flooded streets.")),
        response(addition("Rescue vehicle visible.")),
    ])

    agent = MemoryAgent(
        vlm,
        "Update memory.",
        512,
        reject_duplicates=True,
    )

    result, log = agent.step(
        memory, ITEM, DELIVERED, ITEM_TIME
    )

    assert len(vlm.prompts) == 2
    assert "repeated information" in vlm.prompts[1]
    assert len(result.lines) == 3
    assert result.lines[-1].text == "Rescue vehicle visible."
    assert log["duplicates_rejected"] == 1
    assert log["attempts"][0]["duplicates_rejected"] == 1
    assert log["attempts"][1]["duplicates_rejected"] == 0


def test_agent_rejects_duplicate_after_second_attempt():
    memory = make_memory()
    original = memory.copy()

    duplicate = response(addition("Flooded streets."))

    vlm = MockVLM([duplicate, duplicate])

    agent = MemoryAgent(
        vlm,
        "Update memory.",
        512,
        reject_duplicates=True,
    )

    result, log = agent.step(
        memory, ITEM, DELIVERED, ITEM_TIME
    )

    assert len(vlm.prompts) == 2
    assert result == original
    assert memory == original
    assert log["duplicates_rejected"] == 2


def test_agent_accepts_unique_memory_without_retry():
    vlm = MockVLM([
        response(addition("Rescue vehicle visible."))
    ])

    agent = MemoryAgent(
        vlm,
        "Update memory.",
        512,
        reject_duplicates=True,
    )

    result, log = agent.step(
        make_memory(), ITEM, DELIVERED, ITEM_TIME
    )

    assert len(vlm.prompts) == 1
    assert len(result.lines) == 3
    assert log["duplicates_rejected"] == 0


def test_agent_disabled_preserves_original_behavior():
    vlm = MockVLM([
        response(addition("Flooded streets."))
    ])

    agent = MemoryAgent(
        vlm,
        "Update memory.",
        512,
    )

    result, log = agent.step(
        make_memory(), ITEM, DELIVERED, ITEM_TIME
    )

    assert len(vlm.prompts) == 1
    assert len(result.lines) == 3
    assert "duplicates_rejected" not in log


def test_agent_retains_valid_candidate_after_invalid_retry():
    vlm = MockVLM([
        response(
            addition("Flooded streets."),
            addition("Rescue vehicle visible."),
        ),
        "not valid JSON",
    ])

    agent = MemoryAgent(
        vlm,
        "Update memory.",
        512,
        reject_duplicates=True,
    )

    result, log = agent.step(
        make_memory(), ITEM, DELIVERED, ITEM_TIME
    )

    assert len(vlm.prompts) == 2
    assert len(result.lines) == 3
    assert result.lines[-1].text == "Rescue vehicle visible."
    assert log["duplicates_rejected"] == 1
    assert log["attempts"][1]["valid_json"] is False
