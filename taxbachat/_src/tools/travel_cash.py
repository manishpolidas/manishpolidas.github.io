"""How much cash can I carry abroad, or bring back? (round 93 F14, English only.) Rupee notes, foreign notes, the customs currency form
and the last day to sell back foreign money. Script: static/t/travel-cash.js. Tests: tests/travel_cash.json. Inputs are data-nosave.

Read on 27 December 2026 at www.rbi.org.in (quotes in VERIFY.md):
  FEMA 6(R)/2015-RB, Export and Import of Currency Regulations, 2015, amended up to 24 February 2026 (BS_FemaNotifications.aspx?Id=10255):
      3(1), 3(2) rupees; 6 and the Annex, the Currency Declaration Form; 7(3), 7(4); 8 Nepal and Bhutan; 9 RBI permission.
  Master Direction, Other Remittance Facilities, updated 1 October 2026 (BS_ViewMasDirections.aspx?id=10193): 1.3, 3.1.1, 3.1.3, 3.1.4.
  Master Direction, Money Changing Activities, updated 30 November 2026 (id=11518): Section V 1(i), 1(ii), 5 (cash below Rs.50,000).
  FEMA 9(R)/2015-RB regulation 7 (180 days); FAQ "Miscellaneous forex facilities", 28 November 2025, Q3 to Q8.
Baggage Rules, 2026, rule 8 sends currency to the 2015 regulations; the customs form CBD-I asks the three currency questions."""
import re

