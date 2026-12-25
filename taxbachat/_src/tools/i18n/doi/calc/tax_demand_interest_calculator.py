"""Dogri page doi/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="टैक्स मंग पर ब्याज",
    title="टैक्स मंग ब्याज कैलकुलेटर (धारा 411), डोगरी च" + " | " + C.SITE_NAME,
    desc=f"मंग दा नोटिस (demand notice) मिलेआ? भरने दी {_N} दिनें दी आखरी तरीक, फ्ही म्हीने दा {_R} ब्याज, ते किस्तां जां ब्याज माफी कदूं मंगनी ऐ, दिक्खो।",
    blurb=f"मंग दे नोटिस दी आखरी तरीक, फ्ही म्हीने दा {_R} ब्याज, ते किस्तें ते माफी दे रस्ते।",
    h1="टैक्स मंग ब्याज कैलकुलेटर",
    lede="आमदन कर विभाग थमां मंग दा नोटिस (notice of demand) मिलेआ होऐ तां। रकम, नोटिस मिलने दी तरीक ते जेह्ड़ा भरेआ ऐ ओह् पाओ। भरने दी आखरी तरीक, फ्ही हर म्हीने दा ब्याज, ते किस्तां, मता समां जां ब्याज माफी कदूं मंगी सकदे ओ, दिक्खो।",
    small="1 अप्रैल 2026 थमां मिले मंग दे नोटिस आस्तै, आमदन कर अधिनियम, 2025 दे तैह्त। हर भुगतान नोटिस दी रकम चा घटदा ऐ, पैह्ले आह्ला पैह्लें। एह् इक कार्य-पत्रक (worksheet) ऐ: भरने आह्ली रकम ई-फाइलिंग पोर्टल पर दिक्खी मंग ऐ।" + " " + SHORT,
    secs=[("अधिनियम केह् आखदा ऐ", [
        f"नोटिस मिलने दे दिन थमां {_N} दिनें दे अंदर भरो, जां नोटिस च लिखी दी घट्ट मुद्दत च (धारा 411(1), परानी 220(1))।",
        f"फ्ही आखरी तरीक दे अगले दिन थमां भरने दे दिन तगर, हर म्हीने जां म्हीने दे हिस्से दा {_R} सादा ब्याज (धारा 411(3), परानी 220(2))। म्हीने दा हिस्सा पूरा म्हीना गिनेआ जंदा ऐ (नियम 269(b)), ते रकम {_RS} दे गुणज तगर थल्लै कीती जंदी ऐ (नियम 269(c))।",
        "केह्ड़ा म्हीना, एह् अधिनियम दा पाठ तैऽ नेईं करदा: एह् सफ़ा मुद्दत दे शुरू थमां म्हीने गिनदा ऐ, जिच्चर तुस कैलेंडर म्हीने नेईं चुनदे, ते दूए तरीके दा नतीजा बी दसदा ऐ। हर भुगतान नोटिस दी रकम चा घटदा ऐ, पैह्ले आह्ला पैह्लें; विभाग भुगतान गी टैक्स ते ब्याज च किʼयां बंडदा ऐ, एह् इत्थै पक्का नेईं।",
    ]), ("किस्तां, माफी ते अपील", [
        "मता समां जां किस्तां: आखरी तरीक शा पैह्लें टैक्स निर्धारण अधिकारी (Assessing Officer) गी अर्जी देओ (धारा 411(5))। फ्ही कोई किस्त छुट्टी तां बाकी पूरी रकम उसै दिन थमां चूक च (धारा 411(11))।",
        "ब्याज माफी: त्रै शर्तां होन तां अर्जी पर ब्याज घटाया जां माफ कीता जाई सकदा ऐ: भरने च सच्ची औखत, चिर तुंʼदे बस शा बाह्र, ते तुसें टैक्स निर्धारण ते वसूली च सहयोग कीता (धारा 411(7))। अर्जी मिलने दे म्हीने दे अंत थमां 12 म्हीनें दे अंदर हुक्म (धारा 411(8))।",
        "अपील कीती ऐ तां: अपील बकाया रौंह्दे विवादित रकम पर टैक्स निर्धारण अधिकारी तुसें गी चूककर्ता नेईं मन्नने दा फैसला करी सकदा ऐ (धारा 411(12)); इस कन्नै वसूली रुकदी ऐ, ब्याज नेईं। अपील च मंग घटी तां ब्याज बी घटदा ऐ ते मता भरेआ बापस मिलदा ऐ (धारा 411(6))। धारा 439 दे जुर्माने दी मंग पर अपील दे हुक्म दी तरीक तगर ब्याज नेईं (धारा 411(3)(b), वित्त अधिनियम, 2026)।",
        "1 अप्रैल 2026 शा पैह्लें मिलेआ नोटिस 1961 दे अधिनियम (धारा 220) च औंदा ऐ; उसदा हसाब इत्थै नेईं।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "छुए गे कैलेंडर म्हीने",
    "months from the start date": "शुरू दी तरीक थमां गिने म्हीने",
    "calendar months": "कैलेंडर म्हीनें",
    "months counted from the start date": "शुरू दी तरीक थमां गिने म्हीनें",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "म्हीने दे हिस्से गी कियां गिनो",
    "Each calendar month touched":
        "छुआ गेआ हर कैलेंडर म्हीना",
    "Months from the start date":
        "शुरू दी तरीक थमां म्हीने",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियम “every month or part of a month” आखदा ऐ, पर एह् नेईं जे केह्ड़ा म्हीना। कैलेंडर म्हीनें थमां उन्ना गै जां मता बनदा ऐ।",
    "The notice of demand":
        "मंग दा नोटिस",
    "Amount in the notice":
        "नोटिस दी रकम",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "मंग दे नोटिस च मंगेआ टैक्स, ब्याज जां जुर्माना",
    "Date the notice was served on you":
        "नोटिस तुसें गी मिलने दी तरीक",
    "The day you received it, not the date printed on it":
        "जिस दिन मिलेआ, उस पर छपी दी तरीक नेईं",
    "Days allowed to pay":
        "भरने आस्तै दित्ते दिन",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"खाल्ली छोड़ो तां {_N}। घट्ट मुद्दत तां गै पाओ जेकर नोटिस च दित्ती दी होऐ",
    "What you have paid":
        "तुसें केह् भरेआ",
    "Paid on":
        "भरने दी तरीक",
    "Blank if nothing is paid yet":
        "अजें किश नेईं भरेआ तां खाल्ली छोड़ो",
    "Blank if nothing more was paid":
        "होर किश नेईं भरेआ तां खाल्ली छोड़ो",
    "Work out interest up to":
        "इस तरीक तगर ब्याज कड्ढो",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "बाकी रकम आस्तै: जिस दिन भरने दा इरादा ऐ। खाल्ली छोड़ो तां अज्ज",
    "Appeal, and counting months":
        "अपील, ते म्हीने किʼयां गिनने",
    "Have you filed an appeal against this demand?":
        "केह् तुसें इस मंग दे खलाफ अपील कीती दी ऐ?",
    "Interest on this demand":
        "इस मंग पर ब्याज",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ब्याज दिक्खने आस्तै नोटिस दी रकम ते उसदे मिलने दी तरीक पाओ।",
    "Understand the notice":
        "नोटिस गी समझो",
    "Check a 143(1) intimation":
        "143(1) दी सूचना जांचो",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दरां लोड नेईं होइयां। सफा परतियै खोलो।",
    "Enter the amount in the notice and the date it was served on you.":
        "नोटिस दी रकम ते उसदे तुसें गी मिलने दी तरीक पाओ।",
    "The amount can’t be below zero.":
        "रकम शून्य शा घट्ट नेईं होई सकदी।",
    "A payment can’t be below zero.":
        "भुगतान शून्य शा घट्ट नेईं होई सकदा।",
    "Each payment needs both an amount and the date it was paid.":
        "हर भुगतान दी रकम ते भरने दी तरीक, दोऐ चाहिदियां न।",
    "A payment can’t be dated before the notice was served.":
        "भुगतान दी तरीक नोटिस मिलने शा पैह्लें दी नेईं होई सकदी।",
    "The payments add up to more than the amount in the notice.":
        "भुगतानें दा जोड़ नोटिस दी रकम शा मता ऐ।",
    "The date to work out interest up to can’t be before the notice was served.":
        "जिस तरीक तगर ब्याज कड्ढना ऐ, ओह् नोटिस मिलने शा पैह्लें दी नेईं होई सकदी।",
    "As you entered":
        "जिʼयां तुसें पाया",
    "Last date to pay, section 411(1)":
        "भरने दी आखरी तरीक, धारा 411(1)",
    "Paid by the last date: no interest":
        "आखरी तरीक तगर भरेआ: कोई ब्याज नेईं",
    "Interest in all, section 411(3)":
        "कुल ब्याज, धारा 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>अपील कीती दी ऐ।</b> अपील बकाया रौंह्दे विवादित रकम पर टैक्स निर्धारण अधिकारी तुसें गी चूककर्ता नेईं मन्नने दा फैसला करी सकदा ऐ (धारा 411(12))। इस कन्नै वसूली रुकदी ऐ, पर ब्याज नेईं रुकदा। अपील च मंग घटी तां ब्याज बी घटग ते मता भरेआ बापस मिलग (धारा 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "एह् मंग धारा 439 दे जुर्माने दी ऐ तां अपील दे हुक्म दी तरीक तगर कोई ब्याज नेईं लगदा (धारा 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>माफी।</b> एह् ब्याज भरने च सच्ची औखत होऐ, चिर तुंʼदे बस शा बाह्र रेहा होऐ, ते तुसें टैक्स निर्धारण ते वसूली च सहयोग कीता होऐ, तां इसगी घटाने जां माफ करने दी अर्जी देई सकदे ओ (धारा 411(7))।",
    "No interest on these dates.":
        "इनें तरीकें पर कोई ब्याज नेईं।",
    "No interest <em>on these dates</em>":
        "<em>इनें तरीकें पर</em> कोई ब्याज नेईं",
    "No interest on these dates": "इनें तरीकें पर कोई ब्याज नेईं",
    "Last date to pay":
        "भरने दी आखरी तरीक",
    "Interest starts":
        "ब्याज शुरू",
    "Paid":
        "भरेआ गेआ",
    "Still unpaid":
        "अजें बाकी",
    "Interest":
        "ब्याज",
    "Total with the unpaid amount":
        "बाकी रकम समेत कुल",
    "Step":
        "कदम",
    "How":
        "किʼयां",
    "Amount":
        "रकम",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "भुगतान $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ब्याज: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "भरने दी आखरी तरीक: $1। म्हीने गिनने दा तरीका: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "एह् आमदन कर अधिनियम, 2025 दे तैह्त $1 थमां मिले नोटिस आस्तै ऐ। पैह्ले दे नोटिस पर उस तरीक शा पैह्लें दे समें आस्तै 1961 दा अधिनियम (धारा 220) लागू ऐ।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "भरने आस्तै दित्ते दिन $1 शा मते नेईं होई सकदे (धारा 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 थमां $1 दिन, जिस दिन नोटिस मिलेआ"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 गी $1 भरे"),
    (r"^Still unpaid: " + A + r"$",
     "अजें बाकी: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 गी आखरी तरीक नेईं लंघी: कोई ब्याज नेईं"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 थमां $2 तगर: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>गिनने दा दूआ तरीका।</b> $1 कन्नै ब्याज $3 दी थाह्र $2 बनदा ऐ। अधिनियम एह् नेईं दसदा जे केह्ड़ा म्हीना मतलब ऐ।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ब्याज कड्ढने शा पैह्लें हर रकम $1 दे गुणज तगर थल्लै कीती गेई (नियम 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>मता समां जां किस्तां चाहिदियां न?</b> $1 शा पैह्लें टैक्स निर्धारण अधिकारी (Assessing Officer) गी अर्जी देओ (धारा 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>आखरी तरीक लंघी गेई।</b> बाकी रकम पर हर म्हीने $1 ब्याज चलदा ऐ, ते तुसें गी चूककर्ता (in default) मन्नेआ जंदा ऐ (धारा 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "टैक्स मंग पर ब्याज: $2 दे नोटिस पर $1, भरने दी आखरी तरीक $3। TaxBachat पर कड्ढेआ गेआ; सलाह् नेईं।"),
]
