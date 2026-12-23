"""The maintainer docs (MAINTAINING.md, GOLIVE.md, DEPLOY.md) exist, and what they name in backticks still exists.

    python3 taxbachat/_src/tests/maintaining_doc.py

Checked, in every doc:
  - code names: UPPER_CASE names (MAR31_* matches by prefix) and name() functions must appear in config.py, build.py
    or a file named in backticks in the same section; mod.name() must be defined in mod.py (when _src has one).
  - paths (anything with a "/" or ending in .py, .js, .json, .md, .yml, .txt, .xml) must match a file or folder, read
    from taxbachat/_src, then the repository root (.github/workflows/pages.yml, robots.txt, taxbachat/), then the
    built site (a page such as return-routes-2025-26/). A path that exists only in CI (_staging/, _site/) or a
    GitHub action (actions/deploy-pages) passes if .github/workflows/pages.yml names it. Dotfiles are not checked.
  - commands, in code blocks and in backticks: each `python3 <script>` / `node <script>` must name a script that
    exists (from _src or the repository root, or the folder an earlier `cd` in the same block moved to), and each
    --option given to it must appear in that script; each `cd <dir>` must be a folder. Other commands (git, printf)
    are not checked.
  - live URLs (https://manishpolidas.github.io/...): the page must be one the build writes (checked only once the
    site has been built, so a fresh checkout does not fail).
Other backticked text is not checked."""
import glob
import os
import re
import shlex
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.dirname(SRC)            # taxbachat/, the built site
ROOT = os.path.dirname(OUT)           # the repository root
SITE = "https://manishpolidas.github.io/"
WORKFLOW = os.path.join(ROOT, ".github", "workflows", "pages.yml")
DOCS = ["MAINTAINING.md", "GOLIVE.md", "DEPLOY.md"]
EXT = r"\.(py|js|json|md|yml|txt|xml)$"


def is_path(t):
    return ("/" in t or re.search(EXT, t)) and not t.startswith(("http://", "https://"))


def workflow_text():
    return open(WORKFLOW, encoding="utf-8").read() if os.path.exists(WORKFLOW) else ""


def find_path(t, wf):
    """Files the path matches, or None if it is not found anywhere it may live."""
    for base in (SRC, ROOT):
        hits = glob.glob(os.path.join(base, t))
        if hits:
            return hits
    if os.path.exists(os.path.join(OUT, "index.html")) and glob.glob(os.path.join(OUT, t)):
        return []
    if wf and t.rstrip("/") and t.rstrip("/") in wf:
        return []                     # a CI-only path or a GitHub action the workflow names
    return None


def check_url(u):
    """None if fine (or the site is not built), else the problem."""
    if not os.path.exists(os.path.join(OUT, "index.html")):
        return None
    path = u[len(SITE):].split("#")[0].split("?")[0]
    f = os.path.join(ROOT, path)
    if path == "" or path.endswith("/"):
        f = os.path.join(f, "index.html")
    return None if os.path.isfile(f) else "no built page for " + u


def check_command(line, cwds, bad, where):
    """Checks one shell line; returns the folders the next line runs in (a cd moves them)."""
    try:
        words = shlex.split(line, comments=True)
    except ValueError:
        return cwds
    cmds, cur = [], []
    for w in words:
        if w in ("&&", "||", "|", ";"):
            cmds.append(cur)
            cur = []
        else:
            cur.append(w)
    cmds.append(cur)
    for c in cmds:
        if not c:
            continue
        if c[0] == "cd" and len(c) > 1:
            dirs = [os.path.join(b, c[1]) for b in cwds if os.path.isdir(os.path.join(b, c[1]))]
            if not dirs:
                bad.append(f"{where}: no folder for `cd {c[1]}`")
            else:
                cwds = dirs
        elif c[0] in ("python3", "python", "node"):
            args = [a for a in c[1:] if not a.startswith("-")]
            if not args or "<" in args[0]:
                continue
            script = next((os.path.join(b, args[0]) for b in cwds if os.path.isfile(os.path.join(b, args[0]))), None)
            if not script:
                bad.append(f"{where}: no script {args[0]}")
                continue
            body = open(script, encoding="utf-8").read()
            for a in c[1:]:
                if a.startswith("--") and a.split("=")[0] not in body:
                    bad.append(f"{where}: {args[0]} has no option {a.split('=')[0]}")
    return cwds


def check_doc(name):
    doc = os.path.join(SRC, name)
    if not os.path.exists(doc):
        return [f"{name} is missing"], 0
    text = open(doc, encoding="utf-8").read()
    wf = workflow_text()
    bad, n = [], 0
    # commands in code blocks (a cd carries on to the next line of the same block)
    for block in re.findall(r"^```[a-z]*\n(.*?)^```", text, flags=re.M | re.S):
        cwds = [SRC, ROOT]
        for line in block.splitlines():
            cwds = check_command(line, cwds, bad, name)
    prose = re.sub(r"^```.*?^```", "", text, flags=re.M | re.S)
    # live URLs
    for u in sorted(set(re.findall(re.escape(SITE) + r"[^\s`)\]<>\"']*", text))):
        n += 1
        err = check_url(u.rstrip(".,;:"))
        if err:
            bad.append(f"{name}: {err}")
    for sec in re.split(r"^## ", prose, flags=re.M):
        ticks = re.findall(r"`([^`\n]+)`", sec)
        files = {os.path.join(SRC, "config.py"), os.path.join(SRC, "build.py")}
        for t in ticks:
            if t.startswith(("python3 ", "python ", "node ", "cd ")) and "<" not in t:
                check_command(t, [SRC, ROOT], bad, name)
                n += 1
                continue
            if not is_path(t) or " " in t or "<" in t or os.path.basename(t.rstrip("/")).startswith("."):
                continue
            n += 1
            hits = find_path(t, wf)
            if hits is None:
                bad.append(f"{name}: no file {t}")
                continue
            files.update(h for h in hits if os.path.isfile(h) and h.endswith((".py", ".js", ".json")))
        body = "".join(open(f, encoding="utf-8").read() for f in sorted(files))
        for t in ticks:
            m = re.fullmatch(r"([a-z_][a-z0-9_]*)\.([a-z_][a-z0-9_]*)\(\)", t)
            if m:
                mod = os.path.join(SRC, m.group(1) + ".py")
                if os.path.exists(mod):
                    n += 1
                    if not re.search(r"\bdef " + re.escape(m.group(2)) + r"\(", open(mod, encoding="utf-8").read()):
                        bad.append(f"{name}: name not found: {t}")
                continue
            m = re.fullmatch(r"([A-Z][A-Z0-9_]*[A-Z0-9_])(\*?)|([a-z_][a-z0-9_]*)\(\)", t)
            if not m or (m.group(1) and len(m.group(1)) < 3):
                continue
            n += 1
            if m.group(1):
                pat = r"\b" + re.escape(m.group(1)) + (r"\w*" if m.group(2) else r"\b")
            else:
                pat = r"\b" + re.escape(m.group(3)) + r"\("
            if not re.search(pat, body):
                bad.append(f"{name}: name not found: {t}")
    return bad, n


def main():
    bad, total = [], 0
    for d in DOCS:
        b, n = check_doc(d)
        bad += b
        total += n
    if bad:
        print("FAIL: the maintainer docs are out of date:\n  " + "\n  ".join(sorted(set(bad))))
        return 1
    built = "" if os.path.exists(os.path.join(OUT, "index.html")) else " (site not built: live URLs not checked)"
    print(f"maintainer docs ({', '.join(DOCS)}): {total} names, paths, commands and URLs checked, all found{built}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
