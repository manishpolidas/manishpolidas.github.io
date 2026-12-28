"""CTC offer optimiser: before signing an offer, which tax-efficient parts to ask for (employer NPS, meal card, phone
and internet reimbursement, LTA, HRA), what each saves in each regime through TB.tax.compute, and a request email to
HR. Each part is taken out of the special allowance, so the CTC stays the same. English only (owner, 26 Dec 2026).
Script: static/t/ctc-offer.js (with t/allow-common.js for HRA). Tests: tests/ctc_offer.json.

Read on 2026-12-26 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 124(1) (page 160): deduction of the employer's contribution to the notified pension scheme "as does not
    exceed— (a) 14%, where such contribution is made by the employer being the Central Government or the State
    Government; and (b) 10%, where such contribution is made by an employer other than ..." of salary; 124(2): in the
    new regime (section 202(1)) "14%" for 10%. Rates from TB.tax.L.enpsOld / enpsNew.
  - section 17(1)(h) (page 38): employer contributions to PF, NPS and superannuation "in excess of ₹ 750000" are a
    perquisite (TB.tax.L.retireCap).
  - section 202(2)(a)(i) (page 227): the new regime has no exemption under Schedule III Sl. No. 8 (travel concession)
    or 11 (HRA); (xii) Chapter VIII allowed only for 124(1), 124(2), 125(2), 146; (c) no exemption "for allowances or
    perquisite, called by any name, provided under any other law".
  - Schedule III Table Sl. No. 8 (page 505): travel concession, "shall in no case exceed the amount of expenses
    actually incurred"; Sl. No. 11 (page 506): HRA.
Income-tax Rules, 2026 (local text): rule 15, perquisite valuation: no perquisite for "free food and non-alcoholic
beverages ... through paid vouchers usable only at eating joints, to the extent the value thereof ... does not exceed
₹200 per meal" (TB.tax.L.meal); other benefits valued "except expenses on telephones, including a mobile phone";
rule 278: LTA, two journeys in a block of four calendar years from 2022, actual fare by the shortest route; rule 279:
HRA. Finance Act, 2026 s.56 omits only section 202(2)(a)(iii); the provisions used here are not amended.
Not confirmed, hedged on the page: that meal cards and phone reimbursement stay outside the new regime's taxable
salary (this site's reading of rule 15 with section 202(2)(c), the same as pro-salary-restructuring); whether an
employer offers each part (policy); car and fuel, which depend on rule 15 Table values (linked, not worked here).
"""

import config as C
from taxjs import F, rupees

VERIFIED = "2026-12-26"
SLUG = "ctc-offer-optimiser"

