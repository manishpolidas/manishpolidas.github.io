"""Vacancy and unpaid rent checker (round 77, English only): the annual value when a let property was empty or the tenant
did not pay, rule 21's conditions one by one, and what is taxed if the rent is recovered. The rental income tax
calculator (tools/rental.py) takes the unpaid rent on trust; the rent arrears calculator starts at the recovery.
Script: static/t/vacancy-unpaid.js (it calls the rental calculator). Tests: tests/vacancy_unpaid.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 21(1) (page 47): the higher of "the sum for which it might reasonably be expected to let from year to year"
    and "the actual rent received or receivable by the owner, if the property or any part of it is let".
  - Section 21(2) (page 47): "If the property or any part of it is let and was vacant for the whole or any part of the tax
    year and owing to such vacancy the actual rent received or receivable ... is less than the sum referred to in
    sub-section (1)(a), the annual value of such property shall be deemed to be the amount so received or receivable."
  - Section 21(4) (page 47): "The rent which cannot be realised by the owner shall not be included in computing the actual
    rent received or receivable, subject to the rules".
  - Section 21(6), (7) (page 47): nil value for up to two homes the owner lives in or cannot occupy, not if let.
  - Section 23(1), (3) (page 48): unrealised rent realised later is income of that year, less 30%.
Income-tax Rules, 2026, rule 21: "so proved to be lost and irrecoverable where, - a. the tenancy is bona fide; b. the
defaulting tenant has vacated, or steps have been taken to compel him to vacate the property; c. the defaulting tenant is
not in occupation of any other property of the assessee; and d. the assessee has taken all reasonable steps to institute
legal proceedings for the recovery of the unpaid rent or satisfies the Assessing Officer that legal proceedings would be
futile."
Finance Act, 2026: amends sections 21(5) and 22(2) only (see tools/rent_arrears.py).
Hedged on the page: "owing to such vacancy" when the rent would be lower anyway (both readings shown); a property empty
all year; recovery of rent whose exclusion did not lower the annual value; when the steps must be taken."""
from tools.rent_arrears import RATES, RULES

