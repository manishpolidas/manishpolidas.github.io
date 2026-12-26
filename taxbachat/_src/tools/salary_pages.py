"""Y2: "income tax on ₹X salary" pages for tax year 2026-27, and a hub.

Every number on these pages comes from the site's own engine, static/tax.js, run once under node at build time.
Nothing here re-implements a slab, the rebate, the surcharge or the cess. The words for each salary are in _spg_content.py.
"""
import json
import os
import shutil
import subprocess
from pathlib import Path

import config as CFG
from taxjs import F

from ._spg_content import C, WRITTEN_FOR

SRC = Path(__file__).resolve().parent.parent
SALARIES = [500000, 600000, 700000, 800000, 900000, 1000000, 1100000, 1200000, 1275000, 1300000, 1400000, 1500000,
            1600000, 1800000, 2000000, 2200000, 2400000, 2500000, 3000000, 3500000, 4000000, 5000000, 7500000, 10000000]
PF_SHARE = 0.06  # employee EPF: 12% of a basic pay assumed to be 50% of gross


def deduction_sets():
    """The four sets of old-regime deductions the pages test, from TB.tax.L: none; 80C; 80C, 80D and own NPS under
    80CCD(1B); and those with home-loan interest at the section 24(b) limit. Same keys as static/t/spg-calc.js."""
    L = F.L
    dn = L["c80"] + L["d80"] + L["nps1b"]
    return {"none": {}, "c80": {"dedOld": L["c80"]}, "c80dn": {"dedOld": dn}, "loan": {"dedOld": dn, "hp": -L["home24b"]}}


def words(ui):
    """The Budget figures as the pages write them, all from static/tax.js (taxjs.F)."""
    L = F.L

    def amt(n):
        return ui.lakh(n) if n >= 1e5 else ui.inr(n)
    dn = L["c80"] + L["d80"] + L["nps1b"]
    return dict(
        std=amt(L["stdNew"]), stdO=amt(L["stdOld"]), c80=amt(L["c80"]), d80=amt(L["d80"]), nps1b=amt(L["nps1b"]),
        home=amt(L["home24b"]), ded3=amt(dn), dedAll=amt(dn + L["home24b"]), reb=amt(F.rebate_upto), rmax=amt(F.rebate_max),
        nil=amt(F.nil_salary), reliefEnd=amt(round(F.relief_end, -3)))


def sets_text(w):
    sets = [("none", "No deductions"),
            ("c80", f"80C of {w['c80']} (EPF, PPF, ELSS, life cover, school fees)"),
            ("c80dn", f"80C {w['c80']}, 80D {w['d80']} and NPS {w['nps1b']}"),
            ("loan", f"The above, and {w['home']} of home-loan interest")]
    short = {"none": "No deductions", "c80": f"80C {w['c80']}", "c80dn": "80C, 80D, NPS", "loan": "80C, 80D, NPS and home loan"}
    note = (f'<p class="small">80C (section 123 of the 2025 Act) is {w["c80"]} (EPF, PPF, ELSS, life cover, school fees); '
            f'80D (section 126) is health insurance of {w["d80"]}; NPS (old 80CCD(1B), section 124) is {w["nps1b"]} you pay '
            f'yourself; the home-loan row adds {w["home"]} of interest (old 24(b), section 22).</p>')
    return sets, short, note


def written_for(w):
    """The figures the hand-written words assume, as one line; WRITTEN_FOR in _spg_content.py holds the line they were
    written for. A Budget that changes any of them prints a Warning until the words are reread."""
    edges = ", ".join(f"{b[2] * 100:g}% from {b[0] / 1e5:g} lakh" for b in F.slabs)
    return (f"{F.year}: rebate up to {w['rmax']} on taxable income to {w['reb']}, standard deduction {w['std']} (old {w['stdO']}), "
            f"80C {w['c80']}, 80D {w['d80']}, NPS {w['nps1b']}, home loan {w['home']}; new slabs {edges}")


