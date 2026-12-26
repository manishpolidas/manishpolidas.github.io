"""Company liquidation shareholder calculator: what a shareholder gets when a company is wound up, split into the
dividend part (section 2(40)(c) of the Income-tax Act, 2025, the old 2(22)(c)) and the capital gain (section 68(2), the
old 46(2)), with the tax on each. English only (owner, 26 Dec 2026). Script: static/t/company-liquidation.js (tax through
TB.prop.extra, static/t/prop-lib.js). Tests: tests/company_liquidation.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 68(1) (Gazette page 108): the distribution of a company's assets to its shareholders on its liquidation
    "shall not be regarded as a transfer by the company".
  - section 68(2) (page 108): "If a shareholder, on the liquidation of a company, receives any money or other assets from
    the company, then,–– (a) such shareholder shall be chargeable to income-tax under the head 'Capital gains', in respect
    of the money so received or the market value of the other assets on the date of distribution, as reduced by the
    amount assessed as dividend within the meaning of section 2(40)(c); and (b) the sum so arrived at shall be deemed to
    be the full value of the consideration for the purposes of section 72."
  - section 2(40)(c) (page 11): "dividend" includes "any distribution made to the shareholders of a company on its
    liquidation, to the extent to which the distribution is attributable to the accumulated profits of the company
    immediately before its liquidation, whether capitalised or not"; "but does not include— (i) a distribution made under
    sub-clause (c) or (d) in respect of any share issued for full cash consideration, where the holder of the share is not
    entitled in the event of liquidation to participate in the surplus assets".
  - Explanation (A)(II) (page 12): "accumulated profits" for sub-clause (c) "shall include all profits of the company up
    to the date of liquidation, but shall not, where the liquidation is consequent on the compulsory acquisition of its
    undertaking by the Government ..., include any profits of the company before three successive tax years immediately
    preceding the tax year in which such acquisition took place".
  - section 2(101), Gazette page 20. Clause (a): short-term if held "for not more than twenty-four months immediately preceding the date
    of its transfer"; (b) "twelve months" for a "security listed in a recognised stock exchange in India"; (c)(A): "in the
    case of a share held in a company in liquidation, there shall be excluded the period subsequent to the date on which
    the company goes into liquidation".
  - section 7(2)(a) (page 27): a dividend within section 2(40) is income of the tax year in which it is "declared,
    distributed or paid".
  - section 90(9)(c) (page 136): cost of an asset received "on the distribution of the capital assets of a company on its
    liquidation" where the assessee "has been assessed to income-tax under the head 'Capital gains' in respect of that
    asset under section 68, means the fair market value of the asset on the date of distribution".
  - section 72(1) (page 117): gain = full value of the consideration less transfer expenses and the cost of acquisition
    and improvement.
  - section 92(2)(a) (page 138): "any dividend" is chargeable under "Income from other sources".
  - section 196(1) (page 220) and 198(1)(c) (page 222): the 20% short-term and the 12.5%-over-the-exemption long-term
    rules for equity shares need securities transaction tax on the transfer; a liquidation distribution is not a sale
    on a stock exchange, so the page uses slab rates for a short-term gain and section 197 for a long-term one.
  - section 197(1)(b) (page 221): long-term capital gains "at the rate of 12.5%" (TB.tax.SPECIAL ltcg112); 197(4): for a
    non-resident (not a company), unlisted shares, computed without section 72(6).
  - section 109(2) (page 148): a capital loss "shall not be set off against income under any other head"; section
    111 (page 148): carried forward, short-term against any capital gain, long-term only against long-term, for eight
    tax years.
Finance Act, 2026 (egazette 271439; local text): section 35(b) amends clause (40) of section 2, omitting sub-clause (f)
(buy-back) and substituting exclusion (v); sub-clause (c), exclusion (i) and Explanation (A)(II) are not changed.
Section 36: section 7(2)(a) now reads "(a) to (e)". Section 44(b): section 93(2) substituted: "in respect of any
dividend income ... no deduction shall be allowed". No amendment of section 68 or 2(101) found; "liquidation" does not
appear in the Act's text.
Not confirmed, hedged on the page: (a) the dividend part is the user's figure (the liquidator's working of the share of
accumulated profits); (b) distributions in instalments over several tax years: how the dividend and the cost are split
between them is not worked out; (c) whether the liquidator must deduct dividend TDS on the dividend part (section 393(1)
Table Sl. No. 7 is written for a dividend "declared"); (d) the tax year of the capital gain is taken as the year the
shareholder receives the money or asset (section 68(2) "receives"); (e) non-residents: section 72(6), 197(4), a special
dividend rate or a tax treaty may apply; slab rates are used; (f) listed shares: the 12-month test is used if the shares
were listed when the company went into liquidation (the Act tests listing at the transfer); (g) the market value of
assets is the user's figure.
"""

VERIFIED = "2026-12-26"
SLUG = "company-liquidation-shareholder-calculator"

