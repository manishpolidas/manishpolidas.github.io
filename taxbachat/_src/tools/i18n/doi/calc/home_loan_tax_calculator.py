"""Dogri page doi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "परानी व्यवस्था च "

PAGE = dict(
    name="होम लोन (home loan) टैक्स कैलकुलेटर",
    title=f"होम लोन टैक्स कैलकुलेटर: ब्याज, मूलधन, 80EE, 80EEA, डोगरी च, {Y} | {C.SITE_NAME}",
    desc="ऋणदाता दे प्रमाणपत्र थमां ब्याज ते मूलधन पाओ: होम लोन थमां दौनें व्यवस्थाएं च किन्ना टैक्स बचदा ऐ, अपने जां कराए दे घर पर, अकेले जां सह-मालिक कन्नै।",
    blurb="होम लोन थमां दौनें व्यवस्थाएं च किन्ना टैक्स बचदा ऐ: ब्याज, मूलधन, कराए दा घर, संयुक्त कर्ज।",
    h1="होम लोन (home loan) टैक्स कैलकुलेटर",
    lede="अपने ऋणदाता दे प्रमाणपत्र थमां इस साल दा ब्याज ते मूलधन पाओ, ते दिक्खो जे तुंदा होम लोन हर व्यवस्था च किन्ना टैक्स बचांदा ऐ, "
         "अपने रौह्ने आह्ले घर आस्तै जां कराए पर दित्ते घर आस्तै, अकेले जां कुसै सह-मालिक कन्नै।",
    small="मन्नियै चलेआ गेआ ऐ जे इक घर ते इक कर्ज ऐ, तुस 60 शा घट्ट उमर दे निवासी ओ जदूं तगर तुस उमर नेईं पाओ, ते मकान थमां कोई दूई आमदनी नेईं ऐ। " + SHORT,
    secs=[("एह् कियां कम्म करदा ऐ", [
        "अपने रौह्ने आह्ला घर: परानी व्यवस्था च साल च ₹2 लाख तगर दा ब्याज तुंदी आमदनी थमां मकान दी संपत्ति दे घाटे दे रूपै च घटदा ऐ। कर्ज मरम्मत आस्तै होऐ, "
        "जां घर कर्ज आह्ले साल दे अंत थमां पंज साल बाद पूरा होआ होऐ, तां सीमा ₹30,000 ऐ। नमीं व्यवस्था च किश नेईं मिलदा।",
        "कराए पर दित्ता घर: कराया घटा संपत्ति टैक्स, घटा 30%, घटा पूरा ब्याज। दौनें व्यवस्थाएं च ब्याज कराए थमां पूरा घटदा ऐ। घाटा बचे तां परानी "
        "व्यवस्था उसदा ₹2 लाख तगर तनखाह थमां घटांदी ऐ ते बाकी 8 साल अग्गें लेई जंदी ऐ; नमीं व्यवस्था उसगी नेईं गिनदी।",
        "मूलधन ते स्टांप शुल्क: परानी व्यवस्था च 80C च, तुंदे EPF, PPF ते बीमे कन्नै उस्सै ₹1.5 लाख दे अंदर। एह् कैलकुलेटर मूलधन घर पूरा होने दे साल थमां गिनदा ऐ।",
        "कब्जे शा पैह्लें दा ब्याज: घर पूरा होने आह्ले साल थमां पंज बराबर हिस्सें च घटदा ऐ। अपने रौह्ने आह्ले घर आस्तै एह् उस्सै ₹2 लाख दी सीमा च ऐ।",
        "संयुक्त कर्ज: हर सह-मालिक जेह्ड़ा सह-उधारकर्ता बी ऐ, ब्याज ते मूलधन दा अपना हिस्सा मंगदा ऐ, अपनी ₹2 लाख ते ₹1.5 लाख दी सीमाएं कन्नै।"]),
          ("कानून हून कुत्थें ऐ", [
        "ब्याज: 1961 दे अधिनियम दी धारा 24(b) हून इन्कम टैक्स अधिनियम, 2025 दी धारा 22 ऐ। घाटे दा समायोजन ते अग्गें लेई जाना: धारा 109 ते 110।",
        "नमीं व्यवस्था: धारा 202 (परानी 115BAC) अपने रौह्ने आह्ले घर दा ब्याज ते मकान दी संपत्ति दा घाटा नेईं गिनदी।",
        "मूलधन ते स्टांप शुल्क: 80C हून धारा 123 ऐ। 80EE ते 80EEA हून धारा 130 ते 131 न, पैह्लें आह्ली तरीकें ते सीमाएं कन्नै।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", कीजे कर्ज मरम्मत आस्तै ऐ जां घर कर्ज आह्ले साल दे पंज साल शा मता बाद पूरा होआ",
    ", after 80EE or 80EEA": ", 80EE जां 80EEA दे बाद", ", inside the same cap": ", उस्सै सीमा दे अंदर",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "तुंदा होम लोन", "The home": "घर",
    "I live in it, or it’s empty": "मैं इस च रौंह्दा आं, जां एह् खाल्ली ऐ", "It’s let out": "एह् कराए पर दित्ता ऐ",
    "Interest this year": "इस साल दा ब्याज",
    "From your lender’s certificate, for the whole loan": "ऋणदाता दे प्रमाणपत्र थमां, पूरे कर्ज दा",
    "Principal repaid this year": "इस साल चुकाया मूलधन",
    "Your share of the loan and home, %": "कर्ज ते घर च तुंदा हिस्सा, %",
    "For a joint loan with a co-owner; blank for 100%": "सह-मालिक कन्नै संयुक्त कर्ज आस्तै; 100% आस्तै खाल्ली छोड़ो",
    "Rent you receive a year": "साल च मिलने आह्ला कराया", "Your whole home’s rent": "पूरे घर दा कराया",
    "Property tax you pay a year": "साल च भरेआ संपत्ति टैक्स",
    "The loan was to": "कर्ज कीऽ लैता", "Buy or build": "खरीदने जां बनाने आस्तै", "Repair or renovate": "मरम्मत जां नवीनीकरण आस्तै",
    "Bought under construction, first-home deductions, stamp duty": "निर्माणाधीन खरीद, पैह्लें घर दी कटौतियां, स्टांप शुल्क",
    "When you got possession": "कब्जा कदूं मिलेआ", "Or when building was completed": "जां निर्माण कदूं पूरा होआ",
    "Before April 2022, or none": "अप्रैल 2022 शा पैह्लें, जां कोई नेईं", "2026-27, this year": "2026-27, एह् साल",
    "Not finished yet": "अजें पूरा नेईं होआ",
    "Interest paid before that year, in total": "उस साल शा पैह्लें भरेआ ब्याज, कुल",
    "Before possession; it comes off in five parts": "कब्जे शा पैह्लें दा; एह् पंज हिस्सें च घटदा ऐ",
    "Finished more than five years after the year you borrowed": "कर्ज आह्ले साल दे पंज साल शा मता बाद पूरा होआ",
    "The limit for a home you live in drops to ₹30,000": "अपने रौह्ने आह्ले घर दी सीमा घटियै ₹30,000 होई जंदी ऐ",
    "Extra deduction for a first home": "पैह्लें घर आस्तै अतिरिक्त कटौती",
    "Only if the loan and home meet its conditions": "सिर्फ तां जदूं कर्ज ते घर इसदी शर्तां पूरी करो",
    "No, or not sure": "नेईं, जां पक्का नेईं",
    "80EE: loan sanctioned in 2016-17": "80EE: कर्ज 2016-17 च मंजूर होआ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: कर्ज अप्रैल 2019 थमां मार्च 2022 दे बश्कार मंजूर होआ",
    "Stamp duty and registration paid this year": "इस साल भरेआ स्टांप शुल्क ते रजिस्ट्रेशन",
    "For 80C, in the year you bought": "80C आस्तै, खरीद आह्ले साल च",
    "Tax-free HRA you claim": "तुंदा मांगा टैक्स-मुक्त HRA",
    "Old regime only; work it out with the HRA calculator": "सिर्फ परानी व्यवस्था; HRA कैलकुलेटर थमां कड्ढो",
    "Interest and the like": "ब्याज वगैरह", "Your other old-regime deductions": "परानी व्यवस्था दी तुंदी दूई कटौतियां",
    "Your own EPF a year": "साल च तुंदा अपना EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "एह् मूलधन कन्नै 80C दी ₹1.5 लाख दी सीमा साझा करदा ऐ",
    "Other 80C: PPF, ELSS, insurance, school fees": "दूआ 80C: PPF, ELSS, बीमा, स्कूल फीस",
    "Other deductions: 80D, NPS and the like": "दूई कटौतियां: 80D, NPS वगैरह",
    "Prepay the loan or not?": "कर्ज पैह्लें चुकाओ जां नेईं?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "तुंदा हिस्सा 0% शा मता ते मते शा मता 100% होना चाहिदा।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "अपने ऋणदाता दे प्रमाणपत्र थमां इस साल भरेआ ब्याज ते मूलधन पाओ।",
    "The property tax is more than the rent. Check the two figures.": "संपत्ति टैक्स कराए शा मता ऐ। दौनें आंकड़े जांचो।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "घर पूरा होने तगर घटाने गी किश नेईं: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "घर पूरा होने तगर घटाने गी किश नेईं: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "कब्जे शा पैह्लें भरेआ ब्याज घर पूरा होने आह्ले साल थमां पंज बराबर हिस्सें च घटदा ऐ, ते एह् कैलकुलेटर 80C आस्तै मूलधन बी तां गै थमां गिनदा ऐ।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "इस कन्नै किन्ना टैक्स बचदा ऐ ते केह्ड़ी व्यवस्था सस्ती ऐ, एह् दिक्खने आस्तै अपनी तनखाह जां दूई आमदनी पाओ।",
    "Keep every interest certificate.": "ब्याज दा हर प्रमाणपत्र सांभियै रक्खो।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "घर पूरा होने आह्ले साल शा पैह्लें दे 31 मार्च तगर भरेआ ब्याज जोड़ो; उस साल थमां पंज साल तगर हर साल इसदा पंजमां हिस्सा घटदा ऐ।",
    "The new regime can’t use the loss.": "नमीं व्यवस्था घाटे दा इस्तेमाल नेईं करी सकदी।",
    "The new regime is still cheaper.": "नमीं व्यवस्था फ्ही बी सस्ती ऐ।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "तुस HRA बी मंगदे ओ: एह् तां गै चलदा ऐ जदूं तुस कराए दे घर च रौंह्दे होन, जियां इस करी जे तुंदा अपना घर दूए शहर च ऐ जां अजें बनदा ऐ।",
    "Your share of the interest": "ब्याज च तुंदा हिस्सा", "Rent after property tax": "संपत्ति टैक्स दे बाद कराया",
    "Less 30% for repairs": "घटा: मरम्मत आस्तै 30%", "Interest deducted, old regime": "घटाया गेआ ब्याज, परानी व्यवस्था",
    "Interest above the limit": "सीमा शा उप्पर दा ब्याज", "Principal and stamp duty in 80C": "80C च मूलधन ते स्टांप शुल्क",
    "Income or loss from the house": "मकान थमां आमदनी जां घाटा", "Loss carried forward, old regime": "अग्गें लैता गेआ घाटा, परानी व्यवस्था",
    "Loss lost in the new regime": "नमीं व्यवस्था च बेकार गेआ घाटा", "Old regime tax": "परानी व्यवस्था दा टैक्स",
    "Your co-owner’s share: interest": "सह-मालिक दा हिस्सा: ब्याज", "Your co-owner’s share: principal": "सह-मालिक दा हिस्सा: मूलधन",
    "Your share": "तुंदा हिस्सा", "Rent less property tax": "कराया घटा संपत्ति टैक्स",
    "Less 30% standard deduction": "घटा: 30% मानक कटौती", "Whatever you spend on repairs": "मरम्मत पर तुस जेह्ड़ा बी खर्च करो",
    "Less interest": "घटा: ब्याज", "In full, in both regimes": "पूरा, दौनें व्यवस्थाएं च", "Interest": "ब्याज",
    "Pre-construction interest": "निर्माण शा पैह्लें दा ब्याज", "Income from the house": "मकान थमां आमदनी",
    "Loss from the house, old regime": "मकान थमां घाटा, परानी व्यवस्था", "Negative is a loss": "माइनस दा मतलब घाटा",
    "Set off against other income, old regime": "दूई आमदनी थमां समायोजित, परानी व्यवस्था",
    "Carried forward, old regime": "अग्गें लैता गेआ, परानी व्यवस्था",
    "Against house income for up to 8 years": "मकान दी आमदनी दे सामने 8 साल तगर",
    "80C room left": "80C च बची थाह्र", "Principal and stamp duty used": "इस्तेमाल होआ मूलधन ते स्टांप शुल्क",
    "Old regime tax without the loan": "कर्ज दे बिना परानी व्यवस्था दा टैक्स",
    "New regime tax without the loan": "कर्ज दे बिना नमीं व्यवस्था दा टैक्स", "New regime tax with it": "इसदे कन्नै नमीं व्यवस्था दा टैक्स",
    "Interest comes off the rent; a loss isn’t set off": "ब्याज कराए थमां घटदा ऐ; घाटा समायोजित नेईं होंदा",
    "Nothing for a home you live in": "अपने रौह्ने आह्ले घर आस्तै किश नेईं", "Saved": "बचत",
    "Cheaper regime without the loan minus cheaper regime with it": "कर्ज दे बिना सस्ती व्यवस्था दा टैक्स घटा कर्ज कन्नै सस्ती व्यवस्था दा टैक्स",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "परानी व्यवस्था अपने रौह्ने आह्ले घर दा ब्याज, मूलधन ते स्टांप शुल्क, ते 80EE जां 80EEA गिनदी ऐ; नमीं व्यवस्था सिर्फ कराए पर दित्ते घर दा ब्याज, उसदे कराए दे सामने, गिनदी ऐ।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "परानी व्यवस्था लैने आस्तै रिटर्न आखरी तरीक तगर भरना जरूरी ऐ, जेह्ड़ा मते सारे वेतनभोगियें आस्तै 31 जुलाई ऐ।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE आस्तै कर्ज 1 अप्रैल 2016 थमां 31 मार्च 2017 दे बश्कार मंजूर होआ होऐ, ₹35 लाख तगर दा, ₹50 लाख तगर दे घर आस्तै, ते तां तुंदे कोल कोई दूआ घर नेईं होऐ।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA आस्तै कर्ज 1 अप्रैल 2019 थमां 31 मार्च 2022 दे बश्कार मंजूर होआ होऐ, ₹45 लाख तगर दे स्टांप शुल्क मूल्य आह्ले घर आस्तै, तां कोई दूआ घर नेईं होऐ, ते 80EE च कोई दावा नेईं कीता होऐ।",
    "Interest deducted": "घटाया गेआ ब्याज", "Principal in 80C": "80C च मूलधन", "80EE or 80EEA": "80EE जां 80EEA",
    "Saved by the loan": "कर्ज थमां बचत", "Loss not used": "इस्तेमाल नेईं होआ घाटा", "Principal": "मूलधन",
    "Tax without the loan": "कर्ज दे बिना टैक्स", "Tax with the loan": "कर्ज कन्नै टैक्स",
    "My home isn’t finished yet, so nothing is deductible this year.": "मेरा घर अजें पूरा नेईं होआ, इस करी इस साल किश घटाया नेईं जाई सकदा।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "तुस <em>$1</em> घटाई सकदे ओ"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "तुस $1 घटाई सकदे ओ"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "तुंदा होम लोन इस साल <em>$1</em> टैक्स बचांदा ऐ"),
    (r"^Your home loan saves " + A + r" in tax this year$", "तुंदा होम लोन इस साल $1 टैक्स बचांदा ऐ"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "परानी व्यवस्था: $1 (कर्ज दे बिना थमां $2 घट्ट)। नमीं व्यवस्था: $3 ($4 घट्ट)। $5 व्यवस्था $6 सस्ती ऐ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "परानी व्यवस्था: $1 (कर्ज दे बिना थमां $2 घट्ट)। नमीं व्यवस्था: $3 ($4 घट्ट)। $5 व्यवस्था सस्ती ऐ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "परानी व्यवस्था: $1 (कर्ज दे बिना थमां $2 घट्ट)। नमीं व्यवस्था: $3, जिस च अपने रौह्ने आह्ले घर पर किश नेईं मिलदा। $4 व्यवस्था $5 सस्ती ऐ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "परानी व्यवस्था: $1 (कर्ज दे बिना थमां $2 घट्ट)। नमीं व्यवस्था: $3, जिस च अपने रौह्ने आह्ले घर पर किश नेईं मिलदा। $4 व्यवस्था सस्ती ऐ।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 दे ब्याज पर कोई कटौती नेईं मिलदी।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "अपने रौह्ने आह्ले घर आस्तै साल च $1 दी सीमा ऐ$2$3। घर कराए पर दित्ता होंदा तां सारा ब्याज कराए दे सामने गिनेआ जंदा।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 दा घाटा अग्गें जंदा ऐ।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "मकान दी संपत्ति दे घाटे दा सिर्फ ₹2 लाख इस साल तुंदी दूई आमदनी थमां घटदा ऐ; बाकी अगले 8 साल च मकान दी संपत्ति दी आमदनी थमां समायोजित होई सकदा ऐ। "
     "नमीं व्यवस्था च $1 दा पूरा घाटा बेकार जंदा ऐ।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "मकान थमां तुंदा $1 दा घाटा नमीं व्यवस्था च तुंदी तनखाह जां दूई आमदनी नेईं घटाई सकदा, ते अग्गें बी नेईं लैता जाई सकदा। परानी व्यवस्था च एह् पूरा इस्सै साल घटदा ऐ।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नमीं व्यवस्था च अपने रौह्ने आह्ले घर थमां किश नेईं मिलदा, फ्ही बी कर्ज कन्नै बी परानी व्यवस्था च $1 मता टैक्स लगदा ऐ। "
     "ब्याज ते मूलधन तां गै मदद करदे न जदूं परानी व्यवस्था दी तुंदी कटौतियां इस कन्नै मता होन।"),
    (r"^Pre-construction interest, part (\d) of 5$", "निर्माण शा पैह्लें दा ब्याज, 5 च थमां भाग $1"),
    (r"^(80EEA?) on interest above the limit$", "सीमा शा उप्पर दे ब्याज पर $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ब्याज $2 ते मूलधन $3 दा $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "अपने रौह्ने आह्ले घर आस्तै $1 तगर सीमित, सिर्फ परानी व्यवस्था"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 च थमां भाग $2$3"),
    (r"^Up to " + _RS + r" a year$", "साल च $1 तगर"),
    (r"^Interest above the limit, up to " + A + r"$", "सीमा शा उप्पर दा ब्याज, $1 तगर"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 घटा EPF $2 ते दूआ 80C $3"),
    (r"^" + A + r" paid$", "$1 भरेआ"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "हर सह-मालिक जेह्ड़ा उधारकर्ता बी ऐ ते अपने पैसे थमां भरदा ऐ, अपने रिटर्न च अपना हिस्सा मंगदा ऐ, अपनी $1 ते $2 दी सीमाएं कन्नै।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "मेरा होम लोन इस साल मेरा $1 टैक्स बचांदा ऐ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; दूई आमदनी ते उमर बी",
    "Joint loan, or a loan for repairs":
        "सांझा कर्जा, जां मरम्मत आस्तै कर्जा",
    "Can lower what you can claim":
        "तुस जिन्ना घटाई सकदे ओ, ओह् इस कन्नै घट्ट होई सकदा ऐ",
})
