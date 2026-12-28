#!/usr/bin/env python3
"""Pilot-only Codex CLI backend.

This is an engineering bridge for early experiments, not the final paper
backend: it records the wrapper, but the Codex CLI includes its own agent
instructions and tool policy. Final results should use a controlled,
raw-model backend with a pinned model snapshot.
"""

from __future__ import annotations

import re
import subprocess
import tempfile
from pathlib import Path


class CodexGenerator:
    def __init__(
        self,
        model: str = "gpt-6.1-sol",
        timeout: int = 300,
        log_path: Path | None = None,
    ) -> None:
        self.model = model
        self.timeout = timeout
        self.log_path = log_path
        self.call_index = 0
        self.last_meta: dict = {}

    def generate_prompt(self, prompt: str) -> str:
        with tempfile.NamedTemporaryFile(
            prefix="sevenwriter-codex-", suffix=".txt", delete=False
        ) as handle:
            output_path = Path(handle.name)
        command = [
            "codex",
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "--ignore-user-config",
            "-s",
            "read-only",
            "-C",
            "/tmp",
            "-m",
            self.model,
            "-o",
            str(output_path),
            "-",
        ]
        try:
            result = subprocess.run(
                command,
                input=prompt,
                text=True,
                encoding="utf-8",
                errors="strict",
                capture_output=True,
                timeout=self.timeout,
            )
            if result.returncode != 0:
                raise RuntimeError(
                    f"codex exec failed ({result.returncode}): {result.stderr[-2000:]}"
                )
            text = output_path.read_text(encoding="utf-8").strip()
            if not text:
                raise RuntimeError("codex exec returned no final message")
            combined = result.stdout + "\n" + result.stderr
            match = re.search(r"tokens used\s+([\d,]+)", combined)
            self.last_meta = {
                "backend": "codex-cli",
                "model": self.model,
                "tokens_reported": match.group(1).replace(",", "") if match else None,
            }
            if self.log_path is not None:
                import json

                self.call_index += 1
                self.log_path.parent.mkdir(parents=True, exist_ok=True)
                with self.log_path.open("a", encoding="utf-8") as handle:
                    handle.write(
                        json.dumps(
                            {
                                "call_index": self.call_index,
                                "model": self.model,
                                "backend": "codex-cli",
                                "tokens_reported": self.last_meta["tokens_reported"],
                                "prompt": prompt,
                                "response": text,
                            },
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
            return text
        finally:
            output_path.unlink(missing_ok=True)
