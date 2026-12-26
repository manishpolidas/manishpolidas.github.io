"""Preliminary expenses write-off: the five-year deduction for the costs of setting up or extending a business
(section 44 of the Income-tax Act, 2025, old 35D), and the five equal instalments for amalgamation or demerger costs
and voluntary retirement payments (section 52(1), Table Sl. Nos. 1 and 2, old 35DD and 35DDA). The 5% cap, the
yearly table and the 2026-27 deduction. Script: static/t/prelim-exp.js. English only (round 65).

Rules (local copy of the Act as published in the Gazette, and of the Rules, 2026; read 2026-12-26):
- 44(1), Gazette page 72: "an Indian company or a person (other than a company), who is resident in India", spending
  "(a) before the commencement of its business; or (b) after the commencement of its business, in connection with the
  extension of its undertaking or in connection with its setting up a new unit", is allowed "a deduction of an amount
  equal to one-fifth of such expenditure for each of the five successive tax years beginning with (i) the tax year in
  which the business commences, for clause (a); or (ii) the tax year in which the extension of the undertaking is
  completed or the new unit commences production or operation, for clause (b)".
- 44(2), pages 72 to 73: (a) feasibility report, project report, market or other survey, engineering services;
  (b) legal charges for drafting agreements; (c) for a company only: drafting and printing the Memorandum and Articles,
  registration fees under the Companies Act, 2013, and public issue costs (underwriting commission, brokerage,
  prospectus); (d) other items "as may be prescribed" (none found in the Rules, 2026: rules 27 and 28 only).
- 44(4), page 73: the deduction for the aggregate "shall be restricted to 5% (a) of the cost of the project; or (b) of
  the capital employed in the business of the company, where the assessee is an Indian company, at its option".
- 44(5), pages 73: "cost of the project" (fixed assets in the books on the last day of the start year) and "capital
  employed" (share capital, debentures and long-term borrowings on that day).
- 44(6), page 74: a person other than a company or a co-operative society gets nothing unless the accounts for the
  year(s) of spending are audited before the specified date in section 63 and the report is furnished for the first
  year of the claim. Rule 28: Form No. 6. 44(3) with rule 27: statement in Form No. 5 for 44(2)(a) items, "one month
  prior to the due date for furnishing the return of income".
- 44(7), (8), page 74: on amalgamation or demerger within the five years, the successor takes over the remaining
  years; no deduction to the transferor in that year. 44(9): no deduction under any other provision.
- 52(1) Table, pages 83 to 84: Sl. No. 1 "Expenditure incurred by an Indian company, wholly and exclusively for the
  purposes of amalgamation or demerger of an undertaking", from the "Tax year in which such amalgamation or demerger
  takes place", "Five tax years."; Sl. No. 2 "Amount paid to an employee in connection with his voluntary retirement
  as per any scheme of voluntary retirement", from the "Tax year in which such payment is made", "Five tax years.".
  52(7)(b), page 85: "equal instalments" = 1 / the years in column D. 52(4)(b): no other deduction for Sl. 1 or 2.
- Neither section is in section 202(2)(a) (new regime, page 227) or 205(1) (sections 200 and 201 options, page 230),
  and the Finance Act, 2026 amends neither section 44 nor section 52 (its "Amendment of section" headings checked).
"""

SLUG = "preliminary-expenses-writeoff-calculator"
VERIFIED = "2026-12-26"
ACT_URL = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"
RULES_URL = "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf"

# Every figure of the law the script uses; the script reads them from here.
RULE = dict(
    share=5,     # section 44(1): "one-fifth ... for each of the five successive tax years"; 52(1) Table: "Five tax years."
    cap=5,       # section 44(4): "restricted to 5%" of the cost of the project or the capital employed
    now=2026,    # tax year 2026-27, the first under the 2025 Act
)
# Tax years a write-off can start in (start year y means y-(y+1)).
YEARS = list(range(2022, 2031))

CSS = ".pe-k[hidden]{display:none!important}"


def _ty(y):
    return f"{y}-{str(y + 1)[2:]}"


