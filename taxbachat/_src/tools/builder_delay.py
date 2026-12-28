"""Builder delay interest: the interest for a late flat, against taking the money back (round 86 D20, English only).
Script: static/t/builder-delay.js. Tests: tests/builder_delay.json.

Read on India Code (indiacode.gov.in) on 27 December 2026, Real Estate (Regulation and Development) Act, 2016:
  18(1): "he shall be liable on demand to the allottees, in case the allottee wishes to withdraw from the project, without prejudice to any other
    remedy available, to return the amount received by him ... with interest at such rate as may be prescribed in this behalf including compensation".
    Proviso: "where an allottee does not intend to withdraw from the project, he shall be paid, by the promoter, interest for every month of delay,
    till the handing over of the possession, at such rate as may be prescribed".
  2(za): refund interest runs "from the date the promoter received the amount or any part thereof till the date the amount or part thereof and
    interest thereon is refunded"; the buyer's own late-payment rate "shall be equal". 31: complaint, form and fee as prescribed. 71: compensation.
  State rules, as first made (later changes not checked): Rajasthan 17, Tamil Nadu 18, Himachal Pradesh 15, Delhi 15: the State Bank of India highest
    marginal cost of lending rate plus two per cent; Himachal Pradesh leaves out the two per cent for a buyer who stays. Rajasthan 18: 45 days to refund.
Not in the Act, so assumed on the page: simple interest, days / 365, and that the interest of a buyer who stays runs on all the money paid.
No rate is shipped: the visitor enters it."""

SLUG = "builder-delay-interest-calculator"
VERIFIED = "2026-12-27"

DATA = dict(year=365, maxRate=36)   # days in a year for simple interest; an input check, not law

S18 = ("Real Estate (Regulation and Development) Act, 2016 (India Code): section 18, return of amount and compensation", "https://indiacode.gov.in/handle/123456789/545141")
S2 = ("The same Act: section 2(za), from when interest runs", "https://indiacode.gov.in/handle/123456789/545123")
S31 = ("The same Act: section 31, who can complain", "https://indiacode.gov.in/handle/123456789/545155")
HP = ("Himachal Pradesh Real Estate Rules, 2017 (India Code): an example of a state’s rate", "https://indiacode.gov.in/handle/123456789/556989")
TN = ("Tamil Nadu Real Estate Rules, 2017 (India Code): another state’s rate", "https://indiacode.gov.in/handle/123456789/597404")

CSS = ".bd-m{width:100%;font:inherit;min-height:16em}"


