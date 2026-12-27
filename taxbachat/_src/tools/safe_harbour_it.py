"""Safe harbour for a software or back-office company billing its group abroad (round 82, English only). Service, conditions, revenue and cost in;
margin, shortfall income and the extra tax out. Script: static/t/safe-harbour-it.js. Tests: tests/safe_harbour_it.json.

Read on 27 December 2026:
  - Income-tax Rules, 2026 as first notified (20 March 2026): rule 86(h), (j), (m), (n), (o), (p), (r) (services, "maximum rate of income-tax is less than
    15%", operating expense, revenue and margin); rule 87(1)(a), (2) (who is eligible, "with insignificant risk", the five factors); rule 88(a);
    rule 89(2) Table Sl. No. 1: "operating profit margin ... in relation to operating expense incurred is not less than 15.5%, where the aggregate
    operating revenue of such transaction ... does not exceed a sum of two thousand crore rupees"; 89(4) block of three tax years from 2026-27; 89(5) no
    comparability adjustment or section 165(3)(a)(ii) allowance; 89(6) sections 171 and 172 still apply; rule 91 (Form No. 49, five years, first-year
    test, answer within two months from the end of the month, withdrawal within six months from the end of the first tax year, yearly statement);
    rule 92 (notified or low-tax countries); rule 93 (no mutual agreement procedure); rule 83(1) Table row 5 (ninety days from the return due date).
  - Income-tax Act, 2025, Gazette text: section 167 (pages 197 to 198), section 170 (pages 199 to 200: "primary adjustment of one crore rupees or more ...
    (d) is made as per the safe harbour rules"; additional tax at 18% if the money is not brought in), sections 171, 172 (pages 200 to 201).
  - Finance Act, 2026 (fact.html): no amendment of section 167 or 170 found; the substituted 263(1)(c) Table keeps 30 November where section 172 applies;
    company and firm rates from TB.tax.ENTITY (static/tax.js), First Schedule Part I-B and section 3.
Not confirmed, hedged on the page: later changes to the rules; how the portal checks "insignificant risk"; the treatment of a year that slips below the
margin during the five years; minimum alternate tax and foreign tax credit are left out."""

import datetime as dt

from tools import tax_calendar as TC

SLUG = "safe-harbour-it-services-checker"
VERIFIED = "2026-12-27"

