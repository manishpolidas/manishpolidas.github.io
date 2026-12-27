"""Before-you-pay checker: before a big purchase or a payment abroad, what TCS is added and how to get it back,
whether the deal needs your PAN, whether cash is allowed, and whether the bank, registrar or seller reports it.
Script: static/t/before-pay.js (TCS from static/t/tds-tcs.js, loaded first: TB.TCS). Tests: tests/before_pay.json.
CSS prefix: bp-. English only (round 66).

No figure is typed here: they come from the tools that already read the law.
  - TCS: the rates and the ₹10 lakh LRS limit of static/t/tds-tcs.js (section 394(1) Table of the Income-tax Act,
    2025, Gazette pages 417 and 418, Sl. Nos. 6, 7 and 8, as amended by the Finance Act, 2026, section 85: "against Sl.
    No. 7, in column D, in clause (a), for the figure and symbol “5%”, the figure and symbol “2%” shall be substituted"
    and "against Sl. No. 8, in column D, for clauses (a) and (b), the figure and symbol “2%” shall be substituted").
    Section 394(4)(b): no TCS on a remittance that "is a loan obtained from any financial institution ... for the
    purpose of pursuing any education". The Table has no item for jewellery, bullion or immovable property.
  - PAN: rule 159(1) of the Income-tax Rules, 2026, items 8, 11 and 16 (tools/pan_quoting.py TXN and LAW).
  - Cash: sections 185 and 186 of the Act (tools/cash_rules.py LAW).
  - Reporting: rule 237 Table, items 4, 8, 9 and 12 (tools/sft_report.py ITEMS).
"""
from tools import cash_rules, pan_quoting, sft_report

VERIFIED = "2026-12-26"
ACT = ("Income-tax Act, 2025, Gazette of India (Extraordinary, Part II, Section 1): section 394 (Gazette pages 417 and "
       "418), sections 185 and 186 (e-Gazette)", "https://egazette.gov.in/WriteReadData/2025/265620.pdf")
FA26 = ("Finance Act, 2026, section 85: amendment of the section 394(1) Table (TCS rates) (e-Gazette)",
        "https://egazette.gov.in/WriteReadData/2026/271439.pdf")

PAN_BY = {t[0]: dict(sl=t[1], thr=t[3], lim=t[4], who=t[5]) for t in pan_quoting.TXN}
SFT_BY = {i[0]: dict(item=i[1], what=i[2], lim=i[3], who=i[5], flags=i[6]) for i in sft_report.ITEMS}

# What you are paying for: key, label, TCS kind in tds-tcs.js ("" for none), rule 159 item key ("" for none),
# cash rule ("recv": section 186, "take": section 185 for a property advance, "" for a bank payment), reporting items.
BUYS = [
    ("tour", "An overseas tour package bought in India", "tour", "goods", "recv", ["fx", "cco"]),
    ("lrs", "Sending money abroad: a gift, family support, travel or a deposit", "oth", "", "", ["fx"]),
    ("fstock", "Buying foreign shares or funds through the LRS", "oth", "", "", ["fx"]),
    ("edu", "Fees and living costs for study abroad, from your own money", "edu", "", "", ["fx"]),
    ("eduloan", "Study abroad, paid from an education loan from a bank or financial institution", "loan", "", "", ["fx"]),
    ("med", "Medical treatment abroad", "edu", "", "", ["fx"]),
    ("car", "A car or other motor vehicle", "car", "car", "recv", ["cash", "cco"]),
    ("gold", "Gold, silver or jewellery", "", "goods", "recv", ["cash", "cco"]),
    ("prop", "A house, flat or land", "", "prop", "take", ["prop"]),
    ("big", "Any other large purchase (furniture, electronics, a wedding, a hospital bill)", "", "goods", "recv",
     ["cash", "cco"]),
]

CSS = (".bp-k[hidden]{display:none!important}.bp-l{margin:8px 0 0;padding-inline-start:20px}.bp-l li{margin:4px 0}"
       ".bp-t th,.bp-t td{white-space:normal;text-align:start}")


