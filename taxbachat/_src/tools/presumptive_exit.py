"""Leaving presumptive tax: the five-year rule in section 58(7) and (8) of the Income-tax Act, 2025 (the old 44AD(4)
and (5)). Script: static/t/biz-exit.js, with t/audit-rule.js (TB.auditRule, shared with the tax audit checker) and
t/biz-common.js (the basic exemption). See _src/TOOLS.md."""

VERIFIED = "2026-12-25"

ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 58(2), Table Sl. No. 1, the 6% and 8% scheme "
     "and its turnover limits (p. 89); section 58(3), declaring less (p. 90); section 58(7) and (8), the five-year bar, "
     "books and audit (p. 91); section 58(11)(a), the eligible assessee (p. 91); section 536(2)(b), rights and "
     "obligations under the 1961 Act kept (p. 491)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 40, which omits section 58(11)(a)(i) from "
     "1 April 2026; no change to section 58(7) or (8)", FA_URL),
    ("Income Tax Department e-filing portal: business and profession, returns and forms (ITR-4 and presumptive "
     "income)", "https://www.incometax.gov.in/iec/foportal/help/individual-business-profession"),
]

Q7 = ("“Where an eligible assessee declares profit for any tax year as per the provisions of sub-section (2) (Table: "
      "Sl. No. 1) and he declares profit for any of the five tax years succeeding such tax year in contravention of the "
      "provisions of sub-section (1), then he shall not be eligible to claim the benefit of the provisions of this "
      "section for five tax years subsequent to the tax year in which the profit has not been declared as per the "
      "provisions of the said sub-section.”")
Q8 = ("“… where provisions of sub-section (7) are applicable to an eligible assessee and his total income exceeds the "
      "maximum amount which is not chargeable to income-tax, he shall be required to keep and maintain such books of "
      "account and other documents as required under section 62 and get them audited and furnish a report of such "
      "audit as required under section 63.”")


