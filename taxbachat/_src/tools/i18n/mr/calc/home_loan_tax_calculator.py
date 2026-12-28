"""Marathi page mr/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "जुन्या करप्रणालीत "

PAGE = dict(
    name="गृहकर्ज (home loan) कर कॅल्क्युलेटर",
    title=f"गृहकर्ज कर कॅल्क्युलेटर: व्याज, मुद्दल, 80EE, 80EEA, मराठीत, {Y} | {C.SITE_NAME}",
    desc="कर्जदात्याच्या प्रमाणपत्रातून व्याज आणि मुद्दल भरा: गृहकर्जामुळे दोन्ही करप्रणालींमध्ये किती कर वाचतो, स्वतःच्या किंवा भाड्याने दिलेल्या घरावर, एकट्याने किंवा सह-मालकासोबत.",
    blurb="गृहकर्जामुळे दोन्ही करप्रणालींमध्ये किती कर वाचतो: व्याज, मुद्दल, भाड्याने दिलेले घर, संयुक्त कर्ज.",
    h1="गृहकर्ज (home loan) कर कॅल्क्युलेटर",
    lede="तुमच्या कर्जदात्याच्या प्रमाणपत्रातून या वर्षीचे व्याज आणि मुद्दल भरा, आणि पाहा की तुमचे गृहकर्ज प्रत्येक करप्रणालीत किती कर वाचवते, "
         "तुम्ही राहत असलेल्या घरासाठी किंवा भाड्याने दिलेल्या घरासाठी, एकट्याने किंवा एखाद्या सह-मालकासोबत.",
    small="एक घर आणि एक कर्ज आहे, तुम्ही वय भरले नाही तर तुम्ही 60 पेक्षा कमी वयाचे रहिवासी आहात, आणि घरापासून इतर कोणतेही उत्पन्न नाही, असे गृहीत धरले आहे. " + SHORT,
    secs=[("हे कसे चालते", [
        "स्वतः राहत असलेले घर: जुन्या करप्रणालीत वर्षाला ₹2 लाखांपर्यंतचे व्याज तुमच्या उत्पन्नातून घरमालमत्तेचा तोटा म्हणून वजा होते. कर्ज दुरुस्तीसाठी असेल, "
        "किंवा कर्ज घेतलेल्या वर्षाच्या अखेरपासून पाच वर्षांनंतर घर पूर्ण झाले असेल, तर मर्यादा ₹30,000 आहे. नवीन करप्रणालीत काहीही मिळत नाही.",
        "भाड्याने दिलेले घर: भाडे वजा मालमत्ता कर, वजा 30%, वजा संपूर्ण व्याज. दोन्ही करप्रणालींमध्ये व्याज भाड्यातून पूर्ण वजा होते. तोटा उरला तर जुनी "
        "करप्रणाली त्यातील ₹2 लाखांपर्यंत पगारातून वजा करते आणि उरलेला 8 वर्षे पुढे नेते; नवीन करप्रणाली तो धरत नाही.",
        "मुद्दल आणि मुद्रांक शुल्क: जुन्या करप्रणालीत 80C मध्ये, तुमच्या EPF, PPF आणि विम्यासोबत त्याच ₹1.5 लाखांच्या मर्यादेत. हा कॅल्क्युलेटर मुद्दल घर पूर्ण झाल्याच्या वर्षापासून धरतो.",
        "ताब्यापूर्वीचे व्याज: घर पूर्ण झाल्याच्या वर्षापासून पाच समान भागांत वजा होते. स्वतः राहत असलेल्या घरासाठी हे त्याच ₹2 लाखांच्या मर्यादेत आहे.",
        "संयुक्त कर्ज: सह-कर्जदार असलेला प्रत्येक सह-मालक व्याज आणि मुद्दलाचा स्वतःचा वाटा मागतो, स्वतःच्या ₹2 लाख आणि ₹1.5 लाखांच्या मर्यादांसह."]),
          ("कायदा आता कुठे आहे", [
        "व्याज: 1961 च्या कायद्याचे कलम 24(b) आता आयकर कायदा, 2025 चे कलम 22 आहे. तोट्याचे समायोजन आणि पुढे नेणे: कलम 109 आणि 110.",
        "नवीन करप्रणाली: कलम 202 (जुने 115BAC) स्वतः राहत असलेल्या घराचे व्याज आणि घरमालमत्तेचा तोटा धरत नाही.",
        "मुद्दल आणि मुद्रांक शुल्क: 80C आता कलम 123 आहे. 80EE आणि 80EEA आता कलम 130 आणि 131 आहेत, आधीच्या तारखा आणि मर्यादांसह."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", कारण कर्ज दुरुस्तीसाठी आहे किंवा कर्ज घेतलेल्या वर्षानंतर पाच वर्षांपेक्षा जास्त काळाने घर पूर्ण झाले",
    ", after 80EE or 80EEA": ", 80EE किंवा 80EEA नंतर", ", inside the same cap": ", त्याच मर्यादेत",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "तुमचे गृहकर्ज", "The home": "घर",
    "I live in it, or it’s empty": "मी यात राहतो, किंवा हे रिकामे आहे", "It’s let out": "हे भाड्याने दिले आहे",
    "Interest this year": "या वर्षीचे व्याज",
    "From your lender’s certificate, for the whole loan": "कर्जदात्याच्या प्रमाणपत्रातून, संपूर्ण कर्जाचे",
    "Principal repaid this year": "या वर्षी फेडलेली मुद्दल",
    "Your share of the loan and home, %": "कर्ज आणि घरातील तुमचा वाटा, %",
    "For a joint loan with a co-owner; blank for 100%": "सह-मालकासोबत संयुक्त कर्जासाठी; 100% साठी रिकामे ठेवा",
    "Rent you receive a year": "वर्षाला मिळणारे भाडे", "Your whole home’s rent": "संपूर्ण घराचे भाडे",
    "Property tax you pay a year": "वर्षात भरलेला मालमत्ता कर",
    "The loan was to": "कर्ज कशासाठी घेतले", "Buy or build": "खरेदी करण्यासाठी किंवा बांधण्यासाठी", "Repair or renovate": "दुरुस्ती किंवा नूतनीकरणासाठी",
    "Bought under construction, first-home deductions, stamp duty": "बांधकामाधीन खरेदी, पहिल्या घराच्या वजावटी, मुद्रांक शुल्क",
    "When you got possession": "ताबा केव्हा मिळाला", "Or when building was completed": "किंवा बांधकाम केव्हा पूर्ण झाले",
    "Before April 2022, or none": "एप्रिल 2022 पूर्वी, किंवा काहीही नाही", "2026-27, this year": "2026-27, हे वर्ष",
    "Not finished yet": "अजून पूर्ण झालेले नाही",
    "Interest paid before that year, in total": "त्या वर्षापूर्वी भरलेले व्याज, एकूण",
    "Before possession; it comes off in five parts": "ताब्यापूर्वीचे; हे पाच भागांत वजा होते",
    "Finished more than five years after the year you borrowed": "कर्ज घेतलेल्या वर्षानंतर पाच वर्षांपेक्षा जास्त काळाने पूर्ण झाले",
    "The limit for a home you live in drops to ₹30,000": "स्वतः राहत असलेल्या घराची मर्यादा कमी होऊन ₹30,000 होते",
    "Extra deduction for a first home": "पहिल्या घरासाठी जादा वजावट",
    "Only if the loan and home meet its conditions": "फक्त कर्ज आणि घर याच्या अटी पूर्ण करत असतील तर",
    "No, or not sure": "नाही, किंवा खात्री नाही",
    "80EE: loan sanctioned in 2016-17": "80EE: कर्ज 2016-17 मध्ये मंजूर झाले",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: कर्ज एप्रिल 2019 ते मार्च 2022 दरम्यान मंजूर झाले",
    "Stamp duty and registration paid this year": "या वर्षी भरलेले मुद्रांक शुल्क आणि नोंदणी",
    "For 80C, in the year you bought": "80C साठी, खरेदीच्या वर्षात",
    "Tax-free HRA you claim": "तुम्ही मागितलेला करमुक्त HRA",
    "Old regime only; work it out with the HRA calculator": "फक्त जुनी करप्रणाली; HRA कॅल्क्युलेटरने काढा",
    "Interest and the like": "व्याज इत्यादी", "Your other old-regime deductions": "जुन्या करप्रणालीतील तुमच्या इतर वजावटी",
    "Your own EPF a year": "वर्षाचा तुमचा स्वतःचा EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "हा मुद्दलासोबत 80C ची ₹1.5 लाखांची मर्यादा वाटून घेतो",
    "Other 80C: PPF, ELSS, insurance, school fees": "इतर 80C: PPF, ELSS, विमा, शाळेचे शुल्क",
    "Other deductions: 80D, NPS and the like": "इतर वजावटी: 80D, NPS इत्यादी",
    "Prepay the loan or not?": "कर्ज आधी फेडावे की नाही?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "तुमचा वाटा 0% पेक्षा जास्त आणि जास्तीत जास्त 100% असला पाहिजे.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "तुमच्या कर्जदात्याच्या प्रमाणपत्रातून या वर्षी भरलेले व्याज आणि मुद्दल भरा.",
    "The property tax is more than the rent. Check the two figures.": "मालमत्ता कर भाड्यापेक्षा जास्त आहे. दोन्ही आकडे तपासा.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "घर पूर्ण होईपर्यंत वजा करण्यासारखे काही नाही: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "घर पूर्ण होईपर्यंत वजा करण्यासारखे काही नाही: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "ताब्यापूर्वी भरलेले व्याज घर पूर्ण झाल्याच्या वर्षापासून पाच समान भागांत वजा होते, आणि हा कॅल्क्युलेटर 80C साठी मुद्दलही तेव्हापासूनच धरतो.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "यामुळे किती कर वाचतो आणि कोणती करप्रणाली स्वस्त आहे, हे पाहण्यासाठी तुमचा पगार किंवा इतर उत्पन्न भरा.",
    "Keep every interest certificate.": "व्याजाचे प्रत्येक प्रमाणपत्र जपून ठेवा.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "घर पूर्ण झाल्याच्या वर्षाआधीच्या 31 मार्चपर्यंत भरलेले व्याज जोडा; त्या वर्षापासून पाच वर्षे दरवर्षी याचा पाचवा भाग वजा होतो.",
    "The new regime can’t use the loss.": "नवीन करप्रणाली तोट्याचा वापर करू शकत नाही.",
    "The new regime is still cheaper.": "तरीही नवीन करप्रणाली स्वस्त आहे.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "तुम्ही HRA देखील मागता: हे तेव्हाच चालते जेव्हा तुम्ही भाड्याच्या घरात राहता, उदा. तुमचे स्वतःचे घर दुसऱ्या शहरात आहे किंवा अजून बांधले जात आहे म्हणून.",
    "Your share of the interest": "व्याजातील तुमचा वाटा", "Rent after property tax": "मालमत्ता करानंतरचे भाडे",
    "Less 30% for repairs": "वजा: दुरुस्तीसाठी 30%", "Interest deducted, old regime": "वजा केलेले व्याज, जुनी करप्रणाली",
    "Interest above the limit": "मर्यादेपेक्षा जास्त व्याज", "Principal and stamp duty in 80C": "80C मध्ये मुद्दल आणि मुद्रांक शुल्क",
    "Income or loss from the house": "घरापासूनचे उत्पन्न किंवा तोटा", "Loss carried forward, old regime": "पुढे नेलेला तोटा, जुनी करप्रणाली",
    "Loss lost in the new regime": "नवीन करप्रणालीत वाया गेलेला तोटा", "Old regime tax": "जुन्या करप्रणालीतील कर",
    "Your co-owner’s share: interest": "सह-मालकाचा वाटा: व्याज", "Your co-owner’s share: principal": "सह-मालकाचा वाटा: मुद्दल",
    "Your share": "तुमचा वाटा", "Rent less property tax": "भाडे वजा मालमत्ता कर",
    "Less 30% standard deduction": "वजा: 30% प्रमाणित वजावट", "Whatever you spend on repairs": "दुरुस्तीवर तुम्ही कितीही खर्च केला तरी",
    "Less interest": "वजा: व्याज", "In full, in both regimes": "संपूर्ण, दोन्ही करप्रणालींमध्ये", "Interest": "व्याज",
    "Pre-construction interest": "बांधकामापूर्वीचे व्याज", "Income from the house": "घरापासूनचे उत्पन्न",
    "Loss from the house, old regime": "घरापासूनचा तोटा, जुनी करप्रणाली", "Negative is a loss": "उणे म्हणजे तोटा",
    "Set off against other income, old regime": "इतर उत्पन्नातून समायोजित, जुनी करप्रणाली",
    "Carried forward, old regime": "पुढे नेलेला, जुनी करप्रणाली",
    "Against house income for up to 8 years": "घराच्या उत्पन्नासमोर 8 वर्षांपर्यंत",
    "80C room left": "80C मध्ये उरलेली जागा", "Principal and stamp duty used": "वापरलेली मुद्दल आणि मुद्रांक शुल्क",
    "Old regime tax without the loan": "कर्जाशिवाय जुन्या करप्रणालीतील कर",
    "New regime tax without the loan": "कर्जाशिवाय नवीन करप्रणालीतील कर", "New regime tax with it": "यासह नवीन करप्रणालीतील कर",
    "Interest comes off the rent; a loss isn’t set off": "व्याज भाड्यातून वजा होते; तोटा समायोजित होत नाही",
    "Nothing for a home you live in": "स्वतः राहत असलेल्या घरासाठी काहीही नाही", "Saved": "बचत",
    "Cheaper regime without the loan minus cheaper regime with it": "कर्जाशिवाय स्वस्त करप्रणालीतील कर वजा कर्जासह स्वस्त करप्रणालीतील कर",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "जुनी करप्रणाली स्वतः राहत असलेल्या घराचे व्याज, मुद्दल आणि मुद्रांक शुल्क, आणि 80EE किंवा 80EEA धरते; नवीन करप्रणाली फक्त भाड्याने दिलेल्या घराचे व्याज, त्याच्या भाड्यासमोर, धरते.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "जुनी करप्रणाली घेण्यासाठी रिटर्न शेवटच्या तारखेपर्यंत भरणे आवश्यक आहे, जी बहुतेक पगारदारांसाठी 31 जुलै आहे.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE साठी कर्ज 1 एप्रिल 2016 ते 31 मार्च 2017 दरम्यान मंजूर झालेले असावे, ₹35 लाखांपर्यंतचे, ₹50 लाखांपर्यंतच्या घरासाठी, आणि तेव्हा तुमच्याकडे दुसरे घर नसावे.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA साठी कर्ज 1 एप्रिल 2019 ते 31 मार्च 2022 दरम्यान मंजूर झालेले असावे, ₹45 लाखांपर्यंतच्या मुद्रांक शुल्क मूल्याच्या घरासाठी, तेव्हा दुसरे घर नसावे, आणि 80EE मध्ये कोणताही दावा केलेला नसावा.",
    "Interest deducted": "वजा केलेले व्याज", "Principal in 80C": "80C मध्ये मुद्दल", "80EE or 80EEA": "80EE किंवा 80EEA",
    "Saved by the loan": "कर्जामुळे बचत", "Loss not used": "न वापरलेला तोटा", "Principal": "मुद्दल",
    "Tax without the loan": "कर्जाशिवाय कर", "Tax with the loan": "कर्जासह कर",
    "My home isn’t finished yet, so nothing is deductible this year.": "माझे घर अजून पूर्ण झालेले नाही, म्हणून या वर्षी काहीही वजा करता येत नाही.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "तुम्ही <em>$1</em> वजा करू शकता"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "तुम्ही $1 वजा करू शकता"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "तुमचे गृहकर्ज या वर्षी <em>$1</em> कर वाचवते"),
    (r"^Your home loan saves " + A + r" in tax this year$", "तुमचे गृहकर्ज या वर्षी $1 कर वाचवते"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "जुनी करप्रणाली: $1 (कर्जाशिवायपेक्षा $2 कमी). नवीन करप्रणाली: $3 ($4 कमी). $5 करप्रणाली $6 ने स्वस्त आहे."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "जुनी करप्रणाली: $1 (कर्जाशिवायपेक्षा $2 कमी). नवीन करप्रणाली: $3 ($4 कमी). $5 करप्रणाली स्वस्त आहे."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "जुनी करप्रणाली: $1 (कर्जाशिवायपेक्षा $2 कमी). नवीन करप्रणाली: $3, ज्यात स्वतः राहत असलेल्या घरावर काहीही मिळत नाही. $4 करप्रणाली $5 ने स्वस्त आहे."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "जुनी करप्रणाली: $1 (कर्जाशिवायपेक्षा $2 कमी). नवीन करप्रणाली: $3, ज्यात स्वतः राहत असलेल्या घरावर काहीही मिळत नाही. $4 करप्रणाली स्वस्त आहे."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 च्या व्याजावर कोणतीही वजावट मिळत नाही."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "स्वतः राहत असलेल्या घरासाठी वर्षाला $1 ची मर्यादा आहे$2$3. घर भाड्याने दिले असते तर सर्व व्याज भाड्यासमोर धरले गेले असते."),
    (r"^" + A + r" of the loss carries forward\.$", "$1 चा तोटा पुढे जातो."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "घरमालमत्तेच्या तोट्यापैकी फक्त ₹2 लाख या वर्षी तुमच्या इतर उत्पन्नातून वजा होतात; उरलेला पुढील 8 वर्षांत घरमालमत्तेच्या उत्पन्नातून समायोजित होऊ शकतो. "
     "नवीन करप्रणालीत $1 चा संपूर्ण तोटा वाया जातो."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "घरापासूनचा तुमचा $1 चा तोटा नवीन करप्रणालीत तुमचा पगार किंवा इतर उत्पन्न कमी करू शकत नाही, आणि पुढेही नेता येत नाही. जुन्या करप्रणालीत तो पूर्णपणे याच वर्षी वजा होतो."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नवीन करप्रणालीत स्वतः राहत असलेल्या घरातून काहीही मिळत नाही, तरीही कर्जासह जुन्या करप्रणालीत $1 जास्त कर लागतो. "
     "व्याज आणि मुद्दल तेव्हाच मदत करतात जेव्हा जुन्या करप्रणालीतील तुमच्या वजावटी यापेक्षा जास्त असतात."),
    (r"^Pre-construction interest, part (\d) of 5$", "बांधकामापूर्वीचे व्याज, 5 पैकी भाग $1"),
    (r"^(80EEA?) on interest above the limit$", "मर्यादेपेक्षा जास्त व्याजावर $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "व्याज $2 आणि मुद्दल $3 च्या $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "स्वतः राहत असलेल्या घरासाठी $1 पर्यंत मर्यादित, फक्त जुनी करप्रणाली"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 पैकी भाग $2$3"),
    (r"^Up to " + _RS + r" a year$", "वर्षाला $1 पर्यंत"),
    (r"^Interest above the limit, up to " + A + r"$", "मर्यादेपेक्षा जास्त व्याज, $1 पर्यंत"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 वजा EPF $2 आणि इतर 80C $3"),
    (r"^" + A + r" paid$", "$1 भरले"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "कर्जदार असलेला आणि स्वतःच्या पैशांतून भरणारा प्रत्येक सह-मालक आपल्या रिटर्नमध्ये स्वतःचा वाटा मागतो, स्वतःच्या $1 आणि $2 च्या मर्यादांसह."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "माझे गृहकर्ज या वर्षी माझा $1 कर वाचवते."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; इतर उत्पन्न आणि वयही",
    "Joint loan, or a loan for repairs":
        "संयुक्त कर्ज, किंवा दुरुस्तीसाठी कर्ज",
    "Can lower what you can claim":
        "तुम्ही जितकी वजावट मागू शकता ती यामुळे कमी होऊ शकते",
})
