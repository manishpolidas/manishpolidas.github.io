"""Maithili page mai/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="भाड़ाक आय पर कर कैलकुलेटर",
    title=f"भाड़ाक आय पर कर कैलकुलेटर: 30% कटौती, सूद, TDS, मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="भाड़ा पर देल घरक भाड़ा आ खर्च भरू: मकानसँ आय वा घाटा, 30% कटौती, संपत्ति कर, ऋणक सूद, किरायेदारक TDS आ दुनू व्यवस्थामे कर।",
    blurb="भाड़ा पर देल घरक कर: 30% कटौती, संपत्ति कर, ऋणक सूद, घाटा, सह-मालिक आ TDS, दुनू व्यवस्थामे।",
    h1="भाड़ाक आय पर कर कैलकुलेटर",
    lede="भाड़ा पर देल घरक भाड़ा आ ओहि पर अहाँक खर्च भरू। अहाँकेँ मकानक संपत्तिसँ आय वा घाटा भेटत, घाटाक कतेक भाग एखन काज अबैत अछि, अहाँक किरायेदार कतेक TDS काटि सकैत अछि, आ पुरान आ नव व्यवस्थामे अहाँक कर।",
    small="भाड़ा मकानक संपत्तिक आय मानल गेल अछि। मानि क' चलल गेल अछि जे घर आवासीय अछि, पूरा कर वर्ष भाड़ा पर रहल जा धरि अहाँ कम मास नहि भरी, घर अहाँक अछि, आ 2% वा 10% TDS किरायेदारक किस्म पर निर्भर अछि। विदेशमे भरल सूद, घरक कारोबारी उपयोग आ वस्तुक रूपमे भाड़ा शामिल नहि अछि। " + SHORT,
    secs=[("ई कोना काज करैत अछि", [
        "सालाना मूल्य (annual value): घर जतेक भाड़ा आनि सकैत अछि आ जे भाड़ा अहाँकेँ भेटैत अछि, ओहिमेसँ जे बेसी हो। सालक किछु भाग घर खाली रहल आ भाड़ा ओहिसँ कम रहल जतेक भेटि सकैत छल, तँ जे भाड़ा भेटल सैह।",
        "संपत्ति कर घटाउ: सालमे अहाँक भरल नगरपालिका कर घटैत अछि। किरायेदारक भरल कर नहि।",
        "30% घटाउ: बाँचल भागक 30%, मरम्मत आ रखरखावक लेल। कोनो बिल नहि चाही।",
        "सूद घटाउ: घरक ऋणक पूरा सूद, कोनो सीमा नहि। घर पूरा होबासँ पहिनेक सूद पाँच भागमे अबैत अछि।",
        "बाँचल पर कर: मुनाफा अहाँक आन आयमे जुड़ैत अछि। घाटा पुरान व्यवस्थामे ₹2 लाख धरि घटैत अछि, नवमे एकदम नहि।"]),
          ("ध्यान राखू", [
        "30% मे मरम्मत, भाड़ा वसूली आ रखरखावक सभटा खर्च शामिल अछि; मरम्मत अलगसँ नहि घटाउ।",
        "TDS कटल हो तैयो पूरा भाड़ा देखाउ, फेर Form 26AS सँ TDS क क्रेडिट लिअ।",
        "व्यक्ति वा HUF किरायेदार भाड़ा ₹50,000 मास सँ बेसी हो तँ 2% कटैत छथि; कंपनी वा फर्म भवन लेल 10% (धारा 393)।",
        "नव व्यवस्थामे भाड़ाक घरक घाटा अहाँक दरमाहाक कर नहि घटबैत अछि आ सदाक लेल चलि जाइत अछि। घाटा पैघ हो तँ दुनू व्यवस्थाक तुलना करू।",
        "सह-मालिक अपन-अपन भाग देखबैत छथि, जँ डीडमे भाग लिखल हो आ प्रत्येक अपन पाइसँ भरने होथि।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "भाड़ा", "Rent you get each month": "सभ मास भेटय बला भाड़ा", "From your tenant, before any TDS they cut": "किरायेदारसँ, ओकर काटल TDS सँ पहिने",
    "Months the home was let out": "कतेक मास घर भाड़ा पर रहल",
    "Blank means all 12. Fewer means it stood empty for part of the year": "खालीक अर्थ पूरा 12। कमक अर्थ सालक किछु भाग घर खाली रहल",
    "Rent it could fetch each month": "सभ मास ई कतेक भाड़ा आनि सकैत अछि",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "मात्र जँ ई अहाँकेँ भेटय बला भाड़ासँ बेसी हो, जेना बजारसँ कम भाड़ा। खाली: जे भाड़ा भेटैत अछि",
    "Rent you could not recover this year": "एहि साल जे भाड़ा वसूल नहि भ' सकल",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "जे भाड़ा किरायेदार कहियो नहि देलक आ अहाँ वसूलबाक प्रयास केलहुँ। शर्त अंग्रेजी पन्ना पर अछि",
    "Your share of the home, %": "घरमे अहाँक भाग, %",
    "Co-owners each report their own share. Blank means you own all of it": "प्रत्येक सह-मालिक अपन भाग देखबैत छथि। खालीक अर्थ पूरा घर अहाँक अछि",
    "What you pay": "अहाँ की भरैत छी", "Property tax you paid this year": "एहि साल अहाँक भरल संपत्ति कर",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "नगरपालिका केँ एहि कर वर्षमे अहाँक भरल कर, चाहे ओ कोनो सालक हो",
    "Home-loan interest for the year": "सालक गृह ऋण सूद",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "पूरा घरक; अहाँक भाग अपनहि निकलैत अछि। भाड़ाक घर पर कोनो सीमा नहि",
    "Interest paid before the home was finished": "घर पूरा होबासँ पहिने भरल सूद",
    "Home finished this year: part 1 of 5": "घर एहि साल पूरा भेल: 5 मेसँ भाग 1", "Finished last year: part 2 of 5": "पछिला साल पूरा भेल: 5 मेसँ भाग 2",
    "Finished 2 years ago: part 3 of 5": "2 साल पहिने पूरा भेल: 5 मेसँ भाग 3", "Finished 3 years ago: part 4 of 5": "3 साल पहिने पूरा भेल: 5 मेसँ भाग 4",
    "Finished 4 years ago: part 5 of 5": "4 साल पहिने पूरा भेल: 5 मेसँ भाग 5",
    "It is claimed in five equal parts from the year the home is finished": "ई घर पूरा होबय बला सालसँ पाँच बराबर भागमे घटैत अछि",
    "Total interest paid before it was finished": "पूरा होबासँ पहिने भरल कुल सूद", "All of it, from your lender’s certificates": "पूरा, अहाँक ऋणदाताक प्रमाणपत्रसँ",
    "House property loss brought forward": "आगाँ आनल मकानक संपत्तिक घाटा",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "पछिला कर वर्षसँ, 8 साल पाछाँ धरि; पहिने एहि सालक भाड़ासँ घटैत अछि",
    "Your tenant": "अहाँक किरायेदार", "Who pays you rent": "अहाँकेँ भाड़ा के दैत अछि", "An individual or HUF": "कोनो व्यक्ति वा HUF",
    "A company, firm or audited business": "कोनो कंपनी, फर्म वा ऑडिट बला कारोबार", "Decides the TDS rate, if any": "एहीसँ TDS क दर तय होइत अछि, जँ लागय",
    "Your other income, to work out the tax": "कर निकालबाक लेल अहाँक आन आय", "Other income a year": "सालक आन आय",
    "Old-regime deductions": "पुरान व्यवस्थाक कटौती",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS आ बाँकी, मात्र पुरान व्यवस्था लेल",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS आ बाँकी (आब धारा 123 सँ 154), मात्र पुरान व्यवस्था लेल",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "सभ मास भेटय बला भाड़ा भरू।",
    "Your share should be more than 0% and at most 100%.": "अहाँक भाग 0% सँ बेसी आ बेसीसँ बेसी 100% होबाक चाही।",
    "Months let out should be between 0 and 12.": "भाड़ाक मास 0 सँ 12 क बीच होबाक चाही।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "मकानसँ अपन आय देखबाक लेल भेटय बला मासिक भाड़ा, वा अहाँक भरल सूद आ संपत्ति कर भरू।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "जे भाड़ा वसूल नहि भेल से भाड़ाक मास सभक भाड़ासँ बेसी अछि। दुनू आँकड़ा जाँचू।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नव व्यवस्थामे घाटा अहाँक आन आय नहि घटा सकैत अछि, तेँ ओतय अहाँक कर नहि बदलैत अछि।",
    "Vacancy relief.": "खाली रहबाक राहत।", "The annual value is the higher figure.": "सालाना मूल्य पैघ आँकड़ा अछि।",
    "Your tenant should cut tax.": "अहाँक किरायेदार केँ कर काटबाक चाही।",
    "Annual value": "सालाना मूल्य (annual value)", "Annual value, your share": "सालाना मूल्य, अहाँक भाग",
    "Less property tax you paid": "घटाउ: अहाँक भरल संपत्ति कर", "Less 30% standard deduction": "घटाउ: 30% मानक कटौती",
    "Less home-loan interest": "घटाउ: गृह ऋणक सूद", "Less loss brought forward": "घटाउ: आगाँ आनल घाटा",
    "Loss from house property": "मकानक संपत्तिसँ घाटा", "Income or loss from house property": "मकानक संपत्तिसँ आय वा घाटा",
    "Carried forward, old regime": "आगाँ ल' जाओल, पुरान व्यवस्था",
    "Earlier loss still to carry forward": "पहिनेक घाटा जे एखन आगाँ जेबाक अछि", "New regime tax": "नव व्यवस्थाक कर",
    "TDS your tenant may cut": "किरायेदार जे TDS काटि सकैत अछि",
    "Rent for the year": "सालक भाड़ा", "Less rent you couldn’t recover": "घटाउ: जे भाड़ा वसूल नहि भेल",
    "Left out if the tenant defaulted and you took the steps the rules ask": "छोड़ल गेल, जँ किरायेदार नहि देलक आ अहाँ नियममे बताओल डेग उठेलहुँ",
    "Rent it could fetch": "ई कतेक भाड़ा आनि सकैत अछि",
    "Empty part of the year and the rent is lower, so the rent received": "सालक किछु भाग खाली रहल आ भाड़ा कम अछि, तेँ भेटल भाड़ा",
    "The higher of the rent it could fetch and the rent received": "जतेक भाड़ा आनि सकैत अछि आ जे भेटल, ओहिमेसँ बेसी",
    "Your share": "अहाँक भाग", "Less property tax paid": "घटाउ: भरल संपत्ति कर",
    "Tax you paid to the local body in the year": "सालमे स्थानीय निकाय केँ अहाँक भरल कर",
    "Tax you paid to the local body in the year, your share": "सालमे स्थानीय निकाय केँ अहाँक भरल कर, अहाँक भाग",
    "Net annual value": "शुद्ध सालाना मूल्य", "Less 30%": "घटाउ: 30%", "A flat allowance for repairs; no bills needed": "मरम्मतक सोझ छूट; कोनो बिल नहि चाही",
    "Less interest": "घटाउ: सूद", "In full for a let-out home": "भाड़ाक घर पर पूरा", "In full for a let-out home, your share": "भाड़ाक घर पर पूरा, अहाँक भाग",
    "Less pre-construction interest": "घटाउ: निर्माणसँ पहिनेक सूद",
    "Set off against house property income only": "मात्र मकानक संपत्तिक आयसँ घटैत अछि", "A minus sign is a loss": "माइनसक अर्थ घाटा",
    "Set off this year, old regime": "एहि साल घटल, पुरान व्यवस्था", "Up to ₹2 lakh against other income (section 109)": "आन आयसँ ₹2 लाख धरि (धारा 109)",
    "Carried forward": "आगाँ ल' जाओल", "Up to 8 years, against house property income (section 110)": "8 साल धरि, मकानक संपत्तिक आयसँ (धारा 110)",
    "Old regime tax without the house": "मकानक बिना पुरान व्यवस्थाक कर", "New regime tax without the house": "मकानक बिना नव व्यवस्थाक कर",
    "A loss can’t reduce other income": "घाटा आन आय नहि घटा सकैत अछि",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "अहाँक दोकान वा दफ्तरक भाड़ा सेहो मकानक संपत्तिक आय अछि, जा धरि अहाँ ओतय स्वयं कारोबार नहि चलाबी।",
    "To use the old regime a salaried person must file by the due date.":
        "पुरान व्यवस्था लेबाक लेल दरमाहा बला केँ अंतिम तारीख धरि रिटर्न भरय पड़त।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "प्रत्येक सह-मालिक अपन भाग देखबैत छथि, जँ डीडमे भाग लिखल हो आ प्रत्येक अपन पाइसँ भरने होथि।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS पहिनहिसँ भरल कर अछि: ई अहाँक करमे क्रेडिट होइत अछि आ Form 26AS आ अहाँक AIS मे देखाइत अछि। ई पूरा भाड़ा पर कटैत अछि, तेँ सह-मालिक सभमे बँटैत अछि।",
    "Old regime": "पुरान व्यवस्था", "New regime": "नव व्यवस्था", "House saves": "मकानसँ बचत", "House adds": "मकानसँ बढ़ल",
    "Loss set off": "घटाओल घाटा", "Loss used": "काज आयल घाटा",
    "Item": "मद", "Amount": "रकम", "Property tax": "संपत्ति कर", "30% deduction": "30% कटौती", "Annual value (your share)": "सालाना मूल्य (अहाँक भाग)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "एहि मकानसँ अहाँक आय: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "एहि मकानसँ अहाँक घाटा: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "एहि मकान पर किछु करयोग्य नहि: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ई कतेक कर जोड़ैत अछि, से देखबाक लेल अपन दरमाहा वा आन आय भरू। 30% क कटौती आ सूदक बाद मकानसँ $1 अछि।"),
    (r"^a loss of " + A + r"$", "$1 क घाटा"),
    (r"^income of " + A + r"$", "$1 क आय"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "पुरान व्यवस्थामे ई अहाँक कर $1 घटबैत अछि, किएक तँ घाटाक ₹2 लाख धरि अहाँक आन आयसँ घटैत अछि।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "पुरान व्यवस्थामे ई अहाँक कर नहि घटबैत अछि, जे घाटाक संग वा बिना $1 अछि।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ई पुरान व्यवस्थामे अहाँक करमे $1 आ नवमे $2 जोड़ैत अछि।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 व्यवस्थामे अहाँ कुल $1 भरैत छी$3।"),
    (r"^, " + A + r" less than in the other$", ", दोसरसँ $1 कम"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 क घाटा।</b> पुरान व्यवस्था: एहि साल $2 अहाँक आन आयसँ घटैत अछि$3। नव व्यवस्था: एकर किछुओ अहाँक आन आय नहि घटा सकैत अछि, आ अधिनियम एकरा समाप्त मानैत अछि, तेँ किछुओ आगाँ नहि मानि क' चलू।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " आ $1 8 साल आगाँ जाइत अछि, मात्र मकानक संपत्तिक आयसँ घटबाक लेल"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " आ $1 8 साल आगाँ जाइत अछि, मात्र मकानक संपत्तिक आयसँ घटबाक लेल"),
    (r"^A loss of " + A + r"\.$", "$1 क घाटा।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>खाली रहबाक राहत।</b> घर $1 मास खाली रहल आ भाड़ा ओहिसँ कम रहल जतेक भेटि सकैत छल, तेँ सालाना मूल्य अहाँकेँ भेटल $2 अछि, ने कि $3 जे ई कमा सकैत छल।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>सालाना मूल्य पैघ आँकड़ा अछि।</b> घर $1 आनि सकैत छल, अहाँकेँ भेटल $2 सँ बेसी, आ खाली रहबाक राहत तखने भेटैत अछि जखन घर सालक किछु भाग खाली रहल हो।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>अहाँक किरायेदार केँ कर काटबाक चाही।</b> मासमे ₹50,000 सँ बेसी भाड़ा: $2 पर लगभग $1, जकर क्रेडिट अहाँ अपन रिटर्नमे लैत छी।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "मासमे ₹50,000 सँ बेसी भाड़ा: $2 पर लगभग $1, जकर क्रेडिट अहाँ अपन रिटर्नमे लैत छी।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "घटाउ: निर्माणसँ पहिनेक सूद, 5 मेसँ भाग $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 मास"),
    (r"^([\d.]+%) of the annual value$", "सालाना मूल्यक $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; भाड़ा मासमे ₹50,000 सँ बेसी अछि"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% क कटौती आ सूदक बाद एहि साल भाड़ाक मकानसँ हमर आय $1 अछि।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "मात्र देरीसँ रिटर्न भरलासँ मकानक घाटा रद्द नहि होइत अछि (धारा 121 मे एकर उल्लेख नहि अछि)। मुदा देरीसँ भरय बला दरमाहा बला पर नव व्यवस्थामे कर लगैत अछि, जतय ई पन्ना घाटाकेँ आगाँ जाइत नहि मानैत अछि।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>देखू जे पहिलुका घाटा कतयसँ आयल।</b> जाहि घरमे अहाँ स्वयं रहैत छी, ओकर ऋणक सूदसँ भेल घाटा नव व्यवस्थामे नहि घटैत अछि (धारा 202(2)(b))। अहाँक घाटा एहन हो, तँ नव व्यवस्थाक कर एतय देखाओलसँ बेसी होयत।",
    "Empty months, co-owners or unpaid rent":
        "खाली मास, सह-मालिक वा नहि भेटल भाड़ा",
    "Also a rent below the market":
        "बजारसँ कम भाड़ा सेहो",
    "Earlier interest or loss":
        "पहिलुका सूद वा घाटा",
    "Before it was finished":
        "घर पूरा होबासँ पहिलुका",
    "Matters above ₹50,000 a month":
        "मासमे ₹50,000 सँ ऊपर हो तँ महत्वपूर्ण",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "देखू जे पहिलुका घाटा कतयसँ आयल। जाहि घरमे अहाँ स्वयं रहैत छी, ओकर ऋणक सूदसँ भेल घाटा नव व्यवस्थामे नहि घटैत अछि (धारा 202(2)(b))। अहाँक घाटा एहन हो, तँ नव व्यवस्थाक कर एतय देखाओलसँ बेसी होयत।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>एकटा आर व्याख्या।</b> धारा 21(2) ई राहत तखन दैत अछि जखन भाड़ा “एहि तरहेँ खाली रहबाक कारण” कम हो। खाली मासक बिना सेहो अहाँक भाड़ा $1 सँ कम रहैत, तेँ अधिकारी कहि सकैत छथि जे खाली रहब कारण नहि अछि, आ $2 केँ सालाना मूल्य मानि सकैत छथि। ई पन्ना अहाँकेँ भेटल भाड़ा लैत अछि; $3खाली घर आ नहि भेटल भाड़ाक जाँच</a> दुनू देखबैत अछि।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "एकटा आर व्याख्या। धारा 21(2) ई राहत तखन दैत अछि जखन भाड़ा “एहि तरहेँ खाली रहबाक कारण” कम हो। खाली मासक बिना सेहो अहाँक भाड़ा $1 सँ कम रहैत, तेँ अधिकारी कहि सकैत छथि जे खाली रहब कारण नहि अछि, आ $2 केँ सालाना मूल्य मानि सकैत छथि। ई पन्ना अहाँकेँ भेटल भाड़ा लैत अछि; खाली घर आ नहि भेटल भाड़ाक जाँच दुनू देखबैत अछि।"),
]
