"""PAN quoting checker: does a transaction need your PAN, a Form No. 97 declaration, or a PAN application first?
Rules 159 to 161 of the Income-tax Rules, 2026, made under section 262 of the Income-tax Act, 2025 (old 139A and
rule 114B to 114E of the 1962 Rules), with the penalty of section 467 and the reasonable-cause rule of section 470.
Script: static/t/pan-quoting.js. Tests: tests/pan_quoting.json. CSS prefix: pq-. English only (round 65).

Read in the text (quotes are the official words; page numbers are the Gazette's):
  - Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026, the PDF on incometax.gov.in), rule 159(1) (Gazette pages
    1656 to 1659): "Every person shall quote his Permanent Account Number in all documents, pertaining to the
    transactions specified in column 2 for value of transaction specified in column 3 of the following Table", items 1
    to 16 as in TXN below; 159(2)(a) a minor "not having any income chargeable to tax" quotes the PAN "of his father or
    mother or guardian"; 159(2)(b) "any person, not being a company or a firm, and who does not have a Permanent
    Account Number, entering into any of the transactions mentioned at Sl. Nos. 11 to 16, shall make a declaration in
    Form No. 97"; 159(3) the same person entering into items 1 to 10, or item 11 "where amount of immovable property
    exceeds forty-five lakh rupees or more, or its value as per stamp valuation authority ... exceeds forty-five lakh
    rupees, shall apply for Permanent Account Number"; 159(5) the column 4 person ensures the PAN is verified or Form
    No. 97 furnished; 159(6) not for the Central and State Governments and consular offices, nor for non-residents on
    items 1, 3, 15 and 16.
  - rule 160 (page 1660): the column 4 person for items 11 to 14 (and 15 and 16 if audited under section 58) files Form
    No. 98 on the Form No. 97 declarations received and keeps Form No. 97 "for a period of six years".
  - rule 161 (pages 1660 to 1661), for section 262(9)(a): "Cash deposit or deposits aggregating to twenty lakh rupees
    or more in a financial year", the same for cash withdrawals, and "Opening of a current account or cash credit
    account"; the PAN is quoted and the receiver "shall ensure that the said number has been duly quoted and
    authenticated"; 161(2) not for the Governments or a consular office.
  - Act, section 262(7)(a) and (9) (Gazette page 289): with no PAN but an Aadhaar number, a person "may furnish or
    intimate or quote his Aadhaar number in lieu of the Permanent Account Number"; 262(9)(a) "quote his Permanent
    Account Number or Aadhaar number ... and also authenticate". Section 262(10)(c) as amended by the Finance Act, 2026,
    section 65 (in force 1 April 2026, section 1(2)(a)): "categories of documents pertaining to, business or
    profession, or other transactions".
  - Form No. 97 (Gazette page 2116), Part-B: the declarant has no PAN and the estimated total income "will be less than
    maximum amount not chargeable to tax". In the 2026 Rules "Form No. 60" is a different form (information under section 511(5)).
  - Act, section 262(1)(a) (Gazette page 288): apply for a PAN if total income "exceeded the maximum amount not
    chargeable to income-tax".
  - Act, section 467(1), (3) and (4) (Gazette page 463): penalty "of ₹10000" for each default; section 470 (page 464):
    none if there was reasonable cause.
"""

VERIFIED = "2026-12-26"

ACT = ("Income-tax Act, 2025, Gazette of India (Extraordinary, Part II, Section 1): section 262 (Gazette pages 288 to 290), "
       "section 467 (Gazette page 463) and section 470 (Gazette page 464) (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rules 159, 160 and 161, Form No. 97 and Form No. 98 "
         "(printed pages 1656 to 1661 of the Gazette) (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")
