"""Employer PF, NPS and superannuation over the yearly limit (round 73, English only): the employer's contributions
above the limit taxed as a perquisite, and the annual accretion on that excess worked out by rule 16's formula.
Script: static/t/pf-nps-excess.js. Tests: tests/pf_nps_excess.json. CSS prefix: px-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 17(1)(h) (page 38): a perquisite includes the "aggregate amount of any contribution, in excess of" the
    limit (TB.tax.L.retireCap) "in a tax year, made to the account of the assessee by the employer— (i) in a
    recognised provident fund; (ii) in the scheme referred to in section 124(1); and (iii) in an approved
    superannuation fund".
  - Section 17(1)(i) (page 39): "the annual accretion by way of interest, dividend or any other amount of similar
    nature during the tax year to the balance at the credit of the fund or scheme referred to in clause (h),
    computed in such manner, as may be prescribed (to the extent it relates to the contribution referred to in the
    said clause in any tax year)".
Income-tax Rules, 2026, rule 16 (e-filing portal PDF): "TP = (PC/2) × R + (PC1 + TP1) × R"; TP1 the perquisite
under 17(1)(i) for tax years "commencing on or after the 1st April, 2020 other than the current tax year"; PC and PC1
the employer's contributions above the limit (the rule's text for PC reads "₹ 750000 lakhs", taken as the same
limit as PC1); R = I / F(avg.), F(avg.) the balance on the first day plus the balance on the last day, divided by
two; 16(2)(b): where TP1 plus PC1 exceed the balance on the first day, "the excess amount shall be ignored".
Finance Act, 2026 does not amend section 17 or 124.
Not in the Act, so hedged on the page: the return used when the fund income is not known (an estimate, not rule 16's
R); the tax worked out at the user's own slab with the site's tax engine; whether the employer's PF on a capped wage
or a fund's own accounting changes I."""
from taxjs import F, rupees

