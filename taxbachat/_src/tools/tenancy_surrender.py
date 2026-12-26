"""Tenancy surrender compensation calculator: tax on money received for giving up a rented flat, shop or office (a
pagdi-style surrender). It works out the cost the Act allows (often nil), whether the gain is short-term or long-term,
the gain and the extra tax through TB.tax (static/t/prop-lib.js), and points to the reinvestment exemption.
English only (owner, 26 Dec 2026). Script: static/t/tenancy-surrender.js. Tests: tests/tenancy_surrender.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 2(109) (Gazette pages 22 to 23): "transfer" in relation to a capital asset includes "(a) the sale, exchange
    or relinquishment of the asset; or (b) the extinguishment of any rights therein".
  - section 2(22)(a) (page 5): a capital asset is "property of any kind held by an assessee".
  - section 67(1) (page 104): the gain is income "of the tax year in which the transfer took place".
  - section 72(1) (page 117): full value of the consideration less "(a) expenditure incurred wholly and exclusively in
    connection with such transfer; and (b) the cost of acquisition of the asset and the cost of any improvement thereto."
  - section 73(1) Table Sl. No. 1 (pages 118 to 119): gift, will, succession, inheritance or devolution and the other
    listed modes; section 2(101)(c)(B)(I) (page 20): the previous owner's holding period "shall be included".
  - section 90 (heading "Meaning of 'adjusted', 'cost of improvement' and 'cost of acquisition'"), sub-section (3)
    (pages 134 to 135): for sections 72 and 73, "cost of acquisition" of a capital asset (being goodwill ... "or tenancy
    rights" ... "or any other right") means "(a) the purchase price, if acquisition of such asset by the assessee is by
    purchase from the previous owner; and (b) the purchase price for the previous owner, in the case covered in section
    73 (Table: Sl. No. 1), where such asset was acquired by purchase by the previous owner ...; and (c) nil, in any
    other case."
  - section 90(1)(a) (page 134): "cost of improvement" of goodwill, a right to manufacture or carry on business "or any
    other right, shall be taken to be nil" (read here as reaching tenancy rights; hedged on the page).
  - section 90(9) (page 136): the 1 April 2001 value option is for "any other capital asset" (read here as not reaching
    tenancy rights, whose cost section 90(3) fixes; hedged).
  - section 2(101)(a) (same Gazette page as 2(101)(c)): short-term if held "for not more than twenty-four months".
  - section 197(1) and (3) (pages 221 to 222): long-term gains "at the rate of 12.5%" (read from static/tax.js SPECIAL
    ltcg112); the 20% indexation choice is only for "land or building, or both" acquired before 23 July 2024.
  - section 86(1) (page 130, old 54F): "any long-term capital asset, not being a residential house" and "one
    residential house in India"; section 85(1) (page 129, old 54EC): bonds only for "land or building, or both".
  - Finance Act, 2026 (egazette 271439): section 35 amends only clauses (32) and (40) of section 2; sections 67, 72,
    73, 85, 86, 90 and 197 are not amended.
Not confirmed, hedged on the page: whether pagdi paid to the landlord (not to an outgoing tenant) is a "purchase from
the previous owner" (the page counts it, with a warning); whether section 90(1)(a)'s "any other right" puts the cost of
doing up the premises at nil; the day the transfer happens for a surrender; whether section 86 can be claimed (the
page points to the exemption planner, it does not work it out); TDS by the payer for a non-resident. Old numbers:
55(2)(a) for 90(3), 2(47) for 2(109), 54F for 86, 54EC for 85 are the usual mapping; the 1961 text was not re-read.
"""

from taxjs import F

VERIFIED = "2026-12-26"
LTR = f"{F.special['ltcg112'] * 100:g}%"
SLUG = "tenancy-surrender-compensation-calculator"

