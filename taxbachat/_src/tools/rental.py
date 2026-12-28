"""Landlords: the rental income tax calculator and the multiple properties calculator.

Law checked on 2026-12-09 against the Income-tax Act, 2025 (Gazette of India, 21 August 2025: sections 20 to 25, 109,
110, 202 and 393) and the Finance Act, 2026 (section 38 extends the interest cap in section 22(2) to pre-construction
interest). Scripts: static/t/rent-let.js and static/t/rent-multi.js."""

VERIFIED = "2026-12-09"

ACT = ("Income-tax Act, 2025: sections 20 to 25 (house property), 109 and 110 (losses), 202 (new regime), 393 (TDS)",
       "https://taxguru.in/wp-content/uploads/2025/08/Income-Tax-Act-2025.pdf")
ACT_GAZ = ("Income-tax Act, 2025, Gazette of India, 21 August 2025", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FINACT = ("Finance Act, 2026 (No. 4 of 2026): section 38 amends section 22(2)",
          "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
EFILE = ("e-Filing portal: income from house property in the ITR",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")
SETOFF = ("Set off and carry forward of losses (e-filing portal)",
          "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/set-offcarry-forward-losses")

CSS = (".rent-w .fld.sg{grid-template-columns:minmax(0,1fr)}"
       ".rent-w .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}")


def _en(text):   # round-105
    """New words, in English on every language page."""
    return f'<span lang="en-IN">{text}</span>'


def _w(inner):
    return f'<div class="rent-w">{inner}</div>'


def _rules(ui, rows):
    return ui.bullets([f"<b>{a}.</b> {b}" for a, b in rows])


def tools(ui):
    return [_let(ui), _multi(ui)]


# ------------------------------------------------------------------------------------------ one let-out home
def _let(ui):
    fld, seg, sel = ui.fld, ui.seg, ui.sel
    form = (
        # round-105 H26: rent, property tax and interest first, the rest folded. Every box keeps its name, default and words. A fold
        # with a figure in it opens by itself (openFilled in static/tools.js); rent-let.js opens "Your tenant" when TDS starts to matter.
        ui.fs("The rent",
              fld("rent", "Rent you get each month", "From your tenant, before any TDS they cut", "30,000")
              + fld("mtax", "Property tax you paid this year", "Tax to the municipality, paid by you in this tax year, whatever year it was for")
              + fld("int", "Home-loan interest for the year", "For the whole home; your share is worked out for you. No cap on a let-out home"))
        + ui.opt("Your other income, to work out the tax",
                 fld("salary", "Gross salary a year", "", "15,00,000", p="salary")
                 + fld("other", "Other income a year", "Interest and other income taxed at slab rates")
                 + fld("ded", "Old-regime deductions", "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only")
                 + fld("age", "Your age on 31 March 2027", "", "30", p="age"))
        + ui.opt(_en("Empty months, co-owners or unpaid rent"),
                 fld("months", "Months the home was let out", "Blank means all 12. Fewer means it stood empty for part of the year", "12", dec=True)
                 + fld("share", "Your share of the home, %", "Co-owners each report their own share. Blank means you own all of it", "100", dec=True)
                 + fld("unreal", "Rent you could not recover this year", "Rent a tenant never paid, which you tried to recover. See the rules below")
                 + fld("exp", "Rent it could fetch each month", "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get"),
                 _en("Also a rent below the market"))
        + ui.opt(_en("Earlier interest or loss"),
                 sel("prey", "Interest paid before the home was finished", [("0", "None"), ("1", "Home finished this year: part 1 of 5"),
                                                                              ("2", "Finished last year: part 2 of 5"), ("3", "Finished 2 years ago: part 3 of 5"),
                                                                              ("4", "Finished 3 years ago: part 4 of 5"), ("5", "Finished 4 years ago: part 5 of 5")],
                     "It is claimed in five equal parts from the year the home is finished", pick="0")
                 + fld("pre", "Total interest paid before it was finished", "All of it, from your lender’s certificates")
                 + fld("bf", "House property loss brought forward", "From earlier tax years, up to 8 years back; used against this year’s rent first"),
                 _en("Before it was finished"))
        + ui.opt("Your tenant", _w(seg("tenant", "Who pays you rent", [("ind", "An individual or HUF"), ("co", "A company, firm or audited business")],
                                       "Decides the TDS rate, if any")),
                 _en("Matters above ₹50,000 a month"))
    )
    example_tbl = ui.table(["Step", "Amount"], [
        ["Rent: ₹30,000 × 12 months", "₹3,60,000"], ["Less property tax paid", "−₹20,000"], ["Net annual value", "₹3,40,000"],
        ["Less 30%", "−₹1,02,000"], ["Less loan interest", "−₹2,00,000"], ["Income from house property", "₹38,000"]])
    rules = _rules(ui, [
        ["Annual value", "The higher of what the home could fetch and the rent you get or are owed (section 21(1))"],
        ["Vacancy", "Let but empty for part of the year, and the rent is lower than it could fetch: the annual value is the rent you got (21(2))"],
        ["Property tax", "Taken off the annual value if you paid it in the year (21(3))"],
        ["30%", "Of the annual value after property tax, whatever you spend on repairs (22(1)(a))"],
        ["Interest", "In full for a let-out home, in both regimes. Interest paid before completion: five equal parts (22(1)(c))"],
        ["Loss, old regime", "Up to ₹2 lakh a year against other income; the rest carries forward 8 years against house property income (109, 110)"],
        ["Loss, new regime", "No set-off against other income (202(2))"],
        ["TDS", "Tenant who is an individual or HUF: 2% if the rent is more than ₹50,000 a month. Company, firm or audited tenant: 10% for a building (section 393, Table 2)"]])
    return dict(
        slug="rental-income-tax-calculator",
        group="money", also=["family"],
        order=30,
        name="Rental income tax calculator",
        blurb="Tax on rent from a let-out home: the 30% deduction, property tax, loan interest, a loss, co-owners and TDS, in both regimes.",
        keywords=["rent", "rental income", "house property", "landlord", "30% deduction", "let out", "tds on rent", "194ib", "vacancy", "municipal tax"],
        h1="Rental income tax calculator",
        lede="Enter the rent and what you pay on a home you let out. You get the income or loss from house property, how much of a loss you can use now, "
             "the TDS your tenant may cut and the tax you pay in the old and new regimes.",
        form=form, css=CSS,
        script="t/rent-let.js",
        example={"rent": "30000", "mtax": "20000", "int": "200000", "salary": "1500000"},
        next=[("multiple-properties-tax-calculator", "Tax on more than one house"), ("home-loan-tax-calculator", "Home loan tax benefit"), ("old-vs-new", "Old regime or new?"),
              ("letting-income-head-checker", "Let it furnished or with machinery? Check the head of income", "en"),  # round-65 letting-income-head-checker
              ("unsold-property-rent-value-calculator", "Builder with unsold flats? Their rent value", "en")],  # round-65 unsold-property-rent-value-calculator
        related=["30-percent-deduction-on-rent", "municipal-taxes-on-a-rented-home", "interest-on-a-let-out-home",
                 "house-property-loss-against-salary", "arrears-and-unrealised-rent", "co-own-a-rental", "pre-construction-interest"],
        sections=[
            ("How it works", ui.steps([
                ("Find the annual value", "It is the higher of what the home could fetch and the rent you get. If it stood empty for part of the year and the rent fell below what it could fetch, it is the rent you got."),
                ("Take off property tax", "Municipal tax you paid in the year comes off. Tax your tenant pays does not."),
                ("Take 30%", "Of what is left, for repairs and upkeep. You need no bills."),
                ("Take off the interest", "All the interest on a loan for the home, with no cap. Pre-completion interest comes in five parts."),
                ("Tax what remains", "A profit is added to your other income. A loss is set off up to ₹2 lakh in the old regime, and not at all in the new.")])),
            ("A worked example", "<p>You let a flat for ₹30,000 a month all year, pay ₹20,000 property tax and ₹2,00,000 loan interest.</p>" + example_tbl +
             "<p>The ₹38,000 is added to your other income. Without the interest, the income would be ₹2,38,000.</p>"),
            ("The rules", rules),
            ("Common mistakes", ui.bullets([
                "<b>Deducting repairs on top of the 30%.</b> The 30% is the whole allowance for repairs, rent collection and upkeep.",
                "<b>Deducting property tax your tenant paid.</b> Only tax paid by you, the owner, counts.",
                "<b>Leaving the rent out because of TDS.</b> Report the full rent, then claim the TDS as credit from Form 26AS.",
                "<b>Expecting a loss to cut your salary tax in the new regime.</b> It cannot, and you lose it for good. If the loss is large, compare with the "
                + ui.tool("old-vs-new", "old vs new regime calculator") + ".",
                "<b>Forgetting the interest paid before the home was finished.</b> It comes in five equal parts from the year of completion."])),
            ("Questions", ui.faq([
                ("Is the home’s rent taxed if it is empty?", "A home that is let out and empty for part of the year is taxed on the rent you got. A home that is not let at all is taxed on what it could fetch, unless it is one of two you treat as self-occupied. See the "
                 + ui.tool("multiple-properties-tax-calculator", "multiple properties calculator") + "."),
                ("What if my tenant doesn’t pay?", "Rent you could not realise is left out if the rules’ conditions are met, such as the tenant having left, your steps to recover it and no prospect of recovering it. If you get it later, it is taxed that year, less 30%. Keep records and check with a chartered accountant."),
                ("Does the tenant have to cut tax?", "An individual or HUF tenant who is not audited cuts 2% when rent is more than ₹50,000 a month, and a company or firm cuts 10% for a building, under section 393. The tenant files the TDS; you claim credit. A tenant who should have cut it and did not is not a reason to leave the rent out."),
                ("Can my spouse and I split the rent?", "Only if the deed shows each owner’s share and each paid for their share from their own money. Money you gave your spouse to buy the share is clubbed with you. See "
                 + ui.tool("home-loan-tax-calculator", "the home loan tax calculator") + " for a joint loan."),
                ("Do I get HRA and rent from the same home?", "No, HRA is for rent you pay on a home you do not own. See the " + ui.tool("hra-calculator", "HRA calculator") + "."),
            ])),
        ],
        assume="The rent is taxed as house property income. The calculator assumes the home is residential and let for a full tax year unless you enter fewer months, that you own it, "
               "and that the 2% or 10% TDS rate depends on the kind of tenant. Interest paid abroad, a business use of the home and rent in kind are left out.",
        sources=[ACT, ACT_GAZ, FINACT, SETOFF, EFILE],
        verified=VERIFIED,
        empty="Enter the rent you get each month.",
    )


# ------------------------------------------------------------------------------------------ several homes
def _multi(ui):
    fld, seg = ui.fld, ui.seg
    rows = ui.rep("p", "Your homes", (
        fld("name_{i}", "Name", "For example Pune flat", "Home", kind="text")
        + seg("kind_{i}", "How you use it", [("self", "I live in it"), ("let", "Let out"), ("vac", "Empty")])
        + fld("exp_{i}", "Rent it could fetch in a year", "Let-out homes: only if more than the rent. Others: what it would fetch if let", "3,00,000")
        + fld("act_{i}", "Rent received in a year", "Let-out homes only")
        + fld("vac_{i}", "Months it stood empty", "Let-out homes only", dec=True)
        + fld("mtax_{i}", "Property tax paid", "Counts only if the home is taxed on rent")
        + fld("int_{i}", "Loan interest this year", "")
        + fld("pre_{i}", "Pre-completion interest, this year’s one fifth", "From the year the home is finished, for five years")
        + ui.chk("cap30_{i}", "Interest limit is ₹30,000", "For repairs, or a home finished more than five years after you borrowed")),
        label="Home", add="Add a home", least=1, most=10,
        note="Add every home you own. Up to two of those you live in or that are empty can be taken at nil value.")
    form = (rows
            + ui.opt("Your other income, to work out the tax",
                     fld("salary", "Gross salary a year", "", "15,00,000", p="salary")
                     + fld("other", "Other income a year", "Interest and other income taxed at slab rates")
                     + fld("ded", "Old-regime deductions", "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only")
                     + fld("age", "Your age on 31 March 2027", "", "30", p="age")))
    return dict(
        slug="multiple-properties-tax-calculator",
        group="money", also=["family"],
        order=31,
        name="Multiple properties tax calculator",
        blurb="Own several homes? See which two to treat as self-occupied to pay the least tax, and the tax on the rest, in both regimes.",
        keywords=["two houses", "second house", "third house", "deemed let out", "notional rent", "self occupied", "multiple houses", "more than one property"],
        h1="Multiple properties tax calculator",
        lede="Add your homes. Up to two can be taken as self-occupied, with no tax on a notional rent. The rest are taxed on the rent they could fetch. "
             "This tries every choice and shows the cheapest in each regime.",
        form=form, css=CSS,
        script="t/rent-multi.js",
        example={"kind_1": "self", "exp_1": "300000", "int_1": "150000", "name_1": "Pune flat",
                 "kind_2": "self", "exp_2": "240000", "int_2": "120000", "name_2": "Hometown house",
                 "kind_3": "vac", "exp_3": "360000", "int_3": "100000", "name_3": "Goa flat", "salary": "2500000"},
        related=["two-self-occupied-homes", "30-percent-deduction-on-rent", "interest-on-a-let-out-home", "house-property-loss-against-salary",
                 "home-loan-interest-24b", "co-own-a-rental", "arrears-and-unrealised-rent"],
        sections=[
            ("How it works", ui.steps([
                ("Pick the homes that can be self-occupied", "A home you live in, or cannot live in for any reason, such as a home in another city. A home let at any time in the year cannot be one."),
                ("Try every choice", "Up to two homes at nil value, in each regime. The rest are taxed on the higher of the rent it could fetch and the rent received, less property tax, 30% and interest."),
                ("Cap the interest", "On self-occupied homes the old regime allows ₹2 lakh of interest in all, or ₹30,000 for a home with a loan for repairs or finished late. The new regime allows none."),
                ("Compare the tax", "Through the tax engine, with your other income, in both regimes.")])),
            ("The rules", _rules(ui, [
                ["Two homes", "At most two homes you specify get a nil annual value (section 21(6) and (7))"],
                ["Not for let homes", "Not if the home is let at any time in the year, or gives you another benefit"],
                ["Other homes", "Deemed let out: the annual value is what it could fetch"],
                ["Interest, self-occupied", "₹2 lakh in all (₹30,000 in the cases above), old regime only (22(2), 22(5), 202(2))"],
                ["Interest, let out", "In full, no cap. Pre-completion interest is also in full, in five parts"],
                ["Loss", "House property losses net off across your homes; up to ₹2 lakh then goes against other income in the old regime, none in the new"]])),
            ("Common mistakes", ui.bullets([
                "<b>Treating a third home as free of tax because it is empty.</b> It is taxed on what it could fetch.",
                "<b>Counting a home that was let for a month as self-occupied.</b> Letting it at any time in the year takes it out.",
                "<b>Claiming ₹2 lakh of interest for each home.</b> The ₹2 lakh covers all your self-occupied homes together.",
                "<b>Forgetting that it is your choice each year.</b> You can pick different homes in a later year."])),
            ("Questions", ui.faq([
                ("Why not treat all my homes as self-occupied?", "Only two can be. The others are taxed on a notional rent even if nobody lives there."),
                ("Can a deemed let-out home save me tax?", "Sometimes. In the old regime, its full interest can make a loss that cuts your other income by up to ₹2 lakh, more than the capped interest on a self-occupied home. The calculator tries this."),
                ("What rent should I enter for an empty home?", "What it could reasonably fetch each year. A comparable rent in the area, or the municipal valuation, is a fair guide. Keep a note of how you chose it."),
                ("Where is the single home case?", "Use the " + ui.tool("rental-income-tax-calculator", "rental income tax calculator") + " for one let-out home, and the "
                 + ui.tool("home-loan-tax-calculator", "home loan tax calculator") + " for a home you live in.")])),
        ],
        assume="Each home is owned by you alone. Property tax is counted only for homes taxed on rent. The expected rent you enter is taken as the rent it could fetch. "
               "A home you tick as let out cannot be self-occupied, even if it was let for a short time.",
        next=[("rent-arrears-calculator", "Tax on rent arrears received late"),  # round-64 rent-arrears-calculator
              ("letting-income-head-checker", "Is the rent house property, business or other income?", "en"),  # round-65 letting-income-head-checker
              ("vacancy-and-unpaid-rent-checker", "A home empty or the rent unpaid? The annual value", "en"),  # round-77 rent pages
              ("unsold-property-rent-value-calculator", "Builder or dealer? Unsold flats held as stock", "en")],  # round-65 unsold-property-rent-value-calculator
        sources=[ACT, ACT_GAZ, FINACT, EFILE],
        verified=VERIFIED,
        empty="Add your homes and what each could fetch in rent.",
    )
