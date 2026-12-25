"""Hindi page hi/employer-nps-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-nps.js with t/allow-common.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RATE

Y = C.TAX_YEAR

PAGE = dict(
    name="नियोक्ता NPS कैलकुलेटर",
    title=f"नियोक्ता NPS कैलकुलेटर: 80CCD(2) से कर बचत, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="नियोक्ता का NPS योगदान कितना कर बचाता है, आपके हाथ में आने वाले वेतन पर उसका क्या असर है, और 60 की उम्र तक पेंशन का कोष कितना बनता है, यह देखें।",
    blurb="नियोक्ता का NPS योगदान कितना कर बचाता है, हाथ में आने वाले वेतन पर असर, और 60 पर पेंशन कोष।",
    h1="नियोक्ता NPS कैलकुलेटर",
    lede="आपका नियोक्ता आपके वेतन का एक हिस्सा राष्ट्रीय पेंशन प्रणाली (NPS) में डाल सकता है। यह दोनों व्यवस्थाओं में आपकी आय से घटता है, नई व्यवस्था में "
         "मूल वेतन और DA के 14% तक। देखें कितना कर बचता है, हाथ में आने वाला वेतन कितना बदलता है, और 60 तक यह कितना बढ़ता है।",
    small="मानकर चला गया है कि योगदान आपके वेतन में से आता है, आप निवासी हैं, और रिटर्न व वेतन बढ़ोतरी वही है जो आपने डाली। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "नियोक्ता पैसा डालता है: नियोक्ता आपके NPS खाते में पैसा डालता है, आम तौर पर आपके वेतन के किसी कर योग्य हिस्से, जैसे विशेष भत्ते, में से निकालकर।",
        "यह वेतन में जुड़ता है, फिर घटता है: योगदान वेतन गिना जाता है (2025 के अधिनियम की धारा 16(k)) और फिर कटौती के रूप में घटता है (धारा 124, पुराना 80CCD(2)), "
        "नई व्यवस्था में मूल वेतन और DA के 14% तक, पुरानी में 10% तक (केंद्र और राज्य सरकार के नियोक्ता के लिए 14%)।",
        "हाथ में आने वाला वेतन योगदान से कम घटता है: जो कर बचता है, वह उस पैसे का कुछ हिस्सा पूरा कर देता है जो बैंक खाते की जगह NPS में जाता है।",
        "₹7.5 लाख की सीमा पर नज़र रखें: EPF, NPS और सुपरएनुएशन में नियोक्ता का कुल पैसा साल में ₹7.5 लाख से ऊपर हो तो ऊपर वाला हिस्सा अनुलाभ की तरह कर योग्य है "
        "(धारा 17(1)(h)), और हर साल उस अतिरिक्त पर मिला रिटर्न भी (धारा 17(1)(i) और नियम 16)।"]),
          ("एक उदाहरण", [
        "मूल वेतन ₹12 लाख, कुल वेतन ₹25 लाख, नई व्यवस्था। 14% पर नियोक्ता का NPS ₹1,68,000 है।",
        "इसके बिना: ₹25,00,000 − ₹75,000 = ₹24,25,000 कर योग्य; कर ₹3,07,500 और उपकर (cess) मिलाकर ₹3,19,800।",
        "इसके साथ: ₹24,25,000 − ₹1,68,000 = ₹22,57,000 कर योग्य; कर ₹2,64,250 और उपकर मिलाकर ₹2,74,820।",
        "साल में ₹44,980 कर बचता है। हाथ में आने वाला वेतन ₹1,68,000 − ₹44,980 = ₹1,23,020 घटता है, जबकि हर साल ₹1,68,000 पेंशन में जाता है।"]),
          (f"{Y} के नियम", [
        "नई व्यवस्था में 14%, हर नियोक्ता के लिए; पुरानी में 10%, निजी नियोक्ताओं और सरकारी कंपनियों के लिए, केंद्र और राज्य सरकार के लिए 14% (धारा 124(1) और (2))।",
        "मूल वेतन और वह DA जिसे नौकरी की शर्तें वेतन मानती हैं; कोई दूसरा भत्ता नहीं।",
        "80C से अलग: यह 80C (अब धारा 123) की ₹1.5 लाख की सीमा या अपने NPS के अतिरिक्त ₹50,000 में से नहीं लेता।",
        "साल में ₹7.5 लाख: नियोक्ता के EPF, NPS और सुपरएनुएशन, तीनों को मिलाकर यही सीमा है।",
        "60 तक बंद: कुछ सीमित आंशिक निकासी को छोड़कर।"]),
          ("आम ग़लतियाँ", [
        "पुरानी व्यवस्था में निजी नियोक्ता से 14% माँगना: सिर्फ़ 10% घटता है; बाक़ी पर कर लगता है।",
        "दूसरी सुविधाओं के लिए मूल वेतन घटाना: इससे NPS की सीमा, EPF और ग्रेच्युटी भी घटती है।",
        "पूरे मूल वेतन पर EPF और 14% पर NPS हो, तब ₹7.5 लाख की सीमा भूल जाना।",
        "60 पर पूरे कोष को नकद मान लेना: इसका एक हिस्सा वार्षिकी (annuity) ख़रीदने में जाना ज़रूरी है, और उसकी पेंशन पर कर लगता है।"]),
          ("सवाल", [
        "क्या नई व्यवस्था में नियोक्ता NPS फ़ायदेमंद है? नई व्यवस्था में बची गिनी-चुनी कटौतियों में से यह एक है, इसलिए वहाँ कर घटाने का यह मुख्य तरीक़ा है। क़ीमत यह है कि पैसा 60 तक बंद रहता है।",
        "क्या मेरा अपना NPS योगदान यहाँ गिना जाता है? नहीं। आपका अपना योगदान 80CCD(1) और 80CCD(1B) में आता है, सिर्फ़ पुरानी व्यवस्था में; NPS कैलकुलेटर देखें।",
        "अगर नियोक्ता NPS वेतन के ऊपर से देता है? तब आपके हाथ में आने वाला वेतन बिल्कुल नहीं घटता: आप उस पैसे पर कर बचाते हैं जो आपको वेतन में कभी मिला ही नहीं।",
        "क्या नौकरी के दौरान रिटर्न पर कर लगता है? नहीं, जब तक नियोक्ता का EPF, NPS और सुपरएनुएशन साल में ₹7.5 लाख से ऊपर न जाए; तब हर साल अतिरिक्त पर मिले रिटर्न पर कर लगता है।"])])

W = {
    "New regime": "नई व्यवस्था", "Old regime": "पुरानी व्यवस्था", "new regime": "नई व्यवस्था", "old regime": "पुरानी व्यवस्था",
    ", for a government employer": ", सरकारी नियोक्ता के लिए", ", for a private employer": ", निजी नियोक्ता के लिए",
}

E = {
    # the form (tools/allowances.py)
    "Dearness allowance a year": "साल का महँगाई भत्ता (DA)",
    "Only DA your terms of employment count as salary; blank if none": "सिर्फ़ वह DA जिसे नौकरी की शर्तें वेतन मानती हैं; न हो तो खाली छोड़ें",
    "Including any employer NPS you already get": "अभी मिल रहे नियोक्ता NPS समेत",
    "Your employer": "आपका नियोक्ता", "Private or PSU": "निजी या सरकारी कंपनी (PSU)",
    "Employer’s contribution": "नियोक्ता का योगदान",
    "Employer NPS, % of basic pay and DA": "नियोक्ता NPS, मूल वेतन और DA का %",
    "Blank for the most you can deduct": "जितना ज़्यादा से ज़्यादा घट सकता है, उसके लिए खाली छोड़ें",
    "Employer’s EPF a year": "साल का नियोक्ता EPF", "Often the same as yours, 12% of basic pay": "अक्सर आपके जितना, मूल वेतन का 12%",
    "Employer’s superannuation fund a year": "साल का नियोक्ता सुपरएनुएशन फ़ंड", "If any": "अगर हो",
    "Your age and the pension pot": "आपकी उम्र और पेंशन कोष", "To work out the pot at 60": "60 पर कोष निकालने के लिए",
    "Return a year, %": "साल का रिटर्न, %", "An assumption: 9% if blank": "एक अनुमान: खाली हो तो 9%",
    "Pay rise a year, %": "साल की वेतन बढ़ोतरी, %", "An assumption: 5% if blank": "एक अनुमान: खाली हो तो 5%",
    "80C, 80D (now sections 123 and 126), HRA exemption, home-loan interest": "80C, 80D (अब धारा 123 और 126), HRA छूट, गृह ऋण का ब्याज",
    "Other income and old-regime deductions": "दूसरी आय और पुरानी व्यवस्था की कटौतियाँ",
    # results (static/t/allow-nps.js)
    "Enter your basic pay: the NPS limit is a share of basic pay and DA.": "अपना मूल वेतन डालें: NPS की सीमा मूल वेतन और DA का एक हिस्सा है।",
    "Enter your gross salary, so the tax can be worked out.": "अपना कुल वेतन डालें, ताकि कर निकाला जा सके।",
    "Your gross salary is less than your basic pay and DA. Gross salary includes both: check the figures.":
        "आपका कुल वेतन मूल वेतन और DA से कम है। कुल वेतन में दोनों शामिल होते हैं: आँकड़े जाँचें।",
    "Enter the contribution as a percentage of basic pay and DA, from 0 to 100.": "योगदान मूल वेतन और DA के प्रतिशत के रूप में डालें, 0 से 100 तक।",
    "Returns or pay rises above 30% a year aren’t realistic: lower them.": "साल में 30% से ज़्यादा रिटर्न या वेतन बढ़ोतरी असली नहीं है: इन्हें कम करें।",
    "That contribution is more than your whole salary. Lower the percentage.": "यह योगदान आपके पूरे वेतन से ज़्यादा है। प्रतिशत कम करें।",
    "Contribution": "योगदान", "Tax with it": "इसके साथ कर", "Take-home change": "हाथ में आने वाले वेतन में बदलाव",
    "Employer’s NPS a year": "साल का नियोक्ता NPS", "Deducted from your income": "आपकी आय से घटा",
    "Tax saved a year": "साल में बचा कर", "Extra tax a year": "साल में ज़्यादा कर", "Take-home change a year": "साल में हाथ में आने वाले वेतन में बदलाव",
    "Pension pot at 60 from this": "इससे 60 पर पेंशन कोष", "Of which contributions": "इसमें योगदान",
    "Taxed as a perk, above ₹7.5 lakh": "अनुलाभ की तरह कर योग्य, ₹7.5 लाख से ऊपर",
    "Returns on the excess, taxed (estimate)": "अतिरिक्त पर रिटर्न, कर योग्य (अंदाज़ा)",
    "Salary for the NPS limit": "NPS सीमा के लिए वेतन", "Deduction limit": "कटौती की सीमा", "Up to the limit": "सीमा तक",
    "Deducted": "घटाया गया", "The lower of the two": "दोनों में से कम", "Taxed as salary": "वेतन की तरह कर योग्य",
    "The part above the limit": "सीमा से ऊपर का हिस्सा", "Employer’s EPF, NPS and superannuation": "नियोक्ता का EPF, NPS और सुपरएनुएशन",
    "Above ₹7.5 lakh, taxed as a perk": "₹7.5 लाख से ऊपर, अनुलाभ की तरह कर योग्य",
    "Returns on the excess, taxed this year": "अतिरिक्त पर रिटर्न, इस साल कर योग्य",
    "Tax without employer NPS": "नियोक्ता NPS के बिना कर", "The same money paid as salary": "वही पैसा वेतन में मिलता तो",
    "Tax saved": "बचा कर", "Extra tax": "ज़्यादा कर", "Tax with it minus tax without": "इसके साथ कर घटा इसके बिना कर",
    "Change in take-home": "हाथ में आने वाले वेतन में बदलाव", "Tax saved minus the contribution": "बचा कर घटा योगदान",
    "Pension pot at 60": "60 पर पेंशन कोष",
    "This assumes your employer moves the contribution out of your salary, as most corporate NPS plans do. If it is paid on top of your salary, your take-home doesn’t fall at all.":
        "यह मानता है कि नियोक्ता योगदान आपके वेतन में से निकालता है, जैसा ज़्यादातर कंपनी NPS योजनाओं में होता है। अगर यह वेतन के ऊपर से मिलता है, तो आपके हाथ में आने वाला वेतन बिल्कुल नहीं घटता।",
    "The pot is before tax and inflation, at the return you chose. At 60 part of it can come out as a lump sum, tax-free up to 60% of the pot; PFRDA’s rules set how much must buy an annuity, and the pension from it is taxed.":
        "कोष कर और महँगाई से पहले का है, आपके चुने रिटर्न पर। 60 पर इसका एक हिस्सा एकमुश्त निकल सकता है, कोष के 60% तक कर-मुक्त; कितना हिस्सा वार्षिकी (annuity) ख़रीदने में जाएगा, यह PFRDA के नियम तय करते हैं, और उससे मिली पेंशन पर कर लगता है।",
    "When the NPS is above the deductible limit and the total is also above ₹7.5 lakh, this adds both, as the two rules read. Ask your employer how its payroll treats it.":
        "जब NPS घटने वाली सीमा से ऊपर हो और कुल भी ₹7.5 लाख से ऊपर हो, तो दोनों नियमों के शब्दों के हिसाब से यह दोनों जोड़ता है। नियोक्ता से पूछें कि उसका पेरोल इसे कैसे गिनता है।",
    "Tax without": "बिना कर", "Tax with": "साथ में कर",
}

P = [
    (r"^Employer NPS saves you <em>" + A + r"</em> in tax a year$", "नियोक्ता NPS से आपके साल में <em>$1</em> कर बचते हैं"),
    (r"^Employer NPS saves you " + A + r" in tax a year$", "नियोक्ता NPS से आपके साल में $1 कर बचते हैं"),
    (r"^Employer NPS adds <em>" + A + r"</em> to your tax a year$", "नियोक्ता NPS से आपका कर साल में <em>$1</em> बढ़ता है"),
    (r"^Employer NPS adds " + A + r" to your tax a year$", "नियोक्ता NPS से आपका कर साल में $1 बढ़ता है"),
    (r"^Your employer puts in " + A + r" \(" + RATE + r" of basic pay and DA\); you can deduct up to " + A + r" in the (new regime|old regime)\. If it comes out of your salary, your take-home falls by "
     + A + r" a year, " + A + r" a month, while " + A + r" goes into your pension\.$",
     "नियोक्ता $1 डालता है (मूल वेतन और DA का $2); $4 में आप $3 तक घटा सकते हैं। अगर यह आपके वेतन में से आता है, तो हाथ में आने वाला वेतन साल में $5, "
     "यानी महीने में $6 घटता है, जबकि $7 आपकी पेंशन में जाता है।"),
    (r"^Your employer puts in " + A + r"; the tax saved covers it, so your take-home doesn’t fall\.$",
     "नियोक्ता $1 डालता है; बचा कर इसे पूरा कर देता है, इसलिए हाथ में आने वाला वेतन नहीं घटता।"),
    (r"^<b>Over the ₹7\.5 lakh cap\.</b> Your employer’s EPF, NPS and superannuation come to " + A + r" a year; the " + A
     + r" above ₹7\.5 lakh is taxed as a perk, and so are the returns on it each year \(about " + A + r" this year at " + RATE + r", growing as the excess builds up\)\.(?: (.+))?$",
     "<b>₹7.5 लाख की सीमा से ऊपर।</b> नियोक्ता का EPF, NPS और सुपरएनुएशन साल में $1 है; ₹7.5 लाख से ऊपर के $2 पर अनुलाभ की तरह कर लगता है, और हर साल उस पर मिले "
     "रिटर्न पर भी (इस साल $4 पर लगभग $3, और अतिरिक्त बढ़ने के साथ यह बढ़ता है)। $5"),
    (r"^<b>Room under the ₹7\.5 lakh cap:</b> " + A + r"\. Your employer’s EPF, NPS and superannuation together stay under it, so none of it is taxed as a perk\.(?: (.+))?$",
     "<b>₹7.5 लाख की सीमा में बची जगह:</b> $1। नियोक्ता का EPF, NPS और सुपरएनुएशन मिलकर इससे नीचे है, इसलिए इसमें से कुछ भी अनुलाभ की तरह कर योग्य नहीं। $2"),
    (r"^" + A + r" of the NPS is above the " + RATE + r" limit and is taxed as salary; in the new regime the limit is 14%\.$",
     "NPS का $1 हिस्सा $2 की सीमा से ऊपर है और वेतन की तरह कर योग्य है; नई व्यवस्था में सीमा 14% है।"),
    (r"^" + A + r" of the NPS is above the " + RATE + r" limit and is taxed as salary\.$",
     "NPS का $1 हिस्सा $2 की सीमा से ऊपर है और वेतन की तरह कर योग्य है।"),
    (r"^<b>It adds tax instead of saving it\.</b> What is taxed as a perk or as salary is more than the deduction\. (.+)$",
     "<b>यह कर बचाने की जगह बढ़ाता है।</b> अनुलाभ या वेतन की तरह कर योग्य रक़म कटौती से ज़्यादा है। $1"),
    (r"^" + RATE + r" of it in the (new regime|old regime)(, for a government employer|, for a private employer|)$", "$2 में इसका $1$3"),
    (r"^" + RATE + r" of basic pay and DA$", "मूल वेतन और DA का $1"),
    (r"^" + A + r" \+ " + A + r" \+ " + A + r"$", "$1 + $2 + $3"),
    (r"^Half a year at " + RATE + r" \(rule 16\), an estimate$", "आधे साल के लिए $1 पर (नियम 16), एक अंदाज़ा"),
    (r"^(\d+) years of contributions rising " + RATE + r" a year, earning " + RATE + r"$", "$1 साल का योगदान, हर साल $2 बढ़ता हुआ, $3 कमाता हुआ"),
    (r"^(New regime|Old regime), up to " + RATE + r"$", "$1, $2 तक"),
    (r"^" + A + r" more tax$", "$1 ज़्यादा कर"),
    (r"^My employer’s NPS contribution saves me " + A + r" in tax a year\.$", "मेरे नियोक्ता का NPS योगदान मेरा साल में $1 कर बचाता है।"),
    (r"^My employer’s NPS contribution adds " + A + r" to my tax a year\.$", "मेरे नियोक्ता का NPS योगदान मेरा कर साल में $1 बढ़ाता है।"),
]
