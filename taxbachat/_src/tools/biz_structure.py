"""Sole proprietor, partnership firm (or LLP) or small private company: the tax on the same business profit.
Script: static/t/biz-structure.js (with t/audit-rule.js for the presumptive scheme). See _src/TOOLS.md.

The entity rates come from TB.tax.ENTITY in static/tax.js (Finance Act, 2026 and section 200 of the Income-tax Act,
2025; the citations are beside them there). The partners' pay limit is the one partner-remuneration-calculator uses
(tools/partner_pay.py RULE, section 35(e)). Personal tax always comes from TB.tax."""
import json
import shutil
import subprocess

import taxjs
from tools.partner_pay import RULE

VERIFIED = "2026-12-22"

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 200, the 22% option for a domestic company "
     "(p. 224); section 35(e), partners’ pay and interest (p. 60); section 26(2)(g), partners taxed on what the firm "
     "deducts (p. 49); section 36(2), excessive payments to related persons (p. 61); section 92(2)(a), dividends "
     "(p. 138); Schedule III, Sl. No. 2, a partner’s share of firm profit (p. 504)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): First Schedule, Part I-B, Paragraphs C and E, firm and "
     "domestic company rates (pp. 112-113), Paragraph F, surcharge and marginal relief (pp. 115-116); section 3(4)(b), "
     "Table Sl. No. 9, 10% surcharge under section 200 (p. 18); section 3(15), 4% cess (p. 39)", FA_URL),
    ("Income Tax Department e-filing portal: business and profession, returns and forms",
     "https://www.incometax.gov.in/iec/foportal/help/individual-business-profession"),
]

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax;
console.log(JSON.stringify({ E: T.ENTITY, cess: T.L.cess }));
"""
_ent = None


def entity():
    """TB.tax.ENTITY and the cess rate, read from static/tax.js once per build."""
    global _ent
    if _ent is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("biz_structure: node is required at build time (rates come from static/tax.js)")
        r = subprocess.run([node, "-e", _NODE], env={"PATH": "", "TAX_JS": str(taxjs.TAX_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("biz_structure: node failed running static/tax.js:\n" + r.stderr)
        _ent = json.loads(r.stdout)
    return _ent


def _pc(x):
    """0.22 -> '22%', 0.25168 -> '25.168%'."""
    s = f"{x * 100:.4f}".rstrip("0").rstrip(".")
    return s + "%"


def tools(ui):
    fld, seg, fs, opt, chk = ui.fld, ui.seg, ui.fs, ui.opt, ui.chk
    tool, brk, inr = ui.tool, ui.brk, ui.inr
    d = entity()
    E, cess = d["E"], d["cess"]
    f, c, c2 = E["firm"], E["company"], E["company200"]
    firm_r, firm_s, firm_line = _pc(f["rate"]), _pc(f["sur"][0][1]), ui.lakh(f["sur"][0][0])
    c_r, c_big, c_s1, c_s2 = _pc(c["rate"]), _pc(c["rateBig"]), _pc(c["sur"][0][1]), _pc(c["sur"][1][1])
    c2_r, c2_s = _pc(c2["rate"]), _pc(c2["sur"][0][1])
    c2_all = _pc(round(c2["rate"] * (1 + c2["sur"][0][1]) * (1 + cess), 6))
    firm_all = _pc(round(f["rate"] * (1 + cess), 6))
    cess_p = _pc(cess)
    R = RULE

    form = (
        fs("The business",
           fld("pr", "Profit a year, before paying the owners", "Receipts less business expenses, before any salary, "
               "partners’ pay or interest to the owners", "30,00,000")
           + fld("own", "How many owners", "Working partners in a firm, or directors who own the shares in a company. "
                 "A sole proprietorship always has one.", "2", val="2"))
        + fs("Each owner’s own position",
             fld("oth", "Each owner’s other income", "Interest, rent after its 30% deduction and the rest. Taken as the "
                 "same for every owner")
             + fld("ded", "Each owner’s deductions, old regime only", "80C, 80D and the rest (now sections 123 to 154)")
             + fld("age", "Age on 31 March 2027", "Over 60 or 80 changes the old regime only", "40", p="age"))
        + opt("Presumptive tax for the sole proprietor",
              seg("kind", "What the business does", [("biz", "Business"), ("prof", "Profession")],
                  "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and "
                  "technical consultants")
              + fld("turn", "Turnover or gross receipts", "All of it, for tax year 2026-27")
              + fld("cash", "Of which received in cash", "Cash, and cheques or drafts that aren’t account payee"),
              small="Optional: to see the presumptive scheme (section 58, the old 44AD and 44ADA)")
        + opt("The firm or LLP",
              fld("rem", "Pay to working partners, all of them", "Leave blank to use the most the firm can deduct")
              + fld("cap", "Partners’ capital, all of them", "For interest on capital")
              + fld("ir", "Interest on capital, % a year", f"The firm can deduct up to {R['intMax']}% simple",
                    f"{R['intMax']}", dec=True, val=f"{R['intMax']}"),
              small="Optional: partners’ pay and interest")
        + opt("The company",
              fld("csal", "Salary to directors, all of them, a year", "Leave blank to try every split of salary and "
                  "dividend and use the one with the least tax")
              + seg("pay", "Profit left after the company’s tax", [("all", "Paid out as dividend"),
                                                                     ("none", "Kept in the company")]),
              small="Optional: salary, dividend or keep it in")
    )

    rates = ui.table(
        ["Structure", "Rate on its profit, 2026-27", "When the owners take the money"],
        [["<b>Sole proprietor</b>", "Your own slab rates, in the regime you choose", "No second tax: the profit is "
          "already yours"],
         ["<b>Partnership firm or LLP</b>", f"{firm_r}, plus {firm_s} surcharge above {firm_line}, plus {cess_p} cess "
          f"({firm_all} below {firm_line})", "Partners’ pay and interest are deducted by the firm and taxed at the "
          "partners’ slab rates; the share of profit is tax-free"],
         ["<b>Private company, section 200 option</b>", f"{c2_r}, plus a flat {c2_s} surcharge, plus {cess_p} cess "
          f"({c2_all} in all), with most deductions given up", "Directors’ salary is deducted by the company and "
          "taxed as salary; dividends are taxed at the shareholders’ slab rates"],
         ["<b>Private company, normal rate</b>", f"{c_r} if turnover in 2024-25 was up to ₹400 crore (else {c_big}), "
          f"plus {c_s1} surcharge above ₹1 crore and {c_s2} above ₹10 crore, plus {cess_p} cess", "The same"]],
        cls="bs-txt")

    t = dict(
        slug="business-structure-tax-comparison",
        group="business",
        order=46,
        rbar=True,
        layout="stack",
        name="Sole proprietor, firm or company: tax compared",
        blurb="For the same business profit, the tax as a sole proprietor, a partnership firm or LLP, and a small "
              "private company, with what the owners pay when they take the money.",
        keywords=["sole proprietor vs company", "llp vs private limited", "partnership vs company tax",
                  "which business structure", "private limited company tax", "section 200", "115baa", "22%",
                  "firm tax 30%", "director salary vs dividend", "proprietorship or llp", "business structure",
                  "company or llp", "pvt ltd tax saving"],
        who=["biz"],
        desc="Sole proprietor, firm or company: tax compared on the same business profit for 2026-27 (firm or LLP, "
             "private company), counting tax when owners take money out.",
        h1="Sole proprietor, firm or company: the tax compared",
        lede="Enter one year’s business profit. See the tax for tax year 2026-27 if you run it yourself as a sole "
             "proprietor, as a partnership firm or LLP, or as a small private company, counting the tax the owners "
             "pay when they take the money out. Only tax is counted, not the other costs of each structure.",
        form=form,
        scripts=("t/audit-rule.js",),  # biz-structure.js uses TB.auditRule only, not biz-common.js (TB.biz)
        script="t/biz-structure.js",
        data=dict(rule=RULE),
        example={"pr": "3000000", "own": "2"},
        related=["partner-salary-and-interest-from-a-firm", "partners-share-of-firm-profit",
                 "presumptive-tax-for-small-business"],
        next=[("partner-remuneration-calculator", "Partner salary and interest a firm can deduct"),
              ("presumptive-tax-calculator", "Presumptive tax calculator"),
              ("dividend-tax-calculator", "Dividend tax calculator"),
              ("startup-tax-holiday-planner", "Startup company or LLP? Plan the tax holiday", "en"),  # round-65 startup-tax-holiday-planner
              ("company-loan-to-shareholder-checker", "Borrowing from your company: deemed dividend check", "en"),  # round-65 company-loan-to-shareholder-checker
              ("company-mat-calculator", "Company on normal rates: minimum alternate tax on book profit", "en"),  # round-65 company-mat-calculator
              ("company-loss-shareholding-checker", "Selling shares or a partner leaving: do the old losses survive?", "en"),  # round-65 company-loss-shareholding-checker
              ("new-employee-deduction-calculator", "The extra 30% for new employees, by business type", "en")],  # round-65 new-employee-deduction-calculator
        assume="Assumes every owner is a resident individual with equal shares and the same other income, the firm is "
               "taxed as a firm with a deed that authorises the pay and interest, the company is a domestic company "
               "with turnover under ₹400 crore, all of this year’s profit is taxed this year, and each owner uses the "
               "cheaper regime. Counts income tax only.",
        sections=[
            ("Only tax is counted", "<p>This compares income tax alone. It leaves out what each structure costs to "
             "run: registration, the annual filings and audit a company or LLP needs, accounting fees, GST, and the "
             "limited liability that an LLP or a company gives and a sole proprietor or ordinary firm doesn’t. "
             "Those often matter more than the tax difference, especially for a small business. A chartered "
             "accountant or company secretary can price them for you.</p>"),
            ("The rates used", rates),
            ("How each is worked out", ui.steps([
                ("Sole proprietor", "The whole profit is your business income, taxed at your slab rates in the "
                 "cheaper regime. If your turnover fits the presumptive scheme and its profit (6% or 8% of turnover, "
                 "50% of a profession’s receipts) is below your real profit, the presumptive figure is shown too."),
                ("Firm or LLP", f"The firm pays interest on capital (up to {R['intMax']}%) and working partners’ pay "
                 f"up to the limit of section 35(e): on the first {inr(R['slab'])} of book profit, the higher of "
                 f"{inr(R['floor'])} or {R['pct1']}%, and {R['pct2']}% of the rest. Unless you enter the pay, the "
                 "most the firm can deduct is used (but not more than the profit). The firm pays tax on what is "
                 "left; partners pay at their slab rates on the pay and interest the firm deducted (section 26(2)(g)); "
                 "their share of the profit is tax-free (Schedule III, Sl. No. 2)."),
                ("Company", f"The company deducts directors’ salary and pays {c2_r} under section 200 (or the normal "
                 "rate, if lower) on the rest. What is left after its tax is paid as dividend or kept. Directors pay "
                 "tax on salary (after the standard deduction) and on dividends at their slab rates. Unless you "
                 "enter a salary, every split from no salary to all of the profit is tried in steps of 1%."),
                ("Compared", "The total is the tax on the business plus the extra tax the owners pay because of it. "
                 "Money kept in a company has been taxed once only, so it is shown apart: more tax is due when it is "
                 "paid out."),
            ])),
            ("What else to know", ui.bullets([
                "The pay limit for partners is the one in the "
                + tool("partner-remuneration-calculator", "partner remuneration calculator") + ". "
                + brk("partner-salary-and-interest-from-a-firm"),
                "A partner’s share of firm profit isn’t taxed again: " + brk("partners-share-of-firm-profit"),
                "Salary to a director who is a shareholder must be reasonable for the work done. A payment to a "
                "related person that the Assessing Officer finds excessive is not allowed (section 36(2), the old "
                "40A(2)).",
                "Dividends are taxed in the shareholder’s hands at slab rates (section 92(2)(a)); there is no tax "
                "on the company for paying them. See the " + tool("dividend-tax-calculator", "dividend tax calculator") + ".",
                f"The section 200 option, once taken, can’t be withdrawn, and the company gives up most special "
                "deductions for it. The firm’s and company’s rates here are from the Finance Act, 2026.",
                "With business income you can leave the new regime, and come back to it, only once.",
                "A firm or company also has to deduct TDS on what it pays partners and directors; that is tax paid "
                "early, not extra tax, so it isn’t counted.",
                "The presumptive scheme for a business isn’t open to an LLP. A firm can use it too, but this "
                "calculator shows it for the sole proprietor only.",
            ])),
            ("Questions", ui.faq([
                ("Is a company always cheaper because its rate is lower?", f"No. The {c2_all} rate is only on what "
                 "the company keeps. Once the money is paid out as dividend, the shareholder pays slab-rate tax on "
                 "it again. A company tends to help when profit stays in the business; for money you mean to spend, "
                 "salary is deducted by the company but taxed in your hands."),
                ("Why can a firm or company come out lower than a sole proprietor?", "Mostly because the profit is "
                 "split between several people, each with their own slabs and rebate, and because salary or "
                 "partners’ pay is deducted before the entity’s tax. A sole proprietorship has one owner, so the "
                 "comparison with two or more owners partly measures the split."),
                ("Does an LLP pay the same tax as a partnership firm?", "Yes, for income tax: the Act’s meaning of "
                 "partnership includes an LLP, so it is taxed as a firm with the same limits on partners’ pay and "
                 "interest. Its running costs and liability are different."),
                ("What about the new manufacturing company rate?", "Section 201 gives some new manufacturing "
                 "companies a 15% rate. Its conditions are narrow, so it isn’t used here: ask a chartered accountant."),
                ("Should I change my structure because of this?", "Not on tax alone. Converting has costs and tax "
                 "consequences of its own, and the non-tax differences above often decide it. Use this as a first "
                 "look and take the figures to a chartered accountant."),
            ])),
        ],
        css=(".bs-txt th,.bs-txt td{text-align:left;white-space:normal;padding-right:12px}"),
        small="Information, not advice. Not the Income Tax Department or any official body. Counts income tax only: "
              "compliance, audit, accounting and liability are not counted. See a chartered accountant before "
              "choosing or changing a business structure.",
        sources=SOURCES,
        verified=VERIFIED,
    )
    return [t]
