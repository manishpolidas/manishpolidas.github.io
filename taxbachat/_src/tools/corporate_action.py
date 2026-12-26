"""Corporate action cost calculator: the cost and the holding date of each lot after a bonus issue, a rights issue or a
demerger. Script: static/t/corporate-action.js. See _src/TOOLS.md.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (21 August 2025, egazette 265620):
  - section 90(5) (Gazette page 135): "cost of acquisition" shall be as per sub-section (6) where, "by virtue of
    holding a capital asset, being a share or any other security ... the assessee (a) becomes entitled to subscribe to
    any additional financial asset; or (b) is allotted any additional financial asset without any payment."
  - section 90(6) (page 135): (a) the original financial asset: "the amount actually paid for acquiring" it; (b) a right
    to subscribe renounced in favour of any person: "shall be taken to be nil"; (c) the financial asset subscribed to on
    the basis of the entitlement: "the amount actually paid by him for acquiring such asset"; (d) "the financial asset
    allotted to the assessee without any payment and on the basis of holding of any other financial asset, shall be
    taken to be nil".
  - section 73(1), Table, Sl. No. 14 (page 121): "Shares in the resulting company as a result of demerger": "X = A x B
    / C", where A = cost of acquisition of shares in the demerged company, B = "net book value of assets transferred in
    demerger" and C = "net worth of demerged company immediately before demerger". Sl. No. 15: "Original shares held by
    the shareholder in the demerged company": "The cost of acquisition of such original shares as reduced by the amount
    so arrived at under serial number 14."
  - section 73(2)(c) (page 122): "net worth" means "the total of the paid-up share capital and general reserves as
    appearing in the books of account of the demerged company immediately before the demerger".
  - section 2(101) (pages 20 and 21): (a) the short holding is "for not more than twenty-four months"; (b) "twelve months"
    for a "security listed in a recognised stock exchange in India" (and units of UTI, equity-oriented funds,
    zero-coupon bonds); (c)(B)(III) included: the period "the share or shares held in the demerged company were held by
    the assessee, for a capital asset being a share or shares in an Indian company, which becomes the property of the
    assessee in consideration of a demerger"; (c)(C) reckoned from (II) "the date of allotment" of a financial asset
    subscribed to on the basis of the right, (III) "the date of the offer of the right" for a renounced right, (IV) "the
    date of the allotment of a financial asset allotted without any payment and on the basis of holding of any other
    financial asset".
  - section 90(7) (page 135): listed equity shares acquired before 1 February 2018 (named in a note only).
  - section 90(9)(a) (page 136): assets held before 1 April 2001, cost or the 1 April 2001 value (named in a note only).
  - section 70(1)(k) (page 110): the issue of shares by the resulting company in a demerger is not a transfer.
Finance Act, 2026 (egazette 271439): section 2 is amended only in clauses (32) and (40) (section 35 of that Act), section
70 only in 70(1)(x) (section 43); sections 73 and 90 are not amended (fact.html read for each).
Hedged on the page (not in the Act text): fractions of a share left out (companies usually pay cash for them); the
"more than 12 / 24 months" line counted as on the gain type finder (a sale on the anniversary is short-term); whether a
rights entitlement is "listed" for the 12-month rule; net book value above net worth is refused as a likely typing
slip. Old numbers (55(2)(aa), 49(2C), 49(2D), 2(42A), 47(vid)) are the usual 1961 mapping; the 1961 text was not
re-read.
"""

VERIFIED = "2026-12-26"
SLUG = "corporate-action-cost-calculator"

