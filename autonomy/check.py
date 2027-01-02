#!/usr/bin/env python3
import os
import re
import sys

ROOT = os.environ.get("AUTONOMY_ROOT") or os.path.dirname(
    os.path.dirname(os.path.abspath(__file__)))
FIELDS = ["**Symptom:**", "**Measurements:**", "**Root cause:**",
          "**Repair:**", "**Verification:**"]


def main():
    fails = []
    path = os.path.join(ROOT, "README.md")
    if not os.path.isfile(path):
        print("CHECK FAIL: README.md missing")
        return 1
    with open(path) as fh:
        text = fh.read()
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        fails.append("first line is not a Markdown heading")
    if any(len(line) > 1000 for line in lines):
        fails.append("overlong line (possible blob)")
    heads = [(int(m.group(1)), m.start())
             for m in re.finditer(r"^## Case (\d+)", text, re.M)]
    nums = [n for n, _ in heads]
    if nums != [1, 2, 3, 4]:
        fails.append("case headings not sequential 1-4: %s" % nums)
    bounds = [p for _, p in heads] + [len(text)]
    for i in range(len(heads)):
        section = text[bounds[i]:bounds[i + 1]]
        for field in FIELDS:
            if field not in section:
                fails.append("case %d missing %s" % (nums[i], field))
    for m in re.finditer(r"\b(385|952)\b", text):
        fails.append("retired figure present: " + m.group(1))
    for m in re.finditer(r"^.*\b393\b.*$", text, re.M):
        if "case" not in m.group(0).lower():
            fails.append("393 not in a documented-cases claim context")
    for m in re.finditer(r"^.*\b892\b.*$", text, re.M):
        if "diagram" not in m.group(0).lower():
            fails.append("892 not in a diagrams claim context")
    if "https://bareboard.org" not in text:
        fails.append("bareboard.org link missing")
    if fails:
        for f in fails:
            print("CHECK FAIL: " + f)
        return 1
    print("CHECK PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
