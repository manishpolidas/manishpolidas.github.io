"""Stamp duty value dispute helper: a seller whose price is below the stamp duty value (circle rate). Which value counts
(registration or agreement date, the 110% margin), whether the Valuation Officer route looks open, and the seller's capital
gains tax at each figure the officer might reach. English only. The property deal value gap checker tests both sides of
the deal and stops at the sale value; this page adds the seller's own valuation, the conditions and the tax at stake.
Script: static/t/stamp-dispute.js. No gain or tax sums of its own: it calls prop-sale.js once for each value. The margin is
property_gap.GAP_RULES.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025): section 78(1) to (3), pages 125 to 126; section
269(3) to (9), pages 302 to 303; section 92(4), page 140. The Finance Act, 2026 has no amendment of sections 78 or 269.
Not settled by the text, hedged on the page: an officer's figure below the price, or within the margin above it; an
agreement-date value higher than the registration-date one; how a claim is made in the return; section 78(2) applies
section 269(3) to (8) only, so not the six-month limit in 269(9)."""
from tools.property import S_FA, _person
from tools.property_gap import GAP_RULES

VERIFIED = "2026-12-27"
SLUG = "stamp-value-dispute-helper"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 78, the stamp duty value as the sale price and the "
       "reference to a Valuation Officer (old 50C, Gazette pages 125 to 126); section 269, how the officer values (old 142A, "
       "Gazette pages 302 to 303)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, seg, date = ui.fld, ui.seg, ui.date
    tool, faq, bullets, steps, table = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table
    lim = 100 + GAP_RULES["margin_pct"]

    form = (
        ui.fs("The sale",
              fld("price", "Sale price", "What the deed says you got", "80,00,000")
              + date("sdate", "Date of registration", "Of the sale deed")
              + fld("sdvreg", "Stamp duty value on that date", "The circle or ready reckoner value the registrar used", "96,00,000")
              + fld("own", "Market value by your own valuation", "On the date of the sale, ideally from a registered valuer. Blank if you have none yet", "84,00,000")
              + seg("disp", "Has the stamp duty value been disputed elsewhere?", [("no", "No"), ("yes", "Yes")],
                    "In an appeal or revision, or before another authority or a court"))
        + ui.opt("An agreement was signed earlier",
                 date("adate", "Date of the agreement", "The one that fixed the price")
                 + fld("sdvagr", "Stamp duty value on the agreement date", "The circle rate value on that day")
                 + seg("pay", "Paid by that date", [("none", "Nothing, or cash only"), ("bank", "Some, through a bank")],
                       "Account-payee cheque or draft, or an electronic bank transfer. Part of the price is enough"),
                 "Optional")
        + ui.fs("What the property cost you",
                date("pdate", "Date you bought it", "Inherited or gifted: when the previous owner bought it")
                + fld("pcost", "What you paid", "With stamp duty, registration and brokerage. Inherited or gifted: the previous owner’s cost", "45,00,000")
                + fld("tcost", "Costs of selling", "Brokerage and legal fees")
                + ui.opt("Bought before 1 April 2001",
                         fld("fmv01", "Fair market value on 1 April 2001", "It can replace what you paid if higher")
                         + fld("stamp01", "Stamp duty value on 1 April 2001", "The 2001 value can’t be more than this"),
                         "Optional"),
                note="Needed for the tax at stake. Leave blank to see only which value counts.")
        + ui.rep("imp", "Improvements",
                 date("impd_{i}", "Date", "When you paid for it")
                 + fld("impa_{i}", "Amount", "Extra rooms or major structural work, not repairs"),
                 label="Improvement", add="Add an improvement", least=1, most=15)
        + _person(ui))

    t = dict(
        slug=SLUG,
        group="invest", also=["money"], order=31,
        who=["home", "landlord", "inv"],
        name="Stamp duty value dispute helper",
        title=f"Circle rate above your sale price? Dispute it, FY {ui.TAX_YEAR}",
        desc=f"Sold a property below the circle rate? See which value counts in FY {ui.TAX_YEAR}, whether a Valuation Officer can be "
             "asked, and the tax at stake.",
        blurb="Circle rate above what your property fetched? See if you can ask for a Valuation Officer, and the tax a lower value saves.",
        keywords=["circle rate dispute", "valuation officer", "dvo reference", "50c(2)", "section 78(2)", "stamp duty value too high",
                  "circle rate higher than market value", "ready reckoner dispute", "departmental valuation", "sold below circle rate"],
        h1="Stamp duty value dispute helper",
        lede="Is the circle rate above what your house, flat or plot actually fetched? Enter the sale and your own valuation. You "
             "see which value counts as your sale price, whether you can ask for a Valuation Officer, and how much tax "
             "depends on the answer. Nothing leaves your browser.",
        form=form, script="t/stamp-dispute.js", scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js"], layout="stack",
        data=dict(margin_pct=GAP_RULES["margin_pct"]),
        example={"price": "8000000", "sdate": "2026-08-20", "sdvreg": "9600000", "own": "8400000", "disp": "no",
                 "pdate": "2016-06-10", "pcost": "4500000", "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter the sale price and the stamp duty value.",
        out_title="Your price, the circle rate and the tax",
        assume="For an individual or HUF who sold land or a building held as an investment or home, not as business stock. Tax is "
               "the extra tax the gain adds to your other income, with cess, before any exemption for a new house or bonds. "
               "Property you received by gift or inheritance on or after 23 July 2024 may not get the indexation choice that "
               "this page allows. Information, not advice.",
        related=["sell-within-10-percent-of-circle-rate"],
        next=[("property-deal-value-gap-checker", "Is the buyer taxed on the gap too?"),
              ("property-capital-gains-calculator", "Every step of the capital gain"),
              ("old-advance-kept-cost-adjuster", "Kept a buyer’s advance on this property before?", "en"),
              ("capital-gains-exemption-calculator", "Cut the gain with a house or bonds")],
        sections=[
            ("How the value is settled", steps([
                ("Start with the right date", "The stamp duty value on the registration date is the usual one. The agreement-date value "
                 "can be used instead if the agreement came earlier and you received at least part of the price through a bank by "
                 "that date."),
                (f"Apply the {lim}% test", f"If the stamp duty value is no more than {lim}% of your price, your price counts and there "
                 "is nothing to dispute. Above that, the whole stamp duty value becomes your sale price."),
                ("Ask for a valuation", "You claim that the stamp duty value is above the market value on the date of the sale. The "
                 "Assessing Officer “may refer the valuation of the capital asset to a Valuation Officer” (section 78(2), old 50C(2)). "
                 "The word is “may”: the law does not promise a reference."),
                ("See what the officer finds", "A figure below the stamp duty value can replace it. A figure above it changes nothing: "
                 "“such stamp duty value shall be taken as the full value of consideration” (section 78(3))."),
            ])),
            ("A worked example", "<p>A flat bought on 10 June 2016 for ₹45,00,000 is sold on 20 August 2026 for ₹80,00,000. The stamp "
             "duty value is ₹96,00,000. The seller’s valuer says ₹84,00,000. The seller earns a salary of ₹15 lakh and uses the new "
             "regime.</p>"
             + table(["Value counted", "Gain with indexation", "Tax"], [
                 ["Stamp duty value, ₹96,00,000", "₹30,54,545", "₹6,35,345"],
                 ["Officer agrees with ₹84,00,000", "₹18,54,545", "₹3,85,745"],
                 ["Difference", "₹12,00,000", "₹2,49,600"]])
             + f"<p>{lim}% of the price is ₹88,00,000, so the stamp duty value is over the margin. Indexation gives the lower tax in both "
             "rows.</p>"),
            ("When the route is open", bullets([
                "<b>You make the claim.</b> The section starts from your claim that the stamp duty value is above the market value. A "
                "registered valuer’s report is evidence for it, not a decision.",
                "<b>No dispute elsewhere.</b> The Act asks that the value “has not been disputed in any appeal or revision or no "
                "reference has been made before any other authority, court or the High Court”. If you or the buyer already "
                "challenged it under the stamp law, take advice first.",
                "<b>You are heard.</b> The Valuation Officer must consider your evidence and hear you (section 269(4)). If you do not "
                "cooperate, the officer may use their own best judgment.",
                "<b>No fixed end date to rely on.</b> The six-month limit for the officer’s report is in section 269(9), but section "
                "78(2) brings in only sub-sections (3) to (8). Ask your officer how long it will take.",
            ])),
            ("What is not settled", bullets([
                "<b>A figure below your price.</b> This page then uses your price, because the rule only ever raises it.",
                f"<b>A figure within {lim}% of your price.</b> This page uses the officer’s figure. Whether the margin applies again, so "
                "that your price counts, is not spelled out in the section. Ask a chartered accountant.",
                "<b>How to claim it in the return.</b> The section does not say. If you report your own price while the stamp duty value is "
                "over the margin, expect a question, and keep the valuation report ready.",
            ])),
            ("Questions", faq([
                ("Can a valuation make things worse?", "Not above the stamp duty value: if the officer’s figure is higher, the stamp duty "
                 "value still applies. You may still pay a valuer, and it takes time."),
                ("Is my own valuer’s report enough?", "No. It supports your claim. The figure that can replace the stamp duty value is the "
                 "one from the Valuation Officer appointed by the government."),
                ("Can the buyer ask too?", "The buyer has a separate rule, and section 92(4) carries the same dispute route into it. The "
                 + tool("property-deal-value-gap-checker", "property deal value gap checker") + " shows whether the buyer is taxed on the gap."),
                ("What should I keep?", "The deed, the agreement, bank proof of the first payment, the registrar’s value for both dates, "
                 "photos and papers on defects or disputes, sale prices nearby, and the valuer’s report."),
            ])),
        ],
        sources=[ACT, S_FA], verified=VERIFIED,
    )
    return [t]
