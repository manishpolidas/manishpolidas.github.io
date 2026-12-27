"""Letting income head checker: is rent or hire income from a building, furniture, machinery or plant taxed as income
from house property, business income or income from other sources? It names the head, the deductions that head allows
and the calculator to use, and, if figures are given, the income under each head. English only (owner, 26 Dec 2026).
Script: static/t/letting-head.js. Tests: tests/letting_head.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620, local copy):
  - section 13 (Gazette page 36): the five heads: "(a) Salaries; (b) Income from house property; (c) Profits and gains
    of business or profession; (d) Capital gains; and (e) Income from other sources."
  - section 20(1) (page 46): "The annual value of property consisting of any buildings or lands appurtenant thereto,
    owned by the assessee shall be chargeable to income-tax under the head 'Income from house property'." 20(2)
    (page 47): "The provisions of sub-section (1) shall not apply to such portions of the property, as the assessee may
    occupy for his business or profession, the profits of which are chargeable to income-tax."
  - section 22(1)(a) and (b) (page 47): "30% of the annual value as determined under section 21"; interest on borrowed
    capital.
  - section 26(2)(a) (page 49): business income includes "the profits and gains of any business or profession carried on
    by the assessee at any time during the tax year". 26(4) (page 50): "Any income from letting out of a residential
    house or a part of it by the owner shall not be included in income under sub-section (1) and shall be chargeable
    only under the head 'Income from house property'."
  - section 28(1) (page 50): (a) insurance premium, (b) "land revenue, local rates or municipal taxes paid", (d) current
    repairs to premises; 28(2): a fair proportionate part where not wholly used for the purpose.
  - section 33(1)(a) (page 55): depreciation of "buildings, machinery, plant or furniture, being tangible assets".
  - section 92(1) (page 137): income "not chargeable to income-tax under any of the heads specified in section 13(a)
    to (d)" is income from other sources. 92(2)(f) and (g) (page 138): "(f) any income from machinery, plant or
    furniture belonging to the assessee and let on hire, if the income is not chargeable to income-tax under the head
    'Profits and gains of business or profession'; (g) any income from letting on hire of machinery, plant or
    furniture, belonging to the assessee and also buildings, where the letting of the buildings is inseparable from
    the letting of such machinery, plant or furniture, if the income is not chargeable to income-tax under the head
    'Profits and gains of business or profession'".
  - section 93(1)(c) (page 141): "for income of the nature referred to in section 92(2)(f) and (g), so far as may be,
    an amount as per section 28(1)(a), (b), (d), section 33, and subject to the provisions of section 28(2)"; 93(1)(e)
    (page 142): "any other expenditure (not being in the nature of capital expenditure) laid out or expended wholly and
    exclusively for making or earning such income".
  - Finance Act, 2026 (egazette 271439): section 44 substitutes only 93(1)(a) and 93(2); section 38 amends 22(2) and
    section 37 amends 21; sections 13, 20, 26, 28, 33 and 92 are not amended.
Not confirmed, hedged on the page: (a) whether letting a commercial building is a business (the Act's words charge
the annual value of an owned building under house property; under the old Act courts sometimes accepted business
income where letting was the main business); (b) a residential house let together with furniture that cannot be
separated: section 26(4) says house property only, section 92(2)(g) says other sources; the page shows both and calls
it unsettled; (c) whether a homestay or service apartment with services is "letting out of a residential house";
(d) sub-letting by a tenant is put under other sources on the words of 20(1) and 92(1); (e) interest on a loan for
an asset let under 92(2) is shown as allowed under 93(1)(e).
"""

VERIFIED = "2026-12-26"
SLUG = "letting-income-head-checker"

