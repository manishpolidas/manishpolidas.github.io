"""Gain type finder: is a capital gain short-term or long-term, and which calculator to use. A router: it computes no tax.
Periods and rates are copied from the calculators it points to (static/t/eq-share.js, eq-mf.js, prop-gold.js, prop-sale.js,
gle-foreign.js, gle-crypto.js) and from the guide entries long-term-holding-periods, inherited-property and the debt fund entry.
Script: static/t/gain-type.js. See _src/TOOLS.md."""

VERIFIED = "2026-12-15"

KINDS = [("list", "Listed shares"),
         ("eqf", "Equity mutual fund or listed ETF"),
         ("unl", "Unlisted shares"),
         ("frn", "Foreign shares"),
         ("prop", "Land, house or other property"),
         ("gold", "Physical gold or jewellery"),
         ("getf", "Gold ETF (traded on the exchange)"),
         ("gmf", "Gold mutual fund or fund of funds"),
         ("debt", "Debt mutual fund"),
         ("vda", "Crypto or other virtual digital asset"),
         ("oth", "Another asset (bonds, REITs, InvITs, other)")]


def tools(ui):
    fld, sel, chk, date = ui.fld, ui.sel, ui.chk, ui.date
    form = (
        ui.fs("The asset", sel("kind", "What did you sell?", KINDS, pick="list"))
        + ui.fs("The dates",
                date("bd", "Date you bought it", "For something inherited or gifted, the date it came to you")
                + date("sd", "Date you sold it", "")
                + chk("inh", "I inherited or was gifted it", "The previous owner's holding period counts as yours")
                + date("pd", "Previous owner's purchase date", "Only if you ticked the box above"))
    )
    srcs = [("Income-tax Act, 2025, sections 2(101), 196, 197 and 198 (Income Tax Department, PDF)",
             "https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf"),
            ("Income-tax Act, 2025: section 76 (Specified Mutual Fund) and section 197", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")]
    return [dict(
        slug="capital-gain-type-finder",
        group="invest", also=["filing"], order=37,
        next=[("capital-gain-advance-tax-catchup", "Sold this year? The advance tax to pay on the gain", "en"),  # round-76 capital-gain-advance-tax-catchup
              ("corporate-action-cost-calculator", "Bonus, rights or demerger shares? Cost and date of each lot"),  # round-64 corporate-action-cost-calculator
              ("reit-invit-distribution-calculator", "Tax on REIT and InvIT payouts"),  # round-64 reit-invit-distribution-calculator
              ("personal-asset-sale-checker", "Sold a car, jewellery or art? Is it a capital asset?", "en"),  # round-65 personal-asset-sale-checker
              ("tenancy-surrender-compensation-calculator", "Paid to give up a tenancy (pagdi)? Tax on it", "en"),  # round-65 tenancy-surrender-compensation-calculator
              ("stock-conversion-gain-calculator", "Investment turned into business stock? Gain and business income", "en"),  # round-70 stock-conversion-gain-calculator
              ("compulsory-acquisition-compensation-calculator", "Land taken by the government? Compensation by tax year", "en")],  # round-70 compulsory-acquisition-compensation-calculator
        who=["inv", "home"],
        name="Is my gain short-term or long-term?",
        blurb="Enter what you sold and the two dates. See the holding period, whether the gain is short-term or long-term, and the calculator to use.",
        keywords=["short term or long term", "holding period", "capital gain type", "12 months", "24 months", "long term capital gain",
                  "short term capital gain", "inherited property holding period", "debt fund holding period", "gain type",
                  "sold something how much tax", "which capital gains calculator"],
        h1="Is my gain short-term or long-term?",
        lede="Sold something and want to know the tax? Start here. Pick what you sold and enter the two dates. You see whether the gain is "
             "short-term or long-term, and a button opens the right tax calculator with your dates filled in.",
        form=form,
        script="t/gain-type.js",
        css=".gt-go,.gt-go>span{display:block;margin-block-start:.7rem}.gt-go .btn{font-size:1.05rem;padding:.7rem 1.2rem}",
        example={"kind": "list", "bd": "2025-01-01", "sd": "2026-01-02", "inh": False, "pd": ""},
        empty="Enter the date you bought it and the date you sold it to see the holding period.",
        out_title="Short-term or long-term",
        related=["long-term-holding-periods", "inherited-property"],
        assume="Sales from 23 July 2024. The holding period is counted from the purchase date to the sale date, and the asset is long-term when it is held "
               "for more than the months shown: a sale on the anniversary date is still short-term, and long-term starts the day after, the same rule the "
               "share, fund, gold and foreign-share calculators here use. Where a month is too short the last day of that month is used. "
               "Your own papers and the Act decide the real position.",
        sections=[
            ("The holding period for each asset", ui.bullets([
                "Listed shares, equity funds and other listed units such as ETFs, REITs and InvITs: long-term after more than 12 months.",
                "Unlisted shares, foreign shares, land, buildings, physical gold and jewellery: long-term after more than 24 months.",
                "Gold ETF: more than 12 months. Gold mutual fund or fund of funds: more than 24 months. See the gold calculator for funds bought before 1 April 2025.",
                "Debt fund units bought from 1 April 2023: always short-term, taxed at your slab rate. Units bought earlier: long-term after more than 24 months.",
                "Crypto and other virtual digital assets: a flat 30% on the gain, with no short-term or long-term split.",
                "Inherited or gifted assets: the previous owner's period counts as yours.",
            ])),
            ("The calculators", ui.bullets([
                f"{ui.tool('share-capital-gains-calculator', 'Share capital gains')}, {ui.tool('mutual-fund-tax-calculator', 'mutual fund tax')}, "
                f"{ui.tool('foreign-shares-tax-calculator', 'foreign shares tax')}, {ui.tool('property-capital-gains-calculator', 'property capital gains')}, "
                f"{ui.tool('gold-tax-calculator', 'gold tax')} and {ui.tool('crypto-tax-calculator', 'crypto tax')}.",
                f"For a broker or fund statement: {ui.tool('capital-gains-statement-analyser', 'capital gains statement analyser')}.",
            ])),
            ("Questions", ui.faq([
                ("Is a sale exactly 12 months after the purchase long-term?",
                 "No. The asset must be held for more than the period, so the sale on the anniversary date is still short-term and it turns long-term the next day. Buy on 1 January 2025: a sale on 1 January 2026 is short-term and on 2 January 2026 is long-term."),
                ("Does this page work out my tax?", "No. It sorts the gain and opens the calculator that does, with what you sold and the dates filled in where that calculator asks for them."),
                ("Is my data sent anywhere?", "No. The sums are done in your browser. The button puts only what you sold and the dates in the address of the next page on this site, never an amount."),
            ])),
        ],
        sources=srcs,
        verified=VERIFIED,
    )]
