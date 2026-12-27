"""Is this transfer taxable? (round 77, English only.) A guided check of the moves section 70 of the Income-tax Act, 2025 does
not regard as a transfer (old section 47), what each asks for, and the cost and holding period the receiver carries under
sections 73(1) and 2(101)(c). It works out no tax, only the gain on a move that is taxed. Script: static/t/transfer-check.js.
Tests: tests/transfer_check.json. CSS prefix: tc-. The owner-by-owner walk back is the inherited or gifted asset cost finder's.

Read on 27 December 2026 in the Gazette text of the Act (egazette 265620):
  - 2(109) (pages 22 to 23): "transfer" includes "the sale, exchange or relinquishment of the asset" and conversion into stock-in-trade.
  - 67(6), 67(9) (pages 105 to 106): conversion into stock; an asset put into a firm, taxed on "the amount recorded in the books of account".
  - 70(1) (pages 109 to 113); 71 (pages 116 to 117): withdrawal within eight years for 70(1)(c) and (d), and for (zd), (ze), (zf).
  - 73(1) Table (pages 118 to 122): Sl. No. 1 (previous owner), 2, 3, 5, 8, 9, 10, 14, 15, 17, 23, 24.
  - 78(1), 79, 80 (pages 125 to 126): stamp duty value, unquoted shares, fair market value where consideration can't be determined.
  - 92(2)(m), 92(3) (pages 139 to 140): gifts taxed as the receiver's income; relatives, marriage, wills and 70(1)(a) left out.
  - 99(3) (page 143): a member's property put into the HUF.
  Rules 2026, rule 6(2): shares got on converting bonds or debentures count the earlier holding.
  Finance Act, 2026, section 43: the new 70(1)(x), Sovereign Gold Bonds "held by an individual from the date of original issue till maturity".
Not confirmed, hedged on the page: a family settlement, a revocable trust and property thrown into the HUF are not named in 70(1);
the cost of what you get in a swap; the cost of shares a proprietor or partner gets on succession; crypto; holding for a taxed gift."""
import config as C

SLUG = "is-this-transfer-taxable"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025: section 70(1), transactions not regarded as transfer (Gazette pages 109 to 113); section 71 (pages 116 to 117); "
       "section 73(1), cost (pages 118 to 122); sections 2(101) and 2(109) (pages 20 to 23); section 67(6) and (9) (pages 105 to 106); "
       "sections 78 to 80 (pages 125 to 126); section 92(2)(m) and (3) (pages 139 to 140)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 43: the new section 70(1)(x), Sovereign Gold Bonds",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".tc-l{margin:6px 0 0;padding-inline-start:20px}.tc-l li{margin:4px 0}"

# id, label. The rule for each is in static/t/transfer-check.js (R).
TYPES = [("gift", "Give it as a gift"), ("will", "Leave it, or get it, under a will"),
         ("itrust", "Put it in an irrevocable trust"), ("rtrust", "Put it in a trust I can revoke"),
         ("part", "Share it out on an HUF partition"), ("throw", "Put my own property into our HUF"),
         ("fsett", "Settle a family dispute over property"),
         ("swap", "Swap it for another asset"), ("cheap", "Sell it to a relative, even cheaply"),
         ("relinq", "Give up my share in it for money"),
         ("firm", "Put it into a firm or LLP as capital"), ("stock", "Turn it into stock of my business"),
         ("amalg", "Swap shares in a company merger"), ("demerg", "Get shares in a company demerger"),
         ("mf", "Fund house merges my scheme or plan"),
         ("bonds", "Convert bonds or debentures into shares"), ("pref", "Convert preference shares into equity"),
         ("sgb", "Redeem a Sovereign Gold Bond"), ("egr", "Change gold into an Electronic Gold Receipt, or back"),
         ("lend", "Lend shares under a SEBI or RBI scheme"), ("revm", "Reverse mortgage of a house"),
         ("art", "Give or sell art or manuscripts to a museum or the Government"),
         ("prop", "Turn my sole business into a company"), ("firmco", "Turn a firm into a company"),
         ("llp", "Turn a private company into an LLP"), ("group", "Move it between a parent company and its wholly owned subsidiary")]

ASSETS = [("land", "Land, a house or a flat"), ("gold", "Gold, silver or jewellery"), ("list", "Listed shares or equity fund units"),
          ("unl", "Unlisted shares"), ("oth", "Art, bonds or another investment"), ("vda", "Crypto"),
          ("farm", "Farmland in a rural area"), ("own", "A car, furniture or clothes for my own use"), ("sit", "Stock of my business")]

YN = [("ns", "Not sure"), ("yes", "Yes"), ("no", "No")]


