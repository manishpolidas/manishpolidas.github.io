"""Does a senior pay advance tax? (round 75). English only. Script: static/t/senior-advance.js, with the shared advance
tax rules in static/t/itax-lib.js (TB.itax.noAdvance, plan, i234b, i234c). Tests: tests/senior_advance.json.

Read on 2026-12-27 in the Income-tax Act, 2025, Gazette of India, 21 August 2025:
  - section 403(3) (page 432): advance tax "shall not apply to an individual resident in India, who (a) does not have any
    income chargeable under the head "Profits and gains of business or profession"; and (b) is of the age of sixty years
    or more at any time during the tax year".
  - section 404 (page 432): payable where the tax "is ₹10000 or more"; section 405(1) (page 432): tax less TDS and TCS.
  - section 408 (page 434): the four instalments, and one by 15 March for section 58(2) Table Sl. No. 1 or 3.
  - section 266(1) (page 297): tax, interest and fee paid "before furnishing the return".
  - section 423 (page 443), 424 (page 445), 425 (pages 447 to 448): interest; 424 and 425 speak of an assessee "liable to
    pay advance tax under section 404".
  - section 26(2)(g) (business income includes a partner's interest and salary from the firm).
  The Finance Act, 2026 (egazette 271439), sections 94 and 95, changes only the tax-credit clause of 424 and 425.
Not confirmed, hedged on the page: a 60th birthday on 1 April 2027, counted as 60 on 31 March as build.py BORN_1_APRIL does; a business that made a loss or closed in the year."""

import config as C

