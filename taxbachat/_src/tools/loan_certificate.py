"""Home loan certificate reader (round 100 G31, English only): the visitor types the totals from the lender's certificate; no file is read. Splits principal, interest and
interest from before the home was ready by borrower, and says what goes to the employer and what goes in the return. What the loan saves in tax is home-loan-tax-calculator.
Script: static/t/loan-certificate.js. Tests: tests/loan_certificate.json. CSS prefix: lc-. Limits come from TB.tax.L (home24b, home24bLow, c80).

Read on 28 December 2026 in the local Gazette text of the Income-tax Act, 2025:
  - 20(1) (pp. 46-47): house property income is of property "owned by the assessee". 21(6), (7): nil value for up to two homes the owner lives in.
  - 22(1)(b) (p. 47): "the amount of any interest payable on such capital"; 22(1)(c): interest "for the said prior period in five equal instalments for the said tax year
    and for each of the four immediately succeeding tax years"; the prior period is before "the tax year in which the property has been acquired or constructed".
  - 22(2): the two limits, five years, and "furnishes a certificate from the person to whom interest is payable"; 22(4) (p. 48): the certificate "shall specify (a) the amount of
    interest payable on capital borrowed". The Act does not use the words provisional or final.
  - 24(1), (2) (p. 48): co-owners with definite shares are taxed on their own share, and each gets the own-home relief individually.
  - 123 (p. 159): "the whole of the amount paid or deposited in the tax year ... as does not exceed Rs 150000". Schedule XV para 1(r) and 3 (pp. 562, 564-565): payment for "purchase or
    construction of a residential house property"; repayment to listed lenders; not repairs after completion. Para 4 serial 3: transfer within five years from the end of the
    tax year of possession.
  - 202(2)(a)(v), (xii) and (b)(ii) (p. 227): new regime. 392(4)(a)(iii) (p. 397): a house property loss given to the employer.
  Finance Act, 2026, section 38: the limits in 22(2) now cover "sub-section (1)(b) and (c)".
  Income-tax Rules, 2026 as first notified, rule 205(2), Form No. 124: serial 3, house interest: "Name, address and Permanent Account Number of the lender"; serial 4, Chapter VIII:
  "Evidence of investment or expenditure". Rule 204(1), Form No. 122: a house property loss.
Not settled, hedged on the page: principal repaid before the home is ready (counted as nil); 202 names 22(1)(b) only, not (c) (counted as nil for an own home); a borrower's share when it
differs from the ownership share; what an employer accepts; the return forms for the year, not seen."""
from taxjs import F, rupees

SLUG = "home-loan-certificate-reader"
VERIFIED = "2026-12-28"

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): sections 20 to 24, house property (pages 46 to 48); section 123 (page 159); section 202 (page 227); "
       "section 392 (page 397); Schedule XV (pages 562 to 565)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026: section 38, the limit also covers interest from before completion", "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, as first notified: rule 204 (Form No. 122) and rule 205 (Form No. 124)", "https://www.incometaxindia.gov.in/en/income-tax-rule-2026")

CSS = (".lc-l{margin:6px 0 0;padding-inline-start:20px}.lc-l li{margin:4px 0}.tt.lc-t th,.tt.lc-t td{text-align:start;white-space:normal}")


