"""How much gold can I bring to India from abroad? (round 93 F7, English only.) The duty-free jewellery weight, what to declare, and a duty
estimate at a rate the visitor types. Script: static/t/gold-abroad.js. Tests: tests/gold_abroad.json. Inputs are data-nosave.

Read on 27 December 2026 (quotes in VERIFY.md): Baggage Rules, 2026, No. 14/2026-Customs (N.T.), 1 February 2026, in force 2 February 2026
(www.indiabudget.gov.in/doc/cen/cus1426.pdf): rule 2(f) jewellery, 5 general allowance, 6 jewellery, Annexure-I item 5; the declaration
regulations, No. 15/2026-Customs (N.T.) (cus1526.pdf), with form CBD-I; PIB release 2222384, 2 February 2026; PIB release 2344935,
2 December 2026, on seizures. NOT read (blocked): the duty notifications, so no duty rate is on the page; how customs applies the general
allowance to ornaments; the conditions of the lower rate for an "eligible passenger" (No. 45/2025-Customs, S. No. 194)."""
import re

VERIFIED = "2026-12-27"
SLUG = "gold-from-abroad-duty-checker"
RULE = dict(f=40, o=20, gen=75000, tour=25000)   # grams (rule 6); rupees (rule 5)
RULES = ("Baggage Rules, 2026 (No. 14/2026-Customs (N.T.), 1 February 2026): rules 2, 5 and 6, and Annexure-I", "https://www.indiabudget.gov.in/doc/cen/cus1426.pdf")
REGS = ("Customs Baggage (Declaration and Processing) Regulations, 2026 (No. 15/2026-Customs (N.T.)), with the arrival form", "https://www.indiabudget.gov.in/doc/cen/cus1526.pdf")
PIB = ("PIB, 2 February 2026: Baggage Rules, 2026 notified", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2222384")
SEIZE = ("PIB, 2 December 2026: gold seizures by Customs on the rise", "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2344935")


def tools(ui):
    fs, t, R = ui.fs, ui.tool, RULE
    gen, tour = f"₹{R['gen']:,}", f"₹{R['tour']:,}"

    def num(*a):   # grams and per cent, so no rupee readout
        return ui.fld(*a, dec=True).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("About you",
           ui.sel("per", "Who are you?", [("res", "I live in India, or am coming home, on an Indian passport"), ("toi", "Tourist of Indian origin"), ("fv", "Foreigner on a visa that is not a tourist visa"), ("ft", "Foreign tourist")], pick="res")
           + ui.seg("stay", "Have you lived abroad for more than one year?", [("n", "No"), ("y", "Yes")], "Exactly one year is not enough")
           + ui.seg("fem", "Are you a female passenger?", [("f", "Yes"), ("o", "No")], "The rule gives a different weight")
           + ui.seg("via", "How will you arrive?", [("a", "By air or sea"), ("l", "By land")]))
        + fs("What you are bringing",
             num("jew", "Jewellery, in grams", "Gold, silver and platinum together, with or without stones", "60")
             + num("bar", "Gold coins and bars, in grams", "Biscuits and bullion too", "0")
             + ui.fld("oth", "Other new things, worth in rupees", "Phones, watches, gifts. Not your used clothes, or one laptop", "0")
             + ui.chk("spec", "A TV, a drone, a satellite phone or a gun", "Or more than 2 litres of alcohol, or 100 cigarettes"))
        + ui.opt("Estimate the duty",
                 ui.fld("price", "Value of one gram, in rupees", "Your bill is a guide. Customs uses its own value", "10,000")
                 + num("rate", "Total duty rate today, in per cent", "Ask customs, or see its website. It changes often", "10"), "Optional"))
    form = re.sub(r"(<input(?![^>]*data-nosave))", r"\1 data-nosave", form)
    limits = ui.table(["What you bring", "Free of duty", "Who gets it"], [
        ["Jewellery, female passenger", f"{R['f']} grams", "Lived abroad for more than one year; Indian resident or tourist of Indian origin"],
        ["Jewellery, any other passenger", f"{R['o']} grams", "The same"],
        ["Gold coins, bars and biscuits", "None", "Nobody"],
        ["Other new things", f"{gen} in value", f"Most people arriving by air or sea. Foreign tourists: {tour}"],
        ["Anything new, arriving by land", "None", "Everyone"]])
    return [dict(
        slug=SLUG, group="nri", also=["money"], order=48, who=["nri", "salaried"],
        name="Gold from abroad: duty checker",
        title="How much gold can I bring from Dubai? Duty-free limit",
        blurb="Bringing gold home from abroad? See how many grams of jewellery are free of duty, what to declare, and an estimate of the duty.",
        desc="How much gold can you bring to India from Dubai or elsewhere? See the grams of jewellery free of duty, what to declare at customs, and an estimate of duty.",
        keywords=["how much gold can i bring from dubai", "gold limit from abroad", "gold duty free limit india", "customs duty on gold jewellery", "40 grams gold female", "20 grams gold male",
                  "gold bar from dubai to india", "baggage rules 2026", "red channel gold", "nri gold limit", "dubai se kitna gold la sakte hai"],
        h1="How much gold can I bring to India from abroad?",
        lede=f"If you lived abroad for more than one year: {R['f']} grams of jewellery for a female passenger, {R['o']} grams for anyone else, free of duty. "
             "Coins and bars are never free. You may bring more, but you must declare it.",
        form=form, script="t/gold-abroad.js", data=R,
        example={"per": "res", "stay": "y", "fem": "f", "via": "a", "jew": "60", "bar": "10", "oth": "60000", "price": "10000", "rate": "10"},
        empty="Enter the jewellery, coins or bars you are bringing, in grams.",
        out_title="Your gold at customs",
        assume="For one passenger with their own things. Airline crew, and the extra allowance for moving home for good, are not covered.",
        small="Information, not advice. The customs officer decides what is free and what the duty is. If you are over a limit, or not sure, use the red channel.",
        next=[("gold-at-home-checker", "Gold at home: which papers to keep", "en"), ("travel-cash-limit-checker", "Carrying cash too? Check the limits", "en")],
        sections=[
            ("What is free of duty", limits),
            ("A worked example", "<p>Fatima lived in Dubai for three years. She flies home with 60 grams of jewellery and a 10 gram coin. She also has a new phone worth ₹60,000.</p>" + ui.bullets([
                f"Jewellery: {R['f']} grams are free. The other 60 − {R['f']} = 20 grams are not.",
                "Coin: none of the 10 grams is free.",
                f"Phone: ₹60,000 is within {gen}.",
                "She declares 20 + 10 = <b>30 grams</b> at the red channel.",
                "Say customs values gold at ₹10,000 a gram and the rate is 10%. Both are made up for this example. Duty: 30 × ₹10,000 × 10% = <b>₹30,000</b>."])),
            ("How to declare", ui.steps([
                ("Before you fly", "Keep the bill for every piece. You can send the customs form online up to three days before you land."),
                ("When you land", "Walk to the red channel. Say “yes” to the questions on jewellery and gold bullion, and give the full weight."),
                ("Pay and keep the receipt", "The officer works out the value and duty. Keep the receipt with the bill: it shows how the gold came to India."),
                ("Going abroad with your own jewellery?", "Declare it before you leave, and ask for an export certificate. It helps you bring the same pieces back free of duty. It lasts until your first return, or six months, whichever is earlier."),
                ("Never hide it, or carry for others", "Customs says it seized over 24 kg of gold and arrested 23 people in Kerala in October and November 2026. Only carry what is yours."),
            ])),
            ("Questions", ui.faq([
                ("I was abroad for less than a year. Is any jewellery free?", f"Not by weight. The general allowance of {gen} leaves out gold “other than ornaments”, so ornaments may count in it. We could not confirm how customs applies this, so declare the jewellery and ask."),
                ("What about the jewellery I wear every day?", "Used things you need for daily life are free. The rule gives no weight for this. If a piece is heavy, new or costly, declare it."),
                ("Can my family add up its limits?", f"Each passenger’s {gen} allowance is separate and cannot be pooled. The jewellery rule speaks of what each passenger brings. Check each person’s own things here."),
                ("What is the duty rate today?", "We do not show one. It changes often, and we could not open the official notice. A lower rate exists for some passengers who have been abroad, with conditions we could not read. Ask customs which rate is yours."),
                ("Does a short visit to India break the one year?", "The rule does not say. Ask customs if you came home in between."),
                ("Is there a most I can bring?", "The Baggage Rules give no top weight for jewellery. The lower duty rate may have one. Ask customs before you buy a lot."),
                ("Can I leave the gold with customs?", "An officer can hold it for you to collect when you next leave India. Charges may apply, and there is a time limit of six months, which can be extended."),
                ("Will I pay income tax when I sell it?", f"Maybe, on the profit. {t('gold-tax-calculator', 'See the tax on selling gold')}. Keep the bill and the duty receipt."),
                ("Is anything I enter sent or saved?", "No. The sum is done on your device, and this page does not store it."),
            ])),
        ],
        sources=[RULES, REGS, PIB, SEIZE], verified=VERIFIED)]