# One run of node: the engine under a fake window, every salary, both regimes, four sets of deductions.
NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const tax = ctx.window.TB.tax, Y = process.env.YEAR, SETS = JSON.parse(process.env.SETS);
const out = {};
for (const s of JSON.parse(process.env.SALS)) {
  const n = tax.compute({ salary: s, regime: "new", year: Y, age: 30 });
  const o = { s: s, nw: { ti: n.ti, std: n.std, slabTax: n.slabTax, rebate: n.rebate, relief: n.relief, surcharge: n.surcharge,
    surRate: n.surRate, cess: n.cess, total: n.total }, sets: {} };
  o.slabs = tax.slabsFor("new", 30, true, Y).map(function (b) {
    const part = Math.max(0, Math.min(n.ti, b.to) - b.from);
    return [b.from, b.to === Infinity ? null : b.to, b.rate, part, Math.round(part * b.rate)];
  });
  for (const k in SETS) {
    const b = tax.both(Object.assign({ salary: s, year: Y, age: 30 }, SETS[k]));
    o.sets[k] = { nw: b["new"].total, old: b.old.total, oldTi: b.old.ti, best: b.best, diff: b.diff };
  }
  let be = null;
  if (n.total > 0) {
    let lo = 0, hi = s;
    if (tax.compute({ salary: s, regime: "old", year: Y, age: 30, dedOld: s }).total <= n.total) {
      for (let i = 0; i < 60; i++) {
        const m = (lo + hi) / 2;
        if (tax.compute({ salary: s, regime: "old", year: Y, age: 30, dedOld: m }).total <= n.total) hi = m; else lo = m;
      }
      be = Math.ceil(hi);
      if (be % 1000 === 999) be += 1; // bisection lands a rupee short of a round figure
      if (tax.compute({ salary: s, regime: "old", year: Y, age: 30, dedOld: be }).total > n.total) throw new Error("breakeven check failed for " + s);
    }
  }
  o.be = be;
  o.nps = n.total - tax.compute({ salary: s, regime: "new", year: Y, age: 30, dedNew: 0.14 * 0.5 * s }).total;
  o.p24 = tax.compute({ salary: s, regime: "new", year: "2024-25", age: 30 }).total;
  o.raise1 = tax.compute({ salary: s + 100000, regime: "new", year: Y, age: 30 }).total - n.total;
  o.mr = tax.marginal({ salary: s, regime: "new", year: Y, age: 30 }, 10000);
  out[s] = o;
}
console.log(JSON.stringify(out));
"""

_ENGINE = {}


def engine():
    """The engine's figures for every salary. Fails the build loudly if node is missing or the engine does not run."""
    if _ENGINE:
        return _ENGINE
    node = shutil.which("node")
    if not node:
        raise RuntimeError("salary_pages: node is required at build time (the numbers come from static/tax.js) but was not found")
    env = dict(os.environ, TAX_JS=str(SRC / "static" / "tax.js"), SALS=json.dumps(SALARIES), YEAR=CFG.TAX_YEAR,
               SETS=json.dumps(deduction_sets()))
    r = subprocess.run([node, "-e", NODE], env=env, capture_output=True, text=True, timeout=120)
    if r.returncode != 0:
        raise RuntimeError("salary_pages: node failed running static/tax.js:\n" + r.stderr)
    for k, v in json.loads(r.stdout).items():
        _ENGINE[int(k)] = v
    return _ENGINE


def slug(s):
    if s >= 10000000:
        return "income-tax-on-1-crore-salary"
    return "income-tax-on-" + f"{s / 1e5:g}".replace(".", "-") + "-lakh-salary"


