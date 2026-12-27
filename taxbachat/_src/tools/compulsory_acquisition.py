"""Compulsory acquisition compensation calculator (round 70, English only): land or a building taken by the government
under a law. Enter the first award, any enhanced compensation and any interest, with the dates each was received; see
each amount by the tax year it is taxed in, what is exempt, the interest after its 50% deduction, the extra tax for
tax years 2025-26 and 2026-27, and the reinvestment clock. Script: static/t/compulsory-acq.js (TB.calc[SLUG]; gains
and tax through static/t/prop-lib.js). Tests: tests/compulsory_acquisition.json. CSS prefix: ca-.

Read on 2026-12-27 from the Gazette text of the Income-tax Act, 2025 (Gazette of India, 21 August 2025), local copy:
  - section 67(12), page 107 (old 45(5)): the gain on "the compensation awarded in the first instance" is income of
    "the tax year in which such compensation or part thereof ... was first received"; an enhancement "shall be deemed
    to be income ... of the tax year in which such amount is received"; an amount received under an interim order is
    income "of the tax year in which the final order of such court, tribunal or other authority is made"; a later
    reduction recomputes the gain.
  - section 67(13)(a), page 107: for the enhanced amount "the cost of acquisition and the cost of improvement shall be
    taken as nil"; (b) a person who receives it after the transferor's death is taxed on it.
  - section 72(1), page 117 (old 48): gain = full value less transfer expenses, cost and improvements; 72(2) the
    indexed costs for section 197(3).
  - section 197(1) and (3), pages 221 to 222 (old 112): 12.5%; a resident individual or HUF with land or a building
    acquired before 23 July 2024 has the tax over 20% on the indexed gain ignored (so pays the lower).
  - section 92(2)(i), page 138 (old 56(2)(viii)): "interest received on compensation or on enhanced compensation" is
    income from other sources; section 93(1)(f), page 142 (old 57(iv)): "an amount equal to 50% of such income and no
    other deduction"; section 278(1), page 315 (old 145B(1)): taxed in "the tax year in which it is received".
    (Finance Act, 2026 section 44 amended section 93(1)(a) and 93(2) only; clause (f) is unchanged.)
  - Schedule III, Table Sl. No. 18, pages 507 to 508 (old 10(37), with section 11): an individual or HUF's capital
    gain on urban agricultural land (section 2(22)(iii)) used for farming by them or a parent for the two years before,
    transferred by compulsory acquisition, compensation received on or after 1 April 2004, is exempt.
  - section 89, page 134 (old 54H): with compensation not received on the date of transfer, the periods in sections 82
    to 86 run from the date of receipt; section 85(1), page 129: 54EC bonds "within six months after the date of such
    transfer".
Finance Act, 2026 section 123 (Gazette of India, 30 March 2026): Schedule III serial 38C, "Any income in respect of any
award or agreement made on account of compulsory acquisition of any land", individual or HUF, award or agreement
under the 2013 land acquisition law, "except under section 46". The page applies it to tax year 2026-27 only and says
the date it applies from, and whether it covers interest, are not confirmed here.
Not sourced, so hedged on the page: whether legal costs of the court case come off the enhanced amount; whether
interest for delay paid under the land acquisition law is part of the compensation; tax for years before 2025-26."""
import config as C

VERIFIED = "2026-12-27"
SLUG = "compulsory-acquisition-compensation-calculator"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 67(12) and (13), the year compensation and "
       "enhanced compensation are taxed and the nil cost (Gazette page 107); section 72, the gain (page 117); section "
       "197, 12.5% or 20% with indexation (pages 221 to 222); section 92(2)(i), section 93(1)(f) and section 278(1), "
       "interest on compensation (pages 138, 142 and 315); Schedule III, Sl. No. 18, urban farmland (pages 507 to "
       "508); section 89 and section 85(1), the reinvestment clock (pages 134 and 129)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 123: Schedule III serial 38C, income from an award or agreement under the 2013 land "
      "acquisition law (Gazette of India, 30 March 2026)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".ca-l{margin:6px 0 0;padding-inline-start:20px}.ca-l li{margin:.35em 0}"


