"""Nepali page hi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="भाडाको आयमा कर क्याल्कुलेटर",
    title=f"भाडाको आयमा कर क्याल्कुलेटर: 30% कटौती, ब्याज, TDS, नेपालीमा, {Y} | {C.SITE_NAME}",
    desc="भाडामा दिएको घरको भाडा र खर्च हाल्नुहोस्: घरबाट आय वा घाटा, 30% कटौती, सम्पत्ति कर, ऋणको ब्याज, भाडावालको TDS र दुवै व्यवस्थामा कर।",
    blurb="भाडामा दिएको घरको कर: 30% कटौती, सम्पत्ति कर, ऋणको ब्याज, घाटा, सह-मालिक र TDS, दुवै व्यवस्थामा।",
    h1="भाडाको आयमा कर क्याल्कुलेटर",
    lede="भाडामा दिएको घरको भाडा र त्यसमा तपाईंका खर्च हाल्नुहोस्। तपाईंले घर सम्पत्तिबाट आय वा घाटा, घाटाको कति भाग अहिले काम लाग्छ, "
         "तपाईंको भाडावालले कति TDS काट्न सक्छ, र पुरानो र नयाँ व्यवस्थामा तपाईंको कर देख्नुहुनेछ।",
    small="भाडालाई घर सम्पत्तिको आय मानिएको छ। घर आवासीय हो, तपाईंले कम महिना नहालेसम्म पूरा कर वर्ष भाडामा रह्यो, घर तपाईंको हो, "
          "र 2% वा 10% TDS भाडावालको किसिममा भर पर्छ भन्ने मानिएको छ। विदेशमा तिरेको ब्याज, घरको व्यावसायिक प्रयोग र वस्तुका रूपमा भाडा समावेश छैनन्। " + SHORT,
    secs=[("यो कसरी काम गर्छ", [
        "वार्षिक मूल्य (annual value): घरले जति भाडा ल्याउन सक्छ र तपाईंले पाउने भाडामध्ये जुन बढी हुन्छ। वर्षको केही भाग घर खाली रह्यो "
        "र भाडा पाउन सकिनेभन्दा कम रह्यो भने, पाएकै भाडा।",
        "सम्पत्ति कर घटाउनुहोस्: वर्षमा तपाईंले तिरेको नगरपालिका कर घट्छ। भाडावालले तिरेको कर घट्दैन।",
        "30% घटाउनुहोस्: बाँकी भागको 30%, मर्मत र रेखदेखका लागि। कुनै बिल चाहिँदैन।",
        "ब्याज घटाउनुहोस्: घरको ऋणको पूरै ब्याज, कुनै सीमा छैन। घर पूरा हुनुअघिको ब्याज पाँच भागमा आउँछ।",
        "बाँकीमा कर: नाफा तपाईंको अन्य आयमा जोडिन्छ। घाटा पुरानो व्यवस्थामा ₹2 लाखसम्म घट्छ, नयाँमा पटक्कै घट्दैन।"]),
          ("ध्यान दिनुहोस्", [
        "30% भित्रै मर्मत, भाडा उठाउने र रेखदेखका सबै खर्च पर्छन्; मर्मत छुट्टै नघटाउनुहोस्।",
        "TDS काटिएको भए पनि पूरै भाडा देखाउनुहोस्, अनि Form 26AS बाट TDS को क्रेडिट लिनुहोस्।",
        "व्यक्ति वा HUF भाडावालले भाडा महिनाको ₹50,000 भन्दा बढी भए 2% काट्छ; कम्पनी वा फर्मले भवनका लागि 10% (धारा 393)।",
        "नयाँ व्यवस्थामा भाडाको घरको घाटाले तपाईंको तलबको कर घटाउँदैन र सधैँका लागि जान्छ। घाटा ठूलो भए दुवै व्यवस्थाको तुलना गर्नुहोस्।",
        "सह-मालिकले आ-आफ्नो भाग देखाउँछन्, यदि डिडमा भाग लेखिएका छन् र हरेकले आफ्नै पैसाले तिरेका छन् भने।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "भाडा", "Rent you get each month": "हरेक महिना पाउने भाडा", "From your tenant, before any TDS they cut": "भाडावालबाट, उसले काटेको TDS अघि",
    "Months the home was let out": "कति महिना घर भाडामा रह्यो",
    "Blank means all 12. Fewer means it stood empty for part of the year": "खाली भनेको पूरै 12। कम भनेको वर्षको केही भाग घर खाली रह्यो",
    "Rent it could fetch each month": "हरेक महिना यसले कति भाडा ल्याउन सक्छ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "तपाईंले पाउने भाडाभन्दा बढी भए मात्र, जस्तै बजारभन्दा कम भाडा। खाली: पाउने भाडा",
    "Rent you could not recover this year": "यस वर्ष उठ्न नसकेको भाडा",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "भाडावालले कहिल्यै नदिएको र तपाईंले उठाउने प्रयास गरेको भाडा। सर्तहरू अङ्ग्रेजी पेजमा छन्",
    "Your share of the home, %": "घरमा तपाईंको भाग, %",
    "Co-owners each report their own share. Blank means you own all of it": "हरेक सह-मालिकले आफ्नो भाग देखाउँछ। खाली भनेको पूरै घर तपाईंको हो",
    "What you pay": "तपाईं के तिर्नुहुन्छ", "Property tax you paid this year": "यस वर्ष तपाईंले तिरेको सम्पत्ति कर",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "यो कर वर्षमा नगरपालिकालाई तपाईंले तिरेको कर, जुनसुकै वर्षको होस्",
    "Home-loan interest for the year": "वर्षको घर ऋण ब्याज",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "पूरै घरको; तपाईंको भाग आफैँ निस्कन्छ। भाडाको घरमा कुनै सीमा छैन",
    "Interest paid before the home was finished": "घर पूरा हुनुअघि तिरेको ब्याज",
    "Home finished this year: part 1 of 5": "घर यस वर्ष पूरा भयो: 5 मध्ये भाग 1", "Finished last year: part 2 of 5": "गत वर्ष पूरा भयो: 5 मध्ये भाग 2",
    "Finished 2 years ago: part 3 of 5": "2 वर्षअघि पूरा भयो: 5 मध्ये भाग 3", "Finished 3 years ago: part 4 of 5": "3 वर्षअघि पूरा भयो: 5 मध्ये भाग 4",
    "Finished 4 years ago: part 5 of 5": "4 वर्षअघि पूरा भयो: 5 मध्ये भाग 5",
    "It is claimed in five equal parts from the year the home is finished": "यो घर पूरा भएको वर्षदेखि पाँच बराबर भागमा घट्छ",
    "Total interest paid before it was finished": "पूरा हुनुअघि तिरेको कुल ब्याज", "All of it, from your lender’s certificates": "पूरै, तपाईंको ऋणदाताका प्रमाणपत्रबाट",
    "House property loss brought forward": "अगाडि ल्याइएको घर सम्पत्तिको घाटा",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "अघिल्ला कर वर्षबाट, 8 वर्षसम्म पछाडि; पहिले यस वर्षको भाडाबाट घट्छ",
    "Your tenant": "तपाईंको भाडावाल", "Who pays you rent": "तपाईंलाई भाडा कसले दिन्छ", "An individual or HUF": "कुनै व्यक्ति वा HUF",
    "A company, firm or audited business": "कुनै कम्पनी, फर्म वा अडिट भएको व्यवसाय", "Decides the TDS rate, if any": "लागेमा, यसैले TDS को दर तय गर्छ",
    "Your other income, to work out the tax": "कर निकाल्न तपाईंको अन्य आय", "Other income a year": "वर्षको अन्य आय",
    "Old-regime deductions": "पुरानो व्यवस्थाका कटौती",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS र बाँकी, पुरानो व्यवस्थाका लागि मात्र",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS र बाँकी (अब धारा 123 देखि 154), पुरानो व्यवस्थाका लागि मात्र",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "हरेक महिना पाउने भाडा हाल्नुहोस्।",
    "Your share should be more than 0% and at most 100%.": "तपाईंको भाग 0% भन्दा बढी र बढीमा 100% हुनुपर्छ।",
    "Months let out should be between 0 and 12.": "भाडाका महिना 0 देखि 12 बीच हुनुपर्छ।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "घरबाट आफ्नो आय हेर्न पाउने मासिक भाडा, वा तपाईंले तिरेको ब्याज र सम्पत्ति कर हाल्नुहोस्।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "उठ्न नसकेको भाडा भाडाका महिनाको भाडाभन्दा बढी छ। दुवै अङ्क जाँच्नुहोस्।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "नयाँ व्यवस्थामा घाटाले तपाईंको अन्य आय घटाउन सक्दैन, त्यसैले त्यहाँ तपाईंको कर बदलिँदैन।",
    "Vacancy relief.": "खाली रहँदाको राहत।", "The annual value is the higher figure.": "वार्षिक मूल्य ठूलो अङ्क हो।",
    "Your tenant should cut tax.": "तपाईंको भाडावालले कर काट्नुपर्छ।",
    "Annual value": "वार्षिक मूल्य (annual value)", "Annual value, your share": "वार्षिक मूल्य, तपाईंको भाग",
    "Less property tax you paid": "घटाउ: तपाईंले तिरेको सम्पत्ति कर", "Less 30% standard deduction": "घटाउ: 30% मानक कटौती",
    "Less home-loan interest": "घटाउ: घर ऋणको ब्याज", "Less loss brought forward": "घटाउ: अगाडि ल्याइएको घाटा",
    "Loss from house property": "घर सम्पत्तिबाट घाटा", "Income or loss from house property": "घर सम्पत्तिबाट आय वा घाटा",
    "Carried forward, old regime": "अगाडि लगिएको, पुरानो व्यवस्था",
    "Earlier loss still to carry forward": "अझै अगाडि जानुपर्ने पहिलेको घाटा", "New regime tax": "नयाँ व्यवस्थाको कर",
    "TDS your tenant may cut": "भाडावालले काट्न सक्ने TDS",
    "Rent for the year": "वर्षको भाडा", "Less rent you couldn’t recover": "घटाउ: उठ्न नसकेको भाडा",
    "Left out if the tenant defaulted and you took the steps the rules ask": "छोडिएको, यदि भाडावालले दिएन र तपाईंले नियममा भनिएका कदम चाल्नुभयो भने",
    "Rent it could fetch": "यसले कति भाडा ल्याउन सक्छ",
    "Empty part of the year and the rent is lower, so the rent received": "वर्षको केही भाग खाली रह्यो र भाडा कम छ, त्यसैले पाएको भाडा",
    "The higher of the rent it could fetch and the rent received": "जति भाडा ल्याउन सक्छ र जति पाइयो, तीमध्ये बढी",
    "Your share": "तपाईंको भाग", "Less property tax paid": "घटाउ: तिरेको सम्पत्ति कर",
    "Tax you paid to the local body in the year": "वर्षमा स्थानीय निकायलाई तपाईंले तिरेको कर",
    "Tax you paid to the local body in the year, your share": "वर्षमा स्थानीय निकायलाई तपाईंले तिरेको कर, तपाईंको भाग",
    "Net annual value": "खुद वार्षिक मूल्य", "Less 30%": "घटाउ: 30%", "A flat allowance for repairs; no bills needed": "मर्मतको सिधा छुट; कुनै बिल चाहिँदैन",
    "Less interest": "घटाउ: ब्याज", "In full for a let-out home": "भाडाको घरमा पूरै", "In full for a let-out home, your share": "भाडाको घरमा पूरै, तपाईंको भाग",
    "Less pre-construction interest": "घटाउ: निर्माणअघिको ब्याज",
    "Set off against house property income only": "घर सम्पत्तिको आयबाट मात्र घट्छ", "A minus sign is a loss": "माइनस भनेको घाटा",
    "Set off this year, old regime": "यस वर्ष घटेको, पुरानो व्यवस्था", "Up to ₹2 lakh against other income (section 109)": "अन्य आयबाट ₹2 लाखसम्म (धारा 109)",
    "Carried forward": "अगाडि लगिएको", "Up to 8 years, against house property income (section 110)": "8 वर्षसम्म, घर सम्पत्तिको आयबाट (धारा 110)",
    "Old regime tax without the house": "घरबिना पुरानो व्यवस्थाको कर", "New regime tax without the house": "घरबिना नयाँ व्यवस्थाको कर",
    "A loss can’t reduce other income": "घाटाले अन्य आय घटाउन सक्दैन",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "तपाईंको पसल वा कार्यालयको भाडा पनि घर सम्पत्तिको आय हो, जबसम्म तपाईं आफैँ त्यहाँ व्यवसाय चलाउनुहुन्न।",
    "To use the old regime a salaried person must file by the due date.":
        "पुरानो व्यवस्था लिन जागिरेले अन्तिम मितिसम्म रिटर्न भर्नुपर्छ।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "हरेक सह-मालिकले आफ्नो भाग देखाउँछ, यदि डिडमा भाग लेखिएका छन् र हरेकले आफ्नै पैसाले तिरेका छन् भने।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS पहिल्यै तिरेको कर हो: यो तपाईंको करमा क्रेडिट हुन्छ र Form 26AS र तपाईंको AIS मा देखिन्छ। यो पूरै भाडामा काटिन्छ, त्यसैले सह-मालिकहरूमा बाँडिन्छ।",
    "Old regime": "पुरानो व्यवस्था", "New regime": "नयाँ व्यवस्था", "House saves": "घरबाट बचत", "House adds": "घरबाट बढेको",
    "Loss set off": "घटाइएको घाटा", "Loss used": "काम लागेको घाटा",
    "Item": "विवरण", "Amount": "रकम", "Property tax": "सम्पत्ति कर", "30% deduction": "30% कटौती", "Annual value (your share)": "वार्षिक मूल्य (तपाईंको भाग)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "यो घरबाट तपाईंको आय: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "यो घरबाट तपाईंको घाटा: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "यो घरमा केही करयोग्य छैन: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "यसले कति कर थप्छ हेर्न आफ्नो तलब वा अन्य आय हाल्नुहोस्। 30% को कटौती र ब्याजपछि घरबाट $1 छ।"),
    (r"^a loss of " + A + r"$", "$1 को घाटा"),
    (r"^income of " + A + r"$", "$1 को आय"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "पुरानो व्यवस्थामा यसले तपाईंको कर $1 घटाउँछ, किनकि घाटाको ₹2 लाखसम्म तपाईंको अन्य आयबाट घट्छ।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "पुरानो व्यवस्थामा यसले तपाईंको कर घटाउँदैन, जुन घाटासहित वा बिना $1 हो।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "यसले पुरानो व्यवस्थामा तपाईंको करमा $1 र नयाँमा $2 थप्छ।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 व्यवस्थामा तपाईं जम्मा $1 तिर्नुहुन्छ$3।"),
    (r"^, " + A + r" less than in the other$", ", अर्कोभन्दा $1 कम"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 को घाटा।</b> पुरानो व्यवस्था: यस वर्ष $2 तपाईंको अन्य आयबाट घट्छ$3। नयाँ व्यवस्था: यसको केही पनि तपाईंको अन्य आय घटाउन सक्दैन, र ऐनले यसलाई सकिएको मान्छ, "
     "त्यसैले केही पनि अगाडि सर्छ भनेर नमान्नुहोस्।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " र $1 घर सम्पत्तिको आयबाट मात्र घट्न 8 वर्षसम्म अगाडि सर्छ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " र $1 घर सम्पत्तिको आयबाट मात्र घट्न 8 वर्षसम्म अगाडि सर्छ"),
    (r"^A loss of " + A + r"\.$", "$1 को घाटा।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>खाली रहँदाको राहत।</b> घर $1 महिना खाली रह्यो र भाडा पाउन सकिनेभन्दा कम रह्यो, त्यसैले वार्षिक मूल्य तपाईंले पाएको $2 हो, यसले कमाउन सक्ने $3 होइन।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>वार्षिक मूल्य ठूलो अङ्क हो।</b> घरले $1 ल्याउन सक्थ्यो, तपाईंले पाएको $2 भन्दा बढी, र खाली रहँदाको राहत घर वर्षको केही भाग खाली रहेमा मात्र पाइन्छ।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>तपाईंको भाडावालले कर काट्नुपर्छ।</b> महिनामा ₹50,000 भन्दा बढी भाडा: $2 मा करिब $1, जसको क्रेडिट तपाईं आफ्नो रिटर्नमा लिनुहुन्छ।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "महिनामा ₹50,000 भन्दा बढी भाडा: $2 मा करिब $1, जसको क्रेडिट तपाईं आफ्नो रिटर्नमा लिनुहुन्छ।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "घटाउ: निर्माणअघिको ब्याज, 5 मध्ये भाग $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 महिना"),
    (r"^([\d.]+%) of the annual value$", "वार्षिक मूल्यको $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; भाडा महिनामा ₹50,000 भन्दा बढी छ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% को कटौती र ब्याजपछि यस वर्ष भाडाको घरबाट मेरो आय $1 छ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "ढिलो रिटर्न भर्दैमा घरको घाटा रद्द हुँदैन (धारा 121 मा यसको उल्लेख छैन)। तर ढिलो भर्ने जागिरेमाथि नयाँ व्यवस्थामा कर लाग्छ, जहाँ यो पृष्ठले घाटा अगाडि नसर्ने मान्छ।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>पहिलेको घाटा कहाँबाट आयो हेर्नुहोस्।</b> तपाईं आफैं बस्ने घरको ऋणको ब्याजबाट भएको घाटा नयाँ व्यवस्थामा घट्दैन (धारा 202(2)(b))। तपाईंको घाटा त्यस्तो हो भने, नयाँ व्यवस्थाको कर यहाँ देखाएभन्दा बढी हुनेछ।",
    "Empty months, co-owners or unpaid rent":
        "खाली महिना, सह-मालिक वा नपाएको भाडा",
    "Also a rent below the market":
        "बजारभन्दा कम भाडा पनि",
    "Earlier interest or loss":
        "पहिलेको ब्याज वा घाटा",
    "Before it was finished":
        "घर पूरा हुनुअघिको",
    "Matters above ₹50,000 a month":
        "महिनाको ₹50,000 भन्दा बढी भए महत्त्वपूर्ण",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "पहिलेको घाटा कहाँबाट आयो हेर्नुहोस्। तपाईं आफैं बस्ने घरको ऋणको ब्याजबाट भएको घाटा नयाँ व्यवस्थामा घट्दैन (धारा 202(2)(b))। तपाईंको घाटा त्यस्तो हो भने, नयाँ व्यवस्थाको कर यहाँ देखाएभन्दा बढी हुनेछ।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>अर्को व्याख्या।</b> भाडा “यसरी खाली रहेको कारणले” कम हुँदा धारा 21(2) ले यो राहत दिन्छ। खाली महिना नभए पनि तपाईंको भाडा $1 भन्दा कम हुन्थ्यो, त्यसैले अधिकारीले खाली रहनु कारण होइन भनेर $2 लाई वार्षिक मूल्य मान्न सक्छन्। यो पृष्ठले तपाईंले पाएको भाडा लिन्छ; $3खाली घर र नपाएको भाडाको जाँच</a> ले दुवै देखाउँछ।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "अर्को व्याख्या। भाडा “यसरी खाली रहेको कारणले” कम हुँदा धारा 21(2) ले यो राहत दिन्छ। खाली महिना नभए पनि तपाईंको भाडा $1 भन्दा कम हुन्थ्यो, त्यसैले अधिकारीले खाली रहनु कारण होइन भनेर $2 लाई वार्षिक मूल्य मान्न सक्छन्। यो पृष्ठले तपाईंले पाएको भाडा लिन्छ; खाली घर र नपाएको भाडाको जाँच ले दुवै देखाउँछ।"),
]
