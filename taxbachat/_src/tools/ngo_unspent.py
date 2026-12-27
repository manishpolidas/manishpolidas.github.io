"""Unspent NGO income planner (round 82, English only): a registered non-profit organisation that spent less than 85% of the year's income plans the
gap: how much to put in Form 108 (deemed application, spend next year), how much in Form 109 (set apart for up to five years), the last dates, and
the tax if a date is missed. Also a check on money set apart earlier, with Form 110 for a change of purpose. trust-income-application-calculator
does the 85% test in detail; this page starts from the gap and is linked both ways.
Script: static/t/ngo-unspent.js. Tests: tests/ngo_unspent.json. CSS prefix: none.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620): section 334(1)(a), page 360, "at the rate of 30% on specified income"; section 336, page 361, taxable
    regular income; section 337 Table, page 362, specified income: Sl. No. 6 applied to other purposes, Sl. No. 8 not applied "within the period for
    which it was accumulated" (taxed in the "Last of the tax years"), Sl. No. 9 "credited or paid to any other registered non-profit organisation",
    Sl. No. 13 deemed application not actually applied; section 341(5) to (7), pages 364 to 365: the shortfall "or any part thereof, at the
    option", applied "in the tax year immediately succeeding", or, for income not received, "during the tax year in which the income is received or in
    the tax year immediately succeeding"; option by the section 263(1) due date; section 342, page 366: statement by the same date, "purpose and
    period, not exceeding five years"; (3) court order time excluded; (4) section 350 modes; (5) and (6) change of purpose with the officer's leave;
    (7) dissolution.
  - Section 263(1)(c) due dates as substituted by the Finance Act, 2026 (egazette 271439), section 66(a). Sections 334 to 343 are not amended.
  - Income-tax Rules, 2026 as first notified: rules 184 (Form 108), 185 (Form 109), 186 (Forms 110 and 111), 188 (Form 112, audit report "one month
    prior to the due date").
Not confirmed, hedged on the page: (a) whether the period of up to five years counts the year of the income (both dates shown, the earlier treated as
safe, as in trust-income-application-calculator); (b) whether a late Form 108 or 109 can be accepted; (c) surcharge and cess on the 30%; (d) the tax
on taxable regular income (depends on the legal form); (e) money set apart under the 1961 Act before 1 April 2026 (Form 10), and Forms 9A and 10 for
2025-26 (general knowledge); (f) a last date for Form 110: none is given in section 342(5) or rule 186."""
from tools.trust_application import APPLY_PCT, MAX_YEARS, SPECIFIED_RATE, YEARS

