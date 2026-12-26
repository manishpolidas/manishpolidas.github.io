"""Startup tax holiday planner: section 140 of the Income-tax Act, 2025 (the old 80-IAC). Whether a company or LLP
qualifies, the best three consecutive tax years out of its first ten, the tax the deduction saves, and the minimum
alternate tax (a company, section 206(1)) or alternate minimum tax (an LLP, section 206(2)) that takes some of it
back. Script: static/t/startup-holiday.js. See _src/TOOLS.md.

The turnover limit, the incorporation dates, the ten-year window and the MAT rate come from TB.tax.STARTUP in
static/tax.js (citations beside them there); AMT from TB.tax.AMT; a company's and a firm's rates from TB.tax.ENTITY."""
import json
import shutil
import subprocess

import taxjs

SLUG = "startup-tax-holiday-planner"
VERIFIED = "2026-12-26"

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 140(1) to (3), (7), (8) and (16), the "
     "startup deduction (Gazette pages 172 to 175); section 200, the 22% option for a domestic company (page 224); "
     "section 206(1) and (2), minimum alternate tax and alternate minimum tax (pages 232 to 241); section 119(3), "
     "a startup’s losses after a change in shareholding (page 157)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 46, which raises the turnover limit in section "
     "140(16)(b)(ii) from one hundred to three hundred crore rupees; the amendment of section 206(1)(b)(ii) (MAT "
     "from 15% to 14%) and the omission of the MAT credit clauses; section 1(2)(a), in force from 1 April 2026",
     FA_URL),
    ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 66, the audit report in Form No. 32 for a "
     "deduction under section 140 (Income Tax Department)",
     "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"),
]

Q2 = ("“The deduction specified in sub-section (1) may, at the option of the assessee, be claimed by him for any "
      "three consecutive tax years out of ten years beginning from the year in which the eligible start-up is "
      "incorporated.”")
Q16 = ("“(i) it is incorporated on or after the 1st April, 2016 but before the 1st April, 2030; (ii) the total "
       "turnover of its business does not exceed one hundred crore rupees in the tax year relevant to the tax year "
       "for which deduction under sub-section (1) is claimed; and (iii) it holds a certificate of eligible business "
       "from the Inter-Ministerial Board of Certification …”")

_NODE = r"""
const fs = require("fs"), vm = require("vm");
const ctx = { window: { TB: {} } }; ctx.window.window = ctx.window;
vm.runInNewContext(fs.readFileSync(process.env.TAX_JS, "utf8"), ctx);
const T = ctx.window.TB.tax;
console.log(JSON.stringify({ S: T.STARTUP, A: T.AMT, E: T.ENTITY }));
"""
_fig = None


def figs():
    """TB.tax.STARTUP, TB.tax.AMT and TB.tax.ENTITY, read from static/tax.js once per build."""
    global _fig
    if _fig is None:
        node = shutil.which("node")
        if not node:
            raise RuntimeError("startup_holiday: node is required at build time (figures come from static/tax.js)")
        r = subprocess.run([node, "-e", _NODE], env={"PATH": "", "TAX_JS": str(taxjs.TAX_JS)},
                           capture_output=True, text=True, timeout=60)
        if r.returncode != 0:
            raise RuntimeError("startup_holiday: node failed running static/tax.js:\n" + r.stderr)
        _fig = json.loads(r.stdout)
    return _fig


def pc(x):
    """0.185 -> '18.5%'."""
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def yr(y):
    return f"{y}-{str(y + 1)[2:]}"


