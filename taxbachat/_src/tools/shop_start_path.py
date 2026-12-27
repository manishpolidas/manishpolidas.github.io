"""Opening a small shop: what to register for, what tax to expect, and when (round 91 E30, English only). Layout and script:
tools/life_path.py, static/t/life-path.js; hook static/t/shop-start-path.js. Tests: tests/shop_start_path.json.

No limit is stated here: GST limits are G.LIM (static/t/gstb-lib.js) with GROUPS (tools/gst_basics.py); the presumptive scheme is TB.auditRule
(static/t/audit-rule.js); the micro class is LIMITS (tools/udyam_class.py); return dates are rows of tools/tax_calendar.py.
Read on 27 December 2026, CGST Act as on 1 November 2026 (India Code item 1f98f6d0-ec9d-42f0-bd50-dc34d25998e1): section 22(1), "exceeds twenty lakh
rupees", special category States ten, and by notification up to forty "in case of supplier who is engaged exclusively in the supply of goods" (so G.LIM
still fits the Act); 23(1)(a) no registration for "supplying goods or services or both that are not liable to tax or wholly exempt"; 24(i) and (ix)
other-state and platform sales; 25(1) apply "within thirty days from the date on which he becomes liable". CGST Rules, rule 3(2): composition can be
chosen in the registration form. Income-tax Act, 2025: section 58(2) (Gazette pages 89 to 91); section 408(2) (page 434), whole advance tax
"on or before the 15th March".
Out of scope and said so: shop, trade and food licences, and state professional tax."""
from tools.life_path import path, step
from tools.gst_basics import GROUPS
from tools.udyam_class import LIMITS
from tools.gst_year_end import C57
import tools.tax_calendar as cal

VERIFIED = "2026-12-27"
SLUG = "shop-start-path"
ACT = ("CGST Act, 2017, as on 1 November 2026 (India Code): sections 22 to 25, who must register", "https://indiacode.gov.in/items/1f98f6d0-ec9d-42f0-bd50-dc34d25998e1")
RULES = ("CGST Rules, 2017 (CBIC copy as on 24 September 2021): rule 3, choosing composition when you register", "https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf")
LIMN = ("Notification 10/2019-Central Tax (GST Council copy): the higher limit for goods", "https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-10-central-tax-english-2019.pdf")
ITA = ("Income-tax Act, 2025: section 408, advance tax dates", cal.ADV[1])

