"""Co-operative society tax calculator (round 72, English only): the section 149 deduction (old 80P) by activity, tax
at the normal co-operative rates with alternate minimum tax, against the section 203 option (old 115BAD) and, for a
new manufacturing society, the section 204 option (old 115BAE). Script: static/t/coop-tax.js. Tests:
tests/coop_tax.json. CSS prefix: cq-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 149 (pages 180 to 182): (2)(a) the whole profit of banking or credit to members, a cottage industry,
    marketing members' produce, supplying farm inputs to members, processing without power, collective disposal of
    members' labour, fishing; (2)(b) a primary society supplying milk, oilseeds, fruits or vegetables to a federal
    society, the Government or a local authority or a Government company, "the whole of the amount of profits";
    (2)(c) other activities, up to "₹ 100000, if the society is a consumers' co-operative society; and ₹ 50000, in
    any other case"; (2)(d) interest or dividends from investments in other co-operative societies; (2)(e) letting
    of godowns or warehouses; (2)(f) interest on securities and house property income where "the gross total income
    does not exceed ₹ 20000", not for a housing society, urban consumers' society, transport society or one
    manufacturing with power; (3) labour and fishing societies only where voting is restricted; (4) after the
    section 138 deduction; (5) not a co-operative bank other than a primary agricultural credit society or a primary
    co-operative agricultural and rural development bank.
    Finance Act, 2026, section 48 amends it: "cotton seed, cattle feed," inserted in (2)(b); (2)(d) split into
    "(i) interest; or (ii) dividends"; sub-section (6) definitions. Section 49 substitutes section 150 (a federal
    co-operative's dividends from companies, to tax year 2028-29).
  - Section 203 (pages 228 to 229): 22% at the option of a resident co-operative society, total income without
    Chapter VIII deductions other than section 146 ("or 150" added by Finance Act, 2026, section 57), losses and
    depreciation from those deductions gone (203(3)); option by the return due date (203(5)), not withdrawn (203(6));
    203(7) (inserted by the Finance Act, 2026): section 149(2)(d)(ii) dividends allowed up to "the amount of dividend
    distributed by it to its members at least one month before the due date".
  - Section 204 (page 229): 15% for a society "set-up and registered on or after the 1st April, 2023" that "has
    commenced manufacturing or production ... on or before the 31st March, 2024"; 22% on income not from
    manufacturing.
  - Section 206(2) (pages 240 to 241): alternate minimum tax at 15% for a co-operative society on adjusted total
    income = total income + Chapter VIII-C deductions "other than section 149" + section 46 less depreciation;
    applies only to a person who claimed such a deduction (206(2)(c)); not to one who opted for 203 or 204 (206(2)(d)).
Finance Act, 2026: First Schedule, Part I-B, Paragraph B (rates) and Paragraph F, Table 1, Sl. No. 3 (surcharge);
section 3(4)(b) Table Sl. No. 4 (AMT surcharge) and Sl. No. 12 (10% under 203 or 204). All rates and the 149 limits:
TB.tax.AMT and TB.tax.COOP in static/tax.js.
Not in the Act, so hedged on the page: the section 204 option is worked as if all income is from manufacturing; the
section 138 overlap (149(4)) and the 150 deduction are left out; the AMT credit is shown, not carried."""
import json
import shutil
import subprocess

import taxjs

