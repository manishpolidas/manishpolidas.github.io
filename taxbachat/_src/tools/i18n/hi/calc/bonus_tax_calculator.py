"""Hindi page hi/bonus-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pay.py (the form), static/t/pay-bonus.js with t/pay-core.js. The figures in PAGE are
the English page's worked example."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RATE

LK = r"(−?₹[\d,.]+(?: lakh| crore)?)"   # T.lakh(): ₹14.25 lakh, ₹75,000

Y = C.TAX_YEAR

PAGE = dict(
    name="बोनस कर कैलकुलेटर",
    title=f"बोनस कर कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="अपना वेतन और बोनस डालें: बोनस पर कितना कर, हाथ में कितना बचेगा, बोनस वाले महीने की स्लिप पर कितना TDS, और NPS से कितनी बचत।",
    blurb="बोनस पर कर, हाथ में कितना बचेगा, बोनस वाले महीने का TDS और नियोक्ता के NPS से बचत।",
    h1="बोनस कर कैलकुलेटर",
    lede="बोनस की अपनी कोई कर दर नहीं होती: यह आपके वेतन में जुड़ता है और उस दर पर कर लगता है जहाँ तक आपकी आय पहुँचती है। अपना वेतन "
         "और बोनस डालें और देखें कि उस पर कितना कर लगेगा, हाथ में कितना बचेगा और बोनस वाले महीने की सैलरी स्लिप पर कितना TDS कटेगा।",
    small="बोनस को उसी साल का वेतन माना गया है जिसमें वह मिलता है, ऐसे निवासी के लिए जिसकी कोई और आय नहीं। कर बोनस के साथ और बिना वेतन "
          "पर निकाला गया है और दोनों का फ़र्क़, सेस समेत, बोनस पर कर है। TDS वही फ़र्क़ और बोनस से पहले के साल के कर का बारहवाँ हिस्सा है। "
          "कटौतियाँ वही हैं जो आप डालते हैं। " + SHORT,
    secs=[("बोनस पर कर कैसे लगता है", [
        "यह वेतन है: नक़द बोनस, इंसेंटिव या दिवाली का तोहफ़ा आपके वेतन का हिस्सा है। कोई तय दर या अलग स्लैब नहीं।",
        "यह आपके वेतन के ऊपर जुड़ता है: बोनस पर कर = वेतन और बोनस पर कर, घटा सिर्फ़ वेतन पर कर। इसलिए बोनस पर उन स्लैबों की दर लगती है "
        "जिनमें वह पड़ता है, और बड़े बोनस पर छोटे से ज़्यादा भारी कर लगता है।",
        "नियोक्ता भुगतान वाले महीने में TDS काटता है: आयकर अधिनियम, 2025 की धारा 392 के तहत वह बोनस समेत साल की आय का अनुमान लगाकर "
        "अतिरिक्त कर काटता है। कई नियोक्ता पूरा बोनस वाले महीने में काटते हैं; कुछ बचे महीनों में बाँटते हैं।",
        "साल का कर हिसाब बराबर करता है: TDS ज़्यादा या कम कटा हो तो रिटर्न से ठीक होता है: रिफ़ंड, या भरने को कर।"]),
          ("एक उदाहरण", [
        "नई व्यवस्था में वेतन ₹15,00,000 और बोनस ₹2,00,000। सिर्फ़ वेतन: ₹75,000 की मानक कटौती के बाद कर योग्य आय ₹14,25,000। कर ₹93,750, "
        "और 4% सेस के साथ ₹97,500। यानी हर महीने ₹8,125 का TDS।",
        "बोनस के साथ कर योग्य आय ₹16,25,000। कर ₹1,25,000, सेस के साथ ₹1,30,000। बोनस पर कर ₹1,30,000 − ₹97,500 = ₹32,500, यानी 16.25%। "
        "आपके हाथ में ₹1,67,500 बचते हैं, और बोनस वाले महीने की स्लिप पर लगभग ₹8,125 + ₹32,500 = ₹40,625 का TDS दिखता है।"]),
          ("बोनस कौन-सी रेखाएँ पार कर सकता है", [
        "₹12 लाख की छूट (rebate) रेखा (नई व्यवस्था): ₹12 लाख तक की कर योग्य आय पर कोई कर नहीं। उसके ऊपर सीमांत राहत कर को ₹12 लाख से ऊपर की "
        "आय तक सीमित रखती है, लगभग ₹12.7 लाख तक। उस हिस्से में लगभग हर अतिरिक्त रुपया कर में जाता है।",
        "नया स्लैब: हर स्लैब पर उसकी अपनी दर, इसलिए बोनस का सिर्फ़ रेखा से ऊपर का हिस्सा ऊँची दर देता है।",
        "अधिभार की रेखाएँ: ₹50 लाख से ऊपर की आय पर कर में 10% जुड़ता है (₹1 करोड़ से ऊपर 15%, ₹2 करोड़ से ऊपर 25%, और सिर्फ़ पुरानी "
        "व्यवस्था में ₹5 करोड़ से ऊपर 37%)। सीमांत राहत अतिरिक्त कर को अतिरिक्त आय तक सीमित रखती है।"]),
          ("बोनस का हिस्सा नियोक्ता के NPS में", [
        "नियोक्ता अनुमति दे तो बोनस का कुछ हिस्सा नियोक्ता के योगदान के रूप में आपके NPS खाते में डलवा सकते हैं। नई व्यवस्था में साल में "
        "मूल वेतन और DA के 14% तक यह वेतन के रूप में कर योग्य नहीं (पुरानी व्यवस्था में 10%, सरकारी कर्मचारियों के लिए 14%)।",
        "यह 80C (अब धारा 123) के ₹1.5 लाख और अपने NPS के ₹50,000 के ऊपर गिना जाता है। पर आज का नक़द पैसा जाता है: रकम 60 की उम्र तक बंद "
        "रहती है, और बाद में निकाली रकम का कुछ हिस्सा कर योग्य है। EPF, NPS और सुपरएनुएशन में नियोक्ता का पैसा मिलाकर साल में ₹7.5 लाख से "
        "ऊपर हो तो वेतन की तरह कर योग्य है।"]),
          ("आम ग़लतियाँ", [
        "यह सोचना कि बोनस पर 10% या 30% जैसी तय दर से कर लगता है। कर उन स्लैबों की दरों पर लगता है जहाँ तक आपकी आय पहुँचती है।",
        "स्लिप पर कटे TDS को अंतिम कर मान लेना। यह अनुमान है, रिटर्न भरते समय तय होता है।",
        "भूल जाना कि बोनस आपको ₹12 लाख की रेखा के पार ले जाकर छूट (rebate) ख़त्म कर सकता है।",
        "बोनस को ग़लत साल में गिनना। वेतन पर कर तब लगता है जब वह मिले या देय हो, जो पहले हो।",
        "बहुत ज़्यादा NPS में डालकर बाद में नक़द की ज़रूरत पड़ना: वह पैसा बंद रहता है।"])])

W = {
    "new": "नई", "old": "पुरानी",
}

E = {
    # bonus-tax-calculator: the form (tools/pay.py)
    "Your pay and the bonus": "आपका वेतन और बोनस",
    "Yearly salary before the bonus": "बोनस से पहले साल का वेतन",
    "Gross a year, the pay in your offer letter, not the take-home": "साल का कुल (gross) वेतन, जो ऑफ़र लेटर में है, हाथ में आने वाला नहीं",
    "The bonus": "बोनस", "Before tax": "कर से पहले",
    "Both are compared in the result": "नतीजे में दोनों की तुलना होती है",
    "Part of it as employer NPS?": "इसका कुछ हिस्सा नियोक्ता के NPS में?",
    "Some employers let you move part of a bonus into your NPS account, which comes off your taxable income.":
        "कुछ नियोक्ता बोनस का कुछ हिस्सा आपके NPS खाते में डालने देते हैं, जो आपकी कर योग्य आय से घटता है।",
    "Amount to take as employer NPS": "नियोक्ता के NPS में डालने की रकम",
    "Leave blank to see what you could save": "ख़ाली छोड़ें तो दिखेगा कि आप कितना बचा सकते हैं",
    "Basic pay plus DA a year": "साल का मूल वेतन और DA",
    "Sets the NPS limit. Blank means half your salary": "इससे NPS की सीमा तय होती है। ख़ाली हो तो आपके वेतन का आधा",
    "Old-regime deductions and exemptions a year": "पुरानी व्यवस्था की साल की कटौतियाँ और छूटें",
    "80C, 80D (now sections 123 and 126), HRA exemption, home-loan interest: all together. Old regime only":
        "80C, 80D (अब धारा 123 और 126), HRA छूट, होम लोन का ब्याज: सब मिलाकर। सिर्फ़ पुरानी व्यवस्था",
    "Employer NPS you already get a year": "नियोक्ता का NPS जो आपको पहले से साल में मिलता है",
    "Already inside your salary figure": "आपके वेतन के आँकड़े में पहले से शामिल",
    "I work for the government": "मैं सरकारी कर्मचारी हूँ",
    "Employer NPS counts up to 14% of basic in the old regime too": "पुरानी व्यवस्था में भी नियोक्ता का NPS मूल वेतन के 14% तक गिना जाता है",
    "60 or more changes the old regime only": "60 या ज़्यादा उम्र से सिर्फ़ पुरानी व्यवस्था बदलती है",
    "Tax on your bonus, 2026-27": "आपके बोनस पर कर, 2026-27",
    "Take part of the bonus as employer NPS": "बोनस का हिस्सा नियोक्ता के NPS में लें",
    "Your monthly in-hand salary": "आपका महीने का हाथ में वेतन",
    # the result (static/t/pay-bonus.js)
    "Enter your yearly salary without the bonus, so we know which slab the bonus lands in.":
        "बोनस के बिना अपना साल का वेतन डालें, ताकि पता चले कि बोनस किस स्लैब में पड़ता है।",
    "Enter the bonus you expect.": "जितना बोनस मिलने की उम्मीद है, वह डालें।",
    "Tax on the bonus": "बोनस पर कर", "Share of the bonus": "बोनस का हिस्सा", "Bonus": "बोनस",
    "Taken as employer NPS": "नियोक्ता के NPS में डाला",
    "Tax on the bonus, with cess": "बोनस पर कर, सेस समेत", "Bonus in your bank": "बैंक में आया बोनस",
    "Usual monthly TDS": "आम महीने का TDS", "TDS in the bonus month": "बोनस वाले महीने का TDS",
    "Part of the bonus": "बोनस का हिस्सा", "Your taxable income there": "वहाँ आपकी कर योग्य आय",
    "Tax on it": "उस पर कर", "Rate": "दर", "Why": "क्यों",
    "Covered by the rebate": "छूट (rebate) में ढका", "Rebate fading out (marginal relief)": "छूट घटती हुई (सीमांत राहत)",
    "Surcharge starting (marginal relief)": "अधिभार शुरू (सीमांत राहत)", "Below the slabs: no tax": "स्लैब से नीचे: कोई कर नहीं",
    "Taking part as employer NPS": "कुछ हिस्सा नियोक्ता के NPS में", "All in cash": "सब नक़द",
    "Cash in hand": "हाथ में नक़द", "Goes into your NPS account": "आपके NPS खाते में जाता है", "Tax saved": "बचा कर",
    "Lines this bonus crosses.": "यह बोनस कौन-सी रेखाएँ पार करता है।", "No new line.": "कोई नई रेखा नहीं।",
    "Option.": "विकल्प।", "NPS limit.": "NPS की सीमा।",
    "Your salary, before the bonus": "बोनस से पहले आपका वेतन", "Tax on your salary alone": "सिर्फ़ वेतन पर कर",
    "Add the bonus": "बोनस जोड़ें", "Tax on salary plus bonus": "वेतन और बोनस पर कर",
    "The two figures subtracted": "दोनों आँकड़ों का फ़र्क़", "Bonus in hand": "हाथ में बोनस",
    "Bonus − tax on it": "बोनस − उस पर कर", "Bonus − NPS − tax on it": "बोनस − NPS − उस पर कर",
    "Your employer may spread the extra tax over the months left in the year instead of cutting it all in the bonus month. Either way the year’s tax is the same, and any excess comes back as a refund when you file.":
        "नियोक्ता अतिरिक्त कर पूरा बोनस वाले महीने में काटने की जगह साल के बचे महीनों में बाँट सकता है। दोनों तरह साल का कर वही रहता है, और ज़्यादा कटा पैसा रिटर्न भरने पर रिफ़ंड में लौटता है।",
    "The bonus is added to your salary and taxed in the year it is paid, not the year it is earned for.":
        "बोनस आपके वेतन में जुड़ता है और उस साल कर योग्य है जिसमें वह मिलता है, उस साल नहीं जिसके काम के लिए मिला।",
    "Table: Part of the bonus (scrollable)": "तालिका: बोनस का हिस्सा (स्क्रॉल करें)",
    "Taking part as employer NPS (scrollable)": "कुछ हिस्सा नियोक्ता के NPS में (स्क्रॉल करें)",
    "Part of the bonus,Taxable income there,Tax,Rate": "बोनस का हिस्सा,वहाँ कर योग्य आय,कर,दर",
}

_CR = "surcharge of (" + r"\d+%" + ") starts on the tax, with marginal relief so you never pay more than the extra income"
P = [
    (r"^You keep <em>" + A + r"</em> of your " + A + r" bonus$", "आपके " + "$2 के बोनस में से <em>$1</em> आपके हाथ में बचते हैं"),
    (r"^You keep " + A + r" of your " + A + r" bonus$", "आपके $2 के बोनस में से $1 आपके हाथ में बचते हैं"),
    (r"^Tax on it is " + A + r", " + RATE + r" of the bonus, though the top slice is taxed at " + RATE + r"\. Your payslip for the bonus month should show about " + A + r" of tax cut\.$",
     "इस पर कर $1 है, बोनस का $2, हालाँकि सबसे ऊपर के हिस्से पर $3 कर लगता है। बोनस वाले महीने की सैलरी स्लिप पर लगभग $4 का कर कटा दिखना चाहिए।"),
    (r"^Tax on it is " + A + r", " + RATE + r" of the bonus\. Your payslip for the bonus month should show about " + A + r" of tax cut\.$",
     "इस पर कर $1 है, बोनस का $2। बोनस वाले महीने की सैलरी स्लिप पर लगभग $3 का कर कटा दिखना चाहिए।"),
    (r"^" + LK + r" to " + LK + r"$", "$1 से $2"),
    (r"^" + RATE + r" slab$", "$1 का स्लैब"),
    (r"^" + RATE + r" slab with " + RATE + r" surcharge$", "$1 का स्लैब, $2 अधिभार के साथ"),
    (r"^" + A + r" to NPS$", "$1 NPS में"),
    (r"^Employer NPS comes off your income up to (14%|10% \(14% for government staff\)) of basic pay and DA, " + A + r" a year on a basic of " + A + r"\. The money is locked until 60 apart from limited withdrawals, and part of what you take out later is taxed\.$",
     "नियोक्ता का NPS मूल वेतन और DA के $1 तक आपकी आय से घटता है, यानी " + "$3 के मूल वेतन पर साल में $2। यह पैसा 60 की उम्र तक बंद रहता है (कुछ सीमित निकासी छोड़कर), और बाद में निकाली रकम का कुछ हिस्सा कर योग्य है।"),
    (r"^ ?Your taxable income goes from " + LK + r" to " + LK + r"\. It crosses (.+)\. ?$", " आपकी कर योग्य आय $1 से $2 हो जाती है। यह पार करती है: $3। "),
    (r"^ ?Your taxable income goes from " + LK + r" to " + LK + r", all inside one tax slab, so the whole bonus is taxed at the same rate: " + RATE + r" with cess\. ?$",
     " आपकी कर योग्य आय $1 से $2 हो जाती है, सब एक ही स्लैब में, इसलिए पूरे बोनस पर एक ही दर से कर लगता है: सेस समेत $3। "),
    (r"^ ?Your taxable income goes from " + LK + r" to " + LK + r", all inside one tax slab, so the whole bonus is taxed at the same rate\. ?$",
     " आपकी कर योग्य आय $1 से $2 हो जाती है, सब एक ही स्लैब में, इसलिए पूरे बोनस पर एक ही दर से कर लगता है। "),
    (r"^(the [^<>;]+); (the [^<>;]+); (the [^<>;]+); (the [^<>;]+); (the [^<>]+)$", "$1; $2; $3; $4; $5"),   # many lines: fewer levels deep
    (r"^(the [^<>]+?); (the [^<>]+)$", "$1; $2"),
    (r"^the " + RATE + r" slab, which starts at " + LK + r"$", "$1 का स्लैब, जो $2 से शुरू होता है"),
    (r"^the " + LK + r" rebate line: tax is nil up to it, and the rebate fades out over the next stretch$",
     "$1 की छूट (rebate) रेखा: उस तक कर शून्य है, और उसके बाद के हिस्से में छूट धीरे-धीरे ख़त्म होती है"),
    (r"^the end of marginal relief, which is still capping your tax$", "सीमांत राहत का अंत, जो अभी आपके कर को सीमित कर रही है"),
    (r"^the " + LK + r" line, above which the old-regime rebate of up to " + A + r" is lost$", "$1 की रेखा, जिसके ऊपर पुरानी व्यवस्था की $2 तक की छूट (rebate) चली जाती है"),
    (r"^the " + LK + r" surcharge line: " + _CR + r"$", "$1 की अधिभार रेखा: कर पर $2 अधिभार शुरू होता है, सीमांत राहत के साथ ताकि आप अतिरिक्त आय से ज़्यादा कभी न दें"),
    (r"^ ?If your employer lets you, taking " + A + r" of it as employer NPS would save " + A + r" in tax this year\.$",
     " अगर नियोक्ता अनुमति दे, तो इसमें से $1 नियोक्ता के NPS में डालने से इस साल $2 कर बचेगा।"),
    (r"^ ?Only " + A + r" can go in tax-free, so that is what was used\.$", " सिर्फ़ $1 कर-मुक्त जा सकते हैं, इसलिए उतना ही लिया गया।"),
    (r"^Taxable income " + A + r" in the (new|old) regime, with cess$", "$2 व्यवस्था में कर योग्य आय $1, सेस समेत"),
    (r"^" + A + r" less " + A + r" taken as employer NPS$", "$1 में से $2 नियोक्ता के NPS में"),
    (r"^Usual monthly TDS " + A + r" \(a twelfth of the year’s tax before the bonus\) plus the tax on the bonus$",
     "आम महीने का TDS $1 (बोनस से पहले के साल के कर का बारहवाँ हिस्सा) और बोनस पर कर"),
    (r"^On a bonus of " + A + r" I keep about " + A + r" after tax\.$", "$1 के बोनस में से कर के बाद मेरे हाथ में लगभग $2 बचते हैं।"),
]
