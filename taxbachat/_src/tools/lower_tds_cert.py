"""Lower TDS certificate calculator: whether a lower or nil deduction certificate (section 395(1), Form 128) is worth
applying for on rent, fees, interest or commission. It puts the TDS the payers will deduct for the year against the
tax on the year's income, shows the cash held back until a refund, and the overall rate that would match the tax from
the month a certificate could start. English only (owner, 26 Dec 2026). Script: static/t/lower-tds.js.
Tests: tests/lower_tds_cert.json.

Read on 2026-12-26:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 395(1) (Gazette page 419): "Where tax is required to be deducted on any income or sum under this Chapter,
        then subject to the rules made under this Act,— (a) the payee may make an application before the Assessing
        Officer for deduction of income-tax at a lower rate or no deduction of income-tax, as the case may be; and
        (b) the Assessing Officer on being satisfied that the total income of the payee justifies deduction of
        income-tax at a lower rate or no deduction of income-tax, as the case may be, shall issue to him a certificate
        as appropriate; and (c) when a certificate is issued under clause (b), the person responsible for paying the
        income or sum shall deduct the tax at the rate specified in such certificate, or deduct no income-tax, as the
        case may be, till its validity."
      section 395(5) (Gazette page 420): "The Assessing Officer may cancel the certificate granted under sub-section (1)
        or (3) after giving reasonable opportunity to the applicant."
      section 22(1)(a) (Gazette page 47): income from house property is computed after deducting "30% of the annual
        value as determined under section 21" (used for rent of a building: 70% of the rent counts).
  - Finance Act, 2026 (egazette 271439), section 86: substitutes 395(1)(c) ("when a certificate is issued under
    clause (b) or sub-section (6), as the case may be, ...") and inserts 395(6): "The application referred to in
    sub-section (1)(a) may also be filed before the prescribed income-tax authority, subject to such conditions as may
    be prescribed, and such authority on electronic verification of the contents of the application, may— (a) either
    issue a certificate for deduction of income-tax at lower rate or no deduction of income-tax; or (b) reject such
    application ...". Section 22 is not amended.
  - Income-tax Rules, 2026, rule 213: "(1) An application shall be made in Form No. 128 for grant of a certificate for
    — (a) the deduction of income-tax at any lower rates, or no deduction of income-tax, under sub-section (1) of section
    395"; (3) the Assessing Officer considers "(a) tax payable on the estimated income for the tax year under
    consideration; (b) tax paid or payable on the returned income, assessed income or estimated income ... of last four
    tax years; (c) existing liability under the Act, and the Income-tax Act, 1961 ...; and (d) advance tax payments,
    taxes deducted or collected at source at the credit of the taxpayer as on the date of application"; (7) "valid for
    such period of the tax year, as may be specified in the certificate, unless it is cancelled"; (8) "issued in the
    name of the person responsible for deducting ... and shall be valid only in respect of— (a) a specified payment
    from the specified deductor, to the extent of the amount specified in the certificate". Rule 209 (Form 126, a
    certificate for no deduction) is for banks, insurers and businesses with a branch in India (its Table), not for
    individuals, and rule 213(2) leaves those to rule 209.
  - e-Filing portal, Income Tax Forms FAQs 6 to 8: section 395(1) corresponds to section 197; "A certificate issued
    under Section 197 of the Income Tax Act, 1961 shall remain valid for payments/credits made on or after 1st April,
    2026 provided that it is issued for lower/Nil deduction of tax in respect of projected receivable for tax year
    2026-27"; "The payee must make an application in form No. 128 ... The application process will be available
    through the TRACES portal or the e-filing portal, similar to the existing process."
Not confirmed, hedged on the page: who the "prescribed income-tax authority" of section 395(6) is and whether its
conditions are in force; how long the Assessing Officer takes; the rate the officer will grant (the page shows the rate
that would match the estimated tax, an estimate only). TDS rates and limits are the TDS rate finder's rows
(tools/tds_tcs.py, read from secondary summaries there); the user can type the rate their payer uses. Old numbers 197
and Form 13 are the site's usual mapping.
"""

