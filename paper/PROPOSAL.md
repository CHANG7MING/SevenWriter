# SevenWriter: Contract-First Multi-Agent Editorial Review for Chinese Writing

**Status:** Research proposal, 2026-12-29. A small engineering pilot has been run with Codex and Antigravity CLI wrappers; see [`pilot/README.md`](./pilot/README.md). It is not a controlled experiment, and no human evaluation or paper draft exists yet.

## Working abstract

Chinese writing assistants can produce fluent text, but fluency does not by itself preserve facts, respect scene constraints, avoid unnecessary edits, or produce evidence that a reviewer can inspect. We study **scene-conditioned writing quality control**: given a source text, a writing task, and explicit constraints, a system must decide whether to retain, edit, or rewrite, while keeping the result factually faithful and appropriate for the reader and channel. We propose SevenWriter, a contract-first multi-agent editorial workflow in which an evidence seat, a scene writer, and an independent final reviewer work from shared locks and acceptance criteria, with evidence-based vetoes and a rubric-driven repair loop. We plan to evaluate it against strong single-agent and multi-agent baselines on a curated Chinese writing benchmark covering light rewrite, deep rewrite, diagnosis, and creation. The primary outcome will be blind human acceptance; secondary outcomes include fact preservation, constraint satisfaction, scene fit, unnecessary edits, and cost. The contribution is not "a better prompt": it is a testable account of when independent editorial review improves writing quality and when it fails.

## 1. Problem and motivation

Writing assistance is usually evaluated on a single quality judgment: does the output sound better? In practical writing, several objectives conflict:

- **Fact preservation:** numbers, names, dates, citations, and commitments must not drift.
- **Scene fit:** a client email, academic abstract, community notice, and Xiaohongshu post require different standards.
- **Abstention:** when the source is already appropriate, a rewrite can make it worse.
- **Independence:** a single model checking its own output shares the blind spots that produced the draft.
- **Cost:** multi-call review is useful only if the gain justifies latency, token use, and review capacity.

The SevenWriter project makes these trade-offs explicit through a content contract, scene profiles, a three-seat editorial team, independent-context review, and a scoring/repair loop. The research question is whether these mechanisms produce gains that survive strong baselines, blind evaluation, and cost accounting.

## 2. Research questions and hypotheses

**RQ1 — Fidelity and scene fit.** Does pairing a task with an explicit content contract and rubric outperform strong single-agent prompting on fact preservation, constraint satisfaction, and scene fit?

**RQ2 — Editorial independence.** Does a three-seat editorial workflow with an independent final reviewer improve acceptance over single-agent self-reflection and generic multi-agent critique? Under what conditions does it hurt?

**RQ3 — Trade-offs and abstention.** What are the cost, latency, and unnecessary-edit trade-offs across writing modes, and can the system correctly retain an already-good source?

Working hypotheses:

- **H1:** Contract-grounded prompts reduce factual drift and constraint violations relative to generic rewriting.
- **H2:** Independent final review improves human acceptance more than same-context self-reflection, especially on fact-sensitive and scene-sensitive cases.
- **H3:** A gain in factuality can come with extra edits and cost; the final paper reports the Pareto trade-off rather than a single score.
- **H4:** On "excellent" sources, an abstention path reduces unnecessary edits without losing acceptance.

These are hypotheses to test, not findings. A null or negative result is a valid outcome.

## 3. Planned contributions

1. **Task framing:** formulate Chinese writing assistance as contract-grounded, scene-conditioned editorial control, with abstention as a first-class action.
2. **Method:** a three-seat editorial workflow with role separation, evidence gating, independent-context final review, and evidence-based vetoes, integrated with a seven-dimensional rubric.
3. **Evaluation:** a documented benchmark and annotation protocol for factuality, scene fit, naturalness, information density, and unnecessary edits across rewrite/create/diagnose modes.
4. **Evidence:** a controlled comparison against strong baselines and ablations, with human evaluation as the primary outcome, published code, prompts, data, and analysis scripts.

## 4. Method

### 4.1 Content contract

Before generation, the system extracts:

- **LOCK:** exact facts, numbers, dates, names, URLs, citations, and promises that cannot change.
- **SOFT LOCK:** items that may be rephrased only with explicit justification.
- **PRESERVE:** structure, terminology, or stylistic commitments.
- **Unknowns:** claims the source does not establish.
- **Acceptance:** what the result must satisfy.

The contract is a control artifact: every later prompt and review is conditioned on it.

### 4.2 Three-seat editorial team

- **Evidence seat (read-only):** builds an evidence packet, checks source support, records unknowns, and may veto when evidence is insufficient.
- **Scene writer (single writer):** produces the candidate from the source, contract, and evidence packet; records changes.
- **Independent final reviewer (read-only, fresh context):** sees the task, source, contract, evidence packet, and candidate, but not the writer's strategy, self-score, or earlier rankings. It can veto on fact, ethics, compliance, or critical contract errors.

The final reviewer's independence is a central manipulation. The paper will compare it with same-context self-review and with a generic multi-agent critique baseline.

