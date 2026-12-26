"""Business regime switch checker: for people with business or professional income, the tax in both regimes and
whether leaving the new regime (or coming back to it) is still open to them, under section 202(4)(a) of the
Income-tax Act, 2025. Script: static/t/regime-switch.js. See _src/TOOLS.md.

The law, as read on 25 December 2026 in the local Gazette text of the Act (egazette 2025/265620.pdf):
- Section 202(1), Gazette page 226: the new-regime slabs apply "unless the person exercises the option in the
  manner provided under sub-section (4)".
- Section 202(4)(a), Gazette page 228, for "a person having income from business or profession": (i) the option is
  exercised "on or before the due date specified under section 263(1)"; (ii) "such option, once exercised, shall
  apply to subsequent tax years"; (iii) "such option, once exercised, may be withdrawn only once for a tax year
  other than the tax year for which it was exercised"; (iv) "after such withdrawal, the person shall never be
  eligible to exercise the option under this sub-section, except where such person ceases to have any income from
  business or profession, and in such a case the option under clause (b) shall be available".
- Section 202(4)(b): with no business or professional income, the option goes "along with the return of income to
  be furnished under section 263(1) for the tax year", every year.
- Section 536(2)(f), Gazette page 491: an option "exercised, by an assessee under any provision of the repealed
  Income-tax Act and in force immediately before the commencement of this Act" is deemed exercised under the
  corresponding provision of the 2025 Act.
- Finance Act, 2026 (No. 4 of 2026, egazette 2026/271439.pdf), section 56: in section 202, "in sub-section (2), in
  clause (a), sub-clause (iii) shall be omitted" (the section 144 SEZ deduction). Section 202(4) is not changed.
- Income-tax Rules, 2026, rule 136 (Table, serial 4: section 202(4)): the option "to be exercised or withdrawn ...
  shall be in the return of income to be furnished under section 263(1) for such tax year". No separate form.
- e-filing portal, "Salaried Individuals for AY 2026-27" (the 1961 Act): Form 10-IEA to opt out and to come back,
  "on or before the due date u/s 139(1)", and coming back "is available only once in lifetime".
"""
import json
import shutil
import subprocess
from pathlib import Path

import config as C
from tools import tax_calendar as TC

VERIFIED = "2026-12-25"

