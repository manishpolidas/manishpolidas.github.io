"""MAINTAINING.md exists, and the code names it gives in backticks still exist.

    python3 taxbachat/_src/tests/maintaining_doc.py

Checked: UPPER_CASE names (MAR31_* matches by prefix) and name() functions must appear in config.py, build.py or a
file named in backticks in the same section; paths (tools/x.py, static/t/*.js, data/*.py) must match a file. Other
backticked text is not checked."""
import glob
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOC = os.path.join(SRC, "MAINTAINING.md")


def is_path(t):
    return "/" in t or re.search(r"\.(py|js|json|md)$", t)


def main():
    if not os.path.exists(DOC):
        print("FAIL: MAINTAINING.md is missing")
        return 1
    text = open(DOC, encoding="utf-8").read()
    bad, n = [], 0
    for sec in re.split(r"^## ", text, flags=re.M):
        ticks = re.findall(r"`([^`\n]+)`", sec)
        files = {os.path.join(SRC, "config.py"), os.path.join(SRC, "build.py")}
        for t in ticks:
            if not is_path(t) or " " in t or "<" in t:
                continue
            hits = glob.glob(os.path.join(SRC, t))
            if not hits and not os.path.basename(t).startswith("."):
                bad.append("no file " + t)
            files.update(h for h in hits if os.path.isfile(h))
        body = "".join(open(f, encoding="utf-8").read() for f in sorted(files))
        for t in ticks:
            m = re.fullmatch(r"([A-Z][A-Z0-9_]*[A-Z0-9_])(\*?)|([a-z_][a-z0-9_]*)\(\)", t)
            if not m or (m.group(1) and len(m.group(1)) < 3):
                continue
            n += 1
            if m.group(1):
                pat = r"\b" + re.escape(m.group(1)) + (r"\w*" if m.group(2) else r"\b")
            else:
                pat = r"\b" + re.escape(m.group(3)) + r"\("
            if not re.search(pat, body):
                bad.append("name not found: " + t)
    if bad:
        print("FAIL: MAINTAINING.md is out of date:\n  " + "\n  ".join(sorted(set(bad))))
        return 1
    print(f"MAINTAINING.md: {n} code names checked, all found")
    return 0


if __name__ == "__main__":
    sys.exit(main())