SLUG = "senior-advance-tax-exemption-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 403(3), seniors who pay no advance tax, and sections 404 and 405 (Gazette page 432); "
       "section 408, instalments (page 434); section 266, self-assessment (page 297); sections 423 to 425, interest "
       "(pages 443 to 448)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, sections 94 and 95: change only the tax-credit clause of sections 424 and 425",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".sadv .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".sadv .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fs, seg, fld = ui.fs, ui.seg, ui.fld
    itr, biz = C.DEADLINES["itr"]["long"], C.DEADLINES["itrbiz"]["long"]
    form = ('<div class="sadv">'
            + fs("The senior",
                 fld("age", "Age on 31 March 2027", "60 at any time in the tax year is enough.", "68", p="age")
                 + seg("res", "Residence for tax", [("res", "Resident"), ("nr", "Non-resident")],
                       "For the tax year, not citizenship")
                 + seg("biz", "Any income from a business or profession?",
                       [("no", "No"), ("yes", "Yes"), ("pre", "Yes, on presumptive tax (section 58, old 44AD or 44ADA)")],
                       "Consulting fees, a shop, F&O trading, and interest or salary from a firm you are a partner in all count"))
            + fs("Tax for the year",
                 seg("how", "How will you give the tax?", [("tax", "I know the tax"), ("inc", "Work it out from income")])
                 + fld("tax", "Expected tax for the year", "With cess, before TDS. Used if you picked “I know the tax”", "60,000")
                 + fld("tds", "TDS and TCS expected for the year", "By the pension payer, banks and others", "10,000")
                 + fld("adv", "Advance tax already paid", "Leave blank if none", "0"))
            + ui.opt("Income, if you want the tax worked out",
                     fld("pen", "Pension from a former employer", "Before the standard deduction", "0")
                     + fld("oth", "Interest, rent, dividends and other income", "Rent after its 30% deduction", "0")
                     + fld("binc", "Profit from the business or profession", "Counted only if you said yes above", "0")
                     + fld("st", "Short-term gains on shares and equity funds", "", "0")
                     + fld("lt", "Long-term gains on shares and equity funds", "Before the yearly exemption", "0")
                     + fld("olt", "Other long-term gains", "Property, gold and the like, without indexation", "0")
                     + fld("ded", "Deductions you can claim", "Mostly old regime: 80C, 80D, 80TTB (now sections 123, 126 and 153)", "0")
                     + seg("reg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime"),
                     "Pension, interest, rent and gains")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="tax", also=["family"], order=13, who=["senior"],
        name="Senior advance tax exemption checker",
        blurb="Aged 60 or more with interest, rent or gains? See whether advance tax applies, why, and what to pay with the return.",
        keywords=["senior citizen advance tax", "advance tax exemption 60 years", "207(2)", "section 403(3)", "advance tax on fd interest",
                  "advance tax on pension", "self assessment tax senior citizen", "234b senior citizen", "advance tax capital gains senior"],
        h1="Does a senior citizen have to pay advance tax?",
        title=f"Advance tax for senior citizens: exemption check, FY {C.TAX_YEAR}",
        desc=f"Aged 60 or more with interest, rent or capital gains in FY {C.TAX_YEAR}? Check whether advance tax applies, why, "
             "and the balance to pay with the return.",
        lede="A resident aged 60 or more with no business or professional income pays no advance tax, however large the tax. "
             "Give the age, residence and expected tax to see whether that covers you and what is left to pay with the return.",
        form=form,
        scripts=["t/itax-lib.js"],
        script="t/senior-advance.js",
        css=CSS,
        layout="stack",
        example={"age": "68", "res": "res", "biz": "no", "how": "tax", "tax": "60000", "tds": "10000"},
        empty="Enter the age and the expected tax to see whether advance tax applies.",
        out_title="Does advance tax apply?",
        next=[("advance-tax-calculator", "Advance tax by date, if it applies"),
              ("capital-gain-advance-tax-catchup", "Made a capital gain this year? What to pay now", "en"),  # round-76 capital-gain-advance-tax-catchup
              ("senior-75-no-return-check", "75 or older? Check if you can skip the return", "en"),
              ("senior-citizen-tax-calculator", "Senior citizen tax in both regimes")],
        related=["no-advance-tax-for-seniors", "advance-tax"],
        assume=f"Information, not advice. Tax year {C.TAX_YEAR}. The interest shown for skipped instalments assumes no advance tax "
               f"at all, and full payment on the return’s due date: {itr}, or {biz} with a business and no audit.",
        sections=[
            ("The three questions", ui.table(["Question", "What the Act says", "Where"], [
                ["Age", "“sixty years or more at any time during the tax year”", "Section 403(3)(b), old 207(2)"],
                ["Residence", "“an individual resident in India”", "Section 403(3)"],
                ["Business income", "No income chargeable under “Profits and gains of business or profession”", "Section 403(3)(a)"],
            ]) + "<p>All three must be met. If one is not, the general rule applies: advance tax is due when the year’s tax, less TDS "
                 "and TCS, is ₹10,000 or more (sections 404 and 405).</p>"),
            ("What a covered senior does", ui.steps([
                ("Skip the instalments", "The June, September, December and March dates do not apply. The interest for short "
                 "instalments and for low advance tax (sections 425 and 424, old 234C and 234B) is for people liable to pay it."),
                ("Work out the balance", "Take the TDS and TCS in the Annual Information Statement off the year’s tax."),
                ("Pay before filing", "Pay the balance as self-assessment tax before giving the return (section 266). After the "
                 "return’s due date, interest for a late return runs on unpaid tax (section 423, old 234A)."),
            ])),
            ("A worked example", "<p>Kamala is 68, resident, and lives on a pension, fixed deposits and rent. Her tax for the year is ₹60,000 "
             "and ₹10,000 of TDS is deducted. The ₹50,000 left is well over ₹10,000, but section 403(3) covers her, so she pays "
             "it in one go before she files. If she also earned consulting fees, she would have had to pay in instalments; "
             "skipping them all and paying on the last day for a business return would cost ₹5,025 in interest.</p>"),
            ("Common mistakes", ui.bullets([
                "Treating a small consulting fee, F&O trading or a partner’s interest from a firm as “other income”. "
                "They are business income, and any of it ends the exemption.",
                "Using it for a parent who is non-resident for the year. Age alone is not enough.",
                "Thinking no advance tax means no tax. The balance is still due before the return is filed.",
                "Using it for a Hindu undivided family. The rule is for an individual.",
            ])),
            ("Questions", ui.faq([
                ("I turn 60 in March 2027. Am I covered for the whole year?", "Yes. The age test is met if you are 60 at any time in "
                 "the tax year, so none of its instalments apply. If your birthday is the day after the year ends, this site "
                 "counts you as 60 on its last day, so you are covered too. The Act’s "
                 "words do not spell that out; check with a chartered accountant."),
                ("I sold a house or shares. Does the exemption still hold?", "Capital gains are not business income, so yes, unless the "
                 "trading is itself a business."),
                ("My business made a loss, or closed during the year.", "The Act asks whether you have income under the business head and "
                 "does not deal with a loss in this rule. This page takes the cautious view: say yes if there was a business at any "
                 "time in the year, and ask a chartered accountant."),
                ("I paid advance tax though I did not have to. Is it lost?", "No. It counts towards the year’s tax, and any excess is "
                 "claimed as a refund in the return."),
                ("Is my data sent anywhere?", "No. The working runs in your browser; Start again clears what you typed."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
