"""TDS credit in the right year (round 80, English only). The TDS shows in one tax year and the income is taxed in another, or belongs to
more than one owner: which year's return takes how much credit, and in whose hands. No tax is worked out here.
Script: static/t/tds-year-split.js. Tests: tests/tds_year_split.json. The declaration itself is made by tools/tds_other_name.py.

Read on 27 December 2026.
Income-tax Rules, 2026, rule 203 (as first notified): (5) the credit "shall be given for tax year for which the income is assessable to
tax"; (6)(i) where the income "is assessable over a number of years, credit for tax deducted at source shall be allowed across those years
in the same proportion"; (2) where the deductee declares that the income is assessable in another person's hands, the credit goes to that
person; (7) "Irrespective of anything contained in sub-rules (1) to (6)", for section 393(3) [Table: Sl. No. 5] (cash withdrawal) and
section 394(1) [Table: Sl. Nos. 6, 7 and 8] (vehicle and notified goods, LRS remittance, tour package) the credit is for the year of
deduction or collection; (8) credit is given on the deductor's information and the claim in the return. Rule 178: Form No. 102. Rule
164(3)(h) and (l): no ITR-1 where income taxed in your hands had TDS in another person's, or for cash withdrawal TDS.
Income-tax Act, 2025, Gazette text (egazette 265620): section 276(1) (page 314), "either cash or mercantile system of accounting regularly
employed" for business and other sources; section 15(1) (page 37), salary due "whether paid or not", or paid before it is due; section
288(1) Table Sl. No. 11 (page 328): income in a return "for any tax year", tax on it deducted "in a subsequent tax year", and an
application "within two years from the end of the tax year in which such tax was deducted at source".
No amendment of sections 276 (2025 Act) or 288 Sl. No. 11 found in the Finance Act, 2026.
Not sourced, hedged on the page: the carried-forward and brought-forward TDS columns of the return form for 2026-27; the matching rule and
form for a year before 2026-27 (1961 Act); how processing treats a claim that does not match Form 26AS."""
from tools.nri_tax import R26

VERIFIED = "2026-12-27"
SLUG = "tds-credit-year-mismatch-helper"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 276(1), cash or mercantile accounts (Gazette page 314); section "
       "15(1), when salary is taxed (page 37); section 288(1) Table Sl. No. 11, tax deducted in a later year (page 328)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026, as first notified: rule 203, the year and the person for TDS credit; rule 178, Form 102; rule 164(3), "
         "who cannot use ITR-1", R26)


