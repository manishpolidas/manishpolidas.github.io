"""Reinvestment deadline tracker: the last dates to put a long-term gain into a house (section 82, old 54; section 86,
old 54F) or bonds (section 85, old 54EC), the Capital Gains Account Scheme deposit, the three- and five-year lock-ins,
the tax on a deposit left unused, and a calendar file. It tracks dates only: how much is exempt is the capital gains
exemption calculator's job (tools/property.py), which this page links to.

Rules (local copy of the Income-tax Act, 2025 as published in the Gazette, checked 2026-12-25; sections 82, 85 and 86
are not amended by the Finance Act, 2026):
- 82(1)(b), p.126: "within one year before or two years after the date of such transfer purchased, or has within three
  years after that date constructed, one residential house in India".
- 82(2), p.127: the unused gain "shall be deposited in a specified bank or institution ... before the filing of the
  return and not later than the due date applicable ... under section 263(1)"; 82(4)(a): an unused deposit "shall be
  charged to tax under section 67 as the income of the tax year in which the period of three years from the date of
  the transfer of the original asset expires".
- 82(1)(i)/(ii), p.126-127: the new house's cost is nil, or reduced by the gain, if it is transferred within three years.
- 85(1)(b), p.129: bonds "within six months after the date of such transfer"; 85(3)-(4), p.129-130: transferred or
  converted into money (a loan on their security counts) within five years: the gain is taxed in that year.
- 86(1)(b), (2), (4), (6), (7), p.130-131: the same house dates; the deposit; X - Y on an unused deposit; buying
  another house within two years or building one within three, or selling the new one within three, brings the gain back.
- 263(1)(c), as substituted by the Finance Act, 2026: return due dates 31 July, 31 August (business, no audit),
  31 October (audit), 30 November (transfer pricing report).
Script: static/t/reinvest-deadline.js. Translated in every language: tools/i18n/<code>/calc/reinvestment_deadline_tracker.py."""

VERIFIED = "2026-12-25"
ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
FA = "https://egazette.gov.in/WriteReadData/2026/271439.pdf"
SLUG = "reinvestment-deadline-tracker"


