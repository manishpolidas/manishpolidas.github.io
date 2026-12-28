"""Bank account on hold or frozen: who did it, the next step, the dates in RBI's steps, and a letter (round 99 G34, English only).
Script: static/t/debit-hold.js. Tests: tests/debit_hold.json. CSS prefix: dh-. Never asks for an account number, and never says how to get round a hold.

Read on 28 December 2026.
A. www.rbi.org.in, Commercial Banks - Know Your Customer Directions, 2025, updated on 27 November 2026 (BS_ViewMasDirections.aspx?id=13141), paragraph 68:
  (2) "may place a debit hold on such transaction amount or account ... with approval at an appropriately higher level and mechanical application of hold at
      account level shall be avoided";
  (3) "shall promptly notify the account holder, if communicating through digital mode ..., otherwise by the End of Day (EOD) of the next working day. Such
      notification shall contain the reasons for placing the debit hold, the process for its removal, the concerned officer's contact details and seeking
      explanation / justification ... within seven calendar days' time from the date of debit hold";
  (4) "take a decision promptly and, in any case, not later than seven calendar days from the date of receipt of such explanation", by removing the hold or
      "continuing the debit hold and reporting to the Jurisdictional Police Authority with reasons"; no explanation: "continue the debit hold and report";
  (5) tells the customer the decision; (7) a direction from the police, a court or a tribunal is followed, and the customer told;
  (8) no direction "within 30 calendar days from the date of reference such authority, the bank shall remove the debit hold on the 31st day, provided it is
      satisfied with the EDD. Otherwise, it shall continue the debit hold"; (9) nodal officers on the website and at branches, complaints "resolved within 30
      calendar days". Definition: "'Debit Hold' means not allowing any debit from a bank account, or an amount placed under hold."
  The same words (compared by script) for small finance (13109), payments (13090), local area (13064), regional rural (13040) and urban co-operative banks (13014).
  No such paragraph in the versions read for rural co-operative banks (12988, updated 18 September 2026) and non-bank lenders (12943, updated 29 December 2025).
  START: the amending notification RBI/2026-27/311 of 27 November 2026 (NotificationUser.aspx?Id=13763), 1(2): "These Directions shall come into effect from
  July 1, 2027, or on such earlier date, as a bank may decide to implement the SOP." Ids 13764 to 13768 say the same. The footnotes of the updated directions
  say "with effect from November 27, 2026"; the notification's own words are used here. Footnote 7: a bank "may review the accounts in which debit hold has
  already been placed".
B. India Code: Bharatiya Nagarik Suraksha Sanhita, 2023, 106(1) "Any police officer may seize any property which may be alleged or suspected to have been stolen, or
  which may be found under circumstances which create suspicion of the commission of any offence", 106(3) "shall forthwith report the seizure to the
  Magistrate having jurisdiction"; 107 a court may attach property on an application by the police. Neither text names bank accounts or a time limit for a
  hold. CGST Act, 2017, 83: "attach provisionally, any property, including bank account"; ends "after the expiry of a period of one year from the date of the
  order". PMLA, 2002, 5(1) "for a period not exceeding one hundred and eighty days", 17(1A) an order to freeze, with a copy served on the person.
C. Income-tax Act, 2025, Gazette text: 416(5) (pp. 439-440) a notice to a person who holds money for the taxpayer to pay it, (d) a copy goes to the taxpayer and all
  joint holders; 500 (p. 473) provisional attachment, "shall cease to have effect after the expiry of six months", which can be extended. The Finance Act,
  2026 does not amend 416 or 500. Older years use the 1961 Act (section 536(2)(c)): sections 226(3) and 281B.
D. PIB, 12 August 2026 (PRID 2298330): the cyber-fraud SOP covers "grievance redressal, removal of lien markings"; a "Grievance Redressal Module for timely
  attending to the grievances relating to freezing of the bank accounts and lien marking of the amount ... functional from April, 2026".
Not read: that SOP itself (mha.gov.in and cybercrime.gov.in could not be opened), so the page gives no time limit for a cyber-crime hold."""

SLUG = "bank-debit-hold-helper"
VERIFIED = "2026-12-28"

# RBI KYC directions, paragraph 68(3), (4), (8), (9), and the start date in the amending notification. VERIFY.md has the row.
HOLD = dict(reply=7, decide=7, police=30, complaint=30, start="2027-07-01")

DIR = ("Reserve Bank of India: Commercial Banks – Know Your Customer Directions, 2025, updated on 27 November 2026, paragraph 68",
       "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141")
