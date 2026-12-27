"""If my bank fails, how much of my deposits is insured? (round 91 E27, English only). Script: static/t/deposit-cover.js. Tests: tests/deposit_cover.json.

Read on 27 December 2026:
  The Deposit Insurance and Credit Guarantee Corporation Act, 1961, India Code PDF "As on the 30th July, 2026" (handle/123456789/496238; PDF pages):
    16(1) "the total amount payable by the Corporation to any one depositer in respect of his deposit in that bank in the same capacity and in the
      same right shall not exceed" the limit, which the Corporation may raise with the Central Government's approval (15);
    16(3) a deposit is counted "after deducting therefrom any ascertained sum of money which the insured banks may be legally entitled to claim by
      way of set off against the depositor in the same capacity and in the same right" (15);
    17(1), (2) winding up: the liquidator's list "not later than three months from the date of his assuming charge", payment "Before the expiry of
      two months from the receipt of such list" (16);
    18A restrictions on taking money out: the total period "shall not, subject to the provisions of sub-section (7), exceed ninety days" (17);
      18A(3) the Corporation must "ascertain the willingness of each depositor" (17); 18A(7) further time, up to ninety days more, and none is due if the limits are lifted first (17).
  RBI's questions on deposit insurance (www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=64, first dated 25 November 2008, amounts updated since):
    Q1 commercial, local area, regional rural and co-operative banks are insured; "Primary cooperative societies are not insured"; Q2 what is left out;
    Q3 "upto a maximum of 5,00,000 ... for both principal and interest amount held by him in the same right and same capacity"; Q5 branches are added
    together; Q8 each bank separately; Q10 own name accounts are added together, with a business of which the depositor is the sole owner; as partner,
    guardian, director, trustee or joint holder: separate; joint accounts with the same names in the same order are added together, while "names
    appearing in different order or names are different" are separate; Q11 "deposit insurance is available after netting of such dues".
  Limit still 5,00,000: RBI press releases of 4 December 2026 (prid=64126 and 64130); 5 lakh from 4 February 2020: PIB release 1849973.
  Company deposits: RBI's NBFC questions (FAQDisplay.aspx?Id=92), "not available to depositors of deposit taking NBFCs".
Our reading, said on the page: accounts for two different children, firms or trusts are separate from each other. Not read: www.dicgc.org.in (not
reachable), and how a Hindu undivided family's account is treated."""
from tools.retiree_income import INSURED

SLUG = "deposit-insurance-cover-checker"
VERIFIED = "2026-12-27"

DATA = dict(limit=INSURED)

