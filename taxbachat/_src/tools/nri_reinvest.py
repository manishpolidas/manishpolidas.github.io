"""NRI: reinvest the sale price within six months (round 77, English only). Section 215 of the Income-tax Act, 2025 (old 115F):
each new investment tested by type and date, the gain spared and taxed, the three-year lock on each, and the gain that comes back
if one is sold early. Whether the special regime beats the normal rules for the year is nri-special-regime-compare.
Script: static/t/nri-reinvest.js. Tests: tests/nri_reinvest.json. CSS prefix: nv-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 212 (pages 248 to 249): (a) foreign exchange asset, bought "with, or subscribed to in, convertible foreign
    exchange"; (c) long-term gains; (d) non-resident Indian; (e) the specified assets.
  - Section 214 (page 249), Table Sl. No. 2: the rate on such gains (from static/tax.js here).
  - Section 215(1) (pages 249 to 250): "within six months after the date of such transfer, he has invested the whole or any part
    of the net consideration in any specified asset"; A = B x C / D when the cost is less than the net consideration.
  - Section 215(2)(b) (page 250): net consideration is the price less costs wholly and exclusively of the transfer.
  - Section 215(3) (page 250): new asset "transferred or converted (otherwise than by transfer) into money, within three years
    from date of its acquisition": the spared gain is a long-term gain "of the tax year in which" that happens.
  Finance Act 2026 (egazette 271439): section 60 substitutes sections 217 and 218 (the yearly opt-out); 212 to 216 unchanged.
Not settled by the text, hedged on the page: (a) an investment on the day of the sale; (b) how the spared gain is split when more
than the net price is invested in several assets; (c) whether the third anniversary itself is inside the lock (treated as
inside); (d) a bank deposit as a "deposit with an Indian company"; (e) what else the government has notified."""

SLUG = "nri-reinvest-within-six-months"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 212, who and which assets (Gazette pages 248 to 249); section 214, the rate (page 249); section "
       "215, the reinvestment relief and the three-year rule (pages 249 to 250)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026: section 60, choosing the normal rules for a year",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".nv-l{margin:6px 0 0;padding-inline-start:20px}.nv-l li{margin:4px 0}"


