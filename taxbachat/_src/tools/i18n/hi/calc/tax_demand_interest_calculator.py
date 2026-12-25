"""Hindi page hi/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate and days in RATES, read here too),
static/t/demand-interest.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="टैक्स डिमांड पर ब्याज",
    title=f"टैक्स डिमांड ब्याज कैलकुलेटर (धारा 411), हिन्दी में | {C.SITE_NAME}",
    desc=f"डिमांड नोटिस मिला? भरने की {_N} दिन की अंतिम तारीख़, उसके बाद {_R} महीने का ब्याज, और किस्तें या ब्याज माफ़ी कब माँगें, देखें।",
    blurb=f"डिमांड नोटिस की अंतिम तारीख़, उसके बाद {_R} महीने का ब्याज, और किस्तों व माफ़ी के रास्ते।",
    h1="टैक्स डिमांड ब्याज कैलकुलेटर",
    lede="आयकर विभाग से डिमांड नोटिस (notice of demand) मिला हो तो। रकम, नोटिस मिलने की तारीख़ और जो भी भरा है, वह डालें। भरने की "
         "अंतिम तारीख़, उसके बाद हर महीने का ब्याज, और किस्तें, ज़्यादा समय या ब्याज माफ़ी कब माँग सकते हैं, देखें।",
    small="1 अप्रैल 2026 से मिले डिमांड नोटिस के लिए, आयकर अधिनियम, 2025 के तहत। हर भुगतान नोटिस की रकम में से घटाया जाता है, "
          "पहले वाला पहले। यह एक कार्य-पत्रक (worksheet) है: भरी जाने वाली रकम ई-फ़ाइलिंग पोर्टल पर दिखी डिमांड है। " + SHORT,
    secs=[("अधिनियम क्या कहता है", [
        f"नोटिस मिलने के दिन से {_N} दिन के भीतर भरें, या नोटिस में लिखी छोटी अवधि में (धारा 411(1), पुरानी 220(1))।",
        f"उसके बाद अंतिम तारीख़ के अगले दिन से भरने के दिन तक, हर महीने या महीने के हिस्से का {_R} साधारण ब्याज (धारा 411(3), पुरानी "
        f"220(2))। महीने का हिस्सा पूरा महीना गिना जाता है (नियम 269(b)), और रकम {_RS} के गुणज तक नीचे की जाती है (नियम 269(c))।",
        "कौन सा महीना, यह पाठ तय नहीं करता: यह पन्ना अवधि की शुरुआत से महीने गिनता है, जब तक आप कैलेंडर महीने न चुनें, और दूसरी "
        "पढ़ाई का नतीजा भी दिखाता है।",
        "आंशिक भुगतान: हर भुगतान नोटिस की रकम में से घटता है, पहले वाला पहले, और हर हिस्से पर उसके भरने के दिन तक ब्याज। विभाग भुगतान "
        "को कर और ब्याज में कैसे बाँटता है, यह यहाँ पक्का नहीं।"]),
          ("किस्तें, माफ़ी और अपील", [
        "ज़्यादा समय या किस्तें: अंतिम तारीख़ से पहले कर निर्धारण अधिकारी (Assessing Officer) से माँगें (धारा 411(5))। फिर कोई किस्त "
        "चूकी, तो बाक़ी पूरी रकम उसी दिन से चूक में (धारा 411(11))।",
        "ब्याज माफ़ी: तीनों बातें हों तो आवेदन पर ब्याज घटाया या माफ़ किया जा सकता है: भरने से सच्ची कठिनाई, देरी आपके बस के बाहर, और "
        "आपने कर निर्धारण और वसूली में सहयोग किया (धारा 411(7))। आदेश आवेदन मिलने के महीने के अंत से 12 महीने के भीतर (धारा 411(8))।",
        "अपील की हो: अपील के दौरान विवादित रकम पर कर निर्धारण अधिकारी आपको चूककर्ता न मानने का फ़ैसला कर सकता है (धारा 411(12)); इससे "
        "वसूली रुकती है, ब्याज नहीं। अपील में डिमांड घटी तो ब्याज भी घटता है और ज़्यादा भरा लौटता है (धारा 411(6))।",
        "धारा 439 के जुर्माने की डिमांड पर अपील के आदेश की तारीख़ तक ब्याज नहीं (धारा 411(3)(b), वित्त अधिनियम, 2026)।",
        "1 अप्रैल 2026 से पहले मिला नोटिस 1961 के अधिनियम (धारा 220) में आता है; उसका हिसाब यहाँ नहीं।"])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "छुए गए कैलेंडर महीने", "months from the start date": "शुरू की तारीख़ से गिने महीने",
    "calendar months": "कैलेंडर महीनों", "months counted from the start date": "शुरू की तारीख़ से गिने महीनों",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "The notice of demand": "डिमांड नोटिस", "Amount in the notice": "नोटिस की रकम",
    "The tax, interest or penalty the notice of demand asks you to pay": "डिमांड नोटिस में माँगा गया कर, ब्याज या जुर्माना",
    "Date the notice was served on you": "नोटिस आपको मिलने की तारीख़",
    "The day you received it, not the date printed on it": "जिस दिन आपको मिला, उस पर छपी तारीख़ नहीं",
    "Days allowed to pay": "भरने के लिए दिए गए दिन",
    "Blank: 30. Enter a shorter period only if the notice gives one": "खाली छोड़ें तो 30। छोटी अवधि तभी डालें जब नोटिस में दी गई हो",
    "What you have paid": "आपने क्या भरा", "Paid on": "भरने की तारीख़",
    "Blank if nothing is paid yet": "अभी कुछ नहीं भरा तो खाली छोड़ें", "Blank if nothing more was paid": "और कुछ नहीं भरा तो खाली छोड़ें",
    "Work out interest up to": "ब्याज इस तारीख़ तक निकालें",
    "For any amount still unpaid: the day you plan to pay. Blank: today": "बची रकम के लिए: जिस दिन भरने का इरादा है। खाली छोड़ें तो आज",
    "Appeal, and counting months": "अपील, और महीने कैसे गिनें",
    "Have you filed an appeal against this demand?": "क्या आपने इस डिमांड के ख़िलाफ़ अपील की है?",
    "Count part of a month as": "महीने के हिस्से को कैसे गिनें",
    "Each calendar month touched": "छुआ गया हर कैलेंडर महीना", "Months from the start date": "शुरू की तारीख़ से महीने",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियम “every month or part of a month” कहता है, पर यह नहीं कि कौन सा महीना। कैलेंडर महीनों से उतना ही या ज़्यादा बनता है।",
    "Interest on this demand": "इस डिमांड पर ब्याज",
    "Enter the amount in the notice and the date it was served to see the interest.": "ब्याज देखने के लिए नोटिस की रकम और उसके मिलने की तारीख़ डालें।",
    "Understand the notice": "नोटिस को समझें", "Check a 143(1) intimation": "143(1) की सूचना जाँचें",
    "Work out interest on a demand": "डिमांड पर ब्याज निकालें",   # the notice explainer's "What next" link
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दरें लोड नहीं हुईं। पन्ना फिर से खोलें।",
    "Enter the amount in the notice and the date it was served on you.": "नोटिस की रकम और उसके आपको मिलने की तारीख़ डालें।",
    "The amount can’t be below zero.": "रकम शून्य से कम नहीं हो सकती।",
    "A payment can’t be below zero.": "भुगतान शून्य से कम नहीं हो सकता।",
    "Each payment needs both an amount and the date it was paid.": "हर भुगतान की रकम और भरने की तारीख़, दोनों चाहिए।",
    "A payment can’t be dated before the notice was served.": "भुगतान की तारीख़ नोटिस मिलने से पहले की नहीं हो सकती।",
    "The payments add up to more than the amount in the notice.": "भुगतानों का जोड़ नोटिस की रकम से ज़्यादा है।",
    "The date to work out interest up to can’t be before the notice was served.": "जिस तारीख़ तक ब्याज निकालना है, वह नोटिस मिलने से पहले की नहीं हो सकती।",
    "As you entered": "जैसा आपने डाला",
    "Last date to pay, section 411(1)": "भरने की अंतिम तारीख़, धारा 411(1)",
    "Paid by the last date: no interest": "अंतिम तारीख़ तक भरा: कोई ब्याज नहीं",
    "Interest in all, section 411(3)": "कुल ब्याज, धारा 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>अपील की है।</b> अपील के दौरान विवादित रकम पर कर निर्धारण अधिकारी आपको चूककर्ता न मानने का फ़ैसला कर सकता है (धारा 411(12))। "
        "इससे वसूली रुकती है, पर ब्याज नहीं रुकता। अपील में डिमांड घटी, तो ब्याज भी घटेगा और ज़्यादा भरा लौटाया जाएगा (धारा 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "यह डिमांड धारा 439 के जुर्माने की है, तो अपील के आदेश की तारीख़ तक कोई ब्याज नहीं लगता (धारा 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>माफ़ी।</b> यह ब्याज भरने से सच्ची कठिनाई हो, देरी आपके बस के बाहर रही हो, और आपने कर निर्धारण और वसूली में सहयोग किया हो, "
        "तो इसे घटाने या माफ़ करने का आवेदन कर सकते हैं (धारा 411(7))।",
    "No interest on these dates.": "इन तारीख़ों पर कोई ब्याज नहीं।",
    "No interest <em>on these dates</em>": "<em>इन तारीख़ों पर</em> कोई ब्याज नहीं",
    "No interest on these dates": "इन तारीख़ों पर कोई ब्याज नहीं",
    "Last date to pay": "भरने की अंतिम तारीख़", "Interest starts": "ब्याज शुरू", "Paid": "भरा गया", "Still unpaid": "अभी बाक़ी",
    "Interest": "ब्याज", "Total with the unpaid amount": "बाक़ी रकम समेत कुल", "Step": "क़दम", "How": "कैसे", "Amount": "रकम",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$", "भुगतान $1"),
    (r"^Interest: " + EM + A + EM2 + r"$", "ब्याज: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$", "भरने की अंतिम तारीख़: $1। महीने गिनने का तरीक़ा: $2।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "यह आयकर अधिनियम, 2025 के तहत $1 से मिले नोटिस के लिए है। पहले के नोटिस पर उस तारीख़ से पहले के समय के लिए 1961 का अधिनियम "
     "(धारा 220) लागू है।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$", "भरने के लिए दिए गए दिन $1 से ज़्यादा नहीं हो सकते (धारा 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$", "$2 से $1 दिन, जिस दिन नोटिस मिला"),
    (r"^Paid " + A + r" on " + D + r"$", "$2 को $1 भरे"),
    (r"^Still unpaid: " + A + r"$", "अभी बाक़ी: $1"),
    (r"^Not past the last date on " + D + r": no interest$", "$1 को अंतिम तारीख़ नहीं निकली: कोई ब्याज नहीं"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 से $2 तक: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>गिनने का दूसरा तरीक़ा।</b> $1 से ब्याज $3 की जगह $2 बनता है। अधिनियम यह नहीं बताता कि कौन सा महीना मतलब है।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "ब्याज निकालने से पहले हर रकम $1 के गुणज तक नीचे की गई (नियम 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>ज़्यादा समय या किस्तें चाहिए?</b> $1 से पहले कर निर्धारण अधिकारी (Assessing Officer) को आवेदन करें (धारा 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>अंतिम तारीख़ निकल गई।</b> बची रकम पर हर महीने $1 ब्याज चलता है, और आपको चूककर्ता (in default) माना जाता है (धारा 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "टैक्स डिमांड पर ब्याज: $2 के नोटिस पर $1, भरने की अंतिम तारीख़ $3। TaxBachat पर निकाला गया; सलाह नहीं।"),
]