def tools(ui):
    fld, seg, sel, chk, fs, opt, tool = ui.fld, ui.seg, ui.sel, ui.chk, ui.fs, ui.opt, ui.tool
    years = [(2021, "2021-22"), (2022, "2022-23"), (2023, "2023-24"), (2024, "2024-25"), (2025, "2025-26")]
    form = (
        fs("The years before",
           "".join(chk(f"u{y}", f"Declared 6% or 8% in {t}", "Presumptive profit under section 44AD" if y == 2025 else "")
                   for y, t in years)
           + sel("left", "Did you already come off the scheme?", [("0", "No, or before 2021-22")]
                 + [(str(y), f"Yes, I declared less in {t}") for y, t in years],
                 "A year you declared less than 6% or 8% after using the scheme in the five years before it"))
        + fs("This year, 2026-27",
             fld("turn", "Turnover for 2026-27", "Sales for the year", "1,20,00,000")
             + fld("cash", "Of this, received in cash", "Cash, and cheques or drafts that aren’t account payee", "0")
             + fld("profit", "Profit you plan to declare", "From your books. A loss is a negative number", "4,00,000",
                   neg=True)
             + fld("ti", "Your total income", "All your income after deductions, this profit included. Left blank, "
                   "the profit is used", "6,00,000"))
        + opt("Your regime and age",
              seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime")
              + fld("age", "Your age on 31 March 2027", "Over 60 or 80 raises the old regime’s exemption", "30", p="age"))
    )
    return [dict(
        slug="presumptive-exit-five-year-check",
        group="business",
        order=32,
        name="Leaving presumptive tax: five-year check",
        blurb="Declaring less than 6% or 8% this year? See whether it bars you from presumptive tax, for which years, "
              "and whether books and an audit follow.",
        keywords=["44ad(4)", "44ad(5)", "section 58(7)", "58(8)", "opt out of presumptive", "five year", "lock-in",
                  "below 8%", "below 6%", "presumptive exit"],
        who=["biz"],
        h1="Leaving presumptive tax: the five-year check",
        lede="If you used presumptive tax in any of the last five years and declare less than 6% or 8% this year, the "
             "Income-tax Act, 2025 shuts you out of it for five years and may ask for books and a tax audit. See where "
             "you stand before you file.",
        form=form,
        script="t/biz-exit.js",
        scripts=("t/biz-common.js", "t/audit-rule.js"),
        example={"u2024": True, "u2025": True, "turn": "12000000", "cash": "0", "profit": "400000", "ti": "600000"},
        related=["presumptive-tax-for-small-business"],
        next=[("tax-audit-checker", "Do you need a tax audit?"), ("presumptive-tax-calculator", "Presumptive tax calculator")],
        assume="Assumes a resident individual, HUF or firm (not an LLP) in a business on the 6% or 8% scheme, not a "
               "profession or goods vehicles, with no commission, brokerage or agency income.",
        sections=[
            ("The rule", "<p>Section 58(7) of the Income-tax Act, 2025 (the old 44AD(4)), Gazette page 91:</p>"
             f"<blockquote>{Q7}</blockquote><p>Section 58(8):</p><blockquote>{Q8}</blockquote>" + ui.bullets([
                 "<b>What starts the count.</b> A year in which you declared the presumptive profit, at least 6% of "
                 "receipts by bank or UPI and 8% of cash.",
                 "<b>What ends it.</b> Declaring less in any of the five tax years after that. The text says “in "
                 "contravention of the provisions of sub-section (1)”; the profit itself is set in sub-section (2), and "
                 "the rule is read as declaring less than that profit.",
                 "<b>The bar.</b> You can’t use the scheme for the five tax years after the year you declared less. "
                 "Declare less in 2026-27 and the bar runs for 2027-28 to 2031-32.",
                 "<b>Books and audit.</b> If the bar applies and your total income is above the basic exemption, you "
                 "keep books (section 62) and get a tax audit (section 63). The 1961 Act’s 44AD(5) was read as applying "
                 "in each barred year with income above the exemption; section 58(8) is worded the same way.",
                 "<b>Finance Act, 2026.</b> Its section 40 changed only who counts as an eligible assessee (it removed "
                 "the condition about section 144); sections 58(7) and (8) are as enacted.",
             ])),
            ("Do years under section 44AD count?", "<p>Every year before 2026-27 was under section 44AD of the 1961 "
             "Act, not section 58. The Act has no transition rule for presumptive tax, and it is read two ways:</p>"
             + ui.bullets([
                 "<b>They count.</b> Section 536(2)(b) keeps any “right, privilege, obligation or liability” that arose "
                 "under the 1961 Act, and section 58 carries 44AD over almost word for word. On this reading a year of "
                 "6% or 8% in 2021-22 to 2025-26 starts the count, and a bar that began under 44AD(4) runs its course.",
                 "<b>They don’t.</b> Section 58(7) speaks of profit declared “as per the provisions of sub-section (2)”, "
                 "which began on 1 April 2026. Read literally, the first year that can start the count is 2026-27, so "
                 "no one could be barred before 2027-28.",
             ]) + "<p>There is no CBDT circular on this yet. This page plans for the first reading, which is the "
             "cautious one, and says so where it matters. Either way, section 58(3) asks anyone in the scheme who "
             f"declares less, with income above the exemption, to keep books and get an audit: see the "
             f"{tool('tax-audit-checker', 'tax audit checker')}.</p>"),
            ("A worked example", "<p>Meena runs a shop. She declared 6% in 2024-25 and 2025-26. In 2026-27 her turnover "
             "is ₹1.2 crore, all by bank or UPI, so her presumptive profit is ₹7,20,000. Her books show ₹4,00,000 and "
             "her total income is ₹6,00,000.</p>" + ui.bullets([
                 "Declaring ₹4,00,000 is less than ₹7,20,000, after using the scheme within five years: she is out of "
                 "it for 2027-28 to 2031-32.",
                 "Her total income is above the basic exemption, so she keeps books and gets a tax audit for 2026-27, "
                 "even though her turnover is under the ₹10 crore audit limit.",
                 "If she declared ₹7,20,000 instead, she would stay in the scheme with no books and no audit, and "
                 "2026-27 would start a new five-year count.",
             ])),
            ("Questions", ui.faq([
                ("Can I come back after five years?", "Yes. Once the five tax years after the year you declared less "
                 "are over, you can use the scheme again if you still qualify."),
                ("Does a year above the turnover limit count as leaving?", "It is usually read not to: the bar is for "
                 "someone who could use the scheme and declares less. The Act doesn’t say so in terms, so ask a CA if "
                 "you expect to fall back within the limit."),
                ("Does it apply to doctors, lawyers or truck owners?", "No. Sections 58(7) and (8) are about the 6% or "
                 "8% business scheme (Table Sl. No. 1). The 50% scheme for professions and the vehicle scheme have no "
                 "five-year bar, though declaring less there still brings books and an audit (section 58(3))."),
                ("What if my income is below the basic exemption?", "The bar still applies, since it doesn’t depend on "
                 "income. Books and an audit under section 58(8) don’t, unless your turnover crosses section 63’s "
                 "limits or section 62 asks for books on its own."),
            ])),
        ],
        sources=SOURCES,
        verified=VERIFIED,
    )]
