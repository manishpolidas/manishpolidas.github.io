"""Maithili page mai/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "पुरान व्यवस्थामे "

PAGE = dict(
    name="गृह ऋण (home loan) कर कैलकुलेटर",
    title=f"गृह ऋण कर कैलकुलेटर: सूद, मूलधन, 80EE, 80EEA, मैथिलीमे, {Y} | {C.SITE_NAME}",
    desc="ऋणदाताक प्रमाणपत्रसँ सूद आ मूलधन भरू: गृह ऋणसँ दुनू व्यवस्थामे कतेक कर बचैत अछि, अपन वा भाड़ाक घर पर, असगर वा सह-मालिकक संग।",
    blurb="गृह ऋणसँ दुनू व्यवस्थामे कतेक कर बचैत अछि: सूद, मूलधन, भाड़ाक घर, संयुक्त ऋण।",
    h1="गृह ऋण (home loan) कर कैलकुलेटर",
    lede="अपन ऋणदाताक प्रमाणपत्रसँ एहि सालक सूद आ मूलधन भरू, आ देखू जे अहाँक गृह ऋण प्रत्येक व्यवस्थामे कतेक कर बचबैत अछि, अपन रहबाक घरक लेल वा भाड़ा पर देल घरक लेल, असगर वा कोनो सह-मालिकक संग।",
    small="मानि क' चलल गेल अछि जे एक घर आ एक ऋण अछि, अहाँ 60 सँ कम उमेरक निवासी छी जा धरि अहाँ उमेर नहि भरी, आ मकानसँ कोनो आन आय नहि अछि। " + SHORT,
    secs=[("ई कोना काज करैत अछि", [
        "अपन रहबाक घर: पुरान व्यवस्थामे सालमे ₹2 लाख धरिक सूद अहाँक आयसँ मकानक संपत्तिक घाटाक रूपमे घटैत अछि। ऋण मरम्मतक लेल हो, वा घर ऋण बला सालक अंतसँ पाँच सालक बाद पूरा भेल हो, तँ सीमा ₹30,000 अछि। नव व्यवस्थामे किछु नहि भेटैत अछि।",
        "भाड़ा पर देल घर: भाड़ा घटाउ संपत्ति कर, घटाउ 30%, घटाउ पूरा सूद। दुनू व्यवस्थामे सूद भाड़ासँ पूरा घटैत अछि। घाटा बाँचय तँ पुरान व्यवस्था ओकर ₹2 लाख धरि दरमाहासँ घटबैत अछि आ बाँकी 8 साल आगाँ ल' जाइत अछि; नव व्यवस्था ओकरा नहि गनैत अछि।",
        "मूलधन आ स्टांप शुल्क: पुरान व्यवस्थामे 80C मे, अहाँक EPF, PPF आ बीमाक संग ओही ₹1.5 लाखक भीतर। ई कैलकुलेटर मूलधन घर पूरा होबाक सालसँ गनैत अछि।",
        "कब्जासँ पहिनेक सूद: घर पूरा होबय बला सालसँ पाँच बराबर भागमे घटैत अछि। अपन रहबाक घरक लेल ई ओही ₹2 लाखक सीमामे अछि।",
        "संयुक्त ऋण: प्रत्येक सह-मालिक जे सह-उधारकर्ता सेहो छथि, सूद आ मूलधनक अपन भाग माँगैत छथि, अपन ₹2 लाख आ ₹1.5 लाखक सीमाक संग।"]),
          ("कानून आब कतय अछि", [
        "सूद: 1961 क अधिनियमक धारा 24(b) आब आयकर अधिनियम, 2025 क धारा 22 अछि। घाटाक समायोजन आ आगाँ ल' जायब: धारा 109 आ 110।",
        "नव व्यवस्था: धारा 202 (पुरान 115BAC) अपन रहबाक घरक सूद आ मकानक संपत्तिक घाटा नहि गनैत अछि।",
        "मूलधन आ स्टांप शुल्क: 80C आब धारा 123 अछि। 80EE आ 80EEA आब धारा 130 आ 131 अछि, पहिनुक तारीख आ सीमाक संग।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", किएक तँ ऋण मरम्मतक लेल अछि वा घर ऋण बला सालक पाँच सालसँ बेसी बाद पूरा भेल",
    ", after 80EE or 80EEA": ", 80EE वा 80EEA क बाद", ", inside the same cap": ", ओही सीमाक भीतर",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "अहाँक गृह ऋण", "The home": "घर",
    "I live in it, or it’s empty": "हम एहिमे रहैत छी, वा ई खाली अछि", "It’s let out": "ई भाड़ा पर देल अछि",
    "Interest this year": "एहि सालक सूद",
    "From your lender’s certificate, for the whole loan": "ऋणदाताक प्रमाणपत्रसँ, पूरा ऋणक",
    "Principal repaid this year": "एहि साल चुकाओल मूलधन",
    "Your share of the loan and home, %": "ऋण आ घरमे अहाँक भाग, %",
    "For a joint loan with a co-owner; blank for 100%": "सह-मालिकक संग संयुक्त ऋण लेल; 100% लेल खाली छोड़ू",
    "Rent you receive a year": "सालमे भेटय बला भाड़ा", "Your whole home’s rent": "पूरा घरक भाड़ा",
    "Property tax you pay a year": "सालमे भरल संपत्ति कर",
    "The loan was to": "ऋण कथी लेल लेलहुँ", "Buy or build": "कीनबा वा बनेबाक लेल", "Repair or renovate": "मरम्मत वा नवीकरणक लेल",
    "Bought under construction, first-home deductions, stamp duty": "निर्माणाधीन खरीद, पहिल घरक कटौती, स्टांप शुल्क",
    "When you got possession": "कब्जा कहिया भेटल", "Or when building was completed": "वा निर्माण कहिया पूरा भेल",
    "Before April 2022, or none": "अप्रैल 2022 सँ पहिने, वा कोनो नहि", "2026-27, this year": "2026-27, ई साल",
    "Not finished yet": "एखन पूरा नहि भेल",
    "Interest paid before that year, in total": "ओहि सालसँ पहिने भरल सूद, कुल",
    "Before possession; it comes off in five parts": "कब्जासँ पहिनेक; ई पाँच भागमे घटैत अछि",
    "Finished more than five years after the year you borrowed": "ऋण बला सालक पाँच सालसँ बेसी बाद पूरा भेल",
    "The limit for a home you live in drops to ₹30,000": "अपन रहबाक घरक सीमा घटि क' ₹30,000 भ' जाइत अछि",
    "Extra deduction for a first home": "पहिल घरक लेल अतिरिक्त कटौती",
    "Only if the loan and home meet its conditions": "मात्र तखन जखन ऋण आ घर एकर शर्त पूरा करय",
    "No, or not sure": "नहि, वा पक्का नहि",
    "80EE: loan sanctioned in 2016-17": "80EE: ऋण 2016-17 मे मंजूर भेल",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ऋण अप्रैल 2019 सँ मार्च 2022 क बीच मंजूर भेल",
    "Stamp duty and registration paid this year": "एहि साल भरल स्टांप शुल्क आ रजिस्ट्रेशन",
    "For 80C, in the year you bought": "80C लेल, खरीद बला सालमे",
    "Tax-free HRA you claim": "अहाँक माँगल कर-मुक्त HRA",
    "Old regime only; work it out with the HRA calculator": "मात्र पुरान व्यवस्था; HRA कैलकुलेटरसँ निकालू",
    "Interest and the like": "सूद आदि", "Your other old-regime deductions": "पुरान व्यवस्थाक अहाँक आन कटौती",
    "Your own EPF a year": "सालमे अहाँक अपन EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ई मूलधनक संग 80C क ₹1.5 लाखक सीमा साझा करैत अछि",
    "Other 80C: PPF, ELSS, insurance, school fees": "आन 80C: PPF, ELSS, बीमा, स्कूल फीस",
    "Other deductions: 80D, NPS and the like": "आन कटौती: 80D, NPS आदि",
    "Prepay the loan or not?": "ऋण पहिने चुकाबी वा नहि?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "अहाँक भाग 0% सँ बेसी आ बेसीसँ बेसी 100% होबाक चाही।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "अपन ऋणदाताक प्रमाणपत्रसँ एहि साल भरल सूद आ मूलधन भरू।",
    "The property tax is more than the rent. Check the two figures.": "संपत्ति कर भाड़ासँ बेसी अछि। दुनू आँकड़ा जाँचू।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "घर पूरा होबा धरि घटेबाक लेल किछु नहि: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "घर पूरा होबा धरि घटेबाक लेल किछु नहि: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "कब्जासँ पहिने भरल सूद घर पूरा होबय बला सालसँ पाँच बराबर भागमे घटैत अछि, आ ई कैलकुलेटर 80C लेल मूलधन सेहो तखनहिसँ गनैत अछि।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "एहिसँ कतेक कर बचैत अछि आ कोन व्यवस्था सस्त अछि, ई देखबाक लेल अपन दरमाहा वा आन आय भरू।",
    "Keep every interest certificate.": "सूदक प्रत्येक प्रमाणपत्र सम्हारि क' राखू।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "घर पूरा होबय बला सालसँ पहिनेक 31 मार्च धरि भरल सूद जोड़ू; ओहि सालसँ पाँच साल धरि सभ साल एकर पाँचम भाग घटैत अछि।",
    "The new regime can’t use the loss.": "नव व्यवस्था घाटाक उपयोग नहि क' सकैत अछि।",
    "The new regime is still cheaper.": "नव व्यवस्था तैयो सस्त अछि।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "अहाँ HRA सेहो माँगैत छी: ई तखने चलैत अछि जखन अहाँ भाड़ाक घरमे रहैत होइ, जेना एहि लेल जे अहाँक अपन घर दोसर शहरमे अछि वा एखन बनि रहल अछि।",
    "Your share of the interest": "सूदमे अहाँक भाग", "Rent after property tax": "संपत्ति करक बाद भाड़ा",
    "Less 30% for repairs": "घटाउ: मरम्मतक लेल 30%", "Interest deducted, old regime": "घटाओल सूद, पुरान व्यवस्था",
    "Interest above the limit": "सीमासँ ऊपरक सूद", "Principal and stamp duty in 80C": "80C मे मूलधन आ स्टांप शुल्क",
    "Income or loss from the house": "मकानसँ आय वा घाटा", "Loss carried forward, old regime": "आगाँ ल' जाओल घाटा, पुरान व्यवस्था",
    "Loss lost in the new regime": "नव व्यवस्थामे बेकार गेल घाटा", "Old regime tax": "पुरान व्यवस्थाक कर",
    "Your co-owner’s share: interest": "सह-मालिकक भाग: सूद", "Your co-owner’s share: principal": "सह-मालिकक भाग: मूलधन",
    "Your share": "अहाँक भाग", "Rent less property tax": "भाड़ा घटाउ संपत्ति कर",
    "Less 30% standard deduction": "घटाउ: 30% मानक कटौती", "Whatever you spend on repairs": "मरम्मत पर अहाँ जे किछु खर्च करी",
    "Less interest": "घटाउ: सूद", "In full, in both regimes": "पूरा, दुनू व्यवस्थामे", "Interest": "सूद",
    "Pre-construction interest": "निर्माणसँ पहिनेक सूद", "Income from the house": "मकानसँ आय",
    "Loss from the house, old regime": "मकानसँ घाटा, पुरान व्यवस्था", "Negative is a loss": "माइनसक अर्थ घाटा",
    "Set off against other income, old regime": "आन आयसँ समायोजित, पुरान व्यवस्था",
    "Carried forward, old regime": "आगाँ ल' जाओल, पुरान व्यवस्था",
    "Against house income for up to 8 years": "मकानक आयक सामने 8 साल धरि",
    "80C room left": "80C मे बाँचल जगह", "Principal and stamp duty used": "उपयोग भेल मूलधन आ स्टांप शुल्क",
    "Old regime tax without the loan": "ऋणक बिना पुरान व्यवस्थाक कर",
    "New regime tax without the loan": "ऋणक बिना नव व्यवस्थाक कर", "New regime tax with it": "एकर संग नव व्यवस्थाक कर",
    "Interest comes off the rent; a loss isn’t set off": "सूद भाड़ासँ घटैत अछि; घाटा समायोजित नहि होइत अछि",
    "Nothing for a home you live in": "अपन रहबाक घरक लेल किछु नहि", "Saved": "बचत",
    "Cheaper regime without the loan minus cheaper regime with it": "ऋणक बिना सस्त व्यवस्थाक कर घटाउ ऋणक संग सस्त व्यवस्थाक कर",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "पुरान व्यवस्था अपन रहबाक घरक सूद, मूलधन आ स्टांप शुल्क, आ 80EE वा 80EEA गनैत अछि; नव व्यवस्था मात्र भाड़ा पर देल घरक सूद, ओकर भाड़ाक सामने, गनैत अछि।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "पुरान व्यवस्था लेबाक लेल रिटर्न अंतिम तारीख धरि भरब जरूरी अछि, जे बेसीतर दरमाहा बला लेल 31 जुलाई अछि।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE लेल ऋण 1 अप्रैल 2016 सँ 31 मार्च 2017 क बीच मंजूर भेल हो, ₹35 लाख धरिक, ₹50 लाख धरिक घरक लेल, आ तखन अहाँ लग कोनो दोसर घर नहि हो।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA लेल ऋण 1 अप्रैल 2019 सँ 31 मार्च 2022 क बीच मंजूर भेल हो, ₹45 लाख धरिक स्टांप शुल्क मूल्य बला घरक लेल, तखन कोनो दोसर घर नहि हो, आ 80EE मे कोनो दावा नहि कयने होइ।",
    "Interest deducted": "घटाओल सूद", "Principal in 80C": "80C मे मूलधन", "80EE or 80EEA": "80EE वा 80EEA",
    "Saved by the loan": "ऋणसँ बचत", "Loss not used": "उपयोग नहि भेल घाटा", "Principal": "मूलधन",
    "Tax without the loan": "ऋणक बिना कर", "Tax with the loan": "ऋणक संग कर",
    "My home isn’t finished yet, so nothing is deductible this year.": "हमर घर एखन पूरा नहि भेल अछि, तेँ एहि साल किछु नहि घटाओल जा सकैत अछि।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "अहाँ <em>$1</em> घटा सकैत छी"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "अहाँ $1 घटा सकैत छी"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "अहाँक गृह ऋण एहि साल <em>$1</em> कर बचबैत अछि"),
    (r"^Your home loan saves " + A + r" in tax this year$", "अहाँक गृह ऋण एहि साल $1 कर बचबैत अछि"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरान व्यवस्था: $1 (ऋणक बिनासँ $2 कम)। नव व्यवस्था: $3 ($4 कम)। $5 व्यवस्था $6 सस्त अछि।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "पुरान व्यवस्था: $1 (ऋणक बिनासँ $2 कम)। नव व्यवस्था: $3 ($4 कम)। $5 व्यवस्था सस्त अछि।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरान व्यवस्था: $1 (ऋणक बिनासँ $2 कम)। नव व्यवस्था: $3, जाहिमे अपन रहबाक घर पर किछु नहि भेटैत अछि। $4 व्यवस्था $5 सस्त अछि।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "पुरान व्यवस्था: $1 (ऋणक बिनासँ $2 कम)। नव व्यवस्था: $3, जाहिमे अपन रहबाक घर पर किछु नहि भेटैत अछि। $4 व्यवस्था सस्त अछि।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 क सूद पर कोनो कटौती नहि भेटैत अछि।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "अपन रहबाक घरक लेल सालमे $1 क सीमा अछि$2$3। घर भाड़ा पर देल रहैत तँ सभटा सूद भाड़ाक सामने गनल जाइत।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 क घाटा आगाँ जाइत अछि।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "मकानक संपत्तिक घाटाक मात्र ₹2 लाख एहि साल अहाँक आन आयसँ घटैत अछि; बाँकी अगिला 8 सालमे मकानक संपत्तिक आयसँ समायोजित भ' सकैत अछि। नव व्यवस्थामे $1 क पूरा घाटा बेकार जाइत अछि।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "मकानसँ अहाँक $1 क घाटा नव व्यवस्थामे अहाँक दरमाहा वा आन आय नहि घटा सकैत अछि, आ आगाँ सेहो नहि ल' जाओल जा सकैत अछि। पुरान व्यवस्थामे ई पूरा एही साल घटैत अछि।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नव व्यवस्थामे अपन रहबाक घरसँ किछु नहि भेटैत अछि, तैयो ऋणक संगो पुरान व्यवस्थामे $1 बेसी कर लगैत अछि। सूद आ मूलधन तखने मदति करैत अछि जखन पुरान व्यवस्थाक अहाँक कटौती एहिसँ बेसी हो।"),
    (r"^Pre-construction interest, part (\d) of 5$", "निर्माणसँ पहिनेक सूद, 5 मेसँ भाग $1"),
    (r"^(80EEA?) on interest above the limit$", "सीमासँ ऊपरक सूद पर $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "सूद $2 आ मूलधन $3 क $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "अपन रहबाक घरक लेल $1 धरि सीमित, मात्र पुरान व्यवस्था"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 मेसँ भाग $2$3"),
    (r"^Up to " + _RS + r" a year$", "सालमे $1 धरि"),
    (r"^Interest above the limit, up to " + A + r"$", "सीमासँ ऊपरक सूद, $1 धरि"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 घटाउ EPF $2 आ आन 80C $3"),
    (r"^" + A + r" paid$", "$1 भरल"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "प्रत्येक सह-मालिक जे उधारकर्ता सेहो छथि आ अपन पाइसँ भरैत छथि, अपन रिटर्नमे अपन भाग माँगैत छथि, अपन $1 आ $2 क सीमाक संग।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "हमर गृह ऋण एहि साल हमर $1 कर बचबैत अछि।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; आन आय आ उमेर सेहो",
    "Joint loan, or a loan for repairs":
        "संयुक्त ऋण, वा मरम्मतिक लेल ऋण",
    "Can lower what you can claim":
        "अहाँ जतेक घटा सकैत छी, ओ एहिसँ कम भ' सकैत अछि",
})