STEPS = [
    step("lic", "Ask your local office which licences you need", "Shop, trade and food licences differ by state and city, so this page does not cover them. Ask before you pay a deposit.", days=-30),
    step("cash", "Plan the money for the first months", "Rent and stock go out before sales come in.",
         ("business-cash-flow-planner", "Plan month by month"), days=-21),
    step("rent", "Check if you must cut tax from the shop rent", "It depends on the monthly rent. Get the rent deal in writing.",
         ("rent-tds-calculator", "Check TDS on rent"), when={"rent": True}, days=-14),
    step("gst0", "Get your GST number before that first sale", "Selling goods to other states, or through an app, can need GST whatever your sales.",
         ("gst-registration-checker", "Check if you must register"), q={"biz": "$biz", "state": "$state", "turn": "$full", "inter": "$inter", "ecom": "$app"}, when={"gst0": True}, days=-14),
    step("udyam", "Register as a small business (Udyam)", "The government charges no fee. It can help with loans and late-paying buyers.",
         ("udyam-msme-category-checker", "See your size class"), q={"to": "$full"}, days=-7),
    step("price", "Set prices that leave a profit", "Count rent, power and waste, not only what you paid for the goods.",
         ("shop-price-margin-calculator", "Work out a price"), days=-5),
    step("pay", "Learn the cash limits", "Some large cash deals bring a penalty. Use UPI or bank transfer for big amounts.",
         ("cash-rules-checker", "Check a cash payment"), days=0),
    step("book", "Write down every sale from day one", "Keep bills for what you buy, and a separate bank account for the shop.",
         ("books-of-account-checker", "Which records must you keep?"), days=0),
    step("wage", "Check the pay for your helper", "Look up the minimum wage in your state first.",
         ("minimum-wage-checker", "Check the wage"), when={"staff": True}, days=0),
    step("tds", "See which payments need tax cut from them", "A new shop run by one person usually has few. Check before a big payment.",
         ("tds-rate-finder", "Find the TDS rule"), days=30),
    step("watch", "Add up your sales every month", "GST depends on the total from April to March. At {limW} you must act.",
         ("gst-registration-checker", "Check your sales against the limit"), q={"biz": "$biz", "state": "$state", "turn": "$full"}, when={"gst0": False}, days=30),
    step("gst", "Apply for GST", "At these sales you cross {limW} about now. Apply within 30 days of the day you cross.",
         ("gst-registration-checker", "What you need to register"), q={"biz": "$biz", "state": "$state", "turn": "$full"}, when={"cross": True}, val="gstIso"),
    step("comp", "Choose normal GST or the composition scheme", "Composition is simpler, but not for sales to other states. You can pick it in the registration form.",
         ("gst-composition-calculator", "Which costs less?"), q={"state": "$state", "turn": "$full"}, when={"compAsk": True}, val="gstIso"),
    step("pres", "Estimate your profit for income tax", "Many small shops can use a fixed share of sales instead of full accounts.",
         ("presumptive-tax-calculator", "Work out the tax"), q={"dig": "$dig", "cash": "$csh"}, when={"adv": True}, val="febIso"),
    step("adv", "Pay your advance tax", "On the fixed-share scheme it is one payment. You may owe nothing if the year’s tax is small.",
         ("advance-tax-calculator", "Do you owe advance tax?"), when={"adv": True}, val="advIso", law=True),
    step("stock", "Count your stock and close the year", "Note the stock, cash in hand and unpaid bills that evening.", val="yeIso"),
    step("gye", "Do the GST year-end jobs", "New bill numbers, and a few yearly choices.",
         ("gst-year-end-checklist", "Get the GST list"), when={"hasGst": True}, val="yeIso"),
    step("ret", "File your income tax return for {ty}", "This is the date for a business that needs no audit.{retNote}",
         ("which-itr-form", "Which form?"), when={"ret": "yes"}, val="retIso", law=True),
    step("ret2", "File your income tax return for {ty}", "The date is not in our calendar yet. Look here again after the year ends.",
         ("which-itr-form", "Which form is it?"), when={"ret": "no"}, say="After the year ends"),
]
for _s in STEPS:
    if _s["id"] == "ret":
        _s["plain"] = "File your income tax return for the year"
    if _s["id"] == "ret2":
        _s["plain"] = "Or, if the date is not set yet, come back for it"
    if _s["id"] == "watch":
        _s["plain"] = "Add up your sales every month, and act at the GST limit"


