"""UPS retirement payout checker (round 75, English only): the whole Unified Pension Scheme retirement: the lump sum
amount from last pay and service, the corpus withdrawal against 60%, corpus money paid back, the pool corpus transfer,
and the monthly payout with its tax. pension-scheme-exit-tax-checker (tools/nps_exit.py) keeps the short UPS answer.
Script: static/t/ups-retirement.js. Tests: tests/ups_retirement.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 124(11) (pages 160 to 161): an amount "in respect of which a deduction has been allowed together with the
    amount accrued thereon, received by the assessee or his nominee ... on account of his superannuation or voluntary
    retirement or retirement under Fundamental Rules 56(j) (which is not treated as penalty ...)" is "deemed to be the
    income"; 124(12) (page 161): "deemed not to have received any amount ... if such amount is transferred to pool
    corpus from individual corpus"; 124(13)(a): both terms as in Notification F. No. FX-1/3/2024-PR, 24 January 2025.
  - Schedule II, Table Sl. No. 15 (page 502): the same three retirements, and "the said payment does not exceed 60% of
    the Individual corpus"; Sl. No. 16 (page 502): "lump sum amount" as per "clause (vi) of Para 2" of the notification.
  - Schedule II, Table Sl. No. 6 (page 500): the ordinary NPS closure rule, shown as the other reading for other exits.
Finance Act, 2026: no amendment of section 124 or of these serials found.
Lump sum formula (a tenth of basic pay and DA for each completed six months) and the cut in the payout in proportion to
the withdrawal: as on the unified-pension-scheme-lump-sums page (PFRDA draft regulations, January 2025); the
notification itself was not read. Hedged on the page: corpus money paid back above the benchmark corpus; money that
never got a deduction; exits other than the three named; minimum service."""