ACT = ("Income-tax Act, 2025: section 68, Gazette page 108; section 2(40)(c) and exclusion (i), page 11; Explanation (A), "
       "page 12; section 2(101), page 20; section 7(2), page 27; section 72(1), page 117; section 90(9)(c), page 136; section 92(2)(a), page 138; "
       "sections 196 to 198, pages 220 to 222; sections 109(2) and 111, page 148",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 35(b), clause (40) of section 2 (sub-clause (f) omitted, sub-clause (c) not changed); "
      "section 36, section 7(2)(a); section 44, section 93(2) (no deduction against dividends)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".cliq .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    from taxjs import F
    from tools.property import _person
    lt = f"{F.special['ltcg112'] * 100:g}%"
    fs, seg, fld, chk, date = ui.fs, ui.seg, ui.fld, ui.chk, ui.date
    form = ('<div class="cliq">'
            + fs("What you got from the liquidator",
                 fld("cash", "Money received", "Cash or bank transfer from the liquidator for your shares", "12,00,000")
                 + fld("mv", "Market value of other assets received",
                       "Land, shares of another company, goods: their market value on the date of distribution")
                 + date("dd", "Date of distribution", "The day you received the money or assets")
                 + fld("acc", "Part of it from the company’s accumulated profits",
                       "Your share of the profits the company had built up to the date of liquidation, capitalised or "
                       "not. Ask the liquidator. 0 if the company had none", "4,00,000")
                 + chk("pref", "These are preference shares issued for full cash, with no right to share in surplus "
                       "assets on liquidation", "Exclusion (i) of section 2(40): no part is a dividend"))
            + fs("Your shares",
                 seg("lst", "The shares", [("unl", "Unlisted"), ("lst", "Listed on an Indian stock exchange")],
                     "Listed when the company went into liquidation. Listed shares turn long-term after 12 months, "
                     "others after 24")
                 + fld("cost", "What you paid for them", "The price plus brokerage and stamp duty. Inherited or gifted: "
                       "the previous owner’s cost", "5,00,000")
                 + date("pd", "Date you bought them", "Inherited or gifted: the date the previous owner bought them")
                 + date("ld", "Date the company went into liquidation",
                        "The date of the winding-up order or resolution. Time after it does not count towards holding"))
            + _person(ui, note="To work out the tax: the dividend part and a short-term gain are added to your income at "
                               "slab rates.")
            + "</div>")
    return [dict(
        slug=SLUG,
        group="invest", also=["business"], order=41,
        who=["inv", "biz"],
        name="Company wound up: dividend and capital gain",
        blurb="A company you hold shares in is being wound up? Split what the liquidator pays you into dividend and "
              "capital gain, with the tax on each.",
        keywords=["liquidation", "winding up", "company wound up", "liquidator distribution", "46(2)", "2(22)(c)",
                  "2(40)(c)", "section 68", "liquidation dividend", "distribution on liquidation",
                  "accumulated profits", "voluntary liquidation", "shareholder capital gain liquidation",
                  "company closure shareholder tax"],
        h1="Company wound up: dividend and capital gain",
        title="Company liquidation: shareholder’s dividend and capital gain, section 68",
        desc="When a company is wound up, split what the liquidator pays you into dividend and capital gain under "
             "sections 2(40)(c) and 68, with the tax on each.",
        lede="When a company is wound up, what the liquidator pays you for your shares is taxed in two parts. The part "
             "that comes from the company’s accumulated profits is a dividend, taxed at your slab rates. The rest, less "
             "what your shares cost, is a capital gain or loss. Enter what you got, the profits part and your cost to "
             "see both, and the tax for tax year 2026-27.",
        form=form,
        script="t/company-liquidation.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        css=CSS,
        example={"cash": "1200000", "dd": "2026-09-15", "acc": "400000", "lst": "unl", "cost": "500000",
                 "pd": "2019-06-01", "ld": "2026-04-10", "salary": "1500000", "res": "res", "regime": "new"},
        empty="Enter what you got, the profits part, your cost and the dates.",
        out_title="Your dividend and capital gain, tax year 2026-27",
        next=[("dividend-tax-calculator", "Tax on your other dividends"),
              ("buyback-tax-calculator", "Company bought back your shares instead?"),
              ("loss-carry-forward-register", "Carry a capital loss forward"),
              ("capital-gain-type-finder", "Is a gain short-term or long-term?"),
              ("corporate-action-cost-calculator", "Bonus, rights or demerger cost"),
              ("company-loan-to-shareholder-checker", "Loan from your company: a dividend?")],
        assume="Information, not advice. For an individual shareholder, for a distribution received in tax year 2026-27 "
               "(1 April 2026 to 31 March 2027), in one go. The dividend part, the market value of any assets and the "
               "dates come from your answers. Tax is the extra tax the dividend and the gain add to your other income, "
               "worked with cess and surcharge from this site’s tax tables.",
        sections=[
            ("The rule", ui.bullets([
                "Section 68(2) of the Income-tax Act, 2025 (the old 46(2)): a shareholder who receives money or other "
                "assets on a company’s liquidation is taxed under “Capital gains” on the money plus the market value "
                "of the assets on the date of distribution, “as reduced by the amount assessed as dividend within the "
                "meaning of section 2(40)(c)”. That figure is the sale price for working the gain.",
                "Section 2(40)(c) (the old 2(22)(c)): a distribution on liquidation is a dividend “to the extent to which "
                "the distribution is attributable to the accumulated profits of the company immediately before its "
                "liquidation, whether capitalised or not”. Accumulated profits include all profits up to the date of "
                "liquidation (Explanation (A)(II)).",
                "Not a dividend: a distribution on preference shares issued for full cash whose holders have no right "
                "to share in the surplus on liquidation (exclusion (i)). All of it goes into the capital gain.",
                "The dividend is income from other sources (section 92(2)(a)) of the tax year it is distributed "
                "(section 7(2)(a)), taxed at your slab rates. From tax year 2026-27 no deduction, not even interest, is "
                "allowed against dividend income (section 93(2) as substituted by the Finance Act, 2026).",
                "Holding period: time after the date the company goes into liquidation is left out (section "
                "2(101)(c)(A)). Unlisted shares held more than 24 months, and listed shares more than 12 months, are "
                f"long-term, taxed at {lt} (section 197). A short-term gain is taxed at your slab rates.",
                "The Finance Act, 2026 omitted sub-clause (f) of section 2(40) (buy-backs) and did not change sub-clause "
                "(c) or section 68, as far as the site could find.",
            ])),
            ("Why slab rates and not the stock-market rates", ui.bullets([
                "The 20% rate on short-term gains (section 196) and the tax-free first slice of long-term gains "
                "(section 198) apply only when securities transaction tax is charged on the transfer. A liquidator’s "
                "payment is not a sale on a stock exchange, so neither is used here.",
                "A capital loss can’t be set off against your salary or the dividend (section 109(2)). It is carried "
                "forward for eight tax years: a short-term loss against any capital gain, a long-term loss only against "
                "long-term gains (section 111). File your return on time to carry it.",
            ])),
            ("Not worked out here", ui.bullets([
                "<b>The dividend part.</b> It is your share of the accumulated profits, from the liquidator. The page "
                "takes your figure. Where the liquidation follows a Government takeover, profits older than three tax "
                "years before it are left out (Explanation (A)(II)).",
                "<b>Payments in instalments.</b> Liquidators often pay in two or more rounds, sometimes across tax "
                "years. How the dividend part and your cost are split between rounds is not spelt out in the Act; this "
                "page treats the distribution as one. Ask a chartered accountant.",
                "<b>TDS.</b> Dividend TDS (section 393(1), Table: Sl. No. 7) is written for a dividend “declared”. "
                "Whether the liquidator must deduct it on the dividend part is not confirmed here. Check your Form 26AS.",
                "<b>Non-residents.</b> Special dividend rates, a tax treaty, or the foreign-currency working for shares "
                "of an Indian company (section 72(6)) may apply. The page uses slab rates.",
                "<b>Shares that were listed.</b> The 12-month test is for a security listed when it is transferred. "
                "If the company was delisted before you were paid, check which test applies.",
            ])),
            ("A worked example", "<p>Meera bought unlisted shares for ₹5 lakh in June 2019. The company went into "
             "voluntary liquidation on 10 April 2026, and in September 2026 the liquidator paid her ₹12 lakh, of which "
             "₹4 lakh is her share of the accumulated profits. ₹4 lakh is a dividend. The capital gain is ₹12 lakh less "
             "₹4 lakh, ₹8 lakh, less her ₹5 lakh cost: ₹3 lakh, long-term since she held the shares for almost seven "
             "years before the liquidation. Enter her figures to see the tax.</p>"),
            ("Questions", ui.faq([
                ("The company had losses. Is any of it a dividend?", "Only to the extent of accumulated profits. With "
                 "none, nothing is a dividend and all you get goes into the capital gain."),
                ("I got less than my cost. Can I claim a loss?", "Yes, a capital loss: what you got less the dividend "
                 "part, less your cost. It can’t reduce your salary or the dividend, but it can be carried forward "
                 "against later capital gains. Keep it in a " + ui.tool("loss-carry-forward-register", "loss register")
                 + "."),
                ("The company sold its shares back to me first. Is that the same?", "No. A buy-back is taxed as a capital "
                 "gain under section 69. See the " + ui.tool("buyback-tax-calculator", "buyback tax calculator") + "."),
                ("The liquidator gave me a property, not money.", "Use its market value on the date of distribution as "
                 "what you got. Once you are taxed on it under section 68, that value is also your cost when you sell the "
                 "asset later (section 90(9)(c))."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. A large distribution, assets "
              "in kind or payments over several years should be checked with a chartered accountant.",
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
