"""Is the GST on my restaurant bill right, and do I have to pay the service charge? (round 92 E31, English only). Script: static/t/restaurant-bill.js. Tests: tests/restaurant_bill.json.

Read on 27 December 2026:
  Rates. CBIC table of GST rates on services (cbic-gst.gov.in/hindi/gst-goods-services-rates.html, English text, page last updated 5 August 2025), Heading 9963:
    (ii) "Supply of 'restaurant service' other than at 'specified premises'" 2.5 + 2.5 = 5, no input credit; (vi) 9 + 9 = 18, "This entry covers supply of
    'restaurant service' at 'specified premises'"; and (ii) "is a mandatory rate and shall not be levied at the rate as specified under this entry".
  Which hotels. 55th GST Council press release, 21 December 2024 (cbic-gst.gov.in/pdf/Press-Release%20-55-GST-Council.pdf), services, item 3: "18% with ITC if the 'value of
    supply' exceeded Rs. 7500 for any unit of accommodation in the preceding financial year, and 5% without ITC otherwise", with an option for the hotel to choose 18%
    by a declaration, "effective from 01.04.2025".
  After that. 56th Council, 3 September 2025 (PIB 2163555): "a stand-alone restaurant cannot declare itself as a 'specified premises'" and so cannot charge 18%. 57th Council,
    8 October 2026 (PIB 2320934): only a limited input credit for restaurants is recommended; no change of rate.
  Service charge. PIB 2286326 of 19 July 2026: the CCPA guidelines of 4 July 2022, upheld by the High Court of Delhi on 28 March 2025; the five rules quoted there; helpline 1915.
    PIB 1839133 of 4 July 2022: ask the restaurant, then 1915, then the consumer commission.
  CGST Act (CBIC copy updated to 31 August 2021): 9(1) no GST on "alcoholic liquor for human consumption"; 10(4) a composition dealer "shall not collect any tax from the
    recipient"; 32(1) a person who is not registered "shall not collect ... any amount by way of tax"; 32(2) tax only as the Act allows.
NOT read: the rate notifications themselves (05/2025 and 15/2025-Central Tax (Rate)); gstcouncil.gov.in is not reachable. No official word on any court order after
28 March 2025 was found. The page says both."""

SLUG = "restaurant-bill-gst-checker"
VERIFIED = "2026-12-27"

# GST rates on restaurant food in percent, and the room price in rupees above which a hotel's restaurant charges the higher one
RULE = dict(low=5, high=18, room=7500, tol=1)
HELPLINE = "1915"
DATA = dict(RULE, help=HELPLINE)

_P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
RATES = ("CBIC: GST rates on services, Heading 9963, restaurant service (table last updated 5 August 2025)", "https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html")
C55 = ("CBIC: 55th GST Council, 21 December 2024: which hotel restaurants charge 18%", "https://cbic-gst.gov.in/pdf/Press-Release%20-55-GST-Council.pdf")
C56 = ("Press Information Bureau: 56th GST Council, 3 September 2025: a stand-alone restaurant cannot choose 18%", _P + "2163555")
C57 = ("Press Information Bureau: 57th GST Council, 8 October 2026", _P + "2320934")
SC26 = ("Press Information Bureau, 19 July 2026: consumer authority acts against 41 restaurants over service charge", _P + "2286326")
SC22 = ("Press Information Bureau, 4 July 2022: the service charge guidelines and how to complain", _P + "1839133")
ACT = ("CBIC: Central Goods and Services Tax Act, 2017, sections 9, 10 and 32, as updated to 31 August 2021", "https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf")

CSS = (".rb-m{width:100%;font:inherit;min-height:16em}.rb-l{margin:6px 0 0;padding-inline-start:20px}.rb-l li{margin:4px 0}"
       ".tt.rb-t th,.tt.rb-t td{text-align:start;white-space:normal}")