AMD = ("Reserve Bank of India: notification of 27 November 2026 (RBI/2026-27/311), with the start date",
       "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13763&Mode=0")
BNSS = ("Bharatiya Nagarik Suraksha Sanhita, 2023, section 106 (India Code)", "https://indiacode.gov.in/handle/123456789/546213")
CGST = ("Central Goods and Services Tax Act, 2017, section 83 (India Code)", "https://indiacode.gov.in/handle/123456789/539318")
PMLA = ("Prevention of Money-Laundering Act, 2002, section 5 (India Code)", "https://indiacode.gov.in/handle/123456789/521247")
ITA = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025), sections 416(5) and 500, pages 439, 440 and 473", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
PIB = ("Press Information Bureau: cyber fraud complaints and frozen accounts, 12 August 2026", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2298330")

CSS = (".dh-w{border:2px solid var(--red);padding:12px 14px;margin:0 0 16px;color:var(--ink)}.dh-w p{margin:0}.dh-w p+p{margin-top:8px}"
       ".dh-s{border:1px solid var(--rule);padding:14px;margin:12px 0;background:var(--paper);color:var(--ink);white-space:pre-wrap;"
       "overflow-wrap:anywhere;text-align:start}"
       "@media screen{:root[data-skin=editorial] .out .dh-s{--ink:var(--e-ink);--rule:var(--e-ink);background:var(--e-face);color:var(--e-ink)}}"
       ".tt.dh-t th,.tt.dh-t td{text-align:start;white-space:normal}"
       ".dh-l{margin:6px 0 0;padding-inline-start:20px}.dh-l li{margin:4px 0}")

WARN = ('<div class="dh-w"><p><b>Someone says they can unfreeze your account for a fee? It is a scam.</b> Never share an OTP, PIN or password to “release” money.</p>'
        "<p>Go to your branch, or call the number printed on your card. This page never asks for an account number.</p></div>")


def tools(ui):
    H = HOLD
    form = (WARN
            + ui.fs("The hold",
                    ui.sel("why", "What did the bank say?", [("", "Choose one"), ("ns", "Nothing, or I am not sure"), ("bank", "Its own check: a suspicious payment or account"), ("pol", "The police or cyber crime asked for it"),
                                                            ("it", "The Income Tax Department"), ("gst", "The GST department"), ("ed", "The Enforcement Directorate (ED)"),
                                                            ("court", "A court, or some other authority"), ("kyc", "My KYC is pending or old"), ("dorm", "I have not used the account for long")])
                    + ui.sel("scope", "What is stopped?", [("ns", "Not sure"), ("amt", "Only one amount"), ("all", "The whole account")])
                    + ui.date("hd", "Date the hold began", "Leave blank if you do not know"))
            + ui.fs("If it is the bank’s own check",
                    ui.sel("co", "What kind of bank?", [("bank", "A bank, other than the next one"), ("rcb", "State or district co-operative bank"), ("nb", "Not a bank: a wallet or loan company")], pick="bank")
                    + ui.sel("sop", "Does the bank already follow RBI’s new hold steps?", [("ns", "I don’t know"), ("yes", "Yes"), ("no", "No, not yet")], "They must start by 1 July 2027. A bank can start sooner")
                    + ui.date("ed", "Date you gave your explanation", "Leave blank if not yet")
                    + ui.date("pd", "Date the bank reported it to the police", "Only if the bank told you")))
    return [dict(
        slug=SLUG, group="money", order=54, who=["salaried", "biz", "senior"],
        name="Bank account on hold or frozen: what to do",
        title="Bank account frozen or on hold? What to do",
        blurb="Bank froze your account or held some money? Pick what the bank said to see who can lift it, what to do first, the dates to watch and a letter to copy.",
        desc="Bank froze your account or put a hold on money? Pick what the bank said to see who can lift it, your next step, the dates to watch, and a letter to copy.",
        keywords=["bank froze my account", "bank account frozen suspicious transaction", "debit hold", "debit freeze", "lien on bank account", "account frozen by cyber crime", "account on hold by police",
                  "khata freeze ho gaya", "how to unfreeze bank account", "bank account attached by income tax", "gst attached bank account", "upi received account frozen"],
        h1="My bank account is on hold. What do I do?",
        lede="A hold means money cannot go out. Who can lift it depends on who asked for it. Pick what the bank told you to see your next step and a letter you can copy.",
        form=form, script="t/debit-hold.js", scripts=("t/eq-common.js",), css=CSS, data=H, layout="stack",
        example={"why": "bank", "scope": "all", "hd": "2027-07-05", "co": "bank", "sop": "yes"},
        empty="Choose what the bank said.",
        out_title="Your next step",
        next=[("kyc-update-due-checker", "Held for KYC? See when it is due", "en"),
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en"),
              ("inoperative-account-reactivation", "Stopped because you did not use it? Restart it free", "en"),
              ("online-fraud-money-back-checker", "You lost money to fraud? What the bank must return", "en"),
              ("pay-demand-or-stay-planner", "Held for an income-tax demand? Pay or ask for time", "en")],
        assume="Counts leave out the first day and include every day after it. RBI’s rule does not say how a day is counted, so reply early.",
        small="Information, not legal advice. Not connected with the RBI, any bank, the police or any department.",
        sections=[
            ("A worked example", "<p>Ravi sold a used phone. The buyer paid by UPI. On 5 July 2027 the bank holds his account and asks where the money came from. The bank did this on its own.</p>"
             + ui.table(["Step", "Date"], [
                 [f"Ravi must explain within {H['reply']} days", "<b>12 July 2027</b>"], ["He sends the chat, the bill and his ID on", "7 July 2027"],
                 [f"The bank must decide within {H['decide']} days", "<b>14 July 2027</b>"],
                 ["If the bank keeps the hold, it must report to the police and tell him", "Say, 14 July 2027"],
                 [f"No order from the police in {H['police']} days: the hold comes off on day {H['police'] + 1}, if the bank’s own check is clear", "<b>14 August 2027</b>"]], "dh-t")),
            ("Who asked for it, and who can lift it", ui.table(["Who", "What we read in the law", "Who can lift it"], [
                ["The bank itself", "RBI’s new steps: notice, your reply, a decision. From 1 July 2027, or sooner if the bank chooses", "The bank"],
                ["Police or cyber crime", "Police can seize property linked to a crime and must report it to a magistrate at once. The section does not name bank accounts and gives no time limit for a hold", "The police office that asked, or a court"],
                ["Income Tax Department", "It can tell a bank to pay it your overdue tax. It must send you a copy. It can also attach property during a case, for six months at first", "The tax officer who sent it"],
                ["GST department", "It can attach a bank account by a written order. The order ends after one year", "The GST Commissioner’s office"],
                ["Enforcement Directorate", "It can attach property for up to 180 days at first. It can also freeze it, and must give you a copy of that order", "That office, or the authority and courts above it"],
                ["The bank, for KYC", "Not a suspicion of crime. Give your papers", "The bank"]], "dh-t")
             + "<p>These are short notes, not every rule. Extra time and other laws can apply. Ask a lawyer about your own order.</p>"),
            ("What to keep ready", ui.bullets([
                "The message or letter from the bank, and the date it came.",
                "Papers for the payment in question: bill, chat, contract, salary slip or loan note.",
                "Your ID and address papers.",
                "A list of what is due soon: EMI, rent, school fees. Tell those people early that your payment may be late.",
            ])),
            ("What not to do", ui.bullets([
                "Do not send false papers or a made-up story. That can make a small problem a crime.",
                "Do not try to go round the hold.",
                "Do not send the money back to a stranger who asks you to. Tell the bank and the police first.",
                "Do not ignore the bank’s message. With no reply, RBI’s steps tell the bank to keep the hold and report it.",
            ])),
            ("Questions", ui.faq([
                ("Can my salary still come in?", "RBI’s words for a debit hold are “not allowing any debit”, that is, money going out. They do not say what happens to money coming in, EMIs or autopay. Ask the bank in writing."),
                ("The hold began before July 2027. Do the new steps apply?", "Only if your bank has already started them. Banks may also review older holds. Ask, and give your explanation anyway."),
                ("How long can a cyber crime hold last?", "Not confirmed. The Home Ministry has a set of steps for these holds, and says a system for complaints about them has worked since April 2026. We could not open the steps "
                 "themselves. Ask the bank in writing which complaint it is for, and how to raise your grievance."),
                ("Can I go to the RBI Ombudsman?", "Yes, if the bank itself is at fault, after you complain to it first. The Ombudsman does not take a complaint about a bank obeying a court, police or other authority."),
                ("Which banks did you check?", "Commercial, small finance, payments, local area, regional rural and urban co-operative banks. We did not find these steps in the rules we read for state and district co-operative banks or for loan companies."),
                ("Is anything I type sent or saved?", "Nothing is sent. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=[DIR, AMD, BNSS, CGST, PMLA, ITA, PIB], verified=VERIFIED,
    )]
