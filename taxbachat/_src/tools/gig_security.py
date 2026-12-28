"""Gig worker social security check: can you register on e-Shram, and what is in force versus still waiting. (round 115 I34, English only.)
Script: static/t/gig-security.js. Tests: tests/gig_security.json.

Read on 28 December 2026.
Code on Social Security, 2020 on India Code (as on 21 November 2025; sections 17 to 141 in force that day, S.O. 5319(E), page 8):
  2(35) gig worker: works "outside of traditional employer-employee relationship" (page 14); 2(60), 2(61) platform work and worker (page 16).
  113(1) "Every unorganised worker, gig worker or platform worker shall be required to be registered": "(a) he has completed sixteen years of age", "(b) ... self-declaration";
    113(2) "such documents including Aadhaar number"; "self registration" (page 69).
  114(1) "The Central Government may frame and notify" schemes: life and disability, accident, health and maternity, old age, creche; 114(4) aggregators pay "not exceeding two per
    cent., but not less than one per cent., as may be notified ... of the annual turnover", at most "five per cent. of the amount paid or payable" to workers; 114(5) "The date
    of commencement of contribution ... shall be notified" (page 70).
PIB 2303053 (25 August 2026), e-Shram: "aged 16 years and above"; "must not be an income tax-payer or a member of the ... (EPFO) or the ... (ESIC)"; "completely free of cost";
  "their Aadhaar number (for Aadhar eKYC) and a mobile number (preferably linked with Aadhaar)"; "a one-time process"; Common Service Centre or State Seva Kendra; "may support the
  formulation and implementation of suitable social security and welfare measures".
PIB 2330299 (30 October 2026): National Social Security Board notified; it will "recommend to the Central Government for framing suitable schemes".
PIB 2109421 (8 March 2025): register "so that they may be considered for the benefits" (AB-PMJAY); PIB 2220307 (29 January 2026): 12 aggregators on the module.
Karnataka Act 72 of 2025 on India Code: 1(2) in force from 30 May 2025; 10(2) electronic registration by the Board within thirty days; 10(4) unique ID; 20(1) welfare fee "not less
  than one percent but not more than five percent of the payout", charged "from an aggregator or platform". Rules: Gazette of 20 November 2025.
NOT read, so not stated: the Social Security (Central) Rules, 2026 (said to set a count of days worked; the visitor types the count if told), any notified scheme, contribution
rate or start date, the Lok Sabha replies on sansad.in, other states' laws. e-Shram itself was not reachable; its address is the one PIB prints."""
from tools.labour_code_pay import SRC_SS

SLUG = "gig-social-security-checker"
VERIFIED = "2026-12-28"
RULE = dict(minAge=16)
PIB = "https://www.pib.gov.in/PressReleasePage.aspx?PRID=%s&reg=3&lang=1"
SRC = [(SRC_SS[0].replace("sections 2(88), 16 and 53", "sections 2, 113 and 114"), SRC_SS[1]),
       ("PIB, 25 August 2026: e-Shram, who can register and how", PIB % "2303053"),
       ("PIB, 30 October 2026: National Social Security Board notified for gig and platform workers", PIB % "2330299"),
       ("PIB, 29 January 2026: social security for gig and platform workers", PIB % "2220307"),
       ("Karnataka Platform Based Gig Workers (Social Security and Welfare) Act, 2025, on India Code", "https://indiacode.gov.in/items/86e32455-4fa9-4879-ac3a-e0c89c41d6e4")]
