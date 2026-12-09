#!/usr/bin/env python3
"""Run the legacy questions, one fresh conversation per question, on isolated executors.

    python3 -I -B run_legacy.py claude|openai

Standard library only. Executors see only the pack (design rule 10).
SPDX-License-Identifier: Apache-2.0
"""
import json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
MEM = HERE.parents[1] / "prototype" / "relationship-memory" / "galo_memory.py"


def pack(task: str) -> str:
    return subprocess.run([sys.executable, "-I", "-B", str(MEM), "pack", str(HERE / "memory"), "--task", task],
                          check=True, capture_output=True, text=True).stdout


def ask(executor: str, prompt: str) -> str:
    if executor == "claude":
        cmd = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--strict-mcp-config",
               "--mcp-config", '{"mcpServers":{}}', "--disable-slash-commands", "--setting-sources", ""]
        return subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300).stdout.strip()
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "last.txt"
        cmd = ["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "--ignore-user-config",
               "--disable", "apps", "-C", d, "--output-last-message", str(out), "-"]
        subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=600)
        return out.read_text().strip() if out.exists() else ""


def main() -> int:
    executor = sys.argv[1]
    q = json.loads((HERE / "questions.json").read_text())
    results = {}
    for k, text in q["questions"].items():
        results[k] = {"question": text, "answer": ask(executor, pack(f"{q['speaker_note']}\n{text}"))}
        print(k, "ok" if results[k]["answer"] else "EMPTY", flush=True)
    (HERE / "answers" / f"{executor}.json").write_text(json.dumps(results, ensure_ascii=False, indent=2) + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