ACT = ("Income-tax Act, 2025: section 13 heads of income, Gazette page 36; sections 20 and 22(1), pages 46 to 47; "
       "26(2) and 26(4), pages 49 to 50; 28, page 50; 33, page 55; 92(1) and 92(2)(f) and (g), pages 137 to 138; "
       "93(1)(c) and (e), pages 141 to 142",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 44: substitutes section 93(1)(a) and 93(2) only; sections 13, 20, 26 and 92 not amended",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
EFILE = ("e-Filing portal: income from house property and other sources in the ITR",
         "https://www.incometax.gov.in/iec/foportal/help/individual/return-applicable-1")

CSS = ".lih .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"


def tools(ui):
    fs, seg, fld, chk, opt = ui.fs, ui.seg, ui.fld, ui.chk, ui.opt
    form = ('<div class="lih">'
            + fs("What you let",
                 seg("what", "What is let",
                     [("bldg", "A building only"), ("fx", "A building with furniture, machinery or plant"),
                      ("plant", "Furniture, machinery or plant only")],
                     "A building with only its usual fittings (fans, lights, a built-in kitchen) is a building only")
                 + seg("kind", "The building",
                       [("res", "A residential house or flat"), ("com", "A shop, office, warehouse, factory or hall")],
                       "Skip if you let no building")
                 + seg("own", "Who owns it",
                       [("own", "I own it"), ("sub", "I rent it myself and sublet it")])
                 + seg("sep", "Could the building be let without the furniture, machinery or plant?",
                       [("sep", "Yes: they are separate, or have their own rent"),
                        ("insep", "No: the tenant takes them together or not at all")],
                       "Only for a building let with furniture, machinery or plant. Example of inseparable: a factory let "
                       "with the machinery fixed in it"))
            + fs("How you run it",
                 seg("biz", "Is letting your business?",
                     [("no", "No: I let it and collect the rent"),
                      ("yes", "Yes: I run it as a business, with staff and services")],
                     "For example a business centre, co-working space or equipment hire business")
                 + chk("ownuse", "I also use part of the building for my own business or profession"))
            + opt("Your figures for the year, to see the income",
                  fld("rent", "Rent or hire charges for the year", "Everything the tenant pays you", "3,60,000")
                  + fld("frent", "Of which for the furniture, machinery or plant",
                        "Only if it is charged or can be split separately")
                  + fld("mtax", "Municipal tax on the building, paid by you")
                  + fld("int", "Interest on a loan for what you let")
                  + fld("paid", "Rent you pay for it", "Only if you sublet")
                  + fld("bdep", "Depreciation on the building", "Counts only where the rent is not house property")
                  + fld("fdep", "Depreciation on the furniture, machinery or plant")
                  + fld("rep", "Insurance and current repairs", "Counts only where the rent is not house property"))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="money", also=["business", "filing"], order=33,
        who=["landlord", "biz", "home"],
        name="Is my rent house property, business or other income?",
        blurb="Let a building, a furnished flat, a factory with machinery or just equipment? See the head of income, "
              "its deductions and the calculator to use.",
        keywords=["letting income head", "rent house property or business", "furnished house rent tax",
                  "hire of machinery income", "composite rent", "inseparable letting", "sublet income tax",
                  "income from other sources rent", "92(2)(g)", "26(4)", "business centre rent", "plant on hire"],
        h1="Is my rent house property, business or other income?",
        title="Rent or hire income: house property, business or other sources?",
        desc="Letting a building, a furnished flat, a factory with machinery or equipment? See the head of income, its "
             "deductions and which calculator to use.",
        lede="Rent from a building you own is usually income from house property. Hire charges for furniture, machinery "
             "or plant are income from other sources, unless hiring them out is your business, and so is rent for a "
             "building that can't be let without them. Answer a few questions to see the head, what you can deduct "
             "under it and the calculator to use.",
        form=form,
        script="t/letting-head.js",
        layout="stack",
        css=CSS,
        example={"what": "fx", "kind": "com", "own": "own", "sep": "insep", "biz": "no", "rent": "1200000",
                 "mtax": "60000", "bdep": "150000", "fdep": "200000", "rep": "40000"},
        empty="Pick what you let.",
        out_title="The head of income, tax year 2026-27",
        related=["30-percent-deduction-on-rent", "municipal-taxes-on-a-rented-home", "interest-on-a-let-out-home",
                 "co-own-a-rental"],
        next=[("rental-income-tax-calculator", "Rental income tax calculator"),
              ("income-heads-finder", "Income heads finder"),
              ("multiple-properties-tax-calculator", "Tax on more than one house"),
              ("business-expense-calculator", "Business expenses and depreciation"),
              ("let-out-coowner-rent-splitter", "Own it jointly? What each owner reports", "en"),  # round-77 rent pages
              ("vacancy-and-unpaid-rent-checker", "Empty months or unpaid rent? The annual value", "en")],  # round-77 rent pages
        assume="Information, not advice. For tax year 2026-27 under the Income-tax Act, 2025. Whether letting is a "
               "business and whether a building can be let without its furniture or machinery are questions of fact "
               "that this page takes from your answers. The figures show the income under each head, not the tax; "
               "the annual value of a building is taken as the rent you enter.",
        sections=[
            ("The rule", ui.bullets([
                "Every income falls under one of five heads: salaries, house property, business or profession, capital "
                "gains, and other sources (section 13 of the Income-tax Act, 2025).",
                "The annual value of a building you own is taxed as income from house property (section 20(1)). You "
                "get 30% off for upkeep and the interest on a loan (section 22), and nothing else.",
                "Letting a residential house or flat by its owner is never business income: it is taxed only as house "
                "property (section 26(4)).",
                "Hire charges for furniture, machinery or plant you own are income from other sources, unless they "
                "are business income (section 92(2)(f)).",
                "A building let together with furniture, machinery or plant, where the building can’t be let without "
                "them, is also income from other sources, unless it is business income (section 92(2)(g)).",
                "Under other sources you deduct insurance, municipal tax, current repairs and depreciation, and a fair "
                "share only where an asset is partly used for it (section 93(1)(c), which applies sections 28 and 33).",
                "The part of a building you use for your own business or profession has no house property income "
                "(section 20(2)); its costs go in the business accounts.",
            ])),
            ("Common cases", ui.table(["What you let", "Usual head", "Use"], [
                ["Your flat or house, empty or with fans and lights", "House property",
                 ui.tool("rental-income-tax-calculator", "rental income tax calculator")],
                ["Your shop or office, rent only", "House property",
                 ui.tool("rental-income-tax-calculator", "rental income tax calculator")],
                ["Furnished flat, furniture with its own rent", "House property for the flat; other sources for the "
                 "furniture", "Both: split the rent"],
                ["Factory with machinery fixed in it, one rent", "Other sources (business if hiring is your business)",
                 ui.tool("income-tax-calculator", "income tax calculator") + ", as other income"],
                ["Tractor, generator, scaffolding or other equipment hired out", "Other sources, or business if it is "
                 "your business", ui.tool("business-expense-calculator", "business expense calculator")],
                ["A flat you rent and sublet", "Other sources (you don’t own it)",
                 ui.tool("income-tax-calculator", "income tax calculator") + ", as other income"],
            ])),
            ("Grey areas", ui.bullets([
                "<b>A commercial building let as a business.</b> The Act charges the annual value of a building you own "
                "as house property. Under the old Act, courts sometimes treated such rent as business income, for "
                "example where letting property was the main business of a company and it gave real services. Which "
                "applies to you is a question of fact: ask a chartered accountant.",
                "<b>A furnished house that can’t be let without the furniture.</b> Section 26(4) says rent from letting "
                "a residential house by its owner is house property only, while section 92(2)(g) puts inseparable "
                "lettings under other sources. This page shows both and calls it unsettled. A separate rent for the "
                "furniture in the agreement avoids the question.",
                "<b>Homestays and service apartments.</b> Meals, cleaning and staff look like a business, but section "
                "26(4) speaks of any letting of a residential house by its owner. Whether it covers these is not settled.",
                "<b>Subletting.</b> You don’t own the property, so it is not house property; this page puts it under "
                "other sources unless it is your business, and deducts the rent you pay.",
            ])),
            ("A worked example", "<p>Ravi lets his factory shed with the machinery fixed in it for ₹12,00,000 a year. "
             "The tenant would not take the shed without the machines, so the letting is inseparable and the rent is "
             "income from other sources (section 92(2)(g)). He deducts municipal tax of ₹60,000, depreciation of "
             "₹1,50,000 on the shed and ₹2,00,000 on the machines, and ₹40,000 of insurance and repairs: ₹7,50,000 is "
             "his income from other sources. Had he let the shed alone, it would be house property, with 30% off "
             "instead of depreciation and repairs.</p>"),
            ("Questions", ui.faq([
                ("Does the head matter if the tax rate is the same?", "Yes. Each head has its own deductions: 30% for "
                 "house property, actual costs and depreciation for other sources and business. Losses are set off "
                 "by head, and business income can change your ITR form. See the "
                 + ui.tool("income-heads-finder", "income heads finder") + "."),
                ("I let my flat with furniture for one rent. Which head?", "If the flat could be let without the "
                 "furniture, the flat’s share of the rent is house property and the furniture’s share is other sources. "
                 "Split the rent in the agreement. If it truly can’t be let without it, the law is unsettled; see above."),
                ("I have several houses. Does this change?", "No, each let house is house property. To choose which "
                 "homes to treat as self-occupied, use the "
                 + ui.tool("multiple-properties-tax-calculator", "multiple properties tax calculator") + "."),
                ("Is my data sent anywhere?", "No. It runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, EFILE],
        verified=VERIFIED,
    )]
