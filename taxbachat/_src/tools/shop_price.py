"""Shop price and margin calculator (round 84, English only): the selling price for one product from its cost, fees, GST rate and
the margin, markup or rupee profit wanted, and the units to sell to break even. Script: static/t/shop-price.js, with
t/gstb-lib.js (rupees and paise) and t/biz-common.js (switches fields). Tests: tests/shop_price.json.

Arithmetic only. No fee, margin or GST rate is preset: the visitor types all of them. The sources are the pages where a visitor
can look up their own GST rate and the registration rule, as cited by the GST calculator (tools/gst_basics.py)."""

from tools import gst_basics as GB

SLUG = "shop-price-margin-calculator"
VERIFIED = "2026-12-27"


def tools(ui):
    fld, seg, sel, fs, t = ui.fld, ui.seg, ui.sel, ui.fs, ui.tool

    def k(kind, inner):
        return f'<div class="biz-k" data-k="{kind}">{inner}</div>'

    form = (
        fs("What one unit costs you",
           fld("buy", "Cost to buy or make one", "Registered for GST? Leave out GST you can claim back. Not registered? Include it",
               "200", dec=True)
           + fld("pack", "Packing, delivery and other, per unit", "Box, label, courier you pay for", "10", dec=True))
        + fs("What you want to earn",
             seg("how", "Set the price by", [("margin", "Margin"), ("markup", "Markup"), ("rupees", "Profit ₹"), ("own", "My price")],
                 "Margin is profit as a share of the price. Markup is profit as a share of your cost. My price: check a price you already have")
             + k("margin", fld("mg", "Margin you want, %", "Out of every ₹100 of price before GST, how much is profit", "25", dec=True))
             + k("markup", fld("mk", "Markup you want, %", "How much to add to every ₹100 of cost", "50", dec=True))
             + k("rupees", fld("pr", "Profit you want on one unit, ₹", "", "80", dec=True))
             + k("own", fld("own", "Price the customer pays now, ₹", "With GST, if you charge it", "375", dec=True)))
        + fs("Fees and GST",
             fld("fee", "Platform or payment fee, %", "Commission plus card or UPI charges. Blank if you sell in your own shop", "10", dec=True)
             + seg("base", "The fee is charged on", [("inc", "Price with GST"), ("ex", "Price before GST")], "Check your fee statement")
             + fld("flat", "Flat fee on each order, ₹", "Closing, shipping or handling fee", "20", dec=True)
             + fld("gst", "GST rate on your product, %", "Look up your product’s own rate. Blank if you don’t charge GST", "5", dec=True))
        + fs("Your monthly costs",
             fld("oh", "Rent, wages, power and other, a month", "Costs you pay even if you sell nothing", "15,000")
             + fld("exp", "Units you expect to sell in a month", "Optional: shows the month’s profit", "300", dec=True)
             + sel("round", "Round the price up to", [("0.01", "The paisa"), ("1", "₹1"), ("5", "₹5"), ("10", "₹10")], pick="1"))
    )
    return [dict(
        slug=SLUG, group="business", also=["money"], order=47, who=["biz"],
        name="Shop price and margin calculator",
        blurb="The price to sell your product at after its cost, platform fees and GST, the profit on each one, and how many to sell to "
              "break even.",
        keywords=["selling price", "profit margin", "margin vs markup", "markup", "break even", "break-even units", "shop profit",
                  "product pricing", "online seller price", "marketplace commission", "price with gst", "dukan profit"],
        h1="Shop price and margin calculator",
        title=f"Shop price and margin calculator: selling price and break-even, FY {ui.TAX_YEAR}",
        desc="Shop price and margin calculator: the selling price for your product after cost, platform fees and GST, your real profit, "
             "and units to break even.",
        lede="Selling something? Enter what it costs you and what you want to earn. See the price to charge, what is left after fees and "
             "GST, and how many you must sell each month to cover your rent and other costs.",
        form=form,
        script="t/shop-price.js", scripts=("t/gstb-lib.js", "t/biz-common.js"),
        css=".biz-k[hidden]{display:none!important}",
        example={"buy": "200", "pack": "10", "how": "margin", "mg": "25", "fee": "10", "base": "inc", "flat": "20", "gst": "5",
                 "oh": "15000", "exp": "300", "round": "1"},
        empty="Enter what one unit costs you to buy or make.",
        out_title="Your price",
        rbar=True,
        next=[("gst-calculator", "Add GST to a price or take it out"), ("gst-composition-calculator", "Composition scheme or regular GST?"),
              ("ecommerce-seller-tds-reconciler", "Sell online? Match the tax the platform cut", "en"),
              ("gig-worker-earnings-calculator", "Deliver or drive too? Your real hourly pay", "en"),
              ("restaurant-bill-gst-checker", "Check the GST and service charge on a restaurant bill", "en"),  # round-92 restaurant-bill-gst-checker
              ("shop-start-path", "Opening a shop? What to register for, and when", "en")],   # round-91
        assume="Assumes every unit sells at this price and none comes back. Margin is worked on the price before GST. If you claim back "
               "GST, enter costs and fees without it; if you can’t, enter them with it.",
        small="Information, not advice. Not connected with any platform. Every cost, fee and GST rate here is the one you typed.",
        sections=[
            ("Margin and markup are not the same", "<p>Both describe the same profit. Margin compares it with your price; markup compares "
             "it with your cost. You buy at ₹100 and sell at ₹150: the profit is ₹50, a markup of 50% but a margin of 33.3%.</p>"
             + ui.table(["Buy at ₹100, sell at", "Markup", "Margin"], [
                 ["₹125", "25%", "20%"], ["₹150", "50%", "33.3%"], ["₹200", "100%", "50%"]])
             + "<p>Mixing them up is a common way to price too low. If you want a 25% margin and add 25% to the cost, you get only 20%.</p>"),
            ("A worked example", "<p>Meena sells a kurta online. All the rates are examples. It costs her ₹200, and ₹10 to pack. The platform "
             "takes 10% of what the customer pays and ₹20 an order. She charges GST at 5% and wants a 25% margin.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Customer pays", "₹375"],
                 ["GST in it: ₹375 − ₹375 ÷ 1.05", "−₹17.86"],
                 ["Platform: 10% of ₹375, and ₹20", "−₹57.50"],
                 ["The kurta and its packing", "−₹210"],
                 ["Profit on one", "₹89.64"]])
             + "<p>That is a margin of 25.1%, because the price was rounded up from ₹374.42. Her rent and other costs are ₹15,000 a month, so "
               "she must sell 168 to break even (₹15,000 ÷ ₹89.64, rounded up).</p>"),
            ("How the price is found", ui.steps([
                ("Start with your cost", "What you pay for one unit, with packing and any flat fee."),
                ("Leave room for fees and profit", "A 10% fee and a 25% margin both come out of the price, so your cost has to fit in what "
                 "is left. That is why the page divides rather than adds."),
                ("Add GST and round up", "GST goes on top, at the rate you typed. It is not your money: you pass it on."),
            ])),
            ("Before you fix the price", ui.bullets([
                "<b>Monthly costs are not in the price.</b> The margin you type has to cover them too. The break-even number tells you if it can.",
                "<b>Returns cost money.</b> If some orders come back, add their cost to the packing and delivery box.",
                "<b>Look at the discount table.</b> A small discount can take away most of the profit on each unit.",
                "<b>A printed MRP?</b> Check that your price is not above the one on the pack.",
                "<b>Not charging GST?</b> If you are not registered, leave the rate blank and count the GST you paid as part of your cost. "
                f"Under the composition scheme, see the {t('gst-composition-calculator', 'composition calculator')}.",
            ])),
            ("Questions", ui.faq([
                ("What is a good margin?", "It depends on what you sell, so we do not give one. Try a figure and see if the units to break "
                 "even look possible for your shop."),
                ("What does break-even mean?", "The number of units whose profit just covers your monthly costs. After that, each sale "
                 "is profit for you."),
                ("Why does it say no price works?", "Your fees and the margin you want add up to all of the price or more. A higher "
                 "price does not help, because they grow with it. Pick a lower margin."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device so you can "
                 "come back to it; Start again clears it."),
            ])),
        ],
        sources=[GB.S_RATES, GB.S_22], verified=VERIFIED,
    )]
