"""Dogri page doi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="कराए दी आमदनी पर टैक्स कैलकुलेटर",
    title=f"कराए दी आमदनी पर टैक्स कैलकुलेटर: 30% कटौती, ब्याज, TDS, डोगरी च, {Y} | {C.SITE_NAME}",
    desc="कराए पर दित्ते घर दा कराया ते खर्च पाओ: मकान थमां आमदनी जां घाटा, 30% कटौती, संपत्ति टैक्स, कर्ज दा ब्याज, करायेदार दा TDS ते दौनें व्यवस्थाएं च टैक्स।",
    blurb="कराए पर दित्ते घर दा टैक्स: 30% कटौती, संपत्ति टैक्स, कर्ज दा ब्याज, घाटा, सह-मालिक ते TDS, दौनें व्यवस्थाएं च।",
    h1="कराए दी आमदनी पर टैक्स कैलकुलेटर",
    lede="कराए पर दित्ते घर दा कराया ते उस पर तुंदे खर्च पाओ। तुसें गी मकान दी संपत्ति थमां आमदनी जां घाटा मिलग, घाटे दा किन्ना हिस्सा अजें कम्म औंदा ऐ, "
         "तुंदा करायेदार किन्ना TDS कट्टी सकदा ऐ, ते परानी ते नमीं व्यवस्था च तुंदा टैक्स।",
    small="कराया मकान दी संपत्ति दी आमदनी मन्नेआ गेआ ऐ। मन्नियै चलेआ गेआ ऐ जे घर रिहायशी ऐ, पूरे टैक्स साल कराए पर रेहा जदूं तगर तुस घट्ट म्हीने नेईं पाओ, घर तुंदा ऐ, "
          "ते 2% जां 10% TDS करायेदार दी किस्म पर निर्भर ऐ। विदेश च भरेआ ब्याज, घर दा कारोबारी उपयोग ते वस्तु दे रूपै च कराया शामिल नेईं न। " + SHORT,
    secs=[("एह् कियां कम्म करदा ऐ", [
        "सालाना मूल्य (annual value): घर जिन्ना कराया लेई आई सकदा ऐ ते जेह्ड़ा कराया तुसें गी मिलदा ऐ, उंदे च थमां जेह्ड़ा मता होऐ। साल दे किश हिस्से घर खाल्ली रेहा "
        "ते कराया उस थमां घट्ट रेहा जिन्ना मिली सकदा हा, तां जेह्ड़ा कराया मिलेआ उऐ।",
        "संपत्ति टैक्स घटाओ: साल च तुंदा भरेआ नगरपालिका टैक्स घटदा ऐ। करायेदार दा भरेआ टैक्स नेईं।",
        "30% घटाओ: बचे हिस्से दा 30%, मरम्मत ते रखरखाव आस्तै। कोई बिल नेईं चाहिदा।",
        "ब्याज घटाओ: घर दे कर्ज दा पूरा ब्याज, कोई सीमा नेईं। घर पूरा होने शा पैह्लें दा ब्याज पंज हिस्सें च औंदा ऐ।",
        "बचे पर टैक्स: मुनाफा तुंदी दूई आमदनी च जुड़दा ऐ। घाटा परानी व्यवस्था च ₹2 लाख तगर घटदा ऐ, नमीं च बिल्कुल नेईं।"]),
          ("ध्यान रक्खो", [
        "30% च गै मरम्मत, कराया वसूली ते रखरखाव दा सारा खर्च शामिल ऐ; मरम्मत बक्खरा थमां नेईं घटाओ।",
        "TDS कटेआ होऐ तां बी पूरा कराया दस्सो, फ्ही Form 26AS थमां TDS दा क्रेडिट लैओ।",
        "व्यक्ति जां HUF करायेदार कराया ₹50,000 म्हीने शा मता होऐ तां 2% कट्टदा ऐ; कंपनी जां फर्म इमारत आस्तै 10% (धारा 393)।",
        "नमीं व्यवस्था च कराए दे घर दा घाटा तुंदी तनखाह टैक्स नेईं घटांदा ते हमेशां आस्तै चलेआ जंदा ऐ। घाटा बड्डा होऐ तां दौनें व्यवस्थाएं दी तुलना करो।",
        "सह-मालिक अपना-अपना हिस्सा दसदे न, जेकर डीड च हिस्से लिखे होन ते हर इक नै अपने पैसे थमां भरेआ होऐ।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "कराया", "Rent you get each month": "हर म्हीने मिलने आह्ला कराया", "From your tenant, before any TDS they cut": "करायेदार थमां, उसदे कट्टे TDS शा पैह्लें",
    "Months the home was let out": "किन्ने म्हीने घर कराए पर रेहा",
    "Blank means all 12. Fewer means it stood empty for part of the year": "खाल्ली दा मतलब पूरे 12। घट्ट दा मतलब साल दे किश हिस्से घर खाल्ली रेहा",
    "Rent it could fetch each month": "हर म्हीने एह् किन्ना कराया लेई आई सकदा ऐ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "सिर्फ जेकर एह् तुसें गी मिलने आह्ले कराए शा मता होऐ, जियां बाजार शा घट्ट कराया। खाल्ली: जेह्ड़ा कराया मिलदा ऐ",
    "Rent you could not recover this year": "इस साल जेह्ड़ा कराया वसूल नेईं होई पाया",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "जेह्ड़ा कराया करायेदार नै कदें नेईं दित्ता ते तुसें वसूलने दी कोशिश दी। शर्तां अंग्रेजी सफे पर न",
    "Your share of the home, %": "घर च तुंदा हिस्सा, %",
    "Co-owners each report their own share. Blank means you own all of it": "हर सह-मालिक अपना हिस्सा दसदा ऐ। खाल्ली दा मतलब पूरा घर तुंदा ऐ",
    "What you pay": "तुस केह् भरदे ओ", "Property tax you paid this year": "इस साल तुंदा भरेआ संपत्ति टैक्स",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "नगरपालिका गी इस टैक्स साल च तुंदा भरेआ टैक्स, चाहे ओह् कुसै बी साल दा होऐ",
    "Home-loan interest for the year": "साल दा होम लोन ब्याज",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "पूरे घर दा; तुंदा हिस्सा अपने-तुस निकलदा ऐ। कराए दे घर पर कोई सीमा नेईं",
    "Interest paid before the home was finished": "घर पूरा होने शा पैह्लें भरेआ ब्याज",
    "Home finished this year: part 1 of 5": "घर इस साल पूरा होआ: 5 च थमां भाग 1", "Finished last year: part 2 of 5": "पिछले साल पूरा होआ: 5 च थमां भाग 2",
    "Finished 2 years ago: part 3 of 5": "2 साल पैह्लें पूरा होआ: 5 च थमां भाग 3", "Finished 3 years ago: part 4 of 5": "3 साल पैह्लें पूरा होआ: 5 च थमां भाग 4",
    "Finished 4 years ago: part 5 of 5": "4 साल पैह्लें पूरा होआ: 5 च थमां भाग 5",
    "It is claimed in five equal parts from the year the home is finished": "एह् घर पूरा होने आह्ले साल थमां पंज बराबर हिस्सें च घटदा ऐ",
    "Total interest paid before it was finished": "पूरा होने शा पैह्लें भरेआ कुल ब्याज", "All of it, from your lender’s certificates": "पूरा, तुंदे ऋणदाता दे प्रमाणपत्रें थमां",
    "House property loss brought forward": "अग्गें लाया गेआ मकान दी संपत्ति दा घाटा",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "पिछले टैक्स सालें थमां, 8 साल पिच्छें तगर; पैह्लें इस साल दे कराए थमां घटदा ऐ",
    "Your tenant": "तुंदा करायेदार", "Who pays you rent": "तुसें गी कराया केह्ड़ा दिंदा ऐ", "An individual or HUF": "कोई व्यक्ति जां HUF",
    "A company, firm or audited business": "कोई कंपनी, फर्म जां ऑडिट आह्ला कारोबार", "Decides the TDS rate, if any": "इस्सै थमां TDS दी दर तय होंदी ऐ, जेकर लग्गे",
    "Your other income, to work out the tax": "टैक्स कड्ढने आस्तै तुंदी दूई आमदनी", "Other income a year": "साल दी दूई आमदनी",
    "Old-regime deductions": "परानी व्यवस्था दी कटौतियां",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS ते बाकी, सिर्फ परानी व्यवस्था आस्तै",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS ते बाकी (हून धारा 123 थमां 154), सिर्फ परानी व्यवस्था आस्तै",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "हर म्हीने मिलने आह्ला कराया पाओ।",
    "Your share should be more than 0% and at most 100%.": "तुंदा हिस्सा 0% शा मता ते मते शा मता 100% होना चाहिदा।",
    "Months let out should be between 0 and 12.": "कराए दे म्हीने 0 थमां 12 दे बश्कार होने चाहिदा।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "मकान थमां अपनी आमदनी दिक्खने आस्तै मिलने आह्ला मासिक कराया, जां तुंदा भरेआ ब्याज ते संपत्ति टैक्स पाओ।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "जेह्ड़ा कराया वसूल नेईं होआ ओह् कराए दे म्हीनें दे कराए शा मता ऐ। दौनें आंकड़े जांचो।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नमीं व्यवस्था च घाटा तुंदी दूई आमदनी नेईं घटाई सकदा, इस करी उत्थें तुंदा टैक्स नेईं बदलदा।",
    "Vacancy relief.": "खाल्ली रौह्ने दी राहत।", "The annual value is the higher figure.": "सालाना मूल्य बड्डा आंकड़ा ऐ।",
    "Your tenant should cut tax.": "तुंदे करायेदार गी टैक्स कट्टना चाहिदा।",
    "Annual value": "सालाना मूल्य (annual value)", "Annual value, your share": "सालाना मूल्य, तुंदा हिस्सा",
    "Less property tax you paid": "घटा: तुंदा भरेआ संपत्ति टैक्स", "Less 30% standard deduction": "घटा: 30% मानक कटौती",
    "Less home-loan interest": "घटा: होम लोन दा ब्याज", "Less loss brought forward": "घटा: अग्गें लाया गेआ घाटा",
    "Loss from house property": "मकान दी संपत्ति थमां घाटा", "Income or loss from house property": "मकान दी संपत्ति थमां आमदनी जां घाटा",
    "Carried forward, old regime": "अग्गें लैता गेआ, परानी व्यवस्था",
    "Earlier loss still to carry forward": "पैह्लें दा घाटा जेह्ड़ा अजें अग्गें जाना ऐ", "New regime tax": "नमीं व्यवस्था दा टैक्स",
    "TDS your tenant may cut": "करायेदार जेह्ड़ा TDS कट्टी सकदा ऐ",
    "Rent for the year": "साल दा कराया", "Less rent you couldn’t recover": "घटा: जेह्ड़ा कराया वसूल नेईं होआ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "छोड़ेआ गेआ, जेकर करायेदार नै नेईं दित्ता ते तुसें नियमें च बताए कदम चुक्के",
    "Rent it could fetch": "एह् किन्ना कराया लेई आई सकदा ऐ",
    "Empty part of the year and the rent is lower, so the rent received": "साल दे किश हिस्से खाल्ली रेहा ते कराया घट्ट ऐ, इस करी मिलेआ कराया",
    "The higher of the rent it could fetch and the rent received": "जिन्ना कराया लेई आई सकदा ऐ ते जेह्ड़ा मिलेआ, उंदे च शा मता",
    "Your share": "तुंदा हिस्सा", "Less property tax paid": "घटा: भरेआ संपत्ति टैक्स",
    "Tax you paid to the local body in the year": "साल च स्थानीय निकाय गी तुंदा भरेआ टैक्स",
    "Tax you paid to the local body in the year, your share": "साल च स्थानीय निकाय गी तुंदा भरेआ टैक्स, तुंदा हिस्सा",
    "Net annual value": "शुद्ध सालाना मूल्य", "Less 30%": "घटा: 30%", "A flat allowance for repairs; no bills needed": "मरम्मत दी सिद्धी छूट; कोई बिल नेईं चाहिदा",
    "Less interest": "घटा: ब्याज", "In full for a let-out home": "कराए दे घर पर पूरा", "In full for a let-out home, your share": "कराए दे घर पर पूरा, तुंदा हिस्सा",
    "Less pre-construction interest": "घटा: निर्माण शा पैह्लें दा ब्याज",
    "Set off against house property income only": "सिर्फ मकान दी संपत्ति दी आमदनी थमां घटदा ऐ", "A minus sign is a loss": "माइनस दा मतलब घाटा",
    "Set off this year, old regime": "इस साल घटा, परानी व्यवस्था", "Up to ₹2 lakh against other income (section 109)": "दूई आमदनी थमां ₹2 लाख तगर (धारा 109)",
    "Carried forward": "अग्गें लैता गेआ", "Up to 8 years, against house property income (section 110)": "8 साल तगर, मकान दी संपत्ति दी आमदनी थमां (धारा 110)",
    "Old regime tax without the house": "मकान दे बिना परानी व्यवस्था दा टैक्स", "New regime tax without the house": "मकान दे बिना नमीं व्यवस्था दा टैक्स",
    "A loss can’t reduce other income": "घाटा दूई आमदनी नेईं घटाई सकदा",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "तुंदी दुकान जां दफ्तर दा कराया बी मकान दी संपत्ति दी आमदनी ऐ, जदूं तगर तुस उत्थें आपूं कारोबार नेईं चलाओ।",
    "To use the old regime a salaried person must file by the due date.":
        "परानी व्यवस्था लैने आस्तै वेतनभोगी गी आखरी तरीक तगर रिटर्न भरना होग।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "हर सह-मालिक अपना हिस्सा दसदा ऐ, जेकर डीड च हिस्से लिखे होन ते हर इक नै अपने पैसे थमां भरेआ होऐ।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS पैह्लें थमां भरेआ टैक्स ऐ: एह् तुंदे टैक्स च क्रेडिट होंदा ऐ ते Form 26AS ते तुंदे AIS च लभदा ऐ। एह् पूरे कराए पर कटोंदा ऐ, इस करी सह-मालिकें च बंडदा ऐ।",
    "Old regime": "परानी व्यवस्था", "New regime": "नमीं व्यवस्था", "House saves": "मकान थमां बचत", "House adds": "मकान थमां बढ़ा",
    "Loss set off": "घटाया गेआ घाटा", "Loss used": "कम्म आया घाटा",
    "Item": "मद", "Amount": "रकम", "Property tax": "संपत्ति टैक्स", "30% deduction": "30% कटौती", "Annual value (your share)": "सालाना मूल्य (तुंदा हिस्सा)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "इस मकान थमां तुंदी आमदनी: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "इस मकान थमां तुंदा घाटा: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "इस मकान पर किश टैक्स जोग नेईं: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "एह् किन्ना टैक्स जोड़दा ऐ, एह् दिक्खने आस्तै अपनी तनखाह जां दूई आमदनी पाओ। 30% दी कटौती ते ब्याज दे बाद मकान थमां $1 ऐ।"),
    (r"^a loss of " + A + r"$", "$1 दा घाटा"),
    (r"^income of " + A + r"$", "$1 दी आमदनी"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "परानी व्यवस्था च एह् तुंदा टैक्स $1 घटांदा ऐ, कीजे घाटे दा ₹2 लाख तगर तुंदी दूई आमदनी थमां घटदा ऐ।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "परानी व्यवस्था च एह् तुंदा टैक्स नेईं घटांदा, जेह्ड़ा घाटे कन्नै जां बिना $1 ऐ।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "एह् परानी व्यवस्था च तुंदे टैक्स च $1 ते नमीं च $2 जोड़दा ऐ।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 व्यवस्था च तुस कुल $1 भरदे ओ$3।"),
    (r"^, " + A + r" less than in the other$", ", दूई थमां $1 घट्ट"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 दा घाटा।</b> परानी व्यवस्था: इस साल $2 तुंदी दूई आमदनी थमां घटदा ऐ$3। नमीं व्यवस्था: इसदा किश बी तुंदी दूई आमदनी नेईं घटाई सकदा, ते अधिनियम इसगी खत्म मनदा ऐ, "
     "इस करी किश बी अग्गें नेईं मन्नियै चलो।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " ते $1 8 साल अग्गें जंदा ऐ, सिर्फ मकान दी संपत्ति दी आमदनी थमां घटने आस्तै"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " ते $1 8 साल अग्गें जंदा ऐ, सिर्फ मकान दी संपत्ति दी आमदनी थमां घटने आस्तै"),
    (r"^A loss of " + A + r"\.$", "$1 दा घाटा।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>खाल्ली रौह्ने दी राहत।</b> घर $1 म्हीने खाल्ली रेहा ते कराया उस थमां घट्ट रेहा जिन्ना मिली सकदा हा, इस करी सालाना मूल्य तुसें गी मिलेआ $2 ऐ, नेईं जे $3 जेह्ड़ा एह् कमाई सकदा हा।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>सालाना मूल्य बड्डा आंकड़ा ऐ।</b> घर $1 लेई आई सकदा हा, तुसें गी मिले $2 शा मता, ते खाल्ली रौह्ने दी राहत तां गै मिलदी ऐ जदूं घर साल दे किश हिस्से खाल्ली रेहा होऐ।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>तुंदे करायेदार गी टैक्स कट्टना चाहिदा।</b> म्हीने च ₹50,000 शा मता कराया: $2 पर लगभग $1, जिसदा क्रेडिट तुस अपने रिटर्न च लैंदे ओ।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "म्हीने च ₹50,000 शा मता कराया: $2 पर लगभग $1, जिसदा क्रेडिट तुस अपने रिटर्न च लैंदे ओ।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "घटा: निर्माण शा पैह्लें दा ब्याज, 5 च थमां भाग $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 म्हीने"),
    (r"^([\d.]+%) of the annual value$", "सालाना मूल्य दा $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; कराया म्हीने च ₹50,000 शा मता ऐ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% दी कटौती ते ब्याज दे बाद इस साल कराए दे मकान थमां मेरी आमदनी $1 ऐ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "सिर्फ चिरें रिटर्न भरने कन्नै मकान दा घाटा रद्द नेईं होंदा (धारा 121 च इसदा जिकर नेईं ऐ)। पर चिरें भरने आह्ले वेतनभोगी पर नमीं व्यवस्था च टैक्स लगदा ऐ, जित्थै एह् सफा घाटे गी अग्गें जंदा नेईं मनदा।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>दिक्खो जे पैह्लें दा घाटा कुत्थुआं आया।</b> जिस घरै च तुस आपूं रौंह्दे ओ, उसदे कर्जे दे ब्याज थमां होए दा घाटा नमीं व्यवस्था च नेईं घटदा (धारा 202(2)(b))। तुंदा घाटा ऐसा होऐ, तां नमीं व्यवस्था दा टैक्स इत्थै दस्से दे थमां बद्ध होग।",
    "Empty months, co-owners or unpaid rent":
        "खाल्ली म्हीने, सांझे मालक जां नेईं मिलेआ कराया",
    "Also a rent below the market":
        "बजार थमां घट्ट कराया बी",
    "Earlier interest or loss":
        "पैह्लें दा ब्याज जां घाटा",
    "Before it was finished":
        "घर पूरा होने शा पैह्लें दा",
    "Matters above ₹50,000 a month":
        "म्हीने च ₹50,000 थमां उप्पर होऐ तां जरूरी",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "दिक्खो जे पैह्लें दा घाटा कुत्थुआं आया। जिस घरै च तुस आपूं रौंह्दे ओ, उसदे कर्जे दे ब्याज थमां होए दा घाटा नमीं व्यवस्था च नेईं घटदा (धारा 202(2)(b))। तुंदा घाटा ऐसा होऐ, तां नमीं व्यवस्था दा टैक्स इत्थै दस्से दे थमां बद्ध होग।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>इक होर व्याख्या।</b> धारा 21(2) एह् राहत उसलै दिंदी ऐ जिसलै कराया “इस चाल्ली खाल्ली रौह्ने करी” घट्ट होऐ। खाल्ली म्हीनें दे बिना बी तुंदा कराया $1 थमां घट्ट रौंह्दा, इस करी अधिकारी आखी सकदा ऐ जे खाल्ली रौह्ना वजह नेईं ऐ, ते $2 गी सालाना मूल्य मन्नी सकदा ऐ। एह् सफा तुसें गी मिलेआ कराया लैंदा ऐ; $3खाल्ली घर ते नेईं मिले दे कराए दी जांच</a> दोऐ दसदी ऐ।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "इक होर व्याख्या। धारा 21(2) एह् राहत उसलै दिंदी ऐ जिसलै कराया “इस चाल्ली खाल्ली रौह्ने करी” घट्ट होऐ। खाल्ली म्हीनें दे बिना बी तुंदा कराया $1 थमां घट्ट रौंह्दा, इस करी अधिकारी आखी सकदा ऐ जे खाल्ली रौह्ना वजह नेईं ऐ, ते $2 गी सालाना मूल्य मन्नी सकदा ऐ। एह् सफा तुसें गी मिलेआ कराया लैंदा ऐ; खाल्ली घर ते नेईं मिले दे कराए दी जांच दोऐ दसदी ऐ।"),
]