FAQ = ("Reserve Bank of India: a guide to deposit insurance, questions 1 to 17", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=64")
ACT = ("India Code: Deposit Insurance and Credit Guarantee Corporation Act, 1961, sections 16, 17 and 18A, as on 30 July 2026",
       "https://indiacode.gov.in/handle/123456789/496238")
PIB = ("Press Information Bureau, 8 August 2022: ₹5 lakh for each depositor from 4 February 2020", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1849973")
NBFC = ("Reserve Bank of India: questions on companies that take deposits (no deposit insurance)", "https://www.rbi.org.in/Scripts/FAQDisplay.aspx?Id=92")

CSS = ".tt.dc-t th,.tt.dc-t td{text-align:start;white-space:normal}.dc-l{margin:6px 0 0;padding-inline-start:20px}.dc-l li{margin:4px 0}"


def tools(ui):
    fld, sel = ui.fld, ui.sel
    lim = ui.inr(INSURED)
    form = ui.rep(
        "dep", "Your deposits",
        sel("bk_{i}", "Which bank?", [(str(k), f"Bank {k}") for k in range(1, 9)] + [("nb", "Not a bank: a company or a co-operative society")],
            "Same number for all branches of one bank")
        + sel("cap_{i}", "Whose name is it in?", [
            ("own", "My own name"), ("sole", "My business, where I am the only owner"), ("joint", "Joint, with others"), ("child", "A child’s, with me as guardian"),
            ("firm", "A partnership firm’s"), ("trust", "A trust’s"), ("co", "A company’s")])
        + fld("nm_{i}", "Names on it", "Joint: all names, in order, with commas. Child, firm, trust or company: its name. Initials will do", "A, B", kind="text")
        + fld("bal_{i}", "Balance today", "Savings, current, FD or RD, with interest so far", "3,00,000")
        + fld("due_{i}", "Loan or card dues to this bank", "In the same name or names, if any"),
        label="Deposit", add="Add another deposit", least=1, most=30,
        note="One person at a time. Do not type account numbers. You do not need the bank’s real name.")
    return [dict(
        slug=SLUG, group="money", order=48, who=["salaried", "senior", "biz"],
        name="Is my bank deposit insured?",
        title="Is my FD safe if the bank fails? Insurance checker",
        blurb="Add your savings accounts and FDs to see how much is insured if a bank fails, and how much is above the limit.",
        keywords=["deposit insurance", "dicgc", "bank fails is my fd safe", "bank doob gaya", "5 lakh insurance bank", "fd insurance limit", "joint account deposit insurance",
                  "bank band ho gaya paisa", "is my money safe in bank", "rbi restrictions on bank"],
        h1="If my bank fails, is my FD safe?",
        desc=f"Add your savings accounts and FDs, bank by bank, to see how much deposit insurance covers if a bank fails and how much is above the {lim} limit.",
        lede=f"Deposit insurance covers up to {lim} for each person in each bank, interest included. A joint account, or one you hold for a child or a firm, "
             "has its own limit. Add your deposits to see the total that is covered.",
        form=form, script="t/deposit-cover.js", css=CSS, data=DATA,
        example={"bk_1": "1", "cap_1": "own", "bal_1": "200000", "bk_2": "1", "cap_2": "own", "bal_2": "600000",
                 "bk_3": "1", "cap_3": "joint", "nm_3": "Meena, Raj", "bal_3": "400000", "bk_4": "2", "cap_4": "own", "bal_4": "300000"},
        empty="Enter the balance of your first deposit.",
        out_title="What is insured",
        next=[("fd-break-or-loan-calculator", "Thinking of moving an FD? See what early closing costs", "en"),
              ("fd-rd-calculator", "FD maturity and tax on the interest", "en"),
              ("retiree-monthly-income-planner", "Monthly income from FDs and government schemes", "en"),
              ("bank-locker-loss-compensation", "Have a bank locker? What the bank pays for a loss", "en"),
              ("nomination-planner", "Check the nominees on your accounts", "en")],
        assume="Every bank you number is an insured bank. Balances and dues are as you typed them. The bank’s records on the cut-off date decide the real figure.",
        small="Information, not advice. Not connected with the Reserve Bank, the insurance corporation or any bank. This page does not say how safe any bank is.",
        sections=[
            ("A worked example", "<p>Meena has these deposits.</p>" + ui.table(["Where and how", "Total", "Insured", "Not insured"], [
                ["Bank 1, own name: savings ₹2,00,000 and FD ₹6,00,000", "₹8,00,000", "₹5,00,000", "₹3,00,000"],
                ["Bank 1, joint: Meena, then Raj", "₹4,00,000", "₹4,00,000", "₹0"],
                ["Bank 2, own name", "₹3,00,000", "₹3,00,000", "₹0"],
                ["<b>All</b>", "<b>₹15,00,000</b>", "<b>₹12,00,000</b>", "<b>₹3,00,000</b>"]], "dc-t")),
            ("What is added together", ui.table(["Deposits in one bank", "How the limit works"], [
                ["Savings, FD, RD and current accounts in your own name, in all branches", "Added together, one limit"],
                ["A business of which you are the only owner", "Added to your own-name money"],
                ["Joint accounts with the same names in the same order", "Added together, one limit"],
                ["Joint accounts with other names, or the names in another order", "A separate limit for each"],
                ["Held as a guardian of a child, partner of a firm, trustee or company director", "A separate limit from your own"],
                ["The same person’s money in another bank", "A separate limit"]], "dc-t")
             + "<p>The official page gives one child and one firm as examples. We read it to mean that a second child or firm is separate too.</p>"),
            ("When the money comes", ui.bullets([
                "<b>The bank is stopped from paying you.</b> If the Reserve Bank puts limits on taking your money out, the insured amount must be paid within 90 days. You have to "
                "say you want it. The time can be longer, by up to 90 more days, if a rescue or merger is being worked out. If the limits are lifted first, you deal with the bank as usual.",
                "<b>The bank is being closed for good.</b> The person closing it has up to three months to send the list of depositors. The insurance money is due within two months after that.",
                "Money above the limit is not lost for certain. What comes back depends on what the bank can recover, and it can take long."])),
            ("What is not insured", ui.bullets([
                "Deposits with a company or a loan company that is not a bank.",
                "Deposits with a primary co-operative society. A co-operative <b>bank</b> is insured.",
                "Deposits of governments, deposits between banks, and money due on a deposit received outside India.",
                "This page does not cover post office savings, mutual funds, shares or insurance policies. They are not bank deposits."])),
            ("Questions", ui.faq([
                ("Is the interest insured too?", f"Yes, but inside the same limit. With ₹4,95,000 and ₹4,000 of interest, all ₹4,99,000 is insured. With {lim} already in the FD, the interest on top is not."),
                ("I have a loan from the same bank. What happens?", "The bank can first take what you owe it from your deposit. The insurance limit is applied to what is left."),
                ("Do I pay for this insurance, or need to apply?", "No. The bank pays the full premium."),
                ("How do I know my bank is insured?", "Ask the branch for its deposit insurance leaflet. Insured banks are given one to display."),
                ("What about a Hindu undivided family’s account?", "The official questions we read do not mention it. Ask the bank in writing."),
                ("Is anything I type sent anywhere?", "No. The sum is done in your browser."),
            ])),
        ],
        sources=[FAQ, ACT, PIB, NBFC], verified=VERIFIED,
    )]
