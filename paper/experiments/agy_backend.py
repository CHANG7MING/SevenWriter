#!/usr/bin/env python3
"""Pilot-only Antigravity CLI backend.

Antigravity is an agentic CLI too, not a raw model API. It is useful for a
second model family during engineering pilots; record it as a wrapper and
report the CLI/session policy in the paper.
"""

from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path


class AgyGenerator:
    def __init__(
        self,
        model: str = "claude-sonnet-5-5-medium",
        timeout: int = 600,
        log_path: Path | None = None,
    ) -> None:
        self.model = model
        self.timeout = timeout
        self.log_path = log_path
        self.call_index = 0
        self.last_meta: dict = {}
        executable = shutil.which("agy")
        if not executable:
            candidate = Path.home() / ".local" / "bin" / "agy"
            executable = str(candidate) if candidate.exists() else None
        if not executable:
            raise FileNotFoundError("Antigravity CLI (`agy`) was not found")
        self.executable = executable

    def generate_prompt(self, prompt: str) -> str:
        command = [
            self.executable,
            "--model",
            self.model,
            "--disable-slash-commands",
            "--no-server",
            "--output-format",
            "json",
            "--print-timeout",
            f"{self.timeout}s",
            f"--print={prompt}",
        ]
        result = subprocess.run(
            command,
            text=True,
            encoding="utf-8",
            errors="strict",
            capture_output=True,
            timeout=self.timeout + 30,
            cwd="/tmp",
        )
        if result.returncode != 0:
            raise RuntimeError(
                f"agy failed ({result.returncode}): {result.stderr[-2000:]}"
            )
        try:
            payload = json.loads(result.stdout.strip().splitlines()[-1])
        except Exception as exc:
            raise RuntimeError(
                f"agy did not return JSON: {result.stdout[-2000:]}"
            ) from exc
        text = str(payload.get("response", "")).strip()
        if not text:
            raise RuntimeError("agy returned an empty response")
        self.last_meta = {
            "backend": "antigravity-cli",
            "model": self.model,
            "usage": payload.get("usage"),
            "duration_seconds": payload.get("duration_seconds"),
            "conversation_id": payload.get("conversation_id"),
        }
        if self.log_path is not None:
            self.call_index += 1
            self.log_path.parent.mkdir(parents=True, exist_ok=True)
            with self.log_path.open("a", encoding="utf-8") as handle:
                handle.write(
                    json.dumps(
                        {
                            "call_index": self.call_index,
                            "model": self.model,
                            "backend": "antigravity-cli",
                            "prompt": prompt,
                            "response": text,
                            **self.last_meta,
                        },
                        ensure_ascii=False,
                    )
                    + "\n"
                )
        return text
