"""The money figures and percentages in a break's prose match the figures the site holds centrally.

    python3 taxbachat/_src/tests/break_figures.py           (run by tests/all.py; needs node, not a build)
    python3 taxbachat/_src/tests/break_figures.py --list    every figure tied to a topic, break by break
    python3 taxbachat/_src/tests/break_figures.py --draft   print a whitelist for the current mismatches (merge by hand)

A break (the B lists in data/*.py) is written as prose: "80C ... up to ₹1.5 lakh", "the rebate makes income up to
₹12 lakh tax-free", "12.5% on long-term gains". Those figures are typed out, so at a Budget they go stale while
the calculators, which read static/tax.js, move on. This test reads every prose field of every break (line, lede,
meta, basis (the "up to" text), changed, ended_text, steps, need, watch), splits it into clauses (at . ; ! ?),
and pulls out each money figure (₹1.5 lakh, ₹1,50,000, ₹50,000, ₹10 crore) and each percentage (12.5%). A figure
is tied to the nearest topic word in its clause, within WINDOW characters ("80C", "rebate", "long-term",
"standard deduction", "PPF", ...: TOPICS below), and must then be one of that topic's figures, read from the
single sources:
  - static/tax.js through taxjs.py: TB.tax.L (standard deductions, 80C, 80CCD(1B), 80D, 80TTA/TTB, the LTCG
    exemption, home-loan interest, the rebates, employer NPS, the ₹7.5 lakh retirement cap, gifts, meals, cess),
    the new-regime slabs and rebate (rebateFor) for config.TAX_YEAR, and TB.tax.SPECIAL (12.5%, 20%, 30%);
  - config.py: TOP_RATE (31.2%);
  - the scheme data: PPF and EPF in tools/schemes_retire.py, RATES and DATA (SSY, SCSS, the 5-year FD) in
    tools/schemes_save.py, RFRB in tools/schemes_more.py.
A figure in a clause with no topic word nearby is counted but not checked.

A figure that is right for its break but is not the topic's central figure (another section's limit that sits next
to the word "80C", a worked example, an old year's figure) goes in tests/break_figures_ok.json:
{"break" (slug), "topic", "figure" (as written, e.g. "₹1 lakh"), "count", "reason"}, the count being the
mismatches of that figure under that topic in that break. More than listed fails (a new mismatch); fewer fails too
(lower the count or drop the entry). Line numbers are not stored, so edits elsewhere don't break the list.
"""
import collections
import importlib
import json
import os
import re
import sys

SRC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [SRC]
import config as C  # noqa: E402
from taxjs import F  # noqa: E402

OK_FILE = os.path.join(SRC, "tests", "break_figures_ok.json")
MODULES = ["basics", "business", "extra", "health_family", "home_invest", "more", "salary", "savings"]
FIELDS = ["line", "lede", "meta", "seo_meta", "basis", "changed", "ended_text"]
WINDOW = 70  # characters between a figure and its topic word, at most (a topic can set its own)

# ₹1.5 lakh, ₹12.75 lakh, ₹10 crore, ₹1,50,000, ₹50,000, ₹200. In "₹250 to ₹1.5 lakh" each has its own unit.
MONEY = re.compile(r"₹\s?(\d+(?:,\d+)*(?:\.\d+)?)(?:\s*(lakh|crore)\b)?")
PCT = re.compile(r"(?<![\d.])(\d+(?:\.\d+)?)\s?(?:%|per ?cent\b)")
CLAUSE = re.compile(r"(?<=[.;!?])\s+(?=[A-Z₹(\"'0-9])|;\s*")


def money_value(num, unit):
    v = float(num.replace(",", ""))
    return v * {"lakh": 1e5, "crore": 1e7}.get(unit or "", 1)


