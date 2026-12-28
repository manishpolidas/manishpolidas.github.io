"""Konkani page kok/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "पोरणे पद्दतींत"

PAGE = dict(
    name="घर रीण (home loan) कर कॅल्क्युलेटर",
    title=f"घर रीण कर कॅल्क्युलेटर: व्याज, मुद्दल, 80EE, 80EEA, कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="रीण दिवप्याच्या दाखल्यांतल्यान व्याज आनी मुद्दल घालात: घर रिणान दोनूय पद्दतींनी कितलो कर वाचता, स्वताच्या वा भाड्याच्या घराचेर, एकल्यान वा सह-मालका वांगडा.",
    blurb="घर रिणान दोनूय पद्दतींनी कितलो कर वाचता: व्याज, मुद्दल, भाड्याचें घर, संयुक्त रीण.",
    h1="घर रीण (home loan) कर कॅल्क्युलेटर",
    lede="तुमच्या रीण दिवप्याच्या दाखल्यांतल्यान ह्या वर्साचें व्याज आनी मुद्दल घालात, आनी तुमचें घर रीण दर एका पद्दतींत कितलो कर वाचयता तें पळयात, तुमी रावतात त्या घरा खातीर वा भाड्यान दिल्ल्या घरा खातीर, एकल्यान वा कोणा सह-मालका वांगडा.",
    small="एक घर आनी एक रीण आसा, तुमी पिराय घालीनात जाल्यार 60 परस उण्या पिरायेचे निवासी आसात, आनी घरा वयल्यान हेर उत्पन्न ना अशें मानलां." + SHORT,
    secs=[("हें कशें काम करता", [
        "स्वता रावपाचें घर: पोरणे पद्दतींत वर्साक ₹2 लाखां मेरेन व्याज तुमच्या उत्पन्नांतल्यान घर मालमत्तेचें लुकसाण म्हूण वजा जाता. रीण दुरुस्ती खातीर आसल्यार, वा रीण घेतिल्ल्या वर्साच्या शेवटा उपरांत पांच वर्सांनी घर पुराय जाल्यार, मर्यादा ₹30,000. नव्या पद्दतींत कांयच मेळना.",
        "भाड्यान दिल्लें घर: भाडें वजा घरपट्टी, वजा 30%, वजा सगळें व्याज. दोनूय पद्दतींनी व्याज भाड्यांतल्यान पुराय वजा जाता. लुकसाण उरलें जाल्यार पोरणी पद्दत ताचे ₹2 लाखां मेरेन पगारांतल्यान वजा करता आनी उरिल्लें 8 वर्सां फुडें व्हरता; नवी पद्दत तें मेजना.",
        "मुद्दल आनी मुद्रांक शुल्क: पोरणे पद्दतींत 80C त, तुमच्या EPF, PPF आनी विम्या वांगडा त्याच ₹1.5 लाखांच्या भितर. हो कॅल्क्युलेटर मुद्दल घर पुराय जाल्ल्या वर्सा सावन मेजता.",
        "तांबो मेळचे आदलें व्याज: घर पुराय जाल्ल्या वर्सा सावन पांच सारक्या भागांनी वजा जाता. स्वता रावपाच्या घरा खातीर हें त्याच ₹2 लाखांच्या मर्यादेंत आसा.",
        "संयुक्त रीण: रीण घेवपी आशिल्लो दर एक सह-मालक व्याज आनी मुद्दलाचो आपलो वांटो मागता, आपल्या ₹2 लाख आनी ₹1.5 लाखांच्या मर्यादां सयत."]),
          ("कायदो आतां खंय आसा", [
        "व्याज: 1961 च्या कायद्याचें कलम 24(b) आतां आयकर कायदो, 2025 चें कलम 22. लुकसाणीचें समायोजन आनी फुडें व्हरप: कलम 109 आनी 110.",
        "नवी पद्दत: कलम 202 (पोरनें 115BAC) स्वता रावपाच्या घराचें व्याज आनी घर मालमत्तेचें लुकसाण मेजना.",
        "मुद्दल आनी मुद्रांक शुल्क: 80C आतां कलम 123. 80EE आनी 80EEA आतां कलम 130 आनी 131, आदल्या तारखां आनी मर्यादां सयत."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", कारण रीण दुरुस्ती खातीर आसा वा रीण घेतिल्ल्या वर्सा उपरांत पांच वर्सां परस चड तेंप घर पुराय जालें",
    ", after 80EE or 80EEA": ", 80EE वा 80EEA उपरांत", ", inside the same cap": ", त्याच मर्यादेंत",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "तुमचें घर रीण", "The home": "घर",
    "I live in it, or it’s empty": "हांव हातूंत रावतां, वा तें रितें आसा", "It’s let out": "तें भाड्यान दिलां",
    "Interest this year": "ह्या वर्साचें व्याज",
    "From your lender’s certificate, for the whole loan": "रीण दिवप्याच्या दाखल्यांतल्यान, सगळ्या रिणाचें",
    "Principal repaid this year": "ह्या वर्सा फारीक केल्लें मुद्दल",
    "Your share of the loan and home, %": "रीण आनी घरांत तुमचो वांटो, %",
    "For a joint loan with a co-owner; blank for 100%": "सह-मालका वांगडा संयुक्त रिणा खातीर; 100% खातीर रितें दवरात",
    "Rent you receive a year": "वर्साक मेळपी भाडें", "Your whole home’s rent": "सगळ्या घराचें भाडें",
    "Property tax you pay a year": "वर्साक भरपी घरपट्टी",
    "The loan was to": "रीण कित्या खातीर घेतलें", "Buy or build": "विकतें घेवंक वा बांदपाक", "Repair or renovate": "दुरुस्ती वा नूतनीकरणा खातीर",
    "Bought under construction, first-home deductions, stamp duty": "बांदकाम चालू आसतना विकतें घेतिल्लें, पयल्या घराच्यो वजावटी, मुद्रांक शुल्क",
    "When you got possession": "तांबो (possession) केन्ना मेळ्ळो", "Or when building was completed": "वा बांदकाम केन्ना पुराय जालें",
    "Before April 2022, or none": "एप्रील 2022 आदीं, वा ना", "2026-27, this year": "2026-27, हें वर्स",
    "Not finished yet": "अजून पुराय जावंक ना",
    "Interest paid before that year, in total": "त्या वर्सा आदीं भरिल्लें व्याज, एकूण",
    "Before possession; it comes off in five parts": "तांबो मेळचे आदलें; हें पांच भागांनी वजा जाता",
    "Finished more than five years after the year you borrowed": "रीण घेतिल्ल्या वर्सा उपरांत पांच वर्सां परस चड तेंप पुराय जालें",
    "The limit for a home you live in drops to ₹30,000": "स्वता रावपाच्या घराची मर्यादा उणी जावन ₹30,000 जाता",
    "Extra deduction for a first home": "पयल्या घरा खातीर चड वजावट",
    "Only if the loan and home meet its conditions": "फकत रीण आनी घर हाच्यो अटी पुराय करतात जाल्यार",
    "No, or not sure": "ना, वा खात्री ना",
    "80EE: loan sanctioned in 2016-17": "80EE: रीण 2016-17 त मंजूर जालें",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: रीण एप्रील 2019 ते मार्च 2022 मदीं मंजूर जालें",
    "Stamp duty and registration paid this year": "ह्या वर्सा भरिल्लें मुद्रांक शुल्क आनी नोंदणी",
    "For 80C, in the year you bought": "80C खातीर, विकतें घेतिल्ल्या वर्सा",
    "Tax-free HRA you claim": "तुमी मागपी करमुक्त HRA",
    "Old regime only; work it out with the HRA calculator": "फकत पोरणी पद्दत; HRA कॅल्क्युलेटरान काडात",
    "Interest and the like": "व्याज आदी", "Your other old-regime deductions": "पोरणे पद्दतींतल्यो तुमच्यो हेर वजावटी",
    "Your own EPF a year": "वर्साक तुमचो स्वताचो EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "हो मुद्दला वांगडा 80C ची ₹1.5 लाखांची मर्यादा वांटून घेता",
    "Other 80C: PPF, ELSS, insurance, school fees": "हेर 80C: PPF, ELSS, विमो, शाळेची फी",
    "Other deductions: 80D, NPS and the like": "हेर वजावटी: 80D, NPS आदी",
    "Prepay the loan or not?": "रीण आदीं फारीक करूं वा ना?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "तुमचो वांटो 0% परस चड आनी चडांत चड 100% आसूंक जाय.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "तुमच्या रीण दिवप्याच्या दाखल्यांतल्यान ह्या वर्सा भरिल्लें व्याज आनी मुद्दल घालात.",
    "The property tax is more than the rent. Check the two figures.": "घरपट्टी भाड्या परस चड आसा. दोनूय आंकडे तपासात.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "घर पुराय जायसर वजा करपाक कांयच ना: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "घर पुराय जायसर वजा करपाक कांयच ना: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "तांबो मेळचे आदीं भरिल्लें व्याज घर पुराय जाल्ल्या वर्सा सावन पांच सारक्या भागांनी वजा जाता, आनी हो कॅल्क्युलेटर 80C खातीर मुद्दलूय तेन्ना सावनूच मेजता.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "हाका लागून कितलो कर वाचता आनी खंयची पद्दत स्वस्त तें पळोवंक तुमचो पगार वा हेर उत्पन्न घालात.",
    "Keep every interest certificate.": "व्याजाचो दर एक दाखलो सांबाळून दवरात.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "घर पुराय जाल्ल्या वर्सा आदल्या 31 मार्चा मेरेन भरिल्लें व्याज जोडात; त्या वर्सा सावन पांच वर्सां दर वर्सा ताचो पांचवो भाग वजा जाता.",
    "The new regime can’t use the loss.": "नवी पद्दत लुकसाणीचो वापर करूंक शकना.",
    "The new regime is still cheaper.": "तरी लेगीत नवी पद्दत स्वस्त.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "तुमी HRA लेगीत मागतात: तें फकत तुमी भाड्याच्या घरांत रावतात जाल्यारूच चलता, देखीक तुमचें स्वताचें घर दुसऱ्या शारांत आसा वा अजून बांदतात म्हूण.",
    "Your share of the interest": "व्याजांत तुमचो वांटो", "Rent after property tax": "घरपट्टी उपरांतचें भाडें",
    "Less 30% for repairs": "वजा: दुरुस्ती खातीर 30%", "Interest deducted, old regime": "वजा केल्लें व्याज, पोरणी पद्दत",
    "Interest above the limit": "मर्यादे वयलें व्याज", "Principal and stamp duty in 80C": "80C त मुद्दल आनी मुद्रांक शुल्क",
    "Income or loss from the house": "घरा वयल्यान उत्पन्न वा लुकसाण", "Loss carried forward, old regime": "फुडें व्हेल्लें लुकसाण, पोरणी पद्दत",
    "Loss lost in the new regime": "नव्या पद्दतींत वाया गेल्लें लुकसाण", "Old regime tax": "पोरणे पद्दतींतलो कर",
    "Your co-owner’s share: interest": "सह-मालकाचो वांटो: व्याज", "Your co-owner’s share: principal": "सह-मालकाचो वांटो: मुद्दल",
    "Your share": "तुमचो वांटो", "Rent less property tax": "भाडें वजा घरपट्टी",
    "Less 30% standard deduction": "वजा: 30% प्रमाणीत वजावट", "Whatever you spend on repairs": "दुरुस्तेचेर तुमी कितलोय खर्च करात",
    "Less interest": "वजा: व्याज", "In full, in both regimes": "पुराय, दोनूय पद्दतींनी", "Interest": "व्याज",
    "Pre-construction interest": "बांदकामा आदलें व्याज", "Income from the house": "घरा वयल्यान उत्पन्न",
    "Loss from the house, old regime": "घरा वयल्यान लुकसाण, पोरणी पद्दत", "Negative is a loss": "उणें (मायनस) म्हळ्यार लुकसाण",
    "Set off against other income, old regime": "हेर उत्पन्नांतल्यान समायोजीत, पोरणी पद्दत",
    "Carried forward, old regime": "फुडें व्हेल्लें, पोरणी पद्दत",
    "Against house income for up to 8 years": "घराच्या उत्पन्ना मुखार 8 वर्सां मेरेन",
    "80C room left": "80C त उरिल्ली सुवात", "Principal and stamp duty used": "वापरिल्लें मुद्दल आनी मुद्रांक शुल्क",
    "Old regime tax without the loan": "रिणा बगर पोरणे पद्दतींतलो कर",
    "New regime tax without the loan": "रिणा बगर नव्या पद्दतींतलो कर", "New regime tax with it": "ताचे सयत नव्या पद्दतींतलो कर",
    "Interest comes off the rent; a loss isn’t set off": "व्याज भाड्यांतल्यान वजा जाता; लुकसाण समायोजीत जायना",
    "Nothing for a home you live in": "स्वता रावपाच्या घरा खातीर कांयच ना", "Saved": "बचत",
    "Cheaper regime without the loan minus cheaper regime with it": "रिणा बगर स्वस्त पद्दतीचो कर वजा रिणा सयत स्वस्त पद्दतीचो कर",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "पोरणी पद्दत स्वता रावपाच्या घराचें व्याज, मुद्दल आनी मुद्रांक शुल्क, आनी 80EE वा 80EEA मेजता; नवी पद्दत फकत भाड्यान दिल्ल्या घराचें व्याज, ताच्या भाड्या मुखार, मेजता.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "पोरणी पद्दत घेवंक रिटर्न निमण्या तारखे मेरेन भरप गरजेचें, जी चडशा पगारदारां खातीर 31 जुलय.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE खातीर रीण 1 एप्रील 2016 ते 31 मार्च 2017 मदीं मंजूर जाल्लें आसूंक जाय, ₹35 लाखां मेरेनचें, ₹50 लाखां मेरेन मोलाच्या घरा खातीर, आनी तेन्ना तुमचे कडेन दुसरें घर आसूंक फावना.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA खातीर रीण 1 एप्रील 2019 ते 31 मार्च 2022 मदीं मंजूर जाल्लें आसूंक जाय, ₹45 लाखां मेरेन मुद्रांक शुल्क मोल आशिल्ल्या घरा खातीर, तेन्ना दुसरें घर आसूंक फावना, आनी 80EE खाला दावो केल्लो आसूंक फावना.",
    "Interest deducted": "वजा केल्लें व्याज", "Principal in 80C": "80C त मुद्दल", "80EE or 80EEA": "80EE वा 80EEA",
    "Saved by the loan": "रिणाक लागून बचत", "Loss not used": "वापरूंक नाशिल्लें लुकसाण", "Principal": "मुद्दल",
    "Tax without the loan": "रिणा बगर कर", "Tax with the loan": "रिणा सयत कर",
    "My home isn’t finished yet, so nothing is deductible this year.": "म्हजें घर अजून पुराय जावंक ना, देखून ह्या वर्सा कांयच वजा करूंक मेळना.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "तुमी <em>$1</em> वजा करूं शकतात"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "तुमी $1 वजा करूं शकतात"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "तुमचें घर रीण ह्या वर्सा <em>$1</em> कर वाचयता"),
    (r"^Your home loan saves " + A + r" in tax this year$", "तुमचें घर रीण ह्या वर्सा $1 कर वाचयता"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पोरणी पद्दत: $1 (रिणा बगर परस $2 उणो). नवी पद्दत: $3 ($4 उणो). $5 पद्दत $6 स्वस्त."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "पोरणी पद्दत: $1 (रिणा बगर परस $2 उणो). नवी पद्दत: $3 ($4 उणो). $5 पद्दत स्वस्त."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "पोरणी पद्दत: $1 (रिणा बगर परस $2 उणो). नवी पद्दत: $3, जातूंत स्वता रावपाच्या घराक कांयच मेळना. $4 पद्दत $5 स्वस्त."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "पोरणी पद्दत: $1 (रिणा बगर परस $2 उणो). नवी पद्दत: $3, जातूंत स्वता रावपाच्या घराक कांयच मेळना. $4 पद्दत स्वस्त."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 च्या व्याजाचेर वजावट मेळना."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "स्वता रावपाच्या घरा खातीर वर्साक $1 ची मर्यादा आसा$2$3. घर भाड्यान दिल्लें आसत जाल्यार सगळें व्याज भाड्या मुखार मेजतले."),
    (r"^" + A + r" of the loss carries forward\.$", "$1 चें लुकसाण फुडें वता."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "घर मालमत्तेच्या लुकसाणीचे फकत ₹2 लाख ह्या वर्सा तुमच्या हेर उत्पन्नांतल्यान वजा जातात; उरिल्लें फुडल्या 8 वर्सांनी घर मालमत्तेच्या उत्पन्नांतल्यान समायोजीत जावंक शकता. नव्या पद्दतींत $1 चें सगळें लुकसाण वाया वता."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "घरा वयल्यान तुमचें $1 चें लुकसाण नव्या पद्दतींत तुमचो पगार वा हेर उत्पन्न उणें करूंक शकना, आनी फुडेंय व्हरूंक मेळना. पोरणे पद्दतींत तें सगळें ह्याच वर्सा वजा जाता."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "नव्या पद्दतींत स्वता रावपाच्या घराक कांयच मेळना, तरी लेगीत रिणा सयतूय पोरणे पद्दतींत $1 चड कर लागता. व्याज आनी मुद्दल फकत पोरणे पद्दतींतल्यो तुमच्यो वजावटी हाचे परस चड जाल्यारूच आदार करतात."),
    (r"^Pre-construction interest, part (\d) of 5$", "बांदकामा आदलें व्याज, 5 तलो भाग $1"),
    (r"^(80EEA?) on interest above the limit$", "मर्यादे वयल्या व्याजाचेर $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "व्याज $2 आनी मुद्दल $3 चे $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "स्वता रावपाच्या घरा खातीर $1 मेरेन मर्यादीत, फकत पोरणी पद्दत"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 तलो भाग $2$3"),
    (r"^Up to " + _RS + r" a year$", "वर्साक $1 मेरेन"),
    (r"^Interest above the limit, up to " + A + r"$", "मर्यादे वयलें व्याज, $1 मेरेन"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 वजा EPF $2 आनी हेर 80C $3"),
    (r"^" + A + r" paid$", "$1 भरले"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "रीण घेवपी आशिल्लो आनी आपल्या पयशांनी भरपी दर एक सह-मालक आपल्या रिटर्नांत आपलो वांटो मागता, आपल्या $1 आनी $2 च्या मर्यादां सयत."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "म्हजें घर रीण ह्या वर्सा म्हजो $1 कर वाचयता."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; हेर उत्पन्न आनी पिरायय",
    "Joint loan, or a loan for repairs":
        "संयुक्त रीण, वा दुरुस्ती खातीर रीण",
    "Can lower what you can claim":
        "तुमी जितली वजावट मागूं शकतात ती हाका लागून उणी जावंक शकता",
})
