"""Hindi page hi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "आम तौर पर ऐसा होता है; आपके नियोक्ता का पेरोल अलग हो सकता है।"

PAGE = dict(
    name="बाक़ी साल का TDS",
    title=f"बाक़ी साल का TDS: जनवरी से मार्च की वेतन पर्ची, हिन्दी में | {C.SITE_NAME}",
    desc="साल का कर और अब तक कटा TDS डालें: मार्च तक बचे महीनों में हर महीने वेतन से कितना TDS कटेगा, और क्या आप पहले ही ज़्यादा भर चुके हैं।",
    blurb="मार्च तक बचे महीनों में आपकी वेतन पर्ची से हर महीने कितना TDS कटेगा।",
    h1="बाक़ी साल का TDS",
    lede="साल का अपना कर और नियोक्ता का अब तक काटा TDS डालें। देखें कि वेतन से अभी कितना कर और कटना है, मार्च तक हर महीने "
         "यह कितना बनता है, और क्या आप पहले ही ज़रूरत से ज़्यादा भर चुके हैं।",
    small=f"एक नियोक्ता से वेतन पाने वाले निवासी के लिए, कर वर्ष {Y}। बचा कर बचे महीनों में बराबर बाँटा गया है, निकटतम रुपये तक, "
          "और बचे एक-दो रुपये आख़िरी महीने में जाते हैं। आम तौर पर ऐसा ही होता है; आपके नियोक्ता का पेरोल अलग हो सकता है, "
          "जैसे बोनस, देर से दी गई घोषणा या न माने गए सबूतों के बाद। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "नियोक्ता वेतन देते समय TDS काटता है (आयकर अधिनियम, 2025 की धारा 392(1)), साल की अनुमानित आय, कटौतियों और व्यवस्था के आधार पर।",
        "हर महीने पेरोल पूरे साल का कर निकालता है, अब तक कटा TDS घटाता है और बाक़ी को बचे महीनों से भाग देता है। यह पन्ना आपके आँकड़ों से यही करता है।",
        "यह महीना भी गिना जाता है: जनवरी में 3 महीने बचते हैं (जनवरी, फ़रवरी, मार्च), फ़रवरी में 2 और मार्च में 1। अप्रैल से दिसंबर तक, "
        "मार्च तक के महीने, यह महीना मिलाकर: अप्रैल में 12, दिसंबर में 4। तारीख़ भारत की मानी जाती है।",
        "अब तक का TDS साल के कर से ज़्यादा हो तो पेरोल आम तौर पर और कुछ नहीं काटता। ज़्यादा कटा पैसा रिटर्न भरने पर रिफंड के रूप में लौटता है।",
        "कोई महीना न बचा हो तो बाक़ी कर इस साल के वेतन से नहीं कट सकता: रिटर्न भरने से पहले उसे ख़ुद भरें।"]),
          # round-112 I2
          ("मार्च में वेतन कम क्यों आता है", [
        "अक्सर इसलिए कि जो कर पहले नहीं कटा, वह अब कटता है। मान लें साल का कर ₹1,20,000 है: 12 महीनों में बाँटें तो हर महीने ₹10,000।",
        "पहले नौ महीनों में सिर्फ़ ₹80,000 कटा हो, तो बाक़ी ₹40,000 तीन वेतन पर्चियों से कटेगा: हर एक से लगभग ₹13,333।",
        "वेतन कम नहीं हुआ, कर की कसर पूरी हो रही है। जितने कम महीने बचे हों, हर महीने की कटौती उतनी बड़ी।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ये आँकड़े एक लिंक से आए हैं, इसलिए सहेजे नहीं गए हैं और आपके अपने सहेजे आँकड़े जस के तस हैं।",
    "Keep these": "इन्हें रखें",
    "March": "मार्च", "Information, not advice.": "यह जानकारी है, सलाह नहीं।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "आपका कर और TDS",
    "Tax for the year, estimated": "साल का कर, अनुमानित",
    "TDS deducted so far": "अब तक कटा TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "अप्रैल से अपनी वेतन पर्चियों (payslips) का TDS जोड़ें, या अपनी पिछली वेतन पर्ची से पढ़ें",
    "Months left, this month included": "बचे महीने, यह महीना मिलाकर",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "खाली छोड़ें तो गिनती भारत की आज की तारीख़ से होती है: जनवरी में 3, फ़रवरी में 2, मार्च में 1; अप्रैल से दिसंबर तक, मार्च तक के महीने, यह महीना मिलाकर",
    "Your TDS to March": "मार्च तक आपका TDS",
    "Enter your tax for the year to see the months left.": "बचे महीनों का हिसाब देखने के लिए साल का अपना कर डालें।",
    "Check your figures": "अपने आँकड़े जाँचें",
    "The tax for the year and the TDS so far can’t be below zero.": "साल का कर और अब तक का TDS शून्य से कम नहीं हो सकते।",
    "Check the months left": "बचे महीने जाँचें",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "बचे महीने 0 से 12 तक की पूरी संख्या होनी चाहिए। भारत की आज की तारीख़ से गिनने के लिए इसे खाली छोड़ें।",
    "No months are left in this tax year": "इस कर वर्ष में कोई महीना नहीं बचा",
    "The TDS so far matches the tax for the year.": "अब तक का TDS साल के कर के ठीक बराबर है।",
    "No more TDS is needed": "और TDS की ज़रूरत नहीं", "Nothing to deduct": "काटने को कुछ नहीं",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "अगर नियोक्ता के हिसाब से साल का कर ज़्यादा है तो वह फिर भी TDS काट सकता है। आपको यह ज़्यादा लगे तो पेरोल से उसका हिसाब माँगें।",
    "Tax for the year": "साल का कर", "Paid over the tax for the year": "साल के कर से ज़्यादा भरा",
    "Tax left": "बचा कर", "Months left": "बचे महीने", "TDS each month from now": "अब से हर महीने TDS",
    "In March, with the rupees left over": "मार्च में, बचे रुपयों समेत", "Average a month so far": "अब तक का महीने का औसत",
    "Refund when you file, on these figures": "रिटर्न भरने पर रिफंड, इन आँकड़ों पर",
    "As you entered": "जैसा आपने डाला", "Less TDS so far": "घटा: अब तक का TDS", "Paid over": "ज़्यादा भरा",
    "TDS so far minus the tax for the year": "अब तक का TDS घटा साल का कर",
    "Tax for the year minus TDS so far": "साल का कर घटा अब तक का TDS",
    "Each month": "हर महीने", "Average so far": "अब तक का औसत", "Each month from now": "अब से हर महीने",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "यह जानकारी है, सलाह नहीं। बराबर बाँटना पेरोल का आम तरीक़ा है; आपका नियोक्ता आख़िरी TDS अपने रिकॉर्ड, माने गए सबूतों और किसी बोनस के आधार पर निकालता है।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "बचे महीने, यह महीना मिलाकर: जनवरी में 3, फ़रवरी में 2, मार्च में 1; अप्रैल से दिसंबर तक, मार्च तक के महीने। निकटतम रुपये तक पूर्णांकित; जो बचे वह आख़िरी महीने में जाता है।",
    "I worked out my TDS for the rest of the year.": "मैंने बाक़ी साल का अपना TDS निकाला।",
    "Cut the tax before 31 March": "31 मार्च से पहले कर घटाएँ",
    "Check your declaration and proofs": "अपनी घोषणा और सबूत जाँचें",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 से मार्च"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "कर वर्ष $1 का आपका पूरा कर, उपकर (cess) समेत"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "साल का अपना कर नहीं पता? उसे $1आयकर कैलकुलेटर$2 पर निकालें और फिर यहाँ लौटें।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 का कर अभी बाक़ी है। यह अब इस साल के वेतन से नहीं कट सकता: रिटर्न भरने से पहले इसे ख़ुद भरें।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "आपने साल के कर से $1 ज़्यादा भरा है। यह रिटर्न भरने पर रिफंड के रूप में लौटता है।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "और TDS नहीं: आप <em>$1</em> ज़्यादा भर चुके हैं"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "अब तक का TDS साल के कर से ज़्यादा है, इसलिए पेरोल आम तौर पर $1 तक और कुछ नहीं काटता। ज़्यादा कटे $2 रिटर्न भरने पर रिफंड के रूप में लौटते हैं। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "अब तक का TDS साल के कर को पहले ही पूरा कर देता है, इसलिए पेरोल आम तौर पर $1 तक कुछ नहीं काटता। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "साल का कोई कर नहीं है, इसलिए $1 तक काटने को कोई TDS नहीं।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 तक हर महीने लगभग <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्च में लगभग <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "बचा कर $1, $2 में बराबर बँटा, मार्च में $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "बचा कर $1, $2 में बराबर बँटा। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पहले से ज़्यादा:</b> अब तक के आपके महीने के औसत $2 से हर महीने $1 ज़्यादा ($4 में $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पहले से कम:</b> अब तक के आपके महीने के औसत $2 से हर महीने $1 कम ($4 में $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "अब तक के आपके महीने के औसत $1 के बराबर।"),
    (r"^" + _N + r" as you entered$", "$1, जैसा आपने डाला"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारत की आज की तारीख़ ($2) से $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, निकटतम रुपये तक पूर्णांकित"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 तक मेरा TDS: हर महीने लगभग $2।"),
]
