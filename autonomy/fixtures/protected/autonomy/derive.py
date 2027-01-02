#!/usr/bin/env python3
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def derived():
    with open(os.path.join(ROOT, "README.md")) as fh:
        text = fh.read()
    heads = [int(m.group(1))
             for m in re.finditer(r"^## Case (\d+)", text, re.M)]
    fields = []
    for m in re.finditer(r"\*\*(Symptom|Measurements|Root cause|Repair|"
                         r"Verification):\*\*", text):
        name = m.group(1).lower()
        if name not in fields:
            fields.append(name)
    stages = fields[:-1] + ["verification under load"] if fields else []
    verifs = re.findall(r"\*\*Verification:\*\* ([^\n]+(?:\n  [^\n]+)*)",
                        text)
    return {"cases": heads, "stages": " → ".join(stages),
            "verifs": verifs, "text": text}


def drifts():
    d = derived()
    text = d["text"]
    out = []
    m = re.search(r"same discipline: (.+?)\. No board", text, re.S)
    seg = " ".join(m.group(1).split()) if m else ""
    if seg != d["stages"]:
        out.append({"path": "README.md", "old": m.group(1) if m else "",
                    "new": d["stages"], "claim": "discipline_stages"})
    if d["cases"] != list(range(1, len(d["cases"]) + 1)) or not d["cases"]:
        out.append({"path": "README.md", "old": "", "new": "",
                    "claim": "case_sequence"})
    if len(d["verifs"]) != len(d["cases"]) or \
            any(not re.search(r"\d", v) for v in d["verifs"]):
        out.append({"path": "README.md", "old": "", "new": "",
                    "claim": "verification_figures"})
    if re.search(r"\b(385|952)\b", text):
        out.append({"path": "README.md", "old": "", "new": "",
                    "claim": "retired_figure"})
    return out


def main():
    d = drifts()
    score = 1000 - 100 * len(d)
    if not os.path.isfile(os.path.join(ROOT, "AUTONOMY.md")):
        score -= 25
    if len(sys.argv) > 1 and sys.argv[1] == "--edits":
        print(json.dumps([e for e in d if e["old"]]))
    else:
        print(score)
    return 0


if __name__ == "__main__":
    sys.exit(main())

