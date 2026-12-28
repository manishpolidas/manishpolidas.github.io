"""Hindi page hi/intimation-143-1-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/notices.py (the form, form2), static/t/notice-checker.js. Amounts come through the
patterns (A), never typed here."""
from itertools import combinations

import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2

PAGE = dict(
    name="143(1) सूचना (intimation) जाँच",
    title=f"143(1) सूचना (intimation) जाँच, हिन्दी में: रिटर्न से फ़र्क़ और उसकी वजह | {C.SITE_NAME}",
    desc="अपने रिटर्न और सूचना (intimation) के आँकड़े डालें, और हर फ़र्क़, उसकी संभावित वजह और उसे ठीक करने का तरीक़ा देखें।",
    blurb="रिटर्न और सूचना के आँकड़े डालें: हर फ़र्क़, उसकी संभावित वजह और ठीक करने का तरीक़ा।",
    h1="143(1) सूचना (intimation) जाँच",
    lede="सूचना (2025 के अधिनियम की धारा 270(1), पुरानी 143(1)) की माँग या रिफंड डालें, जो पंक्तियाँ आपके रिटर्न से अलग हों उन पर निशान लगाएँ, और दोनों आँकड़े भरें। जाँच हर फ़र्क़, उसकी आम वजह और अगला क़दम "
         "बताती है: सुधार (rectification), संशोधित या अपडेटेड रिटर्न, माँग का जवाब, या शिकायत। कुछ भी आपके ब्राउज़र से बाहर नहीं जाता।",
    small="₹10 तक का पूर्णांकन का फ़र्क़ अनदेखा किया जाता है। यह आपका कर दोबारा नहीं निकालता; सिर्फ़ आपके आँकड़ों को मिलाता है। फ़र्क़ एक "
          "इशारा है, फ़ैसला नहीं। " + SHORT,
    secs=[("हर आँकड़ा कहाँ मिलेगा", [
        "<b>सूचना में:</b> आय और कर का हिसाब, Computation as per the intimation शीर्षक के बाद।",
        "<b>आपके रिटर्न में:</b> पावती (acknowledgement) या भरे हुए रिटर्न में, Taxes paid और Total income के नीचे।",
        "दोनों ओर एक ही पंक्ति मिलाएँ। ब्याज और फ़ीस दोनों में अलग पंक्तियों में होते हैं।"]),
          ("फ़र्क़ की आम वजहें", [
        "<b>भरा गया कर कम:</b> TDS Form 26AS या AIS में नहीं; चालान का ब्योरा मेल नहीं खाता। काटने वाले से उसका TDS रिटर्न ठीक करवाएँ, फिर सुधार माँगें।",
        "<b>कटौतियाँ कम:</b> दावा सीमा से ज़्यादा, नई व्यवस्था में दावा, या देर से भरा रिटर्न। सीमा जाँचें; काग़ज़ ठीक हों तो सुधार माँगें, "
        "वरना सहमति दें।",
        "<b>आय ज़्यादा:</b> AIS का ब्याज, लाभांश या दूसरी आय जो आपने छोड़ दी। सहमति देकर भरें, या ग़लत हो तो सबूत के साथ असहमति दें।",
        "<b>ब्याज जुड़ा:</b> रिटर्न देर से (234A) या अग्रिम कर कम (234B, 234C)। तारीख़ें और भुगतान जाँचें, और ब्याज कैलकुलेटर इस्तेमाल करें।",
        "<b>फ़ीस जुड़ी:</b> रिटर्न अंतिम तारीख़ के बाद भरा (234F)। ₹1,000 या ₹5,000; देर हुई हो तो इससे बचा नहीं जा सकता।"]),
          ("हर उपाय का मतलब", [
        "<b>सुधार (rectification):</b> पोर्टल पर Services, फिर Rectification में, रिकॉर्ड से साफ़ दिखने वाली ग़लती ठीक करने के लिए। विभाग के "
        "पास फ़ैसले के लिए छह महीने हैं। समय सीमा: आदेश के वित्त वर्ष के अंत से चार साल।",
        "<b>संशोधित रिटर्न:</b> जब आप ख़ुद आँकड़े बदलना चाहें और संशोधन का समय न निकला हो।",
        "<b>अपडेटेड रिटर्न:</b> छूटी आय जोड़ने के लिए, अतिरिक्त कर के साथ। यह रिफंड माँगने के लिए नहीं है।",
        "<b>बकाया माँग का जवाब:</b> <span lang=\"en-IN\">Pending Actions</span>, फिर <span lang=\"en-IN\">Response to Outstanding Demand</span>: सहमत होकर भरें, या सूची की वजहों के साथ पूरी या आंशिक "
        "असहमति दें (Others भी चलता है)। बिना विवाद वाला हिस्सा भरें। जवाब न दें तो माँग पक्की मानी जाती है।",
        "<b>शिकायत:</b> कुछ आगे न बढ़े तो पोर्टल की शिकायत (grievance) सेवा इस्तेमाल करें।"]),
          ("सवाल", [
        "<b>क्या सूचना बदलवाई जा सकती है?</b> हाँ, अगर उसमें रिकॉर्ड से साफ़ दिखने वाली ग़लती है तो सुधार माँगें। बहस वाली बात हो तो माँग का "
        "जवाब दें या अपील करें।",
        "<b>सूचना में रिफंड है, पर मेरे रिटर्न से कम।</b> TDS का क्रेडिट और किसी पुरानी माँग से 245 के तहत समायोजन जाँचें।",
        "<b>पहले भर दूँ?</b> माँग सही हो तो हाँ। ग़लत हो तो बिना भरे ऑनलाइन जवाब दे सकते हैं, पर ब्याज चलता रहता है।"])])