VERIFIED = "2026-12-27"
SLUG = "accumulate-unspent-ngo-income"
ACT = ("Income-tax Act, 2025: sections 334 to 337, the tax and what triggers it (Gazette pages 360 to 362); section 341(5) to (7), deemed application "
       "(pages 364 to 365); section 342, setting income apart (page 366)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 66, the return due dates", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rules 184 to 186, Forms 108 to 111; rule 188, audit report",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
# Return due dates, section 263(1)(c) as substituted by the Finance Act, 2026: month-day in the year after the tax year.
DUE = {"aud": "10-31", "biz": "08-31", "oth": "07-31", "tp": "11-30"}


def tools(ui):
    fld, sel, seg = ui.fld, ui.sel, ui.seg
    form = (
        ui.fs("This year’s income",
              sel("ty", "Year of the income", [(y, "Tax year " + y) for y in YEARS], pick=YEARS[0])
              + fld("reg", "Income for the year", "Income from your work, property and investments, and donations. Leave out corpus donations", "50,00,000")
              + fld("app", "Spent on your objects in India", "Paid in the year. Count only 85% of what you gave to other registered charities", "30,00,000"))
        + ui.fs("What you can spend later",
                fld("unr", "Income not yet received", "The part of the gap you could not spend because the money had not come in", "0")
                + sel("ry", "Year you expect to receive it", [(y, "Tax year " + y) for y in YEARS[1:]], pick=YEARS[1])
                + fld("nxt", "You will surely spend next year", "From the money you did receive", "5,00,000")
                + seg("how", "How to cover the gap", [("mix", "Split it for me"), ("f108", "All in Form 108"), ("f109", "All in Form 109")])
                + sel("yrs", "Period to set money apart for", [(str(n), str(n) + (" year" if n == 1 else " years")) for n in range(MAX_YEARS, 0, -1)],
                      "Not more than five years", pick=str(MAX_YEARS)))
        + ui.fs("Your return",
                sel("ret", "Which fits you", [
                    ("aud", "Accounts are audited, or you are a company"), ("biz", "Business income, no audit"), ("oth", "No audit, no business income"),
                    ("tp", "Transfer pricing report needed")], "Accounts must be audited if income is above the tax-free limit before these exemptions", pick="aud")
                + ui.date("fd", "Forms filed on", "Or the day you plan to file. Blank means on time"))
        + ui.opt("Money you set apart in an earlier year",
                 fld("old", "Amount set apart", "Under section 342, with Form 109", "0")
                 + fld("osp", "Spent on its stated purpose so far", "", "0")
                 + ui.date("oend", "Last day of the period you stated")
                 + sel("chg", "What you want to do with the rest", [
                     ("same", "Spend it on the stated purpose"), ("new", "Use it for a different purpose"), ("give", "Give it to another charity"),
                     ("shut", "We are closing down")], pick="same")))
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=49, who=["give"],
        name="Unspent NGO income planner",
        title="NGO spent under 85%? Form 108 or Form 109, and last dates",
        desc="Trust or NGO spent less than 85% of its income? Split the gap between Form 108 and Form 109, and see the last dates and the tax if you miss one.",
        blurb="Your trust or NGO could not spend 85% this year? Plan the gap with Form 108 or Form 109, and see the last dates.",
        keywords=["form 108", "form 109", "form 110", "form 9a", "form 10", "deemed application", "accumulation of income", "unspent income trust",
                  "85% not spent", "change of purpose accumulation", "section 342", "section 341", "section 11(2)"],
        h1="Plan your NGO’s unspent income",
        lede="A registered trust or NGO must spend 85% of its income each year, or tell the tax office what it will do with the rest. Enter your figures "
             "to split the gap between the two forms and see the last date for each step.",
        form=form, script="t/ngo-unspent.js", layout="stack",
        data=dict(pct=APPLY_PCT, rate=SPECIFIED_RATE, max=MAX_YEARS, due=DUE),
        example={"ty": YEARS[0], "reg": "5000000", "app": "3000000", "unr": "250000", "ry": YEARS[1], "nxt": "500000", "how": "mix", "yrs": "5", "ret": "aud"},
        empty="Enter your income for the year.",
        out_title="Your plan",
        next=[("trust-income-application-calculator", "The 85% test in detail", "en"),
              ("donation-statement-and-certificate-desk", "Donor statement and certificates", "en"),
              ("trust-registration-deadline-checker", "When to renew your registration", "en"),
              ("books-of-account-checker", "Books you must keep")],
        assume="For a trust, society or section 8 company with registration in force under the 2025 Act. Your figures are taken as they are. The page does "
               "not check what counts as income or spending.",
        sections=[
            ("The two forms", ui.bullets([
                "<b>Form 108</b> treats the gap as spent now. You must spend it on your objects in India by the end of the next tax year. For income not "
                "received, you have until the end of the year after you receive it.",
                "<b>Form 109</b> sets money apart for a purpose you name, for a period you state, up to five years. The money may sit only in the "
                "investments the Act permits.",
                "<b>Both</b> are due by your return’s due date.",
            ]) + "<p>For income of 2025-26 and before, the old Act and its Forms 9A and 10 apply. We have not checked those rules again here.</p>"),
            ("A worked example", "<p>A trust with audited accounts has income of ₹50,00,000 in 2026-27 and spends ₹30,00,000. It had to spend 85%, or "
             "₹42,50,000, so the gap is ₹12,50,000.</p>" + ui.table(["Part of the gap", "Amount", "Form", "Spend by"], [
                 ["Income to be received in 2027-28", "₹2,50,000", "Form 108", "31 March 2029"],
                 ["Will be spent next year", "₹5,00,000", "Form 108", "31 March 2028"],
                 ["Set apart for five years", "₹5,00,000", "Form 109", "31 March 2031, the safe date"],
             ]) + "<p>Both forms are due with the return, by 31 October 2027.</p>"),
            ("If you miss a date", ui.bullets([
                "<b>No form on time:</b> the gap becomes taxable income of that year. The rate depends on whether you are a trust, society or company.",
                "<b>Form filed, money not spent in time:</b> the unspent part is taxed at 30%. Any surcharge and cess come on top.",
                "<b>Money spent on something else, or given to another charity:</b> money set apart is taxed at 30% in that year.",
            ])),
            ("Changing the purpose", "<p>Apply to your Assessing Officer in Form 110 and wait for the order in Form 111. The new purpose must be within your "
             "objects and in India. The Act gives no last date for the request, so apply well before the period ends.</p>"),
            ("Questions", ui.faq([
                ("Can we use both forms in the same year?", "Yes. You can treat all or part of the gap as spent with Form 108, and set apart the rest with "
                 "Form 109."),
                ("What about the other 15%?", "You may keep up to 15% of the income without either form. If you invest it, use the investments the Act permits."),
                ("When do the five years start?", "The Act does not say if the year of the income is counted. We show the earlier date as the safe one."),
                ("A court stopped us from spending. Does the time run?", "No. For money set apart, the time under a court order is left out."),
                ("Can we file late?", "The two sections give no extra time. Ask a chartered accountant about a request to accept a late form."),
                ("Are my figures sent anywhere?", "No. They stay in this browser. “Start again” clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )]
