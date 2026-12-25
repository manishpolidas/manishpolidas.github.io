"""Maithili page mai/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "सामान्यतः एहिना होइत अछि; अहाँक नियोक्ताक पेरोल अलग भ' सकैत अछि।"

PAGE = dict(
    name="बाँकी सालक TDS",
    title=f"बाँकी सालक TDS: जनवरीसँ मार्चक दरमाहा पर्ची, मैथिलीमे | {C.SITE_NAME}",
    desc="सालक कर आ एखन धरि कटल TDS भरू: मार्च धरि बाँचल मास सभमे सभ मास दरमाहासँ कतेक TDS कटत, आ की अहाँ पहिनहि बेसी भरि चुकल छी।",
    blurb="मार्च धरि बाँचल मास सभमे अहाँक दरमाहा पर्चीसँ सभ मास कतेक TDS कटत।",
    h1="बाँकी सालक TDS",
    lede="सालक अपन कर आ नियोक्ताक एखन धरि काटल TDS भरू। देखू जे दरमाहासँ एखन कतेक कर आर कटबाक अछि, मार्च धरि सभ मास ई कतेक बनैत अछि, आ की अहाँ पहिनहि जरूरतिसँ बेसी भरि चुकल छी।",
    small=f"एक नियोक्तासँ दरमाहा पाबय बला निवासी लेल, कर वर्ष {Y}। बाँचल कर बाँचल मास सभमे बराबर बाँटल गेल अछि, निकटतम टाका धरि, आ बाँचल एक-दू टाका अंतिम मासमे जाइत अछि। सामान्यतः एहिना होइत अछि; अहाँक नियोक्ताक पेरोल अलग भ' सकैत अछि, जेना बोनस, देरीसँ देल घोषणा वा नहि मानल प्रमाणक बाद। " + SHORT,
    secs=[("ई कोना काज करैत अछि", [
        "नियोक्ता दरमाहा दैत काल TDS कटैत छथि (आयकर अधिनियम, 2025 क धारा 392(1)), सालक अनुमानित आय, कटौती आ व्यवस्थाक आधार पर।",
        "सभ मास पेरोल पूरा सालक कर निकालैत अछि, एखन धरि कटल TDS घटबैत अछि आ बाँकी केँ बाँचल मास सभसँ भाग दैत अछि। ई पन्ना अहाँक आँकड़ासँ यैह करैत अछि।",
        "ई मास सेहो गनल जाइत अछि: जनवरीमे 3 मास बचैत अछि (जनवरी, फरवरी, मार्च), फरवरीमे 2 आ मार्चमे 1। अप्रैलसँ दिसम्बर धरि, मार्च धरिक मास, ई मास मिला क': अप्रैलमे 12, दिसम्बरमे 4। तारीख भारतक मानल जाइत अछि।",
        "एखन धरिक TDS सालक करसँ बेसी हो तँ पेरोल सामान्यतः आर किछु नहि कटैत अछि। बेसी कटल पाइ रिटर्न भरला पर रिफंडक रूपमे घुरैत अछि।",
        "कोनो मास नहि बाँचल हो तँ बाँकी कर एहि सालक दरमाहासँ नहि कटि सकैत अछि: रिटर्न भरबासँ पहिने ओकरा स्वयं भरू।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ई आँकड़ा एक लिंकसँ आयल अछि, तेँ सहेजल नहि गेल अछि आ अहाँक अपन सहेजल आँकड़ा जहिना-तहिना अछि।",
    "Keep these": "एकरा राखू",
    "March": "मार्च", "Information, not advice.": "ई जानकारी अछि, सलाह नहि।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "अहाँक कर आ TDS",
    "Tax for the year, estimated": "सालक कर, अनुमानित",
    "TDS deducted so far": "एखन धरि कटल TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "अप्रैलसँ अपन दरमाहा पर्ची (payslips) क TDS जोड़ू, वा अपन पछिला दरमाहा पर्चीसँ पढ़ू",
    "Months left, this month included": "बाँचल मास, ई मास मिला क'",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "खाली छोड़ब तँ गिनती भारतक आजुक तारीखसँ होइत अछि: जनवरीमे 3, फरवरीमे 2, मार्चमे 1; अप्रैलसँ दिसम्बर धरि, मार्च धरिक मास, ई मास मिला क'",
    "Your TDS to March": "मार्च धरि अहाँक TDS",
    "Enter your tax for the year to see the months left.": "बाँचल मासक हिसाब देखबाक लेल सालक अपन कर भरू।",
    "Check your figures": "अपन आँकड़ा जाँचू",
    "The tax for the year and the TDS so far can’t be below zero.": "सालक कर आ एखन धरिक TDS शून्यसँ कम नहि भ' सकैत अछि।",
    "Check the months left": "बाँचल मास जाँचू",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "बाँचल मास 0 सँ 12 धरिक पूर्ण संख्या होबाक चाही। भारतक आजुक तारीखसँ गनबाक लेल एकरा खाली छोड़ू।",
    "No months are left in this tax year": "एहि कर वर्षमे कोनो मास नहि बाँचल",
    "The TDS so far matches the tax for the year.": "एखन धरिक TDS सालक करक ठीक बराबर अछि।",
    "No more TDS is needed": "आर TDS क जरूरति नहि", "Nothing to deduct": "काटबाक लेल किछु नहि",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "जँ नियोक्ताक हिसाबसँ सालक कर बेसी अछि तँ ओ तैयो TDS काटि सकैत छथि। अहाँकेँ ई बेसी लागय तँ पेरोलसँ ओकर हिसाब माँगू।",
    "Tax for the year": "सालक कर", "Paid over the tax for the year": "सालक करसँ बेसी भरल",
    "Tax left": "बाँचल कर", "Months left": "बाँचल मास", "TDS each month from now": "आबसँ सभ मास TDS",
    "In March, with the rupees left over": "मार्चमे, बाँचल टाका सहित", "Average a month so far": "एखन धरिक मासक औसत",
    "Refund when you file, on these figures": "रिटर्न भरला पर रिफंड, एहि आँकड़ा पर",
    "As you entered": "जेना अहाँ भरलहुँ", "Less TDS so far": "घटाउ: एखन धरिक TDS", "Paid over": "बेसी भरल",
    "TDS so far minus the tax for the year": "एखन धरिक TDS घटाउ सालक कर",
    "Tax for the year minus TDS so far": "सालक कर घटाउ एखन धरिक TDS",
    "Each month": "सभ मास", "Average so far": "एखन धरिक औसत", "Each month from now": "आबसँ सभ मास",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "ई जानकारी अछि, सलाह नहि। बराबर बाँटब पेरोलक सामान्य तरीका अछि; अहाँक नियोक्ता अंतिम TDS अपन रिकॉर्ड, मानल प्रमाण आ कोनो बोनसक आधार पर निकालैत छथि।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "बाँचल मास, ई मास मिला क': जनवरीमे 3, फरवरीमे 2, मार्चमे 1; अप्रैलसँ दिसम्बर धरि, मार्च धरिक मास। निकटतम टाका धरि पूर्णांकित; जे बाँचय से अंतिम मासमे जाइत अछि।",
    "I worked out my TDS for the rest of the year.": "हम बाँकी सालक अपन TDS निकाललहुँ।",
    "Cut the tax before 31 March": "31 मार्चसँ पहिने कर घटाउ",
    "Check your declaration and proofs": "अपन घोषणा आ प्रमाण जाँचू",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 सँ मार्च"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "कर वर्ष $1 क अहाँक पूरा कर, उपकर (cess) सहित"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "सालक अपन कर नहि बुझल अछि? ओकरा $1आयकर कैलकुलेटर$2 पर निकालू आ फेर एतय घुरि आउ।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 क कर एखन बाँकी अछि। ई आब एहि सालक दरमाहासँ नहि कटि सकैत अछि: रिटर्न भरबासँ पहिने एकरा स्वयं भरू।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "अहाँ सालक करसँ $1 बेसी भरलहुँ। ई रिटर्न भरला पर रिफंडक रूपमे घुरैत अछि।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "आर TDS नहि: अहाँ <em>$1</em> बेसी भरि चुकल छी"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "एखन धरिक TDS सालक करसँ बेसी अछि, तेँ पेरोल सामान्यतः $1 धरि आर किछु नहि कटैत अछि। बेसी कटल $2 रिटर्न भरला पर रिफंडक रूपमे घुरैत अछि। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "एखन धरिक TDS सालक कर केँ पहिनहि पूरा क' दैत अछि, तेँ पेरोल सामान्यतः $1 धरि किछु नहि कटैत अछि। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "सालक कोनो कर नहि अछि, तेँ $1 धरि काटबाक लेल कोनो TDS नहि।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 धरि सभ मास लगभग <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्चमे लगभग <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "बाँचल कर $1, $2 मे बराबर बँटल, मार्चमे $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "बाँचल कर $1, $2 मे बराबर बँटल। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पहिनेसँ बेसी:</b> एखन धरिक अहाँक मासक औसत $2 सँ सभ मास $1 बेसी ($4 मे $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पहिनेसँ कम:</b> एखन धरिक अहाँक मासक औसत $2 सँ सभ मास $1 कम ($4 मे $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "एखन धरिक अहाँक मासक औसत $1 क बराबर।"),
    (r"^" + _N + r" as you entered$", "$1, जेना अहाँ भरलहुँ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारतक आजुक तारीख ($2) सँ $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, निकटतम टाका धरि पूर्णांकित"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 धरि हमर TDS: सभ मास लगभग $2।"),
]