SLUG = "employer-pf-nps-excess-calculator"
VERIFIED = "2026-12-27"
CAP = rupees(F.L["retireCap"])

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 17(1)(h) and (i), employer "
       "contributions above the limit and the annual accretion on them (Gazette pages 38 to 39) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, rule 16: annual accretion under section 17(1)(i) (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".px-l{margin:6px 0 0;padding-inline-start:20px}.px-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg = ui.fs, ui.fld, ui.seg
    form = (
        fs("Your employer's contributions this tax year",
           fld("epf", "Employer's PF", "Recognised provident fund (EPF), the employer's share only", "2,16,000")
           + fld("nps", "Employer's NPS", "Into your NPS account (section 124(1))", "5,04,000")
           + fld("saf", "Employer's superannuation fund", "An approved superannuation fund, if any"))
        + fs("The excess from earlier years",
             fld("pc1", "Employer contributions above the limit in earlier years", "Added up for every tax year from "
                 "2020-21 to last year (Form 16 or your payslips show the taxed excess)", "2,00,000")
             + fld("tp1", "Accretion on that excess already taxed", "The section 17(1)(i) perquisite of those years, added up", "20,000"))
        + fs("What the funds earned this year",
             fld("opn", "Balance in the funds on 1 April", "PF, NPS and superannuation together", "40,00,000")
             + fld("cls", "Balance in the funds on 31 March", "PF, NPS and superannuation together", "50,00,000")
             + fld("inc", "Interest, dividend or other income credited this year", "From your passbook and NPS statement", "3,60,000")
             + fld("ret", "Or a return a year, %", "Used only if the income credited is blank: an estimate", "8.25", dec=True))
        + ui.opt("The tax on it",
                 fld("ti", "Your taxable income without this perk", "To work out the extra tax", "20,00,000")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")))
    return [dict(
        slug=SLUG,
        group="salary", order=78,
        name="Employer PF and NPS excess calculator",
        title=f"Employer PF, NPS above {CAP}: taxable perk calculator, FY {ui.TAX_YEAR}",
        blurb=f"Employer PF, NPS and superannuation above {CAP} a year: the taxable excess and the yearly return on it "
              "under rule 16.",
        keywords=["employer pf nps excess", "17(1)(h)", "17(1)(i)", "rule 16", "annual accretion",
                  "employer contribution limit", "epf nps superannuation perquisite", "17(2)(vii)", "17(2)(viia)",
                  "7.5 lakh employer contribution", "taxable perquisite pf interest"],
        h1="Employer PF and NPS excess calculator",
        desc=f"Employer PF and NPS excess calculator, FY {ui.TAX_YEAR}: PF, NPS and superannuation above {CAP} a year, "
             "the taxed excess and its accretion (rule 16).",
        lede=f"When your employer's PF, NPS and superannuation contributions for you add up to more than {CAP} in a "
             "tax year, the excess is taxed as a perk, and so is what that excess earns in every later year. Enter "
             "the contributions and your fund balances to see both. Nothing leaves your browser.",
        form=form, script="t/pf-nps-excess.js", css=CSS, layout="stack",
        example={"epf": "216000", "nps": "504000", "saf": "150000", "pc1": "200000", "tp1": "20000",
                 "opn": "4000000", "cls": "5000000", "inc": "360000", "ti": "2000000", "rg": "new"},
        empty="Enter your employer's PF, NPS and superannuation contributions to see the taxable excess.",
        out_title="The taxable excess and its accretion",
        related=["employer-pf-contribution", "employer-nps-contribution", "restructure-your-ctc"],
        next=[("bulk-tax-calculator", "Payroll or HR? Bulk tax calculator for many employees"),  # round-73 second link in
              ("employer-nps-calculator", "Employer NPS: the deduction and your take-home"),
              ("pension-scheme-exit-tax-checker", "Leaving NPS? Tax on the exit, early exit or a nominee's claim", "en"),
              ("epf-withdrawal-tax-calculator", "Taking out your EPF? Tax on the withdrawal"),
              ("recognised-pf-excess-salary-checker", "Employer PF above 12%, or PF trust interest above the notified rate", "en"),  # round-74
              ("pf-early-withdrawal-recompute", "Out before five years? The tax, year by year", "en")],  # round-74 pf-early-withdrawal-recompute
        assume=f"Tax year {ui.TAX_YEAR}, a resident employee. Contributions are the employer's share only. The extra "
               "tax is at your own slab with surcharge and cess, worked out with the site's tax engine.",
        sections=[
            ("How it works", ui.steps([
                ("Add up the employer's money", "The employer's PF, its NPS contribution and its approved "
                 f"superannuation fund contribution count together. Whatever is above {CAP} in the tax year is a "
                 "perquisite, taxed in your salary (section 17(1)(h))."),
                ("The return on the excess", "What the excess earns is also a perquisite each year "
                 "(section 17(1)(i)). Rule 16 works it out as TP = (PC/2) × R + (PC1 + TP1) × R: half of this "
                 "year's excess (PC) and all of the earlier excess (PC1) and earlier taxed accretion (TP1), at the "
                 "funds' rate of return R."),
                ("The rate of return", "R is the income credited this year divided by the average of the balance "
                 "on 1 April and on 31 March. If you leave the income blank, this page uses the return you enter "
                 "instead; that is an estimate."),
                ("A cap for small balances", "If the earlier excess and accretion add up to more than the balance on "
                 "1 April, the part above the balance is ignored (rule 16(2)(b))."),
            ])),
            ("Check with your payroll", ui.bullets([
                "Your Form 16 (Form 130 from tax year 2026-27) should show the excess and the accretion as "
                "perquisites. If it doesn't, add them in your return yourself.",
                "Earlier excess counts only from tax year 2020-21; keep the figures of each year for the next.",
                "The NPS deduction under section 124(1) is separate: the employer's NPS still comes off your income "
                "up to its own limit. See the employer NPS calculator.",
            ])),
            ("Questions", ui.faq([
                ("Is my own PF or VPF counted?", "No. Only what the employer puts in counts here. Interest on large "
                 "contributions of your own is taxed under a different rule; see the EPF pages."),
                ("Why only half of this year's excess?", "The formula assumes the excess went in through the year, "
                 "so on average it earned for half of it."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