def tools(ui):
    fs, fld, seg, date = ui.fs, ui.fld, ui.seg, ui.date
    form = (
        fs("The flat",
           date("due", "Possession date in your agreement", "Add any extra months the agreement allows the builder")
           + date("got", "Date you were given possession", "Leave blank if not yet")
           + seg("want", "What do you want?", [("stay", "Keep the flat"), ("quit", "Get my money back")])
           + fld("rate", "Interest rate in your state’s rules, % a year", "Look in your state’s real estate rules, or ask its RERA office", "", dec=True))
        + ui.rep("pay", "What you paid the builder",
                 fld("amt_{i}", "Amount", "Count money your bank paid the builder too", "")
                 + date("on_{i}", "Date the builder got it"),
                 label="Payment", add="Add a payment", least=1, most=40)
        + ui.opt("More details",
                 date("upto", "Work it out up to", "Blank: today. Or the day you now expect the flat")
                 + fld("rate2", "Rate for a buyer who keeps the flat, % a year", "Only if your state sets a different one", "", dec=True)
                 + fld("had", "Delay money the builder has already paid you", "Or adjusted in your dues", "")))
    return [dict(
        slug=SLUG, group="money", order=51, who=["home"],
        name="Builder delay interest calculator",
        title="Builder delay interest calculator (RERA)",
        blurb="Flat not handed over on time? See the interest due for the delay, or the refund with interest if you want out.",
        desc="Builder late with your flat? Enter what you paid, the promised date and your state’s rate to see the interest so far, each month’s "
             "interest, and the refund.",
        keywords=["builder delay", "delay in possession", "rera interest", "rera section 18", "rera refund", "late possession compensation", "flat possession delay",
                  "builder ne flat nahi diya", "delayed possession charges", "home delay interest"],
        h1="Builder is late with your flat: how much interest?",
        lede="The real estate law (RERA) gives you a choice when the flat is late. Keep it and get interest for every month of delay, or leave and get "
             "your money back with interest. Enter your dates to see both.",
        form=form, script="t/builder-delay.js", scripts=("t/eq-common.js",), data=DATA, css=CSS,
        example={"due": "2025-06-30", "want": "stay", "rate": "10", "amt_1": "3000000", "on_1": "2023-07-01", "upto": "2026-06-30"},
        empty="Enter the possession date, your state’s rate and what you paid.",
        out_title="What the delay is worth",
        next=[("consumer-complaint-route", "Consumer complaint: where to go, and the fee", "en"),  # round-111
              ("home-loan-2-lakh-eligibility", "Home not ready? The home loan interest you can claim", "en"),
              ("property-buyer-checklist", "The tax side of buying a home", "en"),
              ("rent-agreement-draft-maker", "Renting while you wait? Draft a rent agreement", "en")],
        assume="Simple interest for the exact days, on a year of 365 days. If you keep the flat, interest runs on all you have paid, from the day after the promised "
               "date, or from the day of a later payment. The Act does not spell these out, so an order may use another way.",
        small="Information, not advice. Not connected with any RERA office. The officer who hears your case decides the amount.",
        sections=[
            ("Your two choices", ui.table(["", "Keep the flat", "Take your money back"], [
                ["What you get", "Interest for every month of delay", "All the builder received from you, with interest"],
                ["Interest starts", "When the promised date passes", "The day the builder got each payment"],
                ["Interest stops", "When you are given possession", "When the money is returned"],
            ]) + "<p>This is section 18 of the Real Estate (Regulation and Development) Act, 2016. You choose, not the builder.</p>"),
            ("A worked example", "<p>Ravi paid ₹30 lakh on 1 July 2023. The flat was promised by 30 June 2025. On 30 June 2026 it is still not ready. "
             "Say his state’s rate is 10%.</p>" + ui.table(["", "Days", "Interest"], [
                 ["Keeps the flat", "365", "<b>₹3,00,000</b>, and about ₹25,000 more each month"],
                 ["Takes the money back", "1,095", "<b>₹9,00,000</b>, so ₹39,00,000 in all"]])),
            ("Finding your state’s rate", "<p>Each state sets its own rate. In the first rules of Delhi, Rajasthan, Tamil Nadu and Himachal Pradesh it was the State Bank of "
             "India’s highest marginal cost of lending rate (MCLR) plus 2%. Himachal Pradesh gave a buyer who keeps the flat the MCLR without the 2%. "
             "Rules change, and so does the bank’s rate, so check yours on your state’s RERA site.</p>"),
            ("Before you complain", ui.bullets([
                "<b>Read the agreement.</b> Find the possession date and any extra time the builder has. The authority may also have given the project more time.",
                "<b>Collect proof.</b> The agreement, every receipt, bank and loan statements, and the builder’s messages about the delay.",
                "<b>Write to the builder first.</b> The Act makes a refund due “on demand”, so ask in writing and keep a copy.",
                "<b>Then complain to your state’s RERA office.</b> Section 31 lets a buyer or a buyers’ group do this. The form and the fee are set by the state.",
            ])),
            ("Questions", ui.faq([
                ("Can I ask for more than interest?", "If you leave, section 18 also speaks of compensation. An officer decides it case by case, so it is not in the figure here."),
                ("I was late with my own payments.", "You owe interest for that too, at the same rate the builder pays you. It is not taken off here."),
                ("Does GST or stamp duty count?", "The Act says “the amount received” by the builder. We have not checked how authorities treat taxes. Work it out with and without them, and ask."),
                ("I took a home loan. Who gets the refund?", "The bank may have first claim on it. Ask your bank before you choose to leave."),
                ("I already have the keys.", "Enter that date. The interest stops there. Leaving the project after taking the flat is a harder question, so see a lawyer."),
                ("Is this interest taxed?", "It may be. We have not worked that out here. Ask a chartered accountant when the money comes."),
            ])),
        ],
        sources=[S18, S2, S31, HP, TN], verified=VERIFIED,
    )]
