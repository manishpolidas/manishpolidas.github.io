"""Why did the bank take this money? (round 92 E15, English only). Script: static/t/bank-debit.js. Tests: tests/bank_debit.json.

Read on 27 December 2026:
  PIB release 2259251, Ministry of Finance, 9 May 2026 (the three Jan Suraksha schemes):
    PMJJBY: "Rs.436/- per annum per member"; joining in "June, July and August – Full Annual Premium of Rs.436/-", "September, October, and
      November – pro rata premium of Rs. 342/-", "December, January and February – pro rata premium of Rs. 228/-", "March, April and May – pro
      rata premium of Rs. 114/-"; "Rs.2 lakh is payable on subscriber's death due to any cause. Lien period of 30 days shall be applicable from
      the date of enrolment"; cover "from 1st June to 31st May"; ages 18 to 50; "eligible to join the scheme through one bank/ Post office
      account only".
    PMSBY: "Rs.20/- per annum per member", accidental death or both eyes, hands or feet Rs. 2 lakh, one eye, hand or foot Rs. 1 lakh; 18 to 70.
    Both: account holders "who give their consent to join / enable auto-debit".
  PIB release 2127981 (May 2025): the option for the year is "required to be given by 31st May of every year".
  APY: the PFRDA chart (17.pdf), held in tools/schemes_more.py, re-read and the same; PFRDA APY FAQs: auto-debit "on any date of the particular
    month"; overdue interest "Rs.1 of every Rs.100 contribution, or part thereof, per month"; "voluntary exit under APY before 60 years of age is
    permitted", refund of own contributions "along with accrued income ... (after deducting the account maintenance charges)".
  ATM cap of 23: tools/bank_debits.py A_RULE.
Not read: the PMJJBY and PMSBY rules and forms on jansuraksha.gov.in (not reachable), so the day the yearly debit runs, the form that stops it, the
exceptions to the 30 days and claim deadlines are hedged. The words banks print on statements are common usage, not from any rule."""
from tools.bank_debits import A_RULE, CASH
from tools.schemes_more import APY, S_APYFAQ, S_CHART

SLUG = "bank-debit-decoder"
VERIFIED = "2026-12-27"

# ---- Scheme premiums in rupees, with the months each fits. Source: PIB below. VERIFY.md has the row.
DEBIT = dict(
    jjby=[[436, [5, 6, 7, 8]], [342, [9, 10, 11]], [228, [12, 1, 2]], [114, [3, 4, 5]]],
    sby=20, sbyMonths=[5, 6], cover="₹2 lakh", part="₹1 lakh", lien=30, atm=A_RULE["cap"],
    pensions=APY["pensions"], chart=APY["chart"],
)
PIB = ("Press Information Bureau: the three Jan Suraksha schemes, 9 May 2026 (premiums, months and cover)",
       "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2259251")

