"""Rent split and shared expenses (round 84, D23): each flatmate's fair share and who pays whom.

Plain arithmetic; the one tax line (rent allowance) points to the HRA calculator. Names are data-nosave and
data-noshare, and results use "Person N": static/t/label-swap.js puts names on the page only. Script:
static/t/rent-split.js. Tests: tests/rent_split.json. English only.
"""

VERIFIED = "2026-12-27"
ACT = ("Income-tax Act, 2025: Schedule III, serial 11, allowance for rent the employee actually pays (Gazette page 506)",
       "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fld, seg, fs = ui.fld, ui.seg, ui.fs
    name = fld("nm_{i}", "Name (optional)", "Shown on this page only", "", kind="text").replace("<input ", "<input data-nosave ", 1)
    person = (
        name
        + fld("size_{i}", "Room size, sq ft", "Length × width in feet. For a shared room, enter each person's part", "150", dec=True)
        + fld("days_{i}", "Days stayed", "Blank means the whole period", "30", dec=True)
        + fld("paid_{i}", "Paid so far", "All the rent and bills this person has paid", "0"))
    form = (
        fs("The month",
           fld("rent", "Rent", "For the whole flat", "30,000")
           + seg("how", "Split the rent by", [("size", "Room size"), ("both", "Room size and days"), ("eq", "Equal parts")],
                 "Choose days too if someone moved in or out part-way")
           + fld("use", "Bills to split by days stayed", "Such as electricity, water, gas, cook, groceries", "3,000")
           + fld("fix", "Bills to split equally", "Such as Wi-Fi and maintenance", "1,500")
           + ui.opt("Shared rooms and the length of the period",
                    fld("common", "Part of the rent for shared rooms, %", "The hall and kitchen, split without looking at room size. Blank means none", "", dec=True)
                    + fld("mdays", "Days in the period", "Blank means 30", "30", dec=True)))
        + ui.rep("pp", "The people", person, label="Person", add="Add a person", least=2, most=12,
                 note="One row each. Names stay on this page: they are never saved or put in a link, so they go when you close it."))
    return [dict(
        slug="rent-split-and-shared-expense-calculator", group="money", order=17, who=["tenant"],
        name="Rent split and shared expense calculator",
        title="Rent split and shared expense calculator",
        blurb="Split rent and bills with flatmates by room size and days stayed, then see who pays whom to settle up.",
        desc="Split rent and bills with flatmates fairly: by room size, days stayed or equally. Enter who paid what and see "
             "who pays whom to settle up. Names stay on your page.",
        keywords=["split rent", "flatmates", "roommates", "shared expenses", "split bills", "settle up", "who owes whom",
                  "room size", "pg", "bachelor flat"],
        h1="Rent split and shared expense calculator",
        lede="Bigger room, fewer days, someone else paid the electricity? Enter the rent, the bills and a row for each person. See "
             "each fair share and who pays whom.",
        form=form, script="t/rent-split.js", scripts=("t/label-swap.js",), rbar=True,
        example={"rent": "30000", "use": "3000", "fix": "1500", "size_1": "150", "days_1": "30", "paid_1": "30000",
                 "size_2": "100", "days_2": "20", "paid_2": "4500", "size_3": "50", "days_3": "10", "paid_3": "0"},
        empty="Enter the rent and a row for each person to see who pays whom.",
        out_title="Who pays whom",
        next=[("hra-calculator", "Get HRA? Work out the tax-free part"),
              ("rent-receipt-generator", "Make rent receipts for your share"),
              ("flat-area-price-comparer", "Buying instead? Compare flats by carpet area"),
              ("rent-vs-buy-calculator", "Rent or buy?"),
              ("electricity-bill-calculator", "Whose AC is it? Cost of each appliance", "en"),  # round-86 electricity-bill-calculator
              ("rent-agreement-draft-maker", "No written agreement yet? Make a draft", "en")],  # round-86 rent-agreement-draft-maker
        assume="It treats room size and days stayed as the only things that matter, unless you choose equal parts.",
        small="A fair starting point, not a rule: your rent agreement and what you agreed together come first.",
        sections=[
            ("A worked example", "<p>Three people share a flat for a 30-day month. The figures are made up.</p>" + ui.steps([
                ("Rent by room size", "Rent is ₹30,000. The rooms are 150, 100 and 50 sq ft, 300 in all. The shares are ₹15,000, "
                 "₹10,000 and ₹5,000."),
                ("Bills by days", "Electricity and the cook come to ₹3,000. They stayed 30, 20 and 10 days, 60 in all: ₹1,500, "
                 "₹1,000 and ₹500."),
                ("Bills split equally", "Wi-Fi and maintenance are ₹1,500: ₹500 each. The full shares are ₹17,000, ₹11,500 and ₹6,000."),
                ("Settle up", "The first person paid the ₹30,000 rent and the second paid the ₹4,500 of bills. So the second pays "
                 "the first ₹7,000, and the third pays the first ₹6,000."),
            ])),
            ("Choosing a fair split", ui.bullets([
                "<b>Room size</b> suits rooms that differ mainly in size. For a better room of the same size (its own bathroom, a "
                "balcony), agree on a slightly larger size for it.",
                "<b>Room size and days</b> suits a month when someone moved in or out. A room kept but not slept in is still "
                "taken, so many flats charge full rent for holidays: then use room size alone.",
                "<b>Equal parts</b> is simplest when the rooms are alike.",
                "<b>Shared rooms.</b> Everyone uses the hall and kitchen. You can set part of the rent aside for them, so a "
                "small room is not too cheap.",
                "<b>Two people in one room.</b> Give each a row and half the room's size.",
            ])),
            ("Questions", ui.faq([
                ("How do I add groceries one person bought?", "Add the amount to the bills, by days or equally, and to what that person has "
                 "paid. Their balance then goes up by it, less their own share."),
                ("What if the rent is not paid yet?", "Leave it out of what people have paid. The result shows how much each person "
                 "still has to pay towards it."),
                ("Do I need to enter names?", "No. Without them the result says Person 1, Person 2 and so on. If you do, they show on this "
                 "page and when you print it, and nowhere else."),
                ("Does this matter for my HRA?", "The tax-free part of HRA depends on the rent you actually pay, so keep proof of your own "
                 "share. The " + ui.tool("hra-calculator", "HRA calculator") + " has the rest."),
            ])),
        ],
        sources=[ACT], verified=VERIFIED,
    )]
