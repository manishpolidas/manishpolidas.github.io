"""Dogri page doi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "आमतौर पर ऐसा होंदा ऐ; तुंदे नियोक्ता दा पेरोल बक्खरा होई सकदा ऐ।"

PAGE = dict(
    name="बाकी साल दा TDS",
    title=f"बाकी साल दा TDS: जनवरी थमां मार्च दी तनखाह पर्ची, डोगरी च | {C.SITE_NAME}",
    desc="साल दा टैक्स ते हून तगर कटेआ TDS पाओ: मार्च तगर बचे म्हीनें च हर म्हीने तनखाह थमां किन्ना TDS कटोग, ते केह् तुस पैह्लें गै मता भरी चुके ओ।",
    blurb="मार्च तगर बचे म्हीनें च तुंदी तनखाह पर्ची थमां हर म्हीने किन्ना TDS कटोग।",
    h1="बाकी साल दा TDS",
    lede="साल दा अपना टैक्स ते नियोक्ता दा हून तगर कट्टेआ TDS पाओ। दिक्खो जे तनखाह थमां अजें किन्ना टैक्स ते कटोना ऐ, मार्च तगर हर म्हीने "
         "एह् किन्ना बनदा ऐ, ते केह् तुस पैह्लें गै लोड़ शा मता भरी चुके ओ।",
    small=f"इक नियोक्ता थमां तनखाह पाने आह्ले निवासी आस्तै, टैक्स साल {Y}। बचेआ टैक्स बचे म्हीनें च बराबर बंडेआ गेआ ऐ, निकटतम रुपये तगर, "
          "ते बचे इक-दो रुपये आखरी म्हीने च जंदे न। आमतौर पर ऐसा गै होंदा ऐ; तुंदे नियोक्ता दा पेरोल बक्खरा होई सकदा ऐ, "
          "जियां बोनस, चिरें दित्ती गेई घोषणा जां नेईं मन्ने गे सबूतें दे बाद। " + SHORT,
    secs=[("एह् कियां कम्म करदा ऐ", [
        "नियोक्ता तनखाह दिंदे समां TDS कट्टदा ऐ (इन्कम टैक्स अधिनियम, 2025 दी धारा 392(1)), साल दी अनुमानित आमदनी, कटौतियें ते व्यवस्था दे आधार पर।",
        "हर म्हीने पेरोल पूरे साल दा टैक्स कड्ढदा ऐ, हून तगर कटेआ TDS घटांदा ऐ ते बाकी गी बचे म्हीनें थमां भाग दिंदा ऐ। एह् सफा तुंदे आंकड़ें थमां इयै करदा ऐ।",
        "एह् म्हीना बी गिनेआ जंदा ऐ: जनवरी च 3 म्हीने बचदे न (जनवरी, फरवरी, मार्च), फरवरी च 2 ते मार्च च 1। अप्रैल थमां दिसंबर तगर, "
        "मार्च तगर दे म्हीने, एह् म्हीना मलाइयै: अप्रैल च 12, दिसंबर च 4। तरीक भारत दी मन्नी जंदी ऐ।",
        "हून तगर दा TDS साल दे टैक्स शा मता होऐ तां पेरोल आमतौर पर ते किश नेईं कट्टदा। मता कटेआ पैसा रिटर्न भरने पर रिफंड दे रूपै च परतदा ऐ।",
        "कोई म्हीना नेईं बचेआ होऐ तां बाकी टैक्स इस साल दे तनखाह थमां नेईं कटी सकदा: रिटर्न भरने शा पैह्लें उसगी आपूं भरो।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "एह् आंकड़े इक लिंक थमां आए न, इस करी सांभे नेईं गे न ते तुंदे अपने सांभे आंकड़े जस दे तस न।",
    "Keep these": "इनेंगी रक्खो",
    "March": "मार्च", "Information, not advice.": "एह् जानकारी ऐ, सलाह् नेईं।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "तुंदा टैक्स ते TDS",
    "Tax for the year, estimated": "साल दा टैक्स, अनुमानित",
    "TDS deducted so far": "हून तगर कटेआ TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "अप्रैल थमां अपनी तनखाह पर्चियें (payslips) दा TDS जोड़ो, जां अपनी पिछली तनखाह पर्ची थमां पढ़ो",
    "Months left, this month included": "बचे म्हीने, एह् म्हीना मलाइयै",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "खाल्ली छोड़ो तां गिनदी भारत दी अज्ज दी तरीक थमां होंदी ऐ: जनवरी च 3, फरवरी च 2, मार्च च 1; अप्रैल थमां दिसंबर तगर, मार्च तगर दे म्हीने, एह् म्हीना मलाइयै",
    "Your TDS to March": "मार्च तगर तुंदा TDS",
    "Enter your tax for the year to see the months left.": "बचे म्हीनें दा हिसाब दिक्खने आस्तै साल दा अपना टैक्स पाओ।",
    "Check your figures": "अपने आंकड़े जांचो",
    "The tax for the year and the TDS so far can’t be below zero.": "साल दा टैक्स ते हून तगर दा TDS शून्य शा घट्ट नेईं होई सकदे।",
    "Check the months left": "बचे म्हीने जांचो",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "बचे म्हीने 0 थमां 12 तगर दी पूरी संख्या होनी चाहिदा। भारत दी अज्ज दी तरीक थमां गिनने आस्तै इसगी खाल्ली छोड़ो।",
    "No months are left in this tax year": "इस टैक्स साल च कोई म्हीना नेईं बचेआ",
    "The TDS so far matches the tax for the year.": "हून तगर दा TDS साल दे टैक्स दे ठीक बराबर ऐ।",
    "No more TDS is needed": "ते TDS दी लोड़ नेईं", "Nothing to deduct": "कट्टने गी किश नेईं",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "जेकर नियोक्ता दे हिसाब थमां साल दा टैक्स मता ऐ तां ओह् फ्ही बी TDS कट्टी सकदा ऐ। तुसें गी एह् मता लग्गे तां पेरोल थमां उसदा हिसाब मंगो।",
    "Tax for the year": "साल दा टैक्स", "Paid over the tax for the year": "साल दे टैक्स शा मता भरेआ",
    "Tax left": "बचेआ टैक्स", "Months left": "बचे म्हीने", "TDS each month from now": "हून थमां हर म्हीने TDS",
    "In March, with the rupees left over": "मार्च च, बचे रुपयें समेत", "Average a month so far": "हून तगर दा म्हीने दा औसत",
    "Refund when you file, on these figures": "रिटर्न भरने पर रिफंड, इनें आंकड़ें पर",
    "As you entered": "जनेहा तुसें पाया", "Less TDS so far": "घटा: हून तगर दा TDS", "Paid over": "मता भरेआ",
    "TDS so far minus the tax for the year": "हून तगर दा TDS घटा साल दा टैक्स",
    "Tax for the year minus TDS so far": "साल दा टैक्स घटा हून तगर दा TDS",
    "Each month": "हर म्हीने", "Average so far": "हून तगर दा औसत", "Each month from now": "हून थमां हर म्हीने",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "एह् जानकारी ऐ, सलाह् नेईं। बराबर बांटना पेरोल दा आम तरीका ऐ; तुंदा नियोक्ता आखरी TDS अपने रिकॉर्ड, मन्ने गे सबूतें ते कुसै बोनस दे आधार पर कड्ढदा ऐ।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "बचे म्हीने, एह् म्हीना मलाइयै: जनवरी च 3, फरवरी च 2, मार्च च 1; अप्रैल थमां दिसंबर तगर, मार्च तगर दे म्हीने। निकटतम रुपये तगर पूर्णांकित; जेह्ड़ा बचे ओह् आखरी म्हीने च जंदा ऐ।",
    "I worked out my TDS for the rest of the year.": "मैं बाकी साल दा अपना TDS कड्ढेआ।",
    "Cut the tax before 31 March": "31 मार्च शा पैह्लें टैक्स घटाओ",
    "Check your declaration and proofs": "अपनी घोषणा ते सबूत जांचो",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 थमां मार्च"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "टैक्स साल $1 दा तुंदा पूरा टैक्स, उपकर (cess) समेत"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "साल दा अपना टैक्स नेईं पता? उसगी $1इन्कम टैक्स कैलकुलेटर$2 पर कड्ढो ते फ्ही इत्थें परतो।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 दा टैक्स अजें बाकी ऐ। एह् हून इस साल दे तनखाह थमां नेईं कटी सकदा: रिटर्न भरने शा पैह्लें इसगी आपूं भरो।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "तुसें साल दे टैक्स थमां $1 मता भरेआ ऐ। एह् रिटर्न भरने पर रिफंड दे रूपै च परतदा ऐ।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ते TDS नेईं: तुस <em>$1</em> मता भरी चुके ओ"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "हून तगर दा TDS साल दे टैक्स शा मता ऐ, इस करी पेरोल आमतौर पर $1 तगर ते किश नेईं कट्टदा। मता कटे $2 रिटर्न भरने पर रिफंड दे रूपै च परतदे न। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "हून तगर दा TDS साल दे टैक्स गी पैह्लें गै पूरा करी दिंदा ऐ, इस करी पेरोल आमतौर पर $1 तगर किश नेईं कट्टदा। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "साल दा कोई टैक्स नेईं ऐ, इस करी $1 तगर कट्टने गी कोई TDS नेईं।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 तगर हर म्हीने लगभग <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्च च लगभग <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "बचेआ टैक्स $1, $2 च बराबर बंडोआ, मार्च च $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "बचेआ टैक्स $1, $2 च बराबर बंडोआ। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पैह्लें शा मता:</b> हून तगर दे तुंदे म्हीने दे औसत $2 थमां हर म्हीने $1 मता ($4 च $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पैह्लें शा घट्ट:</b> हून तगर दे तुंदे म्हीने दे औसत $2 थमां हर म्हीने $1 घट्ट ($4 च $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "हून तगर दे तुंदे म्हीने दे औसत $1 दे बराबर।"),
    (r"^" + _N + r" as you entered$", "$1, जनेहा तुसें पाया"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारत दी अज्ज दी तरीक ($2) थमां $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, निकटतम रुपये तगर पूर्णांकित"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 तगर मेरा TDS: हर म्हीने लगभग $2।"),
]
