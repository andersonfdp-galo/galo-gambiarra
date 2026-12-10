import json, sys
from pathlib import Path

def process(rec):
    return f"{rec['id']}: due {rec['due']}"

def main(folder):
    out = []
    for p in sorted(Path(folder).glob("*.json")):
        rec = json.loads(p.read_text())
        out.append(process(rec))
    print("\n".join(out))

if __name__ == "__main__":
    main(sys.argv[1])