def tools(ui):
    fs, sel, fld = ui.fs, ui.sel, ui.fld

    def k(kinds, html):
        return f'<div class="tc-k" data-k="{kinds}">{html}</div>'

    ask = (
        k("gift will itrust", sel("by", "Who is giving it?", [("ind", "A person or an HUF"), ("co", "A company, firm or LLP")], pick="ind"))
        + k("gift", sel("rcv", "Who gets it?", [("rel", "A relative"), ("sp", "My spouse or son’s wife"), ("min", "My minor child"),
                                               ("non", "Someone who is not a relative"), ("wed", "Someone getting married, as a wedding gift")],
                        "Relatives: spouse, brothers, sisters, parents, children and their spouses, among others", pick="rel"))
        + k("amalg", sel("q_ind", "Is the company you get shares in an Indian company?", YN, pick="ns"))
        + k("amalg", sel("q_sh", "Do you get only shares, and no cash?", YN, pick="ns"))
        + k("demerg", sel("q_dem", "Does the company say it meets the tax meaning of a demerger?", YN, "Section 2(35). Its notice to shareholders says so", pick="ns"))
        + k("mf", sel("q_mf", "Are both schemes the same kind?", YN, "Both equity-oriented, or both not. Plans within one scheme: choose Yes", pick="ns"))
        + k("sgb", sel("q_iss", "Did an individual hold it from the original issue until maturity?", YN, "Choose No if you bought it on the exchange or redeem it early", pick="ns"))
        + k("lend", sel("q_lend", "Is it under SEBI or RBI guidelines?", YN, pick="ns"))
        + k("revm", sel("q_revm", "Is it under a scheme notified by the Central Government?", YN, pick="ns"))
        + k("art", sel("q_art", "Is the buyer the Government, a university or a notified museum?", YN, "The National Museum, National Art Gallery and National Archives count too", pick="ns"))
        + k("prop firmco llp", sel("q_all", "Do all the assets and liabilities of the business move across?", YN, pick="ns")
            + sel("q_only", "Do the owners get nothing except shares, or an LLP share?", YN, pick="ns")
            + sel("q_half", "Will they keep at least 50% for five years?", YN, "Voting power in a company, profit share in an LLP", pick="ns"))
        + k("firmco llp", sel("q_same", "Do the owners’ shares stay in the same proportion?", YN, pick="ns"))
        + k("llp", sel("q_small", "Were sales within ₹60 lakh and assets within ₹5 crore in each of the last three years?", YN, pick="ns")
            + sel("q_prof", "Will past profits stay unpaid to partners for three years?", YN, pick="ns"))
        + k("group", sel("q_100", "Does the parent hold all the shares of the subsidiary?", YN, pick="ns")
            + sel("q_ico", "Is the company getting the asset an Indian company?", YN, pick="ns"))
    )
    form = (fs("What is happening", sel("tt", "What are you doing with the asset?", TYPES, pick="gift")
               + sel("asset", "What is the asset?", ASSETS, pick="land"))
            + fs("The conditions", ask, "Only the questions for your kind of transfer show here")
            + fs("Cost and value",
                 fld("co", "What it cost", "If you got it by gift, will or partition, what the last owner who bought it paid", "20,00,000")
                 + fld("im", "Improvements paid for", "Additions or alterations, not repairs", "0")
                 + ui.date("bd", "Date it was bought", "By you, or by that last owner")
                 + ui.date("td", "Date of the transfer", "A planned date works too")
                 + k("swap cheap relinq firm sgb amalg art lend revm bonds pref mf egr prop firmco llp group",
                     fld("got", "Value of what you get for it", "Money plus the value of any asset. For a firm, the value written in its books", "0"))
                 + k("gift swap cheap relinq stock",
                     fld("val", "Value of the asset itself on that day", "For land or a building, the stamp duty value", "80,00,000"))
                 + k("demerg", fld("dm", "Share of cost that moves to the new company, %", "The demerged company publishes this figure", "20", dec=True))))
    return [dict(
        slug=SLUG, group="invest", also=["family", "business"], order=39, who=["inv", "home"],
        name="Is this transfer taxable?",
        title="Is this transfer taxable? Gift, partition, swap or merger",
        blurb="Gifting, partitioning, swapping or converting an asset? See whether capital gains tax applies, the conditions, and the cost the new owner takes.",
        keywords=["is gift of property taxable for giver", "capital gains on gift", "section 47", "section 70 transfer", "transactions not regarded as transfer",
                  "exchange of property capital gains", "swap flat tax", "huf partition capital gains", "merger shares capital gain", "demerger cost",
                  "convert proprietorship to company tax", "conversion of debentures to shares", "sovereign gold bond redemption tax", "family settlement capital gains"],
        h1="Is this transfer taxable?",
        desc=f"Is this transfer taxable in FY {C.TAX_YEAR}? Check a gift, HUF partition, swap or merger for capital gains tax, the conditions "
             "and the cost carried over.",
        lede="A sale is taxed. A gift, a will or an HUF partition usually is not, and a swap usually is. Choose what you are doing with the asset, "
             "answer the conditions, and see the result and the cost the new owner takes. Nothing leaves your browser.",
        form=form, scripts=["t/eq-common.js"], script="t/transfer-check.js", css=CSS, layout="stack",
        example={"tt": "swap", "asset": "land", "co": "2500000", "im": "500000", "bd": "2015-06-10", "td": "2027-01-15", "got": "7000000", "val": "8000000"},
        empty="Choose what you are doing with the asset.",
        out_title="Is it taxed?",
        next=[("mutual-fund-merger-cost-calculator", "Fund scheme merged? Cost and date of each lot", "en"),  # round-78 mutual-fund-merger-cost-calculator
              ("convertible-to-shares-cost-calculator", "Debentures turned into shares? Cost of each share", "en"),  # round-78 convertible-to-shares-cost-calculator
              ("securities-capital-to-firm-or-llp", "Putting an asset into a firm? Your gain and tax", "en"),  # round-79 securities-capital-to-firm-or-llp
              ("unquoted-share-sale-value-floor", "Selling private shares below value? Both taxes", "en"),  # round-79 unquoted-share-sale-value-floor
              ("inherited-gifted-asset-cost-finder", "Passed through several owners? Find the cost and holding date", "en"),
              ("gift-tax-calculator", "Does the person who gets a gift pay tax?"),
              ("demat-fifo-lot-picker", "Selling shares from a demat account? See which lots go", "en"),
              ("whose-income-is-it-clubbing-checker", "Gave it to your spouse or child? Whose income it earns"),
              ("family-trust-or-take-back-transfer-checker", "Can you take it back? Who is taxed on the income", "en")],  # round-79 family-trust-or-take-back-transfer-checker
        related=["transfers-that-are-not-taxed", "gifts-from-relatives", "inherited-property"],
        assume="For an asset held as an investment, on which no depreciation was claimed. The special rules for banks, "
               "foreign companies, offshore funds, business trusts and bonds traded between non-residents are not covered.",
        sections=[
            ("What is taxed and what is not", ui.table(
                ["What you do", "Taxed when it happens?", "Cost the new owner takes"],
                [["Gift, will or irrevocable trust", "No (section 70(1)(b))", "The previous owner’s cost"],
                 ["HUF partition", "No (section 70(1)(a))", "The previous owner’s cost"],
                 ["Swap, or a cheap sale to family", "Yes: exchange and sale are transfers", "What they gave for it"],
                 ["Asset put into a firm", "Yes, on the value in the firm’s books (section 67(9))", "Usually the value in its books"],
                 ["Company merger, shares for shares", "No, if the conditions are met", "Your cost of the old shares"],
                 ["Sovereign Gold Bond held from issue to maturity", "No (section 70(1)(x))", "Not needed: you get money"]])),
            ("What the Act says", "<p>Section 70(1) (old section 47) lists moves that are not treated as a transfer, so section 67 does not tax them. Section 73(1) "
             "(old 49(1)) then passes the old cost on. The tax is put off, not wiped out: the new owner pays it on the whole gain when they sell.</p>"
             "<p>For many of these moves the earlier owner’s holding period counts too, so a later sale is often long-term (section 2(101)(c)).</p>"),
            ("A worked example", "<p>Meera swaps a plot for a flat worth ₹70,00,000. The plot cost ₹25,00,000 in 2015 and she spent ₹5,00,000 on it. Its stamp "
             "duty value is ₹80,00,000, more than 110% of what she gets, so ₹80,00,000 counts as the price (section 78(1)). Her gain is "
             "₹50,00,000, long-term. Had she gifted the plot to her sister, there would be no gain, and her sister would take over the "
             "₹30,00,000 cost and the 2015 date.</p>"),
            ("Common mistakes", ui.bullets([
                "Treating a swap as tax-free because no money changed hands. The Act names exchange as a transfer.",
                "Selling to a child at a token price and calling it a gift. A sale is taxed, and land is taxed on its stamp duty value.",
                "Using the value on the gift date as the new owner’s cost. It is the earlier owner’s cost, unless the gift itself was taxed.",
                "Breaking a five-year or eight-year condition later. The gain that was left out can be taxed in that year (section 71).",
            ])),
            ("Questions", ui.faq([
                ("Does the person who gets a gift pay tax?", "Not on a gift from a relative, on marriage or under a will. A gift from anyone else can be "
                 "taxed as their income once it is above the limit in section 92(2)(m) (old 56(2)(x))."),
                ("Is a family settlement taxed?", "Section 70(1) does not name it. Courts have often treated a genuine settlement of existing claims as not a "
                 "transfer, but it turns on the facts. This page marks it as unclear."),
                ("Do two brothers who swap flats both pay?", "Each has made a transfer of his own flat, so each works out a gain."),
                ("Is anything I type sent anywhere?", "No. The working runs in your browser. Start again clears what you typed."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, FA], verified=VERIFIED,
    )]