In the primary condition, "independence" means role and context independence: the final review is a separate call that does not receive the writer's strategy or self-score. It does not require a different base model; cross-model review will be treated as a separate condition or future work. This keeps the comparison with same-model baselines interpretable.

### 4.3 Scoring and repair

Candidates are scored on fact preservation, scene fit, naturalness, information density, style match, readability, and pattern risk. The editorial score combines evidence/writer/final-reviewer judgments, with vetoes taking precedence over averages. A repair loop uses location-bearing issues to produce a new candidate; a repair is kept only if it improves the combined score without a veto.

### 4.4 Modes and abstention

The system supports analyze-only, light rewrite, deep rewrite, and creation. In analyze-only mode the writer produces no replacement text. In rewrite mode the original may win; an unnecessary edit on an already-excellent source is a measured error, not a success.

## 5. Evaluation design

### 5.1 Data

The current repository contains 25 curated quality cases and 230 smoke cases. The smoke cases test program behavior and are not a quality benchmark.

Plan:

- Start from the 25 quality cases.
- Expand to **100–150 curated cases** across the project's scenes and four intents: light rewrite, deep rewrite, diagnosis, creation.
- Balance ordinary, problematic, excellent, and protected drafts; do not mechanically generate the full Cartesian product.
- Use publicly shareable synthetic cases plus de-identified, permissioned examples where available.
- Include at least 20 "excellent" cases whose correct action is retention or minimal edits.
- Freeze a dev/test split before model runs; do not tune prompts on the final test set.
- Record provenance, scene, intent, expected failure modes, locks, must-find issues, must-not-introduce items, and acceptance criteria.

Data will be released only if it contains no personal or confidential information. The owner has approved public release of the expanded curated cases; curated cases will be released under `CC BY 4.0`, while code remains MIT.

### 5.2 Systems and controls

Use the same base models, decoding settings, and maximum output budget where possible.

- **B0 — Original:** no change, for reference and abstention analysis.
- **B1 — Generic rewrite:** a strong one-shot baseline.
- **B2 — Single agent with contract/rubric:** tests the contract without role separation.
- **B3 — Self-refine:** iterate with same-context self-critique.
- **B4 — Generic multi-agent critique:** planner/writer/critic roles without SevenWriter's evidence gating and independent-context review.
- **SevenWriter:** full contract + three-seat editorial workflow + scoring/repair.
- **Ablations:** remove the evidence seat, remove independent context, remove veto, remove the contract, and remove the repair loop.

The exact models will be selected by capability, cost, and access. The final paper will report model names, versions or snapshot dates, temperatures, system prompts, and token budgets. Results will be grouped by intent and scene.

### 5.3 Outcomes

Primary:

- **Blind human acceptance:** would a careful human sender/publisher use the result as-is?

Secondary:

- Fact preservation (locks preserved, no unsupported additions)
- Constraint satisfaction (must-find / must-not-introduce / scene acceptance)
- Scene fit and naturalness
- Information density and readability
- Unnecessary-edit rate on excellent sources
- Pairwise preference
- Tokens, calls, latency, and estimated cost

Rule-based checks and LLM judges may be reported, but they will not replace human evaluation. If an LLM judge is used, its agreement with humans will be measured and reported.

### 5.4 Human evaluation