def tools(ui):
    fld, sel, seg, tool = ui.fld, ui.sel, ui.seg, ui.tool
    form = (
        ui.fs("The tax that was cut",
              sel("kind", "What was it", [("inc", "TDS on income: fees, interest, rent, salary, a sale"), ("cash", "TDS on a large cash withdrawal"),
                                          ("tcs", "TCS on a car, a foreign remittance or a tour package")], pick="inc")
              + fld("tds", "Tax cut", "From Form 26AS, the AIS or the certificate", "20,000")
              + ui.date("dd", "Date it was cut", "Form 26AS shows it in the tax year of this date"))
        + ui.fs("How you count this income",
                sel("basis", "Income is taxed", [("acc", "When it is earned or due (mercantile accounts)"), ("cash", "When the money comes in (cash accounts)"),
                                                 ("sal", "Salary: when due or paid, whichever is first"), ("sale", "Sale of an asset: on the date of transfer")], pick="acc"))
        + ui.rep("i", "The income this TDS was cut on",
                 fld("ia_{i}", "Income, before TDS", "One row for each part taxed on a different date", "2,00,000")
                 + ui.date("ie_{i}", "Date earned, due or transferred", "For interest or a long project, the end of the period")
                 + ui.date("ir_{i}", "Date the money came in", "Blank if it has not come in yet"),
                 label="Part", add="Add another part", least=1, most=20,
                 note="Split income that spans two years into one part for each year.")
        + ui.fs("Whose income it is",
                fld("myshare", "Your share of the income, %", "100 if it is all yours. For joint owners, the share that is taxed in your hands", "100", dec=True)
                + sel("others", "How many others share the rest equally?", [(str(n), str(n)) for n in range(1, 7)], pick="1")
                + seg("decl", "Has the deductor been told about the split?", [("no", "No"), ("yes", "Yes, in writing")])))
    return [dict(
        slug=SLUG, group="filing", also=["money", "business"], order=49, who=["biz", "salaried", "landlord"],
        name="TDS credit year mismatch helper",
        title=f"TDS in one year, income in another? FY {ui.TAX_YEAR}",
        desc=f"TDS shows in a different year from the income? See which year’s return takes the credit, and each owner’s share, for FY {ui.TAX_YEAR}.",
        blurb="TDS shows in one year but the income is taxed in another? Split the credit by year and by owner, with a note for your return.",
        keywords=["tds in different year", "tds credit next year", "tds carried forward", "unclaimed tds brought forward", "26as year mismatch", "rule 203",
                  "rule 37ba", "form 102", "form 71", "tds on advance", "tds on accrual", "tds deducted in march income in april", "joint owners tds credit"],
        h1="TDS in one year, income in another: when do I claim it?",
        lede="You claim TDS in the year the income is taxed, not always the year it was cut. Enter the TDS, the income dates and any "
             "co-owners. You see the credit for each year and person, and a note to keep with your return. Nothing leaves your browser.",
        form=form, script="t/tds-year-split.js", scripts=["t/cii.js", "t/prop-lib.js"], layout="stack",
        css=".ty-n{margin:6px 0 0;padding-inline-start:20px}.ty-n li{margin:4px 0}",
        example={"kind": "inc", "tds": "30000", "dd": "2027-03-20", "basis": "acc", "ia_1": "100000", "ie_1": "2027-03-15", "ir_1": "2027-03-20",
                 "ia_2": "200000", "ie_2": "2027-06-30", "ir_2": "2027-03-20", "myshare": "100"},
        empty="Enter the tax that was cut, its date and the income.",
        out_title="Where the credit goes",
        assume="The TDS is taken as paid to the Government and shown in Form 26AS. It is spread in proportion to the income. This page does not decide "
               "who owns the income or which accounting method you may use. Information, not advice.",
        next=[("tds-credit-in-other-name-helper", "Write the declaration that moves credit to a co-owner", "en"),
              ("missing-tds-chaser", "TDS not in Form 26AS at all? Chase it", "en"),
              ("tax-year-of-this-money", "Not sure which year the money belongs to?", "en"),
              ("tds-reconciliation", "Match all your TDS with Form 26AS"),
              ("return-routes-2026-27", "Need to correct a return already filed?")],
        sections=[
            ("Which year takes the credit", ui.table(["Your case", "Claim the credit in"], [
                ["Client cut TDS on an advance in March, you earn it in June, mercantile accounts", "The later year, with the income"],
                ["Same advance, cash accounts", "The year the advance came in"],
                ["Bill booked in March, client cut TDS when paying in May, mercantile accounts", "The earlier year, with the income"],
                ["One payment for work across two years", "Both years, in proportion to the income"],
                ["TDS on cash withdrawal, or TCS on a car, remittance or tour", "The year it was cut, always"]])
             + "<p>This comes from rule 203(5) to (7) of the Income-tax Rules, 2026.</p>"),
            ("When the TDS came later than the income", "<p>Your return for the earlier year may be done before the TDS appears. Section 288(1) lets you "
             "apply for the credit to be added to that year. The application is in Form 102 (rule 178), within two years from the end of the tax year in "
             "which the tax was cut. The credit is then not allowed in any other year. If the TDS shows before you file or can revise the return, claim it there instead.</p>"),
            ("Joint owners", "<p>Each owner claims credit for their own share of the income. But credit follows what the deductor reports. If all the TDS is on one "
             "PAN, that person should give the deductor a declaration so that it reports each share correctly. The "
             + tool("tds-credit-in-other-name-helper", "TDS credit in another name helper") + " writes it.</p>"),
            ("Questions", ui.faq([
                ("Can I just claim it in the year shown in Form 26AS?", "Only the part that belongs to income taxed that year. Claiming the rest early can lead to "
                 "a mismatch, because the income is not in that return."),
                ("Should I move the income to match the TDS?", "No. The income follows your accounting method, used the same way each year. The credit follows the income."),
                ("Where do I show TDS that I am not claiming yet?", "Recent return forms have a TDS schedule with columns for credit brought forward and carried "
                 "forward. Check the form for your year, as the layout can change."),
            ])),
        ],
        sources=[ACT, RULES], verified=VERIFIED)]
