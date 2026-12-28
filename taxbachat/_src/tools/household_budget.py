"""Household budget planner: money in, needs, wants and saving for a month, what is left or short, the visitor's own
split, a check on fixed costs, and a plan to print. Script: static/t/household-budget.js. See _src/TOOLS.md.

Privacy: every field is marked data-noshare, so "Copy link" and the WhatsApp message carry no figures. tools.js keeps
the budget in this browser (tb-t-household-budget-planner) and the Clear button on the page removes it.
The 50/30/20 split and the 60% mark are starting examples, labelled so, that the visitor changes; they are not rules.

Checked in the Income-tax Act, 2025 (Gazette 2025/265620.pdf): section 123, page 159, a deduction for the sums in
Schedule XV "paid or deposited in the tax year" (named on the page only to point to the deduction pages).
"""

VERIFIED = "2026-12-27"
SLUG = "household-budget-planner"
ACT = "https://egazette.gov.in/WriteReadData/2025/265620.pdf"


def tools(ui):
    fs, t = ui.fs, ui.tool

    def fld(*a, **k):
        return ui.fld(*a, **k).replace('<input type="text"', '<input type="text" data-noshare', 1)

    form = (
        fs("Money that comes in, a month",
           fld("b_inc", "Your take-home pay", "What reaches your bank account. No income right now? Enter 0", "50,000")
           + fld("b_inc2", "Other earners’ take-home pay", "Everyone who shares the home’s costs", "0")
           + fld("b_inc3", "Other money each month", "Rent, pension, tuition or side work", "0"))
        + fs("Needs: what the home must pay",
             fld("b_rent", "Rent or home loan EMI", "", "15,000")
             + fld("b_emi", "Other EMIs", "Phone, bike, car, personal loan, card EMI", "0")
             + fld("b_fees", "School and tuition fees", "Quarterly fee? Divide it by 3", "0")
             + fld("b_ins", "Insurance", "If you pay monthly. Otherwise use the once-a-year box", "0")
             + fld("b_food", "Food and groceries", "", "9,000")
             + fld("b_util", "Electricity, water, gas and phone", "", "3,000")
             + fld("b_trav", "Travel and fuel", "", "2,000")
             + fld("b_med", "Medicines and doctor", "", "0")
             + fld("b_fam", "Money sent to family", "", "0")
             + fld("b_need", "Other needs", "House help, repairs and so on", "0")
             + fld("b_year", "Once-a-year bills, total for the year", "Insurance premium, festival costs, admission fee. We divide it by 12", "0"),
             "A rough guess is fine. Your last bank or UPI statement helps.")
        + fs("Wants: nice to have",
             fld("b_eat", "Eating out and ordering in", "", "3,000")
             + fld("b_shop", "Shopping", "Clothes, gadgets, home things", "2,000")
             + fld("b_fun", "Outings, films and subscriptions", "", "1,000")
             + fld("b_want", "Other wants", "", "0"))
        + fs("Saving",
             fld("b_sip", "SIP, RD, PPF and other saving", "Leave out PF already cut from your pay", "0")
             + fld("b_ef", "Emergency money", "What you put aside for a bad month", "0"))
        + ui.opt("Your own split and fixed-cost mark",
                 fld("b_pn", "Needs, % of income", "Example: 50", "50", dec=True, val="50")
                 + fld("b_pw", "Wants, % of income", "Example: 30", "30", dec=True, val="30")
                 + fld("b_ps", "Saving, % of income", "Example: 20. The three should add up to 100", "20", dec=True, val="20")
                 + fld("b_mark", "Tell me if fixed costs pass this % of income", "Example: 60. Rent, EMIs, fees, insurance and yearly bills", "60", dec=True, val="60"),
                 "Examples you can change")
        + '<div class="hb-clear"><p class="small">Your budget is saved in this browser only, so it is here when you come back. '
          'It never goes into a link.</p><button class="btn ghost small" type="button" id="hb-clear">Clear my saved budget</button>'
          '<p class="small" id="hb-msg" role="status"></p></div>'
    )
    example = ui.table(["Item", "A month", "Share of income"], [
        ["Take-home pay", "₹50,000", ""],
        ["Needs: rent ₹15,000, bike EMI ₹4,000, food ₹9,000, bills ₹3,000, travel ₹2,000", "₹33,000", "66%"],
        ["Wants: eating out ₹4,000, shopping ₹3,000, outings ₹2,000", "₹9,000", "18%"],
        ["Saving: SIP ₹3,000", "₹3,000", "6%"],
        ["Left over", "₹5,000", "10%"]])
    return [dict(
        slug=SLUG, group="money", also=["family"], order=33,
        name="Household budget planner",
        blurb="Where your pay goes in a month: needs, wants and saving, what is left or short, and a plan to print.",
        desc="Free household budget planner: enter your pay and monthly costs to see needs, wants and saving, what is left "
             "or short, and a plan you can print.",
        keywords=["budget", "monthly budget", "household budget", "family budget", "home budget", "50 30 20", "needs and wants", "expense planner",
                  "salary khatam", "ghar ka budget", "kharcha", "where does my salary go"],
        h1="Household budget planner",
        lede="Salary finished before the month is? Enter what comes in and what goes out. You see what is left or short, how it "
             "splits between needs, wants and saving, and a plan for the month you can print.",
        form=form, script="t/household-budget.js",
        css=".hb-clear{margin:18px 0 0}.hb-clear p{margin:0 0 8px}.hb-clear #hb-msg{margin:8px 0 0}"
            ".hb-t td:nth-child(2),.hb-t th:nth-child(2){text-align:end}.hb-t th:last-child{min-width:90px}",
        example={"b_inc": "50000", "b_rent": "15000", "b_emi": "4000", "b_food": "9000", "b_util": "3000", "b_trav": "2000",
                 "b_eat": "4000", "b_shop": "3000", "b_fun": "2000", "b_sip": "3000"},
        empty="Enter the money that comes home in a month and what you spend.",
        out_title="Your month",
        small="Information, not advice. The figures are yours; nothing is uploaded.",
        next=[("first-job-path", "Your first job? What to do, month by month", "en"),  # round-90
              ("job-loss-path", "Lost your job? How long your money will last", "en"),  # round-90
              ("emergency-fund-calculator", "How big an emergency fund you need"),
              ("goal-savings-calculator", "What to save each month for a goal"),
              ("emi-calculator", "Check an EMI before you take it"),
              ("domestic-help-salary-planner", "Pay a maid or cook? Plan the pay and the year", "en"),  # round-114
              ("failed-transaction-compensation-calculator", "Payment failed but money cut? What is due to you", "en"),  # round-85 failed-transaction-compensation-calculator
              ("overtime-and-per-day-salary-calculator", "Work out overtime or a pay cut for leave", "en"),
              ("electricity-bill-calculator", "Find what is raising your electricity bill", "en"),  # round-86 electricity-bill-calculator
              ("rooftop-solar-payback-calculator", "Would rooftop solar pay for itself?", "en")],  # round-86 rooftop-solar-payback-calculator
        assume="Every month is taken to be the same. Once-a-year bills are spread over 12 months.",
        sections=[
            ("How it works", ui.steps([
                ("Money in", "Add the take-home pay of everyone who shares the costs, and any other regular money."),
                ("Needs, wants, saving", "Needs are what the home must pay. Wants are what you could pause for a month. You decide "
                 "which is which: a phone bill is a need for most people, a second streaming plan may not be."),
                ("Left or short", "Money in, less needs, wants and saving. If it is short, you see by how much."),
                ("Your own split", "The table compares your month with shares you set. We start with 50% needs, 30% wants and 20% "
                 "saving, an often-quoted example. In a costly city, or on a smaller pay, needs can take much more. Change it to suit your home."),
            ])),
            ("A worked example", "<p>Asha brings home ₹50,000 a month.</p>" + example
             + "<p>She has ₹5,000 left over. Her fixed costs, rent and the bike EMI, are ₹19,000, or 38% of her pay. Counting the ₹5,000 "
               "left over, ₹8,000 a month could be saved, which is 16%.</p>"),
            ("Why fixed costs matter", ui.bullets([
                "Rent, EMIs, fees and insurance come every month, whatever else happens. The bigger their share, the less room for a surprise.",
                "Set the share at which you want to be told. We start at 60% as an example, not a rule.",
                "Thinking of a new EMI? Add it under Other EMIs and see what is left.",
            ])),
            ("Your budget stays with you", ui.bullets([
                "What you type is saved in this browser, on this device, so you can come back to it.",
                "<b>Clear my saved budget</b>, under the form, empties the form and deletes that copy.",
                "“Copy link” gives a link to the empty planner. “Copy result” does include your figures, so paste it only where you want them seen.",
                "On a shared phone or computer, clear it when you finish.",
            ])),
            ("Questions", ui.faq([
                ("Should I use my salary before or after tax?", "After. Use what reaches your bank account, once tax and PF are cut. "
                 f"The {t('in-hand-salary-calculator', 'in-hand salary calculator')} works it out from your CTC."),
                ("My income changes every month. What do I enter?", "Try your lowest usual month first. If the plan works then, it works in better months too."),
                ("Does saving reduce my tax?", "Some saving can, such as PPF, if you use the old tax regime (section 123 of the Income-tax Act, 2025, "
                 f"old section 80C). See {ui.brk('ppf')}."),
                ("Do I have to follow 50/30/20?", "No. It is an example to start from. Use shares that fit your home."),
            ])),
        ],
        sources=[("Income-tax Act, 2025 (Gazette): section 123, page 159, deduction for certain savings. The budget itself follows no "
                  "official rule: every figure is yours", ACT)],
        verified=VERIFIED, who=["salaried", "parent"],
    )]
