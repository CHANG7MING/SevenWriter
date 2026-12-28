<p align="center">
  <img src="./assets/readme/hero.svg" width="100%" alt="SevenWriter: a writer checks sources, writes for the scene, and receives an independent review">
</p>

<p align="center">
  English · <a href="./README.md">中文</a>
</p>

<p align="center">
  <strong>SEVENWRITER</strong><br>
  A Chinese writing, rewriting, diagnosis, and editorial quality-control Skill for AI agents
</p>

<p align="center">
  <code>npx skills add CHANG7MING/SevenWriter --skill seven-writer</code>
</p>

<p align="center">
  <a href="https://github.com/CHANG7MING/SevenWriter"><b>⭐ Star SevenWriter</b></a>
  · If it saves one bad rewrite, a star helps
</p>

<p align="center">
  <a href="./SKILL.md">Skill specification</a> ·
  <a href="./references/editorial-team.md">Three-seat editorial team</a> ·
  <a href="./references/scoring-rubric.md">Scoring rubric</a> ·
  <a href="./examples/README.md">Examples</a> ·
  <a href="./benchmarks/quality/">Quality cases</a> ·
  <a href="https://www.skills.sh/chang7ming/sevenwriter">skills.sh</a>
</p>

<p align="center">
  <a href="https://github.com/CHANG7MING/SevenWriter/actions/workflows/ci.yml"><img src="https://github.com/CHANG7MING/SevenWriter/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <img src="https://img.shields.io/badge/license-MIT-171817?style=flat-square&labelColor=f5f5f0&color=171817" alt="MIT license" />
  <img src="https://img.shields.io/badge/runtime-Python%203.9%2B-171817?style=flat-square&labelColor=6d91bd&color=171817" alt="Python 3.9 or later" />
  <img src="https://img.shields.io/badge/format-SKILL.md-171817?style=flat-square&labelColor=8069a5&color=171817" alt="Skill format: SKILL.md" />
  <a href="https://www.skills.sh/chang7ming/sevenwriter"><img src="https://img.shields.io/badge/skills.sh-seven--writer-171817?style=flat-square&labelColor=fbbf24&color=171817" alt="skills.sh listing" /></a>
</p>

SevenWriter treats writing as a quality-control process, not synonym replacement or detector evasion. It first locks facts, numbers, names, citations, links, and commitments, then works on structure, tone, rhythm, and style. It can rewrite existing copy or draft from source material when the brief is still unclear.

The workflow is consistent across tasks: **content contract → rubric-based evaluation → scene-specific review**. It does not apply one yardstick to every text. A rewrite is scored on style achievement, content preservation, and natural flow; a from-scratch draft replaces “source preservation” with source basis, goal achievement, and boundaries for new claims. Academic writing has separate checks for attribution, claim strength, citation practice, and target-journal requirements, so unresolved issues are not hidden by an average score.

> The Chinese [`README.md`](./README.md) is the canonical, more detailed guide. This page is a condensed English overview.

## What it is for

SevenWriter is a directory-style Skill for agents. Its core is `SKILL.md`, `profiles/`, `references/`, and the standard-library Python runtime. It is designed for:

- customer follow-ups, support, refunds, logistics, and interview replies
- email, short messages, community notices, and social posts
- product pages, websites, newsletters, and long-form articles
- Xiaohongshu posts, short-video scripts, and conversational broadcast copy
- SEO/GEO pages, blogs, podcasts, weekly reports, PPT content, and speeches
- Markdown, Word documents, cross-section consistency checks, and academic writing
- copyediting, formality adjustment, readability, consistency, and controlled colloquialism

The same sentence can be “natural” in a client email, a friend’s feed, and a lecture, yet fail task fit in the other two. SevenWriter therefore treats factuality, scene fit, and reader action as separate checks rather than a single style preference.

## Nine-layer workflow

1. Confirm task intent, audience, channel, purpose, register, length, and output format.
2. Build a content contract: LOCK, SOFT LOCK, PRESERVE, editable items, and unknowns.
3. Diagnose writing signals at FAIL / WARN / INFO levels.
4. Load only the relevant scene profiles and applicable capability rules.
5. Match an author’s style from samples, without copying unique wording or adding facts.
6. Generate the minimum useful set of candidates.
7. Score seven dimensions with evidence, deductions, and improvement conditions.
8. Repair the selected candidate and record each change.
9. Check long documents for terminology, numbers, citations, links, heading hierarchy, and conclusion consistency.

