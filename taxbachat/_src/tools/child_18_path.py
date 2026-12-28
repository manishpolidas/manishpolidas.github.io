"""Our child turns 18: what changes, and what to do when (round 98 G36, English only). Layout and script: tools/life_path.py,
static/t/life-path.js; hook static/t/child-18-path.js (the days before and from the birthday). Tests: tests/child_18_path.json.

Read, with the day:
  Income-tax Act, 2025, section 99(1)(c), Gazette pages 143-144 (local Gazette text, 28 December 2026): "The total income of any individual, for a tax
    year, shall include the income arising directly or indirectly ... (c) to the minor child". Own work, own skill and a section 154 disability are left out.
    Finance Act, 2026, section 45 changes section 99(2) only.
    OUR READING, hedged on the page: the words catch income that arises while the child is a minor, so income arising from the 18th birthday is the child's.
    The Act has no line on the year the child turns 18, nor on splitting one interest credit that covers both sides of the birthday.
  Majority Act, 1875, section 3: "deemed to have attained majority at the beginning of the eighteenth anniversary of that day" (read for tools/minor_bank.py).
  RBI (commercial banks 13140, para 188 and six others): new operating instructions, specimen signature, balance confirmed; KYC Directions: fresh photographs.
    Quotes in tools/minor_bank.py; read again on 28 December 2026.
  Government Savings Promotion General Rules, 2018, rule 10(2): "if the minor attains majority during the period the account is in operation, the account
    shall be operated by the depositor and the depositor shall submit a revised application along with the documents ... and the signature of the depositor who
    has become major shall be attested on the revised application form by the guardian who opened the account."
  PPF Scheme, 2019, para 4(2): the yearly limit "by an individual shall be inclusive of the deposits made in his own account and in the account opened on
    behalf of the minor". Nothing on the year of turning 18, so the page says to ask.
  Sukanya Samriddhi Account Scheme, 2019, para 6(1): "operated by the guardian till the account holder attains the age of eighteen years ... by the account
    holder herself after attaining age of eighteen years by submitting necessary documents."
  SEBI questions on a minor's demat account (September 2018), Q6: "on attaining majority, the erstwhile minor should confirm the balance ... and ... complete
    formalities as are required for opening a demat/ trading account".
  SEBI Master Circular for Mutual Funds as on 20 March 2026, para 15.13.3: "all the KYC details, updated bank account details ... No further transactions shall
    be allowed till the status of the minor is changed to major"; 15.13.4: SIP, STP and SWP instructions suspended.
NOT confirmed: how a child's PAN card is updated at 18 (no official page read), so the page says to ask the PAN service centre."""
from tools.life_path import path, step
from tools.minor_bank import CB, KYC, MAJ
from tools.nomination_planner import GSR as _GSR
from tools.invest_complaint import MF as _MF
from tools.keep_alive import PPF_PDF, SSY_PDF