def tools(ui):
    fs, fld, sel, date, chk = ui.fs, ui.fld, ui.sel, ui.date, ui.chk
    states = [("", "Choose your state")] + sorted(ui.C.STATES.items(), key=lambda x: x[1])
    form = (fs("Your shop",
               date("open", "The day you open", "Past or coming up. A guess is fine")
               + sel("act", "What will you sell?", [("goods", "Goods only: kirana, clothes, hardware"), ("food", "Cooked food: tea stall, eatery"), ("svc", "Services: salon, repair, tailoring")], pick="goods")
               + sel("state", "Your state or union territory", states, "The GST limit is lower in some states", p="state"))
            + fs("Your sales",
                 fld("mo", "Sales you expect in a month", "All sales, not profit", "3,00,000")
                 + fld("cashp", "Share paid in cash, %", "The rest comes by UPI, card or bank", "40", dec=True))
            + fs("Tick what applies",
                 chk("inter", "I will send goods to buyers in other states") + chk("app", "I will sell through an app or online marketplace")
                 + chk("rent", "I will rent the shop") + chk("staff", "I will hire a helper")))
    t = path(
        ui, slug=SLUG, steps=STEPS, base="open", hook="t/shop-start-path.js", data=dict(groups=GROUPS, micro=LIMITS[0]), group="business", also=["money"], order=12, who=["biz"],
        ask="Enter the day you open.",
        bands=[(-1, "Before you open"), (7, "In the first week"), (60, "In the first two months"), (None, "Later, in date order")],
        now="Now, if it is not done",
        sub="", share="What to register for and pay when opening a small shop.",
        name="Opening a shop: what to register for, and when",
        title="Opening a shop? Registrations and taxes, step by step",
        blurb="Opening a kirana, eatery or salon? See when you may need GST, about how much profit gets taxed, and a dated list for your first year.",
        desc="Opening a kirana, eatery or salon? See when you may need GST, the profit that income tax may count, and a dated list of what to do in your first year.",
        keywords=["opening a kirana shop", "how to start a shop", "shop registration and tax", "gst for small shop", "do i need gst for kirana", "udyam registration shop", "tax for small shop owner",
                  "dukan kholne ke liye kya chahiye", "new shop checklist", "first year business tax calendar"],
        h1="Opening a shop? What to register for, and when",
        lede="A new shop does not need every registration on day one. Tell us what you will sell and how much, and get one list for your first year.",
        form=form,
        example={"open": "2027-01-15", "act": "goods", "state": "MH", "mo": "400000", "cashp": "40", "rent": "true"},
        out_title="Your first year",
        assume="Sales are the same every month, and the month you open counts in full. GST sales are added up from April to March. The profit shown is the least the presumptive scheme counts, for a shop owned by one person.",
        small="Information, not advice. State, city and food licences are not covered.",
        next=[("business-structure-tax-comparison", "On your own, partnership or company?"),
              ("gig-worker-earnings-calculator", "Deliver or drive as well? Your real hourly pay", "en"),
              ("shop-rent-gst-checker", "GST on the shop rent: who pays", "en")],  # round-94 shop-rent-gst-checker
        sections=[
            ("A worked example", "<p>Salma opens a kirana shop in Maharashtra on 15 January 2027. She expects sales of ₹4,00,000 a month, 40% of it in cash.</p>" + ui.bullets([
                "January to March is 3 months: 3 × ₹4,00,000 = ₹12,00,000. That is under the ₹40 lakh limit for goods, so no GST yet.",
                "From April the count starts again. After 10 months she is at ₹40,00,000, which is not above the limit. The 11th month, <b>February 2028</b>, takes her over it.",
                "Income tax up to March 2027: 6% of ₹7,20,000 by UPI is ₹43,200, and 8% of ₹4,80,000 in cash is ₹38,400. The least profit counted is ₹81,600.",
                "She has no other income, so there is likely no income tax for that year. She still keeps a record of every sale."])),
            ("Good to know", ui.bullets([
                "GST is tax on sales. Income tax is tax on profit. One can apply without the other.",
                "Do not charge GST on a bill unless you have a GST number.",
                "If all you sell is free of GST, you usually need no GST number. If you sell some of each, count both in your sales.",
                "Agents often charge for forms you can fill in yourself. Udyam has no government fee."])),
            ("Questions", ui.faq([
                ("Should I take a GST number even if I need not?", "It lets you claim back GST on what you buy, and some buyers and apps ask for it. But you then charge GST and file returns even in a slow month."),
                ("Is an eatery treated differently?", "Yes. The higher limit is only for those who sell nothing but goods. We treat cooked food as a service, so the lower limit is used."),
                ("Can everyone use the fixed-share scheme?", "No. It has a sales limit, and is not for commission or agency work, or for some professions. The presumptive tax calculator lists the conditions."),
                ("Did the October 2026 GST meeting change this?", "Its press note asks for easier registration and a new scheme for small shops selling to consumers. We found no sign that the new scheme has started, and no change to the sales limits."),
                ("Is anything I enter sent or saved?", "Nothing is sent. Your answers and ticks stay in this browser until you press Start again or clear them."),
            ])),
        ],
        sources=[ACT, LIMN, RULES, C57, ITA, cal.FAQ], verified=VERIFIED)
    t["scripts"] = ["t/gstb-lib.js", "t/audit-rule.js"] + t["scripts"]   # the limits, then the hook that uses them
    return [t]
