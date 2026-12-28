"""KYC update: when is it next due? (round 91 E24, English only). Script: static/t/kyc-due.js. Tests: tests/kyc_due.json.

Read on www.rbi.org.in on 27 December 2026: Commercial Banks - Know Your Customer Directions, 2025, as updated on 27 November 2026
(BS_ViewMasDirections.aspx?id=13141):
  42(1) "at least once in every two years for high-risk customers, once in every eight years for medium risk customers and once in every 10 years
        for low-risk customers from the date of opening of the account / last KYC updation";
  42(2) for "an individual customer who is categorised as low-risk, the bank shall allow all transactions and ensure the updation of KYC within one
        year of its falling due for KYC or up to June 30, 2026, whichever is later";
  42(3)(i) no change: a self-declaration by registered email or mobile, ATM, digital channels or letter; (ii) address only: the same, checked by the
        bank "within two months"; (v) an account opened for a minor: fresh photographs and current documents at 18; 42(4) firms and companies;
  42(5)(i) old or expired documents: KYC as for a new customer; (iii) an acknowledgment with the date of receipt; (v) the bank's policy may set "a
        more frequent periodicity"; 42(6) changed documents "within 30 days of the update"; 42(7) at least three intimations before the due date and
        three reminders after, one of each by letter;
  Chapter IV: the bank "shall keep the risk categorisation of a customer ... confidential and shall not reveal this information to the customer";
  44(6) an account opened without meeting the customer is high-risk until identity is checked in person or by video;
  68 a debit hold for a highly suspicious transaction is a separate process.
The same paragraph on gaps and extra time was read for small finance (13109), payments (13090), local area (13064), regional rural (13040), urban
co-operative (13014) and rural co-operative banks (12988), and non-bank lenders (12943).
The directions do not say that an account must be frozen when an update is late, nor what the bank may do after the extra time ends.
Scam advice: RBI press release of 2 February 2024 (prid=57244): "Do not share account login credentials, card information, PINs, passwords, OTPs with
anyone", "Do not click on suspicious or unverified links", 1930 and cybercrime.gov.in."""

SLUG = "kyc-update-due-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures, each with its paragraph in the docstring. VERIFY.md has the row.
KYC = dict(high=2, med=8, low=10, extraMonths=12, extraMin="2026-06-30")   # 42(1), 42(2)

