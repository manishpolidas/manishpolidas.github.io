"""High-value transaction report checker: which of a person's transactions in a year a bank, card issuer, company,
authorised forex dealer, registrar, insurer or audited seller reports to the department in its statement of
financial transaction (section 508(1) of the Income-tax Act, 2025, old 285BA; rule 237 of the Income-tax Rules,
2026, old rule 114E). Script: static/t/sft-report.js. Tests: tests/sft_report.json. CSS prefix: sf-. English only
(round 65). See _src/TOOLS.md.

Read on 2026-12-26:
  - Income-tax Act, 2025 (Gazette of India, 21 August 2025, egazette 265620):
      section 508(1) (Gazette page 476): any person "who is responsible for registering, or, maintaining books of
        account or other document containing a record of any specified financial transaction ... shall furnish a
        statement regarding such specified financial transaction"; 508(2): "for such period, within such time and in
        the form and manner, as may be prescribed"; 508(3): the kinds of "specified financial transaction".
      section 63(1) (Gazette page 97): "Tax audit" (the sellers in item 12 of the rule 237 Table).
      section 2(105) (Gazette page 22): "stamp duty value".
    The Finance Act, 2026 (egazette 271439) does not amend section 508; its section 96 (new section 427(3)) and
    section 103 (new section 454) set the fee and penalty on a reporter who files late. The fee and penalty are
    worked out in compliance-penalty-finder, not here.
  - Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026), rule 237:
      (1) "shall be furnished in respect of all transactions as specified in sub-rule (2) in a financial year in Form
          No. 165";
      (2) Table, items 1 to 12, read line by line: 1(a) cash for drafts, pay orders, banker's cheques "ten lakh rupees
          or more, for a person having Permanent Account Number; or ... ₹ 500000 or more, for a person not having"
          one; 1(b) pre-paid instruments, ten lakh; 1(c) cash deposits or withdrawals in current accounts "fifty lakh
          rupees or more"; 2 cash deposits in other accounts (not current, not time deposit), ten lakh / ₹5,00,000
          without PAN, bank or post office; 3 time deposits "other than a time deposit made through renewal", ten
          lakh; 4 credit card bills "(i) ₹ 100000 or more, in cash; or (ii) ten lakh rupees or more, by any other
          mode"; 5 bonds or debentures from the issuer, ten lakh; 6 shares issued by the company (with share
          application money), ten lakh; 7 buy-back "other than the shares bought in the open market", ten lakh; 8
          foreign currency from an authorised person, ten lakh / ₹5,00,000 without PAN; 9 immovable property
          "purchase or sale or gift or joint development agreement", "Amount of forty-five lakh rupees or more; or
          ... stamp duty value ... at forty-five lakh rupees or more"; 10 stamp paper from Stock Holding Corporation,
          ₹2,00,000 in one transaction (₹1,00,000 without PAN); 11 insurance premium ₹5,00,000 (₹2,50,000 without
          PAN); 12 cash for goods or services "Amount exceeding ₹ 200000", reported by "Any person who is liable for
          audit under section 63";
      (3) except for items 9, 10 and 12, the reporting person adds up all accounts of the same nature and all
          transactions of the same nature "recorded or maintained in respect of that person during the financial
          year", (c) "attribute the entire value ... to all the person, in a case where the account is maintained or
          transaction is recorded in the name of more than one person", (d) applies the limit "separately to deposits
          and withdrawals" for item 1(c);
      (5) "on or before the 31st May, immediately following the financial year in which the transaction is
          registered or recorded".
Not in the text, so hedged on the page: how each entry appears in the AIS; whether buying listed shares on a stock
exchange counts under item 6 (the page reads "issued by the company" as fresh issues only); old numbers 285BA and rule
114E are the usual 1961 mapping (the 1961 text was not re-read); amendments to rule 237 after 20 March 2026 were not
checked.
"""

VERIFIED = "2026-12-26"
SLUG = "high-value-transaction-report-checker"