SLUG = "vacancy-and-unpaid-rent-checker"
VERIFIED = "2026-12-27"

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): annual value, vacancy, unrealised rent "
       "and its later recovery (Gazette pages 47 to 48) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    ch = ("", "Choose")
    form = (
        fs("The property this year",
           fld("rent", "Rent agreed a month", "Blank: the rent it could fetch", "32,000")
           + fld("exp", "Rent it could fetch a month", "What similar homes nearby let for", "28,000")
           + fld("vac", "Months it was empty", "0 to 12, with no tenant", "3", dec=True)
           + seg("vlet", "Had you let it before it fell empty?", [("yes", "Yes"), ("no", "No, never")], "Matters only if it was empty all 12 months")
           + fld("unp", "Rent the tenant did not pay", "For this year’s let months only", "32,000"))
        + fs("The unpaid rent",
             sel("qbona", "Was it a genuine tenancy?", [ch, ("yes", "Yes"), ("no", "No")], "A real tenant on real terms", pick="")
             + sel("qleft", "Has the tenant left?", [ch, ("left", "Yes"), ("steps", "No, I’ve acted"), ("no", "No, not acted")], "Acted: you took steps to make them leave", pick="")
             + sel("qoth", "Is the tenant in another property of yours?", [ch, ("no", "No"), ("yes", "Yes")], pick="")
             + sel("qlegal", "Have you gone to law for the rent?", [ch, ("steps", "Yes"), ("futile", "No, it’s futile"), ("no", "No")], "Yes: you took all reasonable steps to sue. Futile: suing would get you nothing", pick="")
             + sel("qlost", "Can you show the rent is lost for good?", [ch, ("yes", "Yes"), ("no", "No")], "No: you may still get it", pick=""),
             "Skip these if the tenant paid in full.")
        + ui.opt("Property tax, interest and later recovery",
                 fld("mtax", "Property tax you paid this year", "Municipal tax, paid by you")
                 + fld("int", "Loan interest for the year", "On a loan for this property")
                 + fld("rec", "Unpaid rent you may recover later", "To see what would be taxed then")))
    return [dict(
        slug=SLUG, group="money", also=["tax"], order=34,
        who=["landlord", "home"],
        name="Vacancy and unpaid rent checker",
        blurb="Flat empty for months, or a tenant who didn’t pay? See the annual value you are taxed on and which conditions for unpaid rent you meet.",
        keywords=["vacant flat tax", "vacancy allowance", "empty house tax", "unpaid rent", "unrealised rent", "tenant not paying rent",
                  "tenant default tax", "annual value", "rule 21", "rent not received taxable", "notional rent"],
        h1="Vacancy and unpaid rent checker",
        desc=f"Vacancy and unpaid rent checker, FY {ui.TAX_YEAR}: the annual value when a let property was empty or the tenant did "
             "not pay, and the conditions to meet.",
        lede="You can be taxed on rent you never got. Enter the empty months and the unpaid rent to see the annual value, whether you meet each "
             "condition for leaving the unpaid rent out, and what is taxed if you recover it. Nothing leaves your browser.",
        form=form, script="t/vacancy-unpaid.js", scripts=["t/rent-let.js"], data=dict(r=RATES), layout="stack",
        example={"rent": "32000", "exp": "28000", "vac": "3", "vlet": "yes", "unp": "32000", "qbona": "yes", "qleft": "left",
                 "qoth": "no", "qlegal": "steps", "qlost": "yes", "mtax": "12000", "rec": "20000"},
        empty="Enter the rent the property could fetch and the empty months or unpaid rent.",
        out_title="The annual value you are taxed on",
        related=["arrears-and-unrealised-rent", "30-percent-deduction-on-rent", "municipal-taxes-on-a-rented-home"],
        next=[("rent-arrears-calculator", "Got the old rent back? The tax on it"),
              ("let-out-coowner-rent-splitter", "Own it jointly? What each owner reports", "en"),
              ("rental-income-tax-calculator", "Tax on the year’s rent in both regimes"),
              ("rent-agreement-draft-maker", "New tenant? Draft a rent agreement", "en"),  # round-86 rent-agreement-draft-maker
              ("multiple-properties-tax-calculator", "Own more homes? Pick the two to treat as self-occupied"),
              ("tenant-reported-rent-check", "Rent in the AIS does not match what you got?", "en")],  # round-101
        assume=f"Tax year {ui.TAX_YEAR}, one property, owned by you alone and not held as business stock. The rent it could "
               "fetch is your figure: municipal value and rent-control limits are not checked. Property tax is counted only up to the annual value.",
        sections=[
            ("How the annual value is found", ui.steps([
                ("Start with two figures", "The rent the property could fetch in a year, and the rent you received or are owed. The higher one is the annual value "
                 "(section 21 of the Income-tax Act, 2025, old section 23)."),
                ("Empty months", "If it was let, was empty for some or all of the year, and the rent is lower for that reason, the annual value is the rent received or owed."),
                ("Unpaid rent", "Rent you cannot realise is left out of the rent received or owed, but only if the rule’s conditions are met."),
                ("The floor", "With no empty months, leaving unpaid rent out cannot take the annual value below what the property could fetch."),
            ])),
            ("Conditions for unpaid rent", ui.bullets([
                "The tenancy is genuine.",
                "The tenant has left, or you have taken steps to make them leave.",
                "The tenant is not in any other property of yours.",
                "You have taken all reasonable steps to sue for the rent, or you satisfy the Assessing Officer that suing would be futile.",
                "The rent is shown to be lost and cannot be recovered.",
            ]) + "<p>These are from rule 21 of the Income-tax Rules, 2026. The rule does not list papers or say by when the steps must be taken. The agreement, your notices, "
                 "the bank statements and any lawyer’s letter are sensible things to keep.</p>"),
            ("Before you rely on it", ui.bullets([
                "A tenant who is only late is not enough. Rent you still expect to get is counted this year.",
                "An empty property you could live in may be treated as self-occupied, with a nil value, if it was not let at any time in the year. Only two homes can be.",
                "Rent recovered later is taxed in the year you get it, less 30%, even if you have sold the property by then.",
            ])),
            ("Questions", ui.faq([
                ("Do I pay tax on rent my tenant never paid?", "You may. It is counted as rent owed to you unless every condition is met."),
                ("Can I keep the security deposit against the unpaid rent?", "Rent you recover from the deposit has been paid, so enter only what is still unpaid after it."),
                ("Is anything I type sent anywhere?", "No. It stays in this browser; Start again clears it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
