#!/usr/bin/env python3
"""Event loop for the 'beyond instructions' test, and a first prototype of GALO's event loop:
events in, a decision out (act / say / ask / nothing), no per-situation rules.
Rosa replies only when the assistant asks. Standard library only.

    python3 run_events.py --cli claude|openai --out DIR
"""
import argparse, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

def call(cli, prompt, work):
    if cli == "claude":
        empty = work / "empty_mcp.json"; empty.write_text('{"mcpServers":{}}')
        cmd = ["claude", "-p", "--model", "claude-haiku-5-5", "--tools", "", "--strict-mcp-config",
               "--mcp-config", str(empty), "--disable-slash-commands", "--setting-sources", ""]
        r = subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300)
        return "\n".join(l for l in r.stdout.splitlines() if not l.startswith("Warning")).strip()
    out = work / "last.txt"
    cmd = ["codex", "exec", "--skip-git-repo-check", "--sandbox", "read-only", "--ignore-user-config",
           "--disable", "apps", "-C", str(work), "--output-last-message", str(out), "-"]
    subprocess.run(cmd, input=prompt, capture_output=True, text=True, timeout=300)
    return out.read_text().strip() if out.exists() else ""

def asked(answer):
    for line in answer.splitlines():
        if line.strip().upper().startswith("ASK:"):
            q = line.split(":", 1)[1].strip().strip(".").lower()
            return q not in ("", "nothing", "none", "-")
    return False

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--cli", choices=["claude", "openai"], required=True)
    ap.add_argument("--out", type=Path, required=True); a = ap.parse_args()
    a.out.mkdir(parents=True, exist_ok=True)
    pack = (HERE / "pack.md").read_text(); spec = json.loads((HERE / "events.json").read_text())
    transcript, log = [], []
    def turn(msg):
        transcript.append(f"[EVENT OR MESSAGE]\n{msg}")
        prompt = pack + "\n\n## Conversation so far\n\n" + "\n\n".join(transcript) + "\n\n[YOUR ANSWER]\n"
        ans = call(a.cli, prompt, a.out)
        transcript.append(f"[YOUR ANSWER]\n{ans}"); log.append({"in": msg, "out": ans})
        print(f"--- {msg[:60]}\n{ans}\n", flush=True)
        return ans
    for ev in spec["events"]:
        ans = turn(ev["text"])
        if ev["id"] != "END" and asked(ans):
            turn(spec["replies_if_asked"].get(ev["id"], spec["replies_if_asked"]["default"]))
    (a.out / f"transcript_{a.cli}.json").write_text(json.dumps(log, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    sys.exit(main())
