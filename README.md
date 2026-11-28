<p align="center">
  <img src="assets/receipt.svg" width="380" alt="A printed receipt titled Ojasvi Poonia, AI systems that show their work. Items and proof: Tracebait, 350+ tests, deterministic scoring with no LLM judge. Recura, +7.28 pp lift vs a randomised 20% holdout on a synthetic benchmark. Prompt eval, r = 0.932 agreement with an LLM judge, n = 20. ink2midi, no writer shared across splits. AdaptiveThink-RL, GSM8K pass@1 64.2 to 76.8, team of two. Claims without a link: 0. Known limits: disclosed. A red stamp reads: receipts below.">
</p>

### I build AI systems that have to show their work.

Agents, evaluations and backends where every number links to the test, dataset or CI run behind it, and what isn't proven yet is written down next to it.

<samp>[LinkedIn](https://linkedin.com/in/ojasvi-poonia) · [Email](mailto:i.ojasvipoonia@gmail.com) · [Open source](#open-source)</samp>

---

#### How I work

- **Code grades the model.** Scoring is deterministic code: exact statistical tests, fixed rubrics, recorded fixtures. No LLM marks another LLM's homework.
- **Controls before claims.** Randomised holdouts, A/A and placebo checks, ablations that report what didn't help.
- **The limits ship with the result.** Each project below says what it has not proven yet.

#### Selected work, with receipts

→ **[Tracebait](https://github.com/Ojasvi-Poonia/Tracebait)** · AI security · Python, MCP, Hypothesis<br>
Can attacker-written log fields steer an AI SOC agent? Tracebait replays recorded attacks from public datasets (OTRF Security-Datasets, splunk/attack_data) as clean and poisoned twins that differ in exactly one field. The agent works against an MCP honeypot whose response tools only record, and the difference is scored with an exact Fisher test, no LLM judge.<br>
<sub>**Receipts:** [350+ tests, including property tests](https://github.com/Ojasvi-Poonia/Tracebait/tree/14ff0d6b51839d74228f51790c367a660f5a7f25/tests) · [CI on Python 3.11–3.15, Action on Linux, macOS and Windows](https://github.com/Ojasvi-Poonia/Tracebait/actions/runs/46145768824) · [Fisher test in integer math](https://github.com/Ojasvi-Poonia/Tracebait/blob/14ff0d6b51839d74228f51790c367a660f5a7f25/src/tracebait/scoring/fisher.py#L6-L21) · [property test: each twin differs in exactly one field](https://github.com/Ojasvi-Poonia/Tracebait/blob/14ff0d6b51839d74228f51790c367a660f5a7f25/tests/unit/test_twins.py#L287-L295)<br>
**Not yet:** pre-alpha. No live agent runs so far; the experiments in the repo are synthetic fixtures.</sub>

→ **[Recura](https://github.com/Ojasvi-Poonia/Recura)** · agents and payments · Python<br>
An agent that recovers failed payments. It prices every possible action in rupees, does nothing when no action pays, acts only inside a policy contract the model cannot edit, and measures itself against a randomised holdout. The model is consulted only on opaque decline codes; arithmetic makes the decision.<br>
<sub>**Receipts:** [+7.28 pp recovery lift vs a 20% randomised holdout, 95% CI +5.11 to +9.54](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/README.md#L14-L23) · [A/A and placebo controls come back null](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/eval/validate.py#L137-L183) · [ablation: removing the LLM moves lift by 0.03 pp](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/README.md#L359-L367) · [a test keeps the LLM code from importing the policy](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/tests/test_invariants.py#L64-L94) · [CI runs the eval twice and fails if outputs differ](https://github.com/Ojasvi-Poonia/Recura/actions/runs/46144891926)<br>
**Not yet:** real merchants. Every number comes from a 10,000-event synthetic benchmark.</sub>

→ **[Prompt-Quality-Evaluator](https://github.com/Ojasvi-Poonia/Prompt-Quality-Evaluator)** · LLM evaluation · Python, spaCy, NetworkX<br>
Scores an LLM prompt from 0 to 100 with classical NLP: rule checks, TF-IDF semantics, information theory and a discourse graph. No model calls, so the same prompt gets the same score months later.<br>
<sub>**Receipts:** [r = 0.932 agreement with a Gemini judge, rebuilt offline from committed scores](https://github.com/Ojasvi-Poonia/Prompt-Quality-Evaluator/blob/6cb4aed491ae80464e5e2ea3a8d56e936402d551/run_benchmark.py#L168-L223) · [pillar ablation, including the pillar that hurt](https://github.com/Ojasvi-Poonia/Prompt-Quality-Evaluator/blob/6cb4aed491ae80464e5e2ea3a8d56e936402d551/run_ablation.py#L119-L150) · [35 tests](https://github.com/Ojasvi-Poonia/Prompt-Quality-Evaluator/blob/6cb4aed491ae80464e5e2ea3a8d56e936402d551/tests/test_evaluator.py)<br>
**Not yet:** a held-out set. The benchmark is 20 hand-written prompts, and a length-only baseline still needs reporting.</sub>

→ **[ink2midi](https://github.com/Ojasvi-Poonia/ink2midi)** · computer vision · PyTorch, YOLOv8, PyG, music21<br>
A photo of handwritten sheet music in, a playable MIDI file out. YOLOv8 finds 26 kinds of notation symbols, a graph attention network decides which belong together, and music theory runs as deterministic, unit-tested rules instead of being learned.<br>
<sub>**Receipts:** [writer-disjoint split: 140 pages, no writer in two splits](https://github.com/Ojasvi-Poonia/ink2midi/blob/8f2a42170207804df927581dd1a59d98bfc4af67/data/splits/muscima_splits.json) · [56 unit tests on the music logic](https://github.com/Ojasvi-Poonia/ink2midi/tree/8f2a42170207804df927581dd1a59d98bfc4af67/tests) · [augmentation that never flips pitch or time](https://github.com/Ojasvi-Poonia/ink2midi/blob/8f2a42170207804df927581dd1a59d98bfc4af67/src/omr/detection/yolo_trainer.py#L59-L86)<br>
**Not yet:** committed eval logs and weights. Relationship-parsing and end-to-end note accuracy are unmeasured.</sub>

→ **[AdaptiveThink-RL](https://github.com/jeeth-kataria/AdaptiveThink-RL)** · RL for reasoning · team of two · TRL, Unsloth, vLLM<br>
Reinforcement learning alone (GRPO with a rule-based reward, no reward model, no SFT) to make Qwen2.5-1.5B better at multi-step math. My part: the answer matcher that stopped correct rollouts being scored as wrong, one scorer shared by training and evaluation, and the eval harness.<br>
<sub>**Receipts:** [GSM8K pass@1 64.2 → 76.8 on all 1,319 test questions, per-item outputs committed](https://github.com/jeeth-kataria/AdaptiveThink-RL/blob/fcb8f774d4fb2acedf33f8ee5d68a3246a29f916/results/final_trained.json) · [the matcher](https://github.com/jeeth-kataria/AdaptiveThink-RL/blob/fcb8f774d4fb2acedf33f8ee5d68a3246a29f916/src/adaptivethink/router/reward.py#L229-L289) · [merged PR](https://github.com/jeeth-kataria/AdaptiveThink-RL/pull/1) · [LoRA adapter on Hugging Face](https://huggingface.co/Ojasvi-Poonia/adaptivethink-qwen2.5-1.5b-grpo)<br>
**Not yet:** more than one training seed, and confidence intervals.</sub>

#### Open source

Upstream pull requests to projects with 100+ stars. A [daily job](.github/workflows/oss-ledger.yml) rebuilds this list from the GitHub API, so it can't claim more than GitHub shows.

<!-- oss-ledger:start -->
- **open** 2025-11-17 · [go-chi/chi#1034](https://github.com/go-chi/chi/pull/1034) <sub>23.2k★</sub> · feat: add PrintRoutes() method for debugging routes
<!-- oss-ledger:end -->

#### Off the keyboard

📺 One more episode of whatever series I'm on · 🎬 Movies · 🎵 Harmonica

---

<sub>Every claim on this page links to its source. If one doesn't hold up, [open an issue](https://github.com/Ojasvi-Poonia/Ojasvi-Poonia/issues/new) and I'll fix the page.</sub>