ACT = ("Income-tax Act, 2025: section 90(5) and (6), cost of bonus and rights shares, Gazette page 135; section 73, "
       "Table Sl. No. 14 and 15, demerger cost, page 121; section 2(101), holding period, pages 20 and 21",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: sections 73 and 90 not amended; section 2 amended in clauses (32) and (40) only",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".ca-k[hidden]{display:none!important}"
       ".ca-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def tools(ui):
    fs, seg, fld, date = ui.fs, ui.seg, ui.fld, ui.date

    def k(keys, inner):
        """A part of the form shown only for some actions (corporate-action.js hides the rest)."""
        return f'<div class="ca-k" data-k="{keys}">{inner}</div>'

    def nowords(html, fid):
        return html.replace(f'id="{fid}"', f'id="{fid}" data-nowords', 1)

    form = ('<div class="ca-w">'
            + fs("The corporate action",
                 seg("ca", "What did the company do?",
                     [("bonus", "Bonus issue"), ("rights", "Rights issue"), ("demerger", "Demerger")])
                 + seg("lst", "Are the shares listed on a stock exchange in India?", [("yes", "Yes"), ("no", "No")],
                       small="Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))"))
            + fs("Your shares before it",
                 fld("qty", "Number of shares you held", "Before the bonus, rights or demerger", "100")
                 + fld("cost", "What you paid for them, in all", "₹, with the charges of buying", "50000")
                 + date("bd", "Date you bought them", "Shares bought on different days: one purchase at a time"))
            + fs("The company’s terms",
                 fld("ra", "New shares in the ratio", "The first number: 1 in a 1:2 ratio", "1")
                 + fld("rb", "For every this many shares held", "The second number: 2 in a 1:2 ratio", "2")
                 + k("bonus rights", date("ad", "Date of allotment", "For rights you sold, the date of the offer"))
                 + k("rights", seg("rt", "Did you take the rights shares?",
                                   [("took", "Yes, I paid for them"), ("sold", "No, I sold or gave up the right")]))
                 + k("rights:took", fld("rp", "Price paid per rights share", "₹, as in the offer", "", dec=True))
                 + k("demerger", seg("dm", "What did the company publish?",
                                     [("nbv", "Net book value and net worth"), ("pct", "A cost split percentage")]))
                 + k("demerger:nbv",
                     nowords(fld("nb", "Net book value of the assets transferred",
                                 "As the company published it, in any unit, such as ₹ crore", "", dec=True), "nb")
                     + nowords(fld("nw", "Net worth of the company before the demerger",
                                   "Paid-up capital plus general reserves, in the same unit", "", dec=True), "nw"))
                 + k("demerger:pct",
                     nowords(fld("pc", "Share of the cost for the new company, in %",
                                 "From the company’s note to shareholders", "", dec=True), "pc")))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="invest", order=39, rbar=True, who=["inv"],
        name="Bonus, rights and demerger cost calculator",
        blurb="Got bonus shares, rights shares or shares from a demerger? See the cost and the holding date of each lot.",
        keywords=["bonus shares cost", "bonus share holding period", "rights issue cost", "rights entitlement",
                  "demerger cost", "demerger cost of acquisition", "cost split demerger", "corporate action",
                  "55(2)(aa)", "49(2c)", "section 90(6)", "net book value net worth"],
        h1="Bonus, rights and demerger cost calculator",
        title="Bonus shares, rights issue and demerger: cost and holding date",
        desc="The cost and holding date of each lot after a bonus issue, a rights issue or a demerger, under sections "
             "90(6), 73 and 2(101) of the 2025 Act.",
        lede="A bonus issue, a rights issue or a demerger splits your holding into lots with their own cost and date. "
             "Enter the shares you held and the company’s terms. You see each lot’s cost, cost per share, the date it "
             "is held from and when it turns long-term.",
        form=form,
        script="t/corporate-action.js",
        example={"ca": "bonus", "lst": "yes", "qty": "100", "cost": "50000", "bd": "2024-03-15", "ra": "1", "rb": "1",
                 "ad": "2026-06-15"},
        empty="Enter your shares and the company’s terms to see each lot.",
        out_title="Your lots",
        next=[("capital-gain-type-finder", "Short-term or long-term on the sale date"),
              ("share-capital-gains-calculator", "Tax on the shares you sell"),
              ("company-liquidation-shareholder-calculator", "Company wound up? Dividend and capital gain", "en")],  # round-65 company-liquidation-shareholder-calculator
        assume="Fractions of a share are left out. A lot turns long-term the day after 12 months (listed) or 24 months "
               "from the date shown, so a sale on the anniversary is still short-term. Your contract notes and the "
               "company’s notice decide the real figures.",
        css=CSS,
        sections=[
            ("The rules for each action", ui.table(["Action", "Cost of the new shares", "Held from"], [
                ["Bonus issue", "Nil (section 90(6)(d), old 55(2)(aa)). The original shares keep what you paid.",
                 "The date of allotment (section 2(101))"],
                ["Rights issue, taken", "What you paid for them (section 90(6)(c))", "The date of allotment"],
                ["Rights entitlement sold or given up", "Nil (section 90(6)(b)). The buyer’s cost is what they paid you "
                 "plus what they paid the company (90(6)(e))", "The date of the offer"],
                ["Demerger", "A × B ÷ C of your original cost; the rest stays with the original shares (section 73, "
                 "Table: Sl. No. 14 and 15, old 49(2C) and (2D))",
                 "The date you bought the original shares, if the new company is Indian (section 2(101))"],
            ]) + "<p>A is what your original shares cost, B is the net book value of the assets moved in the demerger "
                 "and C is the net worth of the company just before it: its paid-up share capital plus general "
                 "reserves (section 73(2)(c)). Companies publish B and C, or the percentage B ÷ C, in a note to "
                 "shareholders after the demerger.</p>"),
            ("Short-term or long-term", ui.bullets([
                "Shares listed on a stock exchange in India are long-term when held for more than 12 months; unlisted "
                "or foreign shares after more than 24 months (section 2(101), old 2(42A)).",
                "Bonus and rights shares start their own clock on the date of allotment, so they can be short-term "
                "while your original shares are long-term.",
                "Shares from a demerger carry the date of your original shares, so both lots turn long-term together.",
                "Getting the shares is not a sale. As we read the Act, tax comes only when you sell: the cost and date "
                "here are used then.",
            ])),
            ("A worked example", "<p>You bought 100 listed shares on 15 March 2024 for ₹50,000. The company gives a "
                                 "1:1 bonus, allotted on 15 June 2026. You now hold two lots: 100 shares costing "
                                 "₹50,000 (₹500 a share), long-term from 16 March 2025; and 100 bonus shares costing "
                                 "nil, held from 15 June 2026 and long-term only from 16 June 2027. Sell the bonus "
                                 "shares before then and the whole sale price, less the costs of selling, is a "
                                 "short-term gain.</p>"),
            ("Questions", ui.faq([
                ("Can I average the cost over all my shares after a bonus?", "No. The Act gives the bonus shares a cost "
                 "of nil and their own date, so they are a separate lot. Brokers’ statements sometimes average them; "
                 "check before you file."),
                ("What about shares bought before 1 February 2018?", "Listed shares bought, or bonus shares allotted, "
                 "before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7), old "
                 "55(2)(ac)). The share capital gains calculator works that out."),
                ("Where do I find the demerger figures?", "In the company’s note to shareholders on the cost of "
                 "acquisition after the demerger, on its website or the stock exchange. Enter its net book value and "
                 "net worth, or the percentage it gives."),
                ("Is my data sent anywhere?", "No. Everything stays in your browser."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
