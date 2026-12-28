"""NRI income tax for the whole year (round 72, English only). Enter your Indian income by head and the TDS already
cut; see the tax for the year at the rates for a non-resident (or RNOR), and the refund or the tax still to pay.
Script: static/t/nri-income-tax.js (TB.calc["nri-income-tax-calculator"]). Tests: tests/nri_income_tax.json.
CSS prefix: ni-. Slabs, special rates, surcharge and cess come from TB.tax.compute (static/tax.js) with resident=false:
no rebate and no use of the unused basic exemption against gains for a non-resident. The 30% house property deduction
is TB.tax.NR_TDS.hpStd (section 22(1)(a)).

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 156(1), Gazette page 186 (old 87A): "An assesse, being an individual resident in India, shall be entitled
    to a deduction"; 156(2) for section 202(1) (the new regime) also says "a resident individual assessee". So no
    rebate for a non-resident. An RNOR is resident, so gets it.
  - section 196(2), Gazette page 221 (old 111A): "In the case of an individual or a Hindu undivided family, being a
    resident", short-term gains are reduced by the unused basic exemption; section 198(3), Gazette page 222 (old 112A)
    and section 197 (old 112) say the same for long-term gains. A non-resident cannot use it.
  - section 6(13) (old 6(6)), not ordinarily resident Gazette page 26 (used only to name RNOR).
  - section 22(1)(a), Gazette page 47 (old 24(a)): "30% of the annual value".
Not sourced, so hedged on the page: tax treaties (not applied); the NRI special regime (sections 212 to 216) is left to
its own calculator; the old regime's higher exemption at 60 and 80 is for residents only (TB.tax already does this)."""
import config as C
from tools.nri_tax import R26

VERIFIED = "2026-12-27"
SLUG = "nri-income-tax-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 156, rebate for a resident individual (Gazette "
       "page 186); sections 196(2), 197 and 198(3), unused basic exemption against gains for residents only (pages 221 "
       "to 222); section 22(1)(a), house property (page 47)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette, 30 March 2026): First Schedule, Part I-B (rates for the tax year "
      "under the Income-tax Act, 2025)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 (notified 20 March 2026)", R26)

CSS = ".ni-n{margin:6px 0 0;padding-inline-start:20px}"


