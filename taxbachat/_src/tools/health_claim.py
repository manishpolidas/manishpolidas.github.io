"""Health claim shortfall calculator (round 86, English only): why health insurance paid less than the hospital bill.
Script: static/t/health-claim.js. Tests: tests/health_claim.json.

Every limit is the visitor's own policy term. Read on 27 December 2026: PIB release 2245575 (26 March 2026), the reasons claims are cut
and the cashless time limits. The insurance regulator's own rules on items not payable and proportionate cuts were NOT read
(irdai.gov.in not reachable), so the page states none; see the round-86 block in VERIFY.md."""

SLUG = "health-claim-shortfall-calculator"
VERIFIED = "2026-12-27"
SRC_PIB = ("PIB, 26 March 2026: reasons health claims are cut, and the time limits for cashless claims",
           "https://www.pib.gov.in/PressReleasePage.aspx?PRID=2245575&reg=3&lang=1")


def tools(ui):
    fld, sel, fs, opt, t = ui.fld, ui.sel, ui.fs, ui.opt, ui.tool

    def count(*a):   # a count, so no "₹5" readout under it
        return ui.fld(*a, dec=True).replace('<input type="text"', '<input type="text" data-nowords', 1)

    # round-109 H35: the bill and what was paid first, then one fold for each reason an insurer's letter may name. hc_bill is new; every
    # other box keeps its name and default. A fold with a figure in it opens by itself (openFilled in static/tools.js).
    form = (
        fs("The bill and the payment",
           fld("hc_bill", "The hospital bill in all, ₹", "Before the insurer’s cuts", "2,50,000")
           + fld("hc_got", "What the insurer paid, ₹", "Leave blank before a stay, or if it has not paid yet", "1,62,000"))
        + '<p>Now open the reason the insurer’s letter gives. There may be more than one.</p>'
        + opt("Room rent limit, or “proportionate” cut",
              fld("hc_room", "Room rent for a day, ₹", "What the hospital charged", "8,000")
              + count("hc_days", "Days of room rent", "From the bill", "5")
              + sel("hc_kind", "Room rent limit", [("none", "No limit"), ("rs", "An amount a day"), ("pct", "A % of the sum insured, a day")],
                    "If it names a type of room, choose “An amount a day” and enter the hospital’s price for that room", pick="none")
              + fld("hc_lim", "The limit: ₹ a day, or %", "Leave blank if there is no limit", "5,000", dec=True).replace('<input type="text"', '<input type="text" data-nowords', 1)
              + sel("hc_cut", "If the room costs more than the limit, the policy also cuts", [
                  ("linked", "Doctor, surgery, theatre and nursing"), ("all", "Those, and medicines and tests too"), ("none", "Nothing but the room rent")],
                  "Look for the word “proportionate”", pick="linked")
              + fld("hc_linked", "Doctor, surgery, theatre and nursing, ₹", "Charges that often go up with the room", "1,20,000")
              + fld("hc_meds", "Medicines, tests, implants and devices, ₹", "You can leave this blank if you entered the bill in all", "80,000"),
              "Room cost more than the policy allows")
        + opt("Items the policy does not pay for",
              fld("hc_non", "Items the policy does not pay for, ₹", "Often gloves, food for visitors, registration and other charges. See the insurer’s letter", "10,000"),
              "“Non-payable” or “non-medical”")
        + opt("Co-pay or deductible",
              count("hc_co", "Co-pay, %", "The share of each claim you bear. 0 if none", "10")
              + fld("hc_ded", "Deductible, ₹", "The part you bear before the policy pays. Common in top-up policies", "0"),
              "A part you always bear")
        + opt("Sum insured, or a limit for the treatment",
              fld("hc_si", "Sum insured, ₹", "The cover for the year, with any bonus", "5,00,000")
              + fld("hc_used", "Cover already used this year, ₹", "", "0")
              + fld("hc_sub", "Policy’s limit for this treatment, ₹", "Some policies cap cataract, joint surgery and others. Blank if there is none", ""),
              "Needed before a stay")
        + opt("ICU limit",
              fld("hc_icu", "ICU charge for a day, ₹", "", "0")
              + count("hc_icudays", "Days in the ICU", "", "0")
              + fld("hc_iculim", "ICU limit for a day, ₹", "Blank if there is none", ""))
    )
    return [dict(
        slug=SLUG, group="money", also=["family"], order=41,
        name="Health claim shortfall calculator",
        blurb="Why insurance paid less than the hospital bill: the room rent limit, co-pay and other cuts, each in rupees.",
        keywords=["health claim deduction", "insurance paid less than bill", "room rent limit", "proportionate deduction", "co-pay", "sub limit",
                  "mediclaim kam mila", "claim partly settled", "deductible", "non payable items", "cashless claim short"],
        h1="Why did health insurance pay less than the bill?",
        desc="Health claim shortfall calculator: why insurance paid less than the bill. Room rent limit, proportionate cut, co-pay and deductible, in rupees.",
        lede="Enter the hospital bill and what the insurer paid. Then open the reason its letter gives, and see how much of the gap that "
             "reason explains, in rupees. It also works before a planned stay.",
        form=form, script="t/health-claim.js",
        example={"hc_bill": "250000", "hc_got": "162000", "hc_room": "8000", "hc_days": "5", "hc_linked": "120000", "hc_meds": "80000", "hc_non": "10000", "hc_si": "500000",
                 "hc_kind": "rs", "hc_lim": "5000", "hc_cut": "linked", "hc_co": "10", "hc_ded": "0"},
        empty="Enter the hospital bill and what the insurer paid.",
        out_title="Why the insurer paid less",
        small="Information, not advice. Not connected with any insurer or regulator. Your policy’s wording decides the claim.",
        next=[("health-insurance-cover-calculator", "Is your health cover enough?"),
              ("health-deduction-proof-checker", "Which health costs lower your tax", "en"),
              ("household-budget-planner", "Fit the part you paid into your budget", "en"),
              ("insurance-premium-gst-checker", "Is there GST on your health premium?", "en"),
              ("ayushman-70-checker", "Parent 70 or older? The Ayushman hospital card", "en")],  # round-109
        assume="Cuts are made in this order: items not covered, room rent, linked charges, the limit for the treatment, the deductible, the "
               "co-pay, then the cover left. If another order gives you less, the result says so.",
        sections=[
            ("A worked example", "<p>Ravi was in hospital for 5 days. His room cost ₹8,000 a day but his policy’s limit is ₹5,000. "
             "The policy has a proportionate clause and a 10% co-pay.</p>"
             + ui.table(["Step", "Amount"], [
                 ["Bill: room ₹40,000, doctors and surgery ₹1,20,000, medicines and tests ₹80,000, items not covered ₹10,000", "₹2,50,000"],
                 ["Items not covered", "− ₹10,000"],
                 ["Room: ₹3,000 a day over the limit, for 5 days", "− ₹15,000"],
                 ["Doctors and surgery: the limit is 62.5% of his room rent, so 37.5% is cut", "− ₹45,000"],
                 ["Co-pay: 10% of ₹1,80,000", "− ₹18,000"],
                 ["Insurance pays", "₹1,62,000"],
                 ["Ravi pays", "₹88,000"]])
             + "<p>The dearer room took ₹15,000 directly, and ₹45,000 through the other charges.</p>"),
            ("The words in the insurer’s letter", ui.bullets([
                "<b>Room rent limit.</b> The most the policy pays for a room each day.",
                "<b>Proportionate deduction.</b> If your room costs more than the limit, other charges are cut by the same share. The idea is that a "
                "hospital often charges more for everything in a dearer room.",
                "<b>Co-pay.</b> A fixed share of every claim that you bear.",
                "<b>Deductible.</b> An amount you bear before the policy pays anything.",
                "<b>Sub-limit.</b> The most the policy pays for one treatment.",
                "<b>Non-payable items.</b> Things the policy leaves out, such as some supplies and service charges.",
            ])),
            ("What we could check", "<p>A government release of 26 March 2026 lists common reasons claims are cut or refused: going over the sum insured, "
             "co-pay, sub-limits, the deductible in top-up policies, room rent capping, proportionate charges and non-medical expenses. It also says "
             "the insurance regulator (IRDAI) has set times for cashless claims: one hour to approve admission and three hours for the final approval.</p>"
             "<p>We could not open the regulator’s own rules on which items may be left out, or on which charges may be cut with the room. So we "
             "state none here. If a cut looks wrong, ask the insurer which rule and which policy clause allow it.</p>"),
            ("If the cut looks wrong", ui.steps([
                ("Ask for the break-up", "Get the settlement letter with each item, the amount cut and the policy clause."),
                ("Match it", "Enter the bill, the payment and the terms the letter names. See how much is still not explained."),
                ("Write to the insurer", "Name the item, the clause and the amount you think is due. Keep a copy and the date."),
                ("Go further", "If the answer does not settle it, you can complain on Bima Bharosa, the regulator’s portal. Your policy also says how to "
                 "reach the Insurance Ombudsman and by when."),
            ])),
            ("Before a planned stay", ui.bullets([
                "Ask the hospital for the price of a room within your limit, and an estimate for the whole stay in it.",
                "Ask the insurer which charges are cut if you choose a dearer room.",
                "Ask how much of this year’s cover is left.",
            ])),
            ("Questions", ui.faq([
                ("My room was only a little over the limit. Why was so much cut?", "Because of the proportionate clause. The same share comes off the linked charges, "
                 "and those are usually much bigger than the room rent."),
                ("Can medicines be cut too?", "It depends on your policy’s wording. Choose “Those, and medicines and tests too” to see the difference, then "
                 "check the clause."),
                ("I have two policies. What do I do?", "Work out the first one here. The second may pay part of what is left, by its own terms. Ask both insurers how to claim."),
                ("Can I claim the part I paid in my tax return?", f"Mostly not, but some health costs count in the old regime. See the {t('health-insurance-80d-calculator', 'health insurance 80D calculator')}."),
                ("Is anything I type sent anywhere?", "No. It is worked out in your browser. It may be kept on this device; Start again clears it."),
            ])),
        ],
        sources=[SRC_PIB], verified=VERIFIED,
    )]
