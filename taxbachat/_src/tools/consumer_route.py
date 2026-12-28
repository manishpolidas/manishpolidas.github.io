"""Consumer complaint: seller, helpline 1915, then which commission, the fee, the last day, papers and a note (round 111 I29, English only).
Script: static/t/consumer-route.js, after eq-common.js (dates). Tests: tests/consumer_route.json. CSS prefix: cc-.
Banks, investments and builders have their own pages (bank-complaint-escalation, investment-complaint-route, builder-delay-interest-calculator); this one links to them.

Consumer Protection Act, 2019 (35 of 2019), India Code item 1b6c1754-47b1-411e-9607-1712a9caf368, read on 28 December 2026:
  2(7): a buyer or user, not one "who obtains such goods for resale or for any commercial purpose"; Explanation (a): not "goods bought and used by him exclusively for
    the purpose of earning his livelihood, by means of self-employment". 2(5)(vi), (vii): the legal heir; a minor's parent. 2(6): defect, deficiency, price above the
    printed or agreed price, unfair trade practice. 2(42): not "any service free of charge or under a contract of personal service"; includes banking, insurance, transport.
  34(2)(d), 47(4)(d): may be filed where "the complainant resides or personally works for gain". 35(1) proviso: electronically. 38(7) through PIB 1786342: 3 months from
    the notice, 5 with testing, as an "endeavour".
  69(1): "shall not admit a complaint unless it is filed within two years from the date on which the cause of action has arisen"; 69(2): "sufficient cause", reasons recorded.
  100: "in addition to and not in derogation of" other laws. 34(1), 47(1), 58(1) print the older limits of 1 crore and 10 crore, with power to prescribe others.
www.pib.gov.in, read the same day:
  1786342 (30 December 2021), Jurisdiction Rules, 2021: price paid up to 50 lakh District; above that up to 2 crore State; above 2 crore National. 1847881 (3 August 2022) repeats
    them, and "no fees is required for registering cases ... upto 5 lakhs". We looked for a later change and found none.
  2245074 (25 March 2026): "calling 1915 or through the NCH mobile app"; "File a complaint before the appropriate Consumer Commission through the e-Jagriti portal".
  Note 156671 (23 December 2025): helpline in 17 languages, WhatsApp, SMS, email, app, web; "seek pre-litigation remedies"; e-Jagriti takes fee payments.
NOT read (network refused): e-jagriti.gov.in, consumerhelpline.gov.in, the 2020 rules with the fee above 5 lakh. The page gives no fee above 5 lakh."""
from tools.bank_complaint import SLUG as BANK
from tools.builder_delay import SLUG as BUILD
from tools.invest_complaint import SLUG as INVEST

SLUG = "consumer-complaint-route"
VERIFIED = "2026-12-28"

# dist, state: the most a buyer paid for each commission (2021 Rules). free: no fee up to this. months: time limit. near: days left at which to stop waiting. reply: our own suggestion.
RULE = dict(dist=5000000, state=20000000, free=500000, months=24, near=60, reply=15)

P = "https://www.pib.gov.in/PressReleasePage.aspx?PRID="
SRC = [("India Code: Consumer Protection Act, 2019, sections 2, 34, 35, 47, 58, 69 and 100", "https://indiacode.gov.in/items/1b6c1754-47b1-411e-9607-1712a9caf368"),
       ("Press Information Bureau: which commission for which amount, rules of 30 December 2021", P + "1786342"),
       ("Press Information Bureau: reply in Parliament on commissions and the fee, 3 August 2022", P + "1847881"),
       ("Press Information Bureau: helpline 1915 and the e-Jagriti portal, 25 March 2026", P + "2245074"),
       ("Press Information Bureau: National Consumer Day note, 23 December 2025", "https://www.pib.gov.in/PressNoteDetails.aspx?NoteId=156671&ModuleId=3&reg=6&lang=1")]

CSS = (".cc-m{width:100%;font:inherit;min-height:18em}.cc-l{margin:6px 0 0;padding-inline-start:20px}.cc-l li{margin:4px 0}"
       ".tt.cc-t th,.tt.cc-t td{text-align:start;white-space:normal}")


