"""SCSS at maturity: take the money, extend for three years, or open a new account, and by when (round 108 H25, English only).
Script: static/t/scss-maturity.js, after static/t/eq-common.js (dates) and static/t/ssav-calc.js (TB.ssav.scss: interest, tax, TDS).
Tests: tests/scss_maturity.json. CSS prefix: scm-. Near it: scss-calculator (what an account pays), lock-in-break-tax-checker.

NOT opened: nsiindia.gov.in and dea.gov.in (certificate not verified), indiapost.gov.in (406). So the rules below come from the copies that
scss-calculator already cites, read on 28 December 2026, and the page says so and asks the reader to confirm at the branch.
Senior Citizen's Savings (Fourth Amendment) Scheme, 2023, G.S.R. 829(E), 7 November 2023 (Gazette text as reproduced):
  8(1) "may extend the account for a further block period of three years by making an application in Form-4 within a period of one year from
       the date of maturity or from the date of end of each block period of three years"
  8(2) "deemed to have been made from the date of maturity ... irrespective of the date of application"
  5(7) an extended account "shall earn interest at the rate applicable to the Scheme on the date of maturity or on the date of extended maturity"
  6(1)(iv) "closed before expiry of one year from the date of extension ... one per cent. of the deposit shall be deducted"
  7(1) paid "after the expiry of five years or after the expiry of each block period of three years"; "after closure ... new account or accounts may be opened again"
Scheme of 2019, G.S.R. 916(E), 12 December 2019 (an article setting out its paragraphs):
  6(1)(i) to (iii) closed before one year: interest paid is recovered; after one and before two: 1.5% of the deposit; after two: 1%.
  6(2) an extended account closed after one year from the extension: no deduction. 6(3) interest runs up to the day before closing.
  5(8) an account neither closed nor extended at maturity: the post office savings account rate.
Opened on pib.gov.in, 28 December 2026: PRID 1863390 (29 September 2022), closing after the holder's death is not premature closure.
Hedged on the page: how the last day of the one-year window is counted; later amendments; accounts opened under the scheme before December 2019;
the rate for a maturity day outside KNOWN."""

import datetime

import config as C
from tools.schemes_save import DATA as SAVE, QUARTER, RATES, S_123, S_153, S_RATES, S_TDS

