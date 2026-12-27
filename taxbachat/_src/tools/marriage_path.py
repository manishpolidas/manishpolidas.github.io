"""Getting married: money, gifts, gold and papers, in order (round 91 E23, English only). Layout and script: tools/life_path.py,
static/t/life-path.js; hook static/t/marriage-path.js. Tests: tests/marriage_path.json.

No step assumes who the two people are, who pays, who changes a name, or what kind of ceremony it is.
The gift split uses TB.tax.L.giftFree and the Income-tax Act, 2025 (read in the Gazette text, 27 December 2026):
  section 92(2)(m)(i), p. 139: money "without consideration, the total of which exceeds ₹ 50000, the whole of such sum";
  section 92(3)(a) and (b), p. 139: not applied to money or property received "from any relative" or "on the occasion of marriage of
  the individual"; section 92(5)(g), p. 141: who a relative is.
The monthly saving is the marriage expense planner's own sum (static/t/plx-wed.js), with that page's default 6% and 7%.
NOT read, so the page says to ask: how and by when a marriage is registered (state rules), how soon an insurer or employer must be
told, and what a PF or bank office does with a nomination made before the marriage."""
from tools.life_path import path, step

VERIFIED = "2026-12-27"
SLUG = "marriage-path"
ACT = ("Income-tax Act, 2025 (Gazette of India, 21 August 2025): section 92(2)(m) and (3), gifts and the marriage exception (pp. 139-140); "
       "section 92(5)(g), who is a relative (p. 141)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")

STEPS = [
    step("budget", "Agree on a budget, and who pays for what", "Set the total first, then split it between venue, food, clothes and the rest.",
         ("marriage-expense-planner", "Plan the cost, and what to save"), q={"other": "$cost", "years": "$years"}, when={"ahead": True}, days=-180, gone="Soon, if it is not done"),
    step("cash", "Pay and receive big sums through the bank", "There are limits on large cash payments, even for a wedding.",
         ("cash-rules-checker", "Check a cash payment"), when={"ahead": True}, days=-60, gone="Soon, if it is not done"),
    step("bills", "Keep the bill for any gold you buy", "Ask for the weight and purity on it. Take a photo in case the ink fades.", when={"ahead": True, "gold": True}, days=-30, gone="Soon, if it is not done"),
    step("list", "Start a gift list", "Write who gave it, what it was and when. Each of you should keep your own.", days=-7, gone="Now, while you still remember"),
    step("reg", "Ask how to register the marriage", "Ask the local registrar which papers are needed and by when. Many offices will ask for the certificate later.", days=7),
    step("gold", "Write down the gold, piece by piece", "Note the weight, whose it is, and who gave it or where it was bought.",
         ("gold-at-home-checker", "What to record, and what the gram figures mean"), when={"gold": True}, days=14),
    step("gifts", "Check gifts that came at other times", "Gifts at your wedding are tax-free. Money from friends at other times may not be.",
         ("gift-tax-calculator", "Is a gift taxed?"), q={"inc": "$inc", "m_rel": "$gw", "m_oth": "$go"}, days=21),
    step("health", "Add each other to your health cover", "Ask HR or the insurer how to do it, and by when. Some allow only a short time.",
         ("health-insurance-cover-calculator", "How much cover you need"), days=14),
    step("names", "If a name changes, make every record match", "Start with PAN and Aadhaar, then the bank and PF.",
         ("name-mismatch-checker", "Compare the names on your papers"), when={"name": True}, days=30),
    step("nominee", "Look at your nominees again", "Check bank, PF, insurance and funds. Ask each office if an old nomination still counts after marriage.",
         ("nomination-planner", "Check all your nominees"), days=30),
    step("month", "Plan the month together", "Put both incomes and all the bills on one page.", ("household-budget-planner", "Plan the month"), days=45),
    step("couple", "See who should claim what, for less tax", "Each of you files your own return and can choose your own tax regime.",
         ("couple-tax-planner", "Plan tax for two"), q={"a_sal": "$inc", "b_sal": "$inc2"}, days=60),
    step("club", "Before one of you invests money the other gave", "The income from it can be taxed in the giver’s hands.",
         ("whose-income-is-it-clubbing-checker", "Whose income is it?"), days=60),
    step("life", "Check life cover, if someone depends on your pay", "You may each need a different amount, or none.", ("life-insurance-cover-calculator", "How much life cover"), days=75),
    step("file", "Write down where each other’s papers are", "One page that either of you can find in a hurry.", ("family-emergency-tax-file", "Make the page"), days=90),
    step("ret", "Show the taxed gifts in your {ty} return", "Add {taxed} as income from other sources.{retNote}",
         ("gift-tax-calculator", "The tax on it"), q={"inc": "$inc", "m_rel": "$gw", "m_oth": "$go"}, when={"ret": True}, val="retIso", law=True),
]
STEPS[-1]["plain"] = "Show any taxed gifts in your return"


