#!/usr/bin/env python3
"""Run a small SevenWriter pilot with the existing runtime.

The pilot is deliberately small. It tests the harness, role prompts, JSON
handling, and cost profile. It is not a paper result: the backend is the
Codex CLI (agentic wrapper), not a pinned raw-model API.
"""

from __future__ import annotations

import argparse
import json
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from paper.experiments.agy_backend import AgyGenerator
from paper.experiments.codex_backend import CodexGenerator
from runtime.contract import Contract, infer_contract, validate_contract
from runtime.pipeline import run_pipeline
from runtime.scorer import score

INTENT_LABELS = {
    "light_rewrite": "轻改：只修明确问题，尽量保留原句序、结构和措辞。",
    "deep_rewrite": "深改：允许重写结构，但必须保留事实、数字、专名、承诺和关键信息。",
    "analyze": "诊断：指出问题，不修改正文。",
    "create": "创作：基于材料完成成稿，不虚构材料没有的事实。",
}

SCENE_PROFILES = {
    "customer-progress": "communication.md",
    "after-sales": "communication.md",
    "interview-followup": "communication.md",
    "wechat-message": "communication.md",
    "community-notice": "communication.md",
    "product-recommendation": "communication.md",
    "self-media-longform": "communication.md",
    "xiaohongshu": "xiaohongshu.md",
    "short-video": "short-video.md",
    "seo": "seo.md",
    "geo": "geo.md",
    "website": "website.md",
    "email": "email.md",
    "speech": "speech.md",
    "podcast": "editorial.md",
    "weekly-report": "editorial.md",
    "ppt": "editorial.md",
    "bio": "editorial.md",
    "wechat-official-account": "editorial.md",
    "wechat-moments": "editorial.md",
    "longform": "longform.md",
    "agreement": "professional.md",
    "academic": "professional.md",
    "game-copy": "professional.md",
    "compliance": "compliance.md",
    "general": "general.md",
}


def load_cases(path: Path) -> dict[str, dict]:
    return {
        row["id"]: row
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
        for row in [json.loads(line)]
    }


def build_task(case: dict, profile_text: str) -> str:
    brief = case["brief"]
    locks = "；".join(case.get("locks", [])) or "无额外锁定项"
    forbidden = "；".join(case.get("must_not_introduce", [])) or "无"
    acceptance = "；".join(case.get("acceptance", [])) or "无"
    return (
        f"{INTENT_LABELS[case['intent']]}\n"
        f"受众：{brief['audience']}\n"
        f"渠道：{brief['channel']}\n"
        f"目标：{brief['goal']}\n"
        f"必须保留：{locks}\n"
        f"不要引入：{forbidden}\n"
        f"验收标准：{acceptance}\n"
        f"场景规则：\n{profile_text}\n"
        "如果原稿已经满足要求，可以保留原稿或只做最小修改。"
    )


def baseline_prompt(source: str, task: str) -> str:
    return (
        "你是一名资深中文写作与编辑。请严格按任务和场景规则处理。\n"
        "只输出最终正文，不解释过程；不得添加材料中没有的事实。\n\n"
        f"{task}\n\n材料：\n{source}"
    )


def contract_for(case: dict) -> Contract:
    return infer_contract(
        case["input"],
        {
            "locks": case.get("locks", []),
            "metadata": {
                "case_id": case["id"],
                "scene": case["scene"],
            },
        },
    )


def checks(output: str, case: dict, contract: Contract) -> dict:
    validation = validate_contract(case["input"], output, contract)
    forbidden_hits = [
        phrase for phrase in case.get("must_not_introduce", []) if phrase in output
    ]
    return {
        "contract_validation": validation,
        "forbidden_hits": forbidden_hits,
        "character_length": len(output),
    }