RULES = ("Income-tax Rules, 2026 as first notified: rules 83 and 86 to 93 (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
ACT = ("Income-tax Act, 2025: section 167 (Gazette pages 197 to 198), section 170 (pages 199 to 200), sections 171 and 172 (pages 200 to 201)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: First Schedule, Part I-B, and section 3 (company and firm rates and surcharge); return due dates in section 263(1)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

_RET = dt.date.fromisoformat({i["id"]: i["iso"] for i in TC.items()}["itr-tp-ty2627"])
# Rule 89(2) Table Sl. No. 1 and section 170(1): not Budget figures. margin10 is the margin in tenths of a percent, so the script stays in whole numbers.
DATA = {"margin10": 155, "sec": 10000000, "ret": f"{_RET.day} {_RET:%B %Y}"}

CSS = ".sh-l{margin:6px 0 0;padding-inline-start:20px}.sh-l li{margin:4px 0}"


def tools(ui):
    fld, fs, sel, opt = ui.fld, ui.fs, ui.sel, ui.opt
    yn = [("", "Choose one"), ("yes", "Yes"), ("no", "No"), ("un", "Not sure")]
    form = (fs("The work and the client",
               sel("svc", "What do you do for the group?", [("", "Choose one"), ("soft", "Software development or support"), ("ites", "Back office, call centre, data or payroll work"),
                                                             ("kpo", "Analytics, engineering design, animation or research work"), ("rd", "Contract research for software"),
                                                             ("oth", "Something else")])
               + sel("cl", "Is the client a related business outside India?", yn, "A parent, subsidiary or sister company that is not resident in India")
               + sel("low", "Is it in a country with top income tax below 15%?", yn, "Also answer Yes if India has notified the country for not sharing tax information")
               + sel("risk", "Does the client direct the work, fund it, bear the risk and own the results?", yn, "All four are needed"))
            + fs("The year’s figures for this work",
                 fld("rev", "Revenue from the client", "In rupees, before tax", "2,20,00,000")
                 + fld("cost", "Cost of doing the work", "Salaries, rent, depreciation and stock awards", "2,00,00,000"))
            + opt("Items to leave out, and your tax rate",
                  fld("xc", "Costs above that do not count", "Interest, income tax, currency loss, one-off costs")
                  + fld("xr", "Income above that does not count", "Interest, currency gain, tax refunds, provisions written back")
                  + sel("ent", "Taxed as", [("co", "Company, 25% rate"), ("cobig", "Company, 30% rate"), ("co200", "Company, section 200 option"), ("firm", "Firm or limited liability partnership")])
                  + fld("ti", "Total taxable income in your books", "For surcharge. Blank uses the profit from this work"), small="Optional"))
    return [dict(
        slug=SLUG, group="business", order=66, who=["biz", "startup"],
        name="Safe harbour margin checker for software and back-office exports",
        title="Safe harbour margin for software and BPO firms",
        blurb="Billing a group company abroad for software or back-office work? Check the 15.5% safe harbour margin, the shortfall and the tax.",
        keywords=["safe harbour rules", "safe harbour margin", "15.5% margin", "form 49", "form 3cefa", "it services transfer pricing", "bpo transfer pricing",
                  "captive unit margin", "cost plus 15.5", "section 167", "92cb", "global capability centre tax"],
        h1="Does your margin meet the safe harbour for IT services?",
        desc="Billing a group company abroad for software or BPO work? Check who can use the safe harbour, the 15.5% margin on cost, your shortfall and the added tax.",
        lede="If you do software or back-office work for your own group abroad, the tax office accepts your price when your profit is at least 15.5% of cost and you opt in. "
             "Enter your figures to see if you qualify and how far you are from the line. Nothing leaves your browser.",
        form=form, script="t/safe-harbour-it.js", css=CSS, data=DATA,
        example={"svc": "soft", "cl": "yes", "low": "no", "risk": "yes", "rev": "22000000", "cost": "20000000"},
        empty="Choose the work you do for the group.",
        out_title="Your margin against the safe harbour",
        next=[("transfer-pricing-applicability-checker", "Which report and records you need either way", "en"),
              ("company-mat-calculator", "Minimum alternate tax on the company’s book profit", "en"),
              ("advance-tax-calculator", "Pay advance tax on the higher income"),
              ("gst-export-checker", "GST on the services you export")],
        assume=f"For tax year {ui.TAX_YEAR}. The extra tax is on the shortfall alone, with surcharge where due and cess. Minimum alternate tax and foreign tax credit are left out.",
        small="Information, not advice. Not the Income Tax Department.",
        sections=[
            ("How the margin is worked out", "<p>Margin = (revenue − cost) ÷ cost. It uses only this work for the group, not your whole business.</p>"
             + ui.table(["A worked example", "Amount"], [["Cost", "₹2,00,00,000"], ["Revenue needed: cost plus 15.5%", "₹2,31,00,000"], ["Revenue billed", "₹2,20,00,000, a 10% margin"],
                                             ["Shortfall to add to income", "₹11,00,000"]])
             + "<p>Stock awards given by the group to your staff count in cost and in revenue.</p>"),
            ("What the client must do, and you must not", ui.bullets([
                "The client designs the product or service and sets the direction. You carry out the work.",
                "The client or its group provides the money and the key assets, and pays you for the work.",
                "The client really supervises the work, in practice and not just on paper.",
                "You carry no real business risk, and own none of what is created.",
            ])),
            ("Once you opt in", ui.table(["Point", "Rule"], [
                ["Form", f"Form 49, by the return due date of the first year: {DATA['ret']} for {ui.TAX_YEAR}"],
                ["Answer", "Within two months from the end of the month you opt in"],
                ["How long", "Five tax years in a row, with a yearly statement for the next four"],
                ["Revenue limit", "₹2,000 crore from this work, tested in the first year"],
                ["Leaving", "Within six months from the end of the first year. You then cannot opt in again until the five years are over"],
                ["What you give up", "The treaty route for settling double tax between two countries, on these deals"],
            ])),
            ("Questions", ui.faq([
                ("Must I use the safe harbour?", "No. You can defend your own price with a comparison study. A lower margin may be right for your work. It is just not accepted automatically."),
                ("Do I still need the accountant’s report?", "Yes. The rules say the records and the Form 48 report are needed even when you opt in."),
                ("Is 15.4% close enough?", "No. The usual small allowance for differences does not apply here."),
                ("Can I bill the shortfall instead?", "Often the cleaner way, if you agree it with the client and invoice it before 31 March. GST and foreign exchange papers follow the invoice."),
                ("What if I add it only in the tax return?", "At ₹1 crore or more, the money must also come to India, generally within ninety days of the return due date. If it does not, "
                 "interest is taxed as if you had lent it. You can pay 18% extra tax on the unpaid sum, plus surcharge and cess, instead."),
                ("Which years does this cover?", "Tax year 2026-27 onwards. Years up to 2025-26 keep the old rules and form, with other margins and limits that this page has not checked."),
                ("Is there a safe harbour for other work?", "Yes, with other limits: contract research on generic drugs, auto parts exports, data centres, loans and guarantees. This page does not work those out."),
            ])),
        ],
        sources=[RULES, ACT, FA], verified=VERIFIED,
    )]
