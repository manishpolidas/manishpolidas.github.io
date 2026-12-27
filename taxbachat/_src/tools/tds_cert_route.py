"""Which certificate route lowers TDS or TCS on a payment (round 81, English only): payee (Form 128), payer to a non-resident (Form 129), branch of a
foreign business (Form 126), or buyer (Form 128 or 127). lower-tds-certificate-calculator tells a payee if it is worth it, and at what rate; it does
not pick the route. Script: static/t/tds-cert-route.js. Tests: tests/tds_cert_route.json. CSS prefix: none.

Read on 27 December 2026:
  - Income-tax Act, 2025 (egazette 265620), section 395, page 419: (1)(a) "the payee may make an application before the Assessing Officer for
    deduction of income-tax at a lower rate or no deduction"; (2)(a) "The person responsible for paying to a non-resident any sum as mentioned in
    section 393(2) (Table: Sl. No. 17), may make an application ... where he considers that the whole of such sum would not be chargeable"; (c)
    tax only "on that proportion of sum which is chargeable"; (3)(a) the buyer, "for collection of tax at a lower rate" (no mention of nil).
    Section 395(5), page 420: cancellation. Section 393(2) Table Sl. No. 17, page 407: "any other sum chargeable ... not being income chargeable
    under the head 'Salaries'". Section 397(2)(f), page 421: no certificate without a valid PAN. Section 400(3), page 424: notified payers
    must apply. Section 394(2), page 418: the buyer's declaration.
  - Finance Act, 2026 (egazette 271439), section 86: section 395(1)(c) substituted, 395(6) inserted (another prescribed authority).
  - Income-tax Rules, 2026 as first notified: rule 209 (Form 126), 212 (Form 127), 213 (Form 128), 214 (Form 129).
Not settled or not sourced, hedged on the page: (a) who the authority in section 395(6) is and if that route is open; (b) time taken to decide; (c)
what else the forms ask for (their text is not in our source); (d) which payers are notified under section 400(3); (e) treaty relief."""
VERIFIED = "2026-12-27"
SLUG = "lower-or-nil-tds-on-business-receipts"
ACT = ("Income-tax Act, 2025: section 395, certificates (Gazette pages 419 to 420); section 393(2) Table Sl. No. 17, payments to non-residents (page "
       "407); section 397(2), PAN (pages 420 to 421); section 400(3) (page 424)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 86, changes to section 395", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026 as first notified: rules 209, 213 and 214, Forms 126, 128 and 129; rule 212, Form 127",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")


