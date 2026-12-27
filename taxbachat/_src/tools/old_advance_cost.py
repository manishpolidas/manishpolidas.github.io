"""Old advance kept, cost adjuster: a buyer's advance was kept in an earlier failed deal and the property is being sold now.
Which advances come off the cost (section 81 of the 2025 Act, old 51), the adjusted cost, and the extra tax. English only.
forfeited-property-advance-tax works out tax in the year the advance is kept; this page is the later sale.
Script: static/t/old-advance-cost.js. The gain and tax come from prop-sale.js, run with and without the adjustment.

Read in the Gazette text of the Income-tax Act, 2025 (21 August 2025): section 81, page 126; section 92(2)(h), page 138. The
Finance Act, 2026 has no amendment of section 81. Not confirmed, hedged on the page: the first year of the 1961 Act's section
56(2)(ix) (taken as sums forfeited from 1 April 2014); advances above the cost (cost taken as nil, the excess not taxed
here); an advance kept by a previous owner; an advance that should have been taxed but was not."""
from tools.property import S_CII, S_FA, _person

VERIFIED = "2026-12-27"
SLUG = "old-advance-kept-cost-adjuster"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 81, an advance kept earlier and the cost of the asset (old "
       "51, Gazette page 126); section 92(2)(h), a forfeited advance as income (old 56(2)(ix), Gazette page 138)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, sel, date = ui.fld, ui.sel, ui.date
    tool, faq, bullets, steps, table = ui.tool, ui.faq, ui.bullets, ui.steps, ui.table

    form = (
        ui.rep("av", "Advances from deals that fell through",
               fld("ava_{i}", "Amount kept", "Only the part you did not give back", "5,00,000")
               + date("avd_{i}", "Date you kept it", "When the deal was called off")
               + sel("avk_{i}", "What happened to it", [
                   ("nt", "I kept it and never paid tax on it"),
                   ("tx", "I kept it and showed it as income in my return"),
                   ("ns", "I kept it, not sure if it was taxed"),
                   ("back", "It was returned, or that buyer bought the property"),
                   ("prev", "A previous owner kept it")], pick="nt"),
               label="Advance", add="Add another advance", least=1, most=10)
        + ui.fs("What the property cost you",
                date("pdate", "Date you bought it", "Inherited or gifted: when the previous owner bought it")
                + fld("pcost", "What you paid", "With stamp duty, registration and brokerage. Do not take the advance off yourself", "40,00,000")
                + ui.opt("Bought before 1 April 2001",
                         fld("fmv01", "Fair market value on 1 April 2001", "It can replace what you paid if higher")
                         + fld("stamp01", "Stamp duty value on 1 April 2001", "The 2001 value can’t be more than this"),
                         "Optional"))
        + ui.rep("imp", "Improvements",
                 date("impd_{i}", "Date", "When you paid for it")
                 + fld("impa_{i}", "Amount", "Extra rooms or major structural work, not repairs"),
                 label="Improvement", add="Add an improvement", least=1, most=15)
        + ui.fs("The sale now",
                date("sdate", "Date of the sale", "Of the sale deed")
                + fld("sprice", "Sale price", "What the deed says you get", "1,00,00,000")
                + fld("stamp", "Stamp duty value", "The circle rate value. Blank if not above the price")
                + fld("tcost", "Costs of selling", "Brokerage and legal fees"))
        + _person(ui))

    t = dict(
        slug=SLUG,
        group="invest", also=["money"], order=31,
        who=["home", "landlord", "inv"],
        name="Old advance kept: cost adjuster",
        title=f"Kept an old buyer’s advance? Property cost, FY {ui.TAX_YEAR}",
        desc=f"Kept a buyer’s advance years ago and selling the property in FY {ui.TAX_YEAR}? See if it comes off your cost, the adjusted "
             "cost and the extra tax.",
        blurb="Kept a buyer’s advance years ago and selling now? See if it comes off your cost, and how much more tax that means.",
        keywords=["advance forfeited cost of acquisition", "section 51", "section 81", "old earnest money kept", "reduce cost by advance",
                  "forfeited advance capital gains", "bayana kept property sale", "previous deal cancelled advance"],
        h1="Old advance kept: adjust the cost of your property",
        lede="Did an earlier buyer back out and leave you with the advance? When you sell the property, that money may come off "
             "your cost, which makes the gain bigger. Enter each advance and the sale to see the adjusted cost and the extra tax. "
             "Nothing leaves your browser.",
        form=form, script="t/old-advance-cost.js", scripts=["t/cii.js", "t/prop-lib.js", "t/prop-sale.js"], layout="stack",
        example={"ava_1": "500000", "avd_1": "2013-08-01", "avk_1": "nt", "ava_2": "300000", "avd_2": "2019-02-10", "avk_2": "tx",
                 "pdate": "2012-05-15", "pcost": "4000000", "sdate": "2026-08-20", "sprice": "10000000",
                 "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter the advance you kept, what the property cost and the sale.",
        out_title="Your cost after the old advance",
        assume="For an individual or HUF selling land or a building held as an investment or home. Tax is the extra tax the gain "
               "adds to your other income, with cess, before any exemption for a new house or bonds. Property you received by gift or "
               "inheritance on or after 23 July 2024 may not get the indexation choice that this page allows. Information, not advice.",
        related=["property-bought-before-2001"],
        next=[("forfeited-property-advance-tax", "Kept an advance this year? The tax on it now"),
              ("property-capital-gains-calculator", "Every step of the capital gain"),
              ("loan-interest-double-claim-checker", "Adding home loan interest to the cost? Check it first", "en"),  # round-79 loan-interest-double-claim-checker
              ("stamp-value-dispute-helper", "Circle rate above your price? See if you can dispute it", "en"),
              ("capital-gains-exemption-calculator", "Cut the gain with a house or bonds")],
        sections=[
            ("How the cost is adjusted", steps([
                ("Find the advances that count", "Money from an earlier deal that you “received and retained”. Money you gave back, or that "
                 "became part of the price when the same buyer went ahead, is not counted."),
                ("Leave out what was taxed", "An advance already included in your total income is not taken off the cost (section 81(b)), "
                 "so the same money is not taxed twice."),
                ("Take the rest off the cost", "It comes off what you paid or, for a property bought before 1 April 2001, off the 2001 "
                 "value if you use that (section 81(a), old section 51)."),
                ("Then index and work out the gain", "The reduced cost is what gets indexed, so with indexation an old advance can add more to "
                 "the gain than its own amount."),
            ])),
            ("A worked example", "<p>A plot was bought on 15 May 2012 for ₹40,00,000. One buyer left ₹5,00,000 behind in August 2013, never "
             "taxed. Another left ₹3,00,000 in February 2019, which was shown as income. The plot is sold on 20 August 2026 for "
             "₹1,00,00,000. The seller earns a salary of ₹15 lakh and uses the new regime.</p>"
             + table(["", "Without the rule", "With the old advance off"], [
                 ["Cost", "₹40,00,000", "₹35,00,000"],
                 ["Indexed cost, × 384 ÷ 200", "₹76,80,000", "₹67,20,000"],
                 ["Gain", "₹23,20,000", "₹32,80,000"],
                 ["Tax at 20% with cess", "₹4,82,560", "₹6,82,240"]])
             + "<p>The ₹5,00,000 adds ₹1,99,680 of tax. The ₹3,00,000 changes nothing.</p>"),
            ("Which year was it kept?", bullets([
                "<b>Before 1 April 2014.</b> As we understand the 1961 Act, a forfeited advance was not income then, so it normally comes off "
                "the cost now.",
                "<b>From 1 April 2014.</b> Section 56(2)(ix) of that Act (now section 92(2)(h)) made it income of the year it was kept. "
                "If your return for that year shows it, your cost stays whole. This start date is from general knowledge of the old "
                "Act, so confirm it if your deal ended around then.",
                "<b>It should have been taxed but was not.</b> The Act keeps your cost whole only if the money “has been included” in "
                "your income, so this page takes it off. The earlier year may still have a problem: see a chartered accountant.",
            ])),
            ("What is not settled", bullets([
                "<b>Advances bigger than the cost.</b> This page takes the cost as nil and does not tax the rest. The section does not say what "
                "happens to it, so get advice.",
                "<b>An advance a previous owner kept.</b> The section speaks of money kept “by the assessee”, the person now taxed, so this "
                "page leaves it out.",
            ])),
            ("Questions", faq([
                ("I don’t remember if it was taxed. What now?", "Look at your return for the tax year in which the deal was called off, under "
                 "income from other sources. Until you know, this page takes it off the cost, which is the higher-tax answer."),
                ("Does it reduce the cost of improvements?", "No. The section takes it off the cost of the asset or its 2001 value. Improvements "
                 "stay as they are."),
                ("I kept an advance this year. Is this the right page?", "No. That is income for this year. Use the "
                 + tool("forfeited-property-advance-tax", "forfeited advance tax calculator") + "."),
                ("What should I keep?", "The old agreement, the cancellation letter or messages, the bank entry for the advance, and the return "
                 "for that year."),
            ])),
        ],
        sources=[ACT, S_FA, S_CII], verified=VERIFIED,
    )
    return [t]