DIR = ("Reserve Bank of India: Commercial Banks – Know Your Customer Directions, 2025, updated on 27 November 2026, paragraph 42",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141")
NBFC = ("Reserve Bank of India: Non-Banking Financial Companies – Know Your Customer Directions, 2025, updated on 29 December 2025",
        "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=12943")
SCAM = ("Reserve Bank of India: caution against frauds in the name of KYC updation, 2 February 2024",
        "https://www.rbi.org.in/Scripts/BS_PressReleaseDisplay.aspx?prid=57244")

CSS = (".ky-w{border:2px solid var(--red);padding:12px 14px;margin:0 0 16px;color:var(--ink)}.ky-w p{margin:0}.ky-w p+p{margin-top:8px}"
       ".ky-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .ky-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.ky-t th,.tt.ky-t td{text-align:start;white-space:normal}"
       ".ky-l{margin:6px 0 0;padding-inline-start:20px}.ky-l li{margin:4px 0}")

WARN = ('<div class="ky-w"><p><b>Got a message saying “update KYC or your account will be blocked”? Stop.</b></p>'
        "<p>A real bank never asks for your OTP, PIN or password, and never asks you to do KYC through a link in a message. Do not tap the link or install an app. "
        "Call the bank on the number printed on your card, or go to the branch.</p>"
        '<p>Already shared something? Call your bank and <a href="tel:1930">1930</a> now.</p>'
        "<p>This page never asks for an ID, account or card number. Do not type one here.</p></div>")


def tools(ui):
    K = KYC
    form = (WARN
            + ui.fs("Your account",
                    ui.date("kd", "Date you last did KYC", "Never updated it? Use the date the account was opened")
                    + ui.sel("risk", "Risk group, if you know it", [("un", "I don’t know (most people)"), ("low", "Low"), ("med", "Medium"), ("high", "High")],
                             "Banks may not tell you this")
                    + ui.seg("who", "Whose account is it?", [("me", "A person’s"), ("biz", "A firm’s or company’s")])
                    + ui.sel("chg", "Has anything changed since then?", [("no", "Nothing"), ("addr", "Only my address"), ("doc", "My name, or an ID has changed or expired")])
                    + ui.seg("lim", "Has the bank stopped or limited the account?", [("no", "No"), ("yes", "Yes")])))
    return [dict(
        slug=SLUG, group="money", order=54, who=["salaried", "biz", "senior"],
        name="KYC update: when is it due?",
        title="Bank KYC update: when is it due?",
        blurb="Bank asking for KYC again, or account frozen? See when the update is due, any extra time you get, how to do it safely and a letter to copy.",
        desc="Is your bank KYC update due? Enter the date you last did it to see the next due date, any extra time, how to do it safely, and a letter to copy.",
        keywords=["kyc update due date", "re-kyc", "rekyc", "account frozen for kyc", "bank account blocked kyc", "kyc expired", "periodic kyc", "kyc kab karna hai",
                  "kyc update sms", "kyc scam", "bank kyc pending", "kyc 10 years"],
        h1="When is my bank KYC update due?",
        lede="KYC is the bank checking who you are and where you live. It must be repeated every few years. Enter the date you last did it to see when it is due again, "
             "what to do, and a letter you can copy.",
        form=form, script="t/kyc-due.js", scripts=("t/eq-common.js",), css=CSS, data=K, layout="stack",
        example={"kd": "2016-09-15", "risk": "low", "who": "me", "chg": "no", "lim": "no"},
        empty="Enter the date you last did KYC.",
        out_title="Your KYC date",
        next=[("bank-debit-hold-helper", "Account on hold for a suspicious payment? What to do", "en"),  # round-99
              ("inoperative-account-reactivation", "Account stopped because you did not use it? Restart it free", "en"),  # round-93
              ("tax-message-scam-checker", "Got a suspicious message? Check it", "en"),
              ("online-fraud-money-back-checker", "Lost money to a KYC scam? What the bank must return", "en"),
              ("bank-complaint-escalation", "Bank will not unblock the account? Your next step", "en"),
              ("investor-kyc-on-hold", "Mutual fund or broker KYC on hold? What to fix", "en"),  # round-95
              ("minor-bank-account-rules", "Account opened as a child? What to do at 18", "en"),  # round-95
              ("torn-note-exchange-checker", "Have a torn or burnt note? See where to change it", "en")],
        assume="Uses the longest gaps RBI allows. Your bank’s own policy can ask sooner, so its letter decides. RBI’s rule does not say how the last day is counted, so do not wait for it.",
        small="Information, not advice. Not connected with the RBI or any bank.",
        sections=[
            ("A worked example", "<p>Sunita last did KYC on 15 September 2016. Her account is low-risk.</p>" + ui.table(["Step", "Date"], [
                [f"{K['low']} years later: KYC is due", "15 September 2026"], ["One more year for a low-risk person", "<b>15 September 2027</b>"]], "ky-t")
             + "<p>Until then the bank must let her use the account as normal. She should still do it now.</p>"),
            ("How often", ui.table(["Risk group", "At least once every", "Extra time"], [
                ["High", f"{K['high']} years", "None in the rule"], ["Medium", f"{K['med']} years", "None in the rule"],
                ["Low", f"{K['low']} years", "For a person: one more year, or up to 30 June 2026 if that is later"]], "ky-t")
             + "<p>The bank decides your group. The rule tells it to keep the group secret, even from you. So ask for your due date, not your group.</p>"),
            ("How to do it safely", ui.bullets([
                "<b>Nothing changed?</b> A simple declaration is enough. You can give it by letter, at an ATM, in the bank’s own app or net banking, or from your registered email or mobile.",
                "<b>Only the address changed?</b> Declare the new one. The bank must check it within two months.",
                "<b>ID changed or expired, or very old papers?</b> The bank may do full KYC again. Give it changed documents within 30 days of the change.",
                "<b>Open the app or type the bank’s address yourself.</b> Never start from a link someone sent.",
                "<b>Ask for a receipt</b> with the date. The bank must give one, and must tell you when its records are updated.",
            ])),
            ("Questions", ui.faq([
                ("Can the bank freeze my account for late KYC?", "For a low-risk person, the bank must allow all transactions during the extra time. After that, or for other groups, the part of the RBI rule we read does "
                 "not say what the bank may do. Its own policy and letters should. Ask for the reason in writing. A hold because of a suspicious payment is a different thing, with different steps."),
                ("Will the bank warn me first?", "It must send at least three notices before the due date and three reminders after it. At least one of each must be a letter."),
                ("I opened the account online. Is that different?", "It can be. If the bank never met you or checked you by video, it may have to treat the account as high-risk until it does. Then KYC comes round sooner."),
                ("The account was opened when I was a child.", "When you turn 18 the bank must take new photographs and make sure your papers are up to date. Do not wait for the dates here."),
                ("Which banks is this for?", "We read the same gaps and extra time in RBI’s rules for commercial, small finance, payments, local area, regional rural and co-operative banks, and for loan companies that are not banks. "
                 "Mutual funds, brokers and insurers follow other rules."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[DIR, NBFC, SCAM], verified=VERIFIED,
    )]
