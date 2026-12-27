"""Must an NRI with only investment income file a return? (round 77, English only). Income rows with TDS are tested
against the two no-return rules, then the usual filing test, and the refund that filing could bring is estimated.
Script: static/t/nri-need-file.js (TB.calc["nri-need-i-file-on-investments"]). Tests: tests/nri_need_file.json.
CSS prefix: nf-. Tax comes from TB.tax.compute and the basic exemption from TB.tax.slabsFor.

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025, local copy:
  - section 216, page 250: "It shall not be necessary for a non-resident Indian to furnish a return of his income under
    section 263(1), if (a) his total income during the tax year consisted only of investment income or income by way of
    long-term capital gains or both; and (b) the tax deductible at source under the provisions of Chapter XIX-B has been
    deducted from such income."
  - section 212, pages 248 to 249: foreign exchange asset, investment income, long-term capital gains, non-resident
    Indian ("a citizen of India; or a person of Indian origin"), specified asset. Section 214, page 249: 20% and 12.5%.
  - section 207(1), page 242, and 207(8), page 243: total income only of the kinds in the Table, and TDS deducted "at a
    rate not less than the rate specified in sub-sections (1) and (2)".
  - section 263(1)(a)(iii), (viii) and (x), pages 290 to 291.
Income-tax Rules, 2026, rule 163(1)(f): TDS and TCS "is ₹ 25000 or more" (₹ 50000 only for a resident of 60 or more).
Finance Act, 2026, section 60: new section 217(2), giving up sections 212 to 216 by declaring it in the return.
Hedged on the page: TDS at a treaty rate under section 216; a gain on which no TDS was due; income that mixes the two
rules; sections 209(4) (bonds and GDRs) and 211 (sportsmen) are left out; bank deposits as foreign-exchange assets."""
import config as C
from tools.nri_tax import R26

VERIFIED = "2026-12-27"
SLUG = "nri-need-i-file-on-investments"
DATA = {"inv": 0.20, "lt": 0.125, "d207": 0.20, "tdsLvl": 25000}
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 207(1) and (8) (Gazette pages 242 to 243); "
       "sections 212, 214 and 216 (pages 248 to 250); section 263(1), who must file (pages 290 to 291)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette, 30 March 2026): section 60, new section 217(2)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026: rule 163, other conditions for filing", R26)
CSS = ".nf-n{margin:6px 0 0;padding-inline-start:20px}.nf-n li{margin:0 0 6px}"

KINDS = [
    ("fdiv", "Dividends: Indian shares bought with foreign exchange"),
    ("fint", "Interest: company debentures or deposits, or central government securities, bought with foreign exchange"),
    ("fltl", "Long-term gain: listed shares bought with foreign exchange"),
    ("flto", "Long-term gain: other such assets bought with foreign exchange"),
    ("div", "Dividends: any other Indian shares"),
    ("muf", "Mutual fund income (not gains): units bought in foreign currency"),
    ("fcl", "Interest: money lent in foreign currency to an Indian business or the government"),
    ("int", "Interest: NRO account, other deposits and bonds"),
    ("stl", "Short-term gain: listed shares or equity funds"),
    ("ltl", "Long-term gain: equity funds, or listed shares bought with rupees"),
    ("lto", "Long-term gain: property, other funds, anything else"),
    ("oth", "Rent, salary, other short-term gains, anything else"),
]


