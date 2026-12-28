"""Nepali page hi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "पुरानो व्यवस्थामा "

PAGE = dict(
    name="घर ऋण (home loan) कर क्याल्कुलेटर",
    title=f"घर ऋण कर क्याल्कुलेटर: ब्याज, साँवा, 80EE, 80EEA, नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="ऋणदाताको प्रमाणपत्रबाट ब्याज र साँवा हाल्नुहोस्: घर ऋणले दुवै व्यवस्थामा कति कर बचाउँछ, आफ्नै वा भाडाको घरमा, एक्लै वा सह-मालिकसँग।",
    blurb="घर ऋणले दुवै व्यवस्थामा कति कर बचाउँछ: ब्याज, साँवा, भाडाको घर, संयुक्त ऋण।",
    h1="घर ऋण (home loan) कर क्याल्कुलेटर",
    lede="आफ्नो ऋणदाताको प्रमाणपत्रबाट यस वर्षको ब्याज र साँवा हाल्नुहोस्, र हेर्नुहोस् कि तपाईंको घर ऋणले हरेक व्यवस्थामा कति कर बचाउँछ, "
         "आफू बस्ने घरका लागि वा भाडामा दिएको घरका लागि, एक्लै वा कुनै सह-मालिकसँग।",
    small="एउटा घर र एउटा ऋण छ, तपाईंले उमेर नहालुन्जेल तपाईं 60 भन्दा कम उमेरका बासिन्दा हुनुहुन्छ, र घरबाट अरू कुनै आय छैन भन्ने मानिएको छ। " + SHORT,
    secs=[("यो कसरी काम गर्छ", [
        "आफू बस्ने घर: पुरानो व्यवस्थामा वर्षमा ₹2 लाखसम्मको ब्याज तपाईंको आयबाट घर सम्पत्तिको घाटाका रूपमा घट्छ। ऋण मर्मतका लागि हो, "
        "वा घर ऋण लिएको वर्षको अन्त्यदेखि पाँच वर्षपछि पूरा भयो भने, सीमा ₹30,000 हो। नयाँ व्यवस्थामा केही पाइँदैन।",
        "भाडामा दिएको घर: भाडा घटाउ सम्पत्ति कर, घटाउ 30%, घटाउ पूरै ब्याज। दुवै व्यवस्थामा ब्याज भाडाबाट पूरै घट्छ। घाटा बाँकी रहे पुरानो "
        "व्यवस्थाले त्यसको ₹2 लाखसम्म तलबबाट घटाउँछ र बाँकी 8 वर्षसम्म अगाडि लैजान्छ; नयाँ व्यवस्थाले त्यसलाई गन्दैन।",
        "साँवा र स्टाम्प शुल्क: पुरानो व्यवस्थामा 80C मा, तपाईंको EPF, PPF र बीमासँगै त्यही ₹1.5 लाखभित्र। यो क्याल्कुलेटरले साँवा घर पूरा भएको वर्षदेखि गन्छ।",
        "कब्जाअघिको ब्याज: घर पूरा भएको वर्षदेखि पाँच बराबर भागमा घट्छ। आफू बस्ने घरका लागि यो त्यही ₹2 लाखको सीमाभित्र पर्छ।",
        "संयुक्त ऋण: सह-ऋणी पनि भएका हरेक सह-मालिकले ब्याज र साँवाको आफ्नो भाग दाबी गर्छन्, आफ्नै ₹2 लाख र ₹1.5 लाखका सीमासहित।"]),
          ("कानुन अब कहाँ छ", [
        "ब्याज: 1961 को ऐनको धारा 24(b) अब आयकर ऐन, 2025 को धारा 22 हो। घाटाको मिलान र अगाडि लैजाने: धारा 109 र 110।",
        "नयाँ व्यवस्था: धारा 202 (पुरानो 115BAC) ले आफू बस्ने घरको ब्याज र घर सम्पत्तिको घाटा गन्दैन।",
        "साँवा र स्टाम्प शुल्क: 80C अब धारा 123 हो। 80EE र 80EEA अब धारा 130 र 131 हुन्, पहिलेकै मिति र सीमासहित।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", किनकि ऋण मर्मतका लागि हो वा घर ऋण लिएको वर्षको पाँच वर्षभन्दा पछि पूरा भयो",
    ", after 80EE or 80EEA": ", 80EE वा 80EEA पछि", ", inside the same cap": ", त्यही सीमाभित्र",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "तपाईंको घर ऋण", "The home": "घर",
    "I live in it, or it’s empty": "म यसमा बस्छु, वा यो खाली छ", "It’s let out": "यो भाडामा दिएको छ",
    "Interest this year": "यस वर्षको ब्याज",
    "From your lender’s certificate, for the whole loan": "ऋणदाताको प्रमाणपत्रबाट, पूरै ऋणको",
    "Principal repaid this year": "यस वर्ष तिरेको साँवा",
    "Your share of the loan and home, %": "ऋण र घरमा तपाईंको भाग, %",
    "For a joint loan with a co-owner; blank for 100%": "सह-मालिकसँगको संयुक्त ऋणका लागि; 100% का लागि खाली छोड्नुहोस्",
    "Rent you receive a year": "वर्षमा पाउने भाडा", "Your whole home’s rent": "पूरै घरको भाडा",
    "Property tax you pay a year": "वर्षमा तिरेको सम्पत्ति कर",
    "The loan was to": "ऋण केका लागि लिनुभयो", "Buy or build": "किन्न वा बनाउन", "Repair or renovate": "मर्मत वा नवीकरणका लागि",
    "Bought under construction, first-home deductions, stamp duty": "निर्माणाधीन खरिद, पहिलो घरका कटौती, स्टाम्प शुल्क",
    "When you got possession": "कब्जा कहिले पाउनुभयो", "Or when building was completed": "वा निर्माण कहिले पूरा भयो",
    "Before April 2022, or none": "अप्रिल 2022 अघि, वा कुनै होइन", "2026-27, this year": "2026-27, यो वर्ष",
    "Not finished yet": "अझै पूरा भएको छैन",
    "Interest paid before that year, in total": "त्यो वर्षअघि तिरेको ब्याज, जम्मा",
    "Before possession; it comes off in five parts": "कब्जाअघिको; यो पाँच भागमा घट्छ",
    "Finished more than five years after the year you borrowed": "ऋण लिएको वर्षको पाँच वर्षभन्दा पछि पूरा भयो",
    "The limit for a home you live in drops to ₹30,000": "आफू बस्ने घरको सीमा घटेर ₹30,000 हुन्छ",
    "Extra deduction for a first home": "पहिलो घरका लागि थप कटौती",
    "Only if the loan and home meet its conditions": "ऋण र घरले यसका सर्त पूरा गरे मात्र",
    "No, or not sure": "होइन, वा पक्का छैन",
    "80EE: loan sanctioned in 2016-17": "80EE: ऋण 2016-17 मा स्वीकृत भयो",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ऋण अप्रिल 2019 देखि मार्च 2022 बीच स्वीकृत भयो",
    "Stamp duty and registration paid this year": "यस वर्ष तिरेको स्टाम्प शुल्क र रजिस्ट्रेसन",
    "For 80C, in the year you bought": "80C का लागि, खरिद गरेको वर्षमा",
    "Tax-free HRA you claim": "तपाईंले दाबी गरेको करमुक्त HRA",
    "Old regime only; work it out with the HRA calculator": "पुरानो व्यवस्था मात्र; HRA क्याल्कुलेटरबाट निकाल्नुहोस्",
    "Interest and the like": "ब्याज आदि", "Your other old-regime deductions": "पुरानो व्यवस्थाका तपाईंका अन्य कटौती",
    "Your own EPF a year": "वर्षमा तपाईंको आफ्नै EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "यसले साँवासँग 80C को ₹1.5 लाखको सीमा बाँड्छ",
    "Other 80C: PPF, ELSS, insurance, school fees": "अन्य 80C: PPF, ELSS, बीमा, विद्यालय शुल्क",
    "Other deductions: 80D, NPS and the like": "अन्य कटौती: 80D, NPS आदि",
    "Prepay the loan or not?": "ऋण चाँडै तिर्ने कि नतिर्ने?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "तपाईंको भाग 0% भन्दा बढी र बढीमा 100% हुनुपर्छ।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "आफ्नो ऋणदाताको प्रमाणपत्रबाट यस वर्ष तिरेको ब्याज र साँवा हाल्नुहोस्।",
    "The property tax is more than the rent. Check the two figures.": "सम्पत्ति कर भाडाभन्दा बढी छ। दुवै अङ्क जाँच्नुहोस्।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "घर पूरा नभएसम्म घटाउन केही छैन: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "घर पूरा नभएसम्म घटाउन केही छैन: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "कब्जाअघि तिरेको ब्याज घर पूरा भएको वर्षदेखि पाँच बराबर भागमा घट्छ, र यो क्याल्कुलेटरले 80C का लागि साँवा पनि त्यतिबेलादेखि मात्र गन्छ।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "यसले कति कर बचाउँछ र कुन व्यवस्था सस्तो छ हेर्न आफ्नो तलब वा अन्य आय हाल्नुहोस्।",
    "Keep every interest certificate.": "ब्याजको हरेक प्रमाणपत्र सुरक्षित राख्नुहोस्।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "घर पूरा भएको वर्षअघिको 31 मार्चसम्म तिरेको ब्याज जोड्नुहोस्; त्यो वर्षदेखि पाँच वर्षसम्म हरेक वर्ष यसको पाँचौँ भाग घट्छ।",
    "The new regime can’t use the loss.": "नयाँ व्यवस्थाले घाटा प्रयोग गर्न सक्दैन।",
    "The new regime is still cheaper.": "नयाँ व्यवस्था अझै सस्तो छ।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "तपाईं HRA पनि दाबी गर्नुहुन्छ: यो तब मात्र चल्छ जब तपाईं भाडाको घरमा बस्नुहुन्छ, जस्तै तपाईंको आफ्नै घर अर्को सहरमा छ वा अझै बन्दै छ।",
    "Your share of the interest": "ब्याजमा तपाईंको भाग", "Rent after property tax": "सम्पत्ति करपछिको भाडा",
    "Less 30% for repairs": "घटाउ: मर्मतका लागि 30%", "Interest deducted, old regime": "घटाइएको ब्याज, पुरानो व्यवस्था",
    "Interest above the limit": "सीमाभन्दा माथिको ब्याज", "Principal and stamp duty in 80C": "80C मा साँवा र स्टाम्प शुल्क",
    "Income or loss from the house": "घरबाट आय वा घाटा", "Loss carried forward, old regime": "अगाडि लगिएको घाटा, पुरानो व्यवस्था",
    "Loss lost in the new regime": "नयाँ व्यवस्थामा खेर गएको घाटा", "Old regime tax": "पुरानो व्यवस्थाको कर",
    "Your co-owner’s share: interest": "सह-मालिकको भाग: ब्याज", "Your co-owner’s share: principal": "सह-मालिकको भाग: साँवा",
    "Your share": "तपाईंको भाग", "Rent less property tax": "भाडा घटाउ सम्पत्ति कर",
    "Less 30% standard deduction": "घटाउ: 30% मानक कटौती", "Whatever you spend on repairs": "मर्मतमा तपाईंले जति खर्च गरे पनि",
    "Less interest": "घटाउ: ब्याज", "In full, in both regimes": "पूरै, दुवै व्यवस्थामा", "Interest": "ब्याज",
    "Pre-construction interest": "निर्माणअघिको ब्याज", "Income from the house": "घरबाट आय",
    "Loss from the house, old regime": "घरबाट घाटा, पुरानो व्यवस्था", "Negative is a loss": "माइनस भनेको घाटा",
    "Set off against other income, old regime": "अन्य आयबाट मिलान गरिएको, पुरानो व्यवस्था",
    "Carried forward, old regime": "अगाडि लगिएको, पुरानो व्यवस्था",
    "Against house income for up to 8 years": "घरको आयविरुद्ध 8 वर्षसम्म",
    "80C room left": "80C मा बाँकी ठाउँ", "Principal and stamp duty used": "प्रयोग भएको साँवा र स्टाम्प शुल्क",
    "Old regime tax without the loan": "ऋणबिना पुरानो व्यवस्थाको कर",
    "New regime tax without the loan": "ऋणबिना नयाँ व्यवस्थाको कर", "New regime tax with it": "यससहित नयाँ व्यवस्थाको कर",
    "Interest comes off the rent; a loss isn’t set off": "ब्याज भाडाबाट घट्छ; घाटाको मिलान हुँदैन",
    "Nothing for a home you live in": "आफू बस्ने घरका लागि केही छैन", "Saved": "बचत",
    "Cheaper regime without the loan minus cheaper regime with it": "ऋणबिना सस्तो व्यवस्थाको कर घटाउ ऋणसहित सस्तो व्यवस्थाको कर",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "पुरानो व्यवस्थाले आफू बस्ने घरको ब्याज, साँवा र स्टाम्प शुल्क, र 80EE वा 80EEA गन्छ; नयाँ व्यवस्थाले भाडामा दिएको घरको ब्याज मात्र, त्यसको भाडाविरुद्ध, गन्छ।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "पुरानो व्यवस्था लिन रिटर्न अन्तिम मितिसम्म भर्नु अनिवार्य छ, जुन धेरैजसो जागिरेका लागि 31 जुलाई हो।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE का लागि ऋण 1 अप्रिल 2016 देखि 31 मार्च 2017 बीच स्वीकृत भएको, ₹35 लाखसम्मको, ₹50 लाखसम्मको घरका लागि, र त्यतिबेला तपाईंसँग अर्को घर नभएको हुनुपर्छ।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA का लागि ऋण 1 अप्रिल 2019 देखि 31 मार्च 2022 बीच स्वीकृत भएको, ₹45 लाखसम्मको स्टाम्प शुल्क मूल्य भएको घरका लागि, त्यतिबेला अर्को घर नभएको, र 80EE मा कुनै दाबी नगरेको हुनुपर्छ।",
    "Interest deducted": "घटाइएको ब्याज", "Principal in 80C": "80C मा साँवा", "80EE or 80EEA": "80EE वा 80EEA",
    "Saved by the loan": "ऋणबाट बचत", "Loss not used": "प्रयोग नभएको घाटा", "Principal": "साँवा",
    "Tax without the loan": "ऋणबिनाको कर", "Tax with the loan": "ऋणसहितको कर",
    "My home isn’t finished yet, so nothing is deductible this year.": "मेरो घर अझै पूरा भएको छैन, त्यसैले यस वर्ष केही घटाउन मिल्दैन।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "तपाईं <em>$1</em> घटाउन सक्नुहुन्छ"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "तपाईं $1 घटाउन सक्नुहुन्छ"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "तपाईंको घर ऋणले यस वर्ष <em>$1</em> कर बचाउँछ"),
    (r"^Your home loan saves " + A + r" in tax this year$", "तपाईंको घर ऋणले यस वर्ष $1 कर बचाउँछ"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरानो व्यवस्था: $1 (ऋणबिनाभन्दा $2 कम)। नयाँ व्यवस्था: $3 ($4 कम)। $5 व्यवस्था $6 सस्तो छ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "पुरानो व्यवस्था: $1 (ऋणबिनाभन्दा $2 कम)। नयाँ व्यवस्था: $3 ($4 कम)। $5 व्यवस्था सस्तो छ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पुरानो व्यवस्था: $1 (ऋणबिनाभन्दा $2 कम)। नयाँ व्यवस्था: $3, जसमा आफू बस्ने घरमा केही पाइँदैन। $4 व्यवस्था $5 सस्तो छ।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "पुरानो व्यवस्था: $1 (ऋणबिनाभन्दा $2 कम)। नयाँ व्यवस्था: $3, जसमा आफू बस्ने घरमा केही पाइँदैन। $4 व्यवस्था सस्तो छ।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 को ब्याजमा कुनै कटौती पाइँदैन।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "आफू बस्ने घरका लागि वर्षमा $1 को सीमा छ$2$3। घर भाडामा दिएको भए सबै ब्याज भाडाविरुद्ध गनिन्थ्यो।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 को घाटा अगाडि सर्छ।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "घर सम्पत्तिको घाटाको ₹2 लाख मात्र यस वर्ष तपाईंको अन्य आयबाट घट्छ; बाँकी अर्को 8 वर्षमा घर सम्पत्तिको आयबाट मिलान हुन सक्छ। "
     "नयाँ व्यवस्थामा $1 को पूरै घाटा खेर जान्छ।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "घरबाट भएको तपाईंको $1 को घाटाले नयाँ व्यवस्थामा तपाईंको तलब वा अन्य आय घटाउन सक्दैन, र अगाडि पनि लैजान मिल्दैन। पुरानो व्यवस्थामा यो पूरै यसै वर्ष घट्छ।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नयाँ व्यवस्थामा आफू बस्ने घरबाट केही पाइँदैन, तैपनि ऋणसहित पनि पुरानो व्यवस्थामा $1 बढी कर लाग्छ। "
     "पुरानो व्यवस्थाका तपाईंका कटौती योभन्दा बढी भए मात्र ब्याज र साँवाले मद्दत गर्छन्।"),
    (r"^Pre-construction interest, part (\d) of 5$", "निर्माणअघिको ब्याज, 5 मध्ये भाग $1"),
    (r"^(80EEA?) on interest above the limit$", "सीमाभन्दा माथिको ब्याजमा $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ब्याज $2 र साँवा $3 को $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "आफू बस्ने घरका लागि $1 सम्म सीमित, पुरानो व्यवस्था मात्र"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 मध्ये भाग $2$3"),
    (r"^Up to " + _RS + r" a year$", "वर्षमा $1 सम्म"),
    (r"^Interest above the limit, up to " + A + r"$", "सीमाभन्दा माथिको ब्याज, $1 सम्म"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 घटाउ EPF $2 र अन्य 80C $3"),
    (r"^" + A + r" paid$", "$1 तिरेको"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "ऋणी पनि भएका र आफ्नै पैसाले तिर्ने हरेक सह-मालिकले आफ्नो रिटर्नमा आफ्नो भाग दाबी गर्छन्, आफ्नै $1 र $2 का सीमासहित।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "मेरो घर ऋणले यस वर्ष मेरो $1 कर बचाउँछ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; अन्य आय र उमेर पनि",
    "Joint loan, or a loan for repairs":
        "संयुक्त ऋण, वा मर्मतका लागि ऋण",
    "Can lower what you can claim":
        "तपाईंले दाबी गर्न सक्ने रकम यसले घटाउन सक्छ",
})