def tools(ui):
    fld, sel = ui.fld, ui.sel
    y0 = int(ui.TAX_YEAR[:4])
    yr = lambda y: f"{y}-{(y + 1) % 100:02d}"
    hi, lo, c80 = (rupees(F.L[k]) for k in ("home24b", "home24bLow", "c80"))
    ready = [("0", f"Before April {y0 - 4}, or it was ready when I took the loan")] + [
        (str(y0 - y + 1), yr(y) + (", this year" if y == y0 else "")) for y in range(y0, y0 - 5, -1)] + [("no", "Not ready yet")]
    person = (fld("bsh_{i}", "Share of the loan, %", "Blank means equal shares", "50", dec=True)
              + sel("bow_{i}", "Also an owner of the home?", [("yes", "Yes"), ("no", "No, only a borrower")], pick="yes")
              + sel("brg_{i}", "Tax regime", [("old", "Old regime"), ("new", "New regime")], pick="old")
              + fld("bcc_{i}", "Other 80C savings", "Old regime: PF, PPF, insurance, school fees", "1,00,000"))
    form = (ui.fs("The certificate you have now",
                  fld("pin", "Interest for the year", "Whole loan", "3,00,000") + fld("ppr", "Principal for the year", "Whole loan", "1,60,000"))
            + ui.fs("The home",
                    sel("lcu", "How is it used?", [("self", "We live in it, or it is empty"), ("let", "It is let out")])
                    + sel("lcr", "Tax year you got the home, ready to live in", ready, "April to March", pick="0")
                    + fld("lcb", "Interest from before that year", "Add up the older certificates. Leave out what you already claimed", "4,00,000"))
            + ui.rep("lcp", "The borrowers", person, label="Borrower", add="Add a co-borrower", least=1, most=4, note="Start with yourself.")
            + ui.opt("Final certificate, repairs, late completion",
                     fld("fin", "Interest on the final certificate", "If you have the final one too")
                     + fld("fpr", "Principal on the final certificate", "If you have the final one too")
                     + sel("lcf", "The loan was to", [("buy", "Buy or build the home"), ("fix", "Repair or renovate it")])
                     + ui.chk("lcl", "Ready more than five years after the year you borrowed", f"The limit for a home you live in drops to {lo}")))
    return [dict(
        slug=SLUG, group="money", also=["salary"], order=37, who=["home", "salaried"],
        name="Home loan certificate reader",
        title=f"Home loan interest certificate: what to claim, FY {ui.TAX_YEAR}",
        blurb="Type the totals from your lender’s certificate. See each borrower’s share, what to give the employer and what goes in the return.",
        desc=f"Type the totals from your home loan interest certificate. See each borrower’s share, what to give your employer and what to put in the return, FY {ui.TAX_YEAR}.",
        keywords=["home loan provisional interest certificate", "home loan interest certificate", "provisional certificate or final certificate", "housing loan statement for income tax",
                  "interest certificate for employer", "form 124 home loan", "form 12bb home loan", "joint home loan certificate split", "co borrower share interest", "pre possession interest certificate"],
        h1="What do I do with my home loan certificate?",
        lede="Your lender’s certificate shows the totals for the whole loan. Type them here to see each borrower’s part, what to give the employer now and what to put in the tax return. No file is needed.",
        form=form, script="t/loan-certificate.js", css=CSS, layout="stack",
        example={"pin": "300000", "ppr": "160000", "lcu": "self", "lcr": "1", "lcb": "400000",
                 "bsh_1": "50", "bow_1": "yes", "brg_1": "old", "bcc_1": "100000", "bsh_2": "50", "bow_2": "yes", "brg_2": "new"},
        empty="Enter the interest and principal from the certificate.",
        out_title="What to claim, tax year " + ui.TAX_YEAR,
        next=[("home-loan-tax-calculator", "How much tax the loan saves you"),
              ("home-loan-2-lakh-eligibility", f"{hi} or {lo}? Check your limit", "en"),
              ("rental-income-tax-calculator", "Let out? Work out the rent income"),
              ("salary-tds-other-credits-form-122", "Tell your employer about a house loss", "en"),
              ("proof-gap-rescue", "Proof smaller than you declared?", "en")],
        assume=f"Tax year {ui.TAX_YEAR}. One loan, one home, taken from a bank or housing finance company. A second home you live in shares the same yearly limit. Extra deductions for older "
               "first-home loans are left out.",
        small="Information, not advice. Not the Income Tax Department or any lender.",
        sections=[
            ("A worked example", "<p>Meera and Arun have a joint loan, half each. They got the flat this year. The certificate shows ₹3,00,000 interest and ₹1,60,000 principal. "
             "Before this year they paid ₹4,00,000 of interest. Meera is in the old regime and has put ₹1,00,000 in other tax-saving plans. Arun is in the new regime.</p>"
             + ui.table(["Meera’s part", "Sum", "She claims"], [
                 ["Interest this year", "Half of ₹3,00,000", "₹1,50,000"],
                 ["Interest from before", "Half of ₹4,00,000, then one part of five", "₹40,000"],
                 ["Principal", f"Half is ₹80,000, but her {c80} limit has ₹50,000 left", "₹50,000"]], "lc-t")
             + "<p>Arun claims nothing. In the new regime a home you live in gives no deduction.</p>"),
            ("Provisional or final?", ui.table(["", "Provisional", "Final"], [
                ["When you get it", "Before the year ends", "After 31 March"],
                ["What it shows", "What you should pay by 31 March, if every EMI is paid", "What happened in the full year"],
                ["Use it for", "Proof to your employer, if your employer accepts it", "Your tax return"]], "lc-t")
             + "<p>The Act asks for a certificate of the interest payable. It does not use the words provisional or final. A rate change, a part payment or a missed EMI can make the two differ. "
             "So take the final one before you file.</p>"),
            ("Where each figure goes", ui.table(["Figure", "Employer", "Return"], [
                ["Interest", "Form No. 124, with the lender’s name, address and PAN", "House property part"],
                ["A loss from the house", "Form No. 122, if you want less TDS", "House property part"],
                ["Principal", "Form No. 124, with proof of payment", "Section 123 (old 80C) deduction"]], "lc-t")
             + "<p>Form No. 124 replaced Form 12BB. Employers often use their own screen for it. Each borrower gives only their own share to their own employer.</p>"),
            ("Old and new regime", ui.table(["", "Old regime", "New regime"], [
                ["Interest, home you live in", f"Up to {hi} each owner", "Nothing"],
                ["Interest, home let out", "All of it, against the rent", "All of it, against the rent. A loss cannot cut your salary income"],
                ["Principal", f"Inside the {c80} limit with your other savings", "Nothing"]], "lc-t")),
            ("Before you claim", ui.bullets([
                "<b>Interest counts when it is payable.</b> Principal counts only when you have paid it.",
                "<b>You must own the home.</b> A borrower who is not an owner has no house income to take the interest from.",
                "<b>The home must be ready.</b> Interest from before that year comes off in five equal parts. This page counts no principal until the home is ready. That is the careful reading.",
                "<b>Loan from family or friends?</b> Interest can count with a certificate from them. Principal does not: the law lists the lenders that count.",
                "<b>Selling soon?</b> If you sell within five years from the end of the tax year you got the home, the principal you claimed is added back to your income.",
            ])),
            ("Questions", ui.faq([
                ("I gave my employer the provisional figure. The final one is lower. What now?", "Claim the final figure in your return. You may have a little more tax to pay. If it is still before March, tell your employer."),
                ("I missed the employer’s last date for proofs. Is the claim lost?", "No. You can still claim it in your return. Your employer may cut more TDS till then, and the return settles it."),
                ("The certificate has only my name, but we both pay.", "Ask the lender for one that names both borrowers. Keep bank proof of who paid. Usually the split follows each person’s share in the home and the loan. "
                 "The Act taxes each owner on their own share, but does not say how to split a loan paid unequally."),
                ("Does this page read my PDF?", "No. You type the totals. Nothing is sent anywhere. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[ACT, FA26, RULES], verified=VERIFIED,
    )]
