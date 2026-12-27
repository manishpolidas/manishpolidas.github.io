"""Gift year meter (round 77, English only): a dated log of gifts received, with the Rs 50,000 test run separately for money,
for other property received free and for other property bought below value, and for each house or plot on its own.
gift-tax-calculator takes yearly totals already sorted by the user; this page sorts each receipt and shows the room left.
Script: static/t/gift-meter.js. Tests: tests/gift_meter.json.

Read on 27 December 2026 in the Gazette text of the Income-tax Act, 2025 (egazette 265620):
  - section 92(2)(m) (page 139): "(i) any sum of money without consideration, the total of which exceeds Rs 50000, the whole of
    such sum"; "(ii) any immovable property", stamp duty value, "the higher of ... Rs 50000; or 10% of the consideration";
    "(iii) any property, other than immovable property", "the aggregate fair market value".
  - section 92(3) (pages 139 to 140): relative, "on the occasion of marriage of the individual", will or inheritance,
    "in contemplation of death", local authority, registered non-profit organisation, 92(3)(i) prescribed persons (rule 58).
  - section 92(5)(f) (pages 140 to 141): the list of "property"; 92(5)(g) (page 141): "relative".
Finance Act, 2026: no amendment of section 92 found by text search.
Our readings, hedged on the page: each house or plot tested singly; shortfalls on other property added up."""

VERIFIED = "2026-12-27"
SLUG = "gift-year-meter"
ACT = ("Income-tax Act, 2025: section 92(2)(m), gifts (Gazette page 139); section 92(3), what is exempt (pages 139 to 140); "
       "section 92(5), “property” and “relative” (pages 140 to 141)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")


