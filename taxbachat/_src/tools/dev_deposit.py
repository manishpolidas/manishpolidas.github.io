"""Development deposit deduction calculator (round 72, English only): the deduction for money a tea, coffee or rubber
grower deposits with NABARD or the Board's deposit scheme (section 48 and Schedule IX of the Income-tax Act, 2025,
old 33AB), and for a petroleum or natural gas business's site restoration deposit (section 49 and Schedule X), and
what a withdrawal or a sale makes taxable. Tax with and without, from the site's engines: TB.tax.compute (old regime)
for an individual or HUF, TB.tax.ENTITY for a firm or a company. Script: static/t/dev-deposit.js.
Tests: tests/dev_deposit.json. CSS prefix: dd-.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - Section 48(1) (page 80): a person "carrying on business of growing and manufacturing tea or coffee or rubber in
    India" is allowed a deduction "on the basis of deposits into the special account or deposit account and computed
    as per the provisions of the Schedule IX"; 48(2) withdrawals and 48(3) sales taxed as that Schedule says.
  - Section 49(1) (page 81): prospecting for, extracting or producing petroleum or natural gas in India under an
    agreement with the Central Government; deduction computed as per Schedule X.
  - Schedule IX (pages 540 to 543): para 1(1) the deposit or "40 % of the profits of such business computed under the
    head 'Profits and gains of business or profession' before making any deduction under this paragraph, whichever is
    less"; 1(2) before brought-forward losses; 2(1)(b) deposited "before the expiry of six months from the end of the
    tax year or before the due date of furnishing the return of his income, whichever is earlier"; 2(1)(c) audit;
    2(4) not again for partners; 3(2) withdrawal on closure of business or dissolution of a firm: "the whole of such
    amount shall be deemed to be the profits"; 3(3) amount released and used for a "specified article or thing":
    deemed profits; 3(4) released for the business and not used within the tax year: deemed profits; 3(5) not on
    closure for death, HUF partition or liquidation; 4 no deduction for expenditure met from the account; 5(1) an
    asset bought under the scheme sold "before expiry of eight years from the end of tax year in which such asset was
    acquired": the part of cost relatable to the deduction is deemed profits, 5(2)-(3) not on a sale to the Government,
    a local authority, a statutory corporation or a Government company, or on a firm's succession by a company.
  - Schedule X (pages 544 to 546): para 1(1) the deposit or "20% of the profits of such business", whichever is less;
    1(3) "Any interest credited in the specified account shall be deemed to be a deposit"; 2(1)(b) deposited "before
    the end of the tax year"; 3(2)(a) an amount used for a specified article or thing "shall not be allowed as
    deduction"; 3(3) on closure A = B - C, B the amount withdrawn, C the profit or production share payable to the
    Central Government; 3(5) released and not used within the tax year: deemed profits; 5 the eight-year sale rule.
  - Section 202(2)(a)(vii) and (viii) (page 227): the new regime is computed without sections 48 and 49. Section
    205(1)(e) and (f) (page 230): nor for a company under section 200 (22%) or 201.
  - The Finance Act, 2026 does not amend section 48, 49 or Schedules IX and X (searched fa26/fact_txt.txt for the
    amending clauses: Schedules III, IV, VI, VII, XI, XII and XIV are amended, not IX or X).
  - Income-tax Rules, 2026: rule 290 (Form No. 182, audit report, Schedule IX) and rule 291 (Form No. 183, Schedule X).
Not in the text, so hedged on the page: how a Schedule X 3(2)(a) amount already deducted in an earlier year comes
back (shown here as income of the year it is used); MAT on a company's book profit (not reduced by this deduction)."""

SLUG = "development-deposit-deduction-calculator"
VERIFIED = "2026-12-27"

# Schedule IX para 1(1)(b) and Schedule X para 1(1)(b): the cap as % of the business profit; para 5(1) of both: years
# after the year of purchase within which a sale brings back the deduction.
RULE = dict(capIX=40, capX=20, sellYears=8)