W = {}

_RECT = ("ask for rectification (Services, then Rectification on the portal; four years from the end of the financial year of "
         "the order)")
_RECT_HI = "सुधार (rectification) माँगें (पोर्टल पर Services, फिर Rectification; आदेश के वित्त वर्ष के अंत से चार साल के भीतर)"

E = {
    # the form (tools/notices.py form2)
    "What differs": "क्या अलग है", "From your return": "आपके रिटर्न से", "Gross total income": "सकल कुल आय (gross total income)",
    "Deductions (Chapter VI-A)": "कटौतियाँ (अध्याय VI-A)", "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D वग़ैरह (अब धाराएँ 123 से 154)",
    "Total income": "कुल आय", "Tax with surcharge and cess": "अधिभार (surcharge) और सेस के साथ कर",
    "Interest 234A, 234B and 234C": "ब्याज 234A, 234B और 234C", "Total. Now sections 423, 424 and 425": "कुल। अब धाराएँ 423, 424 और 425",
    "Late fee 234F": "लेट फ़ीस 234F", "Now section 428": "अब धारा 428", "Taxes paid": "भरे गए कर",
    "TDS, TCS, advance tax and self-assessment tax": "TDS, TCS, अग्रिम कर और स्व-आकलन कर",
    "From the intimation": "सूचना (intimation) से", "Deductions": "कटौतियाँ", "Total": "कुल",
    "Taxes paid credited": "भरे गए कर जिनका क्रेडिट मिला", "The intimation shows": "सूचना में दिखता है",
    "A demand": "माँग (demand)", "A refund": "रिफंड", "Nothing": "कुछ नहीं",
    "Amount of the demand or refund": "माँग या रिफंड की रकम", "As printed, without any interest on refund": "जैसी छपी है, रिफंड पर ब्याज के बिना",
    "Interest on refund (244A)": "रिफंड पर ब्याज (244A)", "Leave at 0 if none": "न हो तो 0 रहने दें",
    "What else you know": "आप और क्या जानते हैं", "Regime in the intimation": "सूचना में व्यवस्था",
    "Same as my return": "मेरे रिटर्न जैसी", "Different": "अलग", "Not sure": "पक्का नहीं",
    "Was the return filed late?": "क्या रिटर्न देर से भरा था?",
    "Enter your figures to compare.": "मिलाने के लिए अपने आँकड़े डालें।",
    # results (static/t/notice-checker.js)
    "Enter the figures from your return and the intimation.": "अपने रिटर्न और सूचना के आँकड़े डालें।",
    "The regime is different": "व्यवस्था अलग है",
    "The intimation used another regime. Often old-regime deductions were claimed while the new regime applied (the default), or the form choosing the old regime was not filed in time.":
        "सूचना में दूसरी व्यवस्था ली गई है। अक्सर नई व्यवस्था (जो अपने आप लागू होती है) में पुरानी व्यवस्था की कटौतियाँ माँगी गईं, या पुरानी व्यवस्था "
        "चुनने का फ़ॉर्म समय पर नहीं भरा गया।",
    "Something in AIS or Form 26AS (interest, dividend, a sale, rent) was added that your return left out, or a figure was mis-read.":
        "AIS या Form 26AS की कोई चीज़ (ब्याज, लाभांश, कोई बिक्री, किराया) जोड़ी गई जो आपके रिटर्न में छूट गई थी, या कोई आँकड़ा ग़लत पढ़ा गया।",
    "Unusual. A head may have been dropped, or a figure mis-read.": "ऐसा कम होता है। कोई मद छूट गई हो, या कोई आँकड़ा ग़लत पढ़ा गया हो।",
    "A claim was cut: above its limit, not allowed in the new regime, a late return, or the proof did not match.":
        "कोई दावा काटा गया: सीमा से ज़्यादा, नई व्यवस्था में मान्य नहीं, देर से भरा रिटर्न, या सबूत मेल नहीं खाया।",
    "More than you claimed. Check that the return was read correctly.": "आपके दावे से ज़्यादा। जाँचें कि रिटर्न ठीक से पढ़ा गया।",
    "Ask a CA if it affects your refund.": "इससे आपका रिफंड बदलता हो तो किसी CA से पूछें।",
    "Total income on the intimation is not income minus deductions": "सूचना की कुल आय, आय में से कटौतियाँ घटाकर नहीं बनती",
    "Brought-forward losses may have been set off, or it is an arithmetic slip.": "पिछले सालों के घाटे घटाए गए हो सकते हैं, या हिसाब की चूक है।",
    "Your own total income is not income minus deductions": "आपकी अपनी कुल आय, आय में से कटौतियाँ घटाकर नहीं बनती",
    "Check the figures you typed. A loss set-off can explain it.": "अपने डाले आँकड़े जाँचें। घाटे का समायोजन इसकी वजह हो सकता है।",
    "No action if you set off a loss.": "आपने घाटा घटाया है तो कुछ करने की ज़रूरत नहीं।",
    "A different regime, a rebate not given, a special rate (capital gains) or surcharge, or an arithmetic slip.":
        "अलग व्यवस्था, छूट (rebate) न मिलना, विशेष दर (पूँजीगत लाभ) या अधिभार, या हिसाब की चूक।",
    "Section 234A for a late return, 234B or 234C for advance tax paid short or late. These follow a formula.":
        "देर से भरे रिटर्न पर धारा 234A, कम या देर से भरे अग्रिम कर पर 234B या 234C। ये एक तय फ़ॉर्मूले से चलते हैं।",
    "Section 234F: the return was filed after the due date (₹1,000 if income is up to ₹5 lakh, else ₹5,000).":
        "धारा 234F: रिटर्न अंतिम तारीख़ के बाद भरा गया (आय ₹5 लाख तक हो तो ₹1,000, वरना ₹5,000)।",
    "TDS not in Form 26AS or AIS (the deductor did not file or filed wrongly), or a challan was keyed with the wrong details or year.":
        "TDS Form 26AS या AIS में नहीं (काटने वाले ने रिटर्न नहीं भरा या ग़लत भरा), या चालान ग़लत ब्योरे या साल के साथ भरा गया।",
    "More credit than you claimed.": "आपके दावे से ज़्यादा क्रेडिट।", "Check your return for taxes you forgot to claim.": "अपने रिटर्न में ऐसे कर देखें जिनका दावा करना भूल गए।",
    "Check Outstanding Demand on the portal and your earlier years.": "पोर्टल पर Outstanding Demand और अपने पिछले साल जाँचें।",
    "What to do:": "क्या करें:",
    "If the department is right, pay through e-Pay Tax. If you disagree with a demand, respond under Pending Actions, then Response to Outstanding Demand. If nothing helps, use the portal’s grievance service. The notice explainer has the steps.":
        "विभाग सही है तो e-Pay Tax से भरें। माँग से असहमत हों तो <span lang=\"en-IN\">Pending Actions</span>, फिर <span lang=\"en-IN\">Response to Outstanding Demand</span> में जवाब दें। कुछ काम न "
        "आए तो पोर्टल की शिकायत (grievance) सेवा इस्तेमाल करें। क़दम “आयकर नोटिस को समझें” पन्ने पर हैं।",
    "Line": "पंक्ति", "Your return": "आपका रिटर्न", "Intimation": "सूचना", "Difference": "फ़र्क़",
    "Tax": "कर", "Interest 234A, B, C": "ब्याज 234A, B, C", "Payable (tax + interest + fee − taxes paid)": "देय (कर + ब्याज + फ़ीस − भरे गए कर)",
    "The figures": "आँकड़े", "agree": "मेल खाते हैं", "found": "मिले",
    "Nothing is left to pay on these figures.": "इन आँकड़ों पर कुछ भरना बाक़ी नहीं।",
    "No line differs by more than ₹10. If the intimation still shows a demand, check interest and any set-off of an older demand.":
        "कोई पंक्ति ₹10 से ज़्यादा अलग नहीं। फिर भी सूचना में माँग दिखे, तो ब्याज और किसी पुरानी माँग का समायोजन जाँचें।",
    "If you chose the other regime and filed in time, " + _RECT + ". If not, a revised or updated return may be the only way; a CA can tell you.":
        "अगर आपने दूसरी व्यवस्था चुनी थी और समय पर भरा था, तो " + _RECT_HI + "। नहीं तो संशोधित या अपडेटेड रिटर्न ही रास्ता हो सकता है; कोई CA "
        "बता सकता है।",
    "If it is yours, pay the tax or file an updated return. If it is wrong or not yours, disagree on the portal with proof, or " + _RECT + ".":
        "आय आपकी है तो कर भरें या अपडेटेड रिटर्न भरें। ग़लत है या आपकी नहीं, तो पोर्टल पर सबूत के साथ असहमति दें, या " + _RECT_HI + "।",
    "Check the computation page. If it is the department’s slip, " + _RECT + ".": "हिसाब (computation) वाला पन्ना देखें। विभाग की चूक है तो " + _RECT_HI + "।",
    "If the papers support it, " + _RECT + " or reply to the notice. If you claimed too much, agree.":
        "काग़ज़ साथ देते हों तो " + _RECT_HI + " या नोटिस का जवाब दें। आपने ज़्यादा दावा किया था तो सहमति दें।",
    "If no loss was claimed, " + _RECT + ".": "कोई घाटा नहीं घटाया गया था तो " + _RECT_HI + "।",
    "Recompute with the income tax calculator. If the department is wrong, " + _RECT + ".":
        "आयकर कैलकुलेटर से दोबारा निकालें। विभाग ग़लत है तो " + _RECT_HI + "।",
    "Recompute with the interest calculator. If the dates or payments are wrong in the intimation, " + _RECT + ".":
        "ब्याज कैलकुलेटर से दोबारा निकालें। सूचना में तारीख़ें या भुगतान ग़लत हैं तो " + _RECT_HI + "।",
    "Unavoidable if it was late. If it was filed on time, " + _RECT + ".": "देर हुई थी तो इससे बचा नहीं जा सकता। समय पर भरा था तो " + _RECT_HI + "।",
    "Ask the deductor to correct their TDS return, then " + _RECT + ". For a challan, give its CIN with the request.":
        "काटने वाले से उसका TDS रिटर्न ठीक करवाएँ, फिर " + _RECT_HI + "। चालान के लिए अनुरोध के साथ उसका CIN दें।",
    # round-107: only the lines that differ
    "What the intimation asks for": "सूचना में क्या माँगा गया है", "Which lines look different?": "कौन-सी पंक्तियाँ अलग दिखती हैं?",
    "Interest or late fee": "ब्याज या लेट फ़ीस", "Income": "आय", "Regime, late return": "व्यवस्था, देर से भरा रिटर्न",
    "Compare the intimation with your return, line by line. Tick the ones that differ, and boxes for them open below.":
        "सूचना को अपने रिटर्न से एक-एक पंक्ति मिलाएँ। जो अलग हों उन पर निशान लगाएँ, उनके खाने नीचे खुल जाएँगे।",
    "Fill in both boxes for each line you ticked: one from your return, one from the intimation. Type 0 for nothing.":
        "जिन पंक्तियों पर निशान लगाया है, उनके दोनों खाने भरें: एक आपके रिटर्न से, एक सूचना से। कुछ न हो तो 0 लिखें।",
    "Now tick the lines that look different, and type the two figures for each.": "अब जो पंक्तियाँ अलग दिखती हैं उन पर निशान लगाएँ, और हर एक के दोनों आँकड़े डालें।",
    "Income was added or left out, a deduction was changed, or a loss was treated differently.": "कोई आय जोड़ी गई या छूट गई, कोई कटौती बदली गई, या घाटे को अलग तरह से लिया गया।",
    "Compare gross total income and deductions on both papers, and fill them in here to see which one moved.":
        "दोनों काग़ज़ों पर सकल कुल आय और कटौतियाँ मिलाएँ, और यहाँ भरें, ताकि दिखे कि क्या बदला।",
    "Tax moves with total income and the regime. A rebate not given, a special rate or an arithmetic slip can also change it.":
        "कर कुल आय और व्यवस्था के साथ बदलता है। छूट (rebate) न मिलना, विशेष दर या हिसाब की चूक भी इसे बदल सकती है।",
    "Tick Income and fill in total income on both sides. If it is the same, the tax itself was worked out differently.":
        "“आय” पर निशान लगाएँ और दोनों तरफ़ की कुल आय भरें। वह एक जैसी हो, तो कर का हिसाब ही अलग तरह से हुआ है।",
    "Change in what you pay": "आपके भुगतान में बदलाव",
    "A change in income or deductions changes your tax. Tick the tax line too, to see by how much.": "आय या कटौतियाँ बदलने से कर बदलता है। कितना, यह देखने के लिए कर वाली पंक्ति पर भी निशान लगाएँ।",
    "These lines do not change what you pay.": "इन पंक्तियों से आपका भुगतान नहीं बदलता।",
    "Only the lines you filled in are compared. For the full demand or refund, tick and fill in tax, interest and taxes paid.":
        "सिर्फ़ आपकी भरी पंक्तियाँ मिलाई गई हैं। पूरी माँग या रिफंड के लिए कर, ब्याज और भरे गए कर पर निशान लगाकर भरें।",
    "The demand or refund does not equal the sum of its parts": "माँग या रिफंड उसके हिस्सों के जोड़ के बराबर नहीं",
}