def tools(ui):
    fs, sel, fld, t = ui.fs, ui.sel, ui.fld, ui.tool
    form = fs("What happened",
              sel("kind", "The problem", [("goods", "Product is faulty or not as shown"), ("svc", "Service was bad or not given"), ("refund", "Paid, but no delivery or refund"), ("price", "Charged more than the printed or agreed price"),
                                          ("bank", "Bank, card or loan"), ("ins", "Insurance"), ("inv", "Shares, mutual fund or broker"), ("home", "Builder or flat")])
              + fld("paid", "Price you paid", "Not what you want back", "18,000")
              + ui.date("d", "Date the problem began", "Such as the day it broke, or the day they said no")
              + sel("use", "What did you buy it for?", [("me", "Myself or my family"), ("self", "My own small work, to earn my living"), ("biz", "A business, or to sell again")])
              + sel("stage", "What have you done so far?", [("new", "Nothing yet"), ("told", "Complained to the seller"), ("nch", "Called the helpline 1915 too")]))
    return [dict(
        slug=SLUG, group="money", also=["family"], order=52, who=["salaried", "student", "senior"],
        name="Consumer complaint: where do I go?",
        title="How to file a consumer complaint online",
        blurb="Seller not fixing it or refunding you? See the next step, which consumer commission, the fee, your last day, and a note to copy.",
        desc="Seller won’t fix it or refund you? See whether to call 1915 or go to a consumer commission, which one, the fee, your last day, and a note to copy.",
        keywords=["how to file consumer complaint online", "consumer court complaint", "consumer helpline 1915", "e-jagriti", "edaakhil", "consumer commission fee", "consumer court time limit",
                  "refund not given by seller", "defective product complaint", "consumer forum", "grahak shikayat kaise kare", "national consumer helpline"],
        h1="How do I file a consumer complaint?",
        lede="Go in order: the seller, then the free helpline 1915, then a consumer commission (often called consumer court). Tell us the price and the date. You see your next step, where to file, "
             "the fee, your last day, and a note you can copy.",
        form=form, script="t/consumer-route.js", scripts=("t/eq-common.js",), css=CSS, data=RULE, layout="stack",
        example={"kind": "goods", "paid": "18000", "d": "2026-10-05", "use": "me", "stage": "told"},
        empty="Enter the price you paid.", out_title="Your next step",
        next=[(BANK, "Complaint about a bank? The RBI Ombudsman is free", "en"),
              (INVEST, "Shares, fund or broker? Your route", "en"),
              (BUILD, "Flat late? The interest the builder owes", "en"),
              ("restaurant-bill-gst-checker", "Wrong charge on a restaurant bill? Check it", "en"),
              ("train-ticket-refund-calculator", "Train ticket cancelled? Your refund", "en"),
              ("health-claim-shortfall-calculator", "Health insurance paid less? See why", "en"),
              ("tax-message-scam-checker", "Got a message offering your money back? Check it", "en")],
        assume="The limits by price are from the rules of December 2021 and the free limit is as told to Parliament in August 2022. We found no later change on 28 December 2026. The commission decides if your case fits.",
        small="Information, not legal advice. Not connected with the consumer helpline, e-Jagriti or any commission.",
        sections=[
            ("The three steps", ui.steps([
                ("The seller", f"Write, do not only call. Say what went wrong and what you want. Giving {RULE['reply']} days is our suggestion, not a legal rule."),
                ("The helpline, 1915", "It is run by the government, free, and works in 17 languages. You can also use its app, website, WhatsApp or SMS. It asks the company to settle. It can’t order it to."),
                ("The commission", "It can order the seller. File on the e-Jagriti website, or on paper. The Act lets you file where you live or work, even if the seller is far away.")])
             + "<p>We found nothing in the Act that makes the first two steps a must. They are often quicker. But they do not stop the two-year clock, as far as we could find.</p>"),
            ("Which commission, and the fee", ui.table(["Price you paid", "Where", "Fee"], [
                ["Up to ₹5 lakh", "District Commission", "Nothing"],
                ["Above ₹5 lakh, up to ₹50 lakh", "District Commission", "A fee applies. The website shows it"],
                ["Above ₹50 lakh, up to ₹2 crore", "State Commission", "A fee applies"],
                ["Above ₹2 crore", "National Commission", "A fee applies"]], "cc-t")
             + "<p>What counts is the price you paid, not the money you are asking for. The Act still prints older limits of ₹1 crore and ₹10 crore. The 2021 rules replaced them.</p>"),
            ("A worked example", "<p>Anil buys a washing machine for ₹18,000. It stops on 5 October 2026. The shop does not reply.</p>" + ui.bullets([
                "He has written to the shop, so the next step is a call to 1915.",
                "If that fails, he files in the District Commission of his own district.",
                "The price is under ₹5 lakh, so there is no fee.",
                "His last day is 5 October 2028. He should not wait that long."])),
            ("Papers to keep", ui.table(["Problem", "Keep"], [
                ["Any", "Bill, proof of payment, your messages and their replies, the helpline’s complaint number"],
                ["Faulty product", "Photos or video, warranty card, job sheets from the service centre. Do not throw the product away: it may be tested"],
                ["Bad service", "The booking or contract, what was promised, dates and names"],
                ["No delivery or refund", "Order page, delivery status, the seller’s refund rules, bank statement line"],
                ["Overcharging", "Photo of the printed price or price list, and the bill"]], "cc-t")),
            ("When it does not fit", ui.bullets([
                "Things bought to sell again, or for a business. But goods you use yourself to earn your living count.",
                "A service that was fully free.",
                "Work done by your own employee under a contract of personal service.",
                "A tax demand or a government fine is not a purchase."])),
            ("Questions", ui.faq([
                ("Can I still file after two years?", "Only if you show a good reason for the delay, and the commission records why it accepts it. Do not count on it."),
                ("Do I need a lawyer?", "The Act lets the consumer file the complaint. For a big or complex case, talk to one. This page can’t judge your case."),
                ("How long does it take?", "The Act’s aim is 3 months from the day the seller gets the notice, or 5 months if a product must be tested. It is an aim, and many cases take longer."),
                ("Can I go to both the RBI Ombudsman and a commission?", "The Act says it adds to other laws. But the Ombudsman may refuse a case that is already in a court or commission. " + t(BANK, "Check that first") + "."),
                ("The buyer has died. Who can complain?", "The legal heir can. For a child, a parent or guardian can."),
                ("I bought it online. Does it count?", "Yes. The Act covers online purchases."),
                ("Is there a fake helpline problem?", "Dial 1915 yourself. Do not use a “customer care” number from a search. Nobody needs your OTP, or a fee by UPI, to register a complaint."),
                ("Is anything I type sent?", "No. The note is made in your browser."),
            ])),
        ],
        sources=SRC, verified=VERIFIED,
    )]
