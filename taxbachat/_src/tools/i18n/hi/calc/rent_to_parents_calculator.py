"""Hindi page hi/rent-to-parents-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-parents.js with t/allow-common.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RATE

Y = C.TAX_YEAR

PAGE = dict(
    name="माता-पिता को किराया कैलकुलेटर",
    title=f"माता-पिता को किराया कैलकुलेटर: HRA बचत और उनका कर, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="जिस घर के मालिक आपके माता या पिता हैं, उन्हें किराया देने पर आपकी HRA बचत, उस किराये पर उनका कर, और परिवार के हाथ में कितना बचता है, यह देखें।",
    blurb="माता या पिता के घर का किराया: आपकी HRA बचत, उस पर उनका कर, और परिवार को कुल कितना बचता है।",
    h1="माता-पिता को किराया कैलकुलेटर",
    lede="अगर आप ऐसे घर में रहते हैं जिसके मालिक आपके माता या पिता हैं, तो उन्हें किराया देकर आपके HRA का कुछ हिस्सा कर-मुक्त हो सकता है। लेकिन किराया "
         "उनकी आय बन जाता है। देखें आप कितना बचाते हैं, वे कितना कर देते हैं, और परिवार के हाथ में कितना रहता है।",
    small="मानकर चला गया है कि घर एक माता या पिता का है, आप दोनों निवासी हैं और दोनों अपनी सस्ती व्यवस्था चुनते हैं; पारिवारिक पेंशन को पेंशन की तरह गिना गया है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "आपका HRA: आपकी HRA छूट इन तीनों में सबसे कम है: मिलने वाला HRA, किराया घटा मूल वेतन और DA का 10%, और मूल वेतन और DA का 50% (या 40%)। यह सिर्फ़ पुरानी व्यवस्था में गिनी जाती है।",
        "माता-पिता की तरफ़: घर का किराया उनकी मकान की संपत्ति से आय है। उनका भरा संपत्ति कर घटता है, फिर मरम्मत के लिए सीधा 30%। बाक़ी उनकी आय में जुड़ता है।",
        "परिवार का शुद्ध फ़ायदा: आपकी कर बचत घटा उनका अतिरिक्त कर। सबसे ज़्यादा फ़ायदा तब, जब आपकी दर ऊँची और उनकी कम हो: नई व्यवस्था में ₹12 लाख तक की कर योग्य आय वाले माता-पिता कोई कर नहीं देते।"]),
          ("एक उदाहरण", [
        "रवि ₹30 लाख कमाता है, मूल वेतन ₹12 लाख और HRA ₹6 लाख, और पुणे में अपनी माँ के फ़्लैट में रहता है। पुरानी व्यवस्था की उसकी दूसरी कटौतियाँ ₹4.25 लाख हैं। "
        "वह माँ को महीने का ₹50,000 देता है, साल का ₹6 लाख।",
        "उसकी HRA छूट ₹6,00,000, ₹6,00,000 − ₹1,20,000 = ₹4,80,000, और ₹12,00,000 का 50% = ₹6,00,000 में सबसे कम है: ₹4,80,000।",
        "इसके बिना उसके लिए नई व्यवस्था ₹4,75,800 पर सस्ती है। इसके साथ पुरानी व्यवस्था ₹4,43,040 पर आ जाती है, यानी ₹32,760 की बचत।",
        "उसकी माँ, 65 साल, की ₹3 लाख पेंशन और ₹1 लाख ब्याज है। 30% घटाने के बाद किराया ₹4,20,000 जोड़ता है; उनकी आय ₹12 लाख से कम रहती है, इसलिए नई व्यवस्था में वे कुछ नहीं देतीं।",
        "परिवार के साल में ₹32,760 बचते हैं।"]),
          ("शर्तें", [
        "घर माता या पिता का हो, अकेले या दूसरे माता-पिता के साथ। अपने या साझे मालिकाना हक़ वाले घर का किराया नहीं दिया जा सकता।",
        "हर महीने असली भुगतान, आपके खाते से उनके खाते में बैंक ट्रांसफ़र से। बिना पैसे के लेन-देन की नक़द रसीदें झूठा दावा हैं।",
        "आपके और मालिक के बीच किराया समझौता, उतने किराये पर जितना घर से असल में मिल सकता है।",
        "माता-पिता इसे अपने रिटर्न में मकान की संपत्ति से आय के रूप में दिखाएँ। विभाग आपके दावे को उनके रिटर्न से मिला सकता है।",
        "PAN और रिश्ता: किराया साल में ₹1 लाख से ज़्यादा हो तो नियोक्ता को माता-पिता का PAN दें। Form No. 124, जिसने Form 12BB की जगह ली, पूछता है कि मकान मालिक रिश्तेदार है या नहीं।",
        "महीने का ₹50,000 से ज़्यादा किराया हो तो आपको उस पर TDS काटना होगा: TDS दर खोजक देखें।"]),
          ("आम ग़लतियाँ", [
        "पति या पत्नी को किराया देना: आप घर साझा करते हैं, इसलिए यह आम तौर पर नहीं माना जाता।",
        "दोनों माता-पिता मालिक हों तब ज़्यादा आय वाले को किराया देना: किराया मालिकाना हिस्से के हिसाब से बँटता है, इसलिए रजिस्ट्री देख लें।",
        "पुरानी व्यवस्था महँगी होने पर भी किराया देना: नई व्यवस्था में HRA कुछ नहीं बचाता।",
        "भूल जाना कि किराया माता-पिता का पैसा है। वे इसे लौटाएँ तो वह उपहार है, और इंतज़ाम असली होना चाहिए।"]),
          ("सवाल", [
        "क्या माता-पिता को इस पर कर देना होगा? किराया उनकी आय है। 30% घटाने के बाद यह उनकी दूसरी आय में जुड़ता है; पेंशन और थोड़े ब्याज के साथ भी बहुत से माता-पिता कुछ नहीं देते, "
        "क्योंकि नई व्यवस्था में ₹12 लाख तक की कर योग्य आय पर कोई कर नहीं।",
        "घर दोनों माता-पिता का है। किराया किसे दूँ? साझे घर का किराया हर मालिक के हिस्से के हिसाब से बँटता है, और हर कोई अपना हिस्सा दिखाता है। हर माता-पिता का अपने हिस्से पर कर निकालें।",
        "मुझे HRA नहीं मिलता। क्या फिर भी माता-पिता को किराया दे सकता हूँ? आप इसकी जगह 80GG में कटौती ले सकते हैं: HRA कैलकुलेटर देखें।",
        "क्या माता-पिता किराया मुझ पर ख़र्च कर सकते हैं? भुगतान के बाद यह उनका पैसा है। अगर यह सीधे आपके पास लौट आए, तो इंतज़ाम असली नहीं है।"])])

W = {"old regime": "पुरानी व्यवस्था", "new regime": "नई व्यवस्था"}

E = {
    # the form (tools/allowances.py)
    "Only DA your terms of employment count as salary; blank if none": "सिर्फ़ वह DA जिसे नौकरी की शर्तें वेतन मानती हैं; न हो तो खाली छोड़ें",
    "House rent allowance in your salary": "आपके वेतन में मकान किराया भत्ता", "Where the home is": "घर कहाँ है",
    "Rent you would pay a year": "साल में आप जितना किराया देंगे", "A fair rent for the part of the home you use": "घर के जिस हिस्से में आप रहते हैं, उसका उचित किराया",
    "Property tax your parent pays": "माता-पिता का भरा संपत्ति कर", "Optional: only the share for the part you rent": "वैकल्पिक: सिर्फ़ किराये वाले हिस्से का",
    "Your parent who owns the home": "घर के मालिक माता या पिता", "Their age": "उनकी उम्र",
    "Pension or salary a year": "साल की पेंशन या वेतन", "Taxed as salary, after the standard deduction": "मानक कटौती के बाद वेतन की तरह कर योग्य",
    "Interest and other income a year": "साल का ब्याज और दूसरी आय", "Bank interest and the like": "बैंक ब्याज वग़ैरह",
    "Their old-regime deductions": "पुरानी व्यवस्था में उनकी कटौतियाँ",
    "80C, 80D, 80TTB and the like (now sections 123 to 154)": "80C, 80D, 80TTB वग़ैरह (अब धारा 123 से 154)",
    "Your other income and old-regime deductions": "आपकी दूसरी आय और पुरानी व्यवस्था की कटौतियाँ",
    "Your other deductions in the old regime": "पुरानी व्यवस्था में आपकी दूसरी कटौतियाँ",
    "80C, 80D, NPS (now sections 123 to 126), home-loan interest": "80C, 80D, NPS (अब धारा 123 से 126), गृह ऋण का ब्याज",
    "Your other income a year": "साल की आपकी दूसरी आय",
    # results (static/t/allow-parents.js)
    "Enter your basic pay, your HRA and the rent you would pay your parent.": "अपना मूल वेतन, HRA और माता-पिता को दिया जाने वाला किराया डालें।",
    "Enter the rent you would pay your parent for the year.": "साल में माता-पिता को दिया जाने वाला किराया डालें।",
    "Enter the HRA in your salary. With no HRA, rent to a parent can still count for 80GG: see the HRA calculator.":
        "अपने वेतन का HRA डालें। HRA न हो तो भी माता-पिता का किराया 80GG में गिना जा सकता है: HRA कैलकुलेटर देखें।",
    "Enter your basic pay: the HRA limits are worked out on basic pay and DA.": "अपना मूल वेतन डालें: HRA की सीमाएँ मूल वेतन और DA पर निकलती हैं।",
    "Enter your gross salary, so your tax can be worked out in each regime.": "अपना कुल वेतन डालें, ताकि हर व्यवस्था में आपका कर निकाला जा सके।",
    "Your gross salary is less than your basic pay, DA and HRA together. Gross salary includes all three: check the figures.":
        "आपका कुल वेतन मूल वेतन, DA और HRA के जोड़ से कम है। कुल वेतन में तीनों शामिल होते हैं: आँकड़े जाँचें।",
    "The property tax is more than the rent. Enter only the property tax for the part of the home you rent.":
        "संपत्ति कर किराये से ज़्यादा है। सिर्फ़ उतना संपत्ति कर डालें जितना किराये वाले हिस्से का है।",
    "You save": "आपकी बचत", "Your parent pays": "माता-पिता देते हैं", "Family, net": "परिवार, कुल",
    "Your tax-free HRA": "आपका कर-मुक्त HRA", "Your tax without it": "इसके बिना आपका कर",
    "Your tax with it (old regime)": "इसके साथ आपका कर (पुरानी व्यवस्था)", "Your tax with it (new regime)": "इसके साथ आपका कर (नई व्यवस्था)",
    "Rent your parent declares, after property tax": "माता-पिता का दिखाया किराया, संपत्ति कर के बाद",
    "Added to your parent’s income": "माता-पिता की आय में जुड़ा", "Your parent’s tax before": "माता-पिता का पहले का कर",
    "Your parent’s tax after (new regime)": "माता-पिता का बाद का कर (नई व्यवस्था)", "Your parent’s tax after (old regime)": "माता-पिता का बाद का कर (पुरानी व्यवस्था)",
    "Your salary for HRA": "HRA के लिए आपका वेतन", "Limit 1: HRA you get": "सीमा 1: आपको मिलने वाला HRA",
    "Your tax without the rent": "किराये के बिना आपका कर", "Your tax with it": "इसके साथ आपका कर",
    "For repairs, whatever is spent": "मरम्मत के लिए, असल ख़र्च चाहे जो हो", "Your parent’s income from the house": "मकान से माता-पिता की आय",
    "Your parent’s tax after": "माता-पिता का बाद का कर", "Family saving": "परिवार की बचत",
    "Your saving minus your parent’s extra tax": "आपकी बचत घटा माता-पिता का अतिरिक्त कर",
    "Your parent must own the home, the rent must really move from your bank account to theirs each month, and your parent must show it as income from house property in their return. The department can match your claim with their return.":
        "घर माता या पिता का होना चाहिए, किराया हर महीने सच में आपके बैंक खाते से उनके खाते में जाना चाहिए, और उन्हें इसे अपने रिटर्न में मकान की संपत्ति से आय के रूप में दिखाना होगा। विभाग आपके दावे को उनके रिटर्न से मिला सकता है।",
    "HRA counts only in the old regime; your parent can be in either regime. We assume each of you picks the cheaper one.":
        "HRA सिर्फ़ पुरानी व्यवस्था में गिना जाता है; माता-पिता किसी भी व्यवस्था में हो सकते हैं। हमने माना है कि आप दोनों अपनी सस्ती व्यवस्था चुनते हैं।",
    "Rent above ₹50,000 a month means you have to deduct TDS from it and deposit it: see the <a href=\"../tds-rate-finder/\">TDS rate finder</a>.":
        "महीने का ₹50,000 से ज़्यादा किराया हो तो आपको उस पर TDS काटकर जमा करना होगा: <a href=\"../tds-rate-finder/\">TDS दर खोजक</a> देखें।",
    "Rent a year": "साल का किराया",
}

_PAN = (r" Your rent is over ₹1 lakh a year: give your employer your parent’s name, address and PAN in Form No\. 124 \(it replaced Form 12BB\), "
        r"which also asks whether the landlord is a relative\.")
_PAN_HI = (" आपका किराया साल में ₹1 लाख से ज़्यादा है: नियोक्ता को Form No. 124 (जिसने Form 12BB की जगह ली) में माता-पिता का नाम, पता और PAN दें; "
           "यह फ़ॉर्म यह भी पूछता है कि मकान मालिक रिश्तेदार है या नहीं।")
_NOHRA = r"^<b>No HRA exemption\.</b> The rent is not more than 10% of your basic pay and DA \(" + A + r"\), so none of your HRA becomes tax-free\."
_NOHRA_HI = "<b>कोई HRA छूट नहीं।</b> किराया आपके मूल वेतन और DA के 10% ($1) से ज़्यादा नहीं है, इसलिए आपके HRA का कोई हिस्सा कर-मुक्त नहीं होता।"
_NEW = (r"^<b>The new regime still wins for you\.</b> Even with " + A + r" of tax-free HRA, your old-regime tax \(" + A + r"\) is more than your new-regime tax \("
        + A + r"\)\. HRA counts only in the old regime, so the rent saves you nothing\.")
_NEW_HI = ("<b>आपके लिए नई व्यवस्था अब भी जीतती है।</b> $1 के कर-मुक्त HRA के साथ भी पुरानी व्यवस्था में आपका कर ($2) नई व्यवस्था के कर ($3) से ज़्यादा है। "
           "HRA सिर्फ़ पुरानी व्यवस्था में गिना जाता है, इसलिए किराये से आपकी कोई बचत नहीं।")
_ZERO = r"^<b>Your parent pays no tax on it\.</b> After the 30% deduction, " + A + r" is added to their income and their tax stays at " + A + r"\."
_ZERO_HI = "<b>माता-पिता इस पर कोई कर नहीं देते।</b> 30% घटाने के बाद $1 उनकी आय में जुड़ता है और उनका कर $2 ही रहता है।"
_RATE = (r"^<b>Your parent’s rate matters\.</b> Your parent pays about " + RATE + r" on the rent after the 30% deduction; you save about " + RATE
         + r" on your exemption\.")
_RATE_HI = "<b>माता-पिता की दर मायने रखती है।</b> 30% घटाने के बाद किराये पर माता-पिता लगभग $1 देते हैं; आप अपनी छूट पर लगभग $2 बचाते हैं।"

P = [
    (r"^Your family saves <em>" + A + r"</em> a year$", "आपके परिवार के साल में <em>$1</em> बचते हैं"),
    (r"^Your family saves " + A + r" a year$", "आपके परिवार के साल में $1 बचते हैं"),
    (r"^This costs your family <em>" + A + r"</em> a year more$", "इससे आपके परिवार का साल में <em>$1</em> ज़्यादा ख़र्च होता है"),
    (r"^This costs your family " + A + r" a year more$", "इससे आपके परिवार का साल में $1 ज़्यादा ख़र्च होता है"),
    (r"^You save " + A + r" in tax; your parent pays " + A + r" more on the rent\. The rent itself stays in the family\.$",
     "आप $1 कर बचाते हैं; किराये पर माता-पिता $2 ज़्यादा कर देते हैं। किराया ख़ुद परिवार में ही रहता है।"),
    (_NOHRA + _PAN + "$", _NOHRA_HI + _PAN_HI), (_NOHRA + "$", _NOHRA_HI),
    (_NEW + _PAN + "$", _NEW_HI + _PAN_HI), (_NEW + "$", _NEW_HI),
    (_ZERO + _PAN + "$", _ZERO_HI + _PAN_HI), (_ZERO + "$", _ZERO_HI),
    (_RATE + _PAN + "$", _RATE_HI + _PAN_HI), (_RATE + "$", _RATE_HI),
    (r"^Cheaper of old " + A + r" and new " + A + r"$", "पुरानी $1 और नई $2 में से सस्ती"),
    (r"^Your tax with it \((old regime|new regime)\)$", "इसके साथ आपका कर ($1)"),
    (r"^Your parent’s tax after \((old regime|new regime)\)$", "माता-पिता का बाद का कर ($1)"),
    (r"^Paying rent to my parent saves our family " + A + r" a year in tax\.$", "माता-पिता को किराया देने से हमारे परिवार का साल में $1 कर बचता है।"),
    (r"^Paying rent to my parent would cost our family " + A + r" a year more in tax\.$", "माता-पिता को किराया देने से हमारे परिवार का साल में $1 ज़्यादा कर लगेगा।"),
]
