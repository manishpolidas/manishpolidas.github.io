"""Unused leave at the end of the year: carry forward, cash or lapse? (round 114 I12, English only.)
Script: static/t/leave-carry.js with t/gstb-lib.js. Tests: tests/leave_carry.json.

Read on India Code on 27 December 2026, Occupational Safety, Health and Working Conditions Code, 2020 (in force from 21 November 2025, S.O. 5321(E)):
  32(1)(i) "worked one hundred and eighty days or more in such calendar year"; (ii) "one-day leave for every twenty days of his work";
  (vi) on leaving, "wages in lieu"; (a) discharged, dismissed or quits: "before the expiry of the second working day";
  (vii) leave not taken "shall be added to the leave to be allowed to him in the succeeding calendar year"; (a) the total carried forward "shall not exceed thirty
    days"; (b) leave applied for and "not been given ... entitled to carry forward the leave refused without any limit";
  (viii) "entitled on his demand for encashment of leave at the end of calendar year"; (ix) over thirty days, "to encash such exceeded leave". Page 33.
  2(1)(v) establishment: "in which ten or more workers are employed" (page 12). 2(1)(zzl) worker: not "mainly in a managerial or administrative capacity", nor
    supervisory "drawing wage exceeding eighteen thousand rupees per month or an amount as may be notified" (page 19).
  1(3) not the offices of the Central or State Government (page 8). 32(2), 127: governments can extend or exempt.
NOT read: the Central rules of 2026 and the labour ministry's FAQs (labour.gov.in not reachable), any state rules or shop law, any notified change to the
eighteen thousand. Our reading: refused leave comes on top of the thirty days; the law's leave is a floor and extra leave from the employer follows its policy."""
SLUG = "leave-carry-forward-checker"
VERIFIED = "2026-12-27"
LAW = dict(cap=30, per=20, minDays=180)
SRC = [("Occupational Safety, Health and Working Conditions Code, 2020, sections 2 and 32 (leave with wages), on India Code",
        "https://indiacode.gov.in/items/68f0e43a-9120-4028-8e08-0f63f5a0e061")]
CSS = ".lcf-m{width:100%;font:inherit;min-height:16em}.lcf-l{margin:6px 0 0;padding-inline-start:20px}.lcf-l li{margin:4px 0}"


