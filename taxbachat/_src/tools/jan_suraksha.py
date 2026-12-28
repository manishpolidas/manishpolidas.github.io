"""PMJJBY and PMSBY: what the ₹436 and ₹20 cover, a family's claim, two premiums, stopping it (round 110 I16, English only).
Script: static/t/jan-suraksha.js. Tests: tests/jan_suraksha.json. Premiums and cover: DEBIT in tools/bank_debit_decoder.py.

Read on 28 December 2026 on www.pib.gov.in:
  Release 2259251, Ministry of Finance, 9 May 2026: ages "18 to 50 years" (PMJJBY) and "18 to 70 years" (PMSBY), "who give their consent to join /
    enable auto-debit"; "eligible to join the scheme through one bank/ Post office account only"; cover "from 1st June to 31st May"; PMJJBY
    "Rs.2 lakh is payable on subscriber's death due to any cause. Lien period of 30 days shall be applicable from the date of enrolment"; the
    pro-rata premiums; PMSBY table: death, both eyes, both hands or feet, or one eye and one hand or foot Rs 2 lakh; one eye, hand or foot Rs 1 lakh.
  Explainer 154428 (PMJJBY), 8 May 2025: "coverage continues up to age 55 for those who join before 50"; "Pro-rata Premiums: If you enroll mid-year".
  Explainer 154426 (PMSBY), 8 May 2025: premium taken "on or before 1st June of each annual coverage period"; cover ends "When the member reaches 70
    years of age (based on the nearest birthday)", "If the member's bank or post office account is closed , or if there is not enough balance";
    "If a member is enrolled through more than one account and premiums are accidentally received multiple times, the insurance benefit will still be
    limited to Rs. 2 lakh only."
  Release 1922622, 9 May 2023: "auto debited every year ... based on a one-time mandate from the account holder".
  Release 2127981, 9 May 2025: the option is "required to be given by 31st May of every year".
  Release 2287200 (figures as on 1 July 2026): same cover, no change of premium named.
Not read (jansuraksha.gov.in, licindia.in, static.pib.gov.in refused by the network; financialservices.gov.in failed its certificate check): the scheme
rules and forms. So these are hedged: the claim form, papers and time limit; whether an accident in the first 30 days is paid under PMJJBY; the
form that stops the debit; refunds of an extra or wrong premium."""
from tools.bank_debit_decoder import DEBIT, PIB, SLUG as DEBIT_SLUG

SLUG = "pmjjby-pmsby-cover-checker"
VERIFIED = "2026-12-28"

# ---- Ages and days as read above. The premium and cover figures stay in DEBIT.
J = {row[0]: row for row in DEBIT["jjby"]}
FULL = max(J)
COVER = dict(jjby=DEBIT["jjby"], full=FULL, sby=DEBIT["sby"], lien=DEBIT["lien"], big=200000, small=100000,
             jJoin=[18, 50], jEnd=55, sJoin=[18, 70])