def tools(ui):
    fld, seg, sel, chk, y = ui.fld, ui.seg, ui.sel, ui.chk, ui.TAX_YEAR
    form = (
        ui.fs("The payment",
              sel("who", "Who are you?", [("", "Choose one"), ("payee", "I receive the money, and TDS is cut"),
                                          ("payer", "I pay the money, and must deduct TDS"),
                                          ("buyer", "I buy something, and the seller collects TCS")], pick="")
              + seg("nres", "Is the person receiving the money a non-resident?", [("no", "No"), ("yes", "Yes")], "For TCS: is the buyer a non-resident?", p="no")
              + sel("kind", "What is the payment for?", [
                  ("fee", "Fees, services, contract or commission"), ("roy", "Royalty or technical services"), ("rent", "Rent"), ("int", "Interest"),
                  ("div", "Dividend"), ("goods", "Goods, property or other payment"), ("sal", "Salary"),
                  ("own", "Non-resident income with its own TDS line: funds, listed bonds, sports fees")], pick="fee")
              + sel("part", "How much is taxable in India?", [("ns", "Not sure"), ("part", "Only part of it"), ("all", "All of it"), ("none", "None of it")],
                    "Only if you are paying a non-resident", pick="ns")
              + ui.date("pdate", "Expected payment date", "The next one, if there are several"))
        + ui.fs("The tax held back",
                fld("amt", "Amount", "In rupees, all payments the certificate should cover", "20,00,000")
                + fld("rate", "Rate without a certificate, %", "As the payer or seller says", "10", dec=True)
                + fld("want", "Rate you will ask for, %", "0 for nil. Only for a payee or a buyer", "2", dec=True)
                + fld("share", "Share you think is taxable, %", "Only if you are paying a non-resident", "40", dec=True))
        + ui.opt("If it applies",
                 chk("nopan", "The person receiving the money, or the buyer, has no valid PAN")
                 + chk("make", "Buyer: the goods are scrap, timber, liquor, tendu leaves or minerals that I will use to make something")
                 + chk("many", "More than 100 payers, not all known yet")
                 + chk("npo", "The applicant is a registered charity or an exempt body")
                 + sel("br", "The payee is a foreign business with a branch in India", [("no", "No"), ("bank", "Yes, a bank or an insurer"), ("oth", "Yes, another business")], pick="no")
                 + chk("brok", "The branch has five years of returns filed and no tax in default", "Not a bank or insurer? It also needs five years in India and fixed assets above ₹50 lakh. "
                       "A bank or insurer must receive the money for itself")
                 + ui.date("cend", "An earlier certificate ends on", "To see when to apply again")))
    return [dict(
        slug=SLUG, group="business", also=["money", "nri"], order=44, who=["biz", "nri"],
        name="Lower or nil TDS: which certificate",
        title=f"Lower or nil TDS certificate: which form, FY {y}",
        desc=f"Want less TDS on a payment in FY {y}, or paying a non-resident? See who must apply, whether it is Form 128, 129 or 126, what to gather and "
             "how long it lasts.",
        blurb="Want less TDS or TCS on a payment? Who must apply, which form, what to gather, and how long the certificate lasts.",
        keywords=["lower tds certificate", "nil tds certificate", "section 395", "section 197", "section 195(2)", "form 128", "form 129", "form 126",
                  "form 13", "form 15e", "payer application non resident", "lower tcs certificate"],
        h1="Lower or nil TDS: which certificate to ask for",
        lede="A certificate from the tax officer can reduce the tax held back from a payment. Who applies depends on who is paid and what for. "
             "Enter the payment to get the right form and the papers to gather.",
        form=form, script="t/tds-cert-route.js",
        example={"who": "payer", "nres": "yes", "kind": "fee", "part": "part", "amt": "2000000", "rate": "20", "share": "40"},
        empty="Choose who you are and what the payment is for.",
        out_title="Your route",
        next=[("lower-tds-certificate-calculator", "You are paid? See if it is worth it, and what rate", "en"),
              ("foreign-remittance-paperwork-checker", "Paying someone abroad? The bank’s forms", "en"),
              ("dtaa-benefit-checker", "Does a tax treaty lower the TDS?"),
              ("advance-ruling-eligibility-checker", "Tax itself unclear? Ask for an advance ruling", "en"),  # round-82 advance-ruling-eligibility-checker
              ("tcs-seller-ledger", "You are the seller? List your TCS", "en")],
        assume="The rate and the taxable share are your own figures. TDS is the amount times your rate, so include any surcharge and cess in the rate.",
        sections=[
            ("The four routes", ui.table(["You are", "Form", "What it gives"], [
                ["Paid with TDS, resident or not", "Form 128", "A lower rate, or nil"],
                ["Paying a non-resident, and only part is taxable", "Form 129", "TDS only on the taxable part"],
                ["A foreign business with a branch in India that meets the conditions", "Form 126", "Nil TDS"],
                ["A buyer with TCS collected", "Form 128", "A lower rate"],
            ]) + "<p>All four are under section 395 of the 2025 Act. It replaces old section 197 (payee) and section 195(2) (payer).</p>"),
            ("A worked example", "<p>A company will pay ₹20,00,000 to a foreign firm for a project. It thinks only 40% of the work is taxable in India. "
             "Its TDS rate, with everything included, is 20%.</p>" + ui.table(["", "TDS"], [
                 ["With no certificate", "₹4,00,000"], ["If the officer agrees to 40%", "₹1,60,000"]])
             + "<p>The company applies itself, in Form 129, before it pays. ₹2,40,000 more reaches the foreign firm.</p>"),
            ("What the officer looks at", ui.bullets([
                "Tax on the estimated income of the year.", "Tax for the last four years.", "Tax still owed.", "Advance tax, TDS and TCS already paid this year.",
            ]) + "<p>For Form 129, the officer looks at these for the person being paid, and at any tax treaty.</p>"),
            ("Mistakes to avoid", ui.bullets([
                "<b>Applying after the payment.</b> The certificate works only while it is valid. Tax already held back is claimed in the return.",
                "<b>Paying more than the certificate says.</b> It is good only up to the amount in it.",
                "<b>Using one payer’s certificate for another.</b> Each payer must be named, unless the officer issued it in your name for many payers.",
            ])),
            ("Questions", ui.faq([
                ("Can I apply for a resident vendor?", "No. For a resident, only the person who is paid can apply."),
                ("Does nil TDS mean no tax?", "No. It only means nothing is held back. You still work out your tax and pay it."),
                ("I am selling property as a non-resident. Is this for me?", "Yes, use the payee route. The "
                 + ui.tool("nri-property-tds-calculator", "NRI property TDS calculator") + " shows the amount at stake."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department.",
        sources=[ACT, FA, RULES], verified=VERIFIED,
    )]