_NAMES = [("Gross total income", "सकल कुल आय"), ("Deductions", "कटौतियाँ"), ("Total income", "कुल आय"), ("Tax", "कर"), ("Taxes paid", "भरे गए कर")]
for _n in range(1, 6):
    for _c in combinations(_NAMES, _n):
        E["Not compared yet: " + ", ".join(x[0] for x in _c) + ". Fill in both boxes, and type 0 for nothing."] = (
            "अभी नहीं मिलाया: " + ", ".join(x[1] for x in _c) + "। दोनों खाने भरें, और कुछ न हो तो 0 लिखें।")

_ON = r"^On these lines you are " + A
_TAIL = [(r"$", ""), (r" The demand is " + A + r", so look for other lines that differ, or for a refund or tax due in your own return\.$",
                      " माँग $2 की है, इसलिए दूसरी अलग पंक्तियाँ देखें, या अपने रिटर्न में रिफंड या बाक़ी कर।"),
         (r" That matches the demand of " + A + r"\.$", " यह $2 की माँग से मेल खाता है।")]

P = [
    (r"^Total income is " + A + r" higher$", "कुल आय $1 ज़्यादा है"), (r"^Total income is " + A + r" lower$", "कुल आय $1 कम है"),
    (r"^Tax is " + A + r" higher$", "कर $1 ज़्यादा है"), (r"^Tax is " + A + r" lower$", "कर $1 कम है"),
    # intimation-143-1-checker (static/t/notice-checker.js)
    (r"^Income is " + A + r" higher$", "आय $1 ज़्यादा है"), (r"^Income is " + A + r" lower$", "आय $1 कम है"),
    (r"^Deductions are " + A + r" lower$", "कटौतियाँ $1 कम हैं"), (r"^Deductions are " + A + r" higher$", "कटौतियाँ $1 ज़्यादा हैं"),
    (r"^Tax is " + A + r" higher on the same total income$", "उसी कुल आय पर कर $1 ज़्यादा है"),
    (r"^Tax is " + A + r" lower on the same total income$", "उसी कुल आय पर कर $1 कम है"),
    (r"^Interest is " + A + r" higher$", "ब्याज $1 ज़्यादा है"),
    (r"^A late fee of " + A + r" was added$", "$1 की लेट फ़ीस जोड़ी गई"),
    (r"^Credit for taxes paid is " + A + r" lower$", "भरे गए कर का क्रेडिट $1 कम है"),
    (r"^Credit for taxes paid is " + A + r" higher$", "भरे गए कर का क्रेडिट $1 ज़्यादा है"),
    (r"^The figures above make a (demand|refund) of " + A + r" but the intimation states a (demand|refund) of " + A
     + r"\. Likely reasons: set-off of an older demand under 245, interest on refund, rounding, or a mis-typed figure\.$",
     "ऊपर के आँकड़ों से $2 का $1 बनता है, पर सूचना में $4 का $3 लिखा है। संभावित वजहें: 245 के तहत पुरानी माँग से समायोजन, रिफंड पर ब्याज, "
     "पूर्णांकन, या ग़लत टाइप हुआ आँकड़ा।"),
    (r"^" + EM + r"(\d+) differences?" + EM2 + r" found$", "$1$2 फ़र्क़$3 मिले"),
    (r"^(\d+) differences?$", "$1 फ़र्क़"),
    (r"^The figures " + EM + r"agree" + EM2 + r"$", "आँकड़े $1मेल खाते हैं$2"),
    (r"^The intimation’s figures leave " + A + r" to pay\.$", "सूचना के आँकड़ों से $1 भरना बाक़ी है।"),
    (r"^The intimation’s figures give a refund of " + A + r"\.$", "सूचना के आँकड़ों से $1 का रिफंड बनता है।"),
    (r"^Checked my intimation: (\d+) difference\(s\) found\.$", "मैंने अपनी सूचना जाँची: $1 फ़र्क़ मिले।"),
]
P += [(_ON + " " + w + r" off than in your return\." + rx, hi + tpl) for w, hi in (("worse", "इन पंक्तियों पर आप अपने रिटर्न से $1 घाटे में हैं।"), ("better", "इन पंक्तियों पर आप अपने रिटर्न से $1 फ़ायदे में हैं।")) for rx, tpl in _TAIL]
W.update({"demand": "माँग", "refund": "रिफंड"})