def tools(ui):
    fld, fs, seg, sel, tool = ui.fld, ui.fs, ui.seg, ui.sel, ui.tool
    lrs_keys = " ".join(b[0] for b in BUYS if b[2] in ("oth", "edu"))
    form = (
        fs("The purchase",
           sel("buy", "What are you paying for?", [(b[0], b[1]) for b in BUYS], pick="tour")
           + fld("amt", "Amount", "What you are about to pay, in rupees", "5,00,000")
           + f'<div class="bp-k" data-k="{lrs_keys}">'
           + fld("prior", "Sent abroad earlier this financial year under the LRS",
                 "Education, medical and other remittances since 1 April, not tour packages or loan-funded study", "0")
           + "</div>"
           + seg("mode", "How do you plan to pay?", [("bank", "Bank transfer, card, UPI or cheque"), ("cash", "Cash")])
           + seg("pan", "Do you have a PAN linked to Aadhaar?", [("y", "Yes"), ("n", "No, or it is inoperative")]))
    )
    rows = [[b[1], "Yes" if b[2] and b[2] != "loan" else "Nil (loan)" if b[2] == "loan" else "None in section 394",
             f"Item {PAN_BY[b[3]]['sl']}" if b[3] else "Not in rule 159 (the bank asks under its own rules)",
             {"recv": "Seller cannot take it (section 186)", "take": "Advance cannot be taken (section 185)"}.get(b[4], "Paid through a bank"),
             ", ".join(f"item {SFT_BY[k]['item']}" for k in b[5])] for b in BUYS]
    table = ui.table(["Purchase", "TCS", "PAN (rule 159)", "Big cash payment", "Reported (rule 237)"], rows, "bp-t")

    t = dict(
        slug="before-you-pay-checker", group="money", also=["invest", "family"], order=45,
        name="Before-you-pay checker",
        blurb="About to book a foreign trip, send money abroad, buy a car, gold or a home? See the TCS, whether PAN is "
              "needed, the cash limits and who reports it.",
        keywords=["before you pay", "tcs", "lrs", "foreign trip tcs", "tour package tcs", "car tcs", "gold pan",
                  "jewellery cash limit", "property cash", "foreign stocks tcs", "education abroad tcs", "sft",
                  "high value transaction", "pay in cash", "big purchase tax"],
        h1="Before-you-pay checker: TCS, PAN, cash limits and reporting for a big purchase",
        lede="Before you book a tour abroad, send money overseas, or buy a car, gold or a house, check four things: the "
             "TCS added to the bill and how you get it back, whether you must give your PAN, whether paying in cash is "
             "allowed, and whether the deal is reported to the Income Tax Department.",
        desc="TCS and how to claim it, PAN, cash limits and reporting before a foreign trip, LRS remittance, car, gold "
             "or home.",
        form=form, script="t/before-pay.js", scripts=["t/tds-tcs.js"], css=CSS,
        data=dict(buys=[dict(k=b[0], label=b[1], tcs=b[2], pan=b[3], cash=b[4], sft=b[5]) for b in BUYS],
                  pan={k: PAN_BY[k] for k in ("goods", "car", "prop")}, panlaw=pan_quoting.LAW,
                  cash=cash_rules.LAW, sft={k: SFT_BY[k] for k in ("fx", "cco", "cash", "prop")}),
        example={"buy": "tour", "amt": "500000", "mode": "bank", "pan": "y"},
        empty="Pick the purchase and enter the amount.",
        out_title="Before you pay, tax year 2026-27",
        assume="TCS rates for tax year 2026-27 from the TCS calculator (section 394, as amended by the Finance Act, "
               "2026); PAN from rule 159, cash from sections 185 and 186, reporting from rule 237. It does not cover "
               "GST, stamp duty, the TDS a home buyer deducts, foreign exchange (FEMA) limits, or a bank’s own KYC.",
        small="Information, not advice. A seller, bank or registrar may ask for more than the law lists.",
        sections=[
            ("At a glance", table + "<p>“Reported” means the bank, registrar, card issuer or seller sends a statement "
             "of financial transaction when your total crosses its level; it then shows in your Annual Information "
             f"Statement (AIS). The levels are on the {tool('high-value-transaction-report-checker', 'high-value transaction report checker')}.</p>"),
            ("Getting TCS back", ui.bullets([
                "TCS is not an extra tax. It is credited against your PAN and shows in Form 26AS and your AIS.",
                "Salaried: you can ask your employer to count it against the TDS on your salary for the rest of the year, "
                "with the collector’s certificate.",
                "Everyone: claim it in your return; it is set against your tax and any excess is refunded.",
                f"The {tool('tcs-calculator', 'TCS calculator')} shows the working and the refund.",
            ])),
            ("The best way to pay", ui.bullets([
                "Pay through a bank: transfer, card, UPI or cheque. A big cash payment is blocked for the seller and "
                "leaves you without a trail to explain where the money came from.",
                "Send money abroad under the LRS through one bank and keep its TCS certificate. The ₹10 lakh limit is "
                "per person for the year, added up across education, medical and other purposes.",
                "Book an overseas tour package and you pay TCS from the first rupee; a flight and hotel booked "
                "separately abroad are not a tour package bought in India, but card spends abroad can be reported.",
                "For study abroad, a loan from a bank or financial institution means no TCS on the part paid from the "
                "loan (section 394(4)(b)). Keep the sanction letter.",
                "Keep the bill, the TCS certificate and the bank statement: they answer any question in your AIS.",
            ])),
            ("Questions", ui.faq([
                ("Is there TCS on gold or jewellery?", "The section 394 Table of the Income-tax Act, 2025 has no item "
                 "for jewellery or bullion, so this page shows none. The seller still needs your PAN above the rule 159 "
                 "level and cannot take ₹2 lakh or more in cash."),
                ("Does buying a house have TCS?", "No. The buyer deducts TDS from the price instead, which this page "
                 f"does not work out: see the {tool('property-buyer-checklist', 'property buyer checklist')}."),
                ("I bought foreign shares. Is there anything else?", "Foreign assets are shown in your return, and the "
                 f"tax on their gains is on the {tool('foreign-shares-tax-calculator', 'foreign shares tax calculator')}."),
            ])),
        ],
        next=[("tcs-calculator", "Work out the TCS and the refund in detail"), ("lrs-tcs-tracker", "Track several remittances across banks", "en"),  # round-68 lrs-tcs-tracker
              ("credit-card-reward-calculator", "Paying by card? Rewards against fees", "en"),  # round-66 credit card link
             
              ("pan-quoting-checker", "Every transaction that needs your PAN", "en"),
              ("future-sale-proof-file", "Bought a flat, gold or shares? Keep a sale proof file", "en"),  # round-67 future-sale-proof-file
              ("cash-rules-checker", "Can you pay or receive it in cash?", "en"),
              ("high-value-transaction-report-checker", "Which transactions are reported", "en")],
        sources=[ACT, FA26, ("Income-tax Rules, 2026 (G.S.R. 198(E), 20 March 2026): rules 159 (PAN), 237 (reporting) and the cash rules cited on the cash rules checker (Income Tax Department)", pan_quoting.RULES[1])], verified=VERIFIED,
    )
    return [t]