ACT = ("Income-tax Act, 2025 (Gazette of India, Extraordinary, Part II, Section 1): section 48 (page 80), section 49 "
       "(page 81), section 202(2)(a)(vii) and (viii) (page 227), section 205(1)(e) and (f) (page 230), Schedule IX "
       "(pages 540 to 543) and Schedule X (pages 544 to 546) (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 290, Form No. 182 (audit report, Schedule IX) "
         "and rule 291, Form No. 183 (Schedule X) (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

CSS = ".dd-l{margin:6px 0 0;padding-inline-start:20px}.dd-l li{margin:4px 0}"


def tools(ui):
    fs, fld, seg, sel, opt = ui.fs, ui.fld, ui.seg, ui.sel, ui.opt
    R = RULE
    form = (
        fs("Your business",
           sel("sch", "The business", [("ix", "Growing and manufacturing tea, coffee or rubber (Schedule IX)"),
                                       ("x", "Petroleum or natural gas under a Government agreement (Schedule X)")], pick="ix")
           + sel("ent", "Who you are", [("ind", "Individual or HUF, old regime"), ("new", "Individual or HUF, new regime"),
                                        ("firm", "Firm or LLP"), ("co", "Company on normal rates"),
                                        ("co200", "Company under section 200 (22%)")], pick="ind")
           + fld("profit", "Profit of this business for the year", "Under the business head, before this deduction", "20,00,000")
           + fld("other", "Your other taxable income", "Optional: so the tax is worked out at your real rate"))
        + fs("This year's deposit",
             fld("dep", "Deposited in the special or deposit account", "For this tax year", "6,00,000")
             + fld("intr", "Interest credited to the account", "Schedule X only: it counts as a deposit")
             + seg("intime", "Deposited in time?", [("yes", "Yes"), ("no", "No")],
                   "Schedule IX: within six months of the year's end or by the return due date, if earlier. Schedule X: by 31 March")
             + seg("audit", "Accounts audited, report filed by the audit date?", [("yes", "Yes"), ("no", "No")]))
        + opt("Money taken out, or an asset sold, this year",
              fld("wclose", "Withdrawn on closing the business or dissolving the firm", "Schedule X: on closing the account")
              + fld("share", "Less profit or production share payable to the Government", "Schedule X closure only")
              + fld("wart", "Released and spent on barred items", "Office or home machinery, office appliances other than computers, and the like")
              + fld("wunused", "Released for the business but not used by 31 March", "Not on closure after death, HUF partition or liquidation")
              + fld("asset", "Sold an asset bought under the scheme: the part of its cost met by the deduction",
                    f"Only if sold within {R['sellYears']} years of the end of the year you bought it")
              + seg("toGov", "Sold to the Government, a local authority or a Government company?", [("no", "No"), ("yes", "Yes")]),
              small="Optional"))
    return [dict(
        slug=SLUG,
        group="business", order=63, who=["farmer", "biz"],
        name="Tea, coffee, rubber and site restoration deposit deduction calculator",
        title=f"Tea, coffee and rubber development deposit calculator, FY {ui.TAX_YEAR}",
        blurb="Grow tea, coffee or rubber, or produce oil and gas? See the deduction for your NABARD or Board deposit "
              "and the tax on a withdrawal.",
        keywords=["tea development account", "coffee development account", "rubber development account", "33ab",
                  "section 48", "schedule ix", "nabard deposit", "site restoration fund", "section 49", "schedule x",
                  "tea board deposit scheme", "40% of profit deduction", "plantation deduction calculator"],
        h1="Tea, coffee, rubber and site restoration deposit deduction calculator",
        desc=f"Tea, coffee, rubber and site restoration deposit deduction calculator for FY {ui.TAX_YEAR}: the "
             "deduction under sections 48 and 49, and tax on withdrawals.",
        lede="A tea, coffee or rubber grower who deposits money with NABARD or the Board's deposit scheme deducts it "
             "from business profit, within a cap; an oil and gas business does the same with a site restoration "
             "deposit. Enter the year's profit and deposit to see the deduction, what a withdrawal makes taxable and "
             "the tax it saves. Nothing leaves your browser.",
        form=form, script="t/dev-deposit.js", css=CSS, layout="stack",
        data=dict(rule=R),
        example={"sch": "ix", "ent": "ind", "profit": "2000000", "dep": "1000000", "intime": "yes", "audit": "yes"},
        empty="Enter the business profit and the amount you deposited to see the deduction.",
        out_title="Your development deposit deduction",
        related=["tea-coffee-and-rubber-development-account", "tea-coffee-and-rubber-growers"],
        next=[("agricultural-income-tax-calculator", "Tea, coffee or rubber income: the farm share and the tax", "en"),
              ("tonnage-tax-calculator", "A shipping company? Tonnage tax against normal tax", "en"),
              ("business-capex-tax-calculator", "Buying machinery? Depreciation and the tax it saves")],
        assume=f"Tax year {ui.TAX_YEAR}. The profit is the business's profit under the business head before this "
               "deduction (for tea, coffee and rubber, the business share left after the farm share under the "
               "Rules). An individual or HUF is taxed in the old regime with the site's tax engine; a firm or company "
               "at its rate with surcharge and cess. Minimum alternate tax is not worked out.",
        sections=[
            ("How it works", ui.steps([
                ("The deduction", f"The lower of what you deposited and {R['capIX']}% of the business profit for tea, "
                 f"coffee and rubber (section 48, old 33AB, and Schedule IX), or {R['capX']}% for site restoration "
                 "(section 49 and Schedule X, where interest credited to the account counts as a deposit). It comes "
                 "off before losses brought forward are set off."),
                ("Conditions", "The deposit is made in time, the business's accounts are audited and the report is "
                 "filed by the tax audit date (Form No. 182 for Schedule IX, Form No. 183 for Schedule X). No "
                 "deduction in the new regime or for a company under section 200 or 201."),
                ("Withdrawals", "Money taken out on closing the business or dissolving a firm, spent on items the "
                 "Schedule bars, or released for the business and not used within the year is taxed as business "
                 "profit of the year it comes out. A closure after death, an HUF partition or a company's liquidation "
                 "is not taxed under Schedule IX."),
                ("Selling an asset", f"An asset bought under the scheme and sold within {R['sellYears']} years of the "
                 "end of the year of purchase brings back the part of its cost met by the deduction, unless it is "
                 "sold to the Government, a local authority, a statutory corporation or a Government company."),
            ])),
            ("Points to check", ui.bullets([
                "Spending from the account for the business is not deducted again as an expense.",
                "A firm's or AOP's deduction cannot be claimed again by its partners or members.",
                "For a company, minimum alternate tax on book profit is not cut by this deduction: check it with the "
                "MAT calculator.",
                "Schedule X says an amount spent on barred items is not allowed as a deduction; this page shows it "
                "as income of the year it is spent. Check how it applies to your earlier years with a chartered "
                "accountant.",
            ])),
            ("Questions", ui.faq([
                ("I deposited more than the cap. Is the rest lost?", "It is not deducted this year, and a deduction "
                 "once allowed cannot be claimed again in another year. Ask your accountant how the extra is tracked."),
                ("Can I claim it in the new regime?", "No. Section 202(2)(a) works out new-regime income without "
                 "sections 48 and 49."),
                ("Is anything I type saved?", "Only in this browser, so the page remembers your figures; Start again "
                 "clears them."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT, RULES], verified=VERIFIED,
    )]
