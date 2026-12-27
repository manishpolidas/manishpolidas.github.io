"""Sovereign Gold Bond exit: redeem with the RBI or sell on the exchange (round 79, English only). Money left after tax by each route
and the exchange price that would match the RBI. gold-tax-calculator works out the tax on one sale and already has the 2026 rule;
it does not compare two exits. Script: static/t/sgb-exit.js. Tests: tests/sgb_exit.json.

Read on 27 December 2026:
  - Finance Act, 2026 (egazette 271439), section 43: section 70(1)(x) of the 2025 Act is now "by way of redemption, of Sovereign Gold
    Bond issued by the Reserve Bank of India under the Sovereign Gold Bond Scheme, 2015 or any subsequent Sovereign Gold Bond Scheme,
    if held by an individual from the date of original issue till maturity". As enacted in 2025 (page 111) it covered any
    redemption by an individual.
  - Income-tax Act, 2025: section 2(101) (page 20), 12 months for a listed security; section 197(1) (page 221), the long-term rate.
Not confirmed, hedged on the page: (a) a bond inherited or gifted (whether the heir "held from the date of original issue" is not
spelt out; taxed here, with a note); (b) the RBI's terms (eight-year life, early redemption on interest dates from the fifth year,
redemption price): rbi.org.in is not reachable, taken from the site's existing gold pages; (c) rates after 2026-27."""
from taxjs import F
from tools.property import S_FA, S_RBI, _person

VERIFIED = "2026-12-27"
SLUG = "sovereign-gold-bond-exit-route"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 70(1)(x) before its 2026 change (Gazette page 111); section "
       "2(101), 12 months for a listed security (page 20); section 197, long-term gains (page 221)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, sel, seg, date, tool = ui.fld, ui.sel, ui.seg, ui.date, ui.tool
    rate = f"{F.special['ltcg112'] * 100:g}%"
    form = (
        ui.fs("Your bond",
              sel("how", "How you got it", [("orig", "I applied for it when the RBI issued it"), ("mkt", "I bought it on the stock exchange"),
                                            ("inh", "I inherited it or got it as a gift")], pick="orig")
              + date("bdate", "Date you got it", "The issue date or your purchase date. Inherited or gifted: the previous owner’s date")
              + fld("units", "Units", "One unit is one gram of gold", "50", dec=True)
              + fld("ucost", "Cost of one unit", "What you paid. Inherited or gifted: what the previous owner paid", "4,800", dec=True))
        + ui.fs("Exit 1: redeem with the RBI",
                seg("rkind", "Which redemption", [("mat", "At maturity"), ("early", "Early")], "Early redemption opens on interest dates after the fifth year")
                + date("rdate", "Redemption date", "")
                + fld("rprice", "RBI price for one unit", "The announced price, or your own estimate", "12,000", dec=True)
                + fld("intr", "Interest you would still get by waiting", "Total before tax, from the exchange sale date to the redemption date. Zero if the dates are close"))
        + ui.fs("Exit 2: sell on the exchange",
                date("mdate", "Sale date", "")
                + fld("mprice", "Exchange price for one unit", "What buyers are bidding, not the last traded price", "11,500", dec=True)
                + fld("mcost", "Brokerage and charges", "Total for the sale. Leave out securities transaction tax, if any"))
        + _person(ui))
    return [dict(
        slug=SLUG, group="invest", also=["money"], order=37, who=["inv", "senior"],
        name="Sovereign Gold Bond exit route",
        title=f"SGB: redeem with RBI or sell on the exchange? FY {ui.TAX_YEAR}",
        desc=f"Compare what a Sovereign Gold Bond leaves you after tax in FY {ui.TAX_YEAR}: redemption with the RBI or a sale on the stock exchange.",
        blurb="Redeem your gold bond with the RBI or sell it on the exchange? Compare the money left after tax.",
        keywords=["sgb redeem or sell", "sovereign gold bond redemption tax", "sgb premature redemption", "sell sgb on nse", "sgb maturity tax",
                  "sgb secondary market tax", "gold bond early redemption", "70(1)(x)", "47(viic)"],
        h1="Should I redeem my SGB with the RBI or sell it on the exchange?",
        lede="The tax can differ by a lot. Enter your bond and the price you expect from each exit. You see the money left after tax "
             "both ways, and the exchange price that would match the RBI. Nothing leaves your browser.",
        form=form, script="t/sgb-exit.js", scripts=["t/cii.js", "t/prop-lib.js"], layout="stack",
        example={"how": "orig", "bdate": "2019-02-12", "units": "100", "ucost": "3300", "rkind": "mat", "rdate": "2027-02-12",
                 "rprice": "12000", "intr": "0", "mdate": "2027-01-15", "mprice": "11800", "mcost": "1000",
                 "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter your bond, its cost and the price from each exit.",
        out_title="Money left after tax",
        assume="For an individual exiting on or after 1 April 2026 and holding the bond as an investment. Tax is the extra tax each exit "
               f"adds to your other income, with cess, at {ui.TAX_YEAR} rates. Gold prices are yours: this page does not forecast them. "
               "Information, not advice.",
        related=["sovereign-gold-bonds-at-maturity"],
        next=[("gold-tax-calculator", "Tax on one gold sale, step by step"),
              ("advance-tax-calculator", "Advance tax on the gain"),
              ("capital-gain-advance-tax-catchup", "Sold already? The advance tax to pay now", "en")],
        sections=[
            ("How each exit is taxed", ui.table(["Exit", "You applied at issue", "You bought it on the exchange"], [
                ["RBI, at maturity", "Gain is tax-free", "Gain is taxed"],
                ["RBI, early", "Gain is taxed", "Gain is taxed"],
                ["Sale on the exchange", "Gain is taxed", "Gain is taxed"]])
             + f"<p>A taxed gain is long-term if you held the bond for more than 12 months, at {rate} with no indexation. Otherwise it is taxed "
               "at your slab rates. Interest is taxed at slab rates in every case.</p>"),
            ("What changed on 1 April 2026", "<p>Before that date, an individual’s gain on any redemption with the RBI was tax-free. Now the bond must "
             "be held “from the date of original issue till maturity” (section 70(1)(x), as replaced by section 43 of the Finance Act, 2026). "
             "Early redemption and bonds bought on the exchange no longer qualify.</p>"),
            ("Before you choose", ui.bullets([
                "Exchange prices can be well below the gold price, and few units may trade. Check that there are buyers for all your units.",
                "For early redemption you apply through your bank, post office or broker before the interest date. Ask for their cut-off.",
                "If you wait for the RBI date, the gold price can move either way.",
                "Keep the allotment letter or holding statement. It shows that you held the bond from issue.",
            ])),
            ("Questions", ui.faq([
                ("I inherited the bond. Is redemption at maturity tax-free?", "The Act does not spell this out. It asks for the bond to be held by "
                 "an individual from original issue till maturity. This page counts it as taxed, to be careful. Ask a chartered accountant."),
                ("Can a family (HUF) or a trust use the tax-free route?", "No. It is only for an individual."),
                ("I have a loss. Which exit is better for tax?", "A loss on an exchange sale can be set off against other capital gains, within the "
                 "usual rules. A loss on a tax-free redemption generally can’t."),
            ])),
        ],
        sources=[S_FA, ACT, S_RBI], verified=VERIFIED)]