def tools(ui):
    fs, fld, date, chk, t = ui.fs, ui.fld, ui.date, ui.chk, ui.tool
    form = (fs("Your wedding",
               date("wed", "Date of the wedding", "A guess is fine. This is enough to start")
               + fld("cost", "What it may cost, at today’s prices", "Only the part the two of you will pay. Leave blank if it is over", "6,00,000"))
            + fs("Gifts of money to you",
                 fld("gw", "At the wedding from anyone, and from relatives at any time", "Only what was given to you. Your partner can check theirs the same way", "0")
                 + fld("go", "At other times, from people who are not relatives", "Friends and cousins, added up for the tax year (April to March)", "0"))
            + fs("Your incomes",
                 fld("inc", "Your income a year", "Before tax. To fill in the tax pages for you", "9,00,000") + fld("inc2", "Your partner’s income a year", "Zero is fine", "6,00,000"))
            + fs("Tick what applies", chk("gold", "There will be gold or jewellery") + chk("name", "One of us may change a name")))
    p = path(
        ui, slug=SLUG, steps=STEPS, base="wed", hook="t/marriage-path.js", group="family", also=["money"], order=29, who=["salaried", "home"],
        ask="Enter the date of the wedding.",
        bands=[(-1, "Before the wedding"), (14, "In the first two weeks"), (45, "In the first six weeks"), (None, "After that")],
        now="When you have a quiet hour",
        sub="Take them one at a time. Most can wait until after the wedding.", share="Money steps for getting married, in order, and which gifts are tax-free.",
        name="Getting married: money, gifts and papers",
        title="Getting married? Gifts, gold and tax, step by step",
        blurb="Getting married? One dated list for the two of you: budget, gift list, gold records, names, nominees and tax, and which gifts are tax-free.",
        desc="Getting married? One dated list for the two of you: budget, gift list, gold records, names, nominees and tax, and which gifts are tax-free.",
        keywords=["getting married what to do money", "marriage financial checklist", "wedding gift tax", "gold received in marriage", "name change after marriage pan", "nominee after marriage",
                  "tax after marriage", "newly married couple finance", "shaadi ke baad kya kare", "cash gift in marriage taxable"],
        h1="Getting married? Money, gifts and papers, in order",
        lede="Congratulations! Enter the date and tick what applies. You will get one short list, in order, and see which gifts of money are tax-free. It works for any couple and any kind of wedding.",
        form=form,
        example={"wed": "2027-02-14", "cost": "600000", "gw": "300000", "go": "60000", "inc": "900000", "inc2": "600000", "gold": "true"},
        out_title="Your list, in order",
        assume="The gift split is for money given to one person in one tax year. The saving is worked out by the marriage expense planner: prices rise 6% a year and savings grow 7% a year, before tax. Both are guesses.",
        small="Information, not advice. Offices set their own papers and time limits, so ask each one.",
        next=[("couple-tax-split-optimiser", "Sharing a home loan or rent? Split it for less tax", "en"),
              ("goal-savings-calculator", "Saving for something else? What to put aside", "en")],
        sections=[
            ("A worked example", "<p>Asha is getting married on 14 February 2027. She expects ₹3,00,000 of gifts at the wedding. Earlier in the same tax year, friends gave her ₹60,000 for her birthday.</p>" + ui.bullets([
                "The ₹3,00,000 is <b>tax-free</b>. It does not matter who gave it.",
                "The ₹60,000 came from friends at another time. It is more than ₹50,000, so <b>all ₹60,000</b> is taxed, not just the ₹10,000 above.",
                "Had friends given ₹50,000 or less, none of it would be taxed."])),
            ("Gifts: what is tax-free", ui.bullets([
                "<b>At your own wedding:</b> tax-free from anyone, whatever the amount.",
                "<b>From a relative:</b> tax-free at any time. That covers a husband or wife, brothers and sisters, parents, grandparents, uncles and aunts, and close in-laws. Cousins are not on the list.",
                "<b>To your parents:</b> the wedding exception is for the person getting married. A friend’s gift to a parent is tested on its own.",
                f"<b>Jewellery, shares or a home</b> have their own tests. {t('gift-year-meter', 'Add up gifts of every kind')}."])),
            ("Questions", ui.faq([
                ("Are engagement gifts tax-free too?", "The law says “on the occasion of marriage” and does not list the events. A gift close to the wedding is easier to explain than one months away. If the sum is large, ask a chartered accountant."),
                ("Do we have to change a name?", "This page does not assume you will. If neither of you changes a name, leave the box unticked. What matters is that your own records match each other."),
                ("How soon must we register the marriage?", "It can depend on your state and on the law you marry under. We have not confirmed those rules here. Ask the local registrar in the first week."),
                ("Do we file one return together?", "No. Each of you files your own, and each can choose the old or new regime."),
                ("Is anything I enter sent or saved?", "Nothing is sent. No names are asked for. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED)
    p["scripts"] = ["t/plx-common.js", "t/plx-wed.js"] + p["scripts"]   # the planner's sum, then the hook that uses it
    return [p]