VERIFIED = "2026-12-28"
SLUG = "child-turns-18-checklist"
ACT = ("Income-tax Act, 2025: section 99(1)(c), income of a minor child (Gazette pages 143 and 144)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
DEMAT = ("SEBI: questions on demat and trading accounts for minors, September 2018 (PDF)", "https://www.sebi.gov.in/sebi_data/faqfiles/sep-2018/1537857602686.pdf")
GSR = ("India Code: Government Savings Promotion General Rules, 2018, rule 10(2), an account opened for a minor", _GSR[1])
MF = ("SEBI: Master Circular for Mutual Funds, 20 March 2026, paragraph 15.13", _MF[1])

STEPS = [
    step("ids", "Check the child’s PAN and Aadhaar", "The name and birth date must match on both. Ask the PAN service centre how to put the new adult’s photo and signature on the PAN card. No PAN yet? Apply now.",
         ("name-mismatch-checker", "Do the names match?"), days=-45),
    step("askbank", "Ask the bank what it will need", "It should remind you ahead of time, but do not wait for it. Ask if the card or any payment will stop.",
         ("minor-bank-account-rules", "What the bank needs at 18"), q={"age": "adult", "acc": "par"}, when={"bank": True}, days=-30),
    step("day", "From this day, the child is an adult", "A parent or guardian can no longer sign for them. Accounts opened by a parent need the child’s own signature.", days=0),
    step("split", "Start a new line for the child’s income", "Note what each deposit and fund has earned up to {eveW}. That part is a parent’s. What comes after is the child’s own.",
         ("child-income-clubbing-calculator", "Work out the parent’s part"), when={"inc": True}, days=0),
    step("bank", "Update the bank account", "The child gives a new signature, a new photo and KYC papers, and confirms the balance.",
         ("kyc-update-due-checker", "How bank KYC works"), when={"bank": True}, days=7),
    step("newbank", "Open a bank account in the child’s own name", "Fund houses and brokers will ask for one. Take Aadhaar or other ID, PAN and a photo.", when={"bank": False}, days=7),
    step("f121", "Give the bank Form 121, if no tax will be due", "The child can now sign it. It asks the bank not to cut tax from interest.",
         ("form-15g-15h-checker", "Can the child give Form 121?"), when={"inc": True}, days=10),
    step("demat", "Update the demat account", "The child confirms what is in it, then does the same papers as for a new account.",
         ("investor-kyc-on-hold", "If KYC gets stuck"), when={"inv": True}, days=14),
    step("mf", "Change each mutual fund folio from minor to adult", "Until this is done, no buying or selling is allowed and SIPs stop. Take KYC papers and the child’s own bank details.",
         when={"inv": True}, days=14),
    step("ppf", "Take over the PPF account", "The child fills a new form and gives ID papers. The guardian who opened the account must attest the new signature.",
         ("ppf-calculator", "What the PPF can grow to"), when={"ppf": True}, days=21),
    step("ssy", "Take over the Sukanya account", "She now runs it herself, once she gives her papers. Money for college can be taken out under its own rules.",
         ("sukanya-samriddhi-calculator", "Sukanya: growth and taking money out"), when={"ssy": True}, days=21),
    step("nom", "Name nominees, and check your own", "The child can now choose a nominee. If the child is your nominee, remove the guardian’s name you gave.",
         ("nomination-planner", "Check the nominees"), days=45),
    step("gift", "Know the rule for money you give from now on", "What an adult child earns on your gift is usually the child’s own income.",
         ("whose-income-is-it-clubbing-checker", "Whose income is it?"), when={"inc": True}, days=60),
    step("ret", "Put the income in the right returns for {ty}", "{retWords}{retNote}", ("must-i-file-itr-checker", "Does the child need to file?"),
         when={"inc": True, "ret": "yes"}, val="retIso", law=True),
    step("retx", "Later, put the income in the right returns for {ty}", "{retWords} We do not have an open return date for that year here.",
         ("must-i-file-itr-checker", "Does the child need to file?"), when={"inc": True, "ret": "no"}, days=90, say="At return time"),
]
# as listed for everyone, with no year in them
PLAIN = {"ret": "Put the income in the right returns for that tax year", "retx": "If that year’s return is not open yet, or has closed, sort out the split at return time"}
for _s in STEPS:
    if _s["id"] in PLAIN:
        _s["plain"] = PLAIN[_s["id"]]


def tools(ui):
    fs, date, chk = ui.fs, ui.date, ui.chk
    form = (fs("The birthday", date("b18", "The day your child turns 18", "The 18th birthday, not the date of birth"))
            + fs("In the child’s name",
                 chk("bank", "A bank account") + chk("inc", "Savings that earn interest, dividends or gains") + chk("inv", "Shares or mutual funds")
                 + chk("ppf", "A PPF account") + chk("ssy", "A Sukanya account"), note="Tick what the child has."))
    return [path(
        ui, slug=SLUG, steps=STEPS, base="b18", hook="t/child-18-path.js", group="family", order=31, who=["parent"],
        ask="Enter the day your child turns 18.",
        bands=[(-1, "Before the birthday"), (0, "On the birthday"), (30, "In the first month"), (90, "In the first three months"), (None, "Later")],
        now="As soon as you can, if it is not done",
        sub="Start with the bank. The rest can follow in the weeks after the birthday.",
        share="What to do when a child turns 18: tax, bank, demat, PPF and Sukanya.",
        name="Child turning 18: what to do, and when",
        title="Child turns 18? Tax, bank and PPF steps by date",
        blurb="Your child turns 18. See from which day their income stops being yours, and a dated list for the bank, demat, funds, PPF and Sukanya.",
        desc="Your child turns 18? See from which day their income is no longer added to yours, and a dated list for the bank, demat, funds, PPF and Sukanya.",
        keywords=["child turned 18 what to do", "minor to major bank account", "minor to major demat", "minor to major mutual fund", "clubbing when child turns 18", "ppf minor turns 18",
                  "sukanya account after 18", "pan card minor to major", "child 18 years income tax", "bachcha 18 saal ka hua"],
        h1="Your child turns 18: what to do, and when",
        lede="At 18 your child signs for their own money, and pays their own tax. Enter the birthday and tick what is in the child’s name. You get one short list, in order.",
        form=form,
        example={"b18": "2027-01-15", "bank": "true", "inc": "true", "inv": "true", "ppf": "true"},
        out_title="Your list, in order",
        assume="For a child who lives in India, with parents who have no business income. The return date is from the site’s tax calendar. Other dates are our suggestion.",
        small="Information, not advice. Each bank, broker, fund house and post office has its own forms.",
        next=[("nps-vatsalya-calculator", "Have NPS Vatsalya? See what happens at 18"),
              ("ppf-maturity-choices", "PPF completing 15 years? Your choices and dates", "en"),  # round-104
              ("minor-disabled-or-talent-income-checker", "The child earned from work or talent before 18", "en"),
              ("first-job-path", "First job? What to do month by month", "en")],
        sections=[
            ("A worked example", "<p>Aarav turns 18 on 15 January 2027. He has a bank account, a fixed deposit, some mutual funds and a PPF account.</p>" + ui.bullets([
                "Interest from 1 April 2026 to 14 January 2027 is added to the income of the parent who earns more.",
                "Interest from 15 January 2027 is his own. That is the last 76 days of the tax year.",
                "The bank is asked in mid-December and updated around 22 January. The funds and the PPF follow, two or three weeks after the birthday.",
                "His SIPs stop until the fund house marks him as an adult."])),
            ("The tax in the year of the birthday", "<p>Section 99(1)(c) of the Income-tax Act, 2025 adds to a parent’s income what arises “to the minor child”. From the start of the 18th birthday the child is not a minor. "
             "So we count the days before it for the parent, and the days from it for the child.</p>" + ui.bullets([
                "<b>What the Act does not say.</b> It has no line about the year a child turns 18. This split is our reading of its words.",
                "<b>Interest paid once for the whole year.</b> The Act does not say how to split it. Sharing it by days is a fair way. Keep a note of your sum, and ask a chartered accountant if the amount is large.",
                "<b>Gains on shares and funds.</b> Look at the day of sale. Do not sell only to change whose tax it is without taking advice.",
                "<b>Always the child’s own.</b> Pay for the child’s own work or talent, and the income of a child with certain disabilities, was the child’s even before 18."])),
            ("Who needs what", ui.table(["Account", "What the rule asks for"], [
                ["Bank", "New signature and instructions, a fresh photo, KYC papers, and the balance confirmed"],
                ["Demat", "Balance confirmed, and the same papers as for opening a new account"],
                ["Mutual funds", "KYC and the child’s own bank details. No buying or selling until the change is made"],
                ["PPF", "A new application with ID papers. The guardian who opened it attests the signature"],
                ["Sukanya", "Papers from the account holder. She runs it herself from then on"]])),
            ("Questions", ui.faq([
                ("Can I still run my child’s account after 18?", "No, not as guardian. If your child wants your help, ask the bank about adding you as a joint holder or giving you written authority."),
                ("Does the money become the child’s?", "Money in the child’s name is the child’s. At 18 they also decide what happens to it."),
                ("Can we both now pay the full yearly amount into PPF?", "While the child is a minor, one yearly limit covers your account and theirs together. The scheme does not say what happens in the year the child turns 18. "
                 "Ask the bank or post office before you pay in more that year."),
                ("Must my child file a return now?", "Only if one of the tests is met. Filing can still help if tax was cut from interest. " + ui.tool("must-i-file-itr-checker", "Check here") + "."),
                ("The birthday has passed and we did nothing. Is it too late?", "No. Start with the bank, then the funds. We found no last date in the rules we read, but transactions can be blocked until you do it."),
                ("Is anything I enter sent or saved?", "Nothing is sent. No names are asked for. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[ACT, MAJ, CB, KYC, DEMAT, MF, GSR, ("India Post: Public Provident Fund Scheme, 2019, paragraph 4(2)", PPF_PDF),
                 ("India Post: Sukanya Samriddhi Account Scheme, 2019, paragraph 6", SSY_PDF)], verified=VERIFIED)]