def tools(ui):
    fs, fld, seg, sel = ui.fs, ui.fld, ui.seg, ui.sel
    row = (ui.date("gd_{i}", "Date received")
           + sel("gk_{i}", "What you got", [("money", "Money"), ("prop", "Shares, gold, jewellery, art or crypto"), ("land", "Land, a flat or a house"),
                                           ("out", "Car, phone, furniture or the like")])
           + sel("gw_{i}", "Who gave it", [("fr", "Friend, colleague or other non-relative"), ("cou", "Cousin, nephew or niece"), ("sp", "Husband or wife"),
                                          ("par", "Parent, grandparent, child or grandchild"), ("sib", "Brother or sister, or their spouse"),
                                          ("unc", "Uncle or aunt: parent’s brother or sister, or their spouse"),
                                          ("inl", "Spouse’s parents, brothers, sisters or children"),
                                          ("mem", "Member of the HUF (HUF only)"), ("body", "Local authority or registered charity")])
           + sel("go_{i}", "Occasion", [("no", "None of these"), ("wed", "My own wedding"), ("will", "Will or inheritance"),
                                       ("death", "Giver expected to die soon")], "A birthday, festival or housewarming is not an exception")
           + fld("gv_{i}", "Value", "Money: the amount. Land: stamp duty value. Others: market value that day", "20,000")
           + fld("gp_{i}", "What you paid for it", "Only if you bought it for less than its value", "0"))
    form = (ui.rep("gift", "What you received", row, label="Receipt", add="Add a receipt", least=1, most=60,
                   note="Your log stays in this browser, so you can come back and add to it. Start again clears it.")
            + fs("About you",
                 seg("me", "Who received it?", [("ind", "Me"), ("huf", "My HUF")])
                 + fld("inc", "Other taxable income this year", "After the standard deduction and other deductions", "15,00,000")
                 + seg("reg", "Tax regime", [("new", "New"), ("old", "Old")], p="regime")))
    return [dict(
        slug=SLUG, group="family", also=["money"], order=31, who=["salaried", "parent"],
        name="Gift year meter",
        blurb="Friends and relatives sent money through the year? Log each gift and see how much room is left before it is taxed.",
        keywords=["gift limit 50000", "gift from friend taxable", "gift tracker", "money from friends tax", "gift from cousin", "birthday gift tax",
                  "56(2)(x)", "section 92", "aggregate gifts", "upi from friends"],
        h1="Gift year meter: how close are you to the ₹50,000 line?",
        title=f"Gift year meter: ₹50,000 gift limit tracker, FY {ui.TAX_YEAR}",
        desc=f"Log each gift of money, shares, gold or property in FY {ui.TAX_YEAR}. See what is exempt, the room left under each "
             "₹50,000 line and the tax if you cross it.",
        lede="Gifts from relatives are exempt. From anyone else, small amounts add up over the tax year, and once a total passes ₹50,000 all of it is taxed. "
             "Log each receipt to see which count, what room is left and the tax so far.",
        form=form, script="t/gift-meter.js", layout="stack",
        example={"gd_1": "2026-05-10", "gk_1": "money", "gw_1": "fr", "gv_1": "30000", "gd_2": "2026-08-15", "gk_2": "money", "gw_2": "par", "gv_2": "200000",
                 "gd_3": "2026-11-09", "gk_3": "money", "gw_3": "cou", "gv_3": "25000", "gd_4": "2026-12-01", "gk_4": "prop", "gw_4": "fr", "gv_4": "40000",
                 "inc": "1500000", "reg": "new"},
        empty="Enter each gift you received this year to see what counts and the room left.",
        out_title="Your gifts this year",
        next=[("crypto-gift-and-swap-checker", "Given crypto, or swapped a coin? Tax on each step", "en"),
              ("marriage-path", "Getting married? The money steps, in order", "en"),  # round-91
              ("gift-tax-calculator", "Totals already added up? The gift tax calculator"),
              ("money-arrived-note", "One transfer to explain? Write a gift note", "en")],
        related=["gifts-from-relatives", "gifts-to-adult-children"],
        assume=f"Tax year {ui.TAX_YEAR}, a resident under 60, or an HUF. Taxable gifts are added to your other income at slab rates, "
               "with surcharge and cess.",
        sections=[
            ("Four tests, not one", ui.table(["What you got", "What is added up", "When it is taxed"], [
                ["Money", "All of it in the tax year", "Total over ₹50,000: the whole total"],
                ["Shares, gold, jewellery, art, crypto: free", "Market value of all of it", "Total over ₹50,000: the whole total"],
                ["The same, bought below value", "The shortfalls", "Over ₹50,000: the shortfall"],
                ["Land or a building", "Stamp duty value, one property at a time", "Free: over ₹50,000, all of it. Bought: a shortfall over the higher of ₹50,000 and 10% of the price"],
            ]) + "<p>So ₹45,000 of money and ₹45,000 of gold from friends are both free of tax, as neither total is over its line.</p>"),
            ("What is left out", ui.bullets([
                "Anything from a relative: spouse; brother or sister; parents’ brothers and sisters; direct line up and down; the same people on your spouse’s side; and their spouses.",
                "Gifts on your own marriage, from anyone. Your child’s wedding or an anniversary is not covered.",
                "A will or inheritance, and gifts made in contemplation of the giver’s death.",
                "Local authorities and registered non-profits. A charity’s founder, trustee or major donor can lose this exception.",
                "A car, phone or furniture: “property” is a closed list, and they are not on it.",
            ])),
            ("Before you rely on it", ui.bullets([
                "The Act adds up receipts “from any person or persons”: ten friends sending ₹6,000 each make ₹60,000.",
                "A few smaller exceptions, such as some trusts and people named in the Rules, are not covered.",
                "A gift from your employer is salary or a perk, and a business gift can be business income. Neither belongs here.",
                "Friends paying you back for a shared bill is not a gift. Keep the chat or the bill.",
                "The Act’s words on shortfalls are not simple. This page adds them up for shares, gold and the like, and tests each house or plot singly.",
            ])),
            ("Questions", ui.faq([
                ("Is only the amount above ₹50,000 taxed?", "No. Once the total is more than ₹50,000, all of it is taxed. At exactly ₹50,000, nothing is."),
                ("Does the limit apply per person?", "No. It is one yearly total from all non-relatives together."),
                ("When does the count restart?", "On 1 April. A gift on 31 March and one on 1 April fall in different tax years."),
                ("Is my log sent anywhere?", "No. It is kept only in this browser. Start again clears it."),
            ])),
        ],
        small="Information, not advice. Not the Income Tax Department or any official body.",
        sources=[ACT], verified=VERIFIED,
    )]