from tools.tds_tcs import _rows

VERIFIED = "2026-12-26"
SLUG = "lower-tds-certificate-calculator"

# Kinds of receipt offered, from the TDS rate finder's rows (rate, limit, section items). "hp": taxed as house property
# (70% of the rent after the section 22(1)(a) deduction); "biz": business or professional income (receipts less
# expenses); "oth": income from other sources (interest; expenses not taken off).
_PICK = [("prof", "biz"), ("tech", "biz"), ("comm", "biz"), ("ins-comm", "biz"), ("contr-i", "biz"),
         ("rent-bld", "hp"), ("rent-ind", "hp"), ("rent-mach", "biz"),
         ("int-other", "oth"), ("int-bank", "oth"), ("int-bank-senior", "oth"), ("int-sec", "oth")]
_BY = {r["id"]: r for r in _rows()}
KINDS = [dict(id=k, head=h, name=_BY[k]["name"], rate=_BY[k]["rate"], thr=_BY[k]["thr"], mode=_BY[k]["mode"],
              sec=_BY[k]["n25"], old=_BY[k]["old"]) for k, h in _PICK]
KINDS.append(dict(id="other", head="oth", name="Something else, or a payment to a non-resident (type the rate)",
                  rate=None, thr=0, mode="none", sec="", old=""))