SLUG = "ups-retirement-payout-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 124(11) to (13), Unified "
       "Pension Scheme payments (Gazette pages 160 to 161); Schedule II, Table Sl. Nos. 15 and 16 (page 502) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    form = (
        fs("Your retirement",
           sel("how", "How you are leaving", [
               ("sup", "Superannuation"), ("vol", "Voluntary retirement"),
               ("fr", "Retired under Fundamental Rule 56(j), not as a penalty"),
               ("oth", "Resignation, removal or another exit")], pick="sup")
           + fld("emol", "Last monthly basic pay and DA", "For the lump sum amount", "1,00,000")
           + fld("yrs", "Qualifying service: years", "", "30")
           + fld("mon", "and extra months", "Only completed half-years count", "0"))
        + fs("Your corpus",
             fld("corp", "Individual corpus", "Your own UPS balance, not the pool corpus", "60,00,000")
             + fld("wd", "Withdrawn from it in cash", "0 if you leave it all behind the payout", "20,00,000"))
        + ui.opt("From your payment order",
                 fld("upsl", "Lump sum amount paid", "Blank: worked out from your pay and service", "")
                 + fld("back", "Extra corpus paid back to you", "If your corpus was above the scheme's benchmark")
                 + fld("nd", "Part of the corpus that never got a deduction", "With its growth, such as your own "
                       "contributions in new-regime years. Matters only if some money is taxed")
                 + fld("pay", "Monthly payout before any withdrawal", "The assured payout in your order", "50,000"))
        + ui.opt("The tax on it",
                 fld("ti", "Other taxable income this year", "Your last salary and the rest, after deductions", "10,00,000")
                 + fld("oi", "Other income in a full year after retirement", "To tax the monthly payout", "0")
                 + seg("rg", "Your regime", [("new", "New"), ("old", "Old")], p="regime")
                 + fld("age", "Your age", "Matters only in the old regime", "60", p="age")))
    return [dict(
        slug=SLUG,
        group="schemes", also=["salary"], order=59, who=["govt", "senior"],
        name="UPS retirement payout checker",
        title=f"UPS retirement payout checker: lump sum tax, FY {ui.TAX_YEAR}",
        blurb="Retiring under the Unified Pension Scheme: your lump sum from pay and service, how much corpus is "
              "tax-free, and what a withdrawal does to the monthly payout.",
        keywords=["unified pension scheme", "ups retirement", "ups lump sum calculator", "ups 60 percent withdrawal",
                  "individual corpus", "pool corpus", "central government pension", "assured payout tax", "ups vrs",
                  "section 124"],
        h1="UPS retirement payout checker",
        desc=f"UPS retirement payout checker, FY {ui.TAX_YEAR}: your lump sum from pay and service, the tax-free 60% "
             "of the corpus, and tax on the monthly payout.",
        lede="Central government staff retiring under the Unified Pension Scheme can get a lump sum, a corpus withdrawal "
             "and a monthly payout, each with its own tax rule. Enter your pay, service and corpus to see all three. "
             "Nothing leaves your browser.",
        form=form, script="t/ups-retirement.js", layout="stack",
        example={"how": "sup", "emol": "100000", "yrs": "30", "mon": "0", "corp": "6000000", "wd": "2000000",
                 "pay": "50000", "ti": "1000000", "rg": "new", "age": "60"},
        empty="Enter your last pay and service, or your individual corpus, to see what is tax-free.",
        out_title="Tax on your UPS retirement",
        related=["unified-pension-scheme-lump-sums", "gratuity", "leave-encashment"],
        next=[("nps-partial-withdrawal-tax-checker", "Took NPS money out before retiring? The 25% limit", "en"),
              ("pension-scheme-exit-tax-checker", "In NPS, not UPS? Tax on the exit or a nominee's claim", "en"),
              ("commuted-pension-calculator", "Commuted pension: the tax-free part", "en"),
              ("senior-citizen-tax-calculator", "Retired? Tax on your pension and interest")],
        assume=f"Information, not advice. Tax year {ui.TAX_YEAR}, a resident individual. The exemptions apply in both "
               "regimes. Tax includes surcharge and cess, from this site's rates. The payout is cut in proportion to the "
               "share of the corpus withdrawn; your pay office's figure is the one that counts.",
        sections=[
            ("The four kinds of money", ui.table(["Money", "Tax", "Rule"], [
                ["Lump sum amount", "Tax-free in full", "Schedule II, Sl. No. 16"],
                ["Cash from your individual corpus", "Tax-free up to 60% of the corpus; the rest is income",
                 "Schedule II, Sl. No. 15; section 124(11)"],
                ["Corpus moved to the pool corpus", "Not counted as received", "Section 124(12)"],
                ["Monthly payout and dearness relief", "Taxed each year as pension, after the standard deduction", "Salary income"],
            ])),
            ("How the lump sum is worked out", ui.bullets([
                "A tenth of your last monthly basic pay and dearness allowance, for each completed six months of "
                "qualifying service. 30 years is 60 half-years, so six months' pay.",
                "It comes on top of the monthly payout and does not reduce it.",
                "A part half-year is dropped: 30 years and 5 months still counts as 60.",
            ])),
            ("Check before you choose", ui.bullets([
                "A tax-free withdrawal is not free: the monthly payout falls for life in the same proportion.",
                "The corpus exemption names superannuation, voluntary retirement and retirement under Fundamental Rule "
                "56(j) that is not a penalty. Other exits are not named.",
                "The scheme sets the minimum service for a payout and when it starts after voluntary retirement. This "
                "page does not test either.",
                "Your own contributions get no deduction in the new regime. Keep your returns: section 124(11) speaks of "
                "money for which a deduction was allowed.",
            ])),
            ("Questions", ui.faq([
                ("Is the UPS lump sum taxed in the new regime?", "No. Both the lump sum amount and the corpus withdrawal "
                 "up to the limit are left out of income in either regime."),
                ("Can I withdraw more than 60% of my corpus?", "The scheme's published rules allow up to 60%. Extra "
                 "corpus above the benchmark may also be paid back; this page counts it with the withdrawal."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department, PFRDA or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