CSS = ".gss-m{width:100%;font:inherit;min-height:14em}.gss-l{margin:6px 0 0;padding-inline-start:20px}.gss-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, seg, opt, t = ui.fs, ui.fld, ui.sel, ui.seg, ui.opt, ui.tool
    form = (
        fs("You and your work",
           sel("work", "How do you work?", [("app", "Through an app: delivery, cab, home service and so on"), ("own", "Short jobs on my own, no app and no employer"),
                                            ("pay", "On a company’s payroll, with a salary slip"), ("dk", "Not sure")])
           + fld("myage", "Your age", "In full years", "28")
           + seg("tax", "Do you pay income tax?", [("no", "No"), ("yes", "Yes")], "Say no if your tax for the year is nil")
           + seg("mem", "Are you a member of PF or ESI?", [("no", "No"), ("yes", "Yes")], "For example, from another job")
           + seg("reg", "Do you have an e-Shram number?", [("no", "No"), ("yes", "Yes")]))
        + opt("Your state and days worked",
              sel("st", "Where do you work?", [("oth", "Another state"), ("KA", "Karnataka")], "Karnataka has its own law. Other states may too")
              + fld("days", "Days you worked for apps in the last year", "April to March. Your app’s earnings page can show it", "150")
              + fld("need", "Days needed, if your app or the office told you", "We could not read the official count", "")))
    return [dict(
        slug=SLUG, group="business", also=["money"], order=47, who=["biz"],
        name="Gig worker social security check",
        title="Gig worker e-Shram registration: can you join?",
        blurb="Deliver, drive or work through an app? See if you can register for social security, what papers you need, and which benefits are not ready yet.",
        desc="Delivery rider, cab driver or app worker? See if you can register on e-Shram, which papers you need, and which gig worker benefits have not started yet.",
        keywords=["gig worker social security registration", "e-shram for delivery boy", "gig worker benefits", "platform worker registration", "eshram card gig worker", "gig worker labour code",
                  "delivery partner insurance government", "cab driver e-shram", "aggregator contribution gig workers", "karnataka gig worker act", "gig worker yojana"],
        h1="Can you register for gig worker social security?",
        lede="A new law covers people who work through apps. The first step is a free registration. Some benefits have not started yet. Answer a few questions to see where you stand and what to keep ready.",
        form=form, script="t/gig-security.js", css=CSS, data=RULE, layout="stack",
        example={"work": "app", "myage": "28", "tax": "no", "mem": "no", "reg": "no", "st": "oth"},
        empty="Enter your age.",
        out_title="Where you stand",
        next=[("gig-worker-earnings-calculator", "See what you really earn an hour", "en"),
              ("pmjjby-pmsby-cover-checker", "Low-cost life and accident cover you can take now", "en"),
              ("in-hand-salary-calculator", "On a payroll? See your PF and take-home")],
        assume="Your answers are correct for today. The page reads the central law and official notes. It does not check your record on e-Shram.",
        small="Information, not advice. Not connected with e-Shram, any government office or any app.",
        sections=[
            ("A worked example", "<p>Salim is 28 and delivers food through two apps. He pays no income tax and has no PF or ESI. He does not have an e-Shram number.</p>"
             "<p>He can register now, free, with his Aadhaar and mobile number. He should not count on a pension or insurance from the new law yet. "
             "We found no official notice that says those benefits have started.</p>"),
            ("What has started and what has not", "<p>This is what we could read on official sites on 28 December 2026.</p>" + ui.table(["Part of the law", "Status"], [
                ["Gig and platform workers named in the law", "In force from 21 November 2025"],
                ["Registration from age 16 with Aadhaar", "In force. e-Shram is open for it"],
                ["National board to advise on schemes", "Notified, as told on 30 October 2026"],
                ["Insurance, health, maternity and old-age schemes", "The law lets the government start them. We found no notice of one"],
                ["Money from app companies: 1% to 2% of yearly sales, up to 5% of what they pay workers", "In the law. We found no notice of the final rate or start date"],
                ["Days you must work to qualify", "Said to be in the 2026 rules. We could not open them"]])
             + "<p>The part on app companies is in section 114 of the Code on Social Security, 2020 (page 70). It is paid by the company. The law does not call it a cut from your pay.</p>"),
            ("How to register", "<p>Go to register.eshram.gov.in, or to a Common Service Centre. It is free and done once. You need:</p>" + ui.bullets([
                "Your Aadhaar number.", "A mobile number, best if linked to your Aadhaar.", "Details of your work. It is on your own word."])
             + "<p>Never pay anyone for it. Never share your OTP with a caller.</p>"),
            ("Do you pay income tax, or have PF or ESI?", "<p>PIB’s note on e-Shram says such people cannot register there. The law itself does not say this about gig workers. "
             "If you also have a job with PF, ask your app or a Common Service Centre before you apply.</p>"),
            ("If you work in Karnataka", "<p>Karnataka has its own law from 30 May 2025. App companies must give the state board their list of workers. The board gives each worker an ID. "
             "The companies pay a welfare fee of 1% to 5% of each payout. Ask your app for your ID.</p>"),
            ("Questions", ui.faq([
                ("Will I get free hospital cover?", "The government has said it plans Ayushman Bharat cover for app workers, and asked them to join e-Shram for it. We could not confirm that it has begun for all."),
                ("I work for three apps. Do I register three times?", "No. e-Shram gives you one number, once. Give the same number to each app."),
                ("Does this make me an employee?", "No. The law describes gig work as work outside a normal job. It does not give you PF, paid leave or a notice period."),
                ("Should I count my days?", "Yes. Save your monthly earnings pages. If a scheme asks for days worked, you will have proof."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
