"""Minimum alternate tax (MAT) on a company's book profit: section 206(1) of the Income-tax Act, 2025 (the old section
115JB), as amended by the Finance Act, 2026; and the set-off of MAT credit brought forward from the 1961 Act (old
115JAA) under section 206(3) as substituted. Book profit, MAT against normal tax, which one is paid, and the credit
set off. Script: static/t/company-mat.js. English only (round 65).

Rules (local copy of the Act as published in the Gazette, the Finance Act, 2026 and the Rules, 2026; read 2026-12-26):
- 206(1)(a), Gazette page 232: where the income-tax payable on total income "is less than the minimum alternate tax
  payable for such tax year", book profit is deemed the total income and the company pays MAT.
- 206(1)(b), page 232: MAT is tax on book profit "(i) ... International Financial Services Centre and deriving its
  income solely in convertible foreign exchange, at the rate of 9%; (ii) in case of any other company, at a rate of
  15%". Finance Act, 2026, section 59 (amending section 206; its heading is missing in our copy of the enacted Act,
  which runs it on from section 58; the Bill's clause 50 is headed "Amendment of section 206"): "for the figures and
  symbol "15%", the figures and symbol "14%" shall be substituted"; it also omits clauses (m), (n), (o), (p) and (r)
  (the credit for MAT paid) and substitutes sub-section (3).
- 206(1)(c), pages 233 to 234: book profit is the profit in the statement of profit and loss, increased by (i) to (x)
  and reduced by (xi) to (xvi), and adjusted by (d).
- 206(1)(q), page 238: MAT does not apply to a life insurance company or to a person "who has exercised the option
  under section 200(5) or section 201(2)".
- 206(1)(s), page 239, with rule 137 of the Rules, 2026: an accountant's report in Form No. 66.
- 206(3) as substituted: "(a) ... only to an assessee, being a domestic company, that has exercised the option under
  section 200(5) or section 201(2) for a tax year, beginning on or after the 1st April, 2026"; "(b)(i) such credit
  brought forward shall be allowed to be set off in any tax year to the extent of 25% of the tax payable on the total
  income computed as per the other provisions of this Act"; (ii) the rest carried forward; (iii) not "beyond the
  fifteenth tax year immediately succeeding the tax year in which the tax credit first became allowable under section
  115JAA". Our copy of the enacted Act runs straight on to sub-section (5); the Bill has (4), for foreign companies.
- 536(2)(l), page 492, as amended by the Finance Act, 2026, section 122: old credit is "deemed to be the amount
  eligible for credit under corresponding provisions or section 206(3) or (4)".
- 200(1), (5), (6), pages 224 to 225: the 22% option, exercised by the return due date, and not withdrawn.
- Surcharge on MAT: Finance Act, 2026, section 3(4)(b), Table Sl. No. 6 (sections "193, 194, 199, 206, ..."; domestic
  company other than one under section 200 or 201: 7% over ₹1 crore, 12% over ₹10 crore), with section 3(5) marginal
  relief for income chargeable under section 206(1). These are TB.tax.ENTITY.company.sur.
The rates are read from TB.tax.MAT and TB.tax.ENTITY in static/tax.js.
"""
import json
import shutil
import subprocess

import taxjs

