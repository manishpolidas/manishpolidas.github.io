"""Penalty for under-reporting or misreporting income, and the waiver route instead of it, under both Acts: section 439
and 440 of the Income-tax Act, 2025 (tax year 2026-27 onwards) and sections 270A and 270AA of the Income-tax Act, 1961
(earlier years). Script: static/t/penalty-waiver.js. See _src/TOOLS.md.

Rates (RULE, read by the script through TB.T.data()):
  under 50%   section 439(9) of the 2025 Act (Gazette p. 455): "The penalty referred to in sub-section (1) shall be 50% of
              the tax payable on under-reported income."
  mis 200%    section 439(10) (p. 455): "where under-reported income is in consequence of any misreporting thereof by any
              person, the penalty referred to in sub-section (1) shall be 200% of the tax payable on under-reported
              income"; the cases are in section 439(11)(a) to (f), and (g) "income referred to in section 195(1)(b)"
              added by section 98 of the Finance Act, 2026.
  lieu 100%   section 440(1), as substituted by section 99 of the Finance Act, 2026: "where penalty has been levied under
              the circumstances referred to in section 439(11)(a) to (f), additional income-tax amounting to 100% of the
              amount of tax payable on under-reported income has been paid within the period specified in the notice of
              demand, in lieu of such penalty". (In the Gazette text this clause appears twice, as (a) and (b), with the
              tax-and-interest condition numbered (I); the Bill, clause 85, has it once as (b). Same rate either way.)
  lieu_g 120% section 440(1)(c) as substituted: "where penalty has been levied under the circumstances referred to in
              section 439(11)(g), additional income-tax amounting to 120%".
  old_lieu    section 270AA(1)(b) of the 1961 Act, as substituted by section 21 of the Finance Act, 2026 "with effect from
              the 1st day of March, 2026": "where penalty has been levied or, as the case may be, leviable under the
              circumstances referred to in sub-section (9) of section 270A, additional income-tax amounting to one hundred
              per cent. of the amount of tax payable on under-reported income".
The 1961 Act's own rates (section 270A(7) 50%, 270A(8) 200%) could not be read here from an official copy of that Act;
the page says so (VERIFY.md). The tax on section 195 income uses tools/unexplained_cash.py RULE (rate and surcharge)."""
from tools.unexplained_cash import RULE as UX

VERIFIED = "2026-12-25"

RULE = dict(under=0.5, mis=2.0, lieu=1.0, lieu_g=1.2, old_lieu=1.0, act_from="2026-27", old_from="2026-03-01")

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
BILL_URL = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Finance_Bill.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 439, penalty for under-reporting and misreporting "
     "(pp. 453 to 456: the 50% and 200% rates in sub-sections (9) and (10), p. 455; the tax formula in sub-section (12), "
     "p. 455); section 440, immunity (p. 456); section 270(10), assessment (p. 305); section 271, best judgment "
     "assessment (p. 306); section 279, reassessment (p. 315); section 358(3) and (4), time to appeal (p. 380)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 21, section 270AA of the Income-tax Act, 1961 "
     "substituted from 1 March 2026; section 98, section 439(11)(g) and (13A) added; section 99, section 440(1) to (4) "
     "substituted (waiver of penalty and immunity from prosecution)", FA_URL),
    ("Finance Bill, 2026, clauses 15 and 85 and the Memorandum on them (immunity extended to misreporting: 100% for "
     "section 439(11)(a) to (f), 120% for section 439(11)(g); section 270AA from 1 March 2026)", BILL_URL),
]

YEARS = [("2026-27", "2026-27 (Income-tax Act, 2025)"), ("2025-26", "2025-26 (Income-tax Act, 1961)"),
         ("2024-25", "2024-25 (Income-tax Act, 1961)"), ("2023-24", "2023-24 (Income-tax Act, 1961)")]


