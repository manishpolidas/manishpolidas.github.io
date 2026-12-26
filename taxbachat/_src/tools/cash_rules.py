"""Cash rules checker: taking loans, deposits and property advances (section 185; old 269SS), receiving ₹2 lakh or
more (section 186; old 269ST) and repaying loans, deposits and property advances (section 188; old 269T) of the
Income-tax Act, 2025, with the penalties of sections 450, 451 and 453 and the reasonable-cause rule of section 470.
Script: static/t/cash-rules.js. Tests: tests/cash_rules.json. CSS prefix: cr-. See _src/TOOLS.md."""

VERIFIED = "2026-12-22"

ACT = ("Income-tax Act, 2025 as published in the Gazette of India (Extraordinary, Part II, Section 1): Chapter XII, "
       "sections 185, 186, 188 and 189; penalties in sections 450, 451, 453 and 470 (e-Gazette)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
RULES = ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rule 48, other electronic modes of payment for "
         "sections 185, 186 and 188 (Income Tax Department)",
         "https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf")

# Every figure of the law the script uses. The script reads them from here.
LAW = dict(
    take=20000,     # section 185(1): "is ₹ 20000 or more"
    recv=200000,    # section 186(1): "an amount of ₹ 200000 or more"
    repay=20000,    # section 188(1): "is ₹ 20000 or more"
    pacs=200000,    # sections 185(4) and 188(4): "₹ 200000" for a primary agricultural credit society and its member
)
# Who the other side is. ex: exempt under section 185(2) and 188(3) when taking from them or repaying to them.
PARTIES = [
    ("other", "Anyone else: a friend, employer, business or buyer", False),
    ("rel", "A relative", False),
    ("bank", "A bank, post office savings bank or co-operative bank", True),
    ("govt", "The Government", True),
    ("corp", "A corporation set up by a Central or State Act, or a Government company", True),
    ("pacs", "A primary agricultural credit society or primary co-operative agricultural and rural development bank", False),
]

CSS = (".cr-k[hidden],.cr-m[hidden]{display:none!important}"
       ".cr-do{margin:8px 0 0;padding-left:20px}.cr-do li{margin:4px 0}")