def tools(ui):
    fld, sel, datef, fs = ui.fld, ui.sel, ui.date, ui.fs
    form = (
        fs("The sale",
           sel("asset", "What you sold", [("house", "A residential house"), ("land", "Land or a building, not a house"),
                                          ("other", "Shares, gold or another long-term asset")], pick="house")
           + datef("sdate", "Date of the sale", "The day the sale was registered")
           + fld("gain", "Long-term capital gain", "Optional. For the tax on an unused deposit", "40,00,000")
           + fld("net", "Net sale price", "The price less selling costs. Not needed for a house", "90,00,000"))
        + fs("What you have done",
             datef("buy", "New house bought on", "Leave dates blank if not done yet")
             + datef("build", "New house built by", "The day construction finished")
             + datef("bond", "Section 85 bonds bought on", "Land or building sales only"))
        + fs("Capital Gains Account Scheme",
             sel("due", "Your return’s due date", [("jul", "31 July: most people"), ("aug", "31 August: business income, no audit"),
                                                   ("oct", "31 October: accounts audited"),
                                                   ("nov", "30 November: transfer pricing report")], pick="jul")
             + datef("filed", "Return filed on", "Optional")
             + fld("cgas", "Amount deposited", "", "10,00,000")
             + datef("cgasdt", "Deposited on")
             + fld("used", "Spent from it so far"))
        + ui.opt("If you sold the new house or the bonds",
                 datef("nsold", "New house sold on")
                 + datef("bsold", "Bonds sold, redeemed or pledged on")
                 + fld("oth", "Other income in the year the deposit runs out", "For the tax estimate"))
    )
    t = ui.table
    return [dict(
        slug=SLUG,
        group="invest", also=["money"], order=33,
        who=["home", "landlord", "inv"],
        name="Reinvestment deadline tracker",
        blurb="Sold a house, land or shares? The last dates to buy or build a house, buy bonds and use a Capital Gains Account, with a calendar file.",
        keywords=["54 deadline", "54f deadline", "54ec 6 months", "capital gains account scheme last date", "cgas due date",
                  "reinvest capital gains date", "new house within 2 years", "construct within 3 years", "82", "85", "86",
                  "sell new house within 3 years", "reinvestment deadline"],
        h1="Reinvestment deadline tracker for a long-term gain",
        lede="Enter the sale date and what you have done so far. You see each last date to buy or build a house, buy "
             "bonds and deposit in a Capital Gains Account, which ones you met, how long to keep the new house or bonds, "
             "the tax if a deposit is left unused, and a calendar file of the dates.",
        form=form,
        script="t/reinvest-deadline.js",
        example={"asset": "house", "sdate": "2026-08-20", "gain": "4000000", "buy": "", "build": "", "bond": "2026-12-10",
                 "due": "jul", "cgas": "1500000", "cgasdt": "", "used": "0"},
        empty="Enter the date of the sale to see your last dates.",
        out_title="Your last dates",
        layout="stack",
        assume="For an individual or HUF with a long-term gain. Dates are counted from the sale date you enter. It tracks "
               "dates only: how much is exempt is worked out on the capital gains exemption calculator.",
        related=["section-54-new-house", "section-54f-house-from-any-asset", "section-54ec-bonds", "capital-gains-account-scheme"],
        next=[("capital-gains-exemption-calculator", "Work out how much is exempt"),
              ("home-sale-net-proceeds-calculator", "What you keep from the sale")],
        sections=[
            ("The last dates", t(["What", "Section", "Last date"], [
                ["Buy a new house", "82 (old 54), 86 (old 54F)", "From one year before the sale to two years after"],
                ["Build a new house", "82, 86", "Within three years after the sale"],
                ["Bonds (land or building sold)", "85 (old 54EC)", "Within six months after the sale"],
                ["Deposit unspent money in the Capital Gains Account Scheme", "82(2), 86(2)",
                 "Before you file your return, and by its due date for the year of the sale"],
                ["Use the deposit", "82(4), 86(4)", "Two years to buy, three years to build, from the sale"],
                ["Keep the new house", "82(1), 86(7)", "Three years from buying or building it"],
                ["Keep the bonds", "85(3), 85(4)", "Five years from buying them; a loan against them counts as a sale"],
            ]) + "<p>The 2025 Act renumbered sections 54, 54EC and 54F as 82, 85 and 86.</p>"),
            ("How the page reads your dates", ui.bullets([
                "A year after the sale is the same date a year later; six months after is the same date six months later. "
                "Where that date doesn’t exist (31 August plus six months), the last day of that month is shown. Act well before a last date.",
                "The Capital Gains Account deposit has to be made before you file, so a return filed early brings its last date forward. "
                "The proof of deposit goes with the return (section 82(2)(c), 86(2)(c)).",
                "A deposit left unused when the period ends is taxed in the tax year in which three years from the sale end. For a "
                "house sold (section 82(4)) the unused amount itself is taxed; for other assets (section 86(4)) the share of the "
                "gain that the unused amount stood for. The estimate uses this year’s rates in the new regime.",
                "Section 86: on the day of the sale you must not own more than one house besides the new one, and buying another "
                "within two years or building one within three brings the gain back (section 86(5), (6)).",
                "How much is exempt, the ₹10 crore caps and the bond limit are worked out on the "
                + ui.tool("capital-gains-exemption-calculator", "capital gains exemption calculator") + "; the cash from a home sale on the "
                + ui.tool("home-sale-net-proceeds-calculator", "home sale net proceeds calculator") + ".",
            ])),
            ("Questions", ui.faq([
                ("Does a Capital Gains Account deposit give me more time for bonds?", "No. Bonds under section 85 must be bought "
                 "within six months of the sale; the deposit is only for a house."),
                ("Can I start building before the sale?", "The Act asks that the house is constructed within three years after "
                 "the sale. Work begun earlier is commonly accepted if it is finished in that time, but check with a chartered "
                 "accountant."),
                ("Is my information sent anywhere?", "No. The dates are worked out in this browser, and the calendar file is "
                 "made on this device."),
            ])),
        ],
        sources=[("Income-tax Act, 2025, sections 82 (old 54), 85 (old 54EC) and 86 (old 54F): the periods to buy, build and "
                  "invest, the Capital Gains Account deposit, and the three- and five-year rules (Gazette pages 126 to 131)", ACT),
                 ("Finance Act, 2026: section 263(1)(c) of the 2025 Act substituted, the due dates for returns", FA)],
        verified=VERIFIED,
        css=".rdt-ics{margin:12px 0 0}",
    )]