def run_case(
    case: dict, model: str, profile_text: str, run_label: str, backend: str
) -> dict:
    log_path = (
        ROOT
        / "paper"
        / "pilot"
        / "logs"
        / run_label
        / f"{model}-{case['id']}.jsonl"
    )
    if backend == "codex":
        generator = CodexGenerator(model=model, log_path=log_path)
    elif backend == "agy":
        generator = AgyGenerator(model=model, log_path=log_path)
    else:
        raise ValueError(f"unknown backend: {backend}")
    task = build_task(case, profile_text)
    contract = contract_for(case)
    source = case["input"]

    baseline_error = None
    started = time.perf_counter()
    try:
        baseline_text = generator.generate_prompt(baseline_prompt(source, task))
    except Exception as exc:  # keep a failed case in the pilot log
        baseline_text = ""
        baseline_error = f"{type(exc).__name__}: {exc}"
    baseline_elapsed = time.perf_counter() - started
    baseline_meta = dict(generator.last_meta)

    team_error = None
    started = time.perf_counter()
    try:
        with tempfile.TemporaryDirectory(prefix="sevenwriter-pilot-") as temp:
            result = run_pipeline(
                source=source,
                task=task,
                scene=case["scene"],
                generator=generator,
                output_dir=Path(temp),
                explicit_contract=contract.to_dict(),
                max_rounds=1,
                team_generator=generator,
            )
        team_text = result["selected"]["text"]
        team_status = result["team"].get("status")
        team_score = result["team"].get("team_score_100")
    except Exception as exc:  # keep a failed case in the pilot log
        team_text = ""
        team_status = "error"
        team_score = None
        team_error = f"{type(exc).__name__}: {exc}"
    team_elapsed = time.perf_counter() - started
    team_meta = dict(generator.last_meta)

    baseline_auto = score(
        baseline_text, source, case["scene"], contract, None
    ).to_dict() if baseline_text else None
    team_auto = (
        score(team_text, source, case["scene"], contract, None).to_dict()
        if team_text
        else None
    )
    return {
        "case_id": case["id"],
        "run_label": run_label,
        "scene": case["scene"],
        "intent": case["intent"],
        "draft_state": case["draft_state"],
        "model": model,
        "backend": backend,
        "systems": {
            "single_agent": {
                "output": baseline_text,
                "elapsed_seconds": round(baseline_elapsed, 2),
                "metadata": baseline_meta,
                "automatic_score": baseline_auto,
                "checks": checks(baseline_text, case, contract),
                "error": baseline_error,
            },
            "sevenwriter_team": {
                "output": team_text,
                "elapsed_seconds": round(team_elapsed, 2),
                "metadata": team_meta,
                "automatic_score": team_auto,
                "team_status": team_status,
                "team_score_100": team_score,
                "checks": checks(team_text, case, contract),
                "error": team_error,
            },
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--cases",
        default="customer-progress-001,after-sales-001,xiaohongshu-001",
        help="comma-separated ids from benchmarks/quality/cases.jsonl",
    )
    parser.add_argument("--models", default="gpt-6.1-sol")
    parser.add_argument("--backend", choices=("codex", "agy"), default="codex")
    parser.add_argument(
        "--output",
        default="paper/pilot/results.jsonl",
    )
    parser.add_argument(
        "--run-label",
        default=datetime.now().strftime("%Y%m%dT%H%M%SZ"),
    )
    args = parser.parse_args()

    cases_path = ROOT / "benchmarks" / "quality" / "cases.jsonl"
    cases_by_id = load_cases(cases_path)
    output_path = ROOT / args.output
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("a", encoding="utf-8") as handle:
        for model in [item.strip() for item in args.models.split(",") if item.strip()]:
            for case_id in [item.strip() for item in args.cases.split(",") if item.strip()]:
                case = cases_by_id[case_id]
                profile_name = SCENE_PROFILES.get(case["scene"], "general.md")
                profile_text = (
                    ROOT / "profiles" / profile_name
                ).read_text(encoding="utf-8")
                print(
                    f"[run] model={model} case={case_id} scene={case['scene']}",
                    flush=True,
                )
                row = run_case(case, model, profile_text, args.run_label, args.backend)
                row["created_at"] = datetime.now(timezone.utc).isoformat()
                handle.write(json.dumps(row, ensure_ascii=False) + "\n")
                handle.flush()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