SLUG = "company-mat-calculator"
VERIFIED = "2026-12-26"

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 206(1), minimum alternate tax and book profit "
     "(Gazette pages 232 to 239); section 200, the 22% option (Gazette pages 224 to 225); section 536(2)(l), credit "
     "under the 1961 Act (Gazette page 492)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 59, amending section 206 (MAT at 14%, the credit "
     "clauses omitted, new sub-section (3) on old credit); section 122, amending section 536; section 3(4)(b), Table "
     "Sl. No. 6, and section 3(5), surcharge and marginal relief; First Schedule, Part I-B, Paragraph E, a domestic "
     "company's rates", FA_URL),
    ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 137, Form No. 66, the accountant's report on book "
     "profit (Income Tax Department)",
     "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"),
]

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax;
console.log(JSON.stringify({ M: T.MAT, E: T.ENTITY, cess: T.L.cess }));
"""
_mat = None


def mat():
    """TB.tax.MAT, TB.tax.ENTITY and the cess, read from static/tax.js once per build."""
    global _mat
    if _mat is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("company_mat: node is required at build time (rates come from static/tax.js)")
        r = subprocess.run([node, "-e", _NODE], env={"PATH": "", "TAX_JS": str(taxjs.TAX_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("company_mat: node failed running static/tax.js:\n" + r.stderr)
        _mat = json.loads(r.stdout)
    return _mat


def pc(x):
    """0.14 -> '14%'."""
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def tools(ui):
    fld, seg, fs, opt = ui.fld, ui.seg, ui.fs, ui.opt
    d = mat()
    M, C, C2 = d["M"], d["E"]["company"], d["E"]["company200"]
    r, ri, so, yrs = pc(M["rate"]), pc(M["ifsc"]), pc(M["setoff"]), M["carryYears"]
    c_r, c_big, c2_r = pc(C["rate"]), pc(C["rateBig"]), pc(C2["rate"])

    form = (
        fs("The company",
           seg("rg", "How the company is taxed",
               [("reg", "Normal rates"), ("s200", "Section 200 option"), ("s201", "Section 201 option")],
               f"Normal rates: {c_r}, or {c_big} for larger companies. Section 200: {c2_r}. Section 201: new "
               "manufacturing companies")
           + seg("big", "Turnover in tax year 2024-25 above ₹400 crore?", [("no", "No"), ("yes", "Yes")],
                 "Normal rates only")
           + seg("ifsc", "A unit in an IFSC, earning only in convertible foreign exchange?", [("no", "No"), ("yes", "Yes")]))
        + fs("Normal tax, tax year 2026-27",
             fld("ti", "Total income", "Worked out under the Act’s normal provisions, after deductions")
             + fld("ntax", "Normal tax, if you have it", "With surcharge and cess. Needed for a section 201 company "
                   "or income at special rates; leave blank and it is worked out from total income", ph=""))
        + fs("Book profit (section 206(1)(c))",
             fld("np", "Net profit in the statement of profit and loss", "A loss as a minus figure", neg=True)
             + fld("a_tax", "Income-tax and deferred tax debited", "With interest, surcharge and cess on it")
             + fld("a_dep", "Depreciation debited")
             + fld("rv", "Of that, depreciation on revalued assets", "Added back in full; the rest comes off again")
             + fld("a_oth", "Other amounts added back", "Transfers to reserves, provisions for unascertained "
                   "liabilities, for losses of subsidiaries or for a fall in an asset’s value, dividends debited")
             + fld("l_loss", "Brought-forward loss or unabsorbed depreciation, whichever is less",
                   "As in the books; nil if either is nil")
             + fld("l_oth", "Other amounts taken off", "Reserves or provisions written back, deferred tax credited, "
                   "revaluation reserve withdrawn up to revaluation depreciation"))
        + opt("MAT credit from before 1 April 2026",
              fld("cr", "MAT credit carried forward on 31 March 2026", "Under section 115JAA of the 1961 Act"),
              small="Optional")
    )

    return [dict(
        slug=SLUG,
        group="business", order=49, rbar=True, who=["biz", "startup"],
        name="Minimum alternate tax (MAT) calculator for companies",
        blurb="For a company: book profit, minimum alternate tax against normal tax, which one is paid, and how much "
              "old MAT credit can be set off in 2026-27.",
        keywords=["minimum alternate tax", "mat", "115jb", "section 206(1)", "book profit", "mat credit", "115jaa",
                  "mat 14%", "company mat calculator", "mat credit set off 25%", "115baa mat credit",
                  "section 200 mat", "mat ifsc 9%"],
        h1="Minimum alternate tax (MAT) calculator for companies",
        title="MAT calculator for companies: book profit and MAT credit, 2026-27",
        desc="Minimum alternate tax (MAT) calculator for companies for 2026-27 under section 206(1): book profit, MAT "
             "against normal tax and the old MAT credit to set off.",
        lede=f"A company on normal rates pays at least {r} of its book profit, the profit in its accounts with a few "
             "adjustments. Enter the year’s figures to see whether MAT or normal tax is higher, and how much MAT "
             "credit from earlier years you can use.",
        form=form,
        script="t/company-mat.js",
        data={},
        example={"rg": "reg", "ti": "2000000", "np": "15000000", "a_tax": "1000000"},
        empty="Enter the company’s total income and the net profit in its accounts.",
        out_title="Minimum alternate tax for the company",
        related=["startup-tax-holiday"],
        next=[("amt-calculator", "Alternate minimum tax for a firm, LLP or co-operative"),
              ("business-structure-tax-comparison", "Firm, company or sole proprietor: tax compared"),
              ("advance-tax-calculator", "Work out your advance tax"),
              ("tonnage-tax-calculator", "A shipping company? Tonnage tax against normal tax", "en"),  # round-72 tonnage-tax-calculator
              ("safe-harbour-it-services-checker", "Billing your group abroad for software? The safe harbour margin", "en")],  # round-82 safe-harbour-it-services-checker
        assume="Tax year 2026-27, a domestic company, not a life insurance company, with no foreign tax credit. "
               "Normal tax and MAT both include surcharge, with marginal relief, and cess. Book profit is what you "
               "enter: the calculator only adds it up.",
        sections=[
            ("How it works", ui.steps([
                ("Book profit", "The net profit in the statement of profit and loss, plus income-tax, depreciation, "
                 "transfers to reserves and the other items in section 206(1)(c)(i) to (x), less the items in (xi) to "
                 "(xvi): depreciation other than on revalued assets, the lower of brought-forward loss and "
                 "unabsorbed depreciation, amounts written back."),
                ("MAT", f"{r} of book profit ({ri} for an IFSC unit earning only in convertible foreign exchange), "
                 "with surcharge and cess. The Finance Act, 2026 cut the rate from 15%."),
                ("Which you pay", "If normal tax on total income is less than MAT, the company pays MAT "
                 "(section 206(1)(a))."),
                ("Old credit", f"A domestic company that has opted for section 200 or 201 can set off MAT credit "
                 f"carried forward from the 1961 Act, up to {so} of its tax each year, until the {yrs}th tax year "
                 "after the credit first arose (section 206(3) as substituted)."),
            ])),
            ("What changed in 2026", ui.bullets([
                f"The rate is {r}, not 15% (Finance Act, 2026, amending section 206(1)(b)).",
                "Clauses (m) to (p), which gave credit for MAT paid over normal tax, are omitted. As we read it, MAT "
                "paid for 2026-27 onwards creates no new credit.",
                f"Credit carried forward on 31 March 2026 can be set off only by a domestic company that has opted "
                f"for section 200 or 201, up to {so} of its tax for the year. We found no set-off route in the "
                "amended text for a domestic company that stays on normal rates: check with a chartered accountant.",
            ])),
            ("Who it doesn’t apply to", ui.bullets([
                "A company that has opted for section 200 or 201 (section 206(1)(q)(ii)). The option is chosen by "
                "the return’s due date and can’t be withdrawn (section 200(5) and (6)).",
                "A life insurance company (section 206(1)(q)(i)).",
                "A foreign company in the cases of section 206(1)(l). This calculator is for domestic companies.",
                "Firms, LLPs, co-operative societies and individuals, which have alternate minimum tax on "
                "adjusted total income instead (section 206(2)).",
            ])),
            ("Questions", ui.faq([
                ("Is a report needed?", "Yes: an accountant’s report on book profit in Form No. 66 (rule 137), "
                 "before the specified date (section 206(1)(s))."),
                ("Should we switch to section 200?", f"At {c2_r} plus a flat surcharge, with old credit usable up to "
                 f"{so} of the tax, it is often cheaper. But section 200 gives up most deductions and incentives "
                 "(section 200(1)(a)), so total income may be higher, and the choice is for good. The comparison here "
                 "uses the same total income: a chartered accountant should check it."),
                ("Does MAT count for advance tax?", "As we read section 206(5) as substituted (“all other "
                 "provisions of this Act shall apply”), yes: advance tax is due on the higher of the two."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. MAT and normal tax are "
              "compared with surcharge and cess, and the 25% limit on old credit is applied to normal tax with "
              "surcharge and cess: the Act does not say which. Confirm with a chartered accountant.",
        sources=SOURCES,
        verified=VERIFIED,
    )]