def topics():
    """[(name, regex, money values, percent values, window)]: the figures a topic may have, all read from the sources."""
    from tools import schemes_more, schemes_retire, schemes_save
    L, sp = F.L, F.special
    pct = lambda *xs: {round(x * 100, 4) for x in xs}  # noqa: E731
    rates = schemes_save.RATES
    D = schemes_save.DATA
    slab_rates = {round(s[2] * 100, 4) for s in F.slabs}
    t = [
        # Deductions under the old regime (and their 2025 Act sections)
        ("80CCD(1B)", r"80CCD\s?\(1B\)|section 124\(2\)|your own NPS|\bover and above\b", {L["nps1b"]}, set()),
        ("80CCD(2)", r"80CCD\s?\(2\)|employer'?s? (?:NPS )?contribution|employer.{0,20}NPS|NPS.{0,20}employer",
         {L["retireCap"]}, pct(L["enpsNew"], L["enpsOld"])),
        ("80C", r"\b80C\b(?!C|D|E)|section 123\b|\bsec 123\b|(?i:\bof principal\b)", {L["c80"]}, set()),
        ("80D", r"\b80D\b|(?i:health insurance|medical insurance|mediclaim|preventive (?:health )?check|medical bills)",
         {L["d80"], L["d80Senior"], L["checkup"], L["d80"] * 2, L["d80"] + L["d80Senior"], L["d80Senior"] * 2},
         set()),
        ("80TTB", r"\b80TTB\b|(?i:of deposit interest)", {L["ttb"]}, set()),
        ("80TTA", r"\b80TTA\b", {L["tta"]}, set()),
        # The nil-tax salary (₹12.75 lakh) is the rebate limit plus the standard deduction, so it sits by either.
        ("standard deduction", r"standard deduction", {L["stdNew"], L["stdOld"], F.nil_salary}, set()),
        ("rebate", r"\brebate\b|\b87A\b|section 156\b|no tax (?:up to|on)|nil tax|zero-tax|pays? nothing|owe nothing|taxable income (?:of |up to )|(?:just|a little) over",
         {F.rebate_upto, F.rebate_max, F.nil_salary, L["rebateOld"], L["rebateOldMax"]}, set()),
        ("home-loan interest", r"24\s?\(b\)|interest on (?:a |the |your )?home loan|home[- ]loan interest|self-occupied|home you live in|(?<=lakh )of interest|interest cap|bank-loan interest",
         {L["home24b"], L["home24bLow"], L["hpLoss"]}, set()),
        ("house-property loss", r"loss (?:from|on) (?:house )?property|house-property loss|set(?: it)?[- ]off",
         {L["hpLoss"]}, set()),
        ("retirement cap", r"superannuation|EPF, NPS|together .{0,30}(?:EPF|NPS)|retirement money|employer money", {L["retireCap"]}, set()),
        ("gifts", r"\bgifts?\b", {L["giftFree"]}, set(), 40),
        ("meals", r"\bmeal", {L["meal"]}, set(), 12),
        ("cess", r"\bcess\b", set(), pct(L["cess"]) | {round(C.TOP_RATE * 100, 4)}, 4),  # "4% cess", not "12.5% plus cess"
        # Capital gains (TB.tax.SPECIAL and the 112A exemption)
        ("short-term gains", r"short[- ]term|\bSTCG\b|\b111A\b", set(), pct(sp["stcg111a"])),
        ("long-term gains", r"long[- ]term|\bLTCG\b|\b112A?\b|indexation",
         {L["ltcgExempt"]}, pct(sp["ltcg112a"], sp["ltcg112"], sp["ltcg112idx"])),
        ("crypto", r"crypto|virtual digital", set(), pct(sp["vda"])),
        ("winnings", r"lotter|game show|online game|winnings", set(), pct(sp["lottery"])),
        ("top rate", r"top (?:slab|rate)|\d+% slab|highest slab", set(), slab_rates | {round(C.TOP_RATE * 100, 4)}, 10),
        ("slab rates", r"slab rates?", set(), slab_rates, 20),
        ("nil band", r"nil (?:slab|band)|basic exemption|untaxed", {F.slabs[0][1]}, set(), 30),
        # Scheme data
        ("PPF", r"\bPPF\b|Public Provident", {schemes_retire.PPF["max"], schemes_retire.PPF["min"]},
         {schemes_retire.PPF["rate"], rates["ppf"]}),
        ("EPF", r"\bEPF\b|provident fund", {schemes_retire.EPF["thr"], schemes_retire.EPF["thr2"]},
         {schemes_retire.EPF["rate"], round(schemes_retire.EPF["ee"] * 100, 4)}),
        ("Sukanya", r"Sukanya|\bSSY\b", {D["ssy"]["max"], D["ssy"]["min"]}, {rates["ssy"]}),
        ("SCSS", r"Senior Citizens'? Savings|\bSCSS\b", {D["scss"]["max"], D["scss"]["min"]}, {rates["scss"]}),
        ("NSC", r"\bNSC\b|National Savings Certificate", set(), {rates["nsc"]}),
        ("KVP", r"Kisan Vikas|\bKVP\b", set(), {rates["kvp"]}),
        ("RBI bond", r"Floating Rate|RBI bond", set(), {schemes_more.RFRB["rate"]}),
        ("tax-saver FD", r"tax-saver (?:FD|fixed deposit|deposit)|five-year (?:bank )?(?:FD|deposit)|5-year (?:FD|deposit)",
         {D["fd"]["max"]}, {rates["td5"]}),
    ]
    case = ("80C", "80D", "80TTB", "80TTA")
    return [(x[0], re.compile(x[1], 0 if x[0] in case else re.I), x[2], x[3], x[4] if len(x) > 4 else WINDOW) for x in t]


def texts(b):
    """(field, text) for every prose field of a break."""
    for f in FIELDS:
        if b.get(f):
            yield f, b[f]
    for i, s in enumerate(b.get("steps", [])):
        for j, part in enumerate(s):
            yield "steps[%d]%s" % (i, ".title" if j == 0 else ""), part
    for k in ("need", "watch"):
        for i, s in enumerate(b.get(k, [])):
            yield "%s[%d]" % (k, i), s


