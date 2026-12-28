"""Hindi page hi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "पुरानी व्यवस्था में "

PAGE = dict(
    name="गृह ऋण (home loan) कर कैलकुलेटर",
    title=f"गृह ऋण कर कैलकुलेटर: ब्याज, मूलधन, 80EE, 80EEA, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="ऋणदाता के प्रमाणपत्र से ब्याज और मूलधन डालें: गृह ऋण से दोनों व्यवस्थाओं में कितना कर बचता है, अपने या किराये के घर पर, अकेले या सह-मालिक के साथ।",
    blurb="गृह ऋण से दोनों व्यवस्थाओं में कितना कर बचता है: ब्याज, मूलधन, किराये का घर, संयुक्त ऋण।",
    h1="गृह ऋण (home loan) कर कैलकुलेटर",
    lede="अपने ऋणदाता के प्रमाणपत्र से इस साल का ब्याज और मूलधन डालें, और देखें कि आपका गृह ऋण हर व्यवस्था में कितना कर बचाता है, "
         "अपने रहने वाले घर के लिए या किराये पर दिए घर के लिए, अकेले या किसी सह-मालिक के साथ।",
    small="मानकर चला गया है कि एक घर और एक ऋण है, आप 60 से कम उम्र के निवासी हैं जब तक आप उम्र न डालें, और मकान से कोई दूसरी आय नहीं है। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "अपने रहने वाला घर: पुरानी व्यवस्था में साल में ₹2 लाख तक का ब्याज आपकी आय से मकान की संपत्ति के घाटे के रूप में घटता है। ऋण मरम्मत के लिए हो, "
        "या घर ऋण वाले साल के अंत से पाँच साल बाद पूरा हुआ हो, तो सीमा ₹30,000 है। नई व्यवस्था में कुछ नहीं मिलता।",
        "किराये पर दिया घर: किराया घटा संपत्ति कर, घटा 30%, घटा पूरा ब्याज। दोनों व्यवस्थाओं में ब्याज किराये से पूरा घटता है। घाटा बचे तो पुरानी "
        "व्यवस्था उसका ₹2 लाख तक वेतन से घटाती है और बाक़ी 8 साल आगे ले जाती है; नई व्यवस्था उसे नहीं गिनती।",
        "मूलधन और स्टांप शुल्क: पुरानी व्यवस्था में 80C में, आपके EPF, PPF और बीमे के साथ उसी ₹1.5 लाख के भीतर। यह कैलकुलेटर मूलधन घर पूरा होने के साल से गिनता है।",
        "क़ब्ज़े से पहले का ब्याज: घर पूरा होने वाले साल से पाँच बराबर हिस्सों में घटता है। अपने रहने वाले घर के लिए यह उसी ₹2 लाख की सीमा में है।",
        "संयुक्त ऋण: हर सह-मालिक जो सह-उधारकर्ता भी है, ब्याज और मूलधन का अपना हिस्सा माँगता है, अपनी ₹2 लाख और ₹1.5 लाख की सीमाओं के साथ।"]),
          ("क़ानून अब कहाँ है", [
        "ब्याज: 1961 के अधिनियम की धारा 24(b) अब आयकर अधिनियम, 2025 की धारा 22 है। घाटे का समायोजन और आगे ले जाना: धारा 109 और 110।",
        "नई व्यवस्था: धारा 202 (पुरानी 115BAC) अपने रहने वाले घर का ब्याज और मकान की संपत्ति का घाटा नहीं गिनती।",
        "मूलधन और स्टांप शुल्क: 80C अब धारा 123 है। 80EE और 80EEA अब धारा 130 और 131 हैं, पहले वाली तारीख़ों और सीमाओं के साथ।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", क्योंकि ऋण मरम्मत के लिए है या घर ऋण वाले साल के पाँच साल से ज़्यादा बाद पूरा हुआ",
    ", after 80EE or 80EEA": ", 80EE या 80EEA के बाद", ", inside the same cap": ", उसी सीमा के भीतर",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "आपका गृह ऋण", "The home": "घर",
    "I live in it, or it’s empty": "मैं इसमें रहता हूँ, या यह ख़ाली है", "It’s let out": "यह किराये पर दिया है",
    "Interest this year": "इस साल का ब्याज",
    "From your lender’s certificate, for the whole loan": "ऋणदाता के प्रमाणपत्र से, पूरे ऋण का",
    "Principal repaid this year": "इस साल चुकाया मूलधन",
    "Your share of the loan and home, %": "ऋण और घर में आपका हिस्सा, %",
    "For a joint loan with a co-owner; blank for 100%": "सह-मालिक के साथ संयुक्त ऋण के लिए; 100% के लिए खाली छोड़ें",
    "Rent you receive a year": "साल में मिलने वाला किराया", "Your whole home’s rent": "पूरे घर का किराया",
    "Property tax you pay a year": "साल में भरा संपत्ति कर",
    "The loan was to": "ऋण किसलिए लिया", "Buy or build": "ख़रीदने या बनाने के लिए", "Repair or renovate": "मरम्मत या नवीनीकरण के लिए",
    "Bought under construction, first-home deductions, stamp duty": "निर्माणाधीन ख़रीद, पहले घर की कटौतियाँ, स्टांप शुल्क",
    "When you got possession": "क़ब्ज़ा कब मिला", "Or when building was completed": "या निर्माण कब पूरा हुआ",
    "Before April 2022, or none": "अप्रैल 2022 से पहले, या कोई नहीं", "2026-27, this year": "2026-27, यह साल",
    "Not finished yet": "अभी पूरा नहीं हुआ",
    "Interest paid before that year, in total": "उस साल से पहले भरा ब्याज, कुल",
    "Before possession; it comes off in five parts": "क़ब्ज़े से पहले का; यह पाँच हिस्सों में घटता है",
    "Finished more than five years after the year you borrowed": "ऋण वाले साल के पाँच साल से ज़्यादा बाद पूरा हुआ",
    "The limit for a home you live in drops to ₹30,000": "अपने रहने वाले घर की सीमा घटकर ₹30,000 हो जाती है",
    "Extra deduction for a first home": "पहले घर के लिए अतिरिक्त कटौती",
    "Only if the loan and home meet its conditions": "सिर्फ़ तब जब ऋण और घर इसकी शर्तें पूरी करें",
    "No, or not sure": "नहीं, या पक्का नहीं",
    "80EE: loan sanctioned in 2016-17": "80EE: ऋण 2016-17 में मंज़ूर हुआ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ऋण अप्रैल 2019 से मार्च 2022 के बीच मंज़ूर हुआ",
    "Stamp duty and registration paid this year": "इस साल भरा स्टांप शुल्क और रजिस्ट्रेशन",
    "For 80C, in the year you bought": "80C के लिए, ख़रीद वाले साल में",
    "Tax-free HRA you claim": "आपका माँगा कर-मुक्त HRA",
    "Old regime only; work it out with the HRA calculator": "सिर्फ़ पुरानी व्यवस्था; HRA कैलकुलेटर से निकालें",
    "Interest and the like": "ब्याज वग़ैरह", "Your other old-regime deductions": "पुरानी व्यवस्था की आपकी दूसरी कटौतियाँ",
    "Your own EPF a year": "साल में आपका अपना EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "यह मूलधन के साथ 80C की ₹1.5 लाख की सीमा साझा करता है",
    "Other 80C: PPF, ELSS, insurance, school fees": "दूसरा 80C: PPF, ELSS, बीमा, स्कूल फ़ीस",
    "Other deductions: 80D, NPS and the like": "दूसरी कटौतियाँ: 80D, NPS वग़ैरह",
    "Prepay the loan or not?": "ऋण पहले चुकाएँ या नहीं?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "आपका हिस्सा 0% से ज़्यादा और ज़्यादा से ज़्यादा 100% होना चाहिए।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "अपने ऋणदाता के प्रमाणपत्र से इस साल भरा ब्याज और मूलधन डालें।",
    "The property tax is more than the rent. Check the two figures.": "संपत्ति कर किराये से ज़्यादा है। दोनों आँकड़े जाँचें।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "घर पूरा होने तक घटाने को कुछ नहीं: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "घर पूरा होने तक घटाने को कुछ नहीं: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "क़ब्ज़े से पहले भरा ब्याज घर पूरा होने वाले साल से पाँच बराबर हिस्सों में घटता है, और यह कैलकुलेटर 80C के लिए मूलधन भी तभी से गिनता है।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "इससे कितना कर बचता है और कौन सी व्यवस्था सस्ती है, यह देखने के लिए अपना वेतन या दूसरी आय डालें।",
    "Keep every interest certificate.": "ब्याज का हर प्रमाणपत्र सँभालकर रखें।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "घर पूरा होने वाले साल से पहले के 31 मार्च तक भरा ब्याज जोड़ें; उस साल से पाँच साल तक हर साल इसका पाँचवाँ हिस्सा घटता है।",
    "The new regime can’t use the loss.": "नई व्यवस्था घाटे का इस्तेमाल नहीं कर सकती।",
    "The new regime is still cheaper.": "नई व्यवस्था फिर भी सस्ती है।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "आप HRA भी माँगते हैं: यह तभी चलता है जब आप किराये के घर में रहते हों, जैसे इसलिए कि आपका अपना घर दूसरे शहर में है या अभी बन रहा है।",
    "Your share of the interest": "ब्याज में आपका हिस्सा", "Rent after property tax": "संपत्ति कर के बाद किराया",
    "Less 30% for repairs": "घटा: मरम्मत के लिए 30%", "Interest deducted, old regime": "घटाया गया ब्याज, पुरानी व्यवस्था",
    "Interest above the limit": "सीमा से ऊपर का ब्याज", "Principal and stamp duty in 80C": "80C में मूलधन और स्टांप शुल्क",
    "Income or loss from the house": "मकान से आय या घाटा", "Loss carried forward, old regime": "आगे ले जाया गया घाटा, पुरानी व्यवस्था",
    "Loss lost in the new regime": "नई व्यवस्था में बेकार गया घाटा", "Old regime tax": "पुरानी व्यवस्था का कर",
    "Your co-owner’s share: interest": "सह-मालिक का हिस्सा: ब्याज", "Your co-owner’s share: principal": "सह-मालिक का हिस्सा: मूलधन",
    "Your share": "आपका हिस्सा", "Rent less property tax": "किराया घटा संपत्ति कर",
    "Less 30% standard deduction": "घटा: 30% मानक कटौती", "Whatever you spend on repairs": "मरम्मत पर आप जो भी ख़र्च करें",
    "Less interest": "घटा: ब्याज", "In full, in both regimes": "पूरा, दोनों व्यवस्थाओं में", "Interest": "ब्याज",
    "Pre-construction interest": "निर्माण से पहले का ब्याज", "Income from the house": "मकान से आय",
    "Loss from the house, old regime": "मकान से घाटा, पुरानी व्यवस्था", "Negative is a loss": "माइनस का मतलब घाटा",
    "Set off against other income, old regime": "दूसरी आय से समायोजित, पुरानी व्यवस्था",
    "Carried forward, old regime": "आगे ले जाया गया, पुरानी व्यवस्था",
    "Against house income for up to 8 years": "मकान की आय के सामने 8 साल तक",
    "80C room left": "80C में बची जगह", "Principal and stamp duty used": "इस्तेमाल हुआ मूलधन और स्टांप शुल्क",
    "Old regime tax without the loan": "ऋण के बिना पुरानी व्यवस्था का कर",
    "New regime tax without the loan": "ऋण के बिना नई व्यवस्था का कर", "New regime tax with it": "इसके साथ नई व्यवस्था का कर",
    "Interest comes off the rent; a loss isn’t set off": "ब्याज किराये से घटता है; घाटा समायोजित नहीं होता",
    "Nothing for a home you live in": "अपने रहने वाले घर के लिए कुछ नहीं", "Saved": "बचत",
    "Cheaper regime without the loan minus cheaper regime with it": "ऋण के बिना सस्ती व्यवस्था का कर घटा ऋण के साथ सस्ती व्यवस्था का कर",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "पुरानी व्यवस्था अपने रहने वाले घर का ब्याज, मूलधन और स्टांप शुल्क, और 80EE या 80EEA गिनती है; नई व्यवस्था सिर्फ़ किराये पर दिए घर का ब्याज, उसके किराये के सामने, गिनती है।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "पुरानी व्यवस्था लेने के लिए रिटर्न अंतिम तारीख़ तक भरना ज़रूरी है, जो ज़्यादातर वेतनभोगियों के लिए 31 जुलाई है।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE के लिए ऋण 1 अप्रैल 2016 से 31 मार्च 2017 के बीच मंज़ूर हुआ हो, ₹35 लाख तक का, ₹50 लाख तक के घर के लिए, और तब आपके पास कोई दूसरा घर न हो।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA के लिए ऋण 1 अप्रैल 2019 से 31 मार्च 2022 के बीच मंज़ूर हुआ हो, ₹45 लाख तक के स्टांप शुल्क मूल्य वाले घर के लिए, तब कोई दूसरा घर न हो, और 80EE में कोई दावा न किया हो।",
    "Interest deducted": "घटाया गया ब्याज", "Principal in 80C": "80C में मूलधन", "80EE or 80EEA": "80EE या 80EEA",
    "Saved by the loan": "ऋण से बचत", "Loss not used": "इस्तेमाल न हुआ घाटा", "Principal": "मूलधन",
    "Tax without the loan": "ऋण के बिना कर", "Tax with the loan": "ऋण के साथ कर",
    "My home isn’t finished yet, so nothing is deductible this year.": "मेरा घर अभी पूरा नहीं हुआ, इसलिए इस साल कुछ घटाया नहीं जा सकता।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "आप <em>$1</em> घटा सकते हैं"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "आप $1 घटा सकते हैं"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "आपका गृह ऋण इस साल <em>$1</em> कर बचाता है"),
    (r"^Your home loan saves " + A + r" in tax this year$", "आपका गृह ऋण इस साल $1 कर बचाता है"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरानी व्यवस्था: $1 (ऋण के बिना से $2 कम)। नई व्यवस्था: $3 ($4 कम)। $5 व्यवस्था $6 सस्ती है।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "पुरानी व्यवस्था: $1 (ऋण के बिना से $2 कम)। नई व्यवस्था: $3 ($4 कम)। $5 व्यवस्था सस्ती है।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरानी व्यवस्था: $1 (ऋण के बिना से $2 कम)। नई व्यवस्था: $3, जिसमें अपने रहने वाले घर पर कुछ नहीं मिलता। $4 व्यवस्था $5 सस्ती है।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "पुरानी व्यवस्था: $1 (ऋण के बिना से $2 कम)। नई व्यवस्था: $3, जिसमें अपने रहने वाले घर पर कुछ नहीं मिलता। $4 व्यवस्था सस्ती है।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 के ब्याज पर कोई कटौती नहीं मिलती।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "अपने रहने वाले घर के लिए साल में $1 की सीमा है$2$3। घर किराये पर दिया होता तो सारा ब्याज किराये के सामने गिना जाता।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 का घाटा आगे जाता है।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "मकान की संपत्ति के घाटे का सिर्फ़ ₹2 लाख इस साल आपकी दूसरी आय से घटता है; बाक़ी अगले 8 साल में मकान की संपत्ति की आय से समायोजित हो सकता है। "
     "नई व्यवस्था में $1 का पूरा घाटा बेकार जाता है।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "मकान से आपका $1 का घाटा नई व्यवस्था में आपका वेतन या दूसरी आय नहीं घटा सकता, और आगे भी नहीं ले जाया जा सकता। पुरानी व्यवस्था में यह पूरा इसी साल घटता है।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नई व्यवस्था में अपने रहने वाले घर से कुछ नहीं मिलता, फिर भी ऋण के साथ भी पुरानी व्यवस्था में $1 ज़्यादा कर लगता है। "
     "ब्याज और मूलधन तभी मदद करते हैं जब पुरानी व्यवस्था की आपकी कटौतियाँ इससे ज़्यादा हों।"),
    (r"^Pre-construction interest, part (\d) of 5$", "निर्माण से पहले का ब्याज, 5 में से भाग $1"),
    (r"^(80EEA?) on interest above the limit$", "सीमा से ऊपर के ब्याज पर $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ब्याज $2 और मूलधन $3 का $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "अपने रहने वाले घर के लिए $1 तक सीमित, सिर्फ़ पुरानी व्यवस्था"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 में से भाग $2$3"),
    (r"^Up to " + _RS + r" a year$", "साल में $1 तक"),
    (r"^Interest above the limit, up to " + A + r"$", "सीमा से ऊपर का ब्याज, $1 तक"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 घटा EPF $2 और दूसरा 80C $3"),
    (r"^" + A + r" paid$", "$1 भरा"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "हर सह-मालिक जो उधारकर्ता भी है और अपने पैसे से भरता है, अपने रिटर्न में अपना हिस्सा माँगता है, अपनी $1 और $2 की सीमाओं के साथ।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "मेरा गृह ऋण इस साल मेरा $1 कर बचाता है।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; दूसरी आय और उम्र भी",
    "Joint loan, or a loan for repairs":
        "संयुक्त ऋण, या मरम्मत के लिए ऋण",
    "Can lower what you can claim":
        "आप जितना घटा सकते हैं, वह इससे कम हो सकता है",
})