def tools(ui):
    fs, fld, sel, opt, t = ui.fs, ui.fld, ui.sel, ui.opt, ui.tool
    form = (
        fs("Your leave and your job",
           fld("bal", "Unused earned leave, in days", "Also called privilege or annual leave. Leave out casual and sick leave", "38", dec=True)
           + sel("place", "Where do you work?", [("ten", "A company, shop or factory with 10 or more workers"), ("few", "One with fewer than 10 workers"),
                                                 ("gov", "A government office"), ("dk", "Not sure")])
           + sel("job", "What is your work?", [("w", "Office, technical, skilled or manual work"), ("s", "Supervisor, paid up to ₹18,000 a month"),
                                               ("s2", "Supervisor, paid more than that"), ("m", "Mainly a manager"), ("dk", "Not sure")],
                 "Go by what you do each day, not your job title"))
        + opt("What does your company say?",
              fld("cap", "Most days it lets you carry forward", "Enter 0 if it says all unused leave lapses", "10", dec=True)
              + fld("ref", "Days you asked for but were refused", "Of the unused days above", "0", dec=True))
        + opt("What the days are worth",
              fld("pay", "Your pay for one day, ₹", "Ask how your company works it out", "1,000", dec=True)
              + fld("worked", "Days you worked this year", "To see the leave the law gives you", "240", dec=True)))
    return [dict(
        slug=SLUG, group="salary", order=21, who=["salaried"],
        name="Leave carry forward checker",
        title="Can your company lapse your leave? Check",
        blurb="Company says unused leave will lapse? See how many days carry forward, which you can ask to be paid for, and what to write.",
        desc="Can your company lapse your unused leave? See how many earned leave days carry forward under the labour code, how many can be paid in cash, and what to write.",
        keywords=["can company lapse my leave", "leave carry forward", "earned leave carry forward rule", "unused leave lapse", "leave encashment every year", "privilege leave lapse",
                  "leave policy new labour code", "30 days leave carry forward", "leave refused by company", "chhutti lapse"],
        h1="Can your company make your unused leave lapse?",
        lede="A new labour law says many workers can carry unused leave to the next year, or ask for cash. Answer three questions to see what looks yours, and get a message to send to HR.",
        form=form, script="t/leave-carry.js", scripts=("t/gstb-lib.js",), css=CSS, data=LAW, layout="stack",
        example={"bal": "38", "place": "ten", "job": "w", "cap": "10", "pay": "1000"},
        empty="Enter your unused earned leave in days.",
        out_title="What happens to your leave",
        next=[("leave-encashment-calculator", "See the tax on cash for unused leave"),
              ("full-and-final-settlement-calculator", "Leaving the job? Work out your last pay"),
              ("overtime-and-per-day-salary-calculator", "Find what one day of your pay is worth", "en"),
              ("salary-not-paid-on-time", "Money not paid? What to do", "en"),
              ("labour-code-salary-impact", "Will the labour code change your take-home?", "en")],  # round-115
        assume="Your days are all earned leave from this employer, up to the end of the calendar year. We read refused leave as coming on top of the 30 days. State shop laws, state rules and "
               "the central rules of 2026 are not checked here: they can add to this or change it.",
        small="Information, not advice. Not connected with any labour office.",
        sections=[
            ("A worked example", "<p>Sunita works in the accounts team of a firm with 60 people. She has 38 days of earned leave left in December. Her firm says only 10 days carry forward.</p>"
             + ui.table(["Under the labour code", "Days"], [["Carry forward to next year", "30"], ["Can be paid in cash", "8"], ["Lost", "0"]])
             + "<p>One day of her pay is ₹1,000, so the 8 days are worth ₹8,000. She sends HR a message and asks for both in writing.</p>"),
            ("What the law says", "<p>This is section 32 of the Occupational Safety, Health and Working Conditions Code, 2020. It has been in force since 21 November 2025.</p>" + ui.bullets([
                "<b>Earning it.</b> One day of paid leave for every 20 days you work, once you have worked 180 days in the calendar year.",
                "<b>Carry forward.</b> Leave you did not take is added to next year’s, up to 30 days in all.",
                "<b>Refused leave.</b> Did you ask for leave and not get it? Those days carry forward with no limit.",
                "<b>Cash.</b> You can ask to be paid for unused leave at the end of the year. Days over 30 can be paid in cash too.",
                "<b>When you leave the job.</b> Unused leave must be paid. If you resign or are removed, it is due within two working days."])),
            ("Who it covers", "<p>It covers workers in places with 10 or more workers. Most office, technical and skilled staff count. These people do not:</p>" + ui.bullets([
                "Those who are mainly managers or administrators.", "Supervisors paid more than ₹18,000 a month. The government can change this figure.",
                "Staff in Central or State Government offices. Their own leave rules apply."])
             + "<p>Not covered? Your contract, your company’s leave policy and your state’s shop law decide. Many states have their own rule for shops and offices, so ask the labour office.</p>"),
            ("Extra leave from your company", "<p>The law sets a floor. If your company gives more leave than one day for every 20 worked, its own policy may decide what happens to the extra days. The law we read does not settle this for most jobs. "
             "Ask HR which rule it uses for them.</p>"),
            ("Questions", ui.faq([
                ("Does this cover casual or sick leave?", "Section 32 is about yearly paid leave. We found nothing in it on casual or sick leave. Your policy or state law decides those."),
                ("Our leave year is April to March. Does it matter?", "The law counts January to December. Ask HR how it matches the two."),
                ("Is the cash taxed?", f"Leave cash you take while still working is taxed as salary. On leaving, part or all of it can be tax-free. See the {t('leave-encashment-calculator', 'leave encashment calculator')}."),
                ("What if HR says no?", "Ask for the rule or policy line in writing. If the law covers you, you can take it to the labour office. Keep your leave record and any refused requests."),
                ("Is anything I type sent?", "No. It stays in this browser until you press Start again."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