def tools(ui):
    fld, seg = ui.fld, ui.seg
    form = (
        ui.fs("You",
              ui.sel("who", "Your status this tax year", [
                  ("nri", "Non-resident, and an Indian citizen or of Indian origin"),
                  ("for", "Non-resident, neither of these"), ("res", "Resident in India")])
              + seg("reg", "Tax regime", [("new", "New (the default)"), ("old", "Old")]))
        + ui.rep("i", "Your Indian income and the TDS on it",
                 ui.sel("kd_{i}", "Kind of income", KINDS)
                 + fld("am_{i}", "Amount for the year", "Before TDS. For a sale, the gain")
                 + fld("td_{i}", "TDS cut from it", "From Form 26AS or the AIS"),
                 label="Income", add="Add another kind of income", least=1, most=15,
                 note="Leave out tax-free interest on NRE and FCNR deposits. List everything else.")
        + ui.fs("Two more facts",
                ui.chk("trt", "TDS was at a lower tax treaty rate")
                + ui.chk("loss", "I have a loss this year to carry forward"))
    )
    t = dict(
        slug=SLUG, group="nri", also=["filing"], order=11, who=["nri", "inv"],
        name="NRI with only investments: need I file?",
        title="NRI with only interest, dividends or gains: file an ITR?",
        blurb="An NRI with only Indian interest, dividends and gains may not need to file. Check the rule against your "
              "income and TDS, and see if filing would bring a refund.",
        desc="NRI with only Indian interest, dividends or gains? See if the no-return rule covers you, and the TDS refund "
             "you could claim by filing.",
        keywords=["nri itr filing", "should nri file return", "nri no return", "115g", "115a(5)", "nri dividend tds refund",
                  "nro interest itr", "nri tds refund", "nri only capital gains itr", "section 216", "section 207(8)"],
        h1="NRI with only investments: need I file a return?",
        lede="List your Indian income and the TDS on it. See whether you can skip the return, which income stops you, and "
             "how much TDS you might get back by filing anyway.",
        form=form, script="t/nri-need-file.js", css=CSS, layout="stack", data=DATA,
        example={"who": "nri", "reg": "new", "kd_1": "fdiv", "am_1": "200000", "td_1": "41600",
                 "kd_2": "fint", "am_2": "150000", "td_2": "31200"},
        empty="Add each kind of Indian income and the TDS cut from it to see if you need to file.",
        out_title="File or not?",
        assume=f"Tax year {C.TAX_YEAR}, an individual. The refund is an estimate with no deductions and no treaty relief. Overseas bonds and depositary receipts (section 209(4)), which have a no-return rule of their own, are not covered.",
        sections=[
            ("When an NRI can skip the return", ui.steps([
                ("Only foreign-exchange assets", "Section 216 (old 115G): all your income is from Indian shares, public "
                 "company debentures or deposits, or central government securities bought with foreign exchange, or "
                 "long-term gains on them, and the TDS due was cut. For Indian citizens and people of Indian origin."),
                ("Only dividends and similar income", "Section 207(8) (old 115A(5)): all your income is dividends or the "
                 "other kinds in section 207(1), with TDS at no less than the rate given there. For any non-resident."),
                ("Otherwise, the usual test", "File if your income before deductions is above the basic exemption, or TDS "
                 "and TCS reach ₹25,000 (rule 163)."),
            ])),
            ("What often breaks the rule", ui.bullets([
                "NRO account interest. It is in neither list, however small. A bank deposit made with foreign exchange may "
                "qualify if the bank is an Indian company that is not private: ask the bank or an adviser.",
                "Any short-term gain, any rent, and gains on mutual fund units, which are not in the section 212 list.",
                "Dividends taxed at a treaty rate below 20%, where you rely on section 207(8).",
            ])),
            ("Why file when you need not", ui.bullets([
                "TDS is cut from the first rupee. Interest and gains may owe less tax than that.",
                "You can give up sections 212 to 216 for a year in the return, so that interest is taxed at slab rates.",
                "A loss carries forward only if you file by the due date.",
            ])),
            ("Questions", ui.faq([
                ("Does the no-return rule cancel the tax?", "No. It works because the TDS already covers it. You still owe "
                 "any tax that was not deducted."),
                ("Can I use a rebate or the unused basic exemption against gains?", "No. Both are for residents only."),
            ])),
        ],
        related=["nri-no-return-if-only-investment-income", "nri-special-20-percent-regime", "claim-a-tds-refund"],
        next=[("nri-treaty-paper-pack", "Payer wants treaty papers? Check what is missing", "en"),  # round-78 nri-treaty-paper-pack
              ("nri-income-tax-calculator", "All your Indian income: NRI tax for the year", "en"),
              ("nri-special-regime-compare", "Compare the NRI special regime", "en"),
              ("must-i-file-itr-checker", "Other reasons you may have to file")],
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )
    return [t]
