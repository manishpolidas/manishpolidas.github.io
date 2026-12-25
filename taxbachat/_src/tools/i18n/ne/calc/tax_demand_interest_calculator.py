"""Nepali page ne/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="कर मागमा ब्याज",
    title="कर माग ब्याज क्याल्कुलेटर (धारा 411), नेपालीमा" + " | " + C.SITE_NAME,
    desc=f"माग सूचना (demand notice) आयो? तिर्ने {_N} दिनको अन्तिम मिति, त्यसपछि महिनाको {_R} ब्याज, र किस्ता वा ब्याज मिनाहा कहिले माग्ने, हेर्नुहोस्।",
    blurb=f"माग सूचनाको अन्तिम मिति, त्यसपछि महिनाको {_R} ब्याज, र किस्ता र मिनाहाका बाटा।",
    h1="कर माग ब्याज क्याल्कुलेटर",
    lede="आयकर विभागबाट माग सूचना (notice of demand) आएको छ भने। रकम, सूचना पाएको मिति र तिरेको रकम हाल्नुहोस्। तिर्ने अन्तिम मिति, त्यसपछि हरेक महिनाको ब्याज, र किस्ता, थप समय वा ब्याज मिनाहा कहिले माग्न सकिन्छ, हेर्नुहोस्।",
    small="1 अप्रिल 2026 देखि पाएको माग सूचनाका लागि, आयकर ऐन, 2025 अनुसार। हरेक भुक्तानी सूचनाको रकमबाट घट्छ, पहिलेको पहिले। यो एउटा कार्यपत्र (worksheet) हो: तिर्नुपर्ने रकम ई-फाइलिङ पोर्टलमा देखिएको माग हो।" + " " + SHORT,
    secs=[("ऐन के भन्छ", [
        f"सूचना पाएको दिनदेखि {_N} दिनभित्र तिर्नुहोस्, वा सूचनामा लेखिएको छोटो अवधिभित्र (धारा 411(1), पुरानो 220(1))।",
        f"त्यसपछि अन्तिम मितिको भोलिपल्टदेखि तिरेको दिनसम्म, हरेक महिना वा महिनाको भागको {_R} साधारण ब्याज (धारा 411(3), पुरानो 220(2))। महिनाको भाग पूरा महिना गनिन्छ (नियम 269(b)), र रकम {_RS} को गुणनसम्म घटाइन्छ (नियम 269(c))।",
        "कुन महिना, यो ऐनको पाठले तय गर्दैन: यो पृष्ठले अवधिको सुरुदेखि महिना गन्छ, तपाईंले क्यालेन्डर महिना नरोजे सम्म, र अर्को तरिकाको नतिजा पनि देखाउँछ। हरेक भुक्तानी सूचनाको रकमबाट घट्छ, पहिलेको पहिले; विभागले भुक्तानी कर र ब्याजमा कसरी बाँड्छ, यहाँ पक्का छैन।",
    ]), ("किस्ता, मिनाहा र पुनरावेदन", [
        "थप समय वा किस्ता: अन्तिम मितिअघि कर निर्धारण अधिकारी (Assessing Officer) लाई निवेदन दिनुहोस् (धारा 411(5))। पछि कुनै किस्ता छुट्यो भने, बाँकी पूरै रकम सोही दिनदेखि चुकमा (धारा 411(11))।",
        "ब्याज मिनाहा: तीनै सर्त भए निवेदनमा ब्याज घटाउन वा मिनाहा गर्न सकिन्छ: तिर्दा साँचो कठिनाइ, ढिलाइ तपाईंको वशबाहिर, र तपाईंले कर निर्धारण र असुलीमा सहयोग गर्नुभयो (धारा 411(7))। निवेदन पाएको महिनाको अन्त्यदेखि 12 महिनाभित्र आदेश (धारा 411(8))।",
        "पुनरावेदन गर्नुभएको छ भने: पुनरावेदन बाँकी रहँदा विवादित रकममा कर निर्धारण अधिकारीले तपाईंलाई चुककर्ता नमान्न सक्छ (धारा 411(12)); यसले असुली रोकिन्छ, ब्याज होइन। पुनरावेदनमा माग घट्यो भने ब्याज पनि घट्छ र बढी तिरेको फिर्ता आउँछ (धारा 411(6))। धारा 439 को जरिवानाको मागमा पुनरावेदन आदेशको मितिसम्म ब्याज छैन (धारा 411(3)(b), वित्त ऐन, 2026)।",
        "1 अप्रिल 2026 अघि पाएको सूचना 1961 को ऐन (धारा 220) अन्तर्गत पर्छ; त्यसको हिसाब यहाँ छैन।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "छोइएका क्यालेन्डर महिना",
    "months from the start date": "सुरुको मितिबाट गनिएका महिना",
    "calendar months": "क्यालेन्डर महिना",
    "months counted from the start date": "सुरुको मितिबाट गनिएका महिना",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "महिनाको भागलाई कसरी गन्ने",
    "Each calendar month touched":
        "छोइएको हरेक क्यालेन्डर महिना",
    "Months from the start date":
        "सुरुको मितिबाट महिना",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ऐनले “every month or part of a month” भन्छ, तर कुन महिना भन्दैन। क्यालेन्डर महिनाले उत्ति नै वा बढी बन्छ।",
    "The notice of demand":
        "माग सूचना",
    "Amount in the notice":
        "सूचनाको रकम",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "माग सूचनाले मागेको कर, ब्याज वा जरिवाना",
    "Date the notice was served on you":
        "सूचना तपाईंले पाएको मिति",
    "The day you received it, not the date printed on it":
        "तपाईंले पाएको दिन, त्यसमा छापिएको मिति होइन",
    "Days allowed to pay":
        "तिर्न दिइएका दिन",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"खाली छोडे {_N}। सूचनामा छोटो अवधि दिइएको भए मात्र हाल्नुहोस्",
    "What you have paid":
        "तपाईंले के तिर्नुभयो",
    "Paid on":
        "तिरेको मिति",
    "Blank if nothing is paid yet":
        "अहिलेसम्म केही तिर्नुभएको छैन भने खाली छोड्नुहोस्",
    "Blank if nothing more was paid":
        "थप केही तिर्नुभएको छैन भने खाली छोड्नुहोस्",
    "Work out interest up to":
        "यो मितिसम्म ब्याज निकाल्नुहोस्",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "बाँकी रकमका लागि: तिर्ने सोचेको दिन। खाली छोडे आज",
    "Appeal, and counting months":
        "पुनरावेदन, र महिना गन्ने तरिका",
    "Have you filed an appeal against this demand?":
        "के तपाईंले यो मागविरुद्ध पुनरावेदन गर्नुभएको छ?",
    "Interest on this demand":
        "यो मागमा ब्याज",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "ब्याज हेर्न सूचनाको रकम र त्यो पाएको मिति हाल्नुहोस्।",
    "Understand the notice":
        "सूचना बुझ्नुहोस्",
    "Check a 143(1) intimation":
        "143(1) को सूचना जाँच्नुहोस्",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दरहरू लोड भएनन्। पेज फेरि खोल्नुहोस्।",
    "Enter the amount in the notice and the date it was served on you.":
        "सूचनाको रकम र त्यो तपाईंले पाएको मिति हाल्नुहोस्।",
    "The amount can’t be below zero.":
        "रकम शून्यभन्दा कम हुन सक्दैन।",
    "A payment can’t be below zero.":
        "भुक्तानी शून्यभन्दा कम हुन सक्दैन।",
    "Each payment needs both an amount and the date it was paid.":
        "हरेक भुक्तानीको रकम र तिरेको मिति, दुवै चाहिन्छ।",
    "A payment can’t be dated before the notice was served.":
        "भुक्तानीको मिति सूचना पाउनुअघिको हुन सक्दैन।",
    "The payments add up to more than the amount in the notice.":
        "भुक्तानीहरूको जोड सूचनाको रकमभन्दा बढी छ।",
    "The date to work out interest up to can’t be before the notice was served.":
        "जुन मितिसम्म ब्याज निकाल्ने हो, त्यो सूचना पाउनुअघिको हुन सक्दैन।",
    "As you entered":
        "तपाईंले हालेअनुसार",
    "Last date to pay, section 411(1)":
        "तिर्ने अन्तिम मिति, धारा 411(1)",
    "Paid by the last date: no interest":
        "अन्तिम मितिभित्र तिरियो: ब्याज छैन",
    "Interest in all, section 411(3)":
        "कुल ब्याज, धारा 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>पुनरावेदन गरिएको छ।</b> पुनरावेदन बाँकी रहँदा विवादित रकममा कर निर्धारण अधिकारीले तपाईंलाई चुककर्ता नमान्न सक्छ (धारा 411(12))। यसले असुली रोकिन्छ, तर ब्याज रोकिँदैन। पुनरावेदनमा माग घट्यो भने ब्याज पनि घट्छ र बढी तिरेको फिर्ता दिइन्छ (धारा 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "यो माग धारा 439 को जरिवानाको हो भने, पुनरावेदन आदेशको मितिसम्म कुनै ब्याज लाग्दैन (धारा 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>मिनाहा।</b> यो ब्याज तिर्दा साँचो कठिनाइ हुन्छ, ढिलाइ तपाईंको वशबाहिर थियो, र तपाईंले कर निर्धारण र असुलीमा सहयोग गर्नुभयो भने, यसलाई घटाउन वा मिनाहा गर्न निवेदन दिन सक्नुहुन्छ (धारा 411(7))।",
    "No interest on these dates.":
        "यी मितिमा कुनै ब्याज छैन।",
    "No interest <em>on these dates</em>":
        "<em>यी मितिमा</em> कुनै ब्याज छैन",
    "No interest on these dates": "यी मितिमा कुनै ब्याज छैन",
    "Last date to pay":
        "तिर्ने अन्तिम मिति",
    "Interest starts":
        "ब्याज सुरु",
    "Paid":
        "तिरिएको",
    "Still unpaid":
        "अझै बाँकी",
    "Interest":
        "ब्याज",
    "Total with the unpaid amount":
        "बाँकी रकमसहित कुल",
    "Step":
        "चरण",
    "How":
        "कसरी",
    "Amount":
        "रकम",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "भुक्तानी $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "ब्याज: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "तिर्ने अन्तिम मिति: $1। महिना गन्ने तरिका: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "यो आयकर ऐन, 2025 अनुसार $1 देखि पाएको सूचनाका लागि हो। पहिलेको सूचनामा त्यो मितिअघिको समयका लागि 1961 को ऐन (धारा 220) लागू हुन्छ।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "तिर्न दिइएका दिन $1 भन्दा बढी हुन सक्दैनन् (धारा 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 देखि $1 दिन, सूचना पाएको दिन"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 मा $1 तिरियो"),
    (r"^Still unpaid: " + A + r"$",
     "अझै बाँकी: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 मा अन्तिम मिति नाघेको छैन: ब्याज छैन"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 देखि $2 सम्म: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>गन्ने अर्को तरिका।</b> $1 अनुसार ब्याज $3 को सट्टा $2 हुन्छ। ऐनले कुन महिना भन्ने भन्दैन।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ब्याज निकाल्नुअघि हरेक रकम $1 को गुणनसम्म घटाइयो (नियम 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>थप समय वा किस्ता चाहिन्छ?</b> $1 अघि कर निर्धारण अधिकारी (Assessing Officer) लाई निवेदन दिनुहोस् (धारा 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>अन्तिम मिति नाघ्यो।</b> बाँकी रकममा महिनाको $1 ब्याज चल्छ, र तपाईंलाई चुककर्ता (in default) मानिन्छ (धारा 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "कर मागमा ब्याज: $2 को सूचनामा $1, तिर्ने अन्तिम मिति $3। TaxBachat मा निकालिएको; सल्लाह होइन।"),
]