def tools(ui):
    fld, seg, sel, chk, fs, opt = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt
    d = figs()
    S, A, E = d["S"], d["A"], d["E"]
    cap = ui.lakh(S["turnover"])
    mat, amt = pc(S["mat"]), pc(A["rate"])
    first, last = S["incFrom"], S["incBefore"] - 1
    top = last + S["window"] - 1                      # the last tax year any window can reach
    years = list(range(2026, top + 1))

    form = (
        fs("The business",
           seg("ent", "It is", [("co", "A company"), ("llp", "An LLP"), ("other", "A firm, proprietor or society")])
           + sel("inc", "Tax year it was incorporated",
                 [("pre", f"Before {yr(first)}")] + [(str(y), yr(y)) for y in range(first, last + 1)]
                 + [("post", f"{yr(last + 1)} or later")],
                 "The year from 1 April to 31 March in which it was registered", pick=str(2024))
           + seg("cert", "Inter-Ministerial Board certificate", [("yes", "Have it"), ("applied", "Applied"),
                                                                 ("no", "Not yet")],
                 "The certificate of eligible business, applied for on the Startup India portal")
           + chk("split", "Formed by splitting up or reconstructing a business that already existed",
                 "Or by moving used plant or machinery into it, over 20% of the total")
           + chk("s200", "The company has chosen the 22% rate (section 200, old 115BAA)",
                 "Companies only. That rate comes without this deduction"))
        + fs("Profit by tax year",
             "".join(fld(f"p{y}", f"Profit in {yr(y)}", "A loss is a negative number" if y == 2026 else "",
                         neg=True) for y in years)
             + sel("over", f"Turnover first goes over {cap}", [("0", "Never, as far as you know")]
                   + [(str(y), f"In {yr(y)}") for y in years],
                   "A year with turnover above the limit gets no deduction"),
             note="Profit of the startup business before this deduction. Leave blank the years you can’t guess; "
                  "only years inside your ten-year window count.")
        + opt("Already claiming under 80-IAC?",
              sel("prior", "First year you claimed the 80-IAC deduction",
                  [("0", "Never claimed it")] + [(str(y), yr(y)) for y in range(2019, 2026)],
                  "Your three years run on from that year, under section 140 from 2026-27"))
    )

    return [dict(
        slug=SLUG,
        group="business", order=49, rbar=True, layout="stack", who=["startup", "biz"],
        name="Startup tax holiday planner",
        blurb="Does your company or LLP qualify for the section 140 (old 80-IAC) deduction, and which three years "
              "out of ten save the most tax?",
        keywords=["80-iac", "80iac", "section 140", "startup tax holiday", "startup tax exemption", "dpiit",
                  "inter-ministerial board", "three years out of ten", "startup deduction", "imb certificate",
                  "startup mat", "llp amt startup"],
        h1="Startup tax holiday planner",
        title="Startup tax holiday planner (section 140, old 80-IAC)",
        desc="Check whether your startup company or LLP qualifies for the section 140 deduction, pick the best three "
             "years out of ten and see the tax saved after MAT or AMT.",
        lede="A recognised startup company or LLP can deduct all its profit for three consecutive tax years out of "
             "its first ten. Enter your expected profits to see whether you qualify, which three years save the "
             "most, and how much minimum alternate tax takes back.",
        form=form,
        script="t/startup-holiday.js",
        data={},
        example={"ent": "co", "inc": "2024", "cert": "yes", "p2026": "-2000000", "p2027": "3000000",
                 "p2028": "12000000", "p2029": "25000000", "p2030": "40000000", "p2031": "50000000"},
        empty="Enter the expected profit for each tax year.",
        out_title="Your startup tax holiday",
        related=["startup-tax-holiday"],
        next=[("amt-calculator", "Alternate minimum tax on an LLP’s holiday years"),
              ("business-structure-tax-comparison", "Company, LLP or firm: tax compared"),
              ("loss-carry-forward-register", "Track losses carried forward"),
              ("company-mat-calculator", "A company: MAT on book profit in the holiday years", "en"),  # round-65 company-mat-calculator
              ("company-loss-shareholding-checker", "Funding round or share sale: do the old losses survive?", "en")],  # round-65 company-loss-shareholding-checker
        assume=f"Assumes the startup business is the only income, a company is taxed at {pc(E['company']['rate'])} "
               f"and an LLP at {pc(E['firm']['rate'])} with surcharge and cess, a company’s book profit equals its "
               "profit, and the turnover stays over the limit once it has crossed it. Years before 2026-27 can’t "
               "be chosen now unless you already claimed them.",
        sections=[
            ("The rule", "<p>Section 140(2) of the Income-tax Act, 2025 (the old 80-IAC), Gazette page 172:</p>"
             f"<blockquote>{Q2}</blockquote><p>Section 140(16)(b), pages 174 to 175, an “eligible start-up” is a "
             f"company or LLP for which:</p><blockquote>{Q16}</blockquote>" + ui.bullets([
                 f"<b>Turnover limit now {cap}.</b> The Finance Act, 2026, section 46, replaced “one hundred crore” "
                 "with “three hundred crore” in section 140(16)(b)(ii), from 1 April 2026. The limit is tested "
                 "year by year: a year over it gets no deduction, but it still counts as one of the three.",
                 "<b>Only companies and LLPs.</b> A partnership firm or a sole proprietor can be recognised as a "
                 "startup by DPIIT but can’t claim this deduction.",
                 "<b>A new business.</b> Not formed by splitting up or reconstructing a business that already "
                 "existed, or by moving used plant into it (up to 20% of the plant’s value is allowed), section "
                 "140(3) and (6).",
                 "<b>Audited accounts.</b> The accounts must be audited before the specified date of section 63 and "
                 "the report filed in Form No. 32 (rule 66 of the Income-tax Rules, 2026), section 140(8).",
                 "<b>Losses inside the block.</b> Section 140(7) works out the profit as if this business were the "
                 "only source of income from the “initial tax year”. Section 140 doesn’t define that year; under "
                 "the 1961 Act it was read as the first year you claim. This planner sets a loss in one year of "
                 "the block off against the later years of the block.",
             ])),
            ("Minimum tax still applies", ui.bullets([
                f"<b>A company</b> pays minimum alternate tax on its book profit when its normal tax is less "
                f"(section 206(1)). The deduction cuts normal tax but not book profit, so the company still pays "
                f"{mat} of book profit, plus surcharge and cess. The Finance Act, 2026 cut the rate from 15% and "
                "removed the credit for MAT paid in the old regime: the explanation to the Finance Bill calls it a "
                "final tax. This planner counts MAT as a cost with no credit; confirm with your chartered "
                "accountant.",
                f"<b>A company on the 22% rate</b> (section 200) gets no deduction under section 140 at all, "
                "since that rate is worked out without Chapter VIII deductions other than sections 146 and 148.",
                f"<b>An LLP</b> pays alternate minimum tax of {amt} of adjusted total income, which adds the "
                "deduction back (section 206(2)). What it pays over regular tax comes back as credit in later years "
                f"when regular tax is more than AMT, for up to {A['carryYears']} tax years. The "
                f"{ui.tool('amt-calculator', 'AMT calculator')} works out a single year in detail.",
            ])),
            ("A worked example", "<p>A company incorporated in 2024-25, with the certificate, expects a loss of "
             "₹20 lakh in 2026-27 and profits of ₹30 lakh, ₹1.2 crore, ₹2.5 crore, ₹4 crore and ₹5 crore in the "
             "next five years. Its window runs to 2033-34, so a block can start as late as 2031-32.</p>"
             + ui.bullets([
                 "Starting in 2026-27 wastes the loss year: the ₹20 lakh loss is set off inside the block, so the "
                 "three years give a deduction of ₹1.3 crore.",
                 "The best block is the last three years entered, 2029-30 to 2031-32, a deduction of ₹11.5 crore. "
                 "The planner shows the tax saved on each block after minimum alternate tax.",
                 "The years after the block are taxed normally, and the loss of 2026-27, if not used in a block, "
                 "is carried forward as usual.",
             ])),
            ("Questions", ui.faq([
                ("Can I skip a year inside the three?", "No. The three tax years must be consecutive. A year with a "
                 "loss or with turnover over the limit still uses up one of them."),
                ("We started claiming under 80-IAC. What now?", "Your three years run on from the first year you "
                 "claimed. Years from 2026-27 are claimed under section 140, which carries 80-IAC over; the Act has "
                 "no separate transition rule for it, so ask a CA if a year of your block was not claimed."),
                ("When must the certificate be in hand?", "Section 140(16)(b)(iii) asks that the startup “holds” "
                 "the certificate; the Act doesn’t say by which date. Apply early: without it the deduction can be "
                 "refused."),
                ("Do our losses survive a funding round?", "For a company whose shares change hands, section 119(3)(b) "
                 "lets an eligible startup carry a loss forward, whatever the change in holdings, if every "
                 "shareholder who held voting shares at the end of the loss year still holds them, and the loss arose "
                 "in its first ten years. Otherwise the 51% test of section 119(3)(a) applies. The "
                 f"{ui.tool('loss-carry-forward-register', 'loss register')} keeps track of the years."),
                ("Does the holiday cover capital gains or interest?", "No. Only the profit of the eligible business "
                 "is deducted. Interest on idle funds or a gain on selling an investment is taxed as usual."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, DPIIT or any official body. Profits are your "
              "estimates and tax is worked out on them alone: confirm with a chartered accountant before you choose "
              "your years.",
        sources=SOURCES,
        verified=VERIFIED,
    )]