The scripts locate, record, and repeat checks. The agent still decides whether a rule hit is a real problem in context. A pattern match is evidence, not an automatic deletion instruction.

## Three-seat editorial team

Every scene uses the same three seats, with smaller candidate counts for short tasks:

1. **Evidence check** builds the evidence pack: confirmed facts, unknowns, locked items, and sources to verify.
2. **Scene writer** is the only body writer and records what changed.
3. **Independent final review** uses a fresh context, does not see the writer’s strategy or self-scores, and gives a publish/send recommendation.

The seats carry 30% / 20% / 50% of the editorial score, which is folded into the overall rubric at a 30% weight. Critical fact, ethics, compliance, or contract violations can veto the result; averaging cannot cancel them. Short messages reduce candidates and report length, not review seats. When the user only asks for diagnosis, the writer does not modify the draft.

## Scoring

| Dimension | Weight | Core question |
| --- | ---: | --- |
| Fact preservation | 25 | Were facts, numbers, names, citations, and commitments preserved? |
| Scene fit | 20 | Is this right for the reader, channel, and action? |
| Naturalness | 20 | Does it read like a real person in this situation? |
| Information density | 15 | Does each paragraph advance information instead of repeating or inflating? |
| Style match | 10 | Does it follow the author sample or the stated register? |
| Readability | 5 | Are sentence load, hierarchy, and references clear? |
| Pattern risk | 5 | Are there mechanical parallelisms, empty transitions, or repeated patterns? |

Reports explain each score with reasons, evidence, deductions, and conditions for improvement, and produce a location-based revision table. GPTZero and similar tools are external, low-weight signals; they are not a truth source, an acceptance threshold, or a score to optimize.

## Install

SevenWriter needs Python 3.9+ for its scripts, with no third-party runtime dependencies.

The recommended path is the Skills CLI (requires Node.js), which detects your host and links the skill:

```shell
npx skills add CHANG7MING/SevenWriter --skill seven-writer
```

Or clone and install manually:

```shell
git clone https://github.com/CHANG7MING/SevenWriter.git
cd SevenWriter
python3 scripts/sevenwriter.py install --target <your host's skills/seven-writer directory>
```

The install target must not exist or must be empty. SevenWriter does not guess host paths and does not overwrite an existing Skill. You can also ask an agent to read `SKILL.md` directly without copying the scripts.

Host integration, generation backends, and URL fetching are documented in [`references/host-integration.md`](./references/host-integration.md).

## Quick use

After installation, describe the material, purpose, and what must be preserved:

- “Use SevenWriter to optimize this article for SEO; preserve headings, links, numbers, and keywords.”
- “Write a WeChat article from these materials. Do not invent unknown facts; list open questions first.”
- “Diagnose this speech without rewriting it. Show the location, cause, and suggested fix.”

Full tasks return a final copy, a detailed review report, a revision plan, and an execution record.

## Validation

- 21 runtime tests pass.
- 25 top-level scene quality cases pass structure validation.
- 230 smoke cases run and are scored.
- CI runs the checks on Python 3.9–3.14.

```shell
python3 -m unittest discover -s tests -v
python3 benchmarks/quality/validate_quality_cases.py
python3 scripts/sevenwriter.py benchmark benchmarks/smoke/cases.jsonl --output /tmp/sevenwriter-smoke.json
```

## Design boundaries

- Do not fake “human feel” with typos, obscure words, random sentence lengths, or meaningless colloquialisms.
- Do not mechanically delete polite language; judge it by relationship, channel, and purpose.
- Do not present predictions as guarantees or invented experience as fact.
- Do not predict authorship or promise to pass any AI detector.
- Benchmarks are synthetic regression fixtures; they do not replace real, redacted cases.

Security and privacy notes are in [`SECURITY.md`](./SECURITY.md). Contributions are welcome; read [`CONTRIBUTING.md`](./CONTRIBUTING.md) before opening a pull request.

The research proposal and paper roadmap are in [`paper/README.md`](./paper/README.md) and [`paper/PROPOSAL.md`](./paper/PROPOSAL.md).

## License

SevenWriter’s original content is released under the [MIT License](./LICENSE). External websites, papers, and open-source projects are research references only; their content and trademarks remain with their respective owners.

If SevenWriter helps your writing or agent workflow, a star or a concrete failure case in Issues helps decide how fast the public experiments and scene rules improve.
