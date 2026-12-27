"""Trust income application calculator: has a registered charity or religious trust (a registered non-profit
organisation) applied 85% of its regular income, what is its taxable regular income, and by when must income it
accumulates be used (sections 334 to 343 of the Income-tax Act, 2025; the old sections 11 to 13).
English only (owner, 26 Dec 2026). Script: static/t/trust-application.js. Tests: tests/trust_application.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 334(1) (Gazette page 360): tax is the aggregate of "(a) at the rate of 30% on specified income for such tax
    year; and (b) at the rate applicable on taxable regular income and any residual income for such tax year under
    other provisions of this Act".
  - section 335 (pages 360 to 361): regular income is income from charitable or religious activity, income from
    property, deposit or investment held for those purposes, "voluntary contributions received", and gains of
    permitted commercial activity.
  - section 336 (page 361): taxable regular income is "(a) nil, where 85% or more of the regular income of such tax
    year has been applied as per provisions of section 341 or accumulated under section 342 ... ; and (b) in any other
    case, 85% of the regular income for such tax year as reduced by its application ... as per provisions of section
    341 or accumulation thereof under section 342 in such tax year".
  - section 337 Table (pages 361 to 362): specified income includes Sl. No. 8, accumulated income "not applied ...
    within the period for which it was accumulated or set apart as specified in section 342(1)", taxable in the "Last
    of the tax years for which income was so accumulated or set apart"; Sl. No. 13, deemed application "not actually
    applied ... within the period specified in section 341(6)".
  - section 338(b) (page 363): corpus donations are not included in regular income.
  - section 341(1) (page 363): application is "(a) any sum ... applied by it for charitable or religious purpose in
    India ... where such sum is paid during the tax year" and "(b) 85% of the sum paid by way of donation made to any
    other registered non-profit organisation". 341(3) (page 364): not application: depreciation on an asset already
    claimed as application, "a claim of set off ... of any excess application of any of the years preceding", and a
    corpus donation to another organisation. 341(4) (page 364): application "from corpus, loan or borrowing,
    accumulated income, specified income or deemed accumulated income shall not be considered as application".
  - section 341(5) and (6) (page 364): a shortfall below 85% may at the organisation's option be treated as deemed
    application, to be applied "(a) during the tax year in which the income is received or in the tax year immediately
    succeeding such tax year" where the income was not received, "(b) in the tax year immediately succeeding the tax
    year in which the income was derived" for any other reason. 341(7) (page 365): option by the section 263(1) due date.
  - section 342(1) (page 366): accumulation by a statement filed by the section 263(1) due date "stating therein the
    purpose and period, not exceeding five years"; 342(2): money paid to another organisation out of it is not
    application; 342(3): time under a court order or injunction is excluded; 342(4): invested in section 350 modes.
  - section 343(1) (page 366): "The regular income, as reduced by the application of income as per the provisions of
    section 341 and accumulated or set apart income under section 342, to the extent of 15% of regular income, shall be
    considered as deemed accumulated income".
  - Income-tax Rules, 2026: rule 184 (Form No. 108, option for deemed application), rule 185 (Form No. 109, statement of
    accumulation), both "on or before the due date specified under section 263(1)"; rule 186 (Form No. 110, change of
    purpose).
  - Finance Act, 2026 (egazette 271439), searched for the non-profit sections: section 77 amends 332(1)(f), section 78
    amends 349, section 79 amends 351(1), section 80 amends 352(4), section 81 inserts 354A (mergers). Sections 334 to
    343 are not amended.
Not confirmed, hedged on the page: (a) when the "period, not exceeding five years" of section 342(1) starts: the page
shows the last tax year both ways (period counted from the year of accumulation, and from the next year) and takes the
earlier as the safe date; (b) the tax on taxable regular income: rate "applicable ... under other provisions", which
depends on the organisation's legal form, so the page does not work it out; (c) surcharge and cess on specified income
are not worked out; (d) where the income behind a deemed application under 341(6)(a) is received in a later year, the
page shows the year after the year of the income, as the user enters the year it was due.
"""

VERIFIED = "2026-12-26"
SLUG = "trust-income-application-calculator"

# The Act's own figures (sections 334(1)(a), 336, 341(1)(b), 342(1), 343(1)); not Budget figures.
APPLY_PCT = 85
DEEMED_ACC_PCT = 15
SPECIFIED_RATE = 30
MAX_YEARS = 5
YEARS = ["2026-27", "2027-28", "2028-29", "2029-30", "2030-31"]

