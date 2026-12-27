"""First-time TDS deductor setup (round 80, English only). Who you are and what you are about to pay: does TDS apply, is a TAN
needed or does a PAN-based challan do, and the deposit, statement and certificate dates. No TDS amount is worked out here.
Script: static/t/first-deductor.js. Tests: tests/first_deductor.json. Limits come from the TDS rate finder rows (tools/tds_tcs.py);
the salary check runs TB.tax.compute.

Read on 27 December 2026.
Income-tax Act, 2025, Gazette text (egazette 265620):
  - Section 397(1)(a) (page 420): "Every person deducting or collecting tax shall apply for allotment of a tax deduction and
    collection account number". Clause (c), who need not, as substituted by the Finance Act, 2026, section 87, from 1 October
    2026: "a person in respect of a transaction where he is required to deduct tax under section 393(1) [Table: Sl. No. 2(i),
    3(i) or 6(ii)]"; a person in 393(4) Sl. No. 12.C(a) for a virtual digital asset; "a resident individual or Hindu undivided
    family" for immovable property under section 393(2) Sl. No. 17; a person notified.
  - Section 393(1) Table (pages 398 to 403): who pays and the limits. Section 402(37) (page 430), "specified person": anyone but an
    individual or HUF, or an individual or HUF whose turnover was above one crore rupees (business) or fifty lakh rupees
    (profession) in "the tax year immediately preceding". Section 402(11)(l) (page 427) says the same for contractors.
  - Section 393(3) Sl. No. 7 (page 409), a firm paying a partner: 10%, limit 20000. Section 393(4) Sl. Nos. 8(b), 9 and 12
    (pages 413 to 414): personal payments to a contractor or professional; virtual digital asset limits 50000 and 10000.
Income-tax Rules, 2026: rule 215 (certificates), 216 (TAN: Form 135; "prior to the deduction", else "within thirty days from the
end of the month in which the tax was deducted"), 218 (deposit), 219 (statements).
Hedged on the page: Form 141 for a non-resident's property is not in rule 219(5) as first notified (it came with the Fifth
Amendment, read for tools/nri_tax.py); Form 141 for a business buying a virtual digital asset (219(5)(d) has no exception, but such
a buyer still needs a TAN); a personal payment above the 6(ii) limit by a person with a large business."""
import tools.tds_tcs as tds
from tools.nri_tax import R26, AMD5

VERIFIED = "2026-12-27"
SLUG = "first-time-tds-deductor-setup"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 393, TDS on payments (Gazette pages 398 to 414); section "
       "397(1), TAN (page 420); section 402(11) and (37), designated and specified persons (pages 427 and 430)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA = ("Finance Act, 2026 (Gazette, 30 March 2026): section 87, who need not have a TAN, from 1 October 2026",
      "https://egazette.gov.in/WriteReadData/2026/271439.pdf")
RULES = ("Income-tax Rules, 2026, as first notified: rules 215 (certificates), 216 (applying for a TAN), 218 (deposit) and 219 "
         "(statements)", R26)

KINDS = [("salary", "Salary or wages to an employee"), ("prof", "Professional or technical fees"), ("contr", "Contractor or labour contract"),
         ("comm", "Commission or brokerage"), ("rent", "Rent to a resident landlord"), ("int", "Interest on a loan or deposit"),
         ("partner", "A firm paying its partner"), ("prop", "Buying property from a resident"),
         ("nriprop", "Buying property from a non-resident"), ("nr", "Any other payment to a non-resident"),
         ("vda", "Buying crypto or another virtual asset")]