SLUG = "scss-maturity-choices"
VERIFIED = "2026-12-28"
RULE = dict(years=5, block=3, window=12, y1=0.015, y2=0.01, ext1=0.01)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1863390"
# SCSS rate by the day the account matures: [first day, last day, % a year]. 8.2% from 1 April 2025 to 31 December 2026: VERIFY.md row 18.
# The running quarter is added from config.RATE_QTR and schemes_save.RATES, so nothing here changes at the quarterly update.
_end = datetime.date.fromisoformat(C.RATE_QTR["end"])
KNOWN = [["2025-04-01", "2026-12-31", 8.2], [_end.replace(month=_end.month - 2, day=1).isoformat(), C.RATE_QTR["end"], RATES["scss"]]]
SRC = [
    ("Senior Citizen’s Savings (Fourth Amendment) Scheme, 2023, G.S.R. 829(E) of 7 November 2023: extension, its rate and early closing, as reproduced",
     "https://taxguru.in/finance/senior-citizens-savings-fourth-amendment-scheme-2023.html"),
    ("Senior Citizens’ Savings Scheme, 2019, G.S.R. 916(E): early closing and interest after maturity, as reproduced",
     "https://taxguru.in/finance/senior-citizens-savings-scheme-2019-detailed-analysis.html"),
    ("Finance Ministry note of 29 September 2022 on closing an account after a death (PIB)", PIB),
] + S_RATES + [S_TDS, S_153, S_123]
CSS = (".scm-l{margin:6px 0 0;padding-inline-start:20px}.scm-l li{margin:4px 0}"
       ".tt.scm-t th,.tt.scm-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, fld, sel, seg, date, tool, inr, opt = ui.fs, ui.fld, ui.sel, ui.seg, ui.date, ui.tool, ui.inr, ui.opt
    r, amt = RATES["scss"], 1500000
    q = round(amt * r / 400)
    form = (
        fs("Your SCSS account",
           date("sm_od", "Date you opened it", "It is in the passbook or on the deposit receipt")
           + fld("sm_amt", "Amount in it", "What you put in, up to ₹30 lakh", "15,00,000"))
        + opt("Already extended it once or more?",
              sel("sm_ext", "Times you have extended it", [("0", "Not yet"), ("1", "Once"), ("2", "Twice"), ("3", "Three times")], "Each time adds 3 years", pick="0"),
              "Leave it if you have not")
        + opt("Closing it early?",
              date("sm_cl", "Day you want to close it", "To see what is cut"), "Or closing soon after extending")
        + opt("Tax, or a rate from your branch",
              fld("sm_rate", "SCSS rate on the maturity day, % a year", "Blank: we use the rate if this site has it", f"{r:g}", dec=True)
              + fld("age", "Your age", "On 31 March. Blank: 60", "65", p="age")
              + fld("salary", "Pension or salary a year", "Before the standard deduction", "4,80,000", p="salary")
              + fld("oinc", "Other income a year", "Other interest, rent after its 30% deduction", "0")
              + seg("regime", "Your tax regime", [("new", "New"), ("old", "Old")], p="regime"),
              "For the interest you keep after tax"))
    return [dict(
        slug=SLUG, rates=True, group="schemes", also=["family"], order=36, who=["senior"],
        name="SCSS maturing: your choices",
        title="SCSS maturity: extend or withdraw, and by when",
        blurb="Senior Citizens’ Savings account maturing? See the date, the last day to extend, the rate that applies and what closing early costs.",
        desc="Senior Citizens’ Savings account maturing? Enter the opening date to see the last day to extend, the rate that applies and what closing early costs.",
        keywords=["scss maturity", "scss extension", "scss extend after 5 years", "scss form 4", "scss matured what to do", "scss premature closure penalty",
                  "scss extension interest rate", "senior citizen savings scheme extension", "scss renewal", "scss 5 saal baad"],
        h1="My SCSS account is maturing. What now?",
        lede="After 5 years you can take the money, extend for 3 more years, or close it and open a new one. To extend, you give a form within one year. Enter the opening date to see your dates.",
        form=form, script="t/scss-maturity.js", scripts=("t/eq-common.js", "t/ssav-calc.js"), css=CSS,
        data=dict(SAVE, rule=RULE, known=KNOWN), layout="stack",
        example={"sm_od": "2021-12-20", "sm_amt": "1500000"},
        empty="Enter the date you opened the account and the amount in it.",
        out_title="Your SCSS dates and choices",
        next=[("scss-calculator", "What a new SCSS account pays, after tax"),
              ("retiree-monthly-income-planner", "Turn the money into a monthly income", "en"),
              ("form-15g-15h-checker", "Stop TDS if your tax is nil"),
              ("lock-in-break-tax-checker", "Closing before 5 years? Tax on the 80C you claimed", "en"),
              ("post-office-mis-calculator", "Compare with the post office monthly scheme", "en")],
        assume="The account matures on the same date 5 years later. Interest is four full quarters a year. The last day to extend is taken as the same date one year after maturity. Go well before it.",
        small="Information, not advice. Not connected with any bank or the post office.",
        sections=[
            ("A worked example", f"<p>Ramesh opened his account with {inr(amt)} on 20 December 2021. It matured on <b>20 December 2026</b>.</p>" + ui.bullets([
                "If he wants to extend, he gives Form 4 by 20 December 2027. The 3 years still count from 20 December 2026, so they end on 20 December 2029.",
                f"The rate is the one on the day it matured, {r:g}%. That is {inr(amt)} × {r:g}% ÷ 4 = <b>{inr(q)} every three months</b>.",
                f"If he then closes it before 20 December 2027, 1% is cut: {inr(round(amt * RULE['ext1']))}. After that day nothing is cut.",
                "If he does nothing, the money earns only the lower savings account rate."])),
            ("Your choices", ui.table(["", "Take the money", "Extend", "Close it and open a new one"], [
                ["Form", "Form 3", "Form 4, within one year of maturity", "Form 3, then a new account form"],
                ["How long", "Ends now", "3 more years from the maturity date", "5 new years"],
                ["Rate", "None", "The SCSS rate on the maturity day", "The SCSS rate on the day you open it"],
                ["Closing early", "Does not apply", "1% cut in the first year, nothing after", "The full early-closing cuts start again"],
                ["Limit", "None", "The same amount stays in", "₹30 lakh across all your SCSS accounts"],
            ], "scm-t")),
            ("What closing early costs", ui.table(["When you close", "What is cut"], [
                ["Before 1 year", "All the interest you were paid is taken back"],
                ["After 1 year, before 2", "1.5% of the deposit"],
                ["After 2 years, before 5", "1% of the deposit"],
                ["Extended, in the first year of the extension", "1% of the deposit"],
                ["Extended, after that", "Nothing"],
            ], "scm-t") + "<p>If you claimed 80C (now section 123) on the deposit, closing before 5 years also has a tax cost. See the "
             + tool("lock-in-break-tax-checker", "lock-in break checker") + ".</p>"),
            ("Questions", ui.faq([
                ("Extend, or open a new account?", "Compare the two rates. Extending keeps the maturity-day rate and lets you leave free after one year. A new account takes the rate on the day you open it, for 5 years."),
                ("Can I extend more than once?", "Yes. Since November 2023 each block of 3 years can be followed by another, with a new form each time."),
                ("I am late, but still inside the year. Do I lose interest?", "The scheme treats the extension as starting on the maturity date, whatever day you apply. Ask the branch to confirm how it will pay the months in between."),
                ("Is the interest taxed after I extend?", "Yes, as before, at your slab rate. TDS at 10% is cut when a year’s interest from one bank or post office is above ₹1 lakh at 60 or over."),
                ("The account holder has died. Is there a cut?", "No. A Finance Ministry note says closing after a death is not early closing. The SCSS rate is paid up to that day, then the savings account rate."),
            ])),
            ("What we read, and what to confirm", "<p>We could not open the National Savings Institute or India Post pages. The rules here come from published copies of the scheme and its 2023 change, listed below. "
             "<b>Confirm the last day, the rate and any cut with your bank or post office</b> before you act. Accounts opened before 12 December 2019 began under an older scheme, so ask which rules apply.</p>"
             f"<p>This site has the SCSS rate up to {ui.C.RATE_QTR['span'].split(' to ')[1]}. For a later maturity day it does not guess.</p>"),
        ],
        sources=SRC, verified=VERIFIED,
    )]
