
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from scripts import run_experiment as runner


def make_args(experiment, **overrides):
    args = {
        key: None for key in runner.OVERRIDABLE
    }

    args.update({
        "dataset": "disastervqa",
        "config": None,
        "experiment": experiment,
        "iterations": None,
        "memory_method": None,
        "eviction_policy": None,
        "reject_duplicates": None,
    })

    args.update(overrides)

    return SimpleNamespace(**args)


@pytest.mark.parametrize(
    "experiment, profile, reject_duplicates",
    [
        ("short5_qwen_memory", "minimal", False),
        ("short5_qwen_image_fix", "minimal_v2", False),
        ("short5_qwen_dedup", "minimal", True),
        ("short5_qwen_combined_fix", "minimal_v2", True),
    ],
)
def test_experiment_configuration(
    experiment, profile, reject_duplicates
):
    setup = runner.load_setup(make_args(experiment))

    assert setup["profile"] == profile
    assert setup["reject_duplicates"] is reject_duplicates
    assert setup["memory_agent"] == "qwen2-vl-7b"
    assert setup["memory_method"] == "agent"
    assert setup["eviction_policy"] == "oldest"
    assert setup["parent_selection"] == "best"
    assert setup["budget"] == 512
    assert setup["stream_length"] == 10
    assert setup["n_streams"] == 5
    assert setup["memory_strategy"] == "dynamic"
    assert setup["meta_harness"] == "dynamic"

    if experiment != "short5_qwen_memory":
        assert setup["streams_from"] == "qwen_run1"


def test_cli_enables_duplicate_rejection():
    setup = runner.load_setup(
        make_args(
            "short5_qwen_memory",
            reject_duplicates=True,
        )
    )

    assert setup["reject_duplicates"] is True


def test_cli_disables_duplicate_rejection():
    setup = runner.load_setup(
        make_args(
            "short5_qwen_combined_fix",
            reject_duplicates=False,
        )
    )

    assert setup["reject_duplicates"] is False


def test_fifo_rejects_duplicate_rejection():
    with pytest.raises(
        SystemExit,
        match="Duplicate rejection requires memory_method=agent",
    ):
        runner.load_setup(
            make_args(
                "short5_qwen_fifo",
                reject_duplicates=True,
            )
        )


def test_fifo_unchanged_by_default():
    setup = runner.load_setup(
        make_args("short5_qwen_fifo")
    )

    assert setup["memory_method"] == "fifo"
    assert setup["reject_duplicates"] is False


def test_invalid_duplicate_flag_rejected():
    with pytest.raises(
        SystemExit,
        match="Invalid reject_duplicates",
    ):
        runner.load_setup(
            make_args(
                "short5_qwen_memory",
                reject_duplicates="yes",
            )
        )


def test_new_profile_contains_image_marker():
    old_profile = runner.profile_files(
        "minimal", "disastervqa"
    )

    new_profile = runner.profile_files(
        "minimal_v2", "disastervqa"
    )

    old_frame = runner.read_cfg(
        old_profile["memory_frame"]
    )

    new_frame = runner.read_cfg(
        new_profile["memory_frame"]
    )

    assert "<<IMAGE>>" not in old_frame
    assert new_frame.count("<<IMAGE>>") == 1

    assert new_frame.replace(
        "<<IMAGE>>\n", ""
    ).strip() == old_frame.strip()

    for key in [
        "seed_strategy",
        "seed_harness",
        "strategy_frame",
        "harness_frame",
    ]:
        assert new_profile[key] == old_profile[key]


def test_runner_forwards_enabled_duplicate_flag(
    tmp_path, monkeypatch
):
    stream = {
        "stream_id": "test_stream",
        "n_steps": 1,
        "items": [{"item_id": "E01"}],
    }

    node = SimpleNamespace(
        node_id=0,
        dataset="disastervqa",
        budget=512,
        models={"profile": "minimal_v2"},
    )

    arch = Mock()
    arch.nodes = {0: node}
    arch.node_dir.return_value = tmp_path
    arch.strategy.return_value = "Test strategy"

    snapshots = [
        {"step": 1, "tokens": 0, "lines": []}
    ]

    agent_mock = Mock(return_value=snapshots)
    fifo_mock = Mock()

    monkeypatch.setattr(
        runner, "eval_streams", lambda node: [stream]
    )

    monkeypatch.setattr(
        runner, "run_memory_pass", agent_mock
    )

    monkeypatch.setattr(
        runner, "run_fifo_pass", fifo_mock
    )

    results = runner.memory_passes(
        arch,
        node,
        Mock(),
        Mock(),
        memory_method="agent",
        eviction_policy="oldest",
        reject_duplicates=True,
    )

    agent_mock.assert_called_once()

    assert agent_mock.call_args.kwargs[
        "reject_duplicates"
    ] is True

    assert agent_mock.call_args.kwargs[
        "eviction_policy"
    ] == "oldest"

    assert "<<IMAGE>>" in agent_mock.call_args.args[5]

    fifo_mock.assert_not_called()

    assert len(results) == 1
    assert results[0][2] == snapshots
