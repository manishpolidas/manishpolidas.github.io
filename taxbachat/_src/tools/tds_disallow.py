"""TDS missed on a business cost: how much of the cost is not deductible, the added tax, and the year it comes back.
Script: static/t/tds-disallow.js, with t/tds-late.js for the interest (one engine for this page, the relief page and the TDS
late interest calculator).

Read on 2026-12-27 in the Gazette text of the Income-tax Act, 2025 (no amendment of sections 35 or 398 found in the Finance
Act, 2026):
  - section 35(b)(i), page 59 (old 40(a)(ia)): "30% of any sum payable to a resident, on which tax is deductible at source under
    Chapter XIX-B and during the tax year, such tax has not been deducted or, after deduction, has not been paid up to the due
    date specified in section 263(1)"; (A) if deducted "in any subsequent year, or ... during the tax year but paid after the due
    date", 30% "shall be allowed as a deduction in computing the income of the tax year, in which such tax has been paid"; (B)
    where 398(2) applies, "deemed to have deducted and paid the tax on such sum on the date on which the return has been filed
    by the payee".
  - section 35(b)(ii), page 59 (old 40(a)(i)): "any interest, royalty, fees for technical services or other sum chargeable under
    this Act which is payable (A) outside India; or (B) in India to a non-resident (which is not a company) or to a foreign
    company": the whole sum, with the same two rules.
  - section 263(1)(c) as substituted by the Finance Act, 2026: the due dates (tools/unpaid_dues.py DUE).
Not settled, hedged on the page: tax deducted (or deemed deducted) after 31 March but paid by the due date (the words "during
the tax year" are followed, so it moves to the year of payment); a deposit by a payer who never deducted; part deduction."""

from tools.tds_late import RATES
from tools.unpaid_dues import DUE, YEAR, _words

SLUG = "tds-not-deducted-expense-disallowance"
VERIFIED = "2026-12-27"
PCT = {"r": 30, "n": 100}   # section 35(b)(i) "30% of any sum payable to a resident"; 35(b)(ii) the whole sum

ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 35(b)(i) and (ii) (page 59) and section 398(2) and (3) "
       "(pages 422 to 423)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026: section 263(1)(c) of the 2025 Act as substituted (return due dates)",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

KINDS = [("rent", "Rent"), ("prof", "Professional or technical fees"), ("contr", "Contractor or job work"),
         ("comm", "Commission or brokerage"), ("int", "Interest"), ("other", "Something else")]


