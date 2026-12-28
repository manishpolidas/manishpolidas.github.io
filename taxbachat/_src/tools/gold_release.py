"""Gold loan paid but the gold not returned: seven working days, then ₹5,000 a day (round 95 F27, English only).
Script: static/t/gold-release.js, after static/t/eq-common.js (TB.eq dates). Tests: tests/gold_release.json.

Read on www.rbi.org.in on 27 December 2026, Responsible Business Conduct Directions, 2025, one for each kind of lender
(BS_ViewMasDirections.aspx?id=...): commercial banks 13140, small finance banks 13108 (both updated to 1 October 2026; paras 362, 377 to
391), local area banks 13063 (181, 196 to 210), regional rural banks 13039 (381, 397 to 411), urban co-operative banks 13013 (270, 285 to
299), rural co-operative banks 12987 (322, 338 to 352), NBFCs 12942 (updated to 1 July 2026; 58 to 72). The same words in each:
  377 "shall release or return the pledged eligible collateral held as security to the borrower(s) / legal heir(s) on the same day but in any
      case, not exceeding a maximum period of seven working days upon full repayment or settlement of the loan."
  386 "In case of any damage ... the cost of repair shall be borne by the bank."  387 loss, or a shortfall in weight or purity: "shall suitably
      compensate the borrower(s) / legal heir(s)."
  388 "where reasons for delay are attributable to a bank, the bank shall compensate the borrower(s) / legal heir(s) at the rate of ₹5,000 for
      each day of delay beyond the timeline"; if not, it "shall communicate reasons"; reminders if the borrower has not come.
  389 without prejudice to other compensation under any law.  390 unclaimed after two years.
  362 "shall be applicable from April 1, 2026" (the NBFC text had this too, para 42, deleted from that day).
Older loans: Lending Against Gold and Silver Collateral Directions, 6 June 2025 (NotificationUser.aspx?Id=12859), para 4: "Loans sanctioned
prior to the date of adoption of the Directions by the RE shall continue to be governed by the extant guidelines". The 2025 Directions above do
not repeat this, so the page says an amount "may be due" for them. Para 5 there: consumption and income generation loans, and HFCs, covered.
Not defined: "working day". Sundays and the second and fourth Saturdays are left out, as on tools/inoperative_account.py."""

from tools.bank_complaint import OMB
from tools.inoperative_account import SAT

SLUG = "gold-loan-release-checker"
VERIFIED = "2026-12-27"

# ---- RBI figures, paragraphs 362, 377 and 388. VERIFY.md has the row.
GOLD = dict(perDay=5000, work=7, start="2026-04-01", wait=OMB["wait"], window=OMB["window"])

MD = "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id="
SOURCES = [("Reserve Bank of India: Commercial Banks – Responsible Business Conduct Directions, 2025, updated on 1 October 2026, paragraphs 362 to 391", MD + "13140"),
           ("Reserve Bank of India: the same rule for small finance banks, paragraphs 377 to 390", MD + "13108"),
           ("Reserve Bank of India: the same rule for urban co-operative banks, paragraphs 285 to 298", MD + "13013"),
           ("Reserve Bank of India: the same rule for rural co-operative banks, paragraphs 338 to 351", MD + "12987"),
           ("Reserve Bank of India: the same rule for finance companies (NBFCs), paragraphs 58 to 71", MD + "12942"),
           ("Reserve Bank of India: the first gold and silver loan Directions, 6 June 2025, paragraph 4: older loans", "https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=12859"),
           SAT]


