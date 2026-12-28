# Engineering pilot (not a paper result)

Date: 2026-12-29
Backends: Codex CLI (with `--ignore-user-config`, read-only sandbox, ephemeral
session) and Antigravity CLI (print mode, JSON output). Both are agentic
wrappers, not raw model APIs.
Models: Codex `gpt-6.1-sol`, Codex `gpt-5.6-sol`, Antigravity
`claude-sonnet-5-5-medium`.
Cases: `customer-progress-001`, `after-sales-001`, `xiaohongshu-001`.

This pilot checks the harness, role prompts, JSON handling, and rough cost. It
is not a controlled model experiment: both CLIs include their own system
instructions and tool policy. Claude Code was available but returned
"Insufficient account balance"; no raw model API key was configured.

## What ran

Each case was run with:

1. a single-agent prompt using the same source, scene profile, locks, forbidden
   items, and acceptance criteria; and
2. the current runtime's three-seat editorial team with the same task and an
   explicit contract.

Pre-fix files:

- `codex-gpt-6.1-sol.jsonl`
- `codex-gpt-5.6-sol.jsonl`
- `logs/` contains the prompts and responses that were logged at the time;
  logging was added after the first `gpt-6.1-sol` runs, so those earlier calls
  are missing from the prompt logs.

Post-fix spot check:

- `postfix-gpt-5.6-sol.jsonl`
- `logs/postfix-2026-12-29/`
- cases: `after-sales-001`, `xiaohongshu-001`

Antigravity second family:

- `agy-claude-sonnet-5-5-medium.jsonl`: first run; `after-sales-001` and
  `xiaohongshu-001` hit a report-rendering bug when reviewers returned string
  issues.
- `agy-claude-sonnet-5-5-medium-postfix.jsonl`: rerun of all three cases after
  the report fix; all three team runs completed with status `review`.
- logs: `logs/agy-2026-12-29/` and `logs/agy-postfix-2026-12-29/`.

## What the pre-fix pilot exposed

- The evidence seat vetoed legitimate repair tasks because the **draft** had
  contradictions or unsupported claims. A rewrite task should treat those as
  things to fix, not automatically as a reason to block the task.
- The editorial writer sometimes returned only the body for Xiaohongshu,
  omitting the title, cover text, tags, and other components required by the
  scene profile. The single-agent baseline returned the full package.
- Automatic scores were identical for some baseline/team pairs, or favored the
  team because it kept an exact lock string. String-level lock matching does
  not measure semantic fact preservation, and these scores are not human
  judgments.
- Antigravity reviewers sometimes returned `issues` as strings; the report
  builder assumed mappings and crashed. `runtime/report.py` now normalizes
  both forms.

## Fixes validated by the post-fix spot check

The runtime prompts now distinguish draft defects from missing evidence and
require complete scene deliverables. In the `after-sales-001` post-fix run,
the team status moved from `reject` to `review`, and the team preserved the
locked facts. In both post-fix cases the team delivered the full scene
package (title, cover text, body, and social components where applicable).

These cases are a debugging check, not evidence that the method is better.
The next run must freeze the prompts, rerun the full pilot, use controlled
model access (or report the wrapper as part of the system), and add blind
human evaluation.

## Files and limits

- Model outputs in this directory are synthetic-case artifacts, not personal
  data.
- Token counts come from each CLI's own report and are not a complete cost
  ledger for a team run (the recorded value is the last call's report for
  Codex, and the Antigravity call usage for Agy).
- The pilot is too small for statistical claims and has no human raters.
