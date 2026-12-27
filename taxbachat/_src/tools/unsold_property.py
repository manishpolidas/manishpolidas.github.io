"""Unsold property rent value calculator: a builder's or dealer's finished flats, shops or offices held as
stock-in-trade and not let. Section 21(5) of the Income-tax Act, 2025 (old 23(5)) takes their annual value as nil up to
two years from the end of the financial year in which the completion certificate is obtained; after that the units are
taxed under "Income from house property" on the rent they could fetch. Script: static/t/unsold-property.js. English
only (round 65).

Rules (local copy of the Act as published in the Gazette, and of the Finance Act, 2026; read 2026-12-26):
- 21(5), Gazette page 47: "Where a property is held as stock-in-trade and is not let wholly or partly at any time
  during the tax year, the annual value of such property or part thereof shall be nil for two years from the end of
  the financial year in which the certificate for completion of construction is obtained from the competent
  authority." The Finance Act, 2026, section 37: "for the words 'nil for', the words 'nil up to' shall be
  substituted", in force from 1 April 2026 (its section 1(2)(a)).
- 21(1)(a)-(b), 21(3), page 47: annual value is the higher of the rent it might reasonably fetch and the actual rent;
  less municipal taxes actually paid by the owner in the tax year.
- 22(1)(a), page 47: 30% of the annual value as determined under section 21.
- 20(1)-(2), pages 46-47: the head; the part the owner uses for his own business is left out.
Reading used (hedged on the page): "nil up to two years from the end of the financial year" covers the year of the
certificate and the next two, so the first year taxed is the third after the certificate year, as under the old
section 23(5) ("for the period up to two years"). The Bill's notes on clauses (clause 29) say only that the words
change.
"""

SLUG = "unsold-property-rent-value-calculator"
VERIFIED = "2026-12-26"
ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA_URL = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"

SOURCES = [
    ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 20 and 21(1), (3) and (5), annual value of "
     "house property, and section 22(1)(a), the 30% deduction (Gazette pages 46 to 47)", ACT_URL),
    ("Finance Act, 2026 (Gazette of India, 30 March 2026): section 37, which replaces “nil for” with “nil up to” in "
     "section 21(5); section 1(2)(a), in force from 1 April 2026", FA_URL),
]

Q5 = ("“Where a property is held as stock-in-trade and is not let wholly or partly at any time during the tax year, "
      "the annual value of such property or part thereof shall be nil up to two years from the end of the financial "
      "year in which the certificate for completion of construction is obtained from the competent authority.”")

CSS = ".usp-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def yr(y):
    return f"{y}-{str(y + 1)[2:]}"