def tools(ui):
    fs, fld, date, sel, t = ui.fs, ui.fld, ui.date, ui.sel, ui.tool
    form = (
        fs("Your gold loan",
           date("paid", "Date you paid the loan in full", "The day the last rupee was paid, or the settlement was completed")
           + date("back", "Date you got the gold back", "Leave blank if you do not have it yet")
           + sel("len", "Who gave the loan?", [("bank", "Bank"), ("coop", "Co-operative bank"), ("nbfc", "Finance company (NBFC)"), ("hfc", "Housing finance company"),
                                               ("other", "Jeweller, moneylender or someone else")], pick="bank")
           + sel("old", "When did you take the loan?", [("new", "On or after 1 April 2026"), ("old", "Before 1 April 2026")], pick="new"))
        + ui.opt("Holidays, damaged gold or a complaint",
                 fld("hol", "Bank holidays in the first days", "Not Sundays, or second and fourth Saturdays", "0").replace('<input type="text"', '<input type="text" data-nowords', 1)
                 + sel("why", "Whose delay was it?", [("them", "The lender’s, or no reason given"), ("me", "Mine: I did not go to collect it")], pick="them")
                 + sel("st", "Is anything wrong with the gold?", [("ok", "No, or not seen yet"), ("dam", "It is damaged"), ("less", "Weight or purity is less"), ("lost", "They lost some or all of it")], pick="ok")
                 + fld("got", "Money already paid to you for the delay", "", "0")
                 + date("cp", "Date you complained to the lender", "To see when you can go to the RBI Ombudsman")))
    return [dict(
        slug=SLUG, group="money", order=51, who=["salaried", "biz", "home", "senior"],
        name="Gold loan paid but gold not returned: compensation calculator",
        title="Gold loan paid, gold not returned? Money due",
        blurb="Gold loan paid off and the gold is still not back? See the last day they had, the ₹5,000 a day after it, and a letter to send.",
        desc="Gold loan paid but the gold is not back? Count the seven working days, see the ₹5,000 a day due if the lender is late, and copy a letter.",
        keywords=["gold not returned after loan repayment", "bank not returning gold", "gold loan closure release time", "gold loan 7 working days", "5000 per day gold loan",
                  "gold loan delay compensation", "gold loan jewellery damaged", "bank lost my gold", "sona wapas nahi mila", "gold loan band karne ke baad sona"],
        h1="Gold loan paid, but the gold is not back?",
        lede="Your gold should come back the day you pay the loan in full, or within seven working days at most. If the lender is late and it is the lender’s fault, "
             "it owes you ₹5,000 for each day. Enter your dates to see the amount, and a letter you can copy.",
        form=form, script="t/gold-release.js", scripts=("t/eq-common.js",), data=GOLD, layout="stack", css=".gr-m{width:100%;font:inherit;min-height:16em}",
        example={"paid": "2026-12-01", "back": "2026-12-15", "len": "bank", "old": "new"},
        empty="Enter the date you paid the loan in full.",
        out_title="What is due to you",
        next=[("bank-complaint-escalation", "No answer from the lender? When to go to the RBI Ombudsman", "en"),
              ("loan-closure-document-delay", "Property papers not returned after a loan? What is due", "en"),
              ("loan-prepayment-charge-checker", "Charged for closing the loan early? Check it", "en"),
              ("credit-report-error-compensation", "Closed loan still in your credit report? Get it fixed", "en"),
              ("gold-loan-calculator", "Need a new gold loan? See how much you can get", "en")],
        assume="Working days start the day after you paid. They leave out Sundays, the second and fourth Saturdays, and any holidays you add. RBI’s rule does not define a working day, so the "
               "lender may count a day or two differently. The delay itself is counted in calendar days.",
        small="Information, not advice. Not connected with the RBI or any lender. The lender may say the delay was not its fault, so treat the amount as a claim, not a promise.",
        sections=[
            ("A worked example", "<p>Lata pays off her gold loan on Tuesday, 1 December 2026. She gets her bangles back on 15 December.</p>"
             + ui.table(["Step", "Result"], [["Seven working days: 2, 3, 4, 5, 7, 8 and 9 December", "Last day: 9 December"], ["Gold came back", "15 December"], ["Days late", "6"],
                                             ["6 × ₹5,000", "<b>₹30,000</b>"]])),
            ("When you collect the gold", ui.steps([
                ("Take proof that the loan is closed", "Ask for a receipt or closure letter with the date and nothing due."),
                ("Check the gold before you sign", "Compare it with the certificate you got when you pledged it: each piece, its weight and its purity. The lender must do this check with you."),
                ("Write down anything wrong", "Do it on the spot, on the paper you sign. The lender must pay to repair damage. If gold is lost, or its weight or purity is less, it must compensate you."),
                ("Not returned? Ask in writing", "Send the letter from this page and keep the complaint number."),
            ])),
            ("When the ₹5,000 may not be due", ui.bullets([
                "<b>You did not go to collect it.</b> The money is only for a delay that is the lender’s fault. It must still send you reminders.",
                "<b>The lender has another reason.</b> It must tell you what it is. Ask for it in writing.",
                "<b>Something was still owed.</b> The days start only when the loan is paid in full or settled.",
                "<b>The loan is older than April 2026.</b> RBI’s first version of these rules left older loans under the earlier ones. The present version does not say so. Claim it, but expect a question.",
                "<b>You paid before 1 April 2026.</b> The rule applies from that day.",
                "<b>A jeweller or moneylender gave the loan.</b> We did not find this RBI rule for them.",
            ])),
            ("Questions", ui.faq([
                ("Which lenders does this cover?", "We read the same rule for commercial, small finance, regional rural, local area and co-operative banks, and for finance companies. RBI’s 2025 gold loan rules name housing finance companies too."),
                ("Is a business or farm loan covered?", "Yes, as we read it. The rule is about the gold pledged and makes no exception for the use of the loan."),
                ("Is silver covered?", "Yes. The same days and the same ₹5,000 apply to silver jewellery, ornaments and coins."),
                ("The borrower has died. Who gets the gold?", "The legal heirs, and the same time limit applies once the loan is paid. Ask the branch which papers it needs."),
                ("What if I leave the gold there for long?", "After two years from full payment it is treated as unclaimed. It is still yours, but collect it early."),
                ("My gold was auctioned. What then?", "That is a different rule. See " + t("gold-loan-calculator", "what must happen in an auction") + ", on the gold loan page."),
                ("Is anything I type sent?", "No. This page never asks for your name or loan number. Your entries stay in this browser until you press Start again."),
            ])),
        ],
        sources=SOURCES, verified=VERIFIED,
    )]