def tools(ui):
    from tools.property import _person
    fld, seg, date = ui.fld, ui.seg, ui.date
    form = (
        ui.fs("The land or building",
              seg("farm", "What was taken", [("no", "Land or a building"), ("urban", "Urban farmland, farmed 2 years"),
                                             ("rural", "Rural farmland")],
                  "Urban farmland: farmed by you, your parents or your HUF for the 2 years before. Rural farmland is "
                  "not a capital asset at all")
              + seg("law", "Acquired under", [("other", "Another law"), ("2013", "The 2013 land acquisition law")],
                    "The 2013 law is the Right to Fair Compensation Act. Its section 46 (private purchases) does not count")
              + date("pdate", "Date you bought it", "Inherited: the date the previous owner bought it")
              + fld("pcost", "What you paid", "With stamp duty and registration. Inherited: the previous owner’s cost",
                    "12,00,000")
              + fld("imp", "Improvements", "Buildings, wells, levelling you paid for. Blank if none")
              + date("impd", "Date of the improvements", "Needed only for indexation"))
        + ui.fs("The acquisition and the first award",
                date("tdate", "Date of transfer", "When the land vested in the government or it took possession")
                + fld("award", "Compensation in the first award", "The whole award, even if paid in parts", "60,00,000")
                + date("arec", "Date you first received any of it", "The gain on the whole award is taxed in this year")
                + fld("tcost", "Costs of the transfer", "Fees you paid on the transfer itself. Blank if none"))
        + ui.rep("enh", "Enhanced compensation",
                 fld("enha_{i}", "Extra amount received", "The increase a court, tribunal or authority ordered")
                 + date("enhd_{i}", "Date received")
                 + date("enhf_{i}", "Date of the final order", "Only if this was paid under an interim order"),
                 label="Increase", add="Add another increase", least=1, most=8,
                 note="Each increase is taxed in the year you receive it, with a cost of nil.")
        + ui.rep("int", "Interest on the compensation",
                 fld("inta_{i}", "Interest received", "Interest for late payment of the award or of an increase")
                 + date("intd_{i}", "Date received"),
                 label="Interest", add="Add more interest", least=1, most=8,
                 note="Taxed in the year you receive it, however many years it covers, with half of it deducted.")
        + _person(ui, note="Used for the extra tax in tax years 2025-26 and 2026-27. Your other income is taken as the "
                           "same in each year.")
    )
    t = dict(
        slug=SLUG, group="invest", also=["money"], order=39,
        name="Compulsory acquisition compensation calculator",
        title="Compulsory acquisition compensation: tax year by year",
        blurb="Land or a house taken by the government? See the gain on the award, the enhanced compensation and the "
              "interest, by the year each is taxed.",
        keywords=["compulsory acquisition", "land acquisition compensation tax", "enhanced compensation",
                  "interest on compensation", "45(5)", "section 67(12)", "54H", "10(37)", "land acquired by government",
                  "highway land compensation", "award under land acquisition act", "zameen adhigrahan muavza"],
        h1="Compulsory acquisition compensation calculator",
        lede="When the government takes land or a building under a law, the gain on the first award is taxed in the "
             "year you first receive any of it, each later increase in the year you receive it, and interest in the "
             "year it arrives. Enter the award, the increases and the interest with their dates. See what is taxed "
             "in which tax year, what is exempt, the interest after its 50% deduction and when your time to reinvest "
             "runs out.",
        desc=f"FY {C.TAX_YEAR}: land taken by the government? See the gain on the award, enhanced compensation and "
             "interest by tax year, what is exempt and the tax.",
        form=form, script="t/compulsory-acq.js", scripts=["t/cii.js", "t/prop-lib.js"], css=CSS,
        who=["farmer", "home", "inv"],
        example={"farm": "no", "law": "other", "pdate": "2012-05-10", "pcost": "1200000", "tdate": "2025-11-15",
                 "award": "6000000", "arec": "2026-05-20", "enha_1": "1500000", "enhd_1": "2026-12-01",
                 "inta_1": "400000", "intd_1": "2026-12-01", "salary": "1200000", "res": "res", "regime": "new"},
        empty="Enter the purchase, the transfer date and the award to see the gain by tax year.",
        out_title="Your compensation, year by year",
        assume="Land or a building held as a capital asset by a resident or non-resident individual or HUF and taken "
               "by compulsory acquisition under a law. The gain on the first award is worked out with what you paid "
               "and your improvements; each increase has a cost of nil. Long-term means held more than 24 months up to "
               "the date of transfer. Tax is the extra tax the items of one tax year add to your other income, for "
               "2025-26 (transfers from 23 July 2024) and 2026-27 only. No reinvestment exemption is applied.",
        small="Information, not advice. For a large award, a case still in court or an award that is later cut, talk "
              "to a chartered accountant.",
        sections=[
            ("The rules", ui.bullets([
                "The first award: the gain is income of the tax year in which you first receive the compensation or "
                "any part of it (section 67(12)(a) of the Income-tax Act, 2025). Its cost is what you paid, as on any "
                "sale (section 72).",
                "Enhanced compensation: each increase is income of the year you receive it, with a cost of nil "
                "(section 67(12)(b) and (13)). Paid under an interim order, it is income of the year of the final order.",
                "A later cut by a court: the gain already taxed is worked out again on the lower figure (section "
                "67(12)(d)).",
                "Interest on the compensation or on an increase: income from other sources of the year you receive "
                "it, with 50% of it deducted and nothing else (sections 92(2)(i), 93(1)(f) and 278(1)).",
                "Urban farmland that you, a parent or your HUF farmed for the 2 years before: the gain is exempt "
                "(section 11 with Schedule III, Sl. No. 18, the old 10(37)). Rural farmland is not a capital asset.",
                "Paid late: the time to buy a house, farmland or 54EC bonds (now section 85) runs from the day you "
                "receive the compensation, not the date of transfer (section 89, the old 54H).",
            ])),
            ("A worked example", "<p>Land bought in May 2012 for ₹12 lakh is acquired on 15 November 2025 and the award "
             "of ₹60 lakh arrives on 20 May 2026. The gain on the whole award is income of 2026-27. A court adds "
             "₹15 lakh, paid on 1 December 2026: also 2026-27, all of it a gain since its cost is nil. Interest of "
             "₹4 lakh paid with it is other income of 2026-27; ₹2 lakh of it is taxed.</p>"),
            ("Questions", ui.faq([
                ("The award under the 2013 land acquisition law: is it tax-free?",
                 "The Finance Act, 2026 added serial 38C to Schedule III: income from an award or agreement under that "
                 "law, other than under its section 46, is exempt for an individual or HUF. This page applies it to "
                 "tax year 2026-27. Whether it also covers the interest is not settled here, so the interest is "
                 "shown as taxed."),
                ("Can I deduct the lawyer’s fees for the enhancement case?",
                 "The Act says the cost of the enhanced amount is nil and says nothing on the legal costs. This page "
                 "does not deduct them; ask a chartered accountant before you claim them."),
                ("The award calls part of the payment interest. Is that compensation or interest?",
                 "Courts have treated some interest paid under land acquisition laws as part of the compensation. "
                 "This page taxes every amount you enter as interest in the interest boxes; if your award is split, "
                 "check how before you file."),
                ("Is my data sent anywhere?", "No. What you type stays in your browser; nothing is uploaded."),
            ])),
        ],
        related=["compulsory-acquisition-of-farmland", "interest-on-enhanced-compensation",
                 "reinvest-after-compulsory-acquisition"],
        next=[("reinvestment-deadline-tracker", "Track the dates to reinvest the gain"),
              ("capital-gains-exemption-calculator", "Work out what a house or bonds could save"),
              ("farmland-sale-checker", "Is the farmland a capital asset at all?")],
        sources=[ACT, FA], verified=VERIFIED,
    )
    return [t]
