"""Konkani page kok/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ज्येश्ठ नागरीक कर कॅल्क्युलेटर",
    title=f"ज्येश्ठ नागरीक कर कॅल्क्युलेटर कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="60 वर्सां वा चड पिरायेच्या लोकां खातीर: पेन्शन, व्याज, SCSS आनी भाड्याचेर दोनूय पद्दतींनी कर, 80TTB, TDS, आगाव कर आनी 75 वर्सांचेर रिटर्न भरूंक नाका हो नेम.",
    blurb="60 वर्सां आनी चड: पेन्शन, व्याज आनी भाड्याचेर दोनूय पद्दतींनी कर, 80TTB सयत.",
    h1="ज्येश्ठ नागरीक कर कॅल्क्युलेटर",
    lede="तुमची पेन्शन, व्याज, SCSS आनी भाडें घालात. दोनूय पद्दतींनी तुमचो कर पळयात, पोरणे पद्दतींत 80TTB न कितें वाचता, TDS केन्ना कापता, आनी 75 वर्सांचेर तुमकां रिटर्न भरपाची गरज ना काय.",
    small=f"{Y} त खंयच्याय वेळार तुमची पिराय 60 वर्सां वा चड आसा अशें मानलां. भाडें 30% वजावटी उपरांत दाखयलां, नगरपालिकेच्या करा बगर. "
          "SCSS च्या व्याजाचेर कर लागता आनी 80TTB त तुमच्या हेर जमाच्या व्याजा वांगडा, त्याच ₹50,000 च्या एकाच मर्यादेंत मेजतात. " + SHORT,
    secs=[("हें कशें काम करता", [
        "आदल्या मालका कडल्यान मेळपी पेन्शनीचेर पगारा भशेन कर लागता, देखून ताचेर प्रमाणीत वजावट मेळटा: नव्या पद्दतींत ₹75,000, पोरणे पद्दतींत ₹50,000, पेन्शनी परस चड न्हय. वार्षिकी (annuity) आनी कुटुंब पेन्शन पगार न्हय.",
        "जमाचें व्याज, SCSS चें व्याज आनी भाडें (30% वजा करून) स्लॅब दरांनी जोडटात.",
        "नवी पद्दत: खंयच्याय पिरायेक ₹4 लाखां मेरेन शून्य, आनी सूट (rebate) ₹12 लाखां मेरेनचें उत्पन्न करमुक्त करता. पोरणी पद्दत: निवासीं खातीर 60 वर्सांचेर ₹3 लाख आनी 80 वर्सांचेर ₹5 लाखां मेरेन शून्य, जमाच्या व्याजाचे ₹50,000 मेरेन 80TTB, आनी तुमच्यो हेर वजावटी.",
        "धंद्याचें उत्पन्न नासल्यार तुमी दर वर्सा रिटर्न भरतना पद्दत वेंचतात."]),
          ("TDS, आगाव कर आनी रिटर्न", [
        "बँक, सहकारी बँक वा पोस्ट ऑफिस ज्येश्ठ नागरिकाच्या व्याजाचेर TDS फकत त्या बँकेंत व्याज वर्साक ₹1 लाखां परस चड गेल्यारूच कापता. वर्साचो कर शून्य आसल्यार दर एका बँकेक Form 121 दियात (हाणें Form 15G आनी 15H ची सुवात घेतल्या).",
        "60 वर्सां वा चड पिरायेचे निवासी, जांकां धंदो वा वेवसायाचें उत्पन्न ना, आगाव कर भरनात. उरिल्लो कर रिटर्न भरचे आदीं स्व-मूल्यांकन कर (self-assessment tax) म्हूण भरात.",
        "75 वर्सां वा चड पिरायेचे निवासी, जांचें उत्पन्न फकत पेन्शन आनी पेन्शन दिवपी त्याच बँकेचें व्याज, ते त्या बँकेक Form 125 (पोरनो Form 12BBA) दितात आनी बँक कर कापता. तेन्ना रिटर्न भरप गरजेचें ना; परतावो (refund) जाय जाल्यार वा हेर उत्पन्न आसल्यार भरात."])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS च्या व्याजा सयत", "60 to 79": "60 ते 79", "80 or older": "80 वा चड",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "तुमचे विशीं", "60 to 79, or 80 and over": "60 ते 79, वा 80 आनी चड",
    "Only residents get the higher old-regime limit and 80TTB": "पोरणे पद्दतींतली व्हड मर्यादा आनी 80TTB फकत निवासींक मेळटात",
    "Your income for the year": "वर्साचें तुमचें उत्पन्न",
    "Pension from a former employer": "आदल्या मालका कडल्यान पेन्शन",
    "Taxed as salary; the standard deduction comes off": "पगारा भशेन कर; प्रमाणीत वजावट वजा जाता",
    "Interest on bank, co-operative bank and post office deposits": "बँक, सहकारी बँक आनी पोस्ट ऑफिस जमाचेर व्याज",
    "Savings, fixed and recurring deposits": "बचत खातें, मुदत ठेव (FD) आनी आवर्ती ठेव (RD)",
    "Senior Citizens Savings Scheme interest": "ज्येश्ठ नागरीक बचत येवजण (SCSS) हाचें व्याज",
    "Taxable; counts for 80TTB with your deposit interest": "कर लागता; तुमच्या जमाच्या व्याजा वांगडा 80TTB त मेजतात",
    "Annuity and other income": "वार्षिकी (annuity) आनी हेर उत्पन्न",
    "Annuity from an insurer, dividends and the like": "विमा कंपनी कडल्यान वार्षिकी, लाभांश (dividend) आदी",
    "Rent received a year": "वर्साक मेळिल्लें भाडें", "30% comes off automatically": "30% आपसूक वजा जाता",
    "Deductions and other facts": "वजावटी आनी हेर गजाली", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB आदी",
    "I have business or professional income": "म्हजें धंदो वा वेवसायाचें उत्पन्न आसा",
    "No advance tax exemption then": "तेन्ना आगाव करांतल्यान सूट मेळना",
    "My pension and interest are all with the one bank that pays my pension": "म्हजी पेन्शन आनी सगळें व्याज म्हजी पेन्शन दिवपी त्याच एका बँकेंत आसा",
    "For the 75-and-over no-return rule": "75 आनी चड पिरायेक रिटर्न भरूंक नाका ह्या नेमा खातीर",
    "Can you file Form 15H?": "तुमी Form 15H दिवंक शकतात काय?",
    "Senior Citizens Savings Scheme": "ज्येश्ठ नागरीक बचत येवजण (SCSS)",
    "Health insurance deduction (80D)": "भलायकी विमो वजावट (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "वर्साची तुमची पेन्शन, व्याज वा भाडें घालात.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 दिसा तुमची पिराय घालात. पोरणे पद्दतींतली व्हड करमुक्त मर्यादा 60 वर्सांचेर सुरू जाता आनी 80 वर्सांचेर परत वाडटा.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "हो कॅल्क्युलेटर वर्सांत खंयच्याय वेळार 60 वा चड पिरायेच्या लोकां खातीर. उण्या पिरायेच्या करदात्यांनी आयकर कॅल्क्युलेटर वापरचो.",
    "Check the age: it should be your age in years.": "पिराय तपासात: ती वर्सांनी तुमची पिराय आसूंक जाय.",
    "Both regimes give the same tax.": "दोनूय पद्दतींनी सारको कर.",
    "Non-resident.": "अनिवासी.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "अनिवासी खातीर व्हड करमुक्त मर्यादा ना, 80TTB ना आनी सूट (rebate) ना, देखून पोरणे पद्दतींत कर ₹2.5 लाखां वयल्या उत्पन्नाचेर सुरू जाता.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "वर्साचो तुमचो कर शून्य, देखून व्याजाचेर TDS आडावंक तुमी दर एका बँकेक Form 121 घोशणा (पोरनो Form 15H) दिवंक शकतात.",
    "No advance tax.": "आगाव कर ना.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "तुमी 60 वा चड पिरायेचे निवासी आनी तुमकां धंद्याचें उत्पन्न ना, देखून उरिल्लो कर रिटर्न भरचे आदीं एकाच फावटीं भरूं शकतात.",
    "Advance tax applies.": "आगाव कर लागू जाता.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "धंदो वा वेवसायाचें उत्पन्न आसल्यार ज्येश्ठ नागरिकांची सूट मेळना, देखून TDS उपरांत उरिल्लो कर ₹10,000 वा चड आसल्यार हप्त्यांनी कर भरात.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "अनिवासी आशिल्ल्यान, TDS उपरांत उरिल्लो कर ₹10,000 वा चड आसल्यार हप्त्यांनी कर भरात.",
    "You may not need to file a return.": "कदाचित तुमकां रिटर्न भरपाची गरज ना.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 वा चड पिरायेक, फकत पेन्शन आनी व्याज आसल्यार आनी सगळें तुमची पेन्शन दिवपी त्याच एका बँकेंत आसल्यार, तुमी त्या बँकेक Form 125 (हाणें Form 12BBA ची सुवात घेतल्या) दिवंक शकतात आनी बँक तुमचो कर कापता. चड कापिल्ल्या कराचो परतावो (refund) जाय जाल्यार वा हेर उत्पन्न आसल्यार तरी लेगीत रिटर्न भरचो पडटलो.",
    "The no-return rule for age 75 and over does not apply yet.": "75 आनी चड पिरायेक रिटर्न भरूंक नाका हो नेम अजून लागू जायना.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "हाचे खातीर फकत पेन्शन आनी व्याज आसूंक जाय, व्याज तुमची पेन्शन दिवपी त्याच बँकेचें, आनी भाडें, SCSS वा वार्षिकी सारकें हेर उत्पन्न नासूंक जाय.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "हाचे खातीर फकत पेन्शन आनी व्याज आसूंक जाय, व्याज तुमची पेन्शन दिवपी त्याच बँकेचें, आनी भाडें, SCSS वा वार्षिकी सारकें हेर उत्पन्न नासूंक जाय. तुमची पेन्शन आनी व्याज एकाच बँकेंत आसल्यार बॉक्साचेर खूण करात.",
    "Taxed as salary": "पगारा भशेन कर", "Standard deduction on it": "ताचेर प्रमाणीत वजावट",
    "Bank, co-operative and post office deposit interest": "बँक, सहकारी बँक आनी पोस्ट ऑफिस जमाचें व्याज",
    "SCSS interest": "SCSS चें व्याज", "No standard deduction": "प्रमाणीत वजावट ना",
    "Rent after the 30% deduction": "30% वजावटी उपरांतचें भाडें",
    "New regime: income taxed at slab rates": "नवी पद्दत: स्लॅब दरांनी कर लागपी उत्पन्न",
    "New regime: tax with cess": "नवी पद्दत: उपकर (cess) धरून कर",
    "Old regime: income before deductions": "पोरणी पद्दत: वजावटी आदलें उत्पन्न",
    "Less 80TTB": "वजा: 80TTB", "Less other old-regime deductions": "वजा: पोरणे पद्दतींतल्यो हेर वजावटी",
    "80C, 80D and the like": "80C, 80D आदी",
    "Old regime: income taxed at slab rates": "पोरणी पद्दत: स्लॅब दरांनी कर लागपी उत्पन्न",
    "Old regime: tax with cess": "पोरणी पद्दत: उपकर (cess) धरून कर", "The cheaper regime": "स्वस्त पद्दत",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS कापला वा ना, व्याजाचेर कर लागता; तुमचो Form 26AS आनी AIS तपासात. भाडें 30% वजावटी उपरांत दाखयलां, नगरपालिकेच्या करा बगर; घर रिणाच्या व्याजाची वजावट पोरणे पद्दतींतल्या वजावटींनी जोडात.",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "तुमचो कर: <em>$1</em> ($2 पद्दत)"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "तुमचो कर: $1 ($2 पद्दत)"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "कर ना: <em>₹0</em> ($1 पद्दत)"),
    (r"^No tax: ₹0 in the (new|old) regime$", "कर ना: ₹0 ($1 पद्दत)"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 पद्दत $2 न स्वस्त."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बँक, सहकारी बँक आनी पोस्ट ऑफिस जमाच्या तुमच्या व्याजांतले $1 पोरणे पद्दतींत वजा करूं येतात$2. वार्षिकी आनी हेर उत्पन्न मेजनात."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "जमाचें तुमचें सगळें व्याज $1 एकाच बँकेंत आसल्यार, ती बँक ताचेर 10% TDS ($2) कापता कारण तें ₹1 लाखां परस चड, जो मेरेन तुमी Form 121 दिनात. जायत्या बँकांतलें व्याज दर एका बँकेंत वेगळें मेजतात."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "दर एका बँकेंत, पोस्ट ऑफिसांत वा सहकारी बँकेंत व्याज वर्साक ₹1 लाख वा उणें उरता तो मेरेन, जमाच्या तुमच्या $1 च्या व्याजाचेर TDS कापना."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नव्या पद्दतींत $1, पोरणे पद्दतींत $2, पेन्शनी परस चड न्हय"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 मेरेन शून्य; सूट (rebate) $2 मेरेनचें उत्पन्न करमुक्त करता"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "जमा आनी SCSS च्या व्याजाचे $1 मेरेन"),
    (r"^Nil up to " + A + r" for your age$", "तुमच्या पिरायेक $1 मेरेन शून्य"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 वर्सांच्या पिरायेक तुमी $2 गटांत आसात: पोरणे पद्दतींत उत्पन्नाचे पयले $3 करमुक्त."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 वर्सांच्या पिरायेक तुमी $2 गटांत आसात: पोरणे पद्दतींत उत्पन्नाचे पयले $3 फकत निवासीं खातीर करमुक्त, देखून अनिवासींचेर कर ₹2.5 लाखां वयर सुरू जाता."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ज्येश्ठ नागरीक म्हूण $1 खातीर म्हजो कर: $2 ($3 पद्दत)."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, अॅन्युइटी वा भाडें",
    "Open if you have any other income":
        "हेर कांय उत्पन्न आसल्यार उगडात",
})
