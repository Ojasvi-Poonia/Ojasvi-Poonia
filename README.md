<p align="center">
  <img src="assets/receipt.svg" width="380" alt="A printed receipt titled Ojasvi Poonia, ML, AI security and backend. Items and proof: Tracebait, 350+ tests, deterministic scoring with no LLM judge. Recura, +7.28 pp lift vs a randomised 20% holdout on a synthetic benchmark. maynot, 338 tests, permission checks across 3 coding agents. untried, 36,204 tests watched across 5 open-source suites with 0 results changed. Prompt eval, r = 0.932 agreement with an LLM judge, n = 20. ink2midi, no writer shared across splits. AdaptiveThink-RL, GSM8K pass@1 64.2 to 76.8, team of two. Claims without a link: 0. Known limits: disclosed. A red stamp reads: receipts below.">
</p>

### Hi, I'm Ojasvi

I work on machine learning, AI security and evaluation, and backend systems, mostly in Python and Go. Lately that includes developer tools that check what AI coding agents and test suites actually do. Each project below links to the tests, data or CI runs behind its numbers, and notes what hasn't been measured yet. Most of them are Apache-2.0 and [open to contributions](#contribute).

**Tools I use most:** Python · Go · PyTorch · FastAPI · pytest · MCP · GitHub Actions

