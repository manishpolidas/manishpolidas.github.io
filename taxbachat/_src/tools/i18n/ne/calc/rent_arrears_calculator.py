"""Nepali page ne/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="बक्यौता भाडामा कर".format(P=_P, K=_K),
    title="बक्यौता भाडामा कर क्याल्कुलेटर (धारा 23, पुरानो 25A), नेपालीमा".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="भाडावालबाट पुरानो बक्यौता भाडा वा उठ्न नसकेको भाडा फिर्ता पाउनुभयो? सिधा {P} कटौतीपछि करयोग्य {K} भाग र दुवै व्यवस्थामा थप कर हेर्नुहोस्।".format(P=_P, K=_K),
    blurb="पुरानो बक्यौता वा उठ्न नसकेको भाडा पाउनुभयो? {P} घटाएर करयोग्य भाग र हरेक व्यवस्थामा थप कर हेर्नुहोस्।".format(P=_P, K=_K),
    h1="बक्यौता भाडामा कर क्याल्कुलेटर".format(P=_P, K=_K),
    lede="पुरानो भाडा ढिलो पाउने घरधनीहरूका लागि: भाडा बढेपछि वा विवादपछिको बक्यौता, वा उठ्दैन भनेर छोडेको र पछि उठेको भाडा। रकम र आफ्नो अन्य आय राख्नुहोस्, र कतिमा कर लाग्छ र हरेक व्यवस्थामा कति थप कर हुन्छ हेर्नुहोस्।".format(P=_P, K=_K),
    small="जुन कर वर्षमा पैसा पाइयो त्यही वर्ष यो रकममा कर लाग्छ, घर सम्पत्तिबाट आयको रूपमा, सिधा {P} कटौतीपछि (धारा 23)। थप कर भनेको यो रकमसहित र बिना तपाईंको करको फरक हो, छुट (rebate), अधिभार र सेससहित।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिसाब कसरी हुन्छ", [
            "बक्यौता भाडा, वा पछि उठेको उठ्न नसकेको भाडा, पैसा पाएको कर वर्षको आय हो, भाडा जुन वर्षको हो त्यो वर्षको होइन (आयकर ऐन, 2025 को धारा 23(1), पुरानो 25A)।".format(P=_P, K=_K),
            "कुनै बिलबिना {P} घट्छ (धारा 23(3)); अरू केही घट्दैन, न ऋणको ब्याज, न नगरपालिका कर। बाँकी {K} मा तपाईंको स्ल्याब दरले कर लाग्छ।".format(P=_P, K=_K),
            "सम्पत्ति अब तपाईंको नभए पनि कर तपाईंमै लाग्छ (धारा 23(2))। {P} कटौती नयाँ व्यवस्थामा पनि पाइन्छ: धारा 202(2) ले यसलाई हटाउँदैन।".format(P=_P, K=_K),
        ]),
        ("यो जाँच्नुहोस्", [
            "नपाएको भाडा त्यस वर्षको आयबाट तब मात्र बाहिर रहन्छ जब आयकर नियम, 2026 को नियम 21 का सर्त पूरा हुन्छन्: साँचो भाडा सम्झौता, भाडावालले घर छोडिसकेको वा निकाल्न कदम चालिएको, र असुलीका लागि कानुनी कदम चालिएको वा त्यो बेकार हुने। त्यतिबेलै कर लागिसकेको भाडा फेरि नगन्नुहोस्।".format(P=_P, K=_K),
            "यो रकम रिटर्नको Schedule HP मा देखाउनुहोस्, र भाडावालको भुक्तानीका रेकर्ड र अदालत वा सम्झौताका कागज राख्नुहोस्।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "ढिलो पाएको भाडा",
    "Arrears of rent received":
        "पाएको बक्यौता भाडा",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "भाडावालले ढिलो तिरेको अघिल्लो अवधिको भाडा, जस्तै भाडा बढेपछिको बक्यौता",
    "Unpaid rent recovered":
        "उठेको नउठेको भाडा",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "अघिल्लो कुनै वर्षको आयबाट उठ्दैन भनेर छोडेको र अहिले फिर्ता पाएको भाडा",
    "Do you still own the property?":
        "के सम्पत्ति अझै तपाईंको हो?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "बेच्नुभयो वा उपहार दिनुभयो? तैपनि यो रकमको कर तपाईंमै लाग्छ।",
    "Tax on rent received late":
        "ढिलो पाएको भाडामा कर",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "कर हेर्न पाएको बक्यौता वा नउठेको भाडा राख्नुहोस्।",
    "Tax on this year’s rent":
        "यस वर्षको भाडामा कर",
    "With this rent, your tax for the year is the same in both regimes.":
        "यो भाडासहित, वर्षको तपाईंको कर दुवै व्यवस्थामा बराबर छ।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "सम्पत्ति अब तपाईंको होइन, तैपनि यो रकम तपाईंकै आय हो (धारा 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "यो रकमबाट अरू केही घट्दैन: न ऋणको ब्याज, न नगरपालिका कर।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "नउठेको भाडा यहाँ तब मात्र गन्नुहोस् जब त्यो नियम 21 अनुसार अघिल्लो कुनै वर्षको आयबाट बाहिर राखिएको थियो। त्यतिबेलै त्यसमा कर लागिसकेको भए फेरि नगन्नुहोस्।",
    "Received":
        "पाइयो",
    "Arrears and unpaid rent recovered":
        "बक्यौता र उठेको नउठेको भाडा",
    "Section 23(3), no bills needed":
        "धारा 23(3), बिल चाहिँदैन",
    "Taxed as income from house property":
        "घर सम्पत्तिबाट आयको रूपमा करयोग्य",
    "Extra tax, new regime":
        "थप कर, नयाँ व्यवस्था",
    "Extra tax, old regime":
        "थप कर, पुरानो व्यवस्था",
    "Without this rent":
        "यो भाडाबिना",
    "With this rent":
        "यो भाडासहित",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 घटाउनुहोस्"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "घर सम्पत्तिबाट आयको रूपमा करयोग्य: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "कर वर्ष $2 मा $1 पाइयो, $3 घटाएर (धारा 23(3))। थप कर: नयाँ व्यवस्थामा $4, पुरानो व्यवस्थामा $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "यो भाडासहित, वर्षको तपाईंको कर नयाँ व्यवस्थामा $1 कम छ।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "यो भाडासहित, वर्षको तपाईंको कर पुरानो व्यवस्थामा $1 कम छ।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आयकर ऐन, 2025 को धारा 23 ले यो रकममा यो पाएको कर वर्षमा कर लगाउँछ, घर सम्पत्तिबाट आयको रूपमा, सिधा $1 कटौतीपछि।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आयकर ऐन, 2025 को धारा 23 ले यो रकममा यो पाएको कर वर्षमा कर लगाउँछ, घर सम्पत्तिबाट आयको रूपमा, सिधा $1 कटौतीपछि। 2026-27 भन्दा अघिको कर वर्षका लागि यही नियम आयकर ऐन, 1961 को धारा 25A मा छ।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "कर वर्ष $1 को तपाईंको आयमा जोडियो"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "यससहित कर $1, बिना $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "ढिलो पाएको भाडा $1, कर वर्ष $2: $4 घटाएर $3 मा कर। थप कर $5 (नयाँ व्यवस्था), $6 (पुरानो व्यवस्था)।"),
]