CSS = (".dd-m{width:100%;font:inherit;min-height:15em}.dd-l{margin:6px 0 0;padding-inline-start:20px}.dd-l li{margin:4px 0}"
       ".dd-c{border:1px solid var(--rule);padding:10px 14px;margin:10px 0}.dd-c h3{margin:0 0 4px}.dd-c p{margin:4px 0}"
       ".tt.dd-t th,.tt.dd-t td{text-align:start;white-space:normal}")

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def tools(ui):
    D, t = DEBIT, ui.tool
    form = ui.fs("The line on your statement",
                 ui.fld("amt", "Amount taken", "Rupees and paise, as shown", "436", dec=True)
                 + ui.sel("mon", "Month it was taken", [("", "Choose one")] + [(str(i + 1), m) for i, m in enumerate(MONTHS)])
                 + ui.fld("nar", "Words next to it, if any", "Leave out account and reference numbers. Not saved or sent", "PMJJBY RENEWAL", kind="text")
                 .replace("<input ", "<input data-nosave ", 1)
                 + ui.sel("know", "Did you agree to it?", [("ns", "I am not sure"), ("yes", "Yes"), ("no", "No, I never agreed")]))
    rows = [[f"₹{a}", " to ".join([MONTHS[m[0] - 1], MONTHS[m[-1] - 1]]), "PMJJBY life cover" + (", for the full year" if a == 436 else ", for a late start")]
            for a, m in D["jjby"]]
    rows.append([f"₹{D['sby']}", "Often around June", "PMSBY accident cover"])
    rows.append(["₹42 to ₹1,454", "Every month", "Atal Pension Yojana (APY), by your age when you joined and the pension you chose"])
    rows.append([f"Up to ₹{D['atm']} each, plus tax", "Any", "ATM use beyond the free limit"])
    return [dict(
        slug=SLUG, group="money", order=53, who=["salaried", "biz", "senior"],
        name="Why was money deducted from my bank account?",
        title="Why did my bank deduct ₹436 or ₹20?",
        blurb="₹436, ₹20 or another odd amount cut from your account? See what it probably was, what you get for it, and how to stop it.",
        desc="Bank cut ₹436, ₹20 or another odd amount? Enter the amount, month and words on the statement to see what it probably was and how to stop it.",
        keywords=["rs 436 deducted from account", "436 rupees debit", "rs 20 deducted from bank", "pmjjby debit", "pmsby debit", "apy debit", "nach debit meaning",
                  "unknown debit in bank account", "bank charges meaning", "342 deducted", "paise kyu kate bank se", "stop pmjjby"],
        h1="Why was this money deducted from my bank account?",
        lede="Small debits nobody remembers are often a government insurance or pension plan. Enter the amount and month to see the likely reason. "
             "It is only a likely match: your bank can tell you for certain.",
        form=form, script="t/bank-debit.js", css=CSS, data=D, layout="stack",
        example={"amt": "436", "mon": "6", "know": "ns"},
        empty="Enter the amount taken from your account.", out_title="What it probably was",
        next=[("pmjjby-pmsby-cover-checker", "₹436 or ₹20? See what it covers and how to claim", "en"),  # round-110
              ("inoperative-account-reactivation", "Charged on an account you do not use? Check it", "en"),  # round-93
              ("autopay-mandate-checker", "Autopay you did not expect? Check it", "en"),
              ("online-fraud-money-back-checker", "Nobody in the family knows it? What the bank must return", "en"),
              ("atm-and-balance-charge-checker", "ATM or low balance charge? Check it", "en"),
              ("atal-pension-yojana-calculator", "What your APY pension will pay"),
              ("bank-statement-tax-sifter", "Sort a whole year’s statement for tax"),
              ("bank-complaint-escalation", "Bank not replying? When to go to the RBI Ombudsman", "en")],
        assume="Many different debits can share one amount. The match uses only what you typed, and the premiums we read on 27 December 2026. They can change, most likely from a 1 June.",
        small="Information, not advice. Not connected with any bank, insurer or the government.",
        sections=[
            ("A worked example", f"<p>Sunita sees ₹436 taken in June. PMJJBY, a government life cover, costs ₹436 for a year that starts on 1 June. So it is a likely match. "
             f"If she dies in that year, her nominee can claim {D['cover']}. She asks the bank to confirm, and decides to keep it.</p>"
             "<p>The same ₹436 could also be a monthly pension payment: APY takes ₹436 from someone who joined at 37 for a ₹2,000 pension. If it comes every month, it is not PMJJBY.</p>"),
            ("Amounts people ask about", ui.table(["Amount", "When", "What it may be"], rows, "dd-t")),
            ("What the three plans give", ui.table(["Plan", "What you get", "Who can join"], [
                ["PMJJBY", f"{D['cover']} to your nominee on death from any cause. A waiting period of {D['lien']} days applies from joining", "18 to 50"],
                ["PMSBY", f"{D['cover']} on death in an accident, or loss of both eyes, hands or feet. {D['part']} for one", "18 to 70"],
                ["APY", "A pension of ₹1,000 to ₹5,000 a month from age 60", "18 to 40, and not an income-tax payer when joining"]], "dd-t")
             + "<p>You can join PMJJBY and PMSBY through one account only. If two banks take the premium, ask one of them to stop.</p>"),
            ("Questions", ui.faq([
                ("Can the bank enrol me without asking?", "The schemes are for people who give their consent to join and to the auto-debit. If you never did, ask the bank in writing for a copy of your consent."),
                ("How do I stop it?", "Write to the bank and ask it to stop the auto-debit. Keep proof. The cover ends when the paid year does. We could not read the official form or the rule on refunds, so ask the bank about both."),
                ("Can I leave APY early?", f"Yes. You get back what you paid and what it earned, less charges, not the pension. See {t('atal-pension-yojana-calculator', 'what the pension would be')} first."),
                ("What do ACH, NACH and ECS mean?", "They are ways a company collects money from your account after you sign a mandate, such as for a loan, a SIP or insurance. Ask the bank for the company’s name."),
                ("Are my statement words saved?", "No. They are read in this browser only, and are not saved or sent."),
            ])),
        ],
        sources=[PIB, ("Press Information Bureau: the same schemes, May 2025 (the option is given by 31 May each year)",
                       "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2127981"), S_CHART, S_APYFAQ, CASH],
        verified=VERIFIED,
    )]