def tools(ui):
    fld, sel, seg, tool = ui.fld, ui.sel, ui.seg, ui.tool
    row = {x["id"]: x for x in tds._rows()}
    # Limits held in the rate finder rows; the rest are quoted in the docstring (single contract, partner, crypto, turnover).
    data = dict(fy=int(ui.TAX_YEAR[:4]), prof=row["prof"]["thr"], contr=row["contr-i"]["thr"], one=30000, comm=row["comm"]["thr"],
                rentm=row["rent-bld"]["thr"] // 12, int=row["int-other"]["thr"], large=row["194m"]["thr"], prop=row["property"]["thr"],
                partner=20000, vdaS=50000, vda=10000, biz=10000000, pro=5000000, nriTan=20261001)
    form = (
        ui.fs("Who is paying",
              seg("who", "You are", [("ind", "An individual or HUF"), ("ent", "A company, firm, LLP, trust or society")])
              + sel("act", "Your work last tax year (individual or HUF)", [("none", "No business or profession, or it is new"), ("biz", "A business"),
                                                                          ("pro", "A profession")], pick="none")
              + fld("to", "Sales or receipts last tax year", "The year before this one. It decides whether the business TDS rules reach you", "40,00,000")
              + seg("res", "Are you a resident of India for tax?", [("yes", "Yes"), ("no", "No")])
              + seg("tan", "Do you already have a TAN?", [("no", "No"), ("yes", "Yes")]))
        + ui.rep("p", "What you are about to pay",
                 sel("pk_{i}", "Payment", KINDS, pick="prof")
                 + fld("pa_{i}", "Total to this one person this tax year", "Salary: the year’s pay. Property: the price, or the stamp duty value if higher", "1,20,000")
                 + fld("po_{i}", "Largest single bill, or the monthly rent", "Only for a contractor or rent", "")
                 + ui.date("pd_{i}", "Date you first deduct", "The first payment you expect to cut TDS from. Home rent: the last month you pay this year")
                 + sel("pp_{i}", "Is it only for your personal use?", [("no", "No"), ("yes", "Yes, such as work on my own home")], pick="no"),
                 label="Payment", add="Add another payment", least=1, most=15, note="Use one row for each person you pay."))
    return [dict(
        slug=SLUG, group="business", also=["filing"], order=44, who=["biz", "home"],
        name="First-time TDS deductor setup",
        title=f"Do I need a TAN to deduct TDS? Setup for FY {ui.TAX_YEAR}",
        desc=f"About to deduct TDS for the first time in FY {ui.TAX_YEAR}? See if you need a TAN or if your PAN is enough, with forms and deposit dates.",
        blurb="Deducting TDS for the first time? See whether you need a TAN or your PAN will do, which forms to file and the dates.",
        keywords=["do i need a tan", "tan required for tds", "tds without tan", "first time tds deductor", "new business tds", "form 135 tan application",
                  "form 49b", "form 141 pan challan", "tds deposit due date", "form 138", "form 140", "form 144", "tds setup small business", "section 397"],
        h1="Do I need a TAN to deduct TDS?",
        lede="Often yes, but some payments by individuals need only your PAN. Say who you are and what you are about to pay. You see "
             "whether TDS applies, whether you need a TAN, and the deposit, statement and certificate dates. Nothing leaves your browser.",
        form=form, script="t/first-deductor.js", scripts=["t/cii.js", "t/prop-lib.js"], layout="stack", data=data,
        example={"who": "ind", "act": "biz", "to": "14000000", "res": "yes", "tan": "no",
                 "pk_1": "prof", "pa_1": "120000", "pd_1": "2026-10-12", "pk_2": "rent", "pa_2": "360000", "po_2": "30000", "pd_2": "2026-11-05",
                 "pk_3": "contr", "pa_3": "180000", "po_3": "60000", "pd_3": "2027-03-10"},
        empty="Enter a payment you are about to make, with its amount and date.",
        out_title="Your TDS setup",
        assume="For a payer that is not a Government office. Not covered: tax you collect from buyers (TCS), online marketplaces, purchase of goods "
               "in bulk, director’s fees, dividends, prizes and gifts to dealers. An association of persons should ask a professional. "
               "Salary is tested in the new regime with no other income. Information, not advice.",
        next=[("tds-deductor-ledger", "Work out the TDS on each payment and keep a ledger"),
              ("tds-rate-finder", "Find the rate for any payment"),
              ("tds-on-large-payments-by-individuals", "An individual paying one person a large sum", "en"),
              ("tds-late-interest-fee-calculator", "Already late? Interest and fee")],
        sections=[
            ("TAN or PAN", ui.table(["Payment", "Who", "What you use"], [
                ["Rent, contractor, professional fees or commission", "Individual or HUF below the turnover line", "PAN, Form 141"],
                ["Property from a resident", "Any buyer", "PAN, Form 141"],
                ["Property from a non-resident, from 1 October 2026", "Resident individual or HUF", "PAN, Form 141"],
                ["Crypto", "Individual or HUF with no business, or below the turnover line", "PAN, Form 141"],
                ["Everything else with TDS", "Everyone", "TAN, with quarterly statements"]])
             + "<p>The turnover line is sales above ₹1 crore for a business, or receipts above ₹50 lakh for a profession, in the tax year before. A "
             "company, firm, LLP or trust has no such line: the business TDS rules apply from its first year.</p>"),
            ("The routine once you start", ui.steps([
                ("Get the TAN first", "Apply in Form 135 before you deduct. If you have already deducted, rule 216 gives 30 days from the end of that month."),
                ("Take the payee’s PAN", "Without a valid PAN the rate is usually 20% or more."),
                ("Deduct at the earlier of credit or payment", "Booking the bill in your accounts counts, even if you pay later. Salary is deducted when paid."),
                ("Deposit", "With a TAN: by the 7th of the next month, or 30 April for March. With Form 141: within 30 days from the end of the month."),
                ("Report and certify", "Form 138 for salary, Form 140 for residents and Form 144 for non-residents, each quarter. Form 141 is both the "
                 "challan and the statement. Then give the payee the certificate.")])),
            ("Questions", ui.faq([
                ("I am a new sole proprietor. Must I deduct TDS in my first year?", "On fees, contracts, commission and rent, the business rules look at last "
                 "year’s turnover. With none, they do not reach you yet. Salary and payments to non-residents have no such test, and the "
                 "rules for individuals making large payments still apply."),
                ("Can one TAN cover all my payments?", "Yes, one TAN is used for salary, resident and non-resident payments. The statement forms differ."),
                ("What if I deduct nothing this quarter?", "This page lists dates only for quarters with a deduction. Check on the TDS portal whether it "
                 "wants you to declare that there is nothing to report."),
                ("What if I should have deducted and did not?", "See the " + tool("tds-default-relief-payee-filed", "missed TDS relief checker") + ". "
                 "Interest, and loss of the expense, can follow."),
            ])),
        ],
        sources=[ACT, FA, RULES, ("Income-tax (Fifth Amendment) Rules, 2026: Form 141 for individual and HUF buyers of a non-resident’s property", AMD5)],
        verified=VERIFIED)]
