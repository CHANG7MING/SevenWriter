# Experiments

This directory holds the paper harness. The first implementable step is a
small **engineering pilot**, not a final result.

## Current pilot

- System A: one strong single-agent prompt using the same task, source, locks,
  forbidden items, acceptance criteria, and scene profile.
- System B: the current SevenWriter runtime's three-seat editorial workflow
  (`runtime.team`), with the same task and an explicit contract built from the
  case's locks.
- Cases: `customer-progress-001`, `after-sales-001`, `xiaohongshu-001`.
- Backend: Codex CLI. This is a wrapper around an agentic CLI, not a raw,
  pinned model API. It is useful for checking the pipeline; it is not the
  final experimental backend. Claude Code currently reports insufficient
  balance, and there is no raw API key in the environment.

The pre-fix run found two prompt-contract issues (evidence veto scope and
incomplete scene deliverables). Those prompts were corrected and spot-checked
with `after-sales-001` and `xiaohongshu-001`; see
[`../pilot/README.md`](../pilot/README.md).

## Run

```shell
python3 paper/experiments/run_pilot.py \
  --models gpt-6.1-sol \
  --output paper/pilot/codex-gpt-6.1-sol.jsonl \
  --run-label rerun-2026-12-29
```

Each line is one case × model with two systems. It includes prompts only
through the existing runtime calls; it does not record hidden chain-of-thought.
Outputs are stored with token counts reported by the Codex CLI where available.

## Before citing results

The pilot uses a small, synthetic subset and an agentic CLI wrapper. It cannot
support claims about SevenWriter's general effectiveness. The paper must use
a controlled raw-model backend, more cases, and blind human evaluation.