ACT = ("Income-tax Act, 2025: sections 334 and 335, Gazette page 360; 336 and 337 Table, pages 361 to 362; 338 and "
       "341(1), page 363; 341(2) to (6), page 364; 341(7), page 365; 342 and 343, page 366",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 184 (Form No. 108, deemed application), rule 185 (Form No. 109, accumulation), "
         "rule 186 (Form No. 110, change of purpose)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FA = ("Finance Act, 2026, sections 77 to 81: amend sections 332, 349, 351 and 352 and insert 354A; sections 334 to 343 "
      "not changed",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".tia .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    fs, seg, fld, sel = ui.fs, ui.seg, ui.fld, ui.sel
    form = ('<div class="tia">'
            + fs("The year",
                 sel("ty", "Tax year of the income", [(y, "Tax year " + y) for y in YEARS],
                     "The year the regular income was earned (1 April to 31 March)")
                 + fld("reg", "Regular income for the year",
                       "Income from your charitable or religious activity, from property and investments held for it, "
                       "and voluntary contributions. Leave out corpus donations (section 338)", "50,00,000"))
            + fs("What you used it for",
                 fld("app", "Spent on your objects in India, paid during the year",
                     "Not out of corpus, loans or earlier accumulations (section 341(4)). Leave out depreciation on assets "
                     "already counted as application", "38,00,000")
                 + fld("don", "Donations paid to other registered charities", "Not corpus donations. Only 85% of these "
                       "counts (section 341(1)(b))", "0")
                 + fld("acc", "Set apart for later use (Form No. 109)", "Accumulated under section 342 for a stated "
                       "purpose, by the return due date", "0")
                 + sel("yrs", "Period stated for the accumulation", [(str(n), str(n) + (" year" if n == 1 else " years"))
                       for n in range(MAX_YEARS, 0, -1)], "Not more than five years (section 342(1))"))
            + ui.opt("Deemed application (Form No. 108)",
                     fld("dap", "Shortfall to treat as deemed application", "Optional: part of the shortfall below 85% "
                         "you choose to treat as applied, and must spend later (section 341(5))", "0")
                     + seg("why", "Why the shortfall",
                           [("other", "Any other reason"), ("unrec", "Income not received in the year")],
                           "Decides the year by which it must be spent (section 341(6))"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="business", also=["filing"], order=48,
        who=["give"],
        name="Charitable trust: has it applied 85% of its income?",
        blurb="For a registered trust or NGO: the 85% application test, taxable regular income, and the year by which "
              "accumulated income must be used.",
        keywords=["charitable trust", "85% application", "section 11", "accumulation", "form 10", "form 109",
                  "deemed application", "ngo tax", "trust income", "registered non-profit organisation",
                  "section 336", "section 342", "15% accumulation", "religious trust", "section 12a"],
        h1="Has your charitable trust applied enough of its income?",
        title="Charitable trust 85% application test, section 336",
        desc="For a registered trust, society or NGO: the 85% application test, the taxable regular income and the "
             "year accumulated income must be used by.",
        lede="A registered charitable or religious trust, society or section 8 company pays no tax on its regular income "
             "if it applies or sets apart at least 85% of it for its objects in the year. Enter the year’s figures to see "
             "any shortfall, the taxable regular income, and by when money set apart must be spent.",
        form=form,
        script="t/trust-application.js",
        layout="stack",
        data=dict(applyPct=APPLY_PCT, accPct=DEEMED_ACC_PCT, specRate=SPECIFIED_RATE, maxYears=MAX_YEARS),
        css=CSS,
        example={"ty": "2026-27", "reg": "5000000", "app": "3800000", "don": "0", "acc": "300000", "yrs": "5"},
        empty="Enter the trust’s regular income for the year.",
        out_title="The 85% test",
        next=[("donation-deduction-calculator", "Tax relief for your donors"),
              ("tax-time-limits-checker", "Time limits for assessment and notices"),
              ("books-of-account-checker", "Books of account to keep"),
              ("trust-registration-deadline-checker", "When to renew the trust’s registration", "en"),
              ("accumulate-unspent-ngo-income", "Plan the gap: Form 108 or Form 109", "en"),  # round-82
              ("donation-statement-and-certificate-desk", "Donor statement and certificates", "en")],  # round-72 trust-registration-deadline-checker
        assume="Information, not advice. For a registered non-profit organisation (a trust, society or section 8 company "
               "registered under the Income-tax Act, 2025) whose registration is in force. The figures are yours; the "
               "page applies sections 336, 341, 342 and 343 to them and does not check what counts as regular income or "
               "application. It does not work out tax: the rate on taxable regular income depends on the organisation’s "
               "legal form.",
        sections=[
            ("The rule", ui.bullets([
                "Section 336 of the Income-tax Act, 2025 (the old section 11): taxable regular income is nil if 85% or "
                "more of the year’s regular income is applied (section 341) or accumulated (section 342) in that year. "
                "Otherwise it is 85% of the regular income less what was applied and accumulated.",
                "Application (section 341(1)) is money paid in the year for your charitable or religious objects in "
                "India, and 85% of donations paid to other registered non-profit organisations. Spending out of corpus, "
                "loans, earlier accumulations or deemed accumulated income does not count (341(4)), nor does a set-off "
                "of an earlier year’s excess spending (341(3)(b)).",
                "Accumulation (section 342(1)): you can set apart part of the income for a stated purpose and a period "
                "of not more than five years by filing Form No. 109 (rule 185) by the due date of the return. The money "
                "must be invested in the modes of section 350.",
                "Deemed accumulation (section 343): what is left after application and accumulation, up to 15% of the "
                "regular income, is deemed accumulated income. It too must sit in section 350 modes.",
                "Deemed application (section 341(5) to (7)): a shortfall below 85% can be treated as applied by filing "
                "Form No. 108 (rule 184) by the return due date. It must then be spent in the next tax year, or, if the "
                "income was not received, in the year it is received or the year after.",
                "Accumulated income not used within its period is specified income of the last year of the period "
                "(section 337, Table: Sl. No. 8), and deemed application not spent in time is specified income too (Sl. "
                "No. 13). Specified income is taxed at " + str(SPECIFIED_RATE) + "% (section 334(1)(a)).",
                "The Finance Act, 2026 amended sections 332, 349, 351 and 352 and added section 354A on mergers. "
                "Sections 334 to 343 used here are unchanged.",
            ])),
            ("Not settled here", ui.bullets([
                "<b>When the five years start.</b> Section 342(1) says “period, not exceeding five years” but not "
                "whether it counts the year of accumulation. The page shows the last year both ways and treats the "
                "earlier one as the safe date.",
                "<b>Tax on a shortfall.</b> Taxable regular income is taxed “at the rate applicable ... under other "
                "provisions” (section 334(1)(b)), which depends on whether the organisation is a trust, society or "
                "company. This page shows the amount only.",
                "<b>What counts.</b> The page takes your figures as regular income and application. Commercial receipts, "
                "anonymous donations and payments to related persons have their own rules (sections 337, 345 and 346).",
            ])),
            ("A worked example", "<p>A trust has ₹50 lakh of regular income in tax year 2026-27. It spends ₹38 lakh on "
             "its objects and sets apart ₹3 lakh for a new hostel for five years with Form No. 109. 85% of ₹50 lakh is "
             "₹42.5 lakh; it applied and accumulated ₹41 lakh, so ₹1.5 lakh is taxable regular income. The ₹9 lakh left "
             "over is more than 15% of ₹50 lakh (₹7.5 lakh), so ₹7.5 lakh is deemed accumulated. Treating the ₹1.5 lakh "
             "as deemed application with Form No. 108 makes the taxable amount nil, but it must then be spent in "
             "2027-28.</p>"),
            ("Questions", ui.faq([
                ("Does a corpus donation count as regular income?", "No. A donation given with a direction that it form "
                 "part of the corpus, and invested in section 350 modes, is left out of regular income (sections 338(b) "
                 "and 339). Spending out of corpus is not application either (section 341(4))."),
                ("We spent more than our income. Can we carry the excess forward?", "No. Section 341(3)(b) does not "
                 "allow a set-off of an earlier year’s excess application."),
                ("Can we give our accumulated money to another trust?", "Money paid to another registered non-profit "
                 "organisation out of accumulated income is not application (section 342(2)), and is specified income "
                 "in the year paid (section 337, Table: Sl. No. 9)."),
                ("Can we change the purpose of an accumulation?", "Yes, by applying to the Assessing Officer in Form No. "
                 "110 (section 342(5), rule 186)."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, RULES, FA],
        verified=VERIFIED,
    )]
