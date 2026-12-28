"""Bank account not used for a long time: inactive or unclaimed, and how to restart it free (round 93 F13, English only).
Script: static/t/inoperative-account.js. Tests: tests/inoperative_account.json. CSS prefix: ia-.

Read on www.rbi.org.in on 27 December 2026: Responsible Business Conduct Directions, 2025, in the seven versions below, each with its part on
"Unclaimed Deposits / Inoperative Accounts". The rules used here say the same thing in all seven (compared word by word). Commercial banks (id=13140, updated
1 October 2026), quotes and paragraphs:
  definition: "a savings / current account where there are no 'customer induced transactions' for a period of over two years"; a customer induced
    transaction is a financial or non-financial one, "or; KYC updation"; Unclaimed Deposit: "not been operated upon for ten years or more";
  192 yearly review, the bank writes after one year without use; 194 a reply with reasons keeps it operative "for one more year"; 195 standing
    instructions and auto-renewal count as use, bank-induced entries do not; 196 each account on its own; 198 the "stipulation of 'inoperative' account is
    not applicable" to zero balance scheme and scholarship accounts;
  204 KYC "at all branches (including non-home branches)", video KYC where offered; 205 also accounts under freeze, "only after adhering to the KYC
    instructions"; 207 "within three working days from the receipt of the complete application"; 208 savings interest "irrespective of the fact that the
    account is in operation or not"; 209 "shall not levy penal charges for non-maintenance of minimum balances"; 210 "No charges shall be levied for
    activation of inoperative accounts"; 212 no debit before activation, and a "cooling-off period" is allowed.
  Others: small finance 13108 and payments 13089, local area 13063 (1 October 2026); regional rural 13039, urban co-operative 13013 and rural co-operative 12987 (1 July 2026).
  The list of RBI circulars to 24 December 2026 showed no later change to these directions.
  Before them: circular of 1 January 2024 (NotificationUser.aspx?Id=12589), "applicable to all Commercial Banks (including RRBs) and all Co-operative
    Banks", in effect from 1 April 2024. What applied before that was not read.
  DEA Fund questions (commonman FAQs.aspx?Id=3578): moved "on the last working day of the month subsequent to the month of completing 10 years"; "the banks shall
    repay the customer/depositor along with interest (applicable only in case of Interest-Bearing deposit accounts)"; "no specific time limit".
Not defined in the rule: "working day". Sundays and the second and fourth Saturdays are left out (RBI press release of 28 August 2015, prid=34844)."""
from tools.unclaimed_money import RBC, DEAF

SLUG = "inoperative-account-reactivation"
VERIFIED = "2026-12-27"

# Paragraph numbers are in the docstring; VERIFY.md has the row.
INACT = dict(warnMonths=12, offMonths=24, unclaimedMonths=120, workDays=3, start="2024-04-01")

