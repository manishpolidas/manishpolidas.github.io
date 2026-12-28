"""Hindi page hi/salary-arrears-relief-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/leaving.py (the form), static/t/leave-arrears.js (the result)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2

PAGE = dict(
    name="वेतन बकाया (arrears) राहत कैलकुलेटर",
    title=f"वेतन बकाया (arrears) राहत कैलकुलेटर, धारा 157 (पुरानी 89), हिन्दी में | {C.SITE_NAME}",
    desc="पिछले सालों का वेतन देर से मिला? धारा 157 (पुरानी धारा 89) की राहत देखें: कितना कर बचता है, और Form 39 के आँकड़े।",
    blurb="पिछले सालों का वेतन देर से मिलने पर धारा 157 (पुरानी 89) की राहत: बचा कर और Form 39 के आँकड़े।",
    h1="वेतन बकाया (arrears) राहत कैलकुलेटर",
    lede="2026-27 में आपको पिछले सालों का वेतन मिला हो, तो उसका कर उन सालों में बाँटा जा सकता है। बकाया और अपनी आय डालें, और देखें "
         "कि आप कितनी राहत माँग सकते हैं।",
    small="उपकर (cess) से पहले का कर मिलाया जाता है, जैसा Form 39 करता है, और फिर राहत 4% उपकर से पहले आपका कर घटाती है। हर साल के "
          "लिए आपकी आज की उम्र ली गई है। पुरानी व्यवस्था के स्लैब 2017-18 से नहीं बदले; 2020-21 से 2022-23 की नई व्यवस्था इस पन्ने "
          "में शामिल है। " + SHORT,
    secs=[
        ("राहत कैसे काम करती है", [
            "<b>इस साल का कर, बकाये के साथ और बिना।</b> फ़र्क़ वह अतिरिक्त कर है जो बकाये से 2026-27 में आज के ऊँचे स्लैब पर लगा।",
            "<b>हर पिछले साल का कर, उसके हिस्से के साथ और बिना।</b> हर साल के बकाये का हिस्सा उस साल की आय में जोड़कर देखें कि तब "
            "कितना अतिरिक्त कर लगता।",
            "<b>राहत = इस साल बकाये पर कर − पिछले सालों का अतिरिक्त कर।</b> नतीजा शून्य या कम हो तो कोई राहत नहीं।",
            "<b>राहत माँगें।</b> रिटर्न से पहले ई-फ़ाइलिंग पोर्टल पर Form 39 भरें, फिर रिटर्न में राहत माँगें। 2026-27 से Form 39 ने "
            "Form 10E की जगह ली है; पिछले सालों के दावों के लिए पुराना Form 10E लागू है। आयकर विभाग के अपने FAQ कहते हैं कि अधिनियम "
            "में Form 39 की अलग अंतिम तारीख़ नहीं है; इसे रिटर्न से पहले भरें।"]),
        ("क्या गिना जाता है", [
            "बकाये या अग्रिम में मिला वेतन, बकाये में मिली पारिवारिक पेंशन, और कुछ एकमुश्त रकमें: ग्रेच्युटी, छँटनी मुआवज़ा, कम्यूटेड पेंशन।",
            "उसी साल का बकाया जिस साल मिला, योग्य नहीं है।",
            "यह तभी मदद करता है जब इस साल आपका स्लैब उन सालों से ऊँचा हो जिनका वेतन है।"]),
        ("आम गलतियाँ", [
            "Form 39 से पहले रिटर्न भरना। Form 39 के बिना राहत नहीं मिलती।",
            "पिछले साल की गलत आय लेना। कटौतियों के बाद की कुल आय लें, जैसी आपने भरी थी या भरी होती।",
            "पिछले सालों में दर ऊँची थी तब भी राहत की उम्मीद करना। तब यह शून्य है।",
            "पहले से कर-मुक्त एकमुश्त रकम पर इसे माँगना, जैसे धारा 10(10C) (अब धारा 19) के तहत VRS मुआवज़ा।"]),
        ("सवाल", [
            "<b>क्या धारा 89 ही अब भी धारा है?</b> आयकर अधिनियम, 2025 में यही राहत धारा 157(1) है; फ़ॉर्म आयकर नियम, 2026 के नियम 73 के "
            "तहत Form 39 है।",
            "<b>किस साल का फ़ॉर्म लागू है?</b> Form 39 कर वर्ष 2026-27 से है। 1 अप्रैल 2026 से पहले मिले बकाये के लिए पुराना Form 10E लागू है।",
            "<b>क्या पिछले सालों के लिए नई व्यवस्था ले सकते हैं?</b> वही व्यवस्था लें जिसमें आपने रिटर्न भरा। नई व्यवस्था में 2023-24 से "
            "2025-26 के स्लैब अलग हैं, और यह पन्ना हर साल का सही स्लैब लेता है।",
            "<b>राहत शून्य दिखे तो?</b> तब बकाया इस साल में जुड़ने से अतिरिक्त कर नहीं लगा रहा, और Form 39 मदद नहीं करेगा।"]),
    ])

W = {" (old regime)": " (पुरानी व्यवस्था)"}

E = {
    # the form (tools/leaving.py)
    "This year, 2026-27": "यह साल, 2026-27", "Your salary this year, without the arrears": "इस साल आपका वेतन, बकाये के बिना",
    "Gross salary for 2026-27 before the standard deduction": "2026-27 का कुल वेतन, मानक कटौती से पहले",
    "80C and the rest (now sections 123 to 154); ignored in the new regime": "80C और बाकी (अब धाराएँ 123 से 154); नई व्यवस्था में नहीं गिनी जातीं",
    "Regime this year": "इस साल की व्यवस्था", "Arrears for each earlier year": "हर पिछले साल का बकाया",
    "Add a row for each year the arrears cover. Tax years before 2020-21 had only the old regime.":
        "बकाया जितने सालों का है, हर साल की एक पंक्ति जोड़ें। 2020-21 से पहले के कर वर्षों में सिर्फ़ पुरानी व्यवस्था थी।",
    "The year the arrears are for": "बकाया किस साल का है", "Arrears for that year": "उस साल का बकाया",
    "The part of the payment that belongs to that year": "भुगतान का वह हिस्सा जो उस साल का है",
    "Your taxable income that year, without the arrears": "उस साल आपकी कर योग्य आय, बकाये के बिना",
    "Total income after the standard deduction and deductions, as in that year’s return": "मानक कटौती और कटौतियों के बाद कुल आय, जैसी उस साल के रिटर्न में थी",
    "Regime you used that year": "उस साल आपने कौन सी व्यवस्था ली", "Add another year": "एक और साल जोड़ें",
    # the result (static/t/leave-arrears.js)
    "Enter the arrears you received and the year each part belongs to.": "मिला बकाया डालें, और हर हिस्सा किस साल का है।",
    "Enter your salary for 2026-27, without the arrears.": "2026-27 का अपना वेतन डालें, बकाये के बिना।",
    "Tax with the arrears": "बकाये के साथ कर", "Tax without the arrears": "बकाये के बिना कर", "Before cess": "उपकर (cess) से पहले",
    "A: extra tax this year because of the arrears": "A: बकाये की वजह से इस साल का अतिरिक्त कर",
    "B: extra tax in the earlier years": "B: पिछले सालों में अतिरिक्त कर", "Total of the years above": "ऊपर के सालों का जोड़",
    "Relief": "राहत", "A less B, never below nil": "A घटा B, कभी शून्य से कम नहीं",
    "Saving with cess": "उपकर (cess) समेत बचत", "Relief plus 4% cess on it": "राहत और उस पर 4% उपकर (cess)",
    "Spreading the arrears over the earlier years would not lower your tax, so Form 39 will not help here.":
        "बकाये को पिछले सालों में बाँटने से आपका कर कम नहीं होगा, इसलिए यहाँ Form 39 मदद नहीं करेगा।",
    "Tax this year with the arrears": "इस साल बकाये के साथ कर", "Without the arrears": "बकाये के बिना",
    "Extra tax from the arrears": "बकाये से अतिरिक्त कर", "After relief": "राहत के बाद", "Saving": "बचत",
    "Arrears": "बकाया", "Income that year": "उस साल की आय", "Tax without": "बिना कर", "Tax with": "साथ में कर",
    "Earlier years": "पिछले साल",
    "<b>File Form 39 first.</b> Form 39 (which replaced Form 10E) is filed on the e-filing portal before you file your return, which then claims the relief. For the tax year 2026-27 onwards, Form 39 applies; for 2025-26 and earlier, the old Form 10E (section 89).":
        "<b>पहले Form 39 भरें।</b> Form 39 (जिसने Form 10E की जगह ली) रिटर्न से पहले ई-फ़ाइलिंग पोर्टल पर भरा जाता है, और फिर रिटर्न में "
        "राहत माँगी जाती है। कर वर्ष 2026-27 से Form 39 लागू है; 2025-26 और पहले के लिए पुराना Form 10E (धारा 89)।",
    "Tax for years before 2023-24 uses slab tables built into this page, checked against the Finance Acts of those years. Your age today is used for every year.":
        "2023-24 से पहले के सालों का कर इस पन्ने में बनी स्लैब तालिकाओं से निकलता है, जो उन सालों के वित्त अधिनियमों से मिलाई गई हैं। "
        "हर साल के लिए आपकी आज की उम्र ली गई है।",
    "The relief is the tax this year on the arrears less the tax the same arrears would have caused in the earlier years, as Rule 21AA’s method did; the new Rule 73 of the Income-tax Rules, 2026 carries it on.":
        "राहत = इस साल बकाये पर कर, घटा वह कर जो यही बकाया पिछले सालों में लगाता, जैसा नियम 21AA का तरीका था; आयकर नियम, 2026 का "
        "नया नियम 73 इसे जारी रखता है।",
}

P = [
    (r"^Your relief: " + EM + A + EM2 + r"$", "आपकी राहत: $1$2$3"),
    (r"^No relief: " + EM + r"nil" + EM2 + r"$", "कोई राहत नहीं: $1शून्य$2"),
    (r"^Claim it with Form 39 and it cuts your tax by about " + A + r" with cess, from " + A + r" to " + A + r"\.$",
     "Form 39 से माँगें तो आपका कर उपकर (cess) समेत लगभग $1 घटता है, $2 से $3।"),
    (r"^Salary for (\d{4}-\d{2}) with the arrears$", "बकाये के साथ $1 का वेतन"),
    (r"^Extra tax in (\d{4}-\d{2})( \(old regime\))?$", "$1 में अतिरिक्त कर$2"),
    (r"^(\d{4}-\d{2}) \(old regime\)$", "$1 (पुरानी व्यवस्था)"),
    (r"^Tax on " + A + r" less tax on " + A + r"$", "$1 पर कर, घटा $2 पर कर"),
]