ACT = ("Income-tax Act, 2025: section 395(1) lower or no deduction certificate, Gazette page 419; section 395(5), page "
       "420; section 22(1)(a), page 47", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026, section 86: section 395(1)(c) substituted and section 395(6) inserted (application to a "
      "prescribed income-tax authority, verified electronically)", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, rule 213: Form 128, what the Assessing Officer considers, validity, the certificate "
         "names each payer (PDF, e-filing portal)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FAQ = ("e-Filing portal: Income Tax Forms FAQs 6 to 8 (section 395(1) replaces 197; old certificates for 2026-27 stay "
       "valid; Form 128 through TRACES or the e-filing portal)",
       "https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms")

CSS = (".ltc .seg button{white-space:normal;height:auto;min-height:40px;padding:6px 8px;line-height:1.25}"
       ".ltc-l{margin:6px 0;padding-inline-start:22px}.ltc-l li{margin:6px 0}")

MONTHS = ["April", "May", "June", "July", "August", "September", "October", "November", "December", "January",
          "February", "March"]


def tools(ui):
    fs, seg, sel, fld, opt, rep = ui.fs, ui.seg, ui.sel, ui.fld, ui.opt, ui.rep
    kopts = [(k["id"], k["name"]) for k in KINDS]
    months = [(str(i + 1), m + (" 2026" if i < 9 else " 2027")) for i, m in enumerate(MONTHS)]
    form = ('<div class="ltc">'
            + fs("You",
                 seg("res", "Residence for tax", [("res", "Resident"), ("nr", "Non-resident")], p="res")
                 + fld("age", "Age on 31 March 2027", "Blank counts as under 60", "40", p="age")
                 + seg("regime", "Regime", [("new", "New"), ("old", "Old")], "The new regime is the default", p="regime"))
            + rep("rc", "Receipts that have TDS cut", (
                sel("kind_{i}", "What is it?", kopts, pick="prof")
                + fld("amt_{i}", "Amount for the tax year", "Expected for April 2026 to March 2027, from this kind of payer")
                + fld("rate_{i}", "TDS rate, %", "Blank: the usual rate for this payment. Type the rate your payer uses", "",
                      dec=True)
                + fld("exp_{i}", "Expenses against it", "Fees, commission and machinery hire only: costs you claim. Rent "
                      "of a building and interest ignore this")),
                label="Receipt", add="Add another receipt", most=10)
            + fs("The rest of your year",
                 fld("salary", "Salary", "Gross, for the year", p="salary")
                 + fld("other", "Other income", "Interest and other income with no TDS in the list above")
                 + fld("ded", "Old-regime deductions", "80C, 80D and the rest (now sections 123 to 154); used only in the old regime")
                 + fld("paid", "TDS on salary and other income, and advance tax", "Tax already paid or to be cut on income outside the list above"))
            + fs("The certificate",
                 sel("from", "Month a certificate could start", months, "Payments from this month on; earlier ones "
                     "keep the TDS already cut", pick="1"))
            + opt("The cost of waiting (optional)",
                  fld("wait", "Months you expect to wait for the refund", "From the end of the tax year to the refund; "
                      "your own estimate", "", dec=True)
                  + fld("earn", "What the money would earn, % a year", "For example your deposit or loan rate", "",
                        dec=True))
            + "</div>")
    return [dict(
        slug=SLUG,
        group="money", also=["filing", "business"], order=43, who=["biz", "landlord", "nri"],
        name="Lower TDS certificate calculator",
        blurb="Is a lower or nil TDS certificate (Form 128) worth it? Your TDS against your tax, the cash held until a "
              "refund, and the rate that matches your tax.",
        keywords=["lower tds certificate", "nil tds certificate", "form 128", "form 13", "section 197", "section 395",
                  "lower deduction certificate", "tds more than tax", "excess tds refund", "freelancer tds",
                  "rent tds", "commission tds", "interest tds"],
        h1="Lower TDS certificate: is it worth applying?",
        title="Lower TDS certificate calculator: Form 128, section 395 (old 197)",
        desc="Will your TDS be more than your tax? See the cash held until a refund and the rate a lower or nil TDS "
             "certificate (Form 128) would need to match your tax.",
        lede="For anyone whose rent, fees, commission or interest has TDS cut at a rate higher than their own tax. Enter "
             "the year's receipts and other income to see the TDS, the tax, the cash held back until a refund, and the "
             "overall rate a certificate would need from the month it could start.",
        form=form,
        script="t/lower-tds.js",
        layout="stack",
        data=dict(kinds=KINDS, months=MONTHS),
        example={"kind_1": "prof", "amt_1": "1800000", "exp_1": "600000", "from": "4"},
        empty="Enter a receipt to see the TDS against your tax.",
        out_title="Lower TDS certificate, tax year 2026-27",
        related=["lower-tds-certificate", "claim-a-tds-refund", "form-15g-15h", "lower-tds-when-an-nri-sells-property"],
        next=[("tds-rate-finder", "TDS rate finder"), ("refund-estimator", "Refund estimator"),
              ("lower-or-nil-tds-on-business-receipts", "Which form, and who applies", "en"),  # round-81 lower-or-nil-tds-on-business-receipts
              ("tds-reconciliation", "Match your TDS with Form 26AS"),
              ("nri-property-tds-calculator", "Selling property as an NRI? TDS on the sale")],
        assume="Information, not advice. Receipts are taken as spread evenly over the year; a receipt at or below its "
               "yearly TDS limit has no TDS. Rent of a building counts at 70% (section 22(1)(a)); fees and commission "
               "count after the expenses you enter. The matching rate is an estimate: the Assessing Officer decides "
               "the rate (rule 213(3)).",
        css=CSS,
        sections=[
            ("How it works", ui.steps([
                ("TDS for the year", "Each receipt times its TDS rate, if it is above the yearly limit on the TDS rate "
                 "finder. With the other TDS and advance tax you enter, this is what will be paid in for you."),
                ("Tax for the year", "Your income (salary, rent after the 30% deduction of section 22(1)(a), fees "
                 "and commission after expenses, interest, other income) through this site's slab data, in the regime "
                 "you pick."),
                ("Cash held back", "If the TDS and other payments are more than the tax, the difference comes back only "
                 "as a refund after you file. That is the cash a certificate could free."),
                ("The rate that matches", "From the month a certificate could start, the tax not yet covered, divided by "
                 "the receipts still to come. Nil if what is already paid covers the tax."),
            ])),
            ("The law", ui.table(["Point", "What it says", "Where"], [
                ["Who applies", "The payee may apply to the Assessing Officer for deduction at a lower rate or no "
                 "deduction", "Section 395(1)(a) of the Income-tax Act, 2025 (old 197)"],
                ["When it is given", "If the officer is satisfied that your total income justifies it", "Section 395(1)(b)"],
                ["What the payer does", "Deducts at the rate in the certificate, or nothing, till its validity",
                 "Section 395(1)(c), as substituted by the Finance Act, 2026"],
                ["The form", "Form No. 128 (old Form 13)", "Rule 213(1) of the Income-tax Rules, 2026"],
                ["What the officer looks at", "Tax on your estimated income for the year, the last four years, any tax "
                 "you owe, and advance tax, TDS and TCS already at your credit", "Rule 213(3)"],
                ["How long it lasts", "The period of the tax year written in it, unless cancelled", "Rule 213(7), section 395(5)"],
                ["Which payers", "It names each payer and the amount; it covers only that payer's payments, up to that "
                 "amount", "Rule 213(8)"],
            ]) + "<p>The Finance Act, 2026 also added section 395(6): the application may be filed before a "
                 "\"prescribed income-tax authority\", which checks it electronically and issues or rejects it. Who that "
                 "authority is and the conditions are set by rules; this page has not confirmed that the route is open "
                 "yet. Rule 209 (Form 126) is for banks, insurers and businesses with a branch in India, not for "
                 "individuals.</p>"),
            ("Apply, step by step", ui.steps([
                ("Estimate the year", "Work out the year's receipts, expenses, other income and deductions, as above."),
                ("Gather the payers' details", "Each payer's name, TAN and the amount you expect from them: the "
                 "certificate names them (rule 213(8))."),
                ("File Form 128", "The e-filing portal says the application is through the TRACES portal or the e-filing "
                 "portal (Income Tax Forms FAQ 8). Have your last returns and this year's estimate ready."),
                ("Send the certificate to each payer", "They deduct at the certified rate on payments from then on. Earlier "
                 "TDS stays; you claim it in your return."),
                ("Pay the balance yourself", "A certificate lowers TDS, not tax. Any tax still due is advance tax."),
            ])),
            ("A worked example", "<p>Asha, a resident freelancer aged 34 in the new regime, expects ₹18 lakh of "
             "professional fees and ₹6 lakh of expenses. Her clients deduct 10%: ₹1,80,000 for the year. Her income is "
             "₹12 lakh, on which the rebate leaves no tax in the new regime, so all ₹1,80,000 would come back only as a "
             "refund. If a nil certificate could start in July, April to June have had ₹45,000 cut already; the other "
             "₹1,35,000 would stay with her during the year. Enter her figures to see it.</p>"),
            ("Questions", ui.faq([
                ("I get bank interest. Do I need this?", "If your tax for the year is nil and you are eligible, a Form 121 "
                 "declaration (old 15G or 15H) to the bank is simpler: see the "
                 + ui.tool("form-15g-15h-checker", "Form 121 checker") + ". A certificate suits fees, rent, commission, "
                 "and anyone with some tax to pay."),
                ("I sell property as an NRI. Is this the page?", "The certificate is the same section, but the sum is "
                 "different: see " + ui.tool("nri-property-tds-calculator", "TDS on property bought from an NRI") + "."),
                ("My old Form 13 certificate covers 2026-27. Is it still good?", "The e-filing portal says a section 197 "
                 "certificate issued for tax year 2026-27 receipts stays valid for payments from 1 April 2026 (Income "
                 "Tax Forms FAQ 7)."),
                ("Will I get the rate shown here?", "Not necessarily. The officer looks at the points in rule 213(3), "
                 "including your past four years and any tax you owe. The figure here is an estimate from what you "
                 "enter."),
                ("Does a nil certificate mean no tax?", "No. It only stops TDS. If your estimate was too low, you pay the "
                 "tax yourself, with interest if advance tax was due."),
                ("Is my data sent anywhere?", "No. The sum runs in your browser; nothing is uploaded."),
            ])),
        ],
        sources=[ACT, FA, RULES, FAQ],
        verified=VERIFIED,
    )]
