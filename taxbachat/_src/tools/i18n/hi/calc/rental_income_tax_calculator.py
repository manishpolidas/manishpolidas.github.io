"""Hindi page hi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="किराये की आय पर कर कैलकुलेटर",
    title=f"किराये की आय पर कर कैलकुलेटर: 30% कटौती, ब्याज, TDS, हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="किराये पर दिए घर का किराया और ख़र्च डालें: मकान से आय या घाटा, 30% कटौती, संपत्ति कर, ऋण का ब्याज, किरायेदार का TDS और दोनों व्यवस्थाओं में कर।",
    blurb="किराये पर दिए घर का कर: 30% कटौती, संपत्ति कर, ऋण का ब्याज, घाटा, सह-मालिक और TDS, दोनों व्यवस्थाओं में।",
    h1="किराये की आय पर कर कैलकुलेटर",
    lede="किराये पर दिए घर का किराया और उस पर आपके ख़र्च डालें। आपको मकान की संपत्ति से आय या घाटा मिलेगा, घाटे का कितना हिस्सा अभी काम आता है, "
         "आपका किरायेदार कितना TDS काट सकता है, और पुरानी और नई व्यवस्था में आपका कर।",
    small="किराया मकान की संपत्ति की आय माना गया है। मानकर चला गया है कि घर रिहायशी है, पूरे कर वर्ष किराये पर रहा जब तक आप कम महीने न डालें, घर आपका है, "
          "और 2% या 10% TDS किरायेदार की किस्म पर निर्भर है। विदेश में भरा ब्याज, घर का कारोबारी उपयोग और वस्तु के रूप में किराया शामिल नहीं हैं। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "सालाना मूल्य (annual value): घर जितना किराया ला सकता है और जो किराया आपको मिलता है, उनमें से जो ज़्यादा हो। साल के कुछ हिस्से घर ख़ाली रहा "
        "और किराया उससे कम रहा जितना मिल सकता था, तो जो किराया मिला वही।",
        "संपत्ति कर घटाएँ: साल में आपका भरा नगरपालिका कर घटता है। किरायेदार का भरा कर नहीं।",
        "30% घटाएँ: बचे हिस्से का 30%, मरम्मत और रखरखाव के लिए। कोई बिल नहीं चाहिए।",
        "ब्याज घटाएँ: घर के ऋण का पूरा ब्याज, कोई सीमा नहीं। घर पूरा होने से पहले का ब्याज पाँच हिस्सों में आता है।",
        "बचे पर कर: मुनाफ़ा आपकी दूसरी आय में जुड़ता है। घाटा पुरानी व्यवस्था में ₹2 लाख तक घटता है, नई में बिल्कुल नहीं।"]),
          ("ध्यान रखें", [
        "30% में ही मरम्मत, किराया वसूली और रखरखाव का सारा ख़र्च शामिल है; मरम्मत अलग से न घटाएँ।",
        "TDS कटा हो तब भी पूरा किराया दिखाएँ, फिर Form 26AS से TDS का क्रेडिट लें।",
        "व्यक्ति या HUF किरायेदार किराया ₹50,000 महीने से ज़्यादा हो तो 2% काटता है; कंपनी या फ़र्म इमारत के लिए 10% (धारा 393)।",
        "नई व्यवस्था में किराये के घर का घाटा आपका वेतन कर नहीं घटाता और हमेशा के लिए चला जाता है। घाटा बड़ा हो तो दोनों व्यवस्थाओं की तुलना करें।",
        "सह-मालिक अपना-अपना हिस्सा दिखाते हैं, अगर डीड में हिस्से लिखे हों और हर एक ने अपने पैसे से भरा हो।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "किराया", "Rent you get each month": "हर महीने मिलने वाला किराया", "From your tenant, before any TDS they cut": "किरायेदार से, उसके काटे TDS से पहले",
    "Months the home was let out": "कितने महीने घर किराये पर रहा",
    "Blank means all 12. Fewer means it stood empty for part of the year": "खाली का मतलब पूरे 12। कम का मतलब साल के कुछ हिस्से घर ख़ाली रहा",
    "Rent it could fetch each month": "हर महीने यह कितना किराया ला सकता है",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "सिर्फ़ अगर यह आपको मिलने वाले किराये से ज़्यादा हो, जैसे बाज़ार से कम किराया। खाली: जो किराया मिलता है",
    "Rent you could not recover this year": "इस साल जो किराया वसूल नहीं हो पाया",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "जो किराया किरायेदार ने कभी नहीं दिया और आपने वसूलने की कोशिश की। शर्तें अंग्रेज़ी पन्ने पर हैं",
    "Your share of the home, %": "घर में आपका हिस्सा, %",
    "Co-owners each report their own share. Blank means you own all of it": "हर सह-मालिक अपना हिस्सा दिखाता है। खाली का मतलब पूरा घर आपका है",
    "What you pay": "आप क्या भरते हैं", "Property tax you paid this year": "इस साल आपका भरा संपत्ति कर",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "नगरपालिका को इस कर वर्ष में आपका भरा कर, चाहे वह किसी भी साल का हो",
    "Home-loan interest for the year": "साल का गृह ऋण ब्याज",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "पूरे घर का; आपका हिस्सा अपने-आप निकलता है। किराये के घर पर कोई सीमा नहीं",
    "Interest paid before the home was finished": "घर पूरा होने से पहले भरा ब्याज",
    "Home finished this year: part 1 of 5": "घर इस साल पूरा हुआ: 5 में से भाग 1", "Finished last year: part 2 of 5": "पिछले साल पूरा हुआ: 5 में से भाग 2",
    "Finished 2 years ago: part 3 of 5": "2 साल पहले पूरा हुआ: 5 में से भाग 3", "Finished 3 years ago: part 4 of 5": "3 साल पहले पूरा हुआ: 5 में से भाग 4",
    "Finished 4 years ago: part 5 of 5": "4 साल पहले पूरा हुआ: 5 में से भाग 5",
    "It is claimed in five equal parts from the year the home is finished": "यह घर पूरा होने वाले साल से पाँच बराबर हिस्सों में घटता है",
    "Total interest paid before it was finished": "पूरा होने से पहले भरा कुल ब्याज", "All of it, from your lender’s certificates": "पूरा, आपके ऋणदाता के प्रमाणपत्रों से",
    "House property loss brought forward": "आगे लाया गया मकान की संपत्ति का घाटा",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "पिछले कर वर्षों से, 8 साल पीछे तक; पहले इस साल के किराये से घटता है",
    "Your tenant": "आपका किरायेदार", "Who pays you rent": "आपको किराया कौन देता है", "An individual or HUF": "कोई व्यक्ति या HUF",
    "A company, firm or audited business": "कोई कंपनी, फ़र्म या ऑडिट वाला कारोबार", "Decides the TDS rate, if any": "इसी से TDS की दर तय होती है, अगर लगे",
    "Your other income, to work out the tax": "कर निकालने के लिए आपकी दूसरी आय", "Other income a year": "साल की दूसरी आय",
    "Old-regime deductions": "पुरानी व्यवस्था की कटौतियाँ",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS और बाक़ी, सिर्फ़ पुरानी व्यवस्था के लिए",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS और बाक़ी (अब धारा 123 से 154), सिर्फ़ पुरानी व्यवस्था के लिए",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "हर महीने मिलने वाला किराया डालें।",
    "Your share should be more than 0% and at most 100%.": "आपका हिस्सा 0% से ज़्यादा और ज़्यादा से ज़्यादा 100% होना चाहिए।",
    "Months let out should be between 0 and 12.": "किराये के महीने 0 से 12 के बीच होने चाहिए।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "मकान से अपनी आय देखने के लिए मिलने वाला मासिक किराया, या आपका भरा ब्याज और संपत्ति कर डालें।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "जो किराया वसूल नहीं हुआ वह किराये के महीनों के किराये से ज़्यादा है। दोनों आँकड़े जाँचें।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नई व्यवस्था में घाटा आपकी दूसरी आय नहीं घटा सकता, इसलिए वहाँ आपका कर नहीं बदलता।",
    "Vacancy relief.": "ख़ाली रहने की राहत।", "The annual value is the higher figure.": "सालाना मूल्य बड़ा आँकड़ा है।",
    "Your tenant should cut tax.": "आपके किरायेदार को कर काटना चाहिए।",
    "Annual value": "सालाना मूल्य (annual value)", "Annual value, your share": "सालाना मूल्य, आपका हिस्सा",
    "Less property tax you paid": "घटा: आपका भरा संपत्ति कर", "Less 30% standard deduction": "घटा: 30% मानक कटौती",
    "Less home-loan interest": "घटा: गृह ऋण का ब्याज", "Less loss brought forward": "घटा: आगे लाया गया घाटा",
    "Loss from house property": "मकान की संपत्ति से घाटा", "Income or loss from house property": "मकान की संपत्ति से आय या घाटा",
    "Carried forward, old regime": "आगे ले जाया गया, पुरानी व्यवस्था",
    "Earlier loss still to carry forward": "पहले का घाटा जो अभी आगे जाना है", "New regime tax": "नई व्यवस्था का कर",
    "TDS your tenant may cut": "किरायेदार जो TDS काट सकता है",
    "Rent for the year": "साल का किराया", "Less rent you couldn’t recover": "घटा: जो किराया वसूल नहीं हुआ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "छोड़ा गया, अगर किरायेदार ने नहीं दिया और आपने नियमों में बताए क़दम उठाए",
    "Rent it could fetch": "यह कितना किराया ला सकता है",
    "Empty part of the year and the rent is lower, so the rent received": "साल के कुछ हिस्से ख़ाली रहा और किराया कम है, इसलिए मिला किराया",
    "The higher of the rent it could fetch and the rent received": "जितना किराया ला सकता है और जो मिला, उनमें से ज़्यादा",
    "Your share": "आपका हिस्सा", "Less property tax paid": "घटा: भरा संपत्ति कर",
    "Tax you paid to the local body in the year": "साल में स्थानीय निकाय को आपका भरा कर",
    "Tax you paid to the local body in the year, your share": "साल में स्थानीय निकाय को आपका भरा कर, आपका हिस्सा",
    "Net annual value": "शुद्ध सालाना मूल्य", "Less 30%": "घटा: 30%", "A flat allowance for repairs; no bills needed": "मरम्मत की सीधी छूट; कोई बिल नहीं चाहिए",
    "Less interest": "घटा: ब्याज", "In full for a let-out home": "किराये के घर पर पूरा", "In full for a let-out home, your share": "किराये के घर पर पूरा, आपका हिस्सा",
    "Less pre-construction interest": "घटा: निर्माण से पहले का ब्याज",
    "Set off against house property income only": "सिर्फ़ मकान की संपत्ति की आय से घटता है", "A minus sign is a loss": "माइनस का मतलब घाटा",
    "Set off this year, old regime": "इस साल घटा, पुरानी व्यवस्था", "Up to ₹2 lakh against other income (section 109)": "दूसरी आय से ₹2 लाख तक (धारा 109)",
    "Carried forward": "आगे ले जाया गया", "Up to 8 years, against house property income (section 110)": "8 साल तक, मकान की संपत्ति की आय से (धारा 110)",
    "Old regime tax without the house": "मकान के बिना पुरानी व्यवस्था का कर", "New regime tax without the house": "मकान के बिना नई व्यवस्था का कर",
    "A loss can’t reduce other income": "घाटा दूसरी आय नहीं घटा सकता",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "आपकी दुकान या दफ़्तर का किराया भी मकान की संपत्ति की आय है, जब तक आप वहाँ ख़ुद कारोबार न चलाएँ।",
    "To use the old regime a salaried person must file by the due date.":
        "पुरानी व्यवस्था लेने के लिए वेतनभोगी को अंतिम तारीख़ तक रिटर्न भरना होगा।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "हर सह-मालिक अपना हिस्सा दिखाता है, अगर डीड में हिस्से लिखे हों और हर एक ने अपने पैसे से भरा हो।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS पहले से भरा कर है: यह आपके कर में क्रेडिट होता है और Form 26AS और आपके AIS में दिखता है। यह पूरे किराये पर कटता है, इसलिए सह-मालिकों में बँटता है।",
    "Old regime": "पुरानी व्यवस्था", "New regime": "नई व्यवस्था", "House saves": "मकान से बचत", "House adds": "मकान से बढ़ा",
    "Loss set off": "घटाया गया घाटा", "Loss used": "काम आया घाटा",
    "Item": "मद", "Amount": "रकम", "Property tax": "संपत्ति कर", "30% deduction": "30% कटौती", "Annual value (your share)": "सालाना मूल्य (आपका हिस्सा)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "इस मकान से आपकी आय: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "इस मकान से आपका घाटा: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "इस मकान पर कुछ कर योग्य नहीं: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "यह कितना कर जोड़ता है, यह देखने के लिए अपना वेतन या दूसरी आय डालें। 30% की कटौती और ब्याज के बाद मकान से $1 है।"),
    (r"^a loss of " + A + r"$", "$1 का घाटा"),
    (r"^income of " + A + r"$", "$1 की आय"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "पुरानी व्यवस्था में यह आपका कर $1 घटाता है, क्योंकि घाटे का ₹2 लाख तक आपकी दूसरी आय से घटता है।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "पुरानी व्यवस्था में यह आपका कर नहीं घटाता, जो घाटे के साथ या बिना $1 है।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "यह पुरानी व्यवस्था में आपके कर में $1 और नई में $2 जोड़ता है।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 व्यवस्था में आप कुल $1 भरते हैं$3।"),
    (r"^, " + A + r" less than in the other$", ", दूसरी से $1 कम"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 का घाटा।</b> पुरानी व्यवस्था: इस साल $2 आपकी दूसरी आय से घटता है$3। नई व्यवस्था: इसका कुछ भी आपकी दूसरी आय नहीं घटा सकता, और अधिनियम इसे ख़त्म मानता है, "
     "इसलिए कुछ भी आगे न मानकर चलें।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " और $1 8 साल आगे जाता है, सिर्फ़ मकान की संपत्ति की आय से घटने के लिए"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " और $1 8 साल आगे जाता है, सिर्फ़ मकान की संपत्ति की आय से घटने के लिए"),
    (r"^A loss of " + A + r"\.$", "$1 का घाटा।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ख़ाली रहने की राहत।</b> घर $1 महीने ख़ाली रहा और किराया उससे कम रहा जितना मिल सकता था, इसलिए सालाना मूल्य आपको मिला $2 है, न कि $3 जो यह कमा सकता था।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>सालाना मूल्य बड़ा आँकड़ा है।</b> घर $1 ला सकता था, आपको मिले $2 से ज़्यादा, और ख़ाली रहने की राहत तभी मिलती है जब घर साल के कुछ हिस्से ख़ाली रहा हो।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>आपके किरायेदार को कर काटना चाहिए।</b> महीने में ₹50,000 से ज़्यादा किराया: $2 पर लगभग $1, जिसका क्रेडिट आप अपने रिटर्न में लेते हैं।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "महीने में ₹50,000 से ज़्यादा किराया: $2 पर लगभग $1, जिसका क्रेडिट आप अपने रिटर्न में लेते हैं।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "घटा: निर्माण से पहले का ब्याज, 5 में से भाग $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 महीने"),
    (r"^([\d.]+%) of the annual value$", "सालाना मूल्य का $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; किराया महीने में ₹50,000 से ज़्यादा है"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% की कटौती और ब्याज के बाद इस साल किराये के मकान से मेरी आय $1 है।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "देर से रिटर्न भरने भर से मकान का घाटा रद्द नहीं होता (धारा 121 में इसका नाम नहीं है)। पर देर से भरने वाले वेतनभोगी पर नई व्यवस्था में कर लगता है, जहाँ यह पन्ना घाटे को आगे जाता नहीं मानता।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>देखें कि पहले का घाटा कहाँ से आया।</b> जिस घर में आप ख़ुद रहते हैं, उसके ऋण के ब्याज से हुआ घाटा नई व्यवस्था में नहीं घटता (धारा 202(2)(b))। आपका घाटा ऐसा हो, तो नई व्यवस्था का कर यहाँ दिखे से ज़्यादा होगा।",
    "Empty months, co-owners or unpaid rent":
        "ख़ाली महीने, सह-मालिक या न मिला किराया",
    "Also a rent below the market":
        "बाज़ार से कम किराया भी",
    "Earlier interest or loss":
        "पहले का ब्याज या घाटा",
    "Before it was finished":
        "घर पूरा होने से पहले का",
    "Matters above ₹50,000 a month":
        "महीने में ₹50,000 से ऊपर हो तो मायने रखता है",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "देखें कि पहले का घाटा कहाँ से आया। जिस घर में आप ख़ुद रहते हैं, उसके ऋण के ब्याज से हुआ घाटा नई व्यवस्था में नहीं घटता (धारा 202(2)(b))। आपका घाटा ऐसा हो, तो नई व्यवस्था का कर यहाँ दिखे से ज़्यादा होगा।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>एक और व्याख्या।</b> धारा 21(2) यह राहत तब देती है जब किराया “ऐसे ख़ाली रहने की वजह से” कम हो। आपका किराया बिना ख़ाली महीनों के भी $1 से कम रहता, इसलिए अधिकारी कह सकता है कि वजह ख़ाली रहना नहीं है, और $2 को सालाना मूल्य मान सकता है। यह पन्ना आपको मिला किराया लेता है; $3ख़ाली रहने और न मिले किराये की जाँच</a> दोनों दिखाती है।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "एक और व्याख्या। धारा 21(2) यह राहत तब देती है जब किराया “ऐसे ख़ाली रहने की वजह से” कम हो। आपका किराया बिना ख़ाली महीनों के भी $1 से कम रहता, इसलिए अधिकारी कह सकता है कि वजह ख़ाली रहना नहीं है, और $2 को सालाना मूल्य मान सकता है। यह पन्ना आपको मिला किराया लेता है; ख़ाली रहने और न मिले किराये की जाँच दोनों दिखाती है।"),
]
