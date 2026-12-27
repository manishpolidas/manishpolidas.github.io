"""Paying a foreign vendor or freelancer: which part of Form 145, and whether Form 146 or an Assessing Officer's order is needed (round 80,
English only). repatriation-calculator does this for an NRI's own NRO money; this page is for the payer. Script: static/t/remit-forms.js.
Rates: TYPES in tools/biz_dtaa.py. Tests: tests/remit_forms.json. CSS prefix: none.

Read on 27 December 2026:
  - Income-tax Rules, 2026 as first notified, rule 220: (1) "any sum chargeable under the Act": Part A if the payment or the year's aggregate
    "does not exceed ₹ 500000"; Part B above it with "a certificate or order ... under section 395(1) or (2)"; Part C above it with Form 146;
    (2) Part D, not chargeable; (3) nothing for a sum not chargeable if by an individual without prior RBI approval, by an IFSC unit, or of a
    nature on the specified list; (4) digitally signed, or a signed printout, "prior to remitting the payment". Rule 214: Form 129. Rule 217.
  - Income-tax Act, 2025 (egazette 265620): section 397(3)(d), page 421; section 395(1) and (2), page 419; section 393(2) Table Sl. No. 17,
    page 407; section 462, the penalty, page 461.
  - Finance Act, 2026 (egazette 271439), First Schedule, Part II: 20% on royalty, technical fees and foreign-currency loan interest.
Not settled or not sourced, hedged on the page: (a) the ₹5 lakh line per payee or for all payees; (b) what each bank asks for; (c) whether a given
service is taxable in India (the user says); (d) surcharge; (e) a certificate under section 395(6), which rule 220 does not name."""
from tools.biz_dtaa import TYPES

