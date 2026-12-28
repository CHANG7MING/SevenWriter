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
- Backends: Codex CLI and Antigravity CLI. Both are wrappers around agentic
  CLIs, not pinned raw model APIs. They are useful for checking the pipeline;
  they are not the final controlled experimental backend. Claude Code
  currently reports insufficient balance, and there is no raw API key in the
  environment. Antigravity is signed in and provides Claude Sonnet 5.5.

The pre-fix run found two prompt-contract issues (evidence veto scope and
incomplete scene deliverables). Those prompts were corrected and spot-checked
with `after-sales-001` and `xiaohongshu-001`; see
[`../pilot/README.md`](../pilot/README.md).

## Second family via Antigravity

```shell
python3 paper/experiments/run_pilot.py \
  --backend agy \
  --models claude-sonnet-5-5-medium \
  --output paper/pilot/agy-claude-sonnet-5-5-medium-postfix.jsonl \
  --run-label agy-postfix-2026-12-29
```

The first Antigravity run exposed a report-rendering bug: reviewers returned
issues as strings, while the reporter assumed objects. `runtime/report.py` now
accepts both. The post-fix rerun covers all three pilot cases with team status
`review`.

## Run

```shell
python3 paper/experiments/run_pilot.py \
  --models gpt-6.1-sol \
  --output paper/pilot/codex-gpt-6.1-sol.jsonl \
  --run-label rerun-2026-12-29
```

Each line is one case × model with two systems. It includes prompts only
through the existing runtime calls; it does not record hidden chain-of-thought.
Outputs are stored with token counts reported by the selected CLI where
available.

## Before citing results

The pilot uses a small, synthetic subset and an agentic CLI wrapper. It cannot
support claims about SevenWriter's general effectiveness. The paper must use
a controlled raw-model backend, more cases, and blind human evaluation.