def tools(ui):
    fs, seg, fld, sel, date = ui.fs, ui.seg, ui.fld, ui.sel, ui.date
    y0 = int(ui.TAX_YEAR[:4])
    kinds = [("sh", "Shares in an Indian company"), ("deb", "Debentures of an Indian company that is not private"),
             ("dep", "Deposit with an Indian company that is not private"), ("gs", "Central government securities"),
             ("no", "Anything else (property, fund units, gold...)")]
    row = (sel("nwk_{i}", "What you bought", kinds, pick="sh")
           + date("nwd_{i}", "Date you invested", "Blank if you have not yet")
           + fld("nwc_{i}", "What it cost", "For a deposit, the amount deposited", "30,00,000")
           + date("nws_{i}", "Date sold or cashed", "Blank if you still hold it. A deposit that matures counts as cashed"))
    form = (fs("You and the asset you sold",
               seg("who", "Were you a non-resident Indian for the year of the sale?", [("yes", "Yes"), ("no", "No")],
                   "Not resident in India, and an Indian citizen or a person of Indian origin")
               + sel("orig", "What you sold", kinds, pick="sh")
               + seg("fx", "Did you buy it with convertible foreign currency?", [("yes", "Yes"), ("no", "No")],
                     "Money sent from abroad, for example. Not money from an NRO account")
               + seg("term", "Your gain", [("long", "Long-term"), ("short", "Short-term")])
               + seg("route", "Tax rules for the year", [("special", "Special NRI rules"), ("normal", "I chose the normal rules")],
                     "The special rules apply unless you choose otherwise in your return"))
            + fs("The sale",
                 date("sold", "Date of the sale")
                 + fld("net", "Net sale price", "The price less the costs of selling", "40,00,000")
                 + fld("gain", "Gain on it", "In rupees, as you will report it", "10,00,000"))
            + ui.rep("nw", "What you bought with the money", row, label="New investment", add="Add another investment", most=10, least=1,
                     note="Plans count too: leave the date blank.")
            + ui.opt("For the tax figure", fld("oth", "Your other Indian income", "It can change the surcharge", "0")))
    return [dict(
        slug=SLUG,
        group="nri", also=["invest"], order=37,
        name="NRI reinvestment within six months",
        title=f"NRI: reinvest in six months to save gains tax, FY {ui.TAX_YEAR}",
        blurb="NRI who sold an asset bought in foreign currency? The gain that escapes tax if you reinvest, the last day, and how long to hold.",
        keywords=["section 115f", "nri capital gains exemption", "nri reinvest six months", "foreign exchange asset", "specified asset nri",
                  "nri three year lock in", "section 215", "nri shares sale exemption"],
        h1="NRI: reinvest within six months and save tax on the gain",
        desc=f"NRI sold shares or bonds bought in foreign currency? See the exempt and taxable gain in FY {ui.TAX_YEAR}, the six-month "
             "last day and the three-year lock.",
        lede="Sold an Indian investment you bought with foreign currency? If you put the sale price into listed kinds of Indian "
             "assets within six months, some or all of the long-term gain is not taxed. Enter the sale and each new investment "
             "to see the split and the dates. Nothing leaves your browser.",
        form=form, script="t/nri-reinvest.js", scripts=["t/eq-common.js"], css=CSS, layout="stack",
        example={"who": "yes", "orig": "sh", "fx": "yes", "term": "long", "route": "special", "sold": f"{y0}-08-20", "net": "4000000",
                 "gain": "1000000", "nwk_1": "dep", "nwd_1": f"{y0}-11-10", "nwc_1": "3000000"},
        empty="Enter the net sale price and the gain.",
        out_title="Your gain, exempt and taxable",
        next=[("returning-nri-continue-concession", "Moving back? See if the NRI rate can continue", "en"),  # round-78 returning-nri-continue-concession
              ("nri-special-regime-compare", "Special NRI rules or normal rules for the year?", "en"),
              ("nri-share-gain-currency-calculator", "Work out the gain in foreign currency first", "en"),
              ("reinvestment-deadline-tracker", "Selling a house or land instead? Those dates")],
        related=["nri-special-20-percent-regime"],
        assume=f"Tax uses {ui.TAX_YEAR} rates with cess, for a non-resident, before any treaty relief and "
               "before TDS already deducted.",
        sections=[
            ("How the relief works", ui.steps([
                ("Start with the net price", "It is the sale price less the costs of selling, not just the gain."),
                ("Reinvest within six months", "Into shares in an Indian company, debentures of or deposits with an Indian company that is "
                 "not private, or central government securities."),
                ("Compare the two", "Put in the whole net price and none of the gain is taxed. Put in part and the same part of the gain "
                 "is spared: gain × cost of the new asset ÷ net sale price."),
                ("Hold for three years", "Sell or cash the new asset sooner and the spared gain is taxed in that year as a long-term gain."),
            ]) + "<p>This is section 215 of the 2025 Act (old section 115F).</p>"),
            ("Mistakes that lose the relief", ui.bullets([
                "Reinvesting only the gain. The formula looks at the whole net price.",
                "Taking a deposit shorter than three years. When it matures it turns into money, and the spared gain comes back.",
                "Choosing the normal rules in your return for that year. This relief is part of the special rules.",
                "Buying property or fund units. They are not in the section’s list. The government can add assets by "
                "notification, so check for one.",
            ])),
            ("Where the Act leaves a gap", ui.bullets([
                "It does not say how the spared gain is split if you invest more than the net price in several assets. This page "
                "splits it by cost.",
                "It does not say whether a bank’s deposit is a deposit with a company. Ask a chartered accountant before you rely on one.",
                "It says “within three years”. This page treats the third anniversary as still inside, to be careful.",
            ])),
            ("Questions", ui.faq([
                ("Must the new asset be bought with foreign currency?", "The section asks that of the asset you sold. For the new asset it says "
                 "“any specified asset”. Banking rules on how you may invest are separate."),
                ("What if tax was already deducted on the whole gain?", "You would claim the extra back in your return. Keep proof of the "
                 "new investment."),
                ("What if I become resident before three years?", "Section 215(3) turns on when the new asset is sold or cashed, not on where you "
                 "live. Keep it for the three years."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any bank.",
        sources=[ACT, FA26], verified=VERIFIED,
    )]