VERIFIED = "2026-12-27"
SLUG = "foreign-remittance-paperwork-checker"
RULES = ("Income-tax Rules, 2026 as first notified: rule 220, Forms 145 and 146; rule 214, Form 129; rule 217, payee with no PAN",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
ACT = ("Income-tax Act, 2025: section 395, certificates and orders (Gazette page 419); section 397(3)(d), information on payments abroad "
       "(page 421); section 462, penalty (page 461)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: First Schedule, Part II, TDS rates for non-residents", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
# value: (label, on the rule 220(3) list)
NAT = [("fts", "Technical, professional or freelance service", 0), ("roy", "Software, licence or royalty", 0), ("ads", "Online advertising or cloud service", 0),
       ("comm", "Commission to an agent abroad", 0), ("loan", "Interest on a foreign-currency loan", 0), ("div", "Dividend", 0), ("asset", "Buying property or shares from a non-resident", 0),
       ("goods", "Import of goods, or an advance for them", 1), ("travel", "Travel: business, medical, pilgrimage or education abroad", 1),
       ("gift", "Personal gift or donation abroad", 1), ("office", "Running your office abroad", 1), ("invest", "Investment abroad, or a loan to a non-resident", 1),
       ("refund", "Refund or price cut on exports", 1), ("bid", "Payment for international bidding", 1), ("oth", "Something else", 0)]


def tools(ui):
    fld, seg, sel, chk = ui.fld, ui.seg, ui.sel, ui.chk
    data = dict(line=500000, pen=100000, nat={k: dict(list=x) for k, _, x in NAT}, dom={k: TYPES[k]["dom"] for k in ("fts", "roy", "loan", "div")})
    form = (
        ui.fs("The payment",
              sel("rwho", "Who is paying", [("biz", "A business, firm or company"), ("ind", "An individual"), ("ifsc", "A unit in an IFSC, such as GIFT City")], pick="biz")
              + seg("rres", "Is the payee resident in India?", [("no", "No"), ("yes", "Yes")], "A foreign company counts as No", pick=0)
              + sel("rnat", "What it is for", [(k, t) for k, t, _ in NAT], pick="fts")
              + fld("ramt", "Amount you are sending now", "In rupees, before TDS", "3,00,000")
              + fld("rprior", "Taxable payments already made this tax year", "To this payee since 1 April, before TDS", "4,00,000"))
        + ui.fs("Tax and certificates",
                sel("rtax", "Is it taxable in India?", [("ns", "Not sure"), ("yes", "Yes"), ("part", "Only part of it"), ("no", "No")],
                    "Under Indian law and any tax treaty", pick="ns")
                + sel("rheld", "Certificate you already have", [("none", "None"), ("ca", "Accountant’s Form 146"), ("ao", "Assessing Officer’s certificate or order")], pick="none")
                + seg("rpan", "Does the payee have a PAN?", [("no", "No"), ("yes", "Yes")], pick=0))
        + ui.opt("TDS estimate, treaty and RBI approval",
                 fld("rrate", "TDS rate, %", "From your accountant or the treaty. Blank uses the normal rate where there is one", "10", dec=True)
                 + fld("rpart", "Taxable part of this payment", "Only if part of it is taxable")
                 + chk("rtreaty", "You are using a treaty rate")
                 + seg("rrbi", "Does it need prior RBI approval?", [("no", "No"), ("yes", "Yes")], "Matters for an individual. Most ordinary payments do not", pick=0), "Optional"))
    return [dict(
        slug=SLUG, group="business", also=["nri", "money"], order=43,
        name="Foreign payment forms checker",
        title=f"Paying abroad: Form 145 part and Form 146, FY {ui.TAX_YEAR}",
        desc=f"Paying a foreign vendor or freelancer in FY {ui.TAX_YEAR}? See which part of Form 145 (old 15CA) to file, if you need Form 146 (old 15CB), and the papers for your bank.",
        blurb="Paying a foreign vendor or freelancer: which part of Form 145 to file, whether an accountant’s Form 146 is needed, and the bank checklist.",
        keywords=["15ca", "15cb", "form 145", "form 146", "foreign vendor payment", "pay foreign freelancer", "remittance form", "form 129", "bank asks for 15ca"],
        h1="Paying someone abroad: which forms your bank needs",
        lede="Your bank wants forms before it sends money to a foreign vendor or freelancer. Answer a few questions to see which part of Form 145 "
             "applies, whether an accountant must certify it, and what to collect.",
        form=form, script="t/remit-forms.js", data=data,
        example={"rwho": "biz", "rres": "no", "rnat": "fts", "ramt": "300000", "rprior": "400000", "rtax": "yes", "rheld": "none", "rpan": "no"},
        empty="Enter the amount you are sending now, in rupees.",
        out_title="The form and the papers",
        next=[("dtaa-benefit-checker", "Does a tax treaty lower the TDS?"),
              ("lower-or-nil-tds-on-business-receipts", "Only part of it taxable? Ask for a certificate", "en"),  # round-81 lower-or-nil-tds-on-business-receipts
              ("advance-ruling-eligibility-checker", "Large deal, unclear tax? Ask for an advance ruling", "en"),  # round-82 advance-ruling-eligibility-checker
              ("no-pan-higher-tds-rate", "Payee has no PAN? The higher rate", "en"),
              ("nri-treaty-paper-pack", "Papers the payee needs for treaty relief", "en"),
              ("tds-not-deducted-expense-disallowance", "Skipped the TDS? What you lose as a deduction", "en"),
              ("wrongly-borne-tds-refund", "Bore the TDS yourself and none was due? Claim it back", "en"),  # round-81 wrongly-borne-tds-refund
              ("transfer-pricing-applicability-checker", "Is the payee a group company? Check the transfer pricing report", "en"),  # round-82 transfer-pricing-applicability-checker
              ("repatriation-calculator", "Sending your own NRO money? Use this instead")],
        assume=f"For tax year {ui.TAX_YEAR}. You say whether the payment is taxable in India. This page does not decide it.",
        sections=[
            ("Which part of Form 145", ui.table(["Part", "When", "Accountant’s Form 146"], [
                ["A", "Taxable in India, and the year’s payments are ₹5 lakh or less", "No"],
                ["B", "Taxable, above ₹5 lakh, with an Assessing Officer’s certificate or order", "No"],
                ["C", "Taxable, above ₹5 lakh, without that order", "Yes"],
                ["D", "Not taxable in India, and not exempt from the form", "No"],
                ["No form", "Not taxable, and exempt under the rule", "No"],
            ]) + "<p>Form 145 replaced Form 15CA, and Form 146 replaced Form 15CB, for tax years from 1 April 2026.</p>"),
            ("When no form is needed", "<p>All of these need the payment to be <b>not taxable in India</b>.</p>" + ui.bullets([
                "An individual is paying, and RBI’s prior approval is not needed.",
                "A unit in an International Financial Services Centre is paying.",
                "The purpose is on the rule’s list of 33, such as imports, travel, studies abroad, gifts, and investment abroad. Fees for services, software and commission are not on it.",
            ])),
            ("A worked example", "<p>A company has paid a foreign engineer ₹4,00,000 this year and owes ₹3,00,000 more. The fee is taxable in India, and there is no order "
             "from the Assessing Officer.</p>" + ui.table(["Step", "Result"], [
                 ["Year’s payments", "₹7,00,000, above ₹5,00,000"],
                 ["Form", "Form 145 Part C, after an accountant’s Form 146"],
                 ["Tax to deduct at 20% plus cess, with no treaty rate", "₹62,400"],
                 ["Engineer receives", "₹2,37,600"]])),
            ("Accountant or Assessing Officer?", ui.bullets([
                "<b>Accountant’s Form 146.</b> The usual way. The accountant certifies the tax position, and you file Part C.",
                "<b>Order on your application, Form 129.</b> For when only part of the sum is taxable. TDS is then due on that part alone.",
                "<b>Certificate on the payee’s application.</b> It can lower the TDS rate or remove it.",
            ])),
            ("Questions", ui.faq([
                ("The freelancer works entirely outside India. Is the fee taxable here?", "It can be. Technical fees and royalty may be taxed in India even when the work "
                 "is done abroad, and a treaty may take that away. Get an accountant’s view before you answer No."),
                ("When do I file?", "Before the money goes. The bank needs the filed form first."),
                ("What if I skip the form?", "The bank will usually stop the payment. The Assessing Officer can also charge a penalty of ₹1 lakh for missing or wrong information."),
                ("Does the form pay the tax?", "No. TDS is deposited separately, and reported in Form 144 for the quarter."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[RULES, ACT, FA], verified=VERIFIED,
    )]