def tools(ui):
    fld, sel, seg = ui.fld, ui.sel, ui.seg
    lo, hi, room = RULE["low"], RULE["high"], ui.inr(RULE["room"])
    form = (ui.fs("Your bill",
                  fld("food", "Food and soft drinks", "The total before tax and service charge", "2,000", dec=True)
                  + fld("svc", "Service charge", "Any charge added for service, staff or similar. Leave blank if none", "200", dec=True)
                  + fld("gst", "GST on the bill", "Add CGST and SGST together", "110", dec=True))
            + ui.fs("The place",
                    sel("place", "Where did you eat or order?", [
                        ("own", "Restaurant, cafe or takeaway, not in a hotel"), ("hotel", "Restaurant inside a hotel that rents rooms")])
                    + fld("room", "The hotel’s dearest room for one night", "Only for a hotel. Leave blank if you do not know", "6,000"))
            + ui.opt("More details",
                     seg("agree", "How did the service charge come?", [("no", "It was just added"), ("yes", "I agreed to it")])
                     + sel("reg", "What does the bill say about GST?", [
                         ("yes", "It shows a GST number"), ("none", "No GST number on it"), ("comp", "It says “composition” dealer")])
                     + fld("disc", "Discount on the food", "Only if not already taken off above", "0", dec=True)
                     + fld("liq", "Alcohol, with its own tax", "Beer, wine and spirits. States tax these, not GST", "0", dec=True)
                     + fld("asked", "Total you were asked to pay", "To see if anything else was added", "2,310", dec=True)))
    return [dict(
        slug=SLUG, group="money", order=49, who=["salaried", "senior"],
        name="Restaurant bill checker",
        title="Restaurant bill: check GST and service charge",
        blurb="Type your restaurant bill to see if the GST is right, whether you must pay the service charge, and the correct total.",
        keywords=["restaurant gst", "service charge", "hotel food bill gst", "restaurant bill check", "18% gst on food", "5% gst restaurant", "service charge legal or not",
                  "service charge refund", "restaurant complaint", "hotel bill gst"],
        h1="Is my restaurant bill right?",
        desc=f"Charged {hi}% GST or a service charge at a restaurant? Type the bill to see the right GST, the correct total, and a message to ask for the extra money back.",
        lede=f"Most restaurants must charge {lo}% GST on food. Some hotel restaurants charge {hi}%. A service charge is your choice. "
             "Type the amounts from your bill to see what it should have been.",
        form=form, script="t/restaurant-bill.js", css=CSS, data=DATA,
        example={"food": "2000", "svc": "200", "gst": "110", "place": "own", "asked": "2310"},
        empty="Enter the food total from your bill.",
        out_title="What your bill should be",
        next=[("consumer-complaint-route", "Restaurant will not refund it? How to complain", "en"),  # round-111
              ("gst-calculator", "Add GST to any price, or take it out", "en"),
              ("fastag-annual-pass-calculator", "Road trip? See if the FASTag annual pass saves money", "en"),
              ("rent-split-and-shared-expense-calculator", "Split a bill with friends", "en"),
              ("household-budget-planner", "Plan your monthly spending", "en")],
        assume="Meals served or packed by a restaurant in India, with prices before tax. Amounts are as you typed them. A difference of up to ₹1 is treated as rounding.",
        small="Information, not advice. Not connected with the GST department, the consumer helpline or any restaurant.",
        sections=[
            ("A worked example", f"<p>Asha eats at a cafe that is not in a hotel. The bill has food for ₹2,000, a service charge of ₹200 that she did not agree to, and GST of ₹110. The total is ₹2,310.</p>"
             + ui.table(["Line", "On the bill", "Should be"], [
                 ["Food", "₹2,000", "₹2,000"], ["Service charge", "₹200", "₹0, unless she agrees"],
                 [f"GST at {lo}%", "₹110", "₹100, on the food only"], ["<b>Total</b>", "<b>₹2,310</b>", "<b>₹2,100</b>"]], "rb-t")
             + "<p>She can ask for ₹210 to be taken off.</p>"),
            (f"When is it {lo}% and when is it {hi}%?", ui.table(["Where", "GST on food"], [
                ["A restaurant, cafe or takeaway that is not in a hotel", f"{lo}%. It cannot choose {hi}%"],
                [f"In a hotel where no room was charged above {room} a day in the last financial year", f"{lo}%, unless the hotel has formally chosen {hi}%"],
                [f"In a hotel where any room was charged above {room} a day in the last financial year", f"{hi}%"],
                ["A place with no GST number, or a “composition” dealer", "No GST can be added to your bill"],
                ["Alcohol", "No GST. Your state has its own tax on it"]], "rb-t")
             + "<p>One costly room is enough. What counts is what the hotel really charged last year, so the room price you see today is only a clue. The hotel can tell you which rate it is under.</p>"),
            ("Do I have to pay a service charge?", "<p>The consumer authority’s guidelines of 4 July 2022 say:</p>" + ui.bullets([
                "A hotel or restaurant must not add a service charge to the bill on its own.",
                "It must not collect it under another name.",
                "It must tell you that paying is your choice, and must not force you.",
                "It must not refuse you entry or service because you will not pay it.",
                "It must not add it to the food bill and charge GST on it."])
             + "<p>The High Court of Delhi upheld these guidelines on 28 March 2025 and held that forcing people to pay a service charge is against the law. This is from a government "
             "note of 19 July 2026, the latest we found. We have not checked the court’s own record for anything later.</p>"),
            ("How to get it taken off", ui.steps([
                ("Ask at the table", "Before you pay, ask the manager to remove the service charge and correct the GST."),
                ("Keep the bill", "If they refuse, take a photo of the bill and keep proof of what you paid."),
                ("Complain", f"Call the National Consumer Helpline on {HELPLINE}. It is free. You can also go to the consumer commission.")])),
            ("Questions", ui.faq([
                ("Is a service charge the same as GST?", "No. GST is a tax that goes to the government. A service charge is kept by the restaurant."),
                ("Is a tip the same thing?", "A tip is money you choose to give. A service charge is a line on the bill. Both are up to you."),
                ("The menu says a service charge will be added. Must I pay?", "The guidelines say it must not be added on its own and that it is your choice. They make no exception for a notice on the menu in the notes we read."),
                ("What if menu prices already include GST?", "Then the bill should show how much of the price is GST. Type the food total without that tax."),
                ("What about food apps?", "This page does not check delivery, packing or platform fees. They can have their own GST."),
                ("I bought packed sweets or cakes from a shop. Is it 5%?", "This page is for restaurant meals. Goods sold by a shop have their own rates."),
                ("Did the rates change in September 2025?", "The GST Council’s note of that month does not list a change in the restaurant rate. It says a restaurant outside a hotel cannot choose the higher rate. We read the Council’s notes and the tax department’s table, not the notifications themselves."),
                ("Is anything I type sent anywhere?", "No. The check and the message are made in your browser."),
            ])),
        ],
        sources=[RATES, C55, C56, C57, SC26, SC22, ACT], verified=VERIFIED,
    )]