ACT = ("Income-tax Act, 2025: section 124(1)-(2), Gazette page 160; section 17(1)(h), page 38; section 202(2), page "
       "227; Schedule III Sl. No. 8 and 11, pages 505-506", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026: rule 15 (meals, telephones), rule 278 (LTA), rule 279 (HRA) (PDF, "
         "e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FA = ("Finance Act, 2026, section 56: section 202(2)(a)(iii) omitted; the provisions used here are unchanged",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

CSS = (".co-mail{white-space:pre-wrap;font:inherit;background:var(--tint);padding:10px 12px;border-radius:var(--r);"
       "text-align:start}.co-copy{margin:8px 0 0}")


def tools(ui):
    fs, seg, fld, opt = ui.fs, ui.seg, ui.fld, ui.opt
    L = F.L
    pc = lambda x: f"{round(x * 100)}%"
    form = (fs("The offer",
               fld("ctc", "Cost to company (CTC)", "A year, as on the offer letter")
               + fld("basic", "Basic pay with DA", "A year. Blank: half of CTC")
               + fld("hra", "HRA in the offer", "A year")
               + fld("epf", "Employer PF and gratuity inside CTC", "A year: costs not paid to you each month")
               + fld("enps", "Employer NPS already in the offer", "A year")
               + fld("meal", "Meal card already in the offer", "A year")
               + fld("phone", "Phone and internet already in the offer", "A year")
               + fld("lta", "LTA already in the offer", "A year"))
            + fs("You",
                 seg("employer", "Employer", [("pvt", "Private or PSU"), ("gov", "Central or State Government")])
                 + fld("rent", "Rent you pay", "A month; HRA helps only in the old regime", "0")
                 + seg("city", "Where you live", [("metro", "Big 8 city"), ("other", "Elsewhere")], p="city",
                       small="Mumbai, Delhi, Kolkata, Chennai, Bengaluru, Hyderabad, Pune, Ahmedabad")
                 + fld("bills", "Phone and internet bills", "A month, in your name or the employer's")
                 + fld("days", "Office days with a meal", "A year. Blank: 240", "240")
                 + fld("travel", "Travel you would claim as LTA", "A year you travel: fares by the shortest route"))
            + opt("Old-regime deductions (optional)",
                  fld("c80", "Section 123 (old 80C) items with your PF", "A year")
                  + fld("dedx", "Other deductions", "A year: health insurance and the rest")
                  + fld("pt", "Professional tax", "A year")
                  + fld("age", "Your age on 31 March", "", "30", p="age")))
    return [dict(
        slug=SLUG,
        group="salary", order=52, who=["salaried"],
        name="CTC offer optimiser",
        blurb="Before you sign: which parts of pay to ask for (employer NPS, meal card, phone, LTA, HRA), the tax each "
              "saves in both regimes, and an email to HR.",
        keywords=["ctc structure", "salary structure for new offer", "tax efficient ctc", "employer nps 14%",
                  "meal card tax free", "phone reimbursement tax", "lta", "ctc negotiation", "email to hr salary structure",
                  "offer letter tax saving", "section 124", "80ccd(2)"],
        h1="CTC offer optimiser: ask for a tax-smart structure",
        title="CTC offer optimiser: ask HR for tax-smart salary parts",
        desc="Got an offer? See which salary parts cut your tax in each regime, what each saves, and copy a polite "
             "email asking HR to restructure the CTC.",
        lede="Type the offer's CTC and what it already has. For each part the law treats kindly, the page shows the "
             "room left, the tax it saves in the new and old regime and what happens to take-home pay, then drafts an "
             "email to HR. The CTC stays the same: each part comes out of the special allowance.",
        form=form,
        script="t/ctc-offer.js",
        scripts=["t/allow-common.js"],
        layout="stack",
        data=dict(year=C.TAX_YEAR),
        example={"ctc": "2000000", "basic": "800000", "hra": "400000", "epf": "96000", "bills": "1000"},
        empty="Enter the CTC from your offer letter.",
        out_title="CTC offer optimiser, tax year " + C.TAX_YEAR,
        related=["restructure-your-ctc", "hra-exemption", "standard-deduction"],
        next=[("employer-nps-calculator", "Employer NPS in detail"),
              ("company-car-perquisite-calculator", "A company car or fuel? Its perk value"),
              ("lta-block-tracker", "Track your LTA journeys"), ("payslip-xray", "Joined? X-ray your first payslip"),
              ("job-exit-tax-desk", "Leaving your current job? The job exit tax desk", "en"),  # round-67 job-exit-tax-desk
              ("why-is-my-tax-different", "Compare this offer with your current pay: why the tax is different", "en"),  # round-67 why-is-my-tax-different
              ("employer-pf-nps-excess-calculator", "Employer PF and NPS above the yearly limit? The taxed excess", "en")],  # round-73 employer-pf-nps-excess-calculator
        assume="Information, not advice. Each part is moved out of the special allowance, so CTC and gross pay stay the "
               "same. Whether your employer offers a part is its policy. Meal cards and phone reimbursement are treated "
               "as tax-free in both regimes, this site's reading of rule 15; LTA and HRA count in the old regime only. "
               "Tax uses this site's slab data for tax year " + C.TAX_YEAR + ".",
        css=CSS,
        sections=[
            ("The parts it looks at", ui.table(["Part", "What the law allows", "Regime", "Where"], [
                ["Employer NPS", f"Up to {pc(L['enpsOld'])} of basic and DA ({pc(L['enpsNew'])} for government employers, and in the new regime)",
                 "Both", "Section 124(1)-(2) (old 80CCD(2))"],
                ["Meal card", f"Food or vouchers usable only at eating places, up to {rupees(L['meal'])} a meal, is not a perk",
                 "Both (this site's reading)", "Rule 15 of the Income-tax Rules, 2026"],
                ["Phone and internet", "Telephone expenses, mobile included, are left out of perk value", "Both (this "
                 "site's reading)", "Rule 15"],
                ["LTA", "Actual fare by the shortest route, two journeys in a block of four calendar years",
                 "Old only", "Schedule III Sl. No. 8, rule 278"],
                ["HRA", "The least of HRA, rent less 10% of basic, and 50% of basic in the big 8 cities or 40% elsewhere",
                 "Old only", "Schedule III Sl. No. 11, rule 279"],
            ]) + "<p>Employer contributions to PF, NPS and superannuation above "
                 + rupees(L["retireCap"]) + " a year are a taxable perk (section 17(1)(h)). A company car or "
                 "fuel can also help; its value depends on rule 15's table, so use the "
                 + ui.tool("company-car-perquisite-calculator", "company car calculator") + ".</p>"),
            ("Questions", ui.faq([
                ("Does employer NPS raise my take-home pay?", "No. It lowers your tax, but the money goes to your NPS "
                 "account, not your bank. The page shows both."),
                ("Will HR agree?", "It depends on the company's policy and payroll. Many firms offer some of these "
                 "parts; ask politely, and keep the CTC the same so nothing costs them more."),
                ("Which regime should I plan for?", "The page shows both. Without business income you pick the regime "
                 "each year when you file (section 202(4)(b))."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, RULES, FA],
        verified=VERIFIED,
    )]
