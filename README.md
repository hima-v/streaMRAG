# streaMRAG: Self-Improving Memory Agents for Streaming Multimodal Evidence
![streaMRAG pipeline](streamrag_pipeline.png)

An AI agent watches a long stream of images or video, one frame at a time, and can keep only a small written memory (512 tokens). Later, someone asks questions about what happened. **Can the agent learn by itself what is worth remembering?**

streaMRAG answers this with **recursive self-improvement (RSI)**: a second AI, the *meta-agent*, reads how the memory agent performed, rewrites the memory agent's instructions, and also rewrites its own instructions for making improvements. No model is retrained. Everything that improves is plain text.

*Course project, ECS 282 Advanced NLP, UC Davis (Fall 2026). Team: Hima Verma, Ketki Kulkarni, Shawn Bowser.*

---

## Why it matters

Robots, drones and emergency-response systems see far more than they can store. A fixed rule such as "keep the newest notes" throws away evidence that later turns out to matter. This project tests whether an agent can **discover a better memory policy on its own**, and whether a policy learned in one setting **transfers to a different one**.

## How it works

1. **Memory agent** (vision-language model, Qwen2-VL-7B) reads each image and edits a memory of short notes, each linked to the image it came from. It never sees the questions.
2. **Answering agent** (frozen) answers questions using only that memory, citing which notes it used, or says it doesn't know.
3. **Evaluator** (rules plus an LLM-as-a-judge) scores each answer for correctness, valid citations and appropriate abstention.
4. **Meta-agent** (NVIDIA Nemotron-Nano-12B-VL) reads the scores and failures, then rewrites both the memory strategy and its own improvement instructions. Every version is kept in an archive, and the loop repeats.

## Datasets

| Dataset | What it is | Our setup |
|---|---|---|
| **DisasterVQA** | Photos from real disasters (floods, fires, earthquakes, hurricanes) | 5 streams of 10 photos, 25 questions |
| **M3-Bench-Robot** | Long household-robot videos (~35 min each) | 5 videos as 2-minute keyframes, 50 questions: 21 hand-curated originals + 29 new questions we wrote and verified against the frames |

## Results

Score = share of questions answered correctly with valid evidence (0 to 1), at a 512-token memory budget.

| Method | DisasterVQA (25 q) | M3-Bench (50 q) |
|---|---|---|
| Keep newest notes (FIFO) | 0.28 | **0.23** |
| Best hand-written strategy | 0.40 (entity index) | 0.22 (rolling summary) |
| NLI fact memory (DeBERTa) | 0.16 | 0.19 |
| **Self-improved strategy (ours)** | **0.44** | 0.19 (v2) / **0.24** (v3) |
| Strategy transferred from the other dataset | 0.42 | 0.22 |

**Key findings**
- **Self-improvement matched or beat strong hand-written baselines** on disaster photos (0.44 vs 0.40), but gains were small and plateaued quickly.
- **Strategies transfer across domains.** A strategy evolved on disaster photos scored 0.21 on robot video *before any tuning*, better than 20 rounds of evolving from scratch there (0.19).
- **Grounding the agent in what it sees mattered most.** Redesigning how the memory agent reads each image nearly doubled the starting score (0.20 → 0.36) on the same questions.
- **Benchmark insight.** With one frame per 2 minutes and no audio, almost none of the original M3-Bench questions are answerable (at most 1 of 21 for any method). All the signal comes from our frame-grounded questions.
- Results are single runs on small evaluation sets (one question = 0.04 on DisasterVQA), so differences of one or two questions are within noise.

## Tech stack

**Python** · **PyTorch** · **Hugging Face Transformers** · **Qwen2-VL-7B** (memory, answering, judge) · **NVIDIA Nemotron-Nano-12B-v2-VL** (meta-agent) · **DeBERTa-v3** (natural language inference baseline) · **pytest** (150+ tests) · runs on a single 24 GB GPU (RTX 3090)

**Concepts:** recursive self-improvement, agentic memory, multimodal / vision-language models, LLM-as-a-judge evaluation, natural language inference, cross-domain transfer, token-budgeted context management

## Repository layout

```
scripts/       run_experiment.py (main loop), build_streams.py, download_data.py, visualize_run.py
src/streamrag/ memory agent, meta-agent, baselines (FIFO, NLI), evaluator, data loaders
configs/       prompts, experiment settings, curated M3-Bench questions
outputs/       archives of every experiment run (strategies, memory logs, scores)
tests/         unit tests (run with: python -m pytest tests -q)
docs/          reproduction guide and design notes
```

## Reproducing the experiments

See [docs/REPRODUCE.md](docs/REPRODUCE.md) for setup, data download and the exact commands (one 24 GB GPU, about 20 minutes per evolution step).

## Related work

Builds on Hyperagents and the Darwin Gödel Machine (self-improving agents), and compares against memory and context-compression ideas from StreamMeCo, VideoStir and CompAct. See the project report for full references.
