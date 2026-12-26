"""Alternate minimum tax (AMT) for a person other than a company: section 206(2) of the Income-tax Act, 2025 (the old
section 115JC). Adjusted total income, the regular tax, AMT, which one is paid, and the AMT credit made or used.
Script: static/t/amt.js. See _src/TOOLS.md.

The rates, the ₹20 lakh line, the 15-year credit period and the surcharge lines come from TB.tax.AMT in static/tax.js
(citations beside them there); a firm's rate and surcharge from TB.tax.ENTITY.firm; the cess from TB.tax.L.cess."""
import json
import shutil
import subprocess

import taxjs

SLUG = "amt-calculator"
VERIFIED = "2026-12-25"

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 206(2), alternate minimum tax (Gazette pages "
     "240 to 241); section 46, capital spending of a specified business (Gazette page 76); sections 138 to 152, "
     "Chapter VIII-C (Gazette pages 171 to 185); section 202, new tax regime (Gazette page 226); sections 203 and 204, "
     "co-operative societies (Gazette pages 228 to 229)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 3(4)(b), Table Sl. Nos. 1, 4 and 5, surcharge on "
     "income under section 206; section 3(5), marginal relief; First Schedule, Part I-B, Paragraphs B and C, a "
     "co-operative society's and a firm's rates", FA_URL),
    ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 138, Form No. 67, the accountant's report on "
     "adjusted total income (Income Tax Department)",
     "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"),
]

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax;
console.log(JSON.stringify({ A: T.AMT, firm: T.ENTITY.firm, cess: T.L.cess }));
"""
_amt = None


def amt():
    """TB.tax.AMT, the firm's rate and the cess, read from static/tax.js once per build."""
    global _amt
    if _amt is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("amt: node is required at build time (rates come from static/tax.js)")
        r = subprocess.run([node, "-e", _NODE], env={"PATH": "", "TAX_JS": str(taxjs.TAX_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("amt: node failed running static/tax.js:\n" + r.stderr)
        _amt = json.loads(r.stdout)
    return _amt


def pc(x):
    """0.185 -> '18.5%'."""
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def tools(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    d = amt()
    A = d["A"]
    r, rc, ri = pc(A["rate"]), pc(A["coop"]), pc(A["ifsc"])
    free, yrs = ui.lakh(A["freeUpto"]), A["carryYears"]

    form = (
        fs("Who pays",
           seg("who", "You are", [("ind", "An individual"), ("huf", "An HUF"), ("firm", "A firm or LLP"),
                                  ("coop", "A co-operative society")])
           + seg("rg", "Tax regime", [("old", "Old regime"), ("new", "New regime")], "Individuals and HUFs only")
           + fld("age", "Age on 31 March 2027", "Individuals only", "40", p="age")
           + seg("ifsc", "A unit in an IFSC, earning only in convertible foreign exchange?",
                 [("no", "No"), ("yes", "Yes")]))
        + fs("Tax year 2026-27",
             fld("ti", "Total income", "After all deductions")
             + fld("ded", "Deductions under sections 138 to 152",
                   "Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149")
             + fld("s46", "Section 46 deduction", "Capital spending of a specified business (old 35AD)")
             + fld("dep", "Depreciation those assets would have got", "Under section 33"))
        + opt("AMT credit from earlier years", fld("cr", "AMT credit brought forward"), small="Optional")
    )

    return [dict(
        slug=SLUG,
        group="business", order=48, rbar=True, who=["biz", "startup"],
        name="Alternate minimum tax (AMT) calculator",
        blurb="For a firm, LLP, co-operative society or individual claiming a profit deduction: the alternate minimum "
              "tax, whether it is more than regular tax, and the credit carried forward.",
        keywords=["alternate minimum tax", "amt", "115jc", "section 206", "adjusted total income", "amt credit",
                  "115jd", "llp amt", "firm amt", "18.5%", "80-iac llp", "35ad amt", "co-operative society amt"],
        h1="Alternate minimum tax (AMT) calculator",
        title="Alternate minimum tax (AMT) calculator for firms, LLPs and others",
        desc="Alternate minimum tax (AMT) calculator for 2026-27 under section 206(2): adjusted total income, AMT "
             "against regular tax and the credit carried forward.",
        lede=f"A firm, LLP, co-operative society or individual that claims a profit deduction must pay at least {r} "
             "of its adjusted total income. Enter the year’s figures to see if AMT is more than your regular tax, "
             "and the credit it leaves.",
        form=form,
        script="t/amt.js",
        data={},
        example={"who": "firm", "ti": "4000000", "ded": "6000000"},
        empty="Enter your total income and the deductions you claimed.",
        out_title="Your alternate minimum tax",
        related=["startup-tax-holiday", "capital-spending-of-specified-businesses"],
        next=[("business-structure-tax-comparison", "Firm, company or sole proprietor: tax compared"),
              ("business-capex-tax-calculator", "Tax saved by the section 46 write-off"),
              ("advance-tax-calculator", "Work out your advance tax"),
              ("startup-tax-holiday-planner", "Startup tax holiday: pick your best three years", "en"),  # round-65 startup-tax-holiday-planner
              ("company-mat-calculator", "A company? Minimum alternate tax on book profit", "en")],  # round-65 company-mat-calculator
        assume="Tax year 2026-27, a resident, all income taxed at normal rates (no capital gains at special rates), "
               "and no foreign tax credit. Regular tax and AMT both include surcharge, with marginal relief, and cess.",
        sections=[
            ("How it works", ui.steps([
                ("Adjusted total income", "Total income, plus the deductions under sections 138 to 152 (not 149), "
                 "plus the section 46 deduction less the depreciation the assets would have got (section "
                 "206(2)(b)(i))."),
                ("AMT", f"{r} of adjusted total income: {rc} for a co-operative society, {ri} for an IFSC unit "
                 "earning only in convertible foreign exchange. Surcharge and cess are added as on regular tax."),
                ("Which you pay", "If regular tax is less than AMT, you pay AMT (section 206(2)(a))."),
                ("The credit", f"AMT paid over regular tax is a credit, set off in a later year when regular tax is "
                 f"more than AMT, up to the difference, for up to {yrs} tax years. No interest is paid on it."),
            ])),
            ("Who it doesn’t apply to", ui.bullets([
                "Anyone who claims no deduction under sections 138 to 152 (other than 149) or section 46.",
                "The new regime (section 202), and a co-operative society on the section 203 or 204 rate (this "
                "calculator takes a society at its normal rates).",
                f"An individual or HUF whose adjusted total income is up to {free}.",
                "Companies, which have minimum alternate tax on book profit instead (section 206(1)).",
            ])),
            ("Questions", ui.faq([
                ("Why would an LLP pay AMT?", "An LLP claiming the startup deduction (section 140) can see its "
                 "regular tax fall far below AMT. It pays AMT, and the excess comes back as credit later."),
                ("Is a report needed?", "Yes: an accountant’s report in Form No. 67 (rule 138) before the due "
                 "date (section 206(2)(j))."),
                ("Can old credit be used in a year AMT doesn’t apply?", "Yes, up to regular tax less AMT "
                 "(section 206(2)(i))."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. Regular tax and AMT "
              "are compared with surcharge and cess, as the return forms have done: confirm with a chartered "
              "accountant.",
        sources=SOURCES,
        verified=VERIFIED,
    )]