def tools(ui):
    fld, fs, seg, sel, chk, opt = ui.fld, ui.fs, ui.seg, ui.sel, ui.chk, ui.opt
    yrs = [(str(y), _ty(y) + (" (1961 Act)" if y < RULE["now"] else "")) for y in YEARS]

    def k(kinds, inner):
        return f'<div class="pe-k" data-k="{kinds}">{inner}</div>'

    form = (
        fs("Who you are",
           sel("ent", "The business is run by", [
               ("co", "An Indian company"),
               ("coop", "A co-operative society resident in India"),
               ("oth", "An individual, HUF, firm or LLP resident in India"),
               ("nr", "A non-resident, or a foreign company")])
           + k("oth", chk("aud", "The accounts for the year(s) of spending are audited by an accountant, before the "
                          "tax audit date", "Section 44(6): needed by anyone other than a company or co-operative "
                          "society, with the report in Form No. 6 for the first year of the claim", on=True)))
        + fs("Setting up or extending the business (section 44, old 35D)",
             seg("case", "The costs were for", [("start", "Starting the business"), ("ext", "Extending it, or a new unit")])
             + sel("y44", "Tax year the business started, or the extension was completed or the new unit started",
                   yrs, "The write-off runs for five tax years from this one", pick=str(RULE["now"]))
             + fld("rep", "Feasibility and project reports, market or other surveys, engineering services",
                   "Section 44(2)(a)")
             + fld("legal", "Legal charges for drafting agreements for setting up or running the business",
                   "Section 44(2)(b)")
             + k("co", fld("moa", "Drafting and printing the Memorandum and Articles, and the company’s registration fees",
                           "Section 44(2)(c)(i) and (ii): companies only")
                 + fld("issue", "Public issue of shares or debentures: underwriting commission, brokerage, prospectus",
                       "Section 44(2)(c)(iii): companies only"))
             + fld("proj", "Cost of the project",
                   "Fixed assets (land, buildings, plant, machinery, furniture, fittings), in the books on the last day "
                   "of that tax year; for an extension or new unit, only the assets for it (section 44(5)(a))")
             + k("co", fld("capemp", "Capital employed",
                           "Issued share capital, debentures and long-term borrowings on the last day of that tax year "
                           "(section 44(5)(b)). The company may take 5% of this instead of the project cost", ph="")))
        + fs("Voluntary retirement and merger costs (section 52, old 35DDA and 35DD)",
             fld("vrs", "Paid to employees under a voluntary retirement scheme", "Section 52(1) Table, Sl. No. 2")
             + sel("yvrs", "Tax year paid", yrs, pick=str(RULE["now"]))
             + k("co", fld("amal", "Spent wholly and exclusively on an amalgamation or demerger",
                           "Section 52(1) Table, Sl. No. 1: an Indian company only")
                 + sel("yamal", "Tax year the amalgamation or demerger took place", yrs, pick=str(RULE["now"]))))
        + opt("For the tax saved",
              fld("rate", "Your tax rate on business income, with surcharge and cess, %",
                  "Your marginal rate: the slab rate for an individual, or the firm’s or company’s rate", "", dec=True))
    )
    return [dict(
        slug=SLUG,
        group="business", order=47, rbar=True, who=["biz", "startup"],
        name="Preliminary expenses write-off calculator (section 44, old 35D)",
        blurb="The five-year write-off for set-up, expansion, voluntary retirement and merger costs: the 5% cap, the "
              "yearly table and the 2026-27 deduction.",
        keywords=["preliminary expenses", "35d", "section 44", "35dd", "35dda", "section 52", "amortisation",
                  "one fifth", "five years", "project report", "feasibility report", "market survey",
                  "voluntary retirement scheme", "vrs expenses", "amalgamation expenses", "demerger expenses",
                  "cost of project", "capital employed", "form 5", "pre-operative expenses"],
        h1="Preliminary expenses write-off calculator",
        title="Preliminary expenses write-off: 5-year table (section 44, old 35D)",
        desc="Preliminary expenses write-off calculator (section 44, old 35D): five-year write-off of set-up, "
             "expansion, VRS and merger costs, sections 44 and 52, 5% cap.",
        lede="Some one-off business costs are written off a fifth a year for five years: the reports, surveys and "
             "legal work to set up or extend a business, a company’s formation and issue costs, voluntary retirement "
             "payments and merger costs. Enter them to see the capped total, each year’s deduction and what 2026-27 "
             "gets.",
        form=form,
        script="t/prelim-exp.js",
        css=CSS,
        layout="stack",
        data=dict(rule=RULE, years=YEARS),
        example={"ent": "co", "case": "start", "y44": "2026", "rep": "600000", "legal": "100000", "moa": "200000",
                 "issue": "300000", "proj": "20000000", "capemp": "15000000", "vrs": "500000", "yvrs": "2026"},
        empty="Enter the costs, and the project cost for the 5% cap.",
        out_title="Your five-year write-off",
        related=["preliminary-expenses-over-five-years"],
        next=[("business-capex-tax-calculator", "Tax saved on new machinery or capital spending"),
              ("business-expense-calculator", "Business expense calculator"),
              ("books-of-account-checker", "Do you need books of account?")],
        assume="For a business run on books (not presumptive tax). Each year gets a fifth, rounded to the rupee, with "
               "the last year taking the odd rupees. Years before 2026-27 fall under the 1961 Act; the page shows "
               "them so you can see what is left. The tax saved is the 2026-27 deduction at the rate you enter.",
        sections=[
            ("How it works", ui.steps([
                ("Set-up and expansion costs", "An Indian company, or a resident person other than a company, deducts "
                 "a fifth of the qualifying costs each year for five tax years, from the year the business starts, "
                 "or from the year an extension is completed or a new unit starts (section 44(1) of the "
                 "Income-tax Act, 2025; old 35D)."),
                ("What qualifies", "Feasibility and project reports, market and other surveys and engineering "
                 "services; legal charges for drafting agreements; and, for a company, drafting and printing its "
                 "Memorandum and Articles, registration fees and the costs of a public issue of shares or debentures "
                 "(section 44(2)). The Act lets the Rules add items; we found none in the Rules, 2026."),
                ("The 5% cap", "The total that can be written off is capped at 5% of the cost of the project. An "
                 "Indian company may take 5% of its capital employed instead (section 44(4)); this page uses whichever "
                 "is higher. Anything above the cap is not deductible under section 44."),
                ("Voluntary retirement and mergers", "Payments to employees under a voluntary retirement scheme, and "
                 "an Indian company’s costs of an amalgamation or demerger, are deducted in five equal instalments "
                 "from the year paid, or the year the amalgamation or demerger takes place (section 52(1) Table, "
                 "Sl. Nos. 2 and 1; old 35DDA and 35DD). There is no cap."),
                ("Paperwork", "File the statement in Form No. 5 for the reports, surveys and engineering costs one "
                 "month before your return’s due date (section 44(3), rule 27). Anyone other than a company or "
                 "co-operative society also needs the accounts audited, with the report in Form No. 6 (section 44(6), "
                 "rule 28)."),
            ])),
            ("A worked example", "<p>A new company starts business in 2026-27. Its project cost is ₹2,00,00,000 and "
             "its capital employed ₹1,50,00,000.</p>" + ui.bullets([
                 "Reports and surveys ₹6,00,000, legal drafting ₹1,00,000, registration and Articles ₹2,00,000 and "
                 "issue costs ₹3,00,000: ₹12,00,000 in all.",
                 "The cap is 5% of ₹2,00,00,000 = ₹10,00,000 (5% of the capital employed would be only ₹7,50,000), so "
                 "₹10,00,000 is written off, ₹2,00,000 a year from 2026-27 to 2030-31. The other ₹2,00,000 is not "
                 "deductible under section 44.",
                 "It also pays ₹5,00,000 under a voluntary retirement scheme in 2026-27: ₹1,00,000 a year for five "
                 "years.",
                 "Its deduction for 2026-27 is ₹2,00,000 + ₹1,00,000 = ₹3,00,000.",
             ])),
            ("Questions", ui.faq([
                ("Is it allowed in the new regime?", "Yes, as we read it. Sections 44 and 52 are not among the "
                 "deductions the new regime takes away (section 202(2)(a)), nor among those a company gives up "
                 "under section 200 or 201 (section 205(1))."),
                ("Can I claim it all in the first year instead?", "Not under these sections: the Act gives a fifth a "
                 "year. A cost claimed here can’t be claimed again under any other section (sections 44(9) and "
                 "52(4)(b))."),
                ("What if the company merges before the five years are up?", "The amalgamating or demerged company "
                 "gets nothing for the year of the amalgamation or demerger, and the company that takes over the "
                 "undertaking claims the years left (section 44(7) and (8); for voluntary retirement payments, "
                 "section 52(6))."),
                ("The business started before 1 April 2026?", "Its earlier years fell under the 1961 Act (old 35D, "
                 "35DD, 35DDA, also a fifth a year). The table shows the years still left. We have not checked how "
                 "the 2025 Act’s savings clause carries these over: confirm with a chartered accountant."),
                ("What about presumptive tax?", "On presumptive tax (section 58), the deemed profit takes the place "
                 "of these deductions, as we read section 58(1). This page is for a business run on books."),
                ("Is my information sent anywhere?", "No. It is worked out in this browser."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body. Whether a cost is a "
              "qualifying preliminary expense, a capital cost or an ordinary expense depends on the facts: check a "
              "large claim with a chartered accountant.",
        sources=[("Income-tax Act, 2025: section 44 (old 35D), amortisation of certain preliminary expenses, Gazette "
                  "pages 72 to 74; section 52(1) Table, Sl. Nos. 1 and 2 (old 35DD, 35DDA), pages 83 to 85; section "
                  "202(2)(a), page 227; section 205(1), page 230", ACT_URL),
                 ("Income-tax Rules, 2026: rule 27 (Form No. 5) and rule 28 (Form No. 6)", RULES_URL)],
        verified=VERIFIED,
    )]