def build_pages(ui):
    E = engine()
    inr = ui.inr
    BASE = ui.BASE
    w = words(ui)
    SETS, SHORT, RNOTE = sets_text(w)
    EXEMPT, REB = F.nil_salary, F.rebate_upto
    std = F.L["stdNew"]
    now = written_for(w)
    if now != WRITTEN_FOR:
        print("Warning: salary pages: tools/_spg_content.py (and the hand-worked sentences in salary_pages.py) were written "
              f"for {WRITTEN_FOR}; static/tax.js now gives {now}. Reread each salary's words, then set WRITTEN_FOR.")

    def z(n):
        return "nil" if round(n) == 0 else inr(n)

    def pct(v):
        return f"{round(v * 100, 1):g}%"

    def label(s):
        return ui.lakh(s)

    def facts(s):
        d = E[s]
        n, sets = d["nw"], d["sets"]
        pf = round(s * PF_SHARE)
        tds = round(n["total"] / 12)
        take = round((s - n["total"] - pf) / 12)
        x = dict(
            L=label(s), ti=inr(n["ti"]), slabT=inr(n["slabTax"]), tax=z(n["total"]), tds=z(tds), take=inr(take),
            pf=inr(pf), old0=z(sets["none"]["old"]), old80c=z(sets["c80"]["old"]), old80dn=z(sets["c80dn"]["old"]),
            oldloan=z(sets["loan"]["old"]), be=inr(d["be"]) if d["be"] else "no amount", mr=pct(d["mr"]),
            raise1=z(d["raise1"]), nps=z(d["nps"]), p24=z(d["p24"]), head=inr(EXEMPT - s) if s < EXEMPT else "nothing", **w,
            eff=pct(n["total"] / s), sur=inr(n["surcharge"]), cess=inr(n["cess"]))
        return d, n, sets, pf, tds, take, x

    def cell(text, n=None, key=None, cls=""):
        a = f' data-spg="{key}" data-n="{n}"' if key else ""
        c = f' class="{cls}"' if cls else ""
        return f"<td{c}{a}>{text}</td>"

    def work_table(s, d, n, pf, tds, take):
        rows = [("Gross salary", "From your payslip", s, "gross"), ("Less standard deduction", "Flat, salaried, new regime", -n["std"], None),
                ("Taxable income", "", n["ti"], "ti")]
        for lo, hi, rate, part, t in d["slabs"]:
            if part:
                band = (f"Up to {ui.lakh(hi)}" if not lo else (f"Above {ui.lakh(lo)}" if hi is None else f"{ui.lakh(lo)} to {ui.lakh(hi)}"))
                rows.append((f"Slab: {band}", f"{pct(rate)} on {inr(part)}", t, None))
        rows.append(("Tax at slab rates", "", n["slabTax"], "slab"))
        if n["rebate"]:
            if n["ti"] <= REB:
                rows.append(("Less rebate, section 87A (now 156)", f"Up to {w['rmax']} when taxable income is {w['reb']} or less", -n["rebate"], "rebate"))
            else:
                rows.append(("Less rebate with marginal relief", f"Tax is capped at the {inr(n['ti'] - REB)} earned over {w['reb']}", -n["rebate"], "rebate"))
        if n["surcharge"]:
            rows.append((f"Add surcharge at {pct(n['surRate'])}", "On tax, for total income over ₹50 lakh", n["surcharge"], "surcharge"))
        if n["relief"]:
            rows.append(("Less marginal relief on surcharge", "", -n["relief"], "relief"))
        rows.append(("Add health and education cess", "4% of tax and surcharge", n["cess"], "cess"))
        rows.append(("Total income tax", "", n["total"], "tax"))
        rows.append(("Tax deducted each month, about", "Total tax divided by 12", tds, "tds"))
        rows.append(("Employee EPF each month, assumed", "12% of a basic pay set at 50% of gross", round(pf / 12), "pfm"))
        rows.append(("Monthly take-home after tax and EPF", "Assumption: other deductions left out", take, "take"))
        body = ""
        for lab, how, amt, key in rows:
            strong = key in ("ti", "tax", "take")
            hi = ' class="hi"' if strong else ""
            tr = (f'<tr{hi}><th scope="row">{lab}{f"<small>{how}</small>" if how else ""}</th>'
                  + cell(inr(amt) if amt >= 0 else "−" + inr(-amt), amt, key) + "</tr>")
            body += tr
        return ('<div class="tscroll"><table class="tt spg-t"><thead><tr><th>Step</th><th>Amount</th></tr></thead>'
                f"<tbody>{body}</tbody></table></div>")

    def regime_table(sets, nt):
        body = ""
        for k, name in SETS:
            r = sets[k]
            win = "Same" if r["diff"] == 0 else ("New" if r["best"] == "new" else "Old")
            body += (f'<tr><th scope="row">{SHORT[k]}</th>' + cell(inr(r["nw"]), r["nw"], f"{k}.new") + cell(inr(r["old"]), r["old"], f"{k}.old")
                     + f"<td>{win + ' by ' + inr(r['diff']) if r['diff'] else 'Same'}</td></tr>")
        return ('<div class="tscroll"><table class="tt spg-t"><thead><tr><th>Old-regime deductions</th><th>New regime</th>'
                f"<th>Old regime</th><th>Cheaper</th></tr></thead><tbody>{body}</tbody></table></div>")

    def calc_form(val, sal_label):
        age = [("30", "Under 60"), ("60", "60 to 79"), ("80", "80 or more")]
        return (
            f'<form class="plate spg-calc" id="spg-f" autocomplete="off" onsubmit="return false">'
            + ui.fs("Check your own numbers",
                    ui.fld("spg-sal", sal_label, "Before any deduction", "15,00,000", val=val)
                    + ui.sel("spg-set", "Old-regime deductions to test", [("none", "No deductions"), ("c80", "80C only"), ("c80dn", "80C, 80D, NPS"), ("loan", "Plus home loan")], small="The new regime allows none of these. 80C and 80D are now sections 123 and 126", pick="none")
                    + ui.fld("spg-oth", "Any other old-regime deductions", "HRA exemption, education loan interest, donations", "0")
                    + ui.sel("spg-age", "Your age on 31 March 2027", age, small="Only the old regime changes with age", pick="30"))
            + '</form><div class="plate out spg-out" id="spg-out" aria-live="polite"><h2>Tax year 2026-27</h2>'
              '<div id="spg-res"></div><p class="tpr"><button class="btn ghost" id="spg-print" type="button" hidden>Print or save as PDF</button></p></div>')

    css = (".spg-cta{margin:.2rem 0 .4rem}.spg-calc{margin:1rem 0 .6rem}.spg-out{margin:.6rem 0 1rem}.spg-t th[scope=row]{text-align:left;font-weight:600}"
           ".spg-t td{text-align:right;white-space:nowrap}.spg-t small{display:block;font-weight:400;color:var(--muted);font-size:12.5px}.spg-nb{display:flex;flex-wrap:wrap;gap:.4rem .9rem;margin:.8rem 0}"
           ".spg-nb a{min-height:40px;display:inline-flex;align-items:center}"
           ".spg-all{display:flex;flex-wrap:wrap;gap:0 .9rem;list-style:none;padding:0;margin:.4rem 0 .8rem}.spg-all a{min-height:40px;display:inline-flex;align-items:center}.spg-src{font-size:.9rem;color:var(--muted)}"
           ".spg-out h2{margin-top:0}#spg-res{min-height:460px}@media(min-width:560px){#spg-res{min-height:310px}}@media(min-width:560px){.spg-calc .fld{grid-template-columns:minmax(0,1fr) 220px}}")
    SOURCES = ('<section class="sp spg-src"><h2>Sources and checks</h2><p>Slabs, rebate, standard deduction, surcharge and cess '
               'for tax year 2026-27 were last checked on 10 December 2026 against the '
               '<a href="https://www.indiabudget.gov.in/" rel="noopener">Union Budget 2026-27 documents</a>, the '
               '<a href="https://www.indiacode.nic.in/" rel="noopener">Income-tax Act, 2025</a> and the '
               '<a href="https://www.incometax.gov.in/" rel="noopener">income tax e-filing portal</a>. Every figure comes from '
               'the same tax engine as our other calculators. Not reviewed by a chartered accountant: information, not advice. '
               'Section numbers in brackets are the Income-tax Act, 2025.</p></section>')

    out = []
    for i, s in enumerate(SALARIES):
        d, n, sets, pf, tds, take, x = facts(s)
        c = C[s]
        L = x["L"]
        nil = n["total"] == 0
        old_wins = [k for k, _ in SETS if sets[k]["best"] == "old" and sets[k]["diff"]]
        assert not old_wins, f"{s}: the old regime wins on {old_wins}; the words for this salary must change"
        lede = (f"On a {L} salary you pay no income tax in the new regime for 2026-27, and {x['old0']} in the old regime with no deductions. "
                f"The sum below shows why, and what you take home." if nil else
                f"On a {L} salary you pay {x['tax']} income tax in the new regime for 2026-27, about {x['tds']} a month. "
                f"The old regime costs {x['old0']} with no deductions. The sum below is worked slab by slab.")
        if nil and sets["none"]["old"] == 0:
            lede = (f"On a {L} salary you pay no income tax for 2026-27 in either regime. The sum below shows why, "
                    f"and what you take home.")
        if nil:
            be_txt = ("The new-regime tax is nil, so no amount of old-regime deductions can beat it and there is no breakeven. "
                      f"The {ui.tool('regime-breakeven-finder', 'breakeven finder')} shows where one first appears: above {w['nil']} of salary.")
        else:
            be_txt = (f"The old regime breaks even with the new at {x['be']} of deductions beyond its {w['stdO']} standard deduction. "
                      f"The usual set in the table is {w['dedAll']} before HRA. Try your own with the "
                      f"{ui.tool('regime-breakeven-finder', 'regime breakeven finder')}.")
        ps = "".join(f"<p>{p.format(**x)}</p>" for p in c["ps"])
        common = [
            (f"How much income tax will I pay on a {L} salary in 2026-27?",
             ("Nothing in the new regime and nothing in the old either." if sets["none"]["old"] == 0 else
              f"Nothing in the new regime, which is the default. The old regime costs {x['old0']} with no deductions and {x['oldloan']} "
              f"with 80C, 80D, NPS and {w['home']} of home-loan interest.") if nil else
             f"{x['tax']} in the new regime, including 4% cess. The old regime costs {x['old0']} with no deductions and {x['oldloan']} "
             f"with 80C, 80D, NPS and {w['home']} of home-loan interest, so the new regime is cheaper on every row of the table."),
            (f"What is the monthly TDS on a {L} salary?",
             ("No TDS. Tax is nil in the new regime, so your employer should deduct no TDS. Check that your payslip uses the new regime."
              if nil else f"About {x['tds']} a month in the new regime ({x['tax']} divided by 12). Employers project the year’s tax in April "
              "and adjust as bonuses or proofs arrive, so a month’s TDS can differ.")),
            (f"What will my monthly take-home be on a {L} salary?",
             f"About {x['take']} a month in the new regime, if your basic pay is 50% of gross and employee EPF is 12% of it "
             f"({x['pf']} a year). Professional tax, insurance and other deductions are not counted; your payslip has the real figure."),
        ]
        specific = [(q.format(**x), a.format(**x)) for q, a in c["faq"] if not q.startswith("How much tax on")]
        regime_q = (f"Which regime should I choose on a {L} salary?",
                    "The new regime. Its tax is already nil, and the old regime cannot do better than nil."
                    if nil else
                    f"The new regime, unless your old-regime deductions beyond the standard deduction reach {x['be']}. The table above "
                    f"shows the new regime cheaper by {inr(sets['loan']['diff'])} even with 80C, 80D, NPS and a {w['home']} home loan. "
                    f"You can switch each year when you file, if you have no business income.")
        if nil and sets["none"]["old"] == 0:
            regime_q = (regime_q[0], "Either: both cost nothing. Choose the new regime for the lack of paperwork; it is also the default.")
        raise_q = (f"What does a ₹1 lakh raise on a {L} salary cost in tax?",
                   (f"Nothing. At {label(s + 100000)} the new regime is still nil." if d["raise1"] == 0 else
                    f"Your tax goes from {x['tax']} to {inr(n['total'] + d['raise1'])} in the new regime, an extra {x['raise1']}.")
                   if nil else
                   f"Your tax goes from {x['tax']} to {inr(n['total'] + d['raise1'])} in the new regime, an extra {x['raise1']}, "
                   f"because the next rupees are taxed at about {x['mr']}.")
        faqs = [common[0]] + specific[:1] + [common[1], regime_q] + specific[1:] + [raise_q, common[2]]
        prev_s = SALARIES[i - 1] if i else None
        next_s = SALARIES[i + 1] if i + 1 < len(SALARIES) else None
        def sal_link(slug_, text, q="salary"):
            # Targets that read the salary from the query: old-vs-new (calc.js), salary-simulator (sim.js) and
            # hra-calculator (tools.js, field id "salary"). spg-calc.js keeps the value in step with the mini calculator.
            return f'<a href="{BASE}{slug_}/?{q}={s}" data-spg-q="{q}">{ui.E(text)}</a>'
        nb = "".join(f'<a href="{BASE}{slug(t)}/">Income tax on {label(t)} salary</a>' for t in (prev_s, next_s) if t)
        # ---- BEGIN seo-links L1: every other salary page, as a compact list
        every = ('<nav aria-label="Income tax on other salaries"><p class="small">Income tax on other salaries:</p><ul class="spg-all">'
                 + "".join(f'<li><a href="{BASE}{slug(t)}/">{label(t)}</a></li>' for t in SALARIES if t != s) + "</ul></nav>")
        # ---- END
        body = (
            f'<article class="bp">{ui.crumb((BASE + "income-tax-on-salary/", "Income tax on salary"), (None, L))}'
            f'<h1>Income tax on a {L} salary, 2026-27</h1><p class="lede">{lede}</p>'
            f'<p class="spg-cta"><a class="btn" id="spg-cmp" href="{BASE}old-vs-new/?salary={s}" data-spg-q="salary">Compare old and new regime at {L}</a></p>'
            f'{calc_form(inr(s, True)[1:], "Gross salary for the year")}'
            f'<div class="prose">'
            f"<section><h2>The sum for a {L} salary</h2><p>New regime, salaried resident under 60, tax year 2026-27. "
            f"The standard deduction is {w['std']}.</p>{work_table(s, d, n, pf, tds, take)}</section>"
            f"<section><h2>Old or new regime on {L}?</h2><p>The old regime allows the deductions below; the new regime allows none of them, "
            f"so its figure does not change from row to row. {be_txt}</p>{regime_table(sets, n['total'])}{RNOTE}</section>"
            f"<section><h2>What a {L} salary means for your tax</h2>{ps}</section>"
            f"<section><h2>Questions about tax on {L}</h2>{ui.faq(faqs)}</section>"
            f'<section class="sp"><h2>Nearby salaries and tools</h2><div class="spg-nb">{nb}'
            f'<a href="{BASE}income-tax-on-salary/">All salaries</a></div>{every}<p>Compare in full with the '
            f"{sal_link('old-vs-new', 'old vs new regime calculator')}, build your pay with the "
            f"{sal_link('salary-simulator', 'salary simulator')}, or work out your HRA exemption with the "
            f"{sal_link('hra-calculator', 'HRA calculator')}. The slab by slab sum for any income is in the "
            f"{ui.tool('income-tax-slab-calculator', 'income tax slab calculator')}.</p></section></div>{SOURCES}</article>")
        title = f"Income tax on {L} salary 2026-27 | TaxBachat"
        assert len(title) < 60, title
        desc = (f"Income tax on a {L} salary in 2026-27: nil in the new regime. Worked sum, old vs new regime, monthly TDS and take-home." if nil else
                f"Income tax on a {L} salary in 2026-27: {x['tax']} in the new regime. Worked sum, old vs new regime, monthly TDS and take-home.")
        out.append(dict(rel=slug(s) + "/", title=title, desc=desc, body=body, scripts=("tax.js", "t/spg-calc.js"), css=css,
                        data={"salary": s}))

    # The hub: every salary in one table.
    rows = ""
    for s in SALARIES:
        d = E[s]
        n, sets = d["nw"], d["sets"]
        rows += (f'<tr><th scope="row"><a href="{BASE}{slug(s)}/">{label(s)}</a></th>' + cell(z(n["total"]).capitalize() if n["total"] == 0 else inr(n["total"]), n["total"], f"{s}.new")
                 + f"<td>{z(round(n['total'] / 12)).capitalize() if n['total'] == 0 else inr(n['total'] / 12)}</td>"
                 + cell(inr(sets["none"]["old"]), sets["none"]["old"], f"{s}.old0") + cell(inr(sets["loan"]["old"]), sets["loan"]["old"], f"{s}.oldloan") + "</tr>")
    hub_table = ('<div class="tscroll"><table class="tt spg-t spg-hub"><thead><tr><th>Salary</th><th>New regime tax</th><th>A month</th>'
                 f'<th>Old regime, no deductions</th><th>Old regime, with {w["dedAll"]} of deductions</th></tr></thead>'
                 f"<tbody>{rows}</tbody></table></div>")
    bes = [E[s]["be"] for s in SALARIES if s > EXEMPT and E[s]["be"]]
    be_lo, be_hi = ui.lakh(round(min(bes), -4)), ui.lakh(round(max(bes), -4))
    # Slabs above the rebate limit, as salary: "15% to ₹16.75 lakh of salary, 20% to ₹20.75 lakh, ... and 30% above".
    up = [b for b in F.slabs if b[1] is None or b[1] > REB]
    steps = [f"{pct(r)} to {ui.lakh(hi + std)}" for _, hi, r in up if hi is not None]
    steps[0] += " of salary"
    slab_words = ", ".join(steps[:-1]) + f", {steps[-1]} and {pct(up[-1][2])} above" if len(steps) > 1 else f"{steps[0]} and {pct(up[-1][2])} above"
    hub_faq = ui.faq([
        (f"Up to what salary is income tax nil in {F.year}?", f"{w['nil']} in the new regime, for a resident. The {w['std']} standard "
         f"deduction leaves {w['reb']} of taxable income, and the rebate under section 87A (now 156) covers all the tax on it. Above that "
         f"marginal relief limits the tax to the income over {w['reb']} until about {w['reliefEnd']} of salary."),
        ("Why is the tax on ₹13 lakh so much lower than on ₹14 lakh?", "At ₹13 lakh marginal relief still applies and tax is "
         f"{inr(E[1300000]['nw']['total'])}. At ₹14 lakh relief has run out and the slabs charge {inr(E[1400000]['nw']['total'])}."),
        ("Is the old regime ever cheaper than the new on these salaries?", "Not on the four sets of deductions in the table: none, 80C, "
         f"80C with 80D and NPS, and those with {w['home']} of home-loan interest. It takes HRA or other large deductions to reach the breakeven, "
         f"which is {be_lo} to {be_hi} above the standard deduction from ₹13 lakh upwards."),
        ("Where do the numbers come from?", "From the tax engine this site’s calculators use, run on each salary. The take-home figures "
         "assume a basic pay of 50% of gross and employee EPF of 12% of basic, and leave out professional tax and other deductions."),
        ("My salary is not listed. What do I do?", "Use the calculator on this page, or the pages for the salaries just above and below yours: "
         "tax rises by roughly the marginal rate on each extra lakh."),
    ])
    hub_body = (
        f'<article class="bp">{ui.crumb((None, "Income tax on salary"))}<h1>Income tax on salary, 2026-27</h1>'
        f'<p class="lede">What you pay on every salary from ₹5 lakh to ₹1 crore: nil up to {w["nil"]} in the new regime, then '
        f"the slabs, and a surcharge above ₹50 lakh of income. Pick your salary, or type it below.</p>"
        f'{calc_form("", "Gross salary for the year")}<div class="prose">'
        f"<section><h2>Tax by salary</h2><p>New regime for a salaried resident under 60, with the {w['std']} standard deduction and "
        f"4% cess. The last column is the old regime with 80C of {w['c80']}, 80D of {w['d80']}, NPS of {w['nps1b']} and {w['home']} of home-loan interest.</p>{hub_table}</section>"
        f"<section><h2>How to read the table</h2>"
        f"<p>Three things change the tax as salary grows. Up to {w['nil']} the rebate removes all of it. Between about {w['nil']} and "
        f"{w['reliefEnd']} marginal relief means each extra rupee costs almost a rupee, which is why a ₹13 lakh salary leaves you less in hand "
        f"than {w['nil']}. Beyond that the slabs apply: {slab_words}.</p>"
        f"<p>Above {ui.lakh(5e6 + std)} of salary a surcharge of 10% is added to the tax, and 15% above {ui.lakh(1e7 + std)}, each time softened by marginal relief. "
        f"The old regime costs more on every row here. The page for your salary shows how many rupees of deductions it takes to break even.</p></section>"
        f"<section><h2>Questions</h2>{hub_faq}</section>"
        f'<section class="sp"><h2>Related</h2><p>{ui.tool("old-vs-new", "Old vs new regime calculator")}, '
        f'{ui.tool("regime-breakeven-finder", "regime breakeven finder")}, {ui.tool("salary-simulator", "salary simulator")} and '
        f'{ui.tool("hra-calculator", "HRA calculator")}. For a full plan, see {ui.tool("professional-tax-planning", "professional tax planning")}.</p></section></div>{SOURCES}</article>')
    out.insert(0, dict(rel="income-tax-on-salary/", title="Income tax on salary 2026-27, by amount | TaxBachat",
                       desc="Income tax on every salary from ₹5 lakh to ₹1 crore in 2026-27: new vs old regime, monthly TDS and where the tax starts.",
                       body=hub_body, scripts=("tax.js", "t/spg-calc.js"), css=css, data={"salaries": SALARIES}))
    return out


def tools(ui):
    return []


def pages(ui):
    return build_pages(ui)