def breaks():
    out = []
    for m in MODULES:
        for b in importlib.import_module("data." + m).B:
            out.append((m, b))
    return out


def figures_in(clause):
    """(start, end, kind, value, as written) for each money figure and percentage."""
    out = []
    for m in MONEY.finditer(clause):
        out.append((m.start(), m.end(), "money", money_value(m.group(1), m.group(2)), m.group(0).strip()))
    for m in PCT.finditer(clause):
        out.append((m.start(), m.end(), "pct", round(float(m.group(1)), 4), m.group(0).strip()))
    return out


def nearest(clause, fig, tps):
    """The topic whose word is nearest the figure (and has figures of its kind), or None."""
    s, e, kind = fig[0], fig[1], fig[2]
    best = None
    for name, rx, mv, pv, win in tps:
        if not (mv if kind == "money" else pv):
            continue
        for m in rx.finditer(clause):
            # A word after the figure counts double: "80C up to ₹1.5 lakh" is the usual order.
            d = s - m.end() if m.end() <= s else (2 * (m.start() - e) if m.start() >= e else 0)
            if d <= win and (best is None or d < best[0]):
                best = (d, name, mv if kind == "money" else pv)
    return best


def show(v, kind):
    if kind == "pct":
        return ("%g%%" % v)
    if v >= 1e7:
        return "₹%g crore" % (v / 1e7)
    if v >= 1e5:
        return "₹%g lakh" % (v / 1e5)
    return "₹{:,.0f}".format(v)


def scan():
    tps = topics()
    rows, total = [], 0
    for mod, b in breaks():
        for field, text in texts(b):
            for clause in CLAUSE.split(text):
                for fig in figures_in(clause):
                    total += 1
                    hit = nearest(clause, fig, tps)
                    if not hit:
                        continue
                    _, topic, allowed = hit
                    ok = any(abs(fig[3] - a) < 1e-6 for a in allowed)
                    rows.append(dict(mod=mod, slug=b["slug"], field=field, topic=topic, figure=fig[4],
                                     value=fig[3], kind=fig[2], ok=ok, allowed=sorted(allowed),
                                     clause=clause.strip()))
    return rows, total


def main():
    rows, total = scan()
    bad_rows = [r for r in rows if not r["ok"]]
    found = collections.Counter((r["slug"], r["topic"], r["figure"]) for r in bad_rows)
    if "--list" in sys.argv:
        for r in rows:
            print("%-4s %-34s %-22s %-14s %s" % ("ok" if r["ok"] else "BAD", r["slug"], r["topic"], r["figure"],
                                                 r["clause"][:100]))
    if "--draft" in sys.argv:
        out = [{"break": s, "topic": t, "figure": f, "count": c, "reason": ""} for (s, t, f), c in sorted(found.items())]
        print(json.dumps(out, indent=1, ensure_ascii=False))
        return
    with open(OK_FILE, encoding="utf-8") as fh:
        ok = json.load(fh)
    listed, bad = {}, []
    for e in ok:
        key = (e["break"], e["topic"], e["figure"])
        if key in listed:
            bad.append("duplicate whitelist entry %s / %s / %s" % key)
        if not e.get("reason", "").strip():
            bad.append("whitelist entry %s / %s / %s has no reason" % key)
        listed[key] = e
    slugs = {b["slug"] for _, b in breaks()}
    by = collections.defaultdict(list)
    for r in bad_rows:
        by[(r["slug"], r["topic"], r["figure"])].append(r)
    for key, c in sorted(found.items()):
        e = listed.get(key)
        if not e or c > e["count"]:
            r0 = by[key][0]
            bad.append("%s (data/%s.py): %s next to %s, which the site holds as %s; %d found, %d listed:"
                       % (key[0], r0["mod"], key[2], key[1], " / ".join(show(a, r0["kind"]) for a in r0["allowed"]),
                          c, e["count"] if e else 0))
            bad += ["    %s: %s" % (r["field"], r["clause"][:140]) for r in by[key]]
    for key, e in sorted(listed.items()):
        if key[0] not in slugs:
            bad.append("whitelist entry for %s: no such break" % key[0])
        elif found.get(key, 0) < e["count"]:
            bad.append("%s / %s / %s: listed %d, found %d; lower the count in break_figures_ok.json"
                       % (key + (e["count"], found.get(key, 0))))
    per = collections.Counter(r["topic"] for r in rows)
    print("%d figures in %d breaks; %d tied to a topic and checked (%s); %d mismatches, %d listed with a reason"
          % (total, len(breaks()), len(rows), ", ".join("%s %d" % kv for kv in per.most_common()), len(bad_rows),
             sum(e["count"] for e in ok)))
    if bad:
        print("\nFAIL break_figures:\n  " + "\n  ".join(bad))
        print("Fix the figure in data/*.py (or write it from taxjs.F), or add it to tests/break_figures_ok.json "
              "with a reason.")
        sys.exit(1)
    print("PASS break_figures")


if __name__ == "__main__":
    main()