VERIFIED = "2026-12-27"
SLUG = "travel-cash-limit-checker"
# Rupee figures are per person; dollar figures are US dollars or the equivalent.
RULE = dict(inr=25000, big=100, form_notes=5000, form_all=10000, sell=3000, sell_iq=5000, lrs=250000, keep=2000, days=180, cash_buy=50000)
REG = ("RBI: Export and Import of Currency Regulations, 2015, amended up to 24 February 2026", "https://www.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=10255")
MD18 = ("RBI: Master Direction, Other Remittance Facilities, updated 1 October 2026 (paragraphs 1.3 and 3.1)", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10193")
MD3 = ("RBI: Master Direction, Money Changing Activities, updated 30 November 2026 (Section V)", "https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=11518")
FAQ = ("RBI: questions on forex for travellers, updated 28 November 2025", "https://www.rbi.org.in/commonman/Upload/English/FAQs/PDFs/FOREX19122025.pdf")
CBR = ("Customs Baggage (Declaration and Processing) Regulations, 2026 (No. 15/2026-Customs (N.T.)), with the arrival form", "https://www.indiabudget.gov.in/doc/cen/cus1526.pdf")


def tools(ui):
    fs, t, R = ui.fs, ui.tool, RULE
    d = {k: f"{v:,}" for k, v in R.items()}

    def usd(*a):   # US dollars, so no rupee readout
        return ui.fld(*a).replace('<input type="text"', '<input type="text" data-nowords', 1)

    form = (
        fs("Your trip",
           ui.seg("dir", "Which way are you going?", [("out", "Leaving India"), ("in", "Coming to India")])
           + ui.sel("place", "To or from which country?", [("oth", "Any other country"), ("np", "Nepal or Bhutan"), ("pb", "Pakistan or Bangladesh"), ("iq", "Iraq or Libya"),
                                                           ("cis", "Iran, Russia or another CIS country"), ("haj", "Saudi Arabia, for Haj or Umrah")], pick="oth")
           + ui.sel("per", "Who are you?", [("res", "I live in India"), ("vis", "I live abroad (visitor or NRI)"), ("pk", "I live abroad, and am a citizen of Pakistan or Bangladesh")], pick="res"))
        + fs("The money you will carry",
             ui.fld("inr", "Indian rupees, in notes", "Only yours. Check each traveller separately", "20,000")
             + ui.fld("small", f"Of that, in notes of ₹{R['big']} or less", "Matters only for Nepal and Bhutan", "0")
             + usd("fx", "Foreign notes, worth in US dollars", "All currencies together. Your bank or money changer can tell you", "2,500")
             + usd("kept", "Leaving: of that, kept from an earlier trip", "In US dollars", "0")
             + usd("tc", "Coming in: travellers’ cheques, in US dollars", "Leave blank if you have none", "0"))
        + ui.opt("When did you come back?", ui.date("ret", "Date you returned to India", "For the last day to sell back foreign money"), "Optional"))
    form = re.sub(r"(<input(?![^>]*data-nosave))", r"\1 data-nosave", form)
    limits = ui.table(["Money", "Leaving India", "Coming to India"], [
        ["Indian rupees", f"Up to ₹{d['inr']} a person", f"Up to ₹{d['inr']} a person"],
        ["Rupees, to or from Nepal or Bhutan", f"Notes above ₹{R['big']}: up to ₹{d['inr']}. Smaller notes: no figure given", "The same"],
        ["Foreign notes", f"A dealer can sell you up to US${d['sell']} a visit for most countries; US${d['sell_iq']} for Iraq and Libya. Not for Nepal or Bhutan", f"No limit, but declare notes above US${d['form_notes']}"],
        ["Foreign notes and travellers’ cheques together", "Within your yearly limit for sending money abroad", f"No limit, but declare above US${d['form_all']}"]])
    return [dict(
        slug=SLUG, group="nri", also=["money"], order=47, who=["nri", "salaried"],
        name="Travel cash limit checker",
        title="How much cash can I carry abroad or bring to India?",
        blurb="Rupees and foreign notes for a trip: what you may carry, when to fill the customs form, and the last day to sell back leftover foreign money.",
        desc="How much cash can you carry out of India or bring back? Check rupees and foreign notes, when to declare at customs, and the 180-day date to sell back.",
        keywords=["how much cash can i carry abroad", "cash limit international flight india", "how much indian currency can i carry", "how much foreign currency can i bring to india", "currency declaration form",
                  "cdf form customs", "25000 rupees limit travel", "cash limit for nepal", "leftover foreign currency", "180 days surrender forex", "videsh kitna cash le ja sakte hai"],
        h1="How much cash can I carry abroad, or bring back?",
        lede=f"Up to ₹{d['inr']} in Indian notes, each way. Foreign notes have their own rules: a limit on what you can buy for the trip, and a customs form when you arrive with a lot. "
             "Enter what you will carry.",
        form=form, script="t/travel-cash.js", scripts=("t/eq-common.js",), data=R,
        example={"dir": "in", "place": "oth", "per": "res", "inr": "20000", "fx": "6000", "ret": "2026-12-20"},
        empty="Enter the rupees or the foreign notes you will carry.",
        out_title="Your travel money",
        assume="Limits are for one person. Foreign money is counted in US dollars or its equal. Forex cards and bank transfers are not cash and are not counted here.",
        small="Information, not advice. The customs officer decides at the airport. If you are over a limit, or not sure, say so and declare it.",
        next=[("train-ticket-refund-calculator", "Train ticket cancelled? Your refund", "en"),  # round-111
              ("gold-from-abroad-duty-checker", "Bringing gold or jewellery? Check it", "en"), ("lrs-tcs-tracker", "Money sent abroad this year, and the TCS on it")],
        sections=[
            ("The limits in one table", limits),
            ("A worked example", f"<p>Asha lives in India. She flies back from Singapore on 20 December 2026 with ₹20,000 and foreign notes worth US$6,000.</p>" + ui.bullets([
                f"Rupees: ₹20,000 is within ₹{d['inr']}.",
                f"Foreign notes: US$6,000 is above US${d['form_notes']}, so she goes to the <b>red channel</b> and fills the Currency Declaration Form. She may bring it all in; she only has to declare it.",
                f"She may keep US${d['keep']}. The other US$4,000 must be sold to a bank or money changer within {R['days']} days: by <b>18 June 2027</b>."])),
            ("How to declare", ui.steps([
                ("Coming to India", "Walk to the red channel. Tick the currency questions on the customs form and fill the Currency Declaration Form. You can also file it online up to three days before you land."),
                ("Leaving India", "Tell the customs officer at the airport before you go to security. If you brought the foreign money in earlier, show the form you got then."),
                ("Keep the papers", "Keep the stamped form and your money changer’s receipt. You may need them to sell the money, or to take it out again."),
                ("Over a limit?", "Do not carry it hoping it is missed. Change the plan before you travel: leave the extra in your bank, or use a forex card. Only the RBI can allow more rupees, and you must ask it first."),
            ])),
            ("Questions", ui.faq([
                ("Do two people get two limits?", "The rupee limit is for each person, for that person’s own money. Check each traveller here. Do not carry money for someone you do not know."),
                ("Can I pay cash for foreign notes?", f"Only when they cost less than ₹{d['cash_buy']} for the whole journey. From ₹{d['cash_buy']} up, pay by card, cheque or bank transfer."),
                ("Does money on a forex card count?", f"The RBI form counts notes and travellers’ cheques. The customs arrival form asks more widely about all foreign exchange above US${d['form_all']}. If your card takes you past that, tell the officer."),
                (f"What if the {R['days']} days have passed?", "Sell the money now. The RBI tells dealers not to refuse you only because the time is over. Foreign coins may be kept, in any amount."),
                ("The trip was cancelled. What about the foreign money I bought?", f"The same {R['days']} days run from the day you bought it."),
                ("I live abroad. Can I bring rupees by road or sea?", "The regulation gives the same rupee limit. But the RBI’s own questions page says a visitor may bring rupees only through an airport. Ask customs before you travel by land or sea."),
                ("What about the other country?", "It has its own limits and forms, which are not on this page. Check with its embassy or customs."),
                ("Will I pay tax on what I take abroad?", f"TCS may be collected when you buy a lot of foreign money in a year. {t('lrs-tcs-tracker', 'See the running total here')}."),
                ("Is anything I enter sent or saved?", "No. The sum is done on your device, and this page does not store it."),
            ])),
        ],
        sources=[REG, MD18, MD3, FAQ, CBR], verified=VERIFIED)]
