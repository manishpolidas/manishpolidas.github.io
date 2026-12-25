"""Rebuild tools/i18n/mni/*.py from tools/i18n/hi/ and the romanized Manipuri here:   python3 gen.py [file.txt ...]
The Hindi files give the structure and the English keys; : each Devanagari literal replaced by the Meetei Mayek of tr/<file>.txt."""
import os, re, sys, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract import literals, body
from mayek import conv
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))  # tools/i18n
HI, MNI, TR = f"{ROOT}/hi", f"{ROOT}/mni", os.path.dirname(os.path.abspath(__file__))
only = sys.argv[1:]

def load_tr(name):
    p = os.path.join(TR, name)
    d = {}
    if not os.path.exists(p):
        return d
    for ln in open(p, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#"):
            continue
        m = re.match(r"^(\d+)\|\s?(.*)$", ln)
        assert m, (name, ln)
        d[int(m.group(1))] = m.group(2)
    return d

def marks(s):
    return sorted(re.findall(r"\$\d|\{[^}]*\}|</?[a-z]+\b", s))

PLAIN = open(os.path.join(TR, "plain_table.py"), encoding="utf-8").read().strip("\n")
problems = []
for f in sorted(glob.glob(f"{HI}/*.py") + glob.glob(f"{HI}/calc/*.py")):
    rel = os.path.relpath(f, HI)
    name = rel.replace("/", "__").replace(".py", ".txt")
    if only and name not in only and rel not in only:
        continue
    src = open(f, encoding="utf-8").read()
    lits = literals(src)
    tr = load_tr(name)
    out, prev = [], 0
    for i, (s, e) in enumerate(lits, 1):
        pre, q, b = body(src[s:e])
        out.append(src[prev:s])
        if i not in tr:
            problems.append(f"{rel} #{i}: missing")
            new = b
        else:
            r = tr[i]
            new = "" if r == "=" else (r[1:] if r.startswith("@") else conv(r))
            hm = [x.replace("hi_date", "mni_date") for x in marks(b)]
            if r != "=" and marks(new) != hm and not r.startswith("@"):
                problems.append(f"{rel} #{i}: marks {marks(new)} != {hm}")
            left = re.findall(r"[a-z]{3,}", re.sub(r"<[^>]*>|\{[^}]*\}|«[^»]*»", "", r)) if r.startswith("@") else []
            if q in ('"', "'") and q in new:
                new = new.replace(q, "\\" + q)
        out.append(pre + q + new + q)
        prev = e
    out.append(src[prev:])
    t = "".join(out)
    t = t.replace("tools.i18n.hi", "tools.i18n.mni").replace("MONTHS_HI", "MONTHS_MNI").replace("hi_date", "mni_date")
    t = t.replace('i18n.get("hi")', 'i18n.get("mni")').replace("Hindi", "Manipuri").replace("tests/manipuri.js", "tests/lang_mni.js")
    t = t.replace("tests/hindi.js", "tests/lang_mni.js").replace("tests/hindi_fuzz.js", "tests/hindi_fuzz.js (Hindi)")
    t = t.replace("assets/i18n/hi.js", "assets/i18n/mni.js").replace("(hi): nineteen calculator pages at hi/<slug>/", "(mni, Meetei Mayek): nineteen calculator pages at mni/<slug>/")
    t = t.replace(" tools/_hi_ui.py and tools/calc_hi.py re-export this package for older callers.", "")
    if rel == "__init__.py":
        a, b = t.index("def alts(slug):"), t.index("def mni_date(d):")
        t = t[:a] + t[b:]
        t = t.replace("import config as C\n", "")
        t = t.replace("for en, hi in zip(MONTHS, MONTHS_MNI):\n        d = d.replace(en, hi)", "for en, mm in zip(MONTHS, MONTHS_MNI):\n        d = d.replace(en, mm)")
    t = t.replace("in Manipuri: हज़ार, लाख, करोड़; \"about\" is लगभग.", "in Manipuri: ꯂꯤꯁꯤꯡ, ꯂꯥꯈ, ꯀ꯭ꯔꯣꯔ; \"about\" is ꯈꯔꯥ after the amount.")
    t = t.replace("# ₹1.25 लाख", "# ₹1.25 ꯂꯥꯈ")
    ex = os.path.join(TR, "extra__" + rel.replace("/", "__"))
    if os.path.exists(ex):
        x = open(ex, encoding="utf-8").read()
        x = re.sub(r'R\("((?:[^"\\]|\\.)*)"\)', lambda m: '"' + conv(m.group(1)).replace('"', '\\"') + '"', x)
        t = t.rstrip("\n") + "\n" + x
    if rel == "__init__.py":
        old = """TABLE = engine.Table(e_parts=[ui.E] + [CALC[s].E for s in SLUGS],
                     w_parts=[words.W] + [CALC[s].W for s in SLUGS],
                     p_parts=[CALC[s].P for s in P_ORDER] + [runtime.P])"""
        assert old in t
        t = t.replace(old, PLAIN)
    dst = os.path.join(MNI, rel)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    open(dst, "w", encoding="utf-8").write(t)
    print(f"{rel}: {len(lits)} literals, {len(tr)} translated")
print("\n".join(problems[:80]), f"\n{len(problems)} problems")
