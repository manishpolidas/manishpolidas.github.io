"""Nepali page hi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "सामान्यतया यस्तै हुन्छ; तपाईंको रोजगारदाताको पेरोल फरक हुन सक्छ।"

PAGE = dict(
    name="बाँकी वर्षको TDS",
    title=f"बाँकी वर्षको TDS: जनवरीदेखि मार्चको तलब पर्ची, नेपालीमा | {C.SITE_NAME}",
    desc="वर्षको कर र अहिलेसम्म काटिएको TDS हाल्नुहोस्: मार्चसम्म बाँकी महिनामा हरेक महिना तलबबाट कति TDS कट्छ, र तपाईंले पहिल्यै बढी तिरिसक्नुभएको छ कि।",
    blurb="मार्चसम्म बाँकी महिनामा तपाईंको तलब पर्चीबाट हरेक महिना कति TDS कट्छ।",
    h1="बाँकी वर्षको TDS",
    lede="वर्षको आफ्नो कर र रोजगारदाताले अहिलेसम्म काटेको TDS हाल्नुहोस्। हेर्नुहोस् कि तलबबाट अझै कति कर कट्न बाँकी छ, मार्चसम्म हरेक महिना "
         "यो कति बन्छ, र तपाईंले पहिल्यै चाहिनेभन्दा बढी तिरिसक्नुभएको छ कि।",
    small=f"एउटा रोजगारदाताबाट तलब पाउने बासिन्दाका लागि, कर वर्ष {Y}। बाँकी कर बाँकी महिनामा बराबर बाँडिएको छ, नजिकको रुपैयाँसम्म, "
          "र बाँकी एक-दुई रुपैयाँ अन्तिम महिनामा जान्छ। सामान्यतया यस्तै हुन्छ; तपाईंको रोजगारदाताको पेरोल फरक हुन सक्छ, "
          "जस्तै बोनस, ढिलो दिएको घोषणा वा अस्वीकृत प्रमाणपछि। " + SHORT,
    secs=[("यो कसरी काम गर्छ", [
        "रोजगारदाताले तलब दिँदा TDS काट्छ (आयकर ऐन, 2025 को धारा 392(1)), वर्षको अनुमानित आय, कटौती र व्यवस्थाका आधारमा।",
        "हरेक महिना पेरोलले पूरा वर्षको कर निकाल्छ, अहिलेसम्म काटिएको TDS घटाउँछ र बाँकीलाई बाँकी महिनाले भाग गर्छ। यो पेजले तपाईंका अङ्कबाट यही गर्छ।",
        "यो महिना पनि गनिन्छ: जनवरीमा 3 महिना बाँकी हुन्छन् (जनवरी, फेब्रुअरी, मार्च), फेब्रुअरीमा 2 र मार्चमा 1। अप्रिलदेखि डिसेम्बरसम्म, "
        "मार्चसम्मका महिना, यो महिना मिलाएर: अप्रिलमा 12, डिसेम्बरमा 4। मिति भारतको मानिन्छ।",
        "अहिलेसम्मको TDS वर्षको करभन्दा बढी छ भने पेरोलले सामान्यतया अरू केही काट्दैन। बढी काटिएको पैसा रिटर्न भरेपछि रिफन्डका रूपमा फर्किन्छ।",
        "कुनै महिना बाँकी छैन भने बाँकी कर यस वर्षको तलबबाट कट्न सक्दैन: रिटर्न भर्नुअघि त्यो आफैँ तिर्नुहोस्।"])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "यी अङ्क एउटा लिङ्कबाट आएका हुन्, त्यसैले सेभ गरिएका छैनन् र तपाईंले आफैँ सेभ गरेका अङ्क जस्ताको तस्तै छन्।",
    "Keep these": "यिनलाई राख्नुहोस्",
    "March": "मार्च", "Information, not advice.": "यो जानकारी हो, सल्लाह होइन।",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "तपाईंको कर र TDS",
    "Tax for the year, estimated": "वर्षको कर, अनुमानित",
    "TDS deducted so far": "अहिलेसम्म काटिएको TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "अप्रिलदेखिका आफ्ना तलब पर्ची (payslips) को TDS जोड्नुहोस्, वा आफ्नो पछिल्लो तलब पर्चीबाट पढ्नुहोस्",
    "Months left, this month included": "बाँकी महिना, यो महिना मिलाएर",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "खाली छोडे गन्ती भारतको आजको मितिबाट हुन्छ: जनवरीमा 3, फेब्रुअरीमा 2, मार्चमा 1; अप्रिलदेखि डिसेम्बरसम्म, मार्चसम्मका महिना, यो महिना मिलाएर",
    "Your TDS to March": "मार्चसम्म तपाईंको TDS",
    "Enter your tax for the year to see the months left.": "बाँकी महिनाको हिसाब हेर्न वर्षको आफ्नो कर हाल्नुहोस्।",
    "Check your figures": "आफ्ना अङ्क जाँच्नुहोस्",
    "The tax for the year and the TDS so far can’t be below zero.": "वर्षको कर र अहिलेसम्मको TDS शून्यभन्दा कम हुन सक्दैनन्।",
    "Check the months left": "बाँकी महिना जाँच्नुहोस्",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "बाँकी महिना 0 देखि 12 सम्मको पूर्ण सङ्ख्या हुनुपर्छ। भारतको आजको मितिबाट गन्न यसलाई खाली छोड्नुहोस्।",
    "No months are left in this tax year": "यो कर वर्षमा कुनै महिना बाँकी छैन",
    "The TDS so far matches the tax for the year.": "अहिलेसम्मको TDS वर्षको करको ठ्याक्कै बराबर छ।",
    "No more TDS is needed": "थप TDS चाहिँदैन", "Nothing to deduct": "काट्न केही छैन",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "रोजगारदाताको हिसाबमा वर्षको कर बढी छ भने उसले तैपनि TDS काट्न सक्छ। तपाईंलाई यो बढी लागे पेरोलसँग त्यसको हिसाब माग्नुहोस्।",
    "Tax for the year": "वर्षको कर", "Paid over the tax for the year": "वर्षको करभन्दा बढी तिरेको",
    "Tax left": "बाँकी कर", "Months left": "बाँकी महिना", "TDS each month from now": "अबदेखि हरेक महिना TDS",
    "In March, with the rupees left over": "मार्चमा, बाँकी रुपैयाँसमेत", "Average a month so far": "अहिलेसम्मको मासिक औसत",
    "Refund when you file, on these figures": "रिटर्न भरेपछि रिफन्ड, यी अङ्कमा",
    "As you entered": "तपाईंले हालेअनुसार", "Less TDS so far": "घटाउ: अहिलेसम्मको TDS", "Paid over": "बढी तिरेको",
    "TDS so far minus the tax for the year": "अहिलेसम्मको TDS घटाउ वर्षको कर",
    "Tax for the year minus TDS so far": "वर्षको कर घटाउ अहिलेसम्मको TDS",
    "Each month": "हरेक महिना", "Average so far": "अहिलेसम्मको औसत", "Each month from now": "अबदेखि हरेक महिना",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "यो जानकारी हो, सल्लाह होइन। बराबर बाँड्नु पेरोलको सामान्य तरिका हो; तपाईंको रोजगारदाताले अन्तिम TDS आफ्नो रेकर्ड, स्वीकृत प्रमाण र कुनै बोनसका आधारमा निकाल्छ।",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "बाँकी महिना, यो महिना मिलाएर: जनवरीमा 3, फेब्रुअरीमा 2, मार्चमा 1; अप्रिलदेखि डिसेम्बरसम्म, मार्चसम्मका महिना। नजिकको रुपैयाँसम्म पूर्णाङ्कित; बाँकी रहेको अन्तिम महिनामा जान्छ।",
    "I worked out my TDS for the rest of the year.": "मैले बाँकी वर्षको आफ्नो TDS निकालेँ।",
    "Cut the tax before 31 March": "31 मार्चअघि कर घटाउनुहोस्",
    "Check your declaration and proofs": "आफ्नो घोषणा र प्रमाण जाँच्नुहोस्",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 देखि मार्च"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "कर वर्ष $1 को तपाईंको पूरै कर, उपकर (cess) सहित"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "वर्षको आफ्नो कर थाहा छैन? त्यसलाई $1आयकर क्याल्कुलेटर$2 मा निकाल्नुहोस् र फेरि यहाँ फर्कनुहोस्।"),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 को कर अझै बाँकी छ। यो अब यस वर्षको तलबबाट कट्न सक्दैन: रिटर्न भर्नुअघि यो आफैँ तिर्नुहोस्।"),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "तपाईंले वर्षको करभन्दा $1 बढी तिर्नुभएको छ। यो रिटर्न भरेपछि रिफन्डका रूपमा फर्किन्छ।"),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "थप TDS छैन: तपाईंले <em>$1</em> बढी तिरिसक्नुभएको छ"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "अहिलेसम्मको TDS वर्षको करभन्दा बढी छ, त्यसैले पेरोलले सामान्यतया $1 सम्म अरू केही काट्दैन। बढी काटिएको $2 रिटर्न भरेपछि रिफन्डका रूपमा फर्किन्छ। " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "अहिलेसम्मको TDS ले वर्षको कर पहिल्यै पूरा गर्छ, त्यसैले पेरोलले सामान्यतया $1 सम्म केही काट्दैन। " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "वर्षको कुनै कर छैन, त्यसैले $1 सम्म काट्ने कुनै TDS छैन।"),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 सम्म हरेक महिना करिब <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "मार्चमा करिब <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "बाँकी कर $1, $2 मा बराबर बाँडिएको, मार्चमा $3। " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "बाँकी कर $1, $2 मा बराबर बाँडिएको। " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पहिलेभन्दा बढी:</b> अहिलेसम्मको तपाईंको मासिक औसत $2 भन्दा हरेक महिना $1 बढी ($4 मा $3)।"),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>पहिलेभन्दा कम:</b> अहिलेसम्मको तपाईंको मासिक औसत $2 भन्दा हरेक महिना $1 कम ($4 मा $3)।"),
    (r"^The same as your average so far of " + A + r" a month\.$", "अहिलेसम्मको तपाईंको मासिक औसत $1 बराबर।"),
    (r"^" + _N + r" as you entered$", "$1, तपाईंले हालेअनुसार"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "भारतको आजको मिति ($2) बाट $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, नजिकको रुपैयाँसम्म पूर्णाङ्कित"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 सम्म मेरो TDS: हरेक महिना करिब $2।"),
]