def tools(ui):
    fld, fs, seg, sel, date = ui.fld, ui.fs, ui.seg, ui.sel, ui.date
    y = ui.TAX_YEAR
    end, aug, octo, nov = _words(YEAR["to"]), _words(DUE["aug"]), _words(DUE["oct"]), _words(DUE["nov"])
    row = (
        sel("kind_{i}", "What you paid for", KINDS)
        + fld("amt_{i}", "Amount of the cost", "The amount you are claiming, before TDS", "2,00,000")
        + sel("res_{i}", "Who was paid", [("r", "Resident in India"), ("n", "Non-resident, or payable outside India")])
        + fld("tds_{i}", "TDS on it", "Optional, for the interest", "20,000")
        + date("due_{i}", "Date the TDS was due", "When you paid or credited it, whichever came first")
        + date("ded_{i}", "Date you deducted it", "Blank if you never did")
        + date("paid_{i}", "Date you deposited it", "Blank if not yet")
        + date("payee_{i}", "Date the payee filed their return", "Only if you never deducted, and the payee counted this income, paid "
               "the tax and an accountant certifies it"))
    form = (
        ui.rep("costs", "Costs with a TDS problem", row, label="Cost", add="Add another cost", least=1, most=30)
        + fs("Your return and tax",
             sel("rdue", "Your return’s due date", [
                 ("aug", f"{aug}: business, accounts not audited"),
                 ("oct", f"{octo}: a company, or accounts audited"),
                 ("nov", f"{nov}: transfer pricing report (section 172)")])
             + sel("ent", "Who runs the business", [
                 ("ind", "You, as an individual or HUF"), ("firm", "A firm or LLP"), ("co", "A company, lower rate for smaller turnover"),
                 ("cobig", "A company, higher rate"), ("co200", "A company under section 200 (old 115BAA)")])
             + fld("inc", f"Taxable income for {y}", "With all these costs claimed", "15,00,000")
             + '<div class="td-k">' + seg("regime", "Regime", [("new", "New"), ("old", "Old")], p="regime") + "</div>")
        + ui.opt("Counting months of interest",
                 seg("mc", "Count part of a month as", [("cal", "Each calendar month touched"), ("date", "Months from the start date")],
                     "The Act does not say which. Calendar months give the same or more."), "Optional"))
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=47, who=["biz"],
        name="Missed TDS on a cost: what is disallowed",
        title=f"TDS not deducted: expense disallowed, FY {y}",
        desc=f"Paid rent, fees or a contractor without TDS? See how much of the cost is disallowed for FY {y}, the added tax, and the year it "
             "comes back.",
        blurb="Paid rent, fees or a contractor without cutting TDS? See how much of the cost is disallowed, the added tax and when it comes back.",
        keywords=["40(a)(ia)", "40(a)(i)", "section 35(b)", "tds not deducted expense disallowed", "30% disallowance", "tds disallowance",
                  "rent without tds", "contractor without tds", "professional fees no tds", "foreign payment without tds"],
        h1="Missed TDS on a business cost: what is disallowed",
        lede="Closing your books and found rent, fees or a contractor paid without TDS? Enter each cost to see how much you can’t deduct "
             "this year, the added tax, the year it comes back and the last date to fix it. Nothing leaves your browser.",
        form=form, script="t/tds-disallow.js", scripts=["t/tds-late.js"], layout="stack",
        data=dict(r=RATES, due=DUE, year=YEAR, pct=PCT, kinds=dict(KINDS)),
        example={"kind_1": "rent", "amt_1": "600000", "res_1": "r", "tds_1": "60000", "due_1": "2026-08-10",
                 "kind_2": "prof", "amt_2": "200000", "res_2": "r", "tds_2": "20000", "due_2": "2026-12-15", "ded_2": "2027-02-10",
                 "paid_2": "2027-05-20",
                 "kind_3": "contr", "amt_3": "400000", "res_3": "r", "tds_3": "8000", "due_3": "2026-09-30", "payee_3": "2027-07-25",
                 "rdue": "oct", "ent": "firm", "inc": "2000000"},
        empty="Add a cost: the amount and the date its TDS was due.",
        out_title="Costs disallowed for missed TDS",
        assume="For a business or profession that claims actual costs, not presumptive tax. It takes your word that TDS was due on each cost, and "
               "that all of it was missed or late. Added tax is at this year’s rates, before any minimum tax. Information, not advice.",
        related=["business-expenses"],
        next=[("tds-default-relief-payee-filed", "Payee already paid the tax? Check the relief", "en"),
              ("tds-statement-correction-window", "Mistake in a filed TDS statement? Last date to correct it", "en"),  # round-80 tds-statement-correction-window
              ("tds-late-interest-fee-calculator", "Interest and late fee, step by step"),
              ("foreign-remittance-paperwork-checker", "Paying someone abroad? The forms your bank wants", "en"),  # round-80 foreign-remittance-paperwork-checker
              ("tds-rate-finder", "Was TDS due at all? Check the limit and rate"),
              ("unpaid-dues-deduction-checker", "Other costs that count only when paid", "en")],
        sections=[
            ("How much is disallowed", ui.table(["Payment", "Not deductible", "Section"], [
                ["To a resident", f"{PCT['r']}% of the amount", "35(b)(i), old 40(a)(ia)"],
                ["To a non-resident, or payable outside India, and taxable in India", "All of it", "35(b)(ii), old 40(a)(i)"]])
             + f"<p>This happens when the TDS was not deducted during the tax year, or was deducted but not paid by the due date of your own "
             f"return. For {y} that means deducting by {end} and paying by {aug}, {octo} or {nov}, depending on your business.</p>"),
            ("When it comes back", ui.bullets([
                "<b>You pay the TDS later.</b> The disallowed amount is deductible in the tax year in which the TDS is paid.",
                "<b>The payee has already paid the tax.</b> If you qualify for the relief, the TDS counts as deducted and paid on the day the "
                "payee filed the return. The amount comes back in the year of that date.",
                "<b>You do nothing.</b> The amount stays disallowed, and interest keeps running."])),
            ("A worked example", f"<p>A firm with taxable income of ₹20,00,000 and a return due on {octo} finds three problems.</p>"
             + ui.table(["Cost", "What happened", "Not deductible", "Comes back"], [
                 ["Rent, ₹6,00,000", "No TDS yet", "₹1,80,000", "Year the TDS is paid"],
                 ["Fees, ₹2,00,000", "Deducted late in February 2027, paid in May 2027", "Nil", "Not needed"],
                 ["Contractor, ₹4,00,000", "No TDS, but the payee filed on 25 July 2027 and qualifies", "₹1,20,000", "2027-28"]])
             + f"<p>In all, ₹3,00,000 is added back for {y}. At a firm’s rate with cess, that is ₹93,600 more tax.</p>"),
            ("What is not settled", ui.bullets([
                f"<b>Deducted after {end}, paid before your return is due.</b> The Act looks at tax not deducted “during the tax year”, so this "
                "page moves the amount to the year of payment. It shows the amount affected, so you can ask a chartered accountant.",
                "<b>TDS you paid yourself without deducting.</b> The page treats the deposit date as the date of deduction too.",
                "<b>Only part of the TDS was missed.</b> The section does not say how to split the cost. Get advice before you enter part of it."])),
            ("Questions", ui.faq([
                ("Is the disallowed amount lost for good?", "No. It moves to the year the TDS is paid, or counts as paid."),
                ("Does paying the interest fix the deduction?", "No. The deduction depends on the TDS itself. Interest is a separate amount."),
                ("I am a small business owner. Did I have to deduct TDS?", "Not always. Many individuals and HUFs below a turnover limit do not "
                 "have to deduct on business costs. Check with the " + ui.tool("tds-rate-finder", "TDS rate finder") + " first. If no TDS was "
                 "due, nothing is disallowed."),
                ("What about costs of an earlier year?", "Costs up to 31 March 2026 fall under the 1961 Act. This page does not work them out."),
            ])),
        ],
        sources=[ACT, FA], verified=VERIFIED,
    )]