def tools(ui):
    fld, seg, sel, fs, opt = ui.fld, ui.seg, ui.sel, ui.fs, ui.opt
    form = (
        fs("The units",
           '<div class="usp-w">'
           + seg("hold", "You hold them", [("stock", "As stock-in-trade (builder or dealer)"),
                                           ("inv", "As an investment")],
                 "Stock-in-trade: flats, shops or offices you built or bought to sell in your business")
           + "</div>"
           + sel("cy", "Tax year the completion certificate was obtained",
                 [("none", "Not obtained yet")] + [(str(y), yr(y)) for y in range(2018, 2031)],
                 "The year from 1 April to 31 March in which the competent authority issued it. A future year if "
                 "you expect it then", pick="2025")
           + fld("units", "Unsold units not let", "Units of about the same size and rent", "1", val="1")
           + fld("rent", "Rent each unit could fetch a month", "What a similar unit lets for in the area", "25,000")
           + fld("mtax", "Municipal tax you pay on each unit a year", "Counts only in a year the unit is taxed"))
        + opt("Some units let out?",
              fld("letN", "How many of them are let", "Letting a unit at any time in a year takes it out of the nil "
                  "rule for that year")
              + sel("letFrom", "Let from tax year", [(str(y), yr(y)) for y in range(2026, 2031)],
                    "Assumed to stay let after that", pick="2026"))
        + fs("To work out the tax",
             '<div class="usp-w">'
             + seg("ent", "The owner is", [("co", "A company"), ("co200", "A company on the 22% rate"),
                                           ("firm", "A firm or LLP"), ("ind", "An individual or HUF")])
             + "</div>"
             + fld("other", "Other taxable income for the year", "Business profit and other income, before this")
             + seg("reg", "Regime (individual or HUF)", [("new", "New"), ("old", "Old")]))
    )

    return [dict(
        slug=SLUG,
        group="business", order=50, rbar=True, who=["biz", "landlord"],
        name="Unsold property rent value calculator",
        blurb="Builder or dealer with finished, unsold units? See until when their rent value is nil and the tax on "
              "them after that.",
        keywords=["unsold flats", "unsold inventory", "builder", "real estate developer", "stock-in-trade",
                  "section 23(5)", "section 21(5)", "notional rent", "deemed let out", "completion certificate",
                  "annual value nil", "unsold stock house property"],
        h1="Unsold property rent value calculator",
        title="Unsold property rent value calculator (section 21(5), old 23(5))",
        desc="Unsold property rent value calculator for builders and dealers: until when unsold flats held as stock "
             "have nil annual value, then the notional rent and its tax.",
        lede="Finished flats, shops or offices that a builder or dealer holds for sale and has not let are taken at "
             "nil rent value for a while after the completion certificate. After that, each unsold unit is taxed on "
             "the rent it could fetch. Enter the certificate year and the rent to see the dates and the tax.",
        form=form, css=CSS,
        script="t/unsold-property.js",
        data={},
        example={"hold": "stock", "cy": "2024", "units": "10", "rent": "25000", "mtax": "6000", "ent": "co",
                 "other": "50000000"},
        empty="Enter the rent each unit could fetch a month.",
        out_title="Your unsold units",
        related=["30-percent-deduction-on-rent", "municipal-taxes-on-a-rented-home"],
        next=[("rental-income-tax-calculator", "Units let out: tax on the rent"),
              ("multiple-properties-tax-calculator", "Homes held as an investment: tax on each"),
              ("property-deal-value-gap-checker", "Selling below the circle rate?"),
              ("stock-conversion-gain-calculator", "Land turned into business stock? Gain and business income", "en")],  # round-70 stock-conversion-gain-calculator
        assume="Assumes the units are finished and held for sale in your business, each could fetch the same rent "
               "all year, units let stay let at that rent, and the tax is the extra tax on this income added to your "
               "other income at the 2026-27 rates (a company with turnover within the limit for the lower rate, "
               "surcharge with marginal relief, and cess). Interest on project loans is left out: in a builder’s "
               "accounts it is usually part of the cost of the units.",
        sections=[
            ("The rule", "<p>Section 21(5) of the Income-tax Act, 2025 (the old 23(5)), Gazette page 47, as the "
             f"Finance Act, 2026 amended it:</p><blockquote>{Q5}</blockquote>" + ui.bullets([
                 "<b>“Nil up to”.</b> The Act as passed in 2025 said “nil for two years”. The Finance Act, 2026, "
                 "section 37, changed it to “nil up to two years”, from 1 April 2026. This calculator reads that as "
                 "the old 23(5) was read: nil from the year of the certificate to 31 March two years after that "
                 "year ends. The Act doesn’t spell out the dates, so confirm with your chartered accountant.",
                 "<b>Only stock-in-trade, only if not let.</b> A unit let for even part of a tax year loses the nil "
                 "value for that year, and is taxed on the higher of the rent it could fetch and the rent received "
                 "(section 21(1)).",
                 "<b>After the nil period.</b> Each unsold unit is taxed on the rent it could reasonably fetch, less "
                 "municipal tax you paid in the year (21(3)), less 30% of what is left (22(1)(a)). This is income "
                 "from house property, separate from the profit when you sell the unit.",
                 "<b>Held as an investment?</b> The nil rule doesn’t apply. Up to two homes can be taken as "
                 "self-occupied; the " + ui.tool("multiple-properties-tax-calculator", "multiple properties "
                                                 "calculator") + " works out the rest.",
             ])),
            ("A worked example", "<p>A builder got the completion certificate in 2024-25 for a tower, and 10 flats "
             "are unsold and not let. Each could fetch ₹25,000 a month; municipal tax is ₹6,000 a flat a year.</p>"
             + ui.bullets([
                 "Two years from the end of 2024-25 (31 March 2025) is 31 March 2027. The annual value is nil for "
                 "2024-25, 2025-26 and 2026-27.",
                 "From 2027-28, while they stay unsold and unlet: rent ₹30,00,000 (10 × ₹25,000 × 12), less "
                 "₹60,000 municipal tax, is ₹29,40,000; less 30% (₹8,82,000), income from house property is "
                 "₹20,58,000 a year.",
                 "The calculator adds the tax on it at your rate, for each year it shows.",
             ])),
            ("Questions", ui.faq([
                ("Do I get the 30% deduction on notional rent?", "Yes. Section 22(1)(a) allows 30% of the annual "
                 "value worked out under section 21, whether the rent is received or only notional."),
                ("What about the interest on my project loan?", "Section 22(1)(b) allows interest on capital "
                 "borrowed for the property, but a builder usually adds project interest to the cost of the units "
                 "and deducts it when they are sold. The same interest can’t be claimed twice; ask your chartered "
                 "accountant which way your accounts treat it."),
                ("What if I don’t have the completion certificate yet?", "The two years start only from the end of "
                 "the year the certificate is obtained. Whether a finished building without one has a rent value "
                 "depends on the facts, such as whether it can be lived in or let; this calculator doesn’t work "
                 "out those years."),
                ("I sell a unit during the year. What then?", "From the sale it isn’t yours, so its rent value "
                 "stops. Enter only the units you still hold; for a part year, scale the rent down."),
                ("Does the rule cover shops and offices?", "Section 21(5) speaks of “a property” held as "
                 "stock-in-trade, so it isn’t limited to homes."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. The rent a unit could "
              "fetch is your estimate; keep a note of how you chose it.",
        sources=SOURCES,
        verified=VERIFIED,
    )]