ACT = ("Income-tax Act, 2025: section 90(3) cost of tenancy rights, Gazette pages 134 to 135; 90(1)(a) and 90(9), pages "
       "134 and 136; 2(109) transfer, pages 22 to 23; 2(101), page 20; 67(1), page 104; 72(1), page 117; 73(1) Table "
       "Sl. No. 1, pages 118 to 119; 85 and 86, pages 129 to 130; 197(1) and (3), pages 221 to 222",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 35 amends only clauses (32) and (40) of section 2; sections 67, 72, 73, 85, 86, 90 and "
      "197 are not amended", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = ".tsc .seg button{white-space:normal;height:auto;min-height:40px;padding-block:6px;padding-inline:8px;line-height:1.25}"


def tools(ui):
    from tools.property import _person
    fs, seg, fld, date = ui.fs, ui.seg, ui.fld, ui.date
    form = ('<div class="tsc">'
            + fs("The tenancy you are giving up",
                 seg("prem", "What it is", [("home", "A flat or house I rent"), ("shop", "A shop or office I rent")])
                 + date("sdate", "Date you give it up", "The day you sign the surrender or hand over the keys, "
                        "whichever comes first")
                 + fld("amt", "Money you receive for giving it up", "From the landlord, a developer or the next tenant. "
                       "Leave out the refund of your own security deposit", "40,00,000")
                 + fld("exp", "Your expenses on the surrender", "Brokerage, lawyer’s fees, stamp duty you pay on the "
                       "surrender deed", "0"))
            + fs("How you got the tenancy",
                 seg("acq", "How you got it",
                     [("buy", "Paid for it (pagdi or to the old tenant)"), ("inh", "Inherited or gifted"),
                      ("nil", "Just rented it, paid nothing extra")],
                     "A security deposit you get back is not a payment for the tenancy")
                 + seg("prev", "How the previous tenant got it", [("buy", "Paid for it"), ("nil", "Paid nothing extra")],
                       "Only if you inherited it or got it as a gift: the person you got it from, or the last one "
                       "before them who paid or rented it")
                 + date("tdate", "Date the tenancy started", "Your own start date. Inherited or gifted: the date the "
                        "previous tenant got it")
                 + fld("price", "What was paid for it", "The pagdi or price paid. Inherited or gifted: what the "
                       "previous tenant paid", "5,00,000"))
            + fs("What you plan to do with the money",
                 seg("plan", "Reinvesting it", [("none", "No plan yet"), ("house", "Buy or build a house")]))
            + _person(ui)
            + "</div>")
    return [dict(
        slug=SLUG,
        group="invest", also=["money"], order=41,
        who=["home", "inv", "senior"],
        name="Tax on money for giving up a tenancy (pagdi)",
        blurb="Your landlord or a developer pays you to give up a rented flat or shop? See the cost allowed, short or "
              "long term, the gain and the tax.",
        keywords=["tenancy surrender compensation", "pagdi tax", "pagdi flat sale tax", "tenancy rights capital gain",
                  "surrender of tenancy rights", "compensation for vacating flat tax", "tenant compensation tax",
                  "redevelopment tenant compensation", "55(2)(a)", "section 90(3)", "cost of tenancy rights nil",
                  "pagdi system capital gains"],
        h1="Tax on money for giving up a tenancy (pagdi)",
        title="Tenancy surrender compensation: capital gains on pagdi and tenancy rights",
        desc="Paid to give up a rented flat or shop? See the cost the Act allows for tenancy rights (often nil), short or "
             "long term, the gain and the tax.",
        lede="Giving up a tenancy for money is a transfer of a capital asset, so the money is a capital gain. The cost "
             "you can deduct is what was paid for the tenancy, and nil if nothing was. Say how you got the tenancy, the "
             "dates and the amounts to see the gain, whether it is short-term or long-term, and the extra tax.",
        form=form,
        script="t/tenancy-surrender.js",
        scripts=["t/cii.js", "t/prop-lib.js"],
        layout="stack",
        css=CSS,
        example={"prem": "home", "sdate": "2026-09-15", "amt": "4000000", "exp": "50000", "acq": "buy",
                 "tdate": "1998-06-01", "price": "500000", "plan": "none", "salary": "1500000", "res": "res",
                 "regime": "new"},
        empty="Enter the date you give up the tenancy and the money you receive.",
        out_title="Tax on the surrender",
        related=["long-term-holding-periods", "carry-forward-losses"],
        next=[("capital-gains-exemption-calculator", "Save the tax by buying a house (section 86, old 54F)"),
              ("inherited-gifted-asset-cost-finder", "Inherited or gifted? The previous owner’s cost and date"),
              ("capital-gain-type-finder", "Is my gain short-term or long-term?"),
              ("property-capital-gains-calculator", "Selling a flat you own instead? Property capital gains"),
              ("rent-tds-calculator", "Still paying rent? TDS on rent"),
              ("advance-tax-calculator", "Advance tax on the gain")],
        assume="Information, not advice. For a resident or non-resident individual who gives up a tenancy in tax year "
               "2026-27 (1 April 2026 to 31 March 2027) for money. The money, the dates and what was paid come from your "
               "answers. A refund of your own deposit is left out. Nothing is added for doing up the premises. Tax is the "
               "extra tax the gain adds to your other income, with cess, from this site’s tax tables. A loss is shown, "
               "not set off. A new flat given instead of money is not worked out.",
        sections=[
            ("The rule", ui.bullets([
                "A tenancy right is property, so it is a capital asset (section 2(22) of the Income-tax Act, 2025). "
                "Giving it up is a transfer: the Act counts the “relinquishment of the asset” and the “extinguishment of "
                "any rights therein” (section 2(109), the old 2(47)).",
                "The gain is the money less your expenses on the surrender and the cost of the tenancy (section 72(1)), "
                "taxed in the tax year you give it up (section 67(1)).",
                "The cost of tenancy rights is fixed by section 90(3) (the old 55(2)(a)): the purchase price if you bought "
                "it from the previous owner; if it came to you by gift, will or inheritance, the price the previous owner "
                "paid, if they bought it; and “nil, in any other case”.",
                "Held more than 24 months: long-term, taxed at " + LTR + " (section 197). Otherwise short-term, at your "
                "slab rates (section 2(101)). A tenancy you inherited counts the previous tenant’s time too.",
                "No indexation: the choice of 20% with indexation in section 197(3) is for land or buildings only.",
            ])),
            ("Points the Act leaves open", ui.bullets([
                "<b>Pagdi paid to the landlord.</b> Section 90(3) speaks of a “purchase from the previous owner”. This page "
                "counts pagdi paid to the landlord to get the tenancy as the purchase price, and says so; ask a chartered "
                "accountant before you rely on it.",
                "<b>Doing up the premises.</b> Section 90(1)(a) sets the cost of improvement of “any other right” at nil. "
                "This page reads that as covering tenancy rights and adds nothing for it.",
                "<b>The 1 April 2001 value.</b> The option to use the value on 1 April 2001 (section 90(9)) is for “any "
                "other capital asset”; this page reads section 90(3) as fixing the cost of tenancy rights instead, so it "
                "does not offer that option.",
                "<b>The day of transfer.</b> The Act does not say which day a surrender happens. Use the day you sign the "
                "surrender or hand over the keys, whichever is first, and check it if it is near the 24-month line or "
                "31 March.",
                "<b>Saving the tax.</b> Section 86 (the old 54F) exempts gains on “any long-term capital asset, not being "
                "a residential house” put into a new house in India. Whether a tenancy right counts as a residential "
                "house is not settled by the Act’s text: this page does not work out the exemption. Bonds under section "
                "85 (the old 54EC) are for land or buildings only.",
            ])),
            ("A worked example", "<p>Meena’s father bought the tenancy of a Mumbai flat from the old tenant for ₹5,00,000 "
             "in June 1998. She is giving it up on 15 September 2026 for ₹40,00,000 from a developer, and pays "
             "₹50,000 in fees. Bought by her, the cost is ₹5,00,000, so the gain is ₹34,50,000. She held it more than "
             "24 months, so it is long-term, at " + LTR + " with no indexation. Enter her figures to see the tax.</p>"),
            ("Questions", ui.faq([
                ("I paid nothing for the tenancy. Is the whole amount taxed?", "Yes, less your expenses on the "
                 "surrender: the cost is “nil, in any other case” (section 90(3)(c)). Rent and a refundable deposit are "
                 "not a price paid for the tenancy."),
                ("I inherited the tenancy from my father. What is my cost?", "What your father paid for it, if he bought "
                 "it; nil if he simply rented it. His years count towards your holding period. For a longer chain of "
                 "gifts and inheritances, the "
                 + ui.tool("inherited-gifted-asset-cost-finder", "inherited or gifted asset cost finder")
                 + " finds the previous owner."),
                ("The landlord is refunding my deposit too. Is that taxed?", "This page treats the refund of your own "
                 "deposit as your money coming back, not as a price for giving up the tenancy, so leave it out."),
                ("The developer is giving me a new flat, not money.", "That case is not worked out here. The new flat is "
                 "consideration too; ask a chartered accountant how to value it."),
                ("Can I save the tax by buying a house?", "Possibly, under section 86 (the old 54F), if the gain is "
                 "long-term. Try the " + ui.tool("capital-gains-exemption-calculator", "capital gains exemption planner")
                 + " and ask a chartered accountant whether it applies to a tenancy right."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA],
        verified=VERIFIED,
    )]
