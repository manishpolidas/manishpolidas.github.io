"""Marathi page mr/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ज्येष्ठ नागरिक कर कॅल्क्युलेटर",
    title=f"ज्येष्ठ नागरिक कर कॅल्क्युलेटर मराठीत, {Y} | {C.SITE_NAME}",
    desc="60 वर्षे किंवा जास्त वयाच्या लोकांसाठी: पेन्शन, व्याज, SCSS आणि भाड्यावर दोन्ही करप्रणालींमध्ये कर, 80TTB, TDS, आगाऊ कर आणि 75 व्या वर्षी रिटर्न न भरण्याचा नियम.",
    blurb="60 वर्षे आणि त्याहून जास्त: पेन्शन, व्याज आणि भाड्यावर दोन्ही करप्रणालींमध्ये कर, 80TTB सह.",
    h1="ज्येष्ठ नागरिक कर कॅल्क्युलेटर",
    lede="तुमची पेन्शन, व्याज, SCSS आणि भाडे भरा. दोन्ही करप्रणालींमध्ये तुमचा कर पाहा, जुन्या करप्रणालीत 80TTB मुळे काय वाचते, TDS केव्हा कापला जातो, "
         "आणि 75 व्या वर्षी तुम्हाला रिटर्न भरण्याची गरज नाही का.",
    small=f"असे गृहीत धरले आहे की {Y} मध्ये कोणत्याही वेळी तुमचे वय 60 वर्षे किंवा जास्त आहे. भाडे 30% वजावटीनंतर दाखवले आहे, महापालिका कराशिवाय. "
          "SCSS चे व्याज करपात्र आहे आणि 80TTB मध्ये तुमच्या इतर ठेवींच्या व्याजासोबत, त्याच ₹50,000 च्या एका मर्यादेत धरले जाते. " + SHORT,
    secs=[("हे कसे चालते", [
        "जुन्या नियोक्त्याकडून मिळणारी पेन्शन पगाराप्रमाणे करपात्र आहे, म्हणून तिच्यावर प्रमाणित वजावट मिळते: नवीन करप्रणालीत ₹75,000, जुन्यामध्ये ₹50,000, "
        "पेन्शनपेक्षा जास्त नाही. वार्षिकी (annuity) आणि कौटुंबिक पेन्शन पगार नाहीत.",
        "ठेवींचे व्याज, SCSS चे व्याज आणि भाडे (30% वजा करून) स्लॅब दराने जोडले जातात.",
        "नवीन करप्रणाली: कोणत्याही वयात ₹4 लाखांपर्यंत शून्य, आणि सूट (rebate) ₹12 लाखांपर्यंतचे उत्पन्न करमुक्त करते. जुनी करप्रणाली: रहिवाशांसाठी "
        "60 पासून ₹3 लाख आणि 80 पासून ₹5 लाखांपर्यंत शून्य, ठेवींच्या व्याजाच्या ₹50,000 पर्यंत 80TTB, आणि तुमच्या इतर वजावटी.",
        "व्यवसायाचे उत्पन्न नसेल तर तुम्ही दरवर्षी रिटर्न भरताना करप्रणाली निवडता."]),
          ("TDS, आगाऊ कर आणि रिटर्न", [
        "बँक, सहकारी बँक किंवा पोस्ट ऑफिस ज्येष्ठ नागरिकाच्या व्याजावर TDS तेव्हाच कापते जेव्हा त्या बँकेतील व्याज वर्षाला ₹1 लाखापेक्षा जास्त होते. वर्षाचा कर शून्य असेल तर "
        "प्रत्येक बँकेला Form 121 द्या (याने Form 15G आणि 15H ची जागा घेतली आहे).",
        "60 वर्षे किंवा जास्त वयाचे रहिवासी ज्यांचे व्यवसायाचे किंवा पेशाचे उत्पन्न नाही, ते आगाऊ कर भरत नाहीत. उरलेला कर रिटर्न भरण्यापूर्वी स्व-निर्धारण कर (self-assessment tax) म्हणून भरा.",
        "75 वर्षे किंवा जास्त वयाचे रहिवासी ज्यांचे उत्पन्न फक्त पेन्शन आणि पेन्शन देणाऱ्या त्याच बँकेचे व्याज आहे, ते त्या बँकेला Form 125 (जुना Form 12BBA) देतात आणि "
        "बँक कर कापून घेते. मग रिटर्न भरणे आवश्यक नाही; परताव्यासाठी किंवा इतर उत्पन्न असल्यास भरा."])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS च्या व्याजासह", "60 to 79": "60 ते 79", "80 or older": "80 किंवा जास्त",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "तुमच्याबद्दल", "60 to 79, or 80 and over": "60 ते 79, किंवा 80 आणि जास्त",
    "Only residents get the higher old-regime limit and 80TTB": "जुन्या करप्रणालीची जास्त मर्यादा आणि 80TTB फक्त रहिवाशांना मिळतात",
    "Your income for the year": "वर्षाचे तुमचे उत्पन्न",
    "Pension from a former employer": "जुन्या नियोक्त्याकडून पेन्शन",
    "Taxed as salary; the standard deduction comes off": "पगाराप्रमाणे करपात्र; प्रमाणित वजावट वजा होते",
    "Interest on bank, co-operative bank and post office deposits": "बँक, सहकारी बँक आणि पोस्ट ऑफिस ठेवींवरील व्याज",
    "Savings, fixed and recurring deposits": "बचत खाते, मुदत (FD) आणि आवर्ती (RD) ठेवी",
    "Senior Citizens Savings Scheme interest": "ज्येष्ठ नागरिक बचत योजनेचे (SCSS) व्याज",
    "Taxable; counts for 80TTB with your deposit interest": "करपात्र; तुमच्या ठेवींच्या व्याजासोबत 80TTB मध्ये धरले जाते",
    "Annuity and other income": "वार्षिकी (annuity) आणि इतर उत्पन्न",
    "Annuity from an insurer, dividends and the like": "विमा कंपनीकडून वार्षिकी, लाभांश (dividend) इत्यादी",
    "Rent received a year": "वर्षात मिळालेले भाडे", "30% comes off automatically": "30% आपोआप वजा होते",
    "Deductions and other facts": "वजावटी आणि इतर गोष्टी", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB इत्यादी",
    "I have business or professional income": "माझे व्यवसायाचे किंवा पेशाचे उत्पन्न आहे",
    "No advance tax exemption then": "मग आगाऊ करातून सूट मिळत नाही",
    "My pension and interest are all with the one bank that pays my pension": "माझी पेन्शन आणि सर्व व्याज माझी पेन्शन देणाऱ्या त्याच एका बँकेत आहे",
    "For the 75-and-over no-return rule": "75 आणि जास्त वयात रिटर्न न भरण्याच्या नियमासाठी",
    "Can you file Form 15H?": "तुम्ही Form 15H देऊ शकता का?",
    "Senior Citizens Savings Scheme": "ज्येष्ठ नागरिक बचत योजना (SCSS)",
    "Health insurance deduction (80D)": "आरोग्य विमा वजावट (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "वर्षाची तुमची पेन्शन, व्याज किंवा भाडे भरा.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 मार्च 2027 रोजी तुमचे वय भरा. जुन्या करप्रणालीची जास्त करमुक्त मर्यादा 60 व्या वर्षी सुरू होते आणि 80 व्या वर्षी पुन्हा वाढते.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "हा कॅल्क्युलेटर वर्षात कोणत्याही वेळी 60 किंवा जास्त वयाच्या लोकांसाठी आहे. कमी वयाच्या करदात्यांनी आयकर कॅल्क्युलेटर वापरावा.",
    "Check the age: it should be your age in years.": "वय तपासा: ते वर्षांमध्ये तुमचे वय असले पाहिजे.",
    "Both regimes give the same tax.": "दोन्ही करप्रणालींमध्ये कर सारखाच आहे.",
    "Non-resident.": "अनिवासी.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "अनिवासीसाठी ना जास्त करमुक्त मर्यादा आहे, ना 80TTB, ना सूट (rebate), म्हणून जुन्या करप्रणालीत कर ₹2.5 लाखांपेक्षा जास्त उत्पन्नावर सुरू होतो.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "वर्षाचा तुमचा कर शून्य आहे, म्हणून व्याजावरील TDS थांबवण्यासाठी तुम्ही प्रत्येक बँकेला Form 121 घोषणापत्र (जुना Form 15H) देऊ शकता.",
    "No advance tax.": "आगाऊ कर नाही.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "तुम्ही 60 किंवा जास्त वयाचे रहिवासी आहात आणि तुमचे व्यवसायाचे उत्पन्न नाही, म्हणून बाकी कर रिटर्न भरण्यापूर्वी एकरकमी भरू शकता.",
    "Advance tax applies.": "आगाऊ कर लागू आहे.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "व्यवसायाचे किंवा पेशाचे उत्पन्न असल्यास ज्येष्ठ नागरिकांची सूट मिळत नाही, म्हणून TDS नंतर उरलेला कर ₹10,000 किंवा जास्त असेल तर हप्त्यांमध्ये कर भरा.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "अनिवासी असल्याने, TDS नंतर उरलेला कर ₹10,000 किंवा जास्त असेल तर हप्त्यांमध्ये कर भरा.",
    "You may not need to file a return.": "कदाचित तुम्हाला रिटर्न भरण्याची गरज नाही.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 किंवा जास्त वयात, फक्त पेन्शन आणि व्याज असेल आणि सर्व तुमची पेन्शन देणाऱ्या त्याच एका बँकेत असेल, तर तुम्ही त्या बँकेला Form 125 (याने Form 12BBA ची जागा घेतली आहे) "
        "देऊ शकता आणि बँक तुमचा कर कापून घेते. जास्त कापलेल्या कराचा परतावा हवा असेल किंवा इतर उत्पन्न असेल, तर तरीही रिटर्न भरावे लागेल.",
    "The no-return rule for age 75 and over does not apply yet.": "75 आणि जास्त वयात रिटर्न न भरण्याचा नियम सध्या लागू होत नाही.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "यासाठी फक्त पेन्शन आणि व्याज असले पाहिजे, व्याज तुमची पेन्शन देणाऱ्या त्याच बँकेकडून, आणि भाडे, SCSS किंवा वार्षिकीसारखे इतर कोणतेही उत्पन्न नसावे.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "यासाठी फक्त पेन्शन आणि व्याज असले पाहिजे, व्याज तुमची पेन्शन देणाऱ्या त्याच बँकेकडून, आणि भाडे, SCSS किंवा वार्षिकीसारखे इतर कोणतेही उत्पन्न नसावे. "
        "तुमची पेन्शन आणि व्याज एकाच बँकेत असतील तर चौकटीत खूण करा.",
    "Taxed as salary": "पगाराप्रमाणे करपात्र", "Standard deduction on it": "त्यावर प्रमाणित वजावट",
    "Bank, co-operative and post office deposit interest": "बँक, सहकारी बँक आणि पोस्ट ऑफिस ठेवींचे व्याज",
    "SCSS interest": "SCSS चे व्याज", "No standard deduction": "कोणतीही प्रमाणित वजावट नाही",
    "Rent after the 30% deduction": "30% वजावटीनंतरचे भाडे",
    "New regime: income taxed at slab rates": "नवीन करप्रणाली: स्लॅब दराने कर लागणारे उत्पन्न",
    "New regime: tax with cess": "नवीन करप्रणाली: उपकरासह (cess) कर",
    "Old regime: income before deductions": "जुनी करप्रणाली: वजावटींपूर्वीचे उत्पन्न",
    "Less 80TTB": "वजा: 80TTB", "Less other old-regime deductions": "वजा: जुन्या करप्रणालीतील इतर वजावटी",
    "80C, 80D and the like": "80C, 80D इत्यादी",
    "Old regime: income taxed at slab rates": "जुनी करप्रणाली: स्लॅब दराने कर लागणारे उत्पन्न",
    "Old regime: tax with cess": "जुनी करप्रणाली: उपकरासह (cess) कर", "The cheaper regime": "स्वस्त करप्रणाली",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "व्याजावर कर लागतो, TDS कापला असो वा नसो; तुमचा Form 26AS आणि AIS तपासा. भाडे 30% वजावटीनंतर दाखवले आहे, महापालिका कराशिवाय; "
        "गृहकर्जाच्या व्याजाची वजावट जुन्या करप्रणालीतील वजावटींमध्ये जोडा.",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "तुमचा कर: $2 करप्रणालीत <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "तुमचा कर: $2 करप्रणालीत $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "कोणताही कर नाही: $1 करप्रणालीत <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "कोणताही कर नाही: $1 करप्रणालीत ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 करप्रणाली $2 ने स्वस्त आहे."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "बँक, सहकारी बँक आणि पोस्ट ऑफिस ठेवींवरील तुमच्या व्याजातून $1 जुन्या करप्रणालीत वजा करता येतात$2. वार्षिकी आणि इतर उत्पन्न धरले जात नाही."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "जर ठेवींवरील तुमचे संपूर्ण व्याज $1 एकाच बँकेत असेल, तर ती बँक त्यावर 10% TDS ($2) कापते कारण ते ₹1 लाखापेक्षा जास्त आहे, जोपर्यंत तुम्ही Form 121 देत नाही. "
     "अनेक बँकांचे व्याज प्रत्येक बँकेत वेगळे मोजले जाते."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "जोपर्यंत प्रत्येक बँक, पोस्ट ऑफिस किंवा सहकारी बँकेत व्याज वर्षाला ₹1 लाख किंवा कमी राहते, तोपर्यंत ठेवींवरील तुमच्या $1 व्याजावर TDS कापला जात नाही."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "नवीन करप्रणालीत $1, जुन्यामध्ये $2, पेन्शनपेक्षा जास्त नाही"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 पर्यंत शून्य; सूट (rebate) $2 पर्यंतचे उत्पन्न करमुक्त करते"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ठेवी आणि SCSS च्या व्याजाच्या $1 पर्यंत"),
    (r"^Nil up to " + A + r" for your age$", "तुमच्या वयासाठी $1 पर्यंत शून्य"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 वर्षे वयात तुम्ही $2 गटात आहात: जुन्या करप्रणालीत उत्पन्नाचे पहिले $3 करमुक्त आहेत."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 वर्षे वयात तुम्ही $2 गटात आहात: जुन्या करप्रणालीत उत्पन्नाचे पहिले $3 फक्त रहिवाशांसाठी करमुक्त आहेत, म्हणून अनिवासींवर कर ₹2.5 लाखांपेक्षा जास्त उत्पन्नावर सुरू होतो."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ज्येष्ठ नागरिक म्हणून $1 साठी माझा कर: $3 करप्रणालीत $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, अॅन्युइटी किंवा भाडे",
    "Open if you have any other income":
        "दुसरे काही उत्पन्न असेल तर उघडा",
})