FA26 = ("Finance Act, 2026, section 65: amendment of section 262(10)(c) of the Income-tax Act, 2025 (e-Gazette)",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

LAKH = 100000
# The figures of rules 159 and 161 and section 467. The script reads them from here.
LAW = dict(
    cash159=10 * LAKH,   # rule 159(1) items 6 and 7: "aggregating to ten lakh rupees or more in a financial year"
    cash161=20 * LAKH,   # rule 161(1) items 1 and 2: "aggregating to twenty lakh rupees or more in a financial year"
    td_one=50000,        # rule 159(1) item 13: "Amount exceeding ₹ 50000"
    td_year=5 * LAKH,    # item 13: "or aggregating to more than ₹ 500000 during a financial year"
    prop=20 * LAKH,      # item 11: "exceeding twenty lakh rupees"
    prop_apply=45 * LAKH,  # rule 159(3)(b): "exceeds forty-five lakh rupees or more"
    penalty=10000,       # section 467(1), (3), (4): "a penalty of ₹10000"
)

# Rule 159(1) Table: key, serial, what you are doing, how the limit works, limit, who checks (column 4).
#   thr: "all" (every such transaction), "gt" (amount exceeding), "cash" (items 6 and 7: the year's total, ten lakh or
#   more), "td" (item 13), "prop" (item 11), "hotel" (item 15: only a cash payment counts), "acct" (item 12).
TXN = [
    ("cc", 1, "Applying for a credit card", "all", 0,
     "the bank, co-operative bank, company or institution issuing the card (its manager, officer or principal officer)"),
    ("demat", 2, "Opening a demat or trading account (depository, participant, custodian or another SEBI-registered person)",
     "all", 0, "the depository, participant, custodian or other SEBI-registered person"),
    ("rbi", 3, "Paying the Reserve Bank for its bonds", "gt", 50000,
     "the officer of the Reserve Bank or of its agency bank"),
    ("mf", 4, "Buying mutual fund units", "gt", 50000, "the mutual fund’s trustee or the person the trustee authorises"),
    ("sec", 5, "A contract to buy or sell securities other than shares (bonds, units, derivatives)", "gt", LAKH,
     "the company’s principal officer, or the stock-broker or other SEBI-registered intermediary"),
    ("cashdep", 6, "Depositing cash in a bank or post office", "cash", 0,
     "the bank’s manager or officer, the postmaster, or the institution’s principal officer"),
    ("cashwd", 7, "Withdrawing cash from a bank or post office", "cash", 0,
     "the bank’s manager or officer, the postmaster, or the institution’s principal officer"),
    ("car", 8, "Buying or selling a motor vehicle or motor cycle that needs registration (not a tractor)", "gt", 5 * LAKH,
     "the person who sells the vehicle"),
    ("unl", 9, "Buying or selling shares of an unlisted company", "gt", LAKH,
     "the principal officer of the company that issued the shares"),
    ("deb", 10, "Paying a company or institution for its debentures or bonds", "gt", 50000,
     "the principal officer of the company or institution issuing them"),
    ("prop", 11, "Buying, selling, gifting or a joint development agreement for a house, flat or land", "prop", 0,
     "the Inspector-General, Registrar or Sub-Registrar under the Registration Act"),
    ("acct", 12, "Opening a bank account (savings, current or other, not a time deposit)", "acct", 0,
     "the bank’s manager or officer, or the institution’s principal officer"),
    ("td", 13, "A fixed or other time deposit with a bank, post office, Nidhi or deposit-taking NBFC", "td", 0,
     "the bank’s manager or officer, the postmaster, or the company’s or institution’s principal officer"),
    ("ins", 14, "Starting an account-based relationship with an insurer (a policy)", "gt", 50000,
     "the insurer’s manager or officer"),
    ("hotel", 15, "Paying a hotel, restaurant, convention centre, banquet hall or event manager (one bill or bills at one time)",
     "hotel", LAKH, "the person issuing the bill"),
    ("goods", 16, "Buying or selling any other goods or services (jewellery, a holiday, a machine)", "gt", 2 * LAKH,
     "the person issuing the bill or other document"),
]
# Non-residents are outside rule 159(1) for these items (rule 159(6)(b)).
NR_FREE = [1, 3, 15, 16]

CSS = (".pq-k[hidden],.pq-m[hidden]{display:none!important}"
       ".pq-do{margin:8px 0 0;padding-inline-start:20px}.pq-do li{margin:4px 0}"
       ".pq-t th,.pq-t td{white-space:normal;text-align:start;min-width:7em}.pq-t td:first-child{min-width:0}")


def tools(ui):
    fld, chk, fs, seg, sel, tool = ui.fld, ui.chk, ui.fs, ui.seg, ui.sel, ui.tool

    def k(kinds, inner):
        """Part of the form shown only for some transactions (pan-quoting.js hides the rest)."""
        return f'<div class="pq-k" data-k="{kinds}">{inner}</div>'

    amt_keys = " ".join(t[0] for t in TXN if t[3] in ("gt", "hotel"))
    form = (
        fs("The transaction",
           sel("txn", "What are you doing?", [(t[0], t[2]) for t in TXN], "The sixteen kinds of transaction in rule 159",
               pick="goods")
           + k(amt_keys, fld("amt", "Amount of this transaction", "One deal or one bill. For an insurance policy, the "
                             "premium for the year", "2,50,000"))
           + k("hotel", seg("mode", "How you pay", [("cash", "Cash"), ("other", "Card, UPI, cheque or transfer")],
                            "Only a cash payment counts for a hotel or event bill"))
           + k("cashdep cashwd", fld("ytd", "Cash in all your bank and post office accounts this financial year",
                                     "The year’s total so far, including this one (1 April to 31 March)", "8,00,000"))
           + k("td", fld("tdone", "This deposit", "", "60,000")
               + fld("tdyear", "All your time deposits this financial year", "Including this one, with this bank or "
                     "office and any other", "60,000"))
           + k("prop", fld("price", "Price, or value in the deed", "", "30,00,000")
               + fld("sdv", "Stamp duty value", "The value the stamp office puts on it. Leave 0 if you don’t know", "0"))
           + k("acct", seg("acct", "Kind of account", [("sav", "Savings or other"), ("cur", "Current or cash credit"),
                                                      ("bsbd", "Basic savings bank deposit account")],
                           "A time deposit has its own item")))
        + fs("You",
             sel("who", "Who is entering into it?", [
                 ("ind", "An individual, HUF, trust or other person (not a company or firm)"),
                 ("cof", "A company or a firm"),
                 ("nr", "A non-resident individual or other non-resident (not a company)"),
                 ("gov", "The Central or a State Government, or a consular office")], pick="ind")
             + seg("pan", "Do you have a PAN?", [("y", "Yes"), ("n", "No")])
             + '<div class="pq-m">' + chk("aadh", "I have an Aadhaar number", "Section 262(7)(a) lets you quote it "
                                         "instead of a PAN") + "</div>"
             + chk("minor", "This is for a minor with no taxable income", "The child’s own PAN is not needed then"))
    )
    rows = []
    for key, sl, what, thr, lim, who in TXN:
        if thr == "all":
            when = "Every such transaction"
        elif thr == "gt":
            when = f"More than {ui.inr(lim)}" + (" a transaction" if sl in (5, 9, 16) else "")
        elif thr == "cash":
            when = "₹10 lakh or more in a financial year, all accounts together (₹20 lakh or more: rule 161 too)"
        elif thr == "prop":
            when = "Price or stamp duty value more than ₹20 lakh"
        elif thr == "acct":
            when = "Every account, except a basic savings bank deposit account and a time deposit"
        elif thr == "td":
            when = "More than ₹50,000 at a time, or more than ₹5 lakh in a financial year"
        else:
            when = "More than ₹1 lakh in cash"
        no_pan = ("Form No. 97" if sl >= 12 else "Form No. 97, or apply for a PAN above ₹45 lakh" if sl == 11
                  else "Apply for a PAN")
        rows.append([str(sl), what, when, no_pan, who])
    table = ui.table(["Item", "Transaction", "When PAN is needed", "No PAN (not a company or firm)", "Who checks it"], rows, "pq-t")

    t = dict(
        slug="pan-quoting-checker", group="money", also=["filing", "invest"], order=44,
        name="PAN quoting checker: PAN, Form 97 or a PAN application",
        blurb="Does a deposit, property deal, car, bill or account need your PAN? Rule 159’s limits, Form 97 if you have none, "
              "and who checks it.",
        keywords=["pan", "quote pan", "pan required", "pan mandatory", "form 60", "form 97", "114b", "rule 159", "rule 161",
                  "cash deposit pan", "pan for property", "pan for jewellery", "pan for fd", "no pan", "aadhaar instead of pan"],
        h1="PAN quoting checker: when a transaction needs your PAN",
        lede="Many transactions need your PAN on the paperwork: a property deal over ₹20 lakh, a car, a large fixed deposit, "
             "₹10 lakh of cash in a year. Pick what you are doing to see whether PAN is needed, what to do if you have none "
             "(Form No. 97 or a PAN application), and who checks it.",
        desc="Check if a deposit, property deal, car, bill or account needs your PAN under rule 159, or Form 97 if you have "
             "none. The limits, and who checks it.",
        form=form, script="t/pan-quoting.js", css=CSS,
        data=dict(law=LAW, nrfree=NR_FREE,
                  txn=[dict(k=t[0], sl=t[1], what=t[2], thr=t[3], lim=t[4], who=t[5]) for t in TXN]),
        example={"txn": "prop", "price": "3500000", "sdv": "3800000", "who": "ind", "pan": "n", "aadh": False},
        empty="Pick the transaction and enter its amount.",
        out_title="PAN quoting, Income-tax Rules, 2026",
        assume="Reads rule 159, 160 and 161 of the Income-tax Rules, 2026 as notified on 20 March 2026. It does not cover the "
               "International Financial Services Centre (IFSC) banking unit exceptions for non-residents and foreign "
               "companies, later amendments to the Rules, or a bank’s own KYC rules, which can ask for PAN anyway.",
        small="Information, not advice. A bank, registrar or seller may ask for your PAN in more cases than the rule lists. "
              "Penalties are imposed by the Assessing Officer; none is imposed if you show reasonable cause (section 470).",
        sections=[
            ("The sixteen transactions in rule 159", table
             + "<p>The amounts are the rule’s own words: “exceeding” means more than the figure, so a bill of exactly "
               "₹2,00,000 does not need PAN under item 16, while cash deposits of exactly ₹10 lakh in a year do under item "
               "6 (“ten lakh rupees or more”). Rule 159 says “financial year”; it runs 1 April to 31 March, the same as "
               "tax year 2026-27.</p>"),
            ("If you have no PAN", ui.bullets([
                "Items 1 to 10 (credit card, demat account, bonds, mutual funds, securities, cash deposits and withdrawals, "
                "vehicles, unlisted shares, debentures): you must apply for a PAN (rule 159(3)(a)). There is no Form No. 97 "
                "route for these.",
                "Items 11 to 16 (property, bank account, time deposit, insurance, hotel or event bill in cash, other goods "
                "and services): you make a declaration in Form No. 97 with the details of the transaction (rule 159(2)(b)). "
                "In Form No. 97 you declare that you have no PAN and that your estimated total income for the year will "
                "be below the level that is not taxed (Form No. 97, Part-B, Gazette page 2116). If your income is above "
                "it, you need a PAN anyway (section 262(1)(a)).",
                "Under the 1962 Rules this declaration was Form 60 (not re-read here). In the 2026 Rules, Form No. 60 is "
                "a different form, so ask for Form No. 97.",
                "Property where the price is above ₹45 lakh, or the stamp duty value is more than ₹45 lakh: you must also "
                "apply for a PAN (rule 159(3)(b)).",
                "Form No. 97 and the rule 159(3) duty to apply are for a person that is not a company or a firm. A company "
                "or firm quotes its PAN.",
                "If you have an Aadhaar number but no PAN, section 262(7)(a) of the Act lets you quote the Aadhaar number "
                "instead, and a PAN is then allotted to you.",
                f"A PAN not linked to Aadhaar can be inoperative: see the {tool('pan-aadhaar-link-guide', 'PAN-Aadhaar link guide')}.",
            ])),
            ("Cash of ₹20 lakh or more, and current accounts (rule 161)", "<p>Cash deposits, or cash withdrawals, of ₹20 lakh "
             "or more in a financial year in one or more of your bank or post office accounts, and opening a current account "
             "or cash credit account, fall under rule 161 as well. You quote your PAN, or your Aadhaar number, and the bank "
             "or post office must check that it is quoted and authenticated (section 262(9)). Rule 161 has no Form No. 97 "
             "route.</p>"),
            ("Who checks it, and what they do", "<p>The person in the last column of the table (the bank, the registrar, "
             "the seller) must make sure your PAN is verified and correctly written, or that Form No. 97 is complete, and "
             "must record it (rule 159(5)). For items 11 to 14, and for items 15 and 16 when the seller’s accounts are "
             "audited, they send the details of each Form No. 97 to the Income Tax Department in Form No. 98 and keep the "
             "Form No. 97 for six years (rule 160). So a Form No. 97 transaction is reported even though you have no PAN.</p>"),
            ("Penalties", "<p>Section 467 of the Act allows the Assessing Officer to impose a penalty of ₹10,000 on a person "
             "who fails to comply with section 262, who quotes a false PAN or Aadhaar number in these documents, or who "
             "fails to quote or authenticate it; and ₹10,000 for each default on the person who must check it. None is "
             "imposed if there was reasonable cause (section 470).</p>"),
            ("Questions", ui.faq([
                ("Do I need PAN to deposit cash in my savings account?", "Under rule 159 item 6, when cash deposits in all "
                 "your bank and post office accounts reach ₹10 lakh in a financial year. Many banks also ask at a lower "
                 "level under their own KYC rules."),
                ("Can I buy jewellery for ₹3 lakh without PAN?", "Item 16 needs PAN above ₹2 lakh a transaction. If you "
                 "are an individual with no PAN, you give Form No. 97. Paying ₹2 lakh or more in cash is a separate "
                 f"problem for the seller: see the {tool('cash-rules-checker', 'cash rules checker')}."),
                ("My child is buying mutual fund units. Whose PAN?", "A minor who has no income chargeable to tax quotes "
                 "the PAN of the father, mother or guardian (rule 159(2)(a))."),
                ("I am a non-resident paying a hotel bill in cash. Is PAN needed?", "No. Rule 159(1) does not apply to a "
                 "non-resident for items 1, 3, 15 and 16 (rule 159(6)(b))."),
            ])),
        ],
        next=[("cash-rules-checker", "Can you pay or receive it in cash?"),
              ("property-buyer-checklist", "Buying a home? The buyer’s tax checklist"),
              ("pan-aadhaar-link-guide", "Is your PAN linked to Aadhaar?"),
              ("pan-correction-guide", "Wrong name or birth date on your PAN? Fix it", "en"),  # round-113
              ("name-mismatch-checker", "Name or date of birth differs on PAN and Aadhaar? Name mismatch checker", "en"),  # round-68 name-mismatch-checker
              ("must-i-file-itr-checker", "Do these transactions mean you must file a return?"),
              ("deposit-interest-tax-calculator", "Tax and TDS on the interest from your deposits"),
              ("before-you-pay-checker", "Before a big purchase: TCS, PAN, cash and reporting", "en")],  # round-66 before-you-pay-checker
        sources=[RULES, ACT, FA26], verified=VERIFIED,
    )
    return [t]