def tools(ui):
    fld, seg, sel, datef, fs = ui.fld, ui.seg, ui.sel, ui.date, ui.fs
    form = (
        fs("The order",
           sel("yr", "Tax year of the order", YEARS,
               small="Tax year 2026-27 onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961.",
               pick="2026-27")
           + seg("kind", "What the order says", [("under", "Under-reporting"), ("mis", "Misreporting"),
                                                ("g", "Unexplained income (section 195)")],
                 small="Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.")
           + datef("got", "Date you received the order", "The assessment or reassessment order with its demand notice")
           + seg("paid", "Tax and interest in the order", [("yes", "Paid in time, or still in time"), ("no", "Not paid in time")])
           + seg("app", "Appeal against the order", [("no", "No appeal"), ("yes", "Appeal filed")]))
        + fs("Income",
             seg("ret", "Did you file a return?", [("yes", "Yes"), ("no", "No")],
                 small="Answer No also if you filed only after a reassessment notice.")
             + fld("inc", "Income in your return", "Total income as processed, in the intimation", "14,00,000")
             + fld("ass", "Income in the order", "Total income assessed or reassessed", "20,00,000")
             + seg("rg", "Tax regime", [("new", "New regime"), ("old", "Old regime")]))
    )
    how = ui.steps([
        ("The penalty", "If an assessment finds more income than your return showed, the difference is under-reported income. "
         "The penalty is 50% of the tax on it, or 200% if the officer finds misreporting: suppressed facts, unrecorded "
         "investments or receipts, false entries, expenses with no evidence, unreported international transactions, and from "
         "tax year 2026-27 income taxed under section 195 that you did not report (section 439 of the Income-tax Act, 2025; "
         "section 270A of the 1961 Act before it)."),
        ("The waiver route", "Instead of facing the penalty, you can apply to the Assessing Officer if you pay the tax and interest "
         "in the order by the date in the demand notice and file no appeal. For misreporting you also pay additional income-tax "
         "of 100% of the tax on the under-reported income (120% for section 195 income) in lieu of the penalty. The Finance Act, "
         "2026 opened this to misreporting: section 440 of the 2025 Act, and section 270AA of the 1961 Act from 1 March 2026."),
        ("The last day", "Apply within one month from the end of the month in which you received the order. An order received on "
         "10 December has until 31 January. The officer decides within three months from the end of the month the "
         "application is received."),
    ])
    return [dict(
        slug="penalty-and-waiver-calculator",
        group="filing", also=["money"], order=47,
        name="Penalty and waiver calculator",
        blurb="Penalty for under-reporting or misreporting income, and whether paying instead of appealing gets it waived, under both Acts.",
        keywords=["penalty under-reporting", "misreporting penalty", "270a penalty", "270aa immunity", "section 439", "section 440",
                  "penalty waiver", "immunity from penalty", "200% penalty", "50% penalty", "penalty in lieu", "additional income-tax",
                  "assessment order penalty", "appeal or pay"],
        h1="Penalty and waiver calculator",
        lede="An assessment order added income and a penalty notice may follow. Enter your return and the order to see the penalty "
             "for under-reporting or misreporting, whether the waiver route is open, what it costs and the last day to apply.",
        form=form,
        script="t/penalty-waiver.js",
        data=dict(rule=RULE, ux=dict(rate=UX["rate"], sur=UX["sur"])),
        example={"yr": "2026-27", "kind": "mis", "got": "2026-12-10", "inc": "1400000", "ass": "2000000"},
        empty="Enter the income in the order to see the penalty.",
        out_title="Penalty and waiver",
        assume="For an individual under 60, a resident, with income at slab rates (section 195 income at its own rate). "
               "The penalty is worked out on the whole difference; the order decides what is under-reported. Interest is not worked out.",
        sections=[
            ("How this is worked out", how),
            ("Before you decide", ui.bullets([
                "The waiver route means giving up the appeal. If the addition is wrong on the facts or the law, an appeal may be "
                "worth more than the penalty saved. A chartered accountant or tax lawyer can read the order with you.",
                "No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section "
                "270AA(3A) of the 1961 Act).",
                "The route covers an assessment under section 270(10) or a reassessment under section 279 (section 143(3) or 147 "
                "in the 1961 Act). A best judgment assessment (section 271, old 144) is not named.",
                "If the application is rejected, the time it took does not count against the 30 days to appeal (section 358(4)).",
                f"For a cash deposit or asset you can’t show a source for, see the {ui.tool('unexplained-cash-tax-calculator', 'unexplained cash calculator')}; "
                f"for each notice, the {ui.tool('notice-explainer', 'notice explainer')}.",
            ])),
            ("Questions", ui.faq([
                ("Is the penalty automatic?", "No. The officer has to start penalty proceedings and give you a chance to be heard. "
                 "Amounts explained in good faith with all the facts, some estimates and some transfer pricing additions are left "
                 "out (section 439(8))."),
                ("Does the waiver cover prosecution?", "Yes. Section 440 grants waiver of the penalty and immunity from proceedings "
                 "under sections 478 and 479 (sections 276C and 276CC in the 1961 Act)."),
                ("Can I appeal after the waiver is granted?", "No. Once the application is accepted, no appeal or revision lies against "
                 "the order (section 440(8))."),
                ("Is my data sent anywhere?", "No. The sums run in your browser; nothing is uploaded."),
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )]