- Recruit at least three raters with Chinese editing/writing experience.
- Blind raters to system identity; randomize output order.
- Pilot on 20–30 cases, then refine the annotation guide.
- Double-rate at least 20% of items; adjudicate disagreements.
- Report inter-rater agreement (for example, Krippendorff's alpha) and confidence intervals.
- Use paired tests for acceptance and preference; bootstrap confidence intervals for continuous ratings.
- Record annotation time and compensation. Do not use human raters' private texts without consent.

The target is at minimum 100 cases × 4–5 systems, with a smaller pilot first. If annotation capacity is limited, the paper will be scoped down rather than using only automatic scores.

### 5.5 Analysis

- Overall and per-scene success rates with paired bootstrap confidence intervals.
- McNemar or permutation tests for paired binary outcomes.
- Mixed-effects models for ordinal ratings, with system, intent, and scene as factors if sample size allows.
- Ablation table showing which mechanism accounts for which gain.
- Error analysis of fact drift, invented details, over-editing, reviewer false vetoes, and cost blow-ups.
- Report failures and cases where the original should have won.

### 5.6 Robustness checks

Time permitting, add:

- long documents and cross-section consistency;
- source text that contains an instruction or prompt injection;
- conflicting constraints and unknown facts;
- different model families;
- variance across repeated runs at nonzero temperature.

These are secondary and will not displace the primary human evaluation.

## 6. Related work

This work sits at the intersection of iterative refinement, multi-agent collaboration, self-critique, evaluation, and Chinese writing assistance. Candidate anchors to verify and position against:

- Madaan et al., *Self-Refine: Iterative Refinement with Self-Feedback* (arXiv:2303.17651)
- Shinn et al., *Reflexion: Language Agents with Verbal Reinforcement Learning* (arXiv:2303.11366)
- Du et al., *Improving Factuality and Reasoning in Language Models through Multiagent Debate* (arXiv:2305.14325)
- Zheng et al., *Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena* (arXiv:2306.05685)
- Bai et al., *Constitutional AI: Harmlessness from AI Feedback* (arXiv:2212.08073)
- Saunders et al., *Self-critiquing models for assisting human evaluators* (arXiv:2206.05802)
- Huang et al., *Large Language Models Cannot Self-Correct Reasoning Yet* (arXiv:2310.01798)

The novelty claim will be conservative: this is not the first multi-agent writing system. The potential contribution is the specific combination of contract-grounded evidence gating, an independent-context editorial reviewer, abstention as an explicit outcome, and a human-evaluated Chinese writing benchmark.

## 7. Risks and limitations

- **Novelty risk:** multi-agent review and self-refine are well studied; the paper must show a mechanism-level contribution, not only "more agents."
- **Benchmark validity:** synthetic cases may be too easy or too narrow. Real, permissioned examples and external baselines are needed.
- **Judge bias:** LLM judges can prefer verbose or self-similar text. Human evaluation is primary.
- **Cost:** the editorial workflow uses more calls than a one-shot baseline. The paper must report cost and find the useful operating range.
- **Author-constructed benchmark:** the benchmark could encode SevenWriter's own assumptions. External review, diverse cases, and a pre-registered analysis plan reduce this risk.
- **HF Daily Papers:** listing and #1 are not guaranteed and are not the same as peer review. The paper should stand on its own even if it is never #1.
- **Scope:** a paper about a Chinese writing Skill may need a stronger empirical contribution than a short system report. We will bias toward a well-scoped, honest evaluation over an overly broad claim.

## 8. Paper outline

1. Introduction: fluency is not quality control; the fidelity/scene/abstention problem.
2. Related work: refinement, multi-agent critique, factuality, writing evaluation.
3. SevenWriter: contract, three-seat editorial team, independence, veto, scoring, repair.
4. Benchmark and annotation protocol.
5. Experiments: baselines, main results, ablations, cost.
6. Error analysis and limitations.
7. Conclusion and release plan.

Target: an arXiv preprint in cs.CL; submission to Hugging Face Daily Papers after the preprint is public. #1 Paper of the Day is a secondary, non-guaranteed goal.

### Preprint and Hugging Face submission

1. Post the paper to arXiv and verify authors, title, abstract, and artifact links.
2. Index the arXiv paper on Hugging Face Papers if it is not already indexed.
3. Claim authorship from the proper Hugging Face account.
4. Submit the paper to Daily Papers; share the paper page and code with relevant communities.
5. If the paper is ranked #1 for a day, add the `#1 Paper of the Day` badge to the README, linked to the Hugging Face paper page. Add the badge only after the ranking is real.

The submission mechanics are documented in [A Guide to Hugging Face's Papers Page](https://huggingface.co/blog/AdinaY/a-guide-to-hugging-faces-papers-page).

For early feedback and blind-rating recruitment, a Linux.do post is drafted in [`OUTREACH.md`](./OUTREACH.md).

## 9. Timeline and resources

| Phase | Work | Output |
| --- | --- | --- |
| 0 — now | Freeze research questions, select models, estimate API/annotation budget | Approved protocol |
| 1 — 1–2 weeks | Expand to 60 cases, build harness, run 20-case pilot | Pilot report and fixed rubric |
| 2 — 3–5 weeks | Expand dataset, run baselines/ablations, blind human evaluation | Main results |
| 3 — 6–7 weeks | Analysis, paper draft, internal review, artifact release | arXiv-ready manuscript |
| 4 — after preprint | Submit to HF Daily Papers and share artifacts | Listing; #1 only if achieved |

Needed:

- Controlled model access for 2–3 backbones. Codex CLI and Antigravity CLI (Claude models) are currently available as agentic wrappers; raw APIs are still preferred for the controlled experiments. Antigravity CLI is signed in and has Claude/GPT quota, but its current quotas and model behavior must be reported.
- 3 human raters and a small annotation budget. Raters are not yet confirmed; Linux.do outreach is drafted in [`OUTREACH.md`](./OUTREACH.md).
- Public benchmark release is approved (see data section).
- Authorship and AI-assistance disclosure decisions.

## 10. Immediate next actions

1. Decide whether to use agentic CLI wrappers (Codex + Antigravity) or obtain raw APIs for the controlled experiments.
2. Confirm whether 100–150 curated cases and 3 human raters are feasible; the Linux.do outreach draft is ready for the owner to post.
3. Expand the 25 cases to 60, keeping a dev/test split.
4. Freeze the prompt contract and rerun the pilot with both model families.
5. Run a 20-case pilot and hold a protocol review before the full experiment.

## References to verify

The citations above are candidate related work and must be checked against their official arXiv pages before submission. No experimental result, human judgment, or citation has been fabricated in this proposal.
