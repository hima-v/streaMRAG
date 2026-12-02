"""Fixed-strategy baselines: an experiment may start its root node from a chosen strategy file (`seed_strategy`)."""
from types import SimpleNamespace

import pytest

from scripts import run_experiment as runner
from streamrag.config import CONFIG_DIR

BASELINES = {
    "short5_qwen_nli_prompt": "strategies/seeds/nli_prompt.md",
    "short5_qwen_entity_index": "strategies/seeds/entity_index.md",
    "short5_qwen_rolling_summary": "strategies/seeds/rolling_summary.md",
}


def _args(**kw):
    base = {k: None for k in runner.OVERRIDABLE}
    base.update(dataset="disastervqa", config=None, experiment=None, iterations=None,
                memory_method=None, eviction_policy=None)
    base.update(kw)
    return SimpleNamespace(**base)


def test_without_seed_strategy_profile_seed_is_used():
    pf = runner.seed_files({"profile": "minimal", "dataset": "disastervqa"})
    assert pf["seed_strategy"] == "strategies/seeds/minimal.md"
    assert pf["seed_harness"] == "meta/minimal.md"


def test_seed_strategy_replaces_only_the_strategy():
    pf = runner.seed_files({"profile": "minimal", "dataset": "disastervqa",
                            "seed_strategy": "strategies/seeds/nli_prompt.md"})
    assert pf["seed_strategy"] == "strategies/seeds/nli_prompt.md"
    assert pf["seed_harness"] == "meta/minimal.md"
    assert pf["memory_frame"] == "memory/frame_minimal.txt"   # same harness as the evolving archives


def test_missing_seed_strategy_fails_early():
    with pytest.raises(SystemExit, match="seed_strategy not found"):
        runner.seed_files({"profile": "minimal", "dataset": "disastervqa",
                           "seed_strategy": "strategies/seeds/does_not_exist.md"})


@pytest.mark.parametrize("experiment, seed", sorted(BASELINES.items()))
def test_baseline_experiments_are_fixed_and_point_at_existing_seeds(experiment, seed):
    setup = runner.load_setup(_args(experiment=experiment))
    assert setup["seed_strategy"] == seed
    assert (CONFIG_DIR / seed).is_file()
    assert setup["memory_strategy"] == "fixed" and setup["meta_harness"] == "fixed"
    assert setup["memory_method"] == "agent" and setup["memory_agent"] == "qwen2-vl-7b"
    assert setup["budget"] == 512 and setup["stream_length"] == 10 and setup["n_streams"] == 5


def test_cli_override_of_seed_strategy():
    setup = runner.load_setup(_args(experiment="short5_qwen_nli_prompt",
                                    seed_strategy="strategies/seeds/entity_index.md"))
    assert setup["seed_strategy"] == "strategies/seeds/entity_index.md"


def test_strategy_seeds_fit_the_strategy_word_cap():
    cap = runner.load_yaml("eval")["memory_agent"]["max_strategy_words"]
    for seed in BASELINES.values():
        assert len((CONFIG_DIR / seed).read_text().split()) <= cap, seed