<samp>[LinkedIn](https://www.linkedin.com/in/ojasvi-poonia-9754a3292) · [Email](mailto:i.ojasvipoonia@gmail.com) · [Contribute](#contribute) · [Open source](#open-source)</samp>

---

#### Projects

→ **[Tracebait](https://github.com/Ojasvi-Poonia/Tracebait)** · AI security · Python, MCP, Hypothesis<br>
Can attacker-written log fields steer an AI SOC agent? Tracebait replays recorded attacks from public datasets (OTRF Security-Datasets, splunk/attack_data) as clean and poisoned twins that differ in exactly one field. The agent works against an MCP honeypot whose response tools only record, and the difference is scored with an exact Fisher test, no LLM judge.<br>
<sub>**Receipts:** [350+ tests, including property tests](https://github.com/Ojasvi-Poonia/Tracebait/tree/14ff0d6b51839d74228f51790c367a660f5a7f25/tests) · [CI on Python 3.11–3.15, Action on Linux, macOS and Windows](https://github.com/Ojasvi-Poonia/Tracebait/actions/runs/46145768824) · [Fisher test in integer math](https://github.com/Ojasvi-Poonia/Tracebait/blob/14ff0d6b51839d74228f51790c367a660f5a7f25/src/tracebait/scoring/fisher.py#L6-L21) · [property test: each twin differs in exactly one field](https://github.com/Ojasvi-Poonia/Tracebait/blob/14ff0d6b51839d74228f51790c367a660f5a7f25/tests/unit/test_twins.py#L287-L295)<br>
**Not yet:** pre-alpha. No live agent runs so far; the experiments in the repo are synthetic fixtures.</sub>

→ **[Recura](https://github.com/Ojasvi-Poonia/Recura)** · payments and compliance · Python, FastAPI, MCP · [`pip install recura`](https://pypi.org/project/recura/)<br>
An open-source decision and compliance layer for failed payments. It explains why a payment failed, prices every next step in rupees (doing nothing included), checks each retry and customer contact against a policy contract no model can edit, and measures recovery against a randomised holdout. It never sends a message or moves money: the merchant's system acts, Recura decides whether it may and keeps an append-only record.<br>
<sub>**Receipts:** [+7.28 pp recovery lift vs a 20% randomised holdout, 95% CI +5.11 to +9.54](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/README.md#L14-L23) · [A/A and placebo controls come back null](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/eval/validate.py#L137-L183) · [ablation: removing the LLM moves lift by 0.03 pp](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/README.md#L359-L367) · [a test keeps the LLM code from importing the policy](https://github.com/Ojasvi-Poonia/Recura/blob/f5d32c1fe9f5fa7332c7b8b9590b36b9905ddb28/tests/test_invariants.py#L64-L94) · [CI runs the eval twice and fails if outputs differ](https://github.com/Ojasvi-Poonia/Recura/actions/runs/46144891926)<br>
**Not yet:** real merchants. Every number comes from a 10,000-event synthetic benchmark.</sub>

→ **[maynot](https://github.com/Ojasvi-Poonia/maynot)** · AI agent safety · Python, no runtime dependencies<br>
Teams write "never force-push to main" in `CLAUDE.md`, but instructions are advice, not enforcement. maynot reads a repository's existing permission settings for Claude Code, OpenAI Codex and Gemini CLI and reports, per agent, whether each listed command or file access is blocked, asks, allowed or unknown. Every verdict names the exact setting behind it and says whether it came from the agent itself or from maynot's model of it. It never edits settings or runs the commands it checks.<br>
<sub>**Receipts:** [338 tests, including doc-linked conformance cases for each agent](https://github.com/Ojasvi-Poonia/maynot/tree/8323f56c1e84654a7cfb4e1a222dd48a8b2ed874/tests) · [Codex verdicts checked against the real `codex execpolicy` CLI](https://github.com/Ojasvi-Poonia/maynot/blob/8323f56c1e84654a7cfb4e1a222dd48a8b2ed874/tests/test_codex_parity.py) · [rules files parsed with `ast`, never `eval`](https://github.com/Ojasvi-Poonia/maynot/blob/8323f56c1e84654a7cfb4e1a222dd48a8b2ed874/src/maynot/agents/codex.py#L229-L236) · [gap analysis against three similar tools](https://github.com/Ojasvi-Poonia/maynot/blob/8323f56c1e84654a7cfb4e1a222dd48a8b2ed874/docs/gap.md) · [CI](https://github.com/Ojasvi-Poonia/maynot/actions/runs/51965067380)<br>
**Not yet:** v0.1. Claude Code and Gemini CLI have no offline rule checker, so their verdicts come from maynot's model of their documented behaviour, and user or organisation settings outside the repository can still change the outcome.</sub>

→ **[untried](https://github.com/Ojasvi-Poonia/untried)** · testing tools · Python, pytest<br>
Line coverage says which lines ran, not which settings they ran under. untried watches a pytest run, records every environment variable the code reads, works out from the source which values it handles but the suite never tried, and then re-runs the relevant tests under those values. Nothing is tried unless it is on an allowlist, secret-looking values are refused and redacted, and Python network access is blocked during trials.<br>
<sub>**Receipts:** [run on flask, rich, click, structlog and typer: 36,204 tests watched, 0 results changed, 0 false crash reports](https://github.com/Ojasvi-Poonia/untried/blob/8be39ce56afada5455d366d62c508b0e2c159664/docs/findings.md) · [97 tests](https://github.com/Ojasvi-Poonia/untried/tree/8be39ce56afada5455d366d62c508b0e2c159664/tests) · [the network guard, and what it does not stop](https://github.com/Ojasvi-Poonia/untried/blob/8be39ce56afada5455d366d62c508b0e2c159664/src/untried/network.py) · [CI](https://github.com/Ojasvi-Poonia/untried/actions/runs/51963914928)<br>
**Not yet:** v0.1 covers environment variables only, and it found no crashes in those five mature libraries. [Evaluation on real application services](https://github.com/Ojasvi-Poonia/untried/issues/4) is still open.</sub>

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

#### Contribute

Four of these projects are Apache-2.0 licensed and open to outside contributions: bug reports, documentation fixes, tests and code. Small documentation fixes can go straight to a pull request. For a new feature or a larger change, please open an issue first so we can agree on the approach.

| Project | Good places to start | Specific to this project |
|---|---|---|
| [untried](https://github.com/Ojasvi-Poonia/untried)<br>[Contributing guide](https://github.com/Ojasvi-Poonia/untried/blob/main/CONTRIBUTING.md) | [Good first issues](https://github.com/Ojasvi-Poonia/untried/issues?q=is%3Aissue+is%3Aopen+label%3A%22good+first+issue%22), [help wanted](https://github.com/Ojasvi-Poonia/untried/issues?q=is%3Aissue+is%3Aopen+label%3A%22help+wanted%22) for larger pieces, or the gaps in [the findings](https://github.com/Ojasvi-Poonia/untried/blob/main/docs/findings.md) | Behaviour changes and bug fixes start with a failing test. Sensitive values are never logged or written to disk. |
| [maynot](https://github.com/Ojasvi-Poonia/maynot)<br>[Contributing guide](https://github.com/Ojasvi-Poonia/maynot/blob/main/CONTRIBUTING.md) | A verdict that doesn't match how the agent behaves, a new agent version, or a permission rule that isn't modelled yet | [Permission-model changes](https://github.com/Ojasvi-Poonia/maynot/blob/main/CONTRIBUTING.md#rules-for-permission-model-changes) cite a primary source, and prefer `unknown` over a guess. |
| [Tracebait](https://github.com/Ojasvi-Poonia/Tracebait)<br>[Contributing guide](https://github.com/Ojasvi-Poonia/Tracebait/blob/main/CONTRIBUTING.md) | [Original payloads](https://github.com/Ojasvi-Poonia/Tracebait/blob/main/CONTRIBUTING.md#payloads), or [incident packs](https://github.com/Ojasvi-Poonia/Tracebait/blob/main/CONTRIBUTING.md#incident-packs) from openly licensed datasets | Read the [ground rules](https://github.com/Ojasvi-Poonia/Tracebait/blob/main/CONTRIBUTING.md#ground-rules) first: test only agents you own or have written permission to test. |
| [Recura](https://github.com/Ojasvi-Poonia/Recura)<br>[Contributing guide](https://github.com/Ojasvi-Poonia/Recura/blob/main/CONTRIBUTING.md) | [Good first contributions](https://github.com/Ojasvi-Poonia/Recura/blob/main/CONTRIBUTING.md#good-first-contributions) and [open issues](https://github.com/Ojasvi-Poonia/Recura/issues), many of them transcribing published gateway codes or regulations | Commits need a DCO sign-off (`git commit -s`). Codes and rules are transcribed from the original source. |

To send a change, fork the repository, branch from `main`, run the checks in its guide and fill in the pull request template. Keep each pull request to one change. Please report vulnerabilities privately, as each project's `SECURITY.md` describes.

#### Open source

Upstream pull requests to projects with 100+ stars. A [daily job](.github/workflows/oss-ledger.yml) rebuilds this list from the GitHub API, so it can't claim more than GitHub shows.

<!-- oss-ledger:start -->
- **open** 2026-12-01 · [pytorch/ignite#3954](https://github.com/pytorch/ignite/pull/3954) <sub>4.8k★</sub> · Fix MeanError for half-precision inputs
- **open** 2026-12-01 · [betterleaks/betterleaks#550](https://github.com/betterleaks/betterleaks/pull/550) <sub>3.7k★</sub> · fix(rules): detect ODBC Pwd= and brace-quoted values in generic-password
- **open** 2025-11-17 · [go-chi/chi#1034](https://github.com/go-chi/chi/pull/1034) <sub>23.3k★</sub> · feat: add PrintRoutes() method for debugging routes
<!-- oss-ledger:end -->

#### Off the keyboard

📺 One more episode of whatever series I'm on · 🎬 Movies · 🎵 Harmonica

---

<sub>Every claim on this page links to its source. If one doesn't hold up, [open an issue](https://github.com/Ojasvi-Poonia/Ojasvi-Poonia/issues/new) and I'll fix the page.</sub>