def tools(ui):
    fld, seg = ui.fld, ui.seg
    form = (
        ui.fs("You",
              seg("st", "Your status this tax year", [("nr", "Non-resident (NRI)"), ("rnor", "Resident but not ordinarily resident (RNOR)"),
                                                     ("res", "Resident")],
                  "Not sure? Check it on the residential status calculator first")
              + seg("reg", "Tax regime", [("new", "New (the default)"), ("old", "Old")])
              + fld("age", "Your age on 31 March", "Matters only for an RNOR in the old regime", "40"))
        + ui.fs("Income in India this tax year",
                fld("sal", "Salary for work done in India", "Before the standard deduction", "0")
                + fld("rent", "Rent received for a house in India", "The year's rent, before TDS")
                + fld("mtax", "Municipal tax you paid on that house")
                + fld("hint", "Interest on a loan for that house", "This year's interest")
                + fld("int", "Interest: NRO account, deposits, bonds", "NRE and FCNR interest is tax-free for an NRI: leave it out")
                + fld("div", "Dividends from Indian companies and mutual funds", "Taxed at 20% for a non-resident; at slab rates for an RNOR")
                + fld("oth", "Other income at slab rates", "Other short-term gains, anything else")
                + fld("stcg", "Short-term gains on listed shares and equity funds", "Taxed at a special rate")
                + fld("ltcgs", "Long-term gains on listed shares and equity funds", "A special rate above the yearly exempt amount")
                + fld("ltcgo", "Other long-term gains (property, unlisted shares, gold)", "Taxed at a special rate"))
        + ui.opt("Deductions and tax already paid",
                 fld("ded", "Deductions (old regime only)", "Life insurance, ELSS, health insurance and the like")
                 + fld("tds", "TDS already cut", "Total from Form 26AS or the AIS")
                 + fld("adv", "Advance tax or self-assessment tax paid"))
    )
    t = dict(
        slug=SLUG, group="nri", also=["money"], order=9, who=["nri"],
        name="NRI income tax calculator",
        title=f"NRI income tax calculator, FY {C.TAX_YEAR}: tax, TDS and refund",
        blurb="Your Indian income by head, the tax on it at the rates for a non-resident, and the refund or the tax still "
              "to pay after TDS.",
        desc=f"NRI income tax calculator for FY {C.TAX_YEAR}: salary, rent, NRO interest and gains taxed without the "
             "resident rebate, and your refund or balance after TDS.",
        keywords=["nri income tax calculator", "nri tax calculator", "tax for nri in india", "nri refund", "nro interest tax",
                  "nri tds refund", "rnor tax", "87a nri", "156 nri", "nri itr"],
        h1="NRI income tax calculator",
        lede="Enter the income you earned in India this tax year and the TDS already cut. See the tax at the rates for a "
             "non-resident, what being non-resident costs you, and whether you get a refund or still owe tax.",
        form=form, script="t/nri-income-tax.js", css=CSS, layout="stack",
        example={"st": "nr", "int": "500000", "tds": "156000"},
        empty="Enter your income in India to see the tax for the year.",
        out_title="Your tax for the year",
        assume=f"Tax year {C.TAX_YEAR}. Only income taxed in India: for an NRI, income earned or received in India. "
               "No tax treaty and no NRI special regime is applied. Losses are not carried forward.",
        small="Information, not advice. If you have foreign income, a treaty claim or a large gain, ask a chartered accountant.",
        sections=[
            ("What changes for a non-resident", ui.bullets([
                "No rebate: section 156 of the Income-tax Act, 2025 (old 87A) is for an individual resident in India. "
                "A non-resident pays tax above the basic exemption even where a resident with the same income would pay none.",
                "Gains at special rates can't use the unused basic exemption: sections 196 and 198 (old 111A and 112A) "
                "allow that only to a resident.",
                "The old regime's higher exemption at 60 and 80 is for residents; a non-resident gets the basic one at any age.",
                "Dividends are taxed at a flat 20% for a non-resident (section 207), whatever your slab. A tax treaty may cut that.",
                "An RNOR is resident, so gets the rebate and the exemption against gains; foreign income is still left out.",
            ])),
            ("TDS and the refund", ui.bullets([
                "Banks and buyers deduct TDS from a non-resident at the full rate in force, "
                "not your slab rate. Your real tax is often lower.",
                "File a return to claim the difference back. If your only income is interest or dividends with TDS "
                "cut, you may not need to file; check the break linked below.",
            ])),
            ("Questions", ui.faq([
                ("Is NRE interest taxed?", "No, while you live outside India under the foreign exchange law (FEMA). Leave it out. After you return for good it is taxed, even if you are still RNOR. NRO interest is always taxed."),
                ("Does the new regime apply to NRIs?", "Yes. It is the default for any individual; you can choose the old "
                 "regime in your return."),
                ("What about tax paid abroad?", "A non-resident is taxed in India only on Indian income, so foreign tax "
                 "usually doesn't come into it. A treaty may cut the Indian rate on interest or dividends: not applied here."),
            ])),
        ],
        related=["nri-no-return-if-only-investment-income", "nri-special-20-percent-regime", "dtaa-relief-and-foreign-tax-credit"],
        next=[("residential-status-calculator", "Check your residential status"),
              ("nri-special-regime-compare", "Investment income only? Compare the NRI special regime"),
              ("nri-treaty-paper-pack", "Payer wants treaty papers? Check what is missing", "en"),  # round-78 nri-treaty-paper-pack
              ("nri-need-i-file-on-investments", "Only interest, dividends or gains? See if you must file", "en"),  # round-77 nri-need-i-file-on-investments
              ("nri-share-fund-tax-calculator", "NRI tax on shares and mutual funds"),
              ("nri-exempt-securities-checker", "Sold bonds or GDRs abroad or in GIFT City? Check if exempt", "en")], # round-78 nri-exempt-securities-checker
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )
    return [t]
