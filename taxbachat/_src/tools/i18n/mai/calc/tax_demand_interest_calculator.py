"""Maithili page mai/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="कर मांग पर सूद",
    title="कर मांग सूद कैलकुलेटर (धारा 411), मैथिलीमे" + " | " + C.SITE_NAME,
    desc=f"मांगक नोटिस (demand notice) भेटल? भरबाक {_N} दिनक अंतिम तारीख, ओकर बाद मासमे {_R} सूद, आ किस्त वा सूद माफी कखन मांगी, देखू।",
    blurb=f"मांगक नोटिसक अंतिम तारीख, ओकर बाद मासमे {_R} सूद, आ किस्त आ माफीक बाट।",
    h1="कर मांग सूद कैलकुलेटर",
    lede="आयकर विभागसँ मांगक नोटिस (notice of demand) भेटल होअय तँ। रकम, नोटिस भेटबाक तारीख आ जे भरलहुँ से भरू। भरबाक अंतिम तारीख, ओकर बाद सभ मासक सूद, आ किस्त, बेसी समय वा सूद माफी कखन मांगि सकैत छी, देखू।",
    small="1 अप्रैल 2026 सँ भेटल मांगक नोटिसक लेल, आयकर अधिनियम, 2025 क अंतर्गत। सभ भुगतान नोटिसक रकमसँ घटैत अछि, पहिलुका पहिने। ई एकटा कार्य-पत्रक (worksheet) अछि: भरबाक रकम ई-फाइलिंग पोर्टल पर देखाओल मांग अछि।" + " " + SHORT,
    secs=[("अधिनियम की कहैत अछि", [
        f"नोटिस भेटबाक दिनसँ {_N} दिनक भीतर भरू, वा नोटिसमे लिखल छोट अवधिमे (धारा 411(1), पुरान 220(1))।",
        f"ओकर बाद अंतिम तारीखक अगिला दिनसँ भरबाक दिन धरि, सभ मास वा मासक हिस्साक {_R} साधारण सूद (धारा 411(3), पुरान 220(2))। मासक हिस्सा पूरा मास गनल जाइत अछि (नियम 269(b)), आ रकम {_RS} क गुणज धरि नीचाँ कएल जाइत अछि (नियम 269(c))।",
        "कोन मास, से अधिनियमक पाठ तय नहि करैत अछि: ई पन्ना अवधिक शुरुआतसँ मास गनैत अछि, जा धरि अहाँ कैलेंडर मास नहि चुनी, आ दोसर तरीकाक नतीजा सेहो देखबैत अछि। सभ भुगतान नोटिसक रकमसँ घटैत अछि, पहिलुका पहिने; विभाग भुगतानकेँ कर आ सूदमे कोना बँटैत अछि, से एतय पक्का नहि।",
    ]), ("किस्त, माफी आ अपील", [
        "बेसी समय वा किस्त: अंतिम तारीखसँ पहिने कर निर्धारण अधिकारी (Assessing Officer) केँ आवेदन करू (धारा 411(5))। फेर कोनो किस्त छुटल तँ बाँचल पूरा रकम ओहि दिनसँ चूकमे (धारा 411(11))।",
        "सूद माफी: तीनू शर्त होअय तँ आवेदन पर सूद घटाओल वा माफ कएल जा सकैत अछि: भरबामे सच्चा कठिनाइ, देरी अहाँक बससँ बाहर, आ अहाँ कर निर्धारण आ वसूलीमे सहयोग कएलहुँ (धारा 411(7))। आवेदन भेटबाक मासक अंतसँ 12 मासक भीतर आदेश (धारा 411(8))।",
        "अपील कएने छी तँ: अपील लंबित रहैत विवादित रकम पर कर निर्धारण अधिकारी अहाँकेँ चूककर्ता नहि मानबाक निर्णय क' सकैत छथि (धारा 411(12)); एहिसँ वसूली रुकैत अछि, सूद नहि। अपीलमे मांग घटल तँ सूद सेहो घटैत अछि आ बेसी भरल घुरि अबैत अछि (धारा 411(6))। धारा 439 क जुर्मानाक मांग पर अपीलक आदेशक तारीख धरि सूद नहि (धारा 411(3)(b), वित्त अधिनियम, 2026)।",
        "1 अप्रैल 2026 सँ पहिने भेटल नोटिस 1961 क अधिनियम (धारा 220) मे अबैत अछि; ओकर हिसाब एतय नहि।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "छुअल गेल कैलेंडर मास",
    "months from the start date": "शुरुआतक तारीखसँ गनल मास",
    "calendar months": "कैलेंडर मास",
    "months counted from the start date": "शुरुआतक तारीखसँ गनल मास",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "मासक भाग केँ कोना गनी",
    "Each calendar month touched":
        "छुअल गेल प्रत्येक कैलेंडर मास",
    "Months from the start date":
        "शुरुआतक तारीखसँ मास",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियम “every month or part of a month” कहैत अछि, मुदा ई नहि जे कोन मास। कैलेंडर माससँ ओतबे वा बेसी बनैत अछि।",
    "The notice of demand":
        "मांगक नोटिस",
    "Amount in the notice":
        "नोटिसक रकम",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "मांगक नोटिसमे मांगल कर, सूद वा जुर्माना",
    "Date the notice was served on you":
        "नोटिस अहाँकेँ भेटबाक तारीख",
    "The day you received it, not the date printed on it":
        "जाहि दिन भेटल, ओहि पर छपल तारीख नहि",
    "Days allowed to pay":
        "भरबाक लेल देल दिन",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"खाली छोड़ू तँ {_N}। छोट अवधि तखने भरू जखन नोटिसमे देल होअय",
    "What you have paid":
        "अहाँ की भरलहुँ",
    "Paid on":
        "भरबाक तारीख",
    "Blank if nothing is paid yet":
        "एखन धरि किछु नहि भरलहुँ तँ खाली छोड़ू",
    "Blank if nothing more was paid":
        "आर किछु नहि भरलहुँ तँ खाली छोड़ू",
    "Work out interest up to":
        "एहि तारीख धरि सूद निकालू",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "बाँचल रकमक लेल: जाहि दिन भरबाक इरादा अछि। खाली छोड़ू तँ आइ",
    "Appeal, and counting months":
        "अपील, आ मास कोना गनी",
    "Have you filed an appeal against this demand?":
        "की अहाँ एहि मांगक विरुद्ध अपील कएने छी?",
    "Interest on this demand":
        "एहि मांग पर सूद",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "सूद देखबाक लेल नोटिसक रकम आ ओकर भेटबाक तारीख भरू।",
    "Understand the notice":
        "नोटिसकेँ बुझू",
    "Check a 143(1) intimation":
        "143(1) क सूचना जाँचू",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दर लोड नहि भेल। पन्ना फेरसँ खोलू।",
    "Enter the amount in the notice and the date it was served on you.":
        "नोटिसक रकम आ ओकर अहाँकेँ भेटबाक तारीख भरू।",
    "The amount can’t be below zero.":
        "रकम शून्यसँ कम नहि भ' सकैत अछि।",
    "A payment can’t be below zero.":
        "भुगतान शून्यसँ कम नहि भ' सकैत अछि।",
    "Each payment needs both an amount and the date it was paid.":
        "सभ भुगतानक रकम आ भरबाक तारीख, दुनू चाही।",
    "A payment can’t be dated before the notice was served.":
        "भुगतानक तारीख नोटिस भेटबासँ पहिनेक नहि भ' सकैत अछि।",
    "The payments add up to more than the amount in the notice.":
        "भुगतान सभक जोड़ नोटिसक रकमसँ बेसी अछि।",
    "The date to work out interest up to can’t be before the notice was served.":
        "जाहि तारीख धरि सूद निकालबाक अछि, से नोटिस भेटबासँ पहिनेक नहि भ' सकैत अछि।",
    "As you entered":
        "जेना अहाँ भरलहुँ",
    "Last date to pay, section 411(1)":
        "भरबाक अंतिम तारीख, धारा 411(1)",
    "Paid by the last date: no interest":
        "अंतिम तारीख धरि भरल: कोनो सूद नहि",
    "Interest in all, section 411(3)":
        "कुल सूद, धारा 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>अपील कएने छी।</b> अपील लंबित रहैत विवादित रकम पर कर निर्धारण अधिकारी अहाँकेँ चूककर्ता नहि मानबाक निर्णय क' सकैत छथि (धारा 411(12))। एहिसँ वसूली रुकैत अछि, मुदा सूद नहि रुकैत अछि। अपीलमे मांग घटल तँ सूद सेहो घटत आ बेसी भरल घुरि आओत (धारा 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ई मांग धारा 439 क जुर्मानाक अछि तँ अपीलक आदेशक तारीख धरि कोनो सूद नहि लगैत अछि (धारा 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>माफी।</b> ई सूद भरबामे सच्चा कठिनाइ होअय, देरी अहाँक बससँ बाहर रहल होअय, आ अहाँ कर निर्धारण आ वसूलीमे सहयोग कएने होइ, तँ एकरा घटएबाक वा माफ करबाक आवेदन क' सकैत छी (धारा 411(7))।",
    "No interest on these dates.":
        "एहि तारीख सभ पर कोनो सूद नहि।",
    "No interest <em>on these dates</em>":
        "<em>एहि तारीख सभ पर</em> कोनो सूद नहि",
    "No interest on these dates": "एहि तारीख सभ पर कोनो सूद नहि",
    "Last date to pay":
        "भरबाक अंतिम तारीख",
    "Interest starts":
        "सूद शुरू",
    "Paid":
        "भरल गेल",
    "Still unpaid":
        "एखनो बाँकी",
    "Interest":
        "सूद",
    "Total with the unpaid amount":
        "बाँकी रकम सहित कुल",
    "Step":
        "डेग",
    "How":
        "कोना",
    "Amount":
        "रकम",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "भुगतान $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "सूद: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "भरबाक अंतिम तारीख: $1। मास गनबाक तरीका: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ई आयकर अधिनियम, 2025 क अंतर्गत $1 सँ भेटल नोटिसक लेल अछि। पहिलुका नोटिस पर ओहि तारीखसँ पहिनेक समयक लेल 1961 क अधिनियम (धारा 220) लागू अछि।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "भरबाक लेल देल दिन $1 सँ बेसी नहि भ' सकैत अछि (धारा 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 सँ $1 दिन, जाहि दिन नोटिस भेटल"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 केँ $1 भरल"),
    (r"^Still unpaid: " + A + r"$",
     "एखनो बाँकी: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 केँ अंतिम तारीख नहि बीतल: कोनो सूद नहि"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 सँ $2 धरि: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>गनबाक दोसर तरीका।</b> $1 सँ सूद $3 क बदला $2 बनैत अछि। अधिनियम ई नहि कहैत अछि जे कोन मासक मतलब अछि।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "सूद निकालबासँ पहिने सभ रकम $1 क गुणज धरि नीचाँ कएल गेल (नियम 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>बेसी समय वा किस्त चाही?</b> $1 सँ पहिने कर निर्धारण अधिकारी (Assessing Officer) केँ आवेदन करू (धारा 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>अंतिम तारीख बीति गेल।</b> बाँचल रकम पर सभ मास $1 सूद चलैत अछि, आ अहाँकेँ चूककर्ता (in default) मानल जाइत अछि (धारा 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "कर मांग पर सूद: $2 क नोटिस पर $1, भरबाक अंतिम तारीख $3। TaxBachat पर निकालल; सलाह नहि।"),
]