DIR = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
UCB = ("Reserve Bank of India: Urban Co-operative Banks – Responsible Business Conduct Directions, 2025, updated on 1 July 2026, paragraphs 123 to 146", DIR + "13013")
RRB = ("Reserve Bank of India: Regional Rural Banks – Responsible Business Conduct Directions, 2025, updated on 1 July 2026, paragraphs 235 to 258", DIR + "13039")
RCB = ("Reserve Bank of India: Rural Co-operative Banks – Responsible Business Conduct Directions, 2025, updated on 1 July 2026, paragraphs 172 to 195", DIR + "12987")
SFB = ("Reserve Bank of India: Small Finance Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 192 to 215", DIR + "13108")
PB = ("Reserve Bank of India: Payments Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 129 to 152", DIR + "13089")
LAB = ("Reserve Bank of India: Local Area Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 36 to 59", DIR + "13063")
C24 = ("Reserve Bank of India: circular on inoperative accounts and unclaimed deposits, 1 January 2024", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12589&Mode=0")
SAT = ("Reserve Bank of India: bank holiday on second and fourth Saturdays, 28 August 2015", "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=34844")

CSS = (".ia-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .ia-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.ia-t th,.tt.ia-t td{text-align:start;white-space:normal}"
       ".ia-l{margin:6px 0 0;padding-inline-start:20px}.ia-l li{margin:4px 0}")


def tools(ui):
    form = (ui.fs("The account",
                  ui.date("last", "Date you last used it", "Cash, cheque, UPI, transfer or KYC. For a fixed deposit, the day it matured")
                  + ui.sel("typ", "What kind of account is it?", [("sav", "Savings"), ("cur", "Current"), ("sch", "Zero balance, opened for a government scheme or scholarship"),
                                                                 ("fd", "Fixed deposit that has matured")], pick="sav")
                  + ui.sel("said", "What did the bank say?", [("ns", "Nothing, or not sure"), ("inop", "It is inactive, dormant or inoperative"), ("kyc", "KYC is pending"),
                                                              ("ord", "It is frozen by an order (police, court, tax)")], pick="ns"))
            + ui.fs("If you have asked for it to be restarted (optional)",
                    ui.date("asked", "Date you gave all the papers", "Leave blank if you have not yet")
                    + ui.fld("hol", "Bank holidays just after that", "Not Sundays, or second and fourth Saturdays", "0").replace('<input type="text"', '<input type="text" data-nowords', 1))
            + ui.fs("Money the bank cut (optional)",
                    ui.fld("pen", "Low-balance penalty since it became inactive", "Add up the entries in your passbook", "500")
                    + ui.fld("fee", "Fee to restart it", "Paid, or asked for", "100")))
    return [dict(
        slug=SLUG, group="money", order=55, who=["salaried", "biz", "senior"],
        name="Inactive bank account: how to restart it",
        title="Inactive bank account: restart it free",
        blurb="Old account blocked because you did not use it? See if it is inactive or unclaimed, the date the bank must restart it by, and charges to ask back.",
        desc="Bank account inactive because you did not use it? See if it is inactive or unclaimed, when the bank must restart it, the charges to ask back, and a letter.",
        keywords=["inoperative account", "dormant account", "inactive bank account", "reactivate bank account", "bank account frozen not used", "account dormant charges", "band khata chalu kaise kare",
                  "khata band ho gaya", "account reactivation charges", "minimum balance penalty dormant account", "bank account not used for 2 years", "unclaimed deposit"],
        h1="My bank account is inactive. How do I restart it?",
        lede="If you do not use an account for more than two years, the bank stops payments from it. The money is still yours, and restarting it is free. "
             "Enter the date you last used it.",
        form=form, script="t/inoperative-account.js", scripts=("t/eq-common.js",), css=CSS, data=INACT, layout="stack",
        example={"last": "2023-06-10", "typ": "sav", "said": "inop", "asked": "2026-12-21", "pen": "500", "fee": "100"},
        empty="Enter the date you last used the account.",
        out_title="Your account",
        next=[("bank-debit-hold-helper", "Frozen by the police, a court or the bank? What to do", "en"),  # round-99
              ("kyc-update-due-checker", "Stopped for KYC? See when it is due", "en"),
              ("unclaimed-money-checklist", "Do not know which bank? Search for old money", "en"),
              ("bank-complaint-escalation", "Bank not replying? Your next step", "en"),
              ("bank-claim-after-death", "The account holder has died? What to give the bank", "en")],
        assume="Working days leave out Sundays, the second and fourth Saturdays, and any holidays you add. The rule does not define a working day, so the bank may count a day or two more.",
        small="Information, not advice. Not connected with the RBI or any bank. Do not type an account number here.",
        sections=[
            ("A worked example", "<p>Imran last used his savings account on 10 June 2023. In December 2026 he finds it blocked.</p>" + ui.table(["What", "Result"], [
                ["Two years end on", "10 June 2025. After that the account is inactive"],
                ["He gives his KYC papers and request on", "Monday, 21 December 2026"],
                ["Three working days later", "<b>Thursday, 24 December 2026</b>"],
                ["Low-balance penalty ₹500 + restart fee ₹100", "<b>₹600</b> to ask back"]], "ia-t")),
            ("Inactive or unclaimed?", ui.table(["Time without use", "What it is called", "What happens"], [
                ["1 year", "Still active", "The bank must write to warn you"],
                ["More than 2 years", "Inactive (inoperative)", "No money can go out until you restart it"],
                ["10 years or more", "Unclaimed", "The bank moves the money to a fund kept by the RBI. You can still claim it from the bank"]], "ia-t")
             + "<p>Each account is counted on its own. Using one account does not keep another active.</p>"),
            ("What counts as using it", ui.bullets([
                "<b>Counts:</b> cash in or out, a cheque, UPI, a transfer, an ATM withdrawal, a KYC update, and a standing instruction you set up.",
                "<b>Does not count:</b> interest the bank adds, or charges it takes.",
                "<b>Living abroad or using another bank?</b> Reply to the bank’s warning with your reason. It must then keep the account active for one more year."])),
            ("How to restart it", ui.bullets([
                "Go to any branch of the bank, not only your own, with your ID and address papers. Some banks also do it by video call.",
                "Ask in writing, and get a receipt with the date. The three days start when your papers are complete.",
                "The bank must tell you by SMS and email when it is done. If you did not ask for it, call the bank at once.",
                "For some time the bank may limit how much you can take out. Ask how long.",
                "If you no longer need the account, ask to move the money to your other bank and close it."])),
            ("Questions", ui.faq([
                ("Will I lose my money?", "No. Even after it goes to the RBI’s fund, you claim it from your own bank. The RBI says there is no fixed time limit. An account that earns interest is repaid with interest."),
                ("Can the bank charge me?", "Not to restart the account. It also may not charge a low-balance penalty while the account is inactive. Savings interest must still be added. "
                 "The rule behind this began on 1 April 2024. We did not read what applied before that."),
                ("The account is frozen by the police or a court.", "That is a different block. Fresh KYC can end the inactive status, but it may not lift the order. Ask the bank which office gave the order, and speak to that office or a lawyer."),
                ("Which banks is this for?", "We read the same rules for seven kinds: commercial, small finance, payments, local area, regional rural, urban co-operative and rural co-operative banks. "
                 "Post-office accounts follow other rules, which we did not check."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[RBC, SFB, PB, LAB, RRB, UCB, RCB, C24, DEAF, SAT], verified=VERIFIED,
    )]