def tools(ui):
    fld, chk, fs, seg, sel, opt, tool = ui.fld, ui.chk, ui.fs, ui.seg, ui.sel, ui.opt, ui.tool

    def k(kinds, inner):
        """Part of the form shown only for some kinds of money (cash-rules.js hides the rest)."""
        return f'<div class="cr-k" data-k="{kinds}">{inner}</div>'

    row = (fld("amt_{i}", "Amount", "In cash, or by a cheque or draft that is not account payee", "1,00,000")
           + ui.date("d_{i}", "Date", "Payments on the same day are added together"))
    form = (
        fs("What is happening",
           seg("kind", "The money", [("take", "Taking a loan"), ("recv", "Receiving money"), ("repay", "Repaying a loan")],
               "A loan includes a deposit, and an advance for a house or land you are selling")
           + sel("party", "The other side", [(v, t) for v, t, _ in PARTIES],
                 "Who lends to you, pays you or is repaid. There is no exception for relatives")
           + seg("mode", "How it is paid", [("cash", "Cash"), ("bank", "Through a bank")],
                 "Cash includes a bearer cheque or a cheque or draft that is not account payee. Through a bank: account "
                 "payee cheque or draft, NEFT, RTGS, IMPS, UPI, net banking, a debit or credit card")
           + k("take repay", '<div class="cr-m">' + chk("mem", "You are a member of that society",
                                 "Only for a primary agricultural credit society or rural development bank") + "</div>"))
        + k("take", fs("The loan you are taking",
                       fld("amt", "This loan, deposit or property advance", "All of it, even if it comes in parts", "25,000")
                       + fld("unpaid", "Earlier loans from the same person still unpaid",
                             "Due for repayment or not, on the day you take this one", "0")
                       + chk("agri", "You both have only farm income",
                             "Both of you have agricultural income and neither has any income taxable under the Act")))
        + k("recv", ui.rep("r", "Money you receive from one person", row, label="Payment", add="Add a payment",
                           least=1, most=30, note="A sale, a fee, a gift, wedding money. A loan goes under Taking a loan.")
               + fs("Do the payments belong together?",
                    chk("one", "They are all for one transaction", "One sale, one deal or one bill, paid in parts")
                    + chk("event", "They are all for one event or occasion", "A wedding, a birthday or a festival")))
        + k("repay", fs("The loan you are repaying",
                        fld("loan", "The loan, deposit or property advance", "The amount you took, not just this instalment",
                            "18,000")
                        + fld("intr", "Interest payable on it", "It counts towards the limit", "0")
                        + fld("others", "Other loans from the same person you still hold that day, with interest",
                              "Leave 0 if none", "0")))
    )
    bad_all = ui.table(["Section (old number)", "What it covers", "Limit", "Penalty section (old)"], [
        ["185 (269SS)", "Taking a loan, deposit or an advance for immovable property", "₹20,000 or more, with earlier "
         "unpaid amounts from the same person added", "450 (271D)"],
        ["186 (269ST)", "Receiving money for anything else: a sale, a fee, a gift", "₹2 lakh or more from one person in "
         "a day, for one transaction, or for one event", "451 (271DA)"],
        ["188 (269T)", "Repaying a loan, deposit or property advance", "₹20,000 or more with interest, or all loans "
         "from that person together", "453 (271E)"],
    ])
    t = dict(
        slug="cash-rules-checker", group="money", also=["business", "family"], order=60,
        name="Cash rules checker: loans, receipts and repayments",
        blurb="Can you take, receive or repay this in cash? The ₹20,000 and ₹2 lakh limits of sections 185, 186 and 188, "
              "and what to do instead.",
        keywords=["cash", "cash loan", "269ss", "269st", "269t", "271d", "271da", "271e", "185", "186", "188",
                  "cash gift", "wedding cash", "property advance", "₹2 lakh cash", "20000 cash", "cash limit"],
        h1="Cash rules checker: loans, receipts and repayments",
        lede="Taking a loan of ₹20,000 or more in cash, receiving ₹2 lakh or more in cash, or repaying a loan of "
             "₹20,000 or more in cash can each draw a penalty equal to the amount. Tell us what is happening to see "
             "whether cash is allowed, which section says so, and what to do instead.",
        form=form, script="t/cash-rules.js", css=CSS,
        data=dict(law=LAW, ex=[v for v, _, e in PARTIES if e]),
        example={"kind": "recv", "amt_1": "100000", "d_1": "2027-02-10", "amt_2": "150000", "d_2": "2027-02-12",
                 "event": True},
        empty="Enter an amount to see whether cash is allowed.",
        out_title="Cash rules, Income-tax Act, 2025",
        assume="Assumes every amount is with one person, and that you are not a bank, a co-operative bank or the "
               "Government. It does not cover notifications the Central Government may issue to exempt more people "
               "or receipts.",
        small="Information, not advice. Penalties are imposed by the Assessing Officer; none is imposed if you show "
              "reasonable cause (section 470).",
        sections=[
            ("The three rules", bad_all + "<p>The penalty sections say the Assessing Officer may impose a penalty "
             "equal to the loan, deposit, sum or amount taken, received or repaid (sections 450, 451 and 453). No "
             "penalty is imposed if you prove there was reasonable cause (section 470).</p>"),
            ("What counts as through a bank", "<p>An account payee cheque, an account payee bank draft, the electronic "
             "clearing system through a bank account, or another electronic mode in rule 48 of the Income-tax Rules, "
             "2026: credit card, debit card, net banking, IMPS, UPI, RTGS, NEFT, BHIM Aadhaar Pay and full-KYC digital "
             "rupee wallets. Anything else, including a bearer cheque or a cheque that is not account payee, is treated "
             "as cash here.</p>"),
            ("Taking a loan (section 185)", ui.bullets([
                "No one may take a loan, deposit or specified sum (money for selling a house or land, whether or not the "
                "sale happens) of ₹20,000 or more except through a bank.",
                "Earlier loans from the same person that are still unpaid are added: with ₹15,000 unpaid, a new ₹6,000 "
                "cash loan makes ₹21,000 and is not allowed. With ₹20,000 already unpaid, no new cash loan is allowed at "
                "all.",
                "It does not apply to loans from or by the Government, a bank, post office savings bank or co-operative "
                "bank, a corporation set up by a Central or State Act, a Government company, or a body the Central "
                "Government notifies (section 185(2)).",
                "It does not apply when both of you have agricultural income and neither has income taxable under the "
                "Act (section 185(3)).",
                "For a member and a primary agricultural credit society or primary co-operative agricultural and rural "
                "development bank, the limit is ₹2 lakh (section 185(4)).",
            ])),
            ("Receiving money (section 186)", ui.bullets([
                "No one may receive ₹2 lakh or more in cash from one person in a day, for a single transaction, or for "
                "transactions about one event or occasion from one person.",
                "Splitting does not help: ₹1 lakh on 10 February and ₹1.5 lakh on 12 February for the same wedding "
                "makes ₹2.5 lakh for one occasion. A car sold for ₹3 lakh is one transaction however many days it is "
                "paid over.",
                "Gifts from relatives are not exempt. A gift can be tax-free and still break this rule.",
                "It does not apply to receipts by the Government or a bank, to loans and deposits (those fall under "
                "section 185), or to receipts the Central Government notifies (section 186(2)).",
                "The penalty is on the person who receives the money, not the one who pays.",
            ])),
            ("Repaying a loan (section 188)", ui.bullets([
                "No one may repay a loan, deposit or specified advance except through a bank if the loan with its "
                "interest, or all loans and deposits from that person held that day with interest, is ₹20,000 or more.",
                "The test is the loan, not the instalment: ₹5,000 paid back in cash on a ₹50,000 loan is not allowed.",
                "Interest counts: a ₹18,000 loan with ₹2,500 interest is ₹20,500.",
                "It does not apply to loans from the Government, a bank, post office savings bank, co-operative bank, a "
                "corporation set up by a Central or State Act, a Government company or a notified body (section 188(3)).",
                "For a primary agricultural credit society or rural development bank and its member, the limit is ₹2 "
                "lakh (section 188(4)).",
                "There is no farm-income exception for repaying.",
            ])),
            ("Paying cash as a business", f"<p>A business that pays more than ₹10,000 in cash to one person in a day "
             f"loses the deduction for it (section 36(4), old 40A(3)). That rule is about your expenses, not loans; it is "
             f"in the {tool('business-expense-calculator', 'business expense calculator')}.</p>"),
            ("Questions", ui.faq([
                ("Can I take a ₹50,000 loan in cash from my father?", "No. Section 185 has no exception for relatives. "
                 "Take it by bank transfer or account payee cheque."),
                ("Can I receive ₹2 lakh in cash as a wedding gift?", "Not from one person for the wedding, even over "
                 "several days. ₹1,99,999 is under the limit; ₹2,00,000 is not."),
                ("Can I repay my bank loan EMI in cash?", "Section 188 does not apply to loans from a bank. The bank "
                 "may have its own cash limits."),
                ("What if I sell my house and the buyer pays an advance in cash?", "An advance for a house or land is "
                 "a specified sum under section 185: ₹20,000 or more in cash is not allowed, whether or not the sale "
                 "goes through. Returning it in cash falls under section 188."),
            ])),
        ],
        next=[("gift-tax-calculator", "Is a gift taxable?"),
              ("marriage-expense-planner", "Plan a wedding budget"),
              ("business-expense-calculator", "Business expenses and cash payments"),
              ("unexplained-cash-tax-calculator", "Asked to explain a deposit or cash?", "en"),
              ("property-buyer-checklist", "Buying a home? The buyer’s tax checklist"),  # round-64 property-buyer-checklist
              ("compliance-penalty-finder", "Fees and penalties for other missed rules"),  # round-64 compliance-penalty-finder
              ("high-value-transaction-report-checker", "Will your bank report big cash deposits?", "en"),  # round-65 high-value-transaction-report-checker
              ("pan-quoting-checker", "Does the deal need your PAN or Form 97?", "en"),  # round-65 pan-quoting-checker
              ("before-you-pay-checker", "Before a big purchase: TCS, PAN, cash and reporting", "en")],  # round-66 before-you-pay-checker
        sources=[ACT, RULES], verified=VERIFIED,
    )
    return [t]