S_ACT = ("Income-tax Act, 2025 (Gazette): section 202(1) and 202(4)(a) and (b), the new regime and the option to leave "
         "it, Gazette pages 226 to 228; section 536(2)(f), options made under the 1961 Act, Gazette page 491",
         "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
S_FA = ("Finance Act, 2026 (No. 4 of 2026), Gazette of India, 30 March 2026: section 56 amends section 202(2) only; "
        "section 202(4) is unchanged", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
S_RULES = ("Income-tax Rules, 2026, rule 136: the option under section 202(4) is exercised or withdrawn in the return "
           "under section 263(1)",
           "https://www.incometaxindia.gov.in/documents/d/guest/en-notified-it-rules-2026-20-03-2026-pdf")
S_PORTAL = ("Income-tax e-filing portal: Salaried individuals for AY 2026-27 (business case: Form 10-IEA to opt out "
            "and to come back, once in a lifetime, under the 1961 Act, old section 115BAC, now section 202)",
            "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")
S_FAQ = ("Income-tax e-filing portal: Income Tax Returns FAQs under the Income-tax Act, 2025 (due dates, section 263)",
         "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/%20income%20tax%20returns-faq")

# The worked example: a freelancer with no salary. Its tax comes from static/tax.js, run once under node.
EX = dict(biz=1800000, oth=100000, ded=250000, hl=200000, age=35)

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax, e = JSON.parse(process.env.EX);
const o = { year: process.env.YEAR, age: e.age, other: e.biz + e.oth, dedOld: e.ded, hp: -e.hl };
const b = T.both(o);
// The least old-regime deductions (with the same home-loan interest) at which the old regime costs less.
let lo = 0, hi = e.biz + e.oth, be = null;
const oldWins = (d) => { const x = T.both(Object.assign({}, o, { dedOld: d })); return x.old.total < x["new"].total; };
if (oldWins(hi)) { while (hi - lo > 1) { const m = Math.floor((lo + hi) / 2); if (oldWins(m)) hi = m; else lo = m; } be = hi; }
process.stdout.write(JSON.stringify({ n: b["new"].total, o: b.old.total, tin: b["new"].ti, tio: b.old.ti, be: be }));
"""


def _example():
    node = shutil.which("node")
    if not node:
        raise RuntimeError("regime_switch: node is required at build time (the example comes from static/tax.js)")
    env = {"TAX_JS": str(Path(__file__).resolve().parent.parent / "static" / "tax.js"), "EX": json.dumps(EX),
           "YEAR": C.TAX_YEAR, "PATH": "/usr/bin:/bin:/usr/local/bin"}
    r = subprocess.run([node, "-e", _NODE], env=env, capture_output=True, text=True, timeout=60)
    if r.returncode:
        raise RuntimeError("regime_switch: node failed running static/tax.js:\n" + r.stderr)
    return json.loads(r.stdout)


def _due():
    """The 2026-27 return due dates: business with no audit and no business (config.DEADLINES), audit cases (the tax
    calendar, where its status says whether the date is set or only the usual one)."""
    au = {i["id"]: i for i in TC.items()}["itr-audit-ty2627"]
    d = lambda k: {"iso": C.DEADLINES[k]["iso"], "long": C.DEADLINES[k]["long"], "usual": False}
    return {"noaudit": d("itrbiz"), "nobiz": d("itr"),
            "audit": {"iso": au["iso"], "long": _words(au["iso"]), "usual": au["status"] == "usual"}}


def _words(iso):
    """2027-10-31 -> 31 October 2027."""
    months = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
              "November", "December"]
    return f"{int(iso[8:])} {months[int(iso[5:7]) - 1]} {iso[:4]}"


def tools(ui):
    E, fld, sel, seg, fs, opt, tool, brk = ui.E, ui.fld, ui.sel, ui.seg, ui.fs, ui.opt, ui.tool, ui.brk
    inr = ui.inr
    ex = _example()
    due = _due()

    form = (
        fs("Your income for tax year 2026-27",
           fld("biz", "Business or professional profit", "Profit after expenses, or the profit you declare on a "
               "presumptive scheme (section 58, old 44AD and 44ADA). Trading in futures and options counts as "
               "business", "18,00,000")
           + fld("sal", "Salary, if any", "Gross salary, before the standard deduction", p="salary")
           + fld("oth", "Other income", "Interest, rent after its 30% deduction, and the rest")
           + fld("age", "Your age on 31 March 2027", "Over 60 or 80 changes the old regime only", "35", p="age"))
        + fs("What you could claim in the old regime",
             fld("ded", "Old-regime deductions", "Section 123 (old 80C), section 126 (old 80D), section 124 (old "
                 "80CCD(1B)) and the rest, the total you can claim this year")
             + fld("hl", "Home-loan interest on the home you live in", "Old regime only. The tax engine applies "
                   "the cap", p="home"))
        + fs("Your past choices",
             sel("hist", "Before tax year 2026-27, with business income, did you leave the new regime?", [
                 ("never", "No, I have always been in the new regime"),
                 ("out", "Yes, I opted out and I am still in the old regime"),
                 ("back", "Yes, I opted out and later came back to the new regime"),
                 ("unsure", "I am not sure")],
                 "Opting out was Form 10-IEA under the 1961 Act, for tax years 2023-24 to 2025-26")
             + seg("audit", "Do your accounts need a tax audit for 2026-27?", [("no", "No"), ("yes", "Yes")],
                   "It sets your return’s due date. Not sure? Use the tax audit checker"))
    )

    small_print = ("Information, not advice. The rules are section 202(4) of the Income-tax Act, 2025 and rule 136 of "
                   "the Income-tax Rules, 2026. It leaves out capital gains, losses brought forward and surcharge planning; a chartered accountant can check a "
                   "choice that is hard to undo.")

    rules = ui.table(
        ["Your history with business income", "Leave the new regime in your 2026-27 return?", "Come back later?"],
        [["Always in the new regime", "Yes", "Yes, once"],
         ["Opted out, still in the old regime", "Already out: it carries on by itself", "Yes, once"],
         ["Opted out, then came back", "No, while you have business income", "Already used"]])

    sections = [
        ("Who this is for", "<p>This checker is for people with <b>business or professional income</b>: "
         "freelancers, consultants, shop owners, traders in futures and options, and doctors or lawyers in practice. "
         "If your income is a salary, interest, rent or capital gains, with no business income, you choose a regime "
         "afresh every year in a return filed by the due date, and nothing here binds you: use the "
         f"{tool('old-vs-new', 'old vs new regime calculator')} instead.</p>"),
        ("How the calculator works", ui.steps([
            ("Works out your tax both ways", "Your business profit, salary and other income go through the same tax "
             "engine as the rest of this site. The old regime gets your deductions and home-loan interest; the new "
             "regime gets its lower slabs and its rebate."),
            ("Reads your past choices", "Section 202(4)(a) lets a person with business income leave the new regime, "
             "and come back to it only once. The calculator says which of these steps is still open to you."),
            ("Says what happens if you switch", "Leaving applies to this year and every later year until you come "
             "back. Coming back is final while you have business income."),
            ("Gives the deadline", "The choice is made in your return for 2026-27, filed by its due date, which "
             "depends on whether your accounts need a tax audit. The result names the date."),
            ("Shows where the old regime starts to win", "The smallest total of old-regime deductions at which the "
             "old regime costs less, so you can judge whether it will still win in later years."),
        ])),
        ("The rules for business income", ui.bullets([
            "<b>The new regime is the default.</b> Section 202(1) of the Income-tax Act, 2025 (old 115BAC) taxes you "
            "at the new-regime slabs unless you exercise the option to leave (Gazette page 226).",
            "<b>Leaving is made in a return filed on time.</b> With business income the option must be exercised "
            "“on or before the due date specified under section 263(1)” (section 202(4)(a)(i), Gazette page 228). "
            "Rule 136 of the Income-tax Rules, 2026 says the option is exercised or withdrawn in the return of income "
            "itself: there is no separate form for 2026-27. Form 10-IEA was the form under the 1961 Act.",
            "<b>Once out, you stay out.</b> “Such option, once exercised, shall apply to subsequent tax years” "
            "(section 202(4)(a)(ii)). You don’t choose again each year.",
            "<b>You can come back only once.</b> “Such option, once exercised, may be withdrawn only once for a tax "
            "year other than the tax year for which it was exercised” (section 202(4)(a)(iii)).",
            "<b>After coming back, the old regime is closed.</b> You are “never” again eligible to leave, “except "
            "where such person ceases to have any income from business or profession”; in a year with no business "
            "income you choose each year like anyone else (section 202(4)(a)(iv) and (b)).",
            "<b>Choices made under the 1961 Act carry over.</b> An option “in force immediately before the "
            "commencement of this Act” is treated as made under the 2025 Act (section 536(2)(f), Gazette page 491). "
            "So an opt-out on Form 10-IEA for 2025-26 or earlier still has you in the old regime.",
            "<b>The Finance Act, 2026 did not change this.</b> Its section 56 changes only section 202(2) (it removes "
            "the special economic zone deduction, section 144, from the list the new regime disallows).",
        ])),
        ("Where you stand", rules),
        ("A worked example", f"<p>Ravi is a 35-year-old consultant with no salary. In 2026-27 his profit is "
         f"{inr(EX['biz'])} and he has {inr(EX['oth'])} of interest. In the old regime he could claim "
         f"{inr(EX['ded'])} of deductions and {inr(EX['hl'])} of home-loan interest.</p>" + ui.table(
            ["", "New regime", "Old regime"],
            [["Taxable income", inr(ex["tin"]), inr(ex["tio"])],
             ["Tax with cess", inr(ex["n"]), inr(ex["o"])]])
         + (f"<p>The new regime costs {inr(ex['o'] - ex['n'])} less, so he stays in it and files nothing extra. "
            if ex["n"] <= ex["o"] else
            f"<p>The old regime costs {inr(ex['n'] - ex['o'])} less. ")
         + (f"The old regime would win only once his old-regime deductions reached about {inr(-(-ex['be'] // 1000) * 1000)} (with the same "
            "home-loan interest). If he opted out to chase a small saving and his deductions later fell, coming "
            "back would use his one chance, and the old regime would then be closed to him while he has business "
            "income.</p>" if ex["be"] else "At his income the old regime does not win at any level of deductions.</p>")),
        ("Questions", ui.faq([
            ("I am salaried with no business income. Does the once-only rule apply to me?", "No. With no business "
             "or professional income you choose the regime every year in your return, filed by the due date. "
             f"Your choice at work sets only the TDS. See the "
             f"{tool('old-vs-new', 'old vs new regime calculator')}."),
            ("Is trading in shares or futures and options business income?", "Futures and options trading is usually "
             "treated as business income, so the once-only rule applies. Delivery-based share investing is usually "
             "capital gains, which is not business income. If you are not sure how your trades are taxed, a "
             "chartered accountant can look at them."),
            ("Which form do I file to opt out for 2026-27?", "None separately, as we read rule 136 of the "
             "Income-tax Rules, 2026: the option is exercised, or withdrawn, in the return itself (ITR-3, or ITR-4 "
             "on a presumptive scheme), filed by the due date. Form 10-IEA was the form under the 1961 Act. Check the "
             "regime question in the return form when you file."),
            ("What if I file late?", "A late return (section 263(4), old 139(4)) is not filed by the due date, so as "
             "we read section 202(4)(a)(i) it cannot carry a new opt-out: you are taxed in the new regime for that "
             "year. If you are already out, the option carries on (section 202(4)(a)(ii)); whether a late return can "
             "carry a withdrawal is not spelt out, so file on time if you mean to come back."),
            ("I came back to the new regime under the 1961 Act. Have I used my one chance?", "Most likely yes. The "
             "e-filing portal says coming back “is available only once in lifetime” for people with business income, "
             "and section 536(2) keeps what was done under the 1961 Act. The 2025 Act does not say in so many words "
             "how an earlier withdrawal counts, so ask a chartered accountant if a lot turns on it."),
            ("I chose the new regime before 2023-24, when the old regime was the default. Does that count?", "Before "
             "tax year 2023-24 the choice worked the other way round: the new regime was the option. How a choice "
             "made then counts now is not spelt out in the 2025 Act; ask a chartered accountant."),
            ("I stopped my business. Can I choose every year again?", "Yes, in the years you have no business or "
             "professional income: section 202(4)(a)(iv) then sends you to clause (b), the yearly choice. If you "
             "start a business again, the once-only rule applies again."),
        ])),
    ]

    return [dict(
        slug="business-regime-switch-checker", rbar=True,
        group="business", also=["tax"], order=12,
        name="Business regime switch checker",
        blurb="With business income, leaving the new regime is hard to undo. See your tax both ways and whether the switch is still open.",
        keywords=["regime switch", "opt out new regime", "10-iea", "form 10iea", "115bac", "section 202",
                  "freelancer regime", "trader regime", "f&o regime", "come back to new regime", "withdraw option",
                  "once in a lifetime"],
        who=["biz"],
        h1="Business regime switch checker",
        lede="For freelancers, professionals and traders with business income, who can leave the new regime but "
             "come back to it only once. Enter your income, your old-regime deductions and your past choices to see "
             "your tax both ways, whether the switch is still open to you, and the deadline.",
        title=f"Business regime switch checker: old or new regime with business income, {C.TAX_YEAR} | TaxBachat",
        desc="Business regime switch checker for freelancers and traders: old vs new regime tax, whether you can opt "
             "out or return once (section 202(4)), the return due date.",
        form=form,
        script="t/regime-switch.js",
        example={"biz": "1800000", "oth": "100000", "ded": "250000", "hl": "200000", "age": "35", "hist": "never",
                 "audit": "no"},
        data={"due": due, "year": C.TAX_YEAR},
        next=[("freelancer-tax-calculator", "Freelancer tax calculator"),
              ("presumptive-tax-calculator", "Compare presumptive tax"),
              ("tax-audit-checker", "Do you need a tax audit?"),
              ("advance-tax-calculator", "Work out your advance tax")],
        related=["choose-the-cheaper-regime", "presumptive-tax-for-professionals",
                 "presumptive-tax-for-small-business", "advance-tax"],
        assume="Assumes a resident individual with business or professional income for 2026-27, and that your "
               "deductions are ones the old regime allows.",
        small=small_print,
        sections=sections,
        sources=[S_ACT, S_FA, S_RULES, S_PORTAL, S_FAQ],
        verified=VERIFIED,
    )]