SLUG = "co-operative-society-tax-calculator"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 149, deduction for "
       "co-operative societies (Gazette pages 180 to 182); sections 203 and 204, the co-operative society options "
       "(pages 228 to 229); section 206(2), alternate minimum tax (pages 240 to 241) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette of India, 30 March 2026): sections 48, 49, 57 and 58 (amending sections 149, 150, 203 "
      "and 204); section 3(4)(b) Table Sl. Nos. 4 and 12; First Schedule, Part I-B, Paragraphs B and F (e-Gazette)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".cq-l{margin:6px 0 0;padding-inline-start:20px}.cq-l li{margin:4px 0}"

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax;
console.log(JSON.stringify({ C: T.COOP, A: T.AMT }));
"""
_d = None


def rates():
    """TB.tax.COOP and TB.tax.AMT, read from static/tax.js once per build."""
    global _d
    if _d is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("coop_tax: node is required at build time (rates come from static/tax.js)")
        r = subprocess.run([node, "-e", _NODE], env={"PATH": "", "TAX_JS": str(taxjs.TAX_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("coop_tax: node failed running static/tax.js:\n" + r.stderr)
        _d = json.loads(r.stdout)
    return _d


def pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def tools(ui):
    fs, fld, sel, chk, opt = ui.fs, ui.fld, ui.sel, ui.chk, ui.opt
    d = rates()
    C, A = d["C"], d["A"]
    r203, r204, rs, ramt = pc(C["opt203"]), pc(C["opt204"]), pc(C["optSur"]), pc(A["coop"])
    form = (
        fs("The society",
           sel("kd", "Kind of society", [("gen", "Other co-operative society"),
                                         ("cons", "Consumers' co-operative society (not urban)"),
                                         ("ucons", "Urban consumers' co-operative society"),
                                         ("hous", "Housing, transport or manufacturing-with-power society"),
                                         ("bank", "Co-operative bank (not a primary agricultural credit society or rural development bank)")],
               pick="gen")
           + fld("gti", "Gross total income", "All heads together, after set-off, before deductions", "12,00,000"))
        + fs("Income that section 149 covers (included in the gross total income)",
             fld("a", "Profit from credit to members, cottage industry, marketing members' produce, farm inputs, "
                      "processing without power, members' labour or fishing", "Section 149(2)(a): all of it")
             + fld("b", "Profit of a primary society supplying members' milk, oilseeds, cotton seed, cattle feed, fruit or "
                        "vegetables to a federal society, the Government or a Government company", "Section 149(2)(b): all of it")
             + fld("c", "Profit from any other activity", "Section 149(2)(c): up to a limit")
             + fld("di", "Interest from investments in other co-operative societies", "Section 149(2)(d)(i)")
             + fld("dv", "Dividends from investments in other co-operative societies", "Section 149(2)(d)(ii)")
             + fld("e", "Rent from letting godowns or warehouses", "Section 149(2)(e)")
             + fld("f", "Interest on securities and house property income", "Section 149(2)(f): only if gross total income is small"))
        + fs("Other deductions and the options",
             fld("s146", "Section 146 deduction (new employees)", "Allowed under every option")
             + fld("oth", "Other Chapter VIII-C deductions claimed", "Profit-linked deductions other than sections 146 and 149")
             + fld("s46", "Section 46 deduction less the depreciation those assets would get", "For alternate minimum tax")
             + fld("divpaid", "Dividend paid to your members at least a month before the return due date",
                   "Under the section 203 option, co-operative dividends are allowed up to this")
             + chk("m204", "A new manufacturing society eligible for section 204",
                   "Set up and registered on or after 1 April 2023, started manufacturing by 31 March 2024, meets section 204's conditions"))
        + opt("AMT credit from earlier years", fld("cr", "AMT credit brought forward"), small="Optional"))
    return [dict(
        slug=SLUG,
        group="business", order=50,
        name="Co-operative society tax calculator",
        title=f"Co-operative society tax calculator: section 149 and the {r203} option, FY {ui.TAX_YEAR}",
        blurb="A co-operative society's section 149 deduction by activity, its tax at normal rates with AMT, and "
              f"the {r203} option compared.",
        keywords=["co-operative society tax", "cooperative society income tax", "80p deduction", "section 149",
                  "115bad", "section 203", "115bae", "section 204", "credit society tax", "dairy society tax",
                  "co-operative amt", "consumers co-operative"],
        h1="Co-operative society tax calculator",
        desc=f"Co-operative society tax calculator for FY {ui.TAX_YEAR}: section 149 deduction by activity, normal rates "
             f"with AMT, and the {r203} section 203 option.",
        lede="A credit, dairy, marketing or consumers' co-operative society can deduct much of its profit under "
             f"section 149 (old 80P), or give that up for a flat {r203} under section 203. Enter the "
             "society's income by activity to see the deduction, the tax each way and which is lower. Nothing leaves "
             "your browser.",
        form=form, script="t/coop-tax.js", css=CSS, layout="stack",
        example={"kd": "gen", "gti": "1200000", "a": "700000", "c": "300000", "di": "100000", "e": "100000"},
        empty="Enter the society's gross total income to see the deduction and the tax each way.",
        out_title="Your society's tax",
        related=["co-operative-society-deduction", "new-employee-deduction"],
        next=[("aop-boi-member-tax-calculator", "A joint venture or group of members? AOP and BOI tax", "en"),
              ("amt-calculator", "Alternate minimum tax in detail, with the credit"),
              ("new-employee-deduction-calculator", "The section 146 deduction for new employees", "en")],
        assume=f"Tax year {ui.TAX_YEAR}, a resident co-operative society, all income taxed at normal rates (no capital "
               "gains at special rates). The amounts that section 149 covers are already in the gross total income. "
               "Tax includes surcharge, with marginal relief, and cess.",
        sections=[
            ("How it works", ui.steps([
                ("Section 149 (old 80P)", "Profit from credit to members, cottage industry, marketing members' "
                 "produce and the other activities in clause (a), and a primary society's supply of milk and the rest "
                 "in clause (b), is deducted in full; profit from other activities up to the clause (c) limit (higher "
                 "for a consumers' society); interest and dividends from other co-operatives and godown rent in full; "
                 "interest on securities and house property income only when the gross total income is small. A "
                 "co-operative bank that is not a primary agricultural credit society or a rural development bank "
                 "gets none of it."),
                ("Normal rates", "The society's slab rates, with surcharge over ₹1 crore and cess. If it claims a "
                 f"Chapter VIII-C deduction other than section 149, it pays at least {ramt} of its adjusted total "
                 "income (alternate minimum tax, section 206(2)); the extra is a credit for later years."),
                (f"The section 203 option, {r203}", f"{r203} plus a {rs} surcharge and cess, with no Chapter VIII "
                 "deduction but section 146 (and co-operative dividends up to what you pass to your members), and "
                 "no alternate minimum tax. Losses and depreciation from those deductions are lost. The option is "
                 "made by the return due date and cannot be withdrawn."),
                (f"The section 204 option, {r204}", "Only for a society set up on or after 1 April 2023 "
                 "that started manufacturing by 31 March 2024; income not from manufacturing is taxed at "
                 f"{r203}. This page treats all income as from manufacturing."),
            ])),
            ("Check with your adviser", ui.bullets([
                "Which clause each activity falls in, and for a labour or fishing society whether voting is "
                "restricted as section 149(3) needs.",
                "Whether a section 138 deduction overlaps the same income (section 149(4)).",
                "For a federal co-operative: the new section 150 deduction for dividends from companies, left out here.",
                "Losses and depreciation that would be lost under the section 203 option, before you choose it.",
            ])),
            ("Questions", ui.faq([
                ("Can the society switch back after choosing section 203?", "No. Once exercised it cannot be "
                 "withdrawn for that or any later year (section 203(6))."),
                ("Does alternate minimum tax take back the section 149 deduction?", "No. Section 149 is left out of "
                 "the adjusted total income; other Chapter VIII-C deductions are added back."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