ACT = ("Income-tax Act, 2025: section 508 (statement of financial transaction), Gazette page 476; section 63 (tax "
       "audit), Gazette page 97 (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 237 and its Table, Form No. 165 (PDF, e-filing "
         "portal)", "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# Reporting levels of rule 237(2), Table, column 3. Statutory amounts, not Budget figures. "np" is the level for a
# person without a PAN where the rule gives one. "gt": the rule says "exceeding" (item 12); every other item says
# "or more". "one": checked per transaction, not added up over the year (items 9, 10 and 12; rule 237(3)).
# Each row: id, Table item, what it is, level, level without PAN, who reports, flags.
ITEMS = [
    ("sav", "2", "Cash deposited in savings and other accounts (not current accounts or fixed deposits)",
     1000000, 500000, "The bank, co-operative bank or post office", ""),
    ("curd", "1(c)", "Cash deposited in current accounts", 5000000, None, "The bank or co-operative bank", ""),
    ("curw", "1(c)", "Cash withdrawn from current accounts (including bearer cheques)", 5000000, None,
     "The bank or co-operative bank", ""),
    ("dd", "1(a)", "Cash paid for bank drafts, pay orders or banker’s cheques", 1000000, 500000,
     "The bank or co-operative bank", ""),
    ("td", "3", "New fixed or time deposits (not renewals)", 1000000, None,
     "The bank, post office, nidhi or deposit-taking NBFC", ""),
    ("ccc", "4(i)", "Credit card bills paid in cash", 100000, None, "The bank or company that issued the card", ""),
    ("cco", "4(ii)", "Credit card bills paid any other way", 1000000, None, "The bank or company that issued the card", ""),
    ("bond", "5", "Bonds or debentures bought from the company or institution that issues them", 1000000, None,
     "The company or institution that issues them", ""),
    ("shr", "6", "Shares bought from the company that issues them (public issue, rights issue, application money)",
     1000000, None, "The company that issues them", ""),
    ("bb", "7", "Shares sold back to a listed company in a buy-back (not on the open market)", 1000000, None,
     "The listed company buying back", ""),
    ("fx", "8", "Foreign currency bought: cash, forex card loads, travellers’ cheques, foreign spends on a card",
     1000000, 500000, "The authorised dealer or money changer (an authorised person under FEMA)", ""),
    ("prem", "11", "Insurance premium paid", 500000, 250000, "The insurance company", ""),
    ("prop", "9", "Property bought, sold, gifted or given under a joint development agreement", 4500000, None,
     "The Registrar or Sub-Registrar", "one"),
    ("stp", "10", "Stamp paper bought from Stock Holding Corporation of India, in one purchase", 200000, 100000,
     "Stock Holding Corporation of India", "one"),
    ("cash", "12", "Cash paid in one purchase of goods or services from a business that has a tax audit", 200000, None,
     "The seller, if it must get its accounts audited (section 63)", "one gt"),
]

CSS = ".sf-do{margin:8px 0 0;padding-inline-start:20px}.sf-do li{margin:4px 0}"


def tools(ui):
    fld, chk, fs, seg, opt, tool = ui.fld, ui.chk, ui.fs, ui.seg, ui.opt, ui.tool
    lakh = ui.lakh

    def f(i, label, small, ph="0"):
        return fld(i, label, small, ph)

    form = (
        fs("About you",
           seg("pan", "Do you have a PAN?", [("y", "Yes"), ("n", "No")],
               "Without a PAN, some reports start at a lower amount")
           + chk("joint", "Some of these accounts or deals are in joint names",
                 "The whole amount counts for each holder"))
        + fs("Bank and post office, tax year 2026-27",
             f("sav", "Cash you deposited in savings accounts at one bank",
               "Add up every savings account you hold at that bank, for the whole year", "6,00,000")
             + f("td", "New fixed deposits at one bank or NBFC", "Leave out renewals of an old deposit")
             + f("dd", "Cash paid for bank drafts or pay orders at one bank", "")
             + opt("Current accounts (business)",
                   f("curd", "Cash deposited in current accounts at one bank", "")
                   + f("curw", "Cash withdrawn from current accounts at one bank", "Deposits and withdrawals are checked separately"),
                   small="For shops and businesses"),
             "Each bank adds up only the accounts it holds for you. With more than one bank, enter the bank with the largest figure, "
             "then check the others.")
        + fs("Cards, investments and insurance",
             f("ccc", "Credit card bills paid in cash, one card issuer", "All cards from that bank or company, for the year")
             + f("cco", "Credit card bills paid any other way, one card issuer", "UPI, net banking, auto-debit, cheque", "4,80,000")
             + f("shr", "Shares bought from the company that issued them", "A public or rights issue, with application money; "
                 "not shares bought on the stock exchange")
             + f("bond", "Bonds or debentures bought from the issuer", "")
             + f("bb", "Shares sold back in a buy-back offer", "Not sales on the stock exchange")
             + f("fx", "Foreign currency bought from one dealer", "Forex card loads, travellers’ cheques, foreign cash, card spends abroad")
             + f("prem", "Insurance premium paid to one insurer", "All your policies with that insurer", "60,000"))
        + fs("One-off deals",
             f("prop", "Price of a property you bought, sold, gifted or developed", "One deal", "52,00,000")
             + f("sdv", "Its stamp duty value", "The value the stamp office adopts; leave 0 if you don’t know")
             + f("cash", "Largest cash payment for one purchase from a business", "A shop, jeweller, car dealer, hospital")
             + f("stp", "Stamp paper bought from Stock Holding Corporation, in one purchase", ""))
    )

    lv = lambda a: lakh(a) if a >= 100000 else ui.inr(a)  # noqa: E731
    table = ui.table(["Rule 237 item", "Transaction", "Reported at (with PAN)", "Without PAN", "Who reports"], [
        [it, what, ("more than " if "gt" in fl else "") + lv(a) + ("" if "gt" in fl else " or more"),
         (lv(b) + " or more") if b else "Same", who]
        for _, it, what, a, b, who, fl in ITEMS])

    t = dict(
        slug=SLUG, group="filing", also=["money", "invest"], order=46,
        name="High-value transaction report checker",
        blurb="Will your bank, card issuer, insurer or the registrar report this year’s deposits, card bills, investments "
              "or property deal? Rule 237’s levels.",
        keywords=["sft", "statement of financial transaction", "high value transaction", "285ba", "114e", "rule 237",
                  "form 165", "form 61a", "cash deposit 10 lakh", "credit card 1 lakh cash", "property 45 lakh", "ais",
                  "reported to income tax", "section 508", "big transactions"],
        h1="High-value transaction report checker",
        lede="Banks, card issuers, insurers, companies, forex dealers and property registrars report big transactions "
             "to the Income Tax Department each year. Enter your year’s totals to see which of them will be reported, "
             "by whom, and what to keep ready. Being reported is not a tax.",
        desc="Will your bank, card issuer, insurer or registrar report your cash deposits, card bills, FDs, shares or "
             "property deal? Rule 237 levels for 2026-27.",
        form=form, script="t/sft-report.js", css=CSS, layout="stack",
        data=dict(items=[dict(id=i, item=it, what=w, lim=a, np=b, who=who, one="one" in fl, gt="gt" in fl)
                         for i, it, w, a, b, who, fl in ITEMS]),
        example={"pan": "y", "sav": "1200000", "cco": "1050000", "prem": "60000", "prop": "4200000", "sdv": "4600000"},
        empty="Enter a year’s total to see whether it is reported.",
        out_title="Reported in the statement of financial transaction",
        assume="Reads the Act and rule 237 as notified on 20 March 2026. It checks each reporter’s levels on what you "
               "enter; it does not see your other banks or accounts, and does not cover the separate reports on "
               "interest, dividends and share sales used to pre-fill returns (rule 237(6)).",
        small="Information, not advice. A transaction being reported does not mean tax is due, or that a notice will "
              "follow.",
        sections=[
            ("What gets reported, and by whom", "<p>Section 508(1) of the Income-tax Act, 2025 (old 285BA) makes "
             "banks, registrars and other prescribed persons file a statement of financial transaction. Rule 237 of the "
             "Income-tax Rules, 2026 (old rule 114E) says what goes in it, in Form No. 165, for each financial year:</p>"
             + table.replace("<table", '<table class="sf-tb"', 1)
             + "<p>Every level is “or more” except the cash purchase from an audited business, which is reported "
               "only above ₹2 lakh. The Table also has payments for prepaid payment instruments (item 1(b), ₹10 lakh "
               "or more in the year), which this page does not ask about.</p>"),
            ("How the amounts are added up", ui.bullets([
                "Each reporter adds up all your accounts and transactions of the same kind that it holds, over the "
                "financial year (rule 237(3)(a) and (b)). Your bank adds your savings accounts at that bank; it does "
                "not know about your other banks. Two banks with ₹6 lakh of cash each are both under ₹10 lakh.",
                "Joint accounts: the reporter gives the whole value to every holder (rule 237(3)(c)). ₹12 lakh "
                "deposited in a joint account is reported against each of the holders at ₹12 lakh.",
                "For current accounts, cash deposits and cash withdrawals are checked separately against ₹50 lakh "
                "(rule 237(3)(d)).",
                "Property, stamp paper and cash purchases are checked one deal at a time, not added up (rule 237(3) "
                "leaves out items 9, 10 and 12).",
                "Property is reported if the price or the stamp duty value (section 2(105)) is ₹45 lakh or more.",
            ])),
            ("When it is filed, and where you see it", "<p>Reporters file Form No. 165 on or before 31 May after the "
             "financial year ends (rule 237(5)). What they report usually shows in your Annual Information Statement "
             "(AIS) on the e-filing portal; how each entry is labelled there is not set out in the rule. Check it with "
             f"the {tool('ais-matcher', 'AIS and Form 26AS matcher')}. A reporter who files late pays a fee (section "
             f"427(3), as substituted by the Finance Act, 2026): see the {tool('compliance-penalty-finder', 'compliance penalty finder')}.</p>"),
            ("Reported is not taxed", ui.bullets([
                "Depositing your own savings, paying your card bill or buying a policy is not income. The report tells "
                "the department the money moved; you may be asked where it came from if your return does not explain it.",
                "Keep the source ready: salary slips, bank statements, a sale deed, a gift letter from a relative, the "
                "business’s cash book.",
                "Cash you cannot explain can be taxed at a special rate: the "
                + tool("unexplained-cash-tax-calculator", "unexplained cash calculator") + " shows how.",
                "Receiving ₹2 lakh or more in cash is itself not allowed for the seller (section 186, old 269ST): the "
                + tool("cash-rules-checker", "cash rules checker") + " has the details.",
            ])),
            ("Questions", ui.faq([
                ("Will depositing ₹10 lakh in cash in my savings account bring a notice?", "Your bank reports it if "
                 "the year’s cash deposits at that bank reach ₹10 lakh (₹5 lakh without a PAN). A report is not a "
                 "notice. If your return and records explain the cash, there is usually nothing more to do; keep "
                 "the proof."),
                ("I paid my credit card bill of ₹12 lakh by UPI. Is that reported?", "Yes, if the bills paid to that "
                 "card issuer in the year come to ₹10 lakh or more by any mode other than cash. In cash, the level is "
                 "₹1 lakh."),
                ("Does buying shares on the stock exchange count?", "Item 6 is about money a company receives for "
                 "shares it issues, such as a public or rights issue. Shares bought from another investor on the "
                 "exchange are not that, as this page reads the rule; the sale value of shares you sell reaches "
                 "the AIS through separate reports."),
                ("Do renewals of fixed deposits count?", "No. Rule 237 leaves out a time deposit made through renewal "
                 "of another time deposit."),
            ])),
        ],
        next=[("ais-matcher", "Check your AIS against your return"),
              ("tax-notice-risk-checker", "Which parts of your return may draw a notice"),
              ("scrutiny-notice-first-response", "Already got a scrutiny or inquiry notice? Your first reply", "en"),  # round-80 scrutiny-notice-first-response
              ("cash-rules-checker", "Cash limits on loans, receipts and repayments"),
              ("compliance-penalty-finder", "Fees and penalties for missed filings"),
              ("credit-card-reward-calculator", "Paying by credit card? What your card rewards are worth", "en"),  # round-66 credit-card-reward-calculator
              ("bank-statement-tax-sifter", "Find the cash deposits in your bank statement", "en"),  # round-67 bank-statement-tax-sifter
              ("before-you-pay-checker", "Before a big purchase: TCS, PAN, cash and reporting", "en"),  # round-66 before-you-pay-checker
              ("tax-message-scam-checker", "A message about a reported transaction? Check it for scam signs", "en")],  # round-66 tax-message-scam-checker
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