EXP_J = ("Press Information Bureau: explainer on PMJJBY, 8 May 2025 (cover up to age 55)", "https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=154428&ModuleId=3")
EXP_S = ("Press Information Bureau: explainer on PMSBY, 8 May 2025 (when cover ends, two accounts)", "https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=154426&ModuleId=3")
REL23 = ("Press Information Bureau: 8 years of the schemes, 9 May 2023 (one-time mandate, yearly debit)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=1922622")
REL25 = ("Press Information Bureau: 10 years of the schemes, 9 May 2025 (option given by 31 May)", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2127981")

CSS = (".js-m{width:100%;font:inherit;min-height:15em}.js-l{margin:6px 0 0;padding-inline-start:20px}.js-l li{margin:4px 0}"
       ".tt.js-t th,.tt.js-t td{text-align:start;white-space:normal}")


def tools(ui):
    t, D = ui.tool, COVER
    form = ui.fs("Your cover",
                 ui.sel("need", "What do you want to know?", [("see", "What am I covered for?"), ("claim", "Can we claim?"), ("stop", "How do I stop it?")])
                 + ui.sel("has", "Which premium was taken?", [
                     ("both", f"Both ₹{FULL} and ₹{D['sby']}"), ("j", f"Only ₹{FULL}, or a part of it (PMJJBY, life)"), ("s", f"Only ₹{D['sby']} (PMSBY, accident)"),
                     ("no", "Neither"), ("ns", "I am not sure")], "For the cover year, 1 June to 31 May")
                 + '<div id="js-age">' + ui.fld("yrs", "Age of the person covered", "In full years. To claim: the age when it happened", "42") + "</div>"
                 + '<div id="js-claim" hidden>' + ui.sel("what", "What happened?", [
                     ("nat", "Death from illness, age or another cause"), ("acc", "Death in an accident"),
                     ("d2", "Accident: lost both eyes, hands or feet, or one eye and one hand or foot"), ("d1", "Accident: lost one eye, one hand or one foot")])
                 + ui.date("wd", "Date it happened") + "</div>") \
        + ui.opt("Joined recently, or two banks took it?",
                 ui.date("jd", "Date you first joined PMJJBY", f"Only if it was in this cover year. The first {D['lien']} days are different")
                 + ui.chk("dup", "More than one account paid the same premium"))
    months = {436: "June, July, August", 342: "September, October, November", 228: "December, January, February", 114: "March, April, May"}
    return [dict(
        slug=SLUG, group="family", order=73, who=["salaried", "biz", "senior"],
        name="PMJJBY and PMSBY cover checker",
        title="PMJJBY and PMSBY: what does ₹436 or ₹20 cover?",
        blurb="₹436 or ₹20 taken by the bank? See what it covers at your age, what the family can claim, and what to do if two banks took it.",
        desc="PMJJBY ₹436 or PMSBY ₹20 taken by your bank? See what it covers at your age, what the family can claim, two-bank premiums and how to stop it.",
        keywords=["pmjjby premium deducted from account", "pmjjby claim", "pmsby claim", "pmjjby age limit", "pmjjby 436 benefits", "pmsby 20 rupees benefits", "2 lakh insurance bank account",
                  "pmjjby two bank accounts", "stop pmjjby", "pmjjby claim after death", "jeevan jyoti bima yojana", "suraksha bima yojana", "436 bima kya hai"],
        h1="PMJJBY and PMSBY: what are you covered for?",
        lede=f"Many people pay ₹{FULL} or ₹{D['sby']} a year for government insurance and forget it. Then the family never claims. Pick what was taken and the age. "
             "You see the cover, the claim and a letter to the bank.",
        form=form, script="t/jan-suraksha.js", scripts=("t/eq-common.js",), css=CSS, data=D, layout="stack",
        example={"need": "see", "has": "both", "yrs": "42"},
        empty="Enter the age of the person covered.", out_title="Your cover",
        next=[(DEBIT_SLUG, "Another odd amount cut? See what it was", "en"),
              ("death-in-family-path", "After a death: what to do, in order", "en"),
              ("bank-claim-after-death", "Get the money in their bank account", "en"),
              ("unclaimed-money-checklist", "Look for other money they left", "en"),
              ("nomination-planner", "Check your nominees", "en"),
              ("bank-complaint-escalation", "Bank not helping? Your next step", "en")],
        assume="Goes by government press notes, not the scheme rules, which we could not open. The insurer decides every claim. Premiums can change, most likely from a 1 June.",
        small="Information, not advice. Not connected with any bank, insurer or the government.",
        sections=[
            ("A worked example", f"<p>Ravi is 42. In June his bank took ₹{FULL} and ₹{D['sby']}. He dies in a road accident in November. His wife can ask for ₹2 lakh under each plan: "
             "<b>₹4 lakh</b>.</p><p>Had he died of an illness, only PMJJBY would apply: <b>₹2 lakh</b>.</p>"),
            ("The two plans side by side", ui.table(["", "PMJJBY (life)", "PMSBY (accident)"], [
                ["Premium a year", f"₹{FULL}", f"₹{D['sby']}"],
                ["Pays for", "Death from any cause", "Death or serious injury in an accident"],
                ["Pays", "₹2 lakh", "₹2 lakh. ₹1 lakh for losing one eye, hand or foot"],
                ["Age to join", f"{D['jJoin'][0]} to {D['jJoin'][1]}", f"{D['sJoin'][0]} to {D['sJoin'][1]}"],
                ["Cover ends", f"At {D['jEnd']}, if you joined before {D['jJoin'][1]}", f"At {D['sJoin'][1]}, by the nearest birthday"],
                ["At the start", f"A waiting period of {D['lien']} days", "None named in the notes we read"]], "js-t")),
            ("Joining PMJJBY late costs less", ui.table(["Month you join", "First premium"], [[months[r[0]], f"₹{r[0]}"] for r in D["jjby"]], "js-t")
             + f"<p>The next full ₹{FULL} is taken for the year from 1 June. PMSBY is ₹{D['sby']}; the notes name no lower price for joining late.</p>"),
            ("How the family claims", ui.steps([
                ("Find the debit", f"Look in the passbook for ₹{FULL} or ₹{D['sby']}, mostly around the end of May or early June."),
                ("Go to that bank or post office", "Ask which insurer holds the cover, and for the claim form. Ask at every bank the person used."),
                ("Take papers", "Usually the death certificate, the passbook, and the nominee’s own ID and bank details. For an accident, police and hospital papers too. "
                 "This is common practice, not a list from the rules: ask the bank for its list."),
                ("Go soon, and get a receipt", "We could not read the time limit for a claim. Late is still worth asking. Never pay anyone a fee or share an OTP to “release” the money.")])),
            ("Questions", ui.faq([
                ("Two banks took the premium. Will we get double?", "No. The PMSBY note says the benefit stays at ₹2 lakh. You may join PMJJBY through one account only as well. Keep one, stop the other, and ask the bank to return the extra."),
                ("The account was empty in May. Am I covered?", "Maybe not. The PMSBY note says cover ends if there is not enough balance or the account is closed. No debit in the passbook is a warning sign for either plan. Ask the bank."),
                ("Can the bank take it without asking?", "The plans are for people who agree to join and to the yearly debit. It is a one-time yes, so it repeats every year. If you never agreed, ask for a copy of your consent."),
                ("Is my entry sent anywhere?", "No. The sums run in this browser."),
            ])),
        ],
        sources=[PIB, EXP_J, EXP_S, REL23, REL25], verified=VERIFIED,
    )]
