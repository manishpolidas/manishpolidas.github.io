"""Marathi page mr/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "तुमचा नियोक्ता TDS वेगळ्या प्रकारे कापू शकतो."

PAGE = dict(
    name="ग्रॅच्युइटी कॅल्क्युलेटर",
    title=f"ग्रॅच्युइटी कॅल्क्युलेटर मराठीत, {Y} | {C.SITE_NAME}",
    desc="नोकरी सुरू केल्याची तारीख, शेवटचा कामाचा दिवस आणि पगार भरा: तुमची ग्रॅच्युइटी किती होते, तिच्यापैकी किती करमुक्त आहे आणि उरलेल्यावर किती कर लागेल.",
    blurb="नोकरी सोडल्यावर मिळणारी ग्रॅच्युइटी, तिचा करमुक्त भाग आणि उरलेल्यावर कर.",
    h1="ग्रॅच्युइटी कॅल्क्युलेटर",
    lede="नोकरी सुरू केल्याची तारीख, शेवटचा कामाचा दिवस आणि पगार भरा, आणि पाहा की तुमची ग्रॅच्युइटी किती असायला हवी, तुम्ही तिला पात्र झालात "
         "की नाही, तिच्यापैकी किती करमुक्त आहे आणि उरलेल्यावर किती कर लागेल.",
    small=f"कर {Y} चा आहे, आणि ग्रॅच्युइटीचा करपात्र भाग तुम्ही भरलेल्या पगाराच्या वर पगार म्हणून जोडला आहे. करमुक्त मर्यादा मूळ पगार आणि "
          "महागाई भत्त्यावरून (DA) निघते. कायदेशीर रक्कम कामगार संहितांच्या (labour codes) वेतनावरून निघते, जी जास्त असू शकते. " + SHORT,
    secs=[("ग्रॅच्युइटी कशी काढली जाते", [
        "नोकरी सुरू केल्याच्या तारखेपासून शेवटच्या कामाच्या दिवसापर्यंतची सेवा मोजा. सहा महिन्यांपेक्षा जास्त अपूर्ण वर्ष पूर्ण वर्ष धरले जाते; सहा महिने किंवा कमी सोडून दिले जाते.",
        "शेवटच्या महिन्याचे वेतन: मूळ पगार आणि महागाई भत्ता (DA). कामगार संहितांमध्ये, जर इतर भत्ते (HRA, विशेष भत्ता इत्यादी) एकूण पगाराच्या निम्म्यापेक्षा "
        "जास्त असतील, तर जास्तीचा भाग वेतनात परत जोडला जातो, म्हणजे वेतन एकूण पगाराच्या 50% पेक्षा कमी राहणार नाही.",
        "सूत्र: प्रत्येक वर्षासाठी 15 दिवसांचे वेतन, म्हणजे महिन्याचे वेतन × 15 ÷ 26 × सेवेची वर्षे. 26 हे महिन्यातील कामाचे दिवस आहेत.",
        "कायदेशीर कमाल मर्यादा ₹20 लाख आहे. नियोक्ता स्वतःच्या मर्जीने जास्त देऊ शकतो, पण संपूर्ण कारकिर्दीत ₹20 लाखांपेक्षा जास्त कोणतीही करसवलत नाही."]),
          ("कोण पात्र आहे", [
        "बहुतेक लोकांसाठी सलग पाच वर्षांची सेवा, जेव्हा तुम्ही राजीनामा देता, निवृत्त होता किंवा नोकरीवरून काढले जाता.",
        "ठराविक मुदतीचे (fixed-term) कर्मचारी एका वर्षानंतर पात्र आहेत: सामाजिक सुरक्षा संहिता, 2020 (21 नोव्हेंबर 2025 पासून लागू) त्यांना केलेल्या सेवेच्या प्रमाणात ग्रॅच्युइटी देते.",
        "मृत्यू किंवा अपंगत्व आल्यास कोणतीही किमान सेवा नाही: ग्रॅच्युइटी तुम्हाला किंवा तुमच्या नामनिर्देशित व्यक्तीला (nominee) मिळते.",
        "गंभीर गैरवर्तनासाठी बडतर्फ केल्यास ग्रॅच्युइटी कमी केली किंवा रोखली जाऊ शकते. हा कायदेशीर प्रश्न आहे; एखाद्या वकिलाला विचारा."]),
          ("कर कसा लागतो", [
        "सरकारी कर्मचारी: संपूर्ण ग्रॅच्युइटी करमुक्त.",
        "ग्रॅच्युइटी कायद्याच्या कक्षेत येणारा खासगी नियोक्ता: या तिन्हींपैकी सर्वात कमी रक्कम करमुक्त आहे: ₹20 लाख (संपूर्ण कारकिर्दीत), 15 ÷ 26 × शेवटच्या महिन्याचा मूळ पगार आणि DA × वर्षे, आणि तुम्हाला जे मिळाले ते.",
        "कक्षेबाहेरचा खासगी नियोक्ता: ₹20 लाख, मागील 10 महिन्यांच्या सरासरी मूळ पगार आणि DA चा निम्मा × पूर्ण केलेली वर्षे, आणि जे मिळाले ते, यांपैकी सर्वात कमी.",
        "करमुक्त भाग आयकर कायदा, 2025 च्या कलम 19 (जुने कलम 10(10)) नुसार दोन्ही करप्रणालींमध्ये पगारातून वजा होतो. उरलेला भाग तुमच्या स्लॅब दराने पगाराप्रमाणे करपात्र आहे. "
        "नोकरी चालू असताना मिळालेली ग्रॅच्युइटी पूर्ण करपात्र आहे."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "तुमची नोकरी",
    "Who is your employer": "तुमचा नियोक्ता कोण आहे",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "दुकाने, कारखाने, खाणी, मळे, बंदरे, रेल्वे आणि 10 किंवा जास्त कर्मचारी असलेल्या बहुतेक आस्थापना याच्या कक्षेत आहेत. खात्री नसेल तर पहिला पर्याय निवडा.",
    "A private employer covered by the gratuity law": "ग्रॅच्युइटी कायद्याच्या कक्षेत येणारा खासगी नियोक्ता",
    "A private employer not covered by it": "या कायद्याच्या कक्षेबाहेरचा खासगी नियोक्ता",
    "Government (central, state or local body)": "सरकारी (केंद्र, राज्य किंवा स्थानिक स्वराज्य संस्था)",
    "How your service ends": "तुमची सेवा कशी संपते",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "तुम्ही अजून नोकरीत असाल, तर फक्त मिळालेली ग्रॅच्युइटी भरायची आहे, “तुम्हाला प्रत्यक्षात किती मिळाले” खाली.",
    "Resignation, retirement or termination": "राजीनामा, निवृत्ती किंवा नोकरीवरून काढले जाणे",
    "A fixed-term contract ends": "ठराविक मुदतीचा (fixed-term) करार संपणे",
    "Death or disablement": "मृत्यू किंवा अपंगत्व",
    "Still working (paid during the job)": "अजून नोकरीत (नोकरी चालू असताना मिळालेली)",
    "Date you joined": "नोकरी सुरू केल्याची तारीख",
    "Your last working day": "तुमचा शेवटचा कामाचा दिवस",
    "The gratuity runs to the end of this day": "ग्रॅच्युइटी या दिवसाच्या अखेरपर्यंत मोजली जाते",
    "Your pay each month": "तुमचा महिन्याचा पगार",
    "Per month, in the last month you were paid": "महिन्याचा, ज्या शेवटच्या महिन्याचा पगार मिळाला",
    "Dearness allowance": "महागाई भत्ता (DA)",
    "Per month, if your pay has it": "महिन्याचा, जर तुमच्या पगारात असेल",
    "Total monthly pay, all allowances included": "महिन्याचा एकूण पगार, सर्व भत्ते धरून",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूळ पगार, DA, HRA, विशेष भत्ता, नियोक्त्याचा PF आणि इतर सर्व, कोणत्याही वजावटीपूर्वी. खालच्या 50% नियमासाठी.",
    "Apply the 50% rule of the labour codes": "कामगार संहितांचा (labour codes) 50% नियम लागू करा",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहितांमध्ये ग्रॅच्युइटी काढताना मूळ पगार आणि DA तुमच्या एकूण पगाराच्या किमान निम्मे असले पाहिजेत. फक्त मूळ पगार आणि DA घेण्यासाठी खूण काढा.",
    "Average monthly basic and DA of the last 10 months": "मागील 10 महिन्यांचा सरासरी मासिक मूळ पगार आणि DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "फक्त कायद्याच्या कक्षेबाहेरील नियोक्त्यांसाठी. या महिन्याचा मूळ पगार आणि DA घेण्यासाठी रिकामे ठेवा.",
    "What you actually received, and earlier gratuity": "तुम्हाला प्रत्यक्षात किती मिळाले, आणि आधीची ग्रॅच्युइटी",
    "Gratuity your employer paid or offered": "नियोक्त्याने दिलेली किंवा देऊ केलेली ग्रॅच्युइटी",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "इथे काढलेली रक्कम घेण्यासाठी रिकामे ठेवा. सरकारी कर्मचाऱ्यांनी ही नक्की भरावी.",
    "Gratuity already treated as tax-free earlier in your career": "कारकिर्दीत आधी करमुक्त धरलेली ग्रॅच्युइटी",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "आधीच्या नियोक्त्यांकडून. ₹20 लाखांची मर्यादा संपूर्ण कारकिर्दीसाठी आहे.",
    "Your tax this year": "या वर्षी तुमचा कर",
    "Your other salary this year": "या वर्षीचा तुमचा उरलेला पगार",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "या कर वर्षात सर्व नियोक्त्यांकडून एकूण पगार, प्रमाणित वजावटीपूर्वी, ग्रॅच्युइटी सोडून. ज्या महिन्यांत तुम्ही काम केले आहे त्यांचा पगारही जोडा.",
    "Over 60 or 80 changes the old regime only": "60 किंवा 80 पेक्षा जास्त वय फक्त जुन्या करप्रणालीतील कर बदलते",
    "Other income and deductions": "इतर उत्पन्न आणि वजावटी",
    "Interest, rent after 30%, and so on": "व्याज, 30% वजा केल्यानंतरचे भाडे, इत्यादी",
    "Deductions in the old regime": "जुन्या करप्रणालीतील वजावटी",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D आणि इतर; नवीन करप्रणालीत या धरल्या जात नाहीत",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D आणि इतर (आता कलम 123 ते 154); नवीन करप्रणालीत या धरल्या जात नाहीत",  # R62 section numbers: add-only
    "Work out your full and final settlement": "तुमचे फुल अँड फायनल सेटलमेंट (नोकरी सोडताना अंतिम हिशोब) काढा",
    "Leave encashment calculator": "रजा रोखीकरण (leave encashment) कॅल्क्युलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्रॅच्युइटी पाहण्यासाठी नोकरी सुरू केल्याची तारीख आणि शेवटचा दिवस भरा.",
    "Enter the date you joined and your last working day.": "नोकरी सुरू केल्याची तारीख आणि शेवटचा कामाचा दिवस भरा.",
    "Now enter your last working day to see your gratuity.": "आता ग्रॅच्युइटी पाहण्यासाठी तुमचा शेवटचा कामाचा दिवस भरा.",
    "Your last working day must be on or after the day you joined.": "शेवटचा कामाचा दिवस नोकरी सुरू केल्याच्या दिवशी किंवा त्यानंतरचा असला पाहिजे.",
    "Enter your monthly basic pay.": "तुमचा मासिक मूळ पगार भरा.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "नोकरी चालू असताना मिळालेली ग्रॅच्युइटी “तुम्हाला प्रत्यक्षात किती मिळाले” खाली भरा.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "तुम्हाला मिळालेली ग्रॅच्युइटी भरा. सरकारी ग्रॅच्युइटी तुमच्या सेवा नियमांनुसार ठरते, म्हणून हे पान ती काढू शकत नाही.",
    "Gratuity paid": "मिळालेली ग्रॅच्युइटी", "Gratuity received": "मिळालेली ग्रॅच्युइटी",
    "Tax-free": "करमुक्त", "Taxable": "करपात्र", "Extra tax this year": "या वर्षीचा जादा कर", "You keep": "तुमच्या हातात",
    "Your service": "तुमची सेवा", "Years counted": "मोजलेली वर्षे",
    "A part year over six months counts as a full year": "सहा महिन्यांपेक्षा जास्त अपूर्ण वर्ष पूर्ण वर्ष धरले जाते",
    "Completed years only": "फक्त पूर्ण केलेली वर्षे",
    "Monthly wages": "महिन्याचे वेतन (wages)", "Average monthly salary": "सरासरी मासिक पगार",
    "Last 10 months’ basic and DA": "मागील 10 महिन्यांचा मूळ पगार आणि DA",
    "Gratuity by the formula": "सूत्रानुसार ग्रॅच्युइटी",
    "Ceiling": "कमाल मर्यादा", "The legal ceiling is ₹20 lakh": "कायदेशीर कमाल मर्यादा ₹20 लाख आहे",
    "You have not qualified yet": "तुम्ही अजून पात्र झालेले नाही",
    "As above": "वरीलप्रमाणे", "The amount you entered": "तुम्ही भरलेली रक्कम", "As you entered it": "तुम्ही भरल्याप्रमाणे",
    "Limit for tax-free": "करमुक्ततेची मर्यादा", "₹20 lakh over your career": "संपूर्ण कारकिर्दीत ₹20 लाख",
    "Tax-free formula amount": "करमुक्त सूत्राची रक्कम",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूळ पगार आणि DA × वर्षे",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × सरासरी पगार × पूर्ण केलेली वर्षे",
    "Tax-free part": "करमुक्त भाग",
    "The least of the limit, the formula amount and the amount paid": "मर्यादा, सूत्राची रक्कम आणि मिळालेली रक्कम यांपैकी सर्वात कमी",
    "Taxable part": "करपात्र भाग", "Added to your salary": "तुमच्या पगारात जोडला जातो",
    "Extra tax": "जादा कर",
    "Tax with the gratuity less tax without it, cess included": "ग्रॅच्युइटीसह कर वजा ग्रॅच्युइटीशिवायचा कर, उपकरासह (cess)",
    "Your gratuity": "तुमची ग्रॅच्युइटी", "Tax-free part plus taxable part": "करमुक्त भाग अधिक करपात्र भाग",
    "No gratuity is due yet": "सध्या कोणतीही ग्रॅच्युइटी देय नाही",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारी कर्मचारी ग्रॅच्युइटीवर कोणत्याही करप्रणालीत कर भरत नाहीत.",
    "Tax on it": "यावर कर", "All of it for government staff": "सरकारी कर्मचाऱ्यांसाठी संपूर्ण",
    "None while you are still in the job": "नोकरी चालू असताना काहीही नाही", "All of it, added to your salary": "संपूर्ण, तुमच्या पगारात जोडली जाते",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“नोकरी चालू असताना मिळालेल्या ग्रॅच्युइटीवर कर लागतो.” म्हणून संपूर्ण रकमेवर पगाराप्रमाणे कर लागतो.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>अजून नोकरीत.</b> पाच वर्षांच्या सेवेची अट, 15 दिवसांचे सूत्र आणि ₹20 लाखांची मर्यादा नोकरी सोडल्यावर मिळालेल्या ग्रॅच्युइटीला लागू होतात, म्हणून इथे त्यांचा वापर केलेला नाही.",
    "Still in the job.": "अजून नोकरीत.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पाच वर्षांच्या सेवेची अट, 15 दिवसांचे सूत्र आणि ₹20 लाखांची मर्यादा नोकरी सोडल्यावर मिळालेल्या ग्रॅच्युइटीला लागू होतात, म्हणून इथे त्यांचा वापर केलेला नाही.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>ठराविक मुदतीचा करार.</b> सामाजिक सुरक्षा संहितेनुसार ग्रॅच्युइटी एका वर्षानंतर देय आहे, तुमच्या सेवेच्या प्रमाणात.",
    "Fixed-term contract.": "ठराविक मुदतीचा करार.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजिक सुरक्षा संहितेनुसार ग्रॅच्युइटी एका वर्षानंतर देय आहे, तुमच्या सेवेच्या प्रमाणात.",
    "The 50% rule.": "50% नियम.", "Ceiling.": "कमाल मर्यादा.",
    "less than a day": "एका दिवसापेक्षा कमी",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 वर्षे"),
    (r"^(\d+) days?$", "$1 दिवस"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 ते $2 पर्यंत, शेवटचा दिवस धरून"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "महिन्याचे वेतन × 15 ÷ 26 × $1 वर्षे"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "सरासरी मासिक पगार × 15 ÷ 30 × $1 पूर्ण केलेली वर्षे"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूळ पगार आणि DA $1 तुमच्या एकूण पगाराच्या निम्म्यापेक्षा कमी आहे, म्हणून वेतन $2 च्या 50% आहे"),
    (r"^You need (\d+) years of service for this kind of exit$", "अशा प्रकारे सेवा संपल्यास $1 वर्षांची सेवा लागते"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "संपूर्ण कारकिर्दीत ₹20 लाख, वजा आधी वापरलेले $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "तुमची ग्रॅच्युइटी: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "या ग्रॅच्युइटीच्या संपूर्ण $1$2$3 वर कर लागेल"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "तुमची $1$2$3 ची ग्रॅच्युइटी पूर्णपणे करमुक्त आहे"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "नोकरी चालू असताना मिळालेल्या ग्रॅच्युइटीचा कोणताही भाग करमुक्त नाही. ती तुमच्या पगारात जोडली जाते, आणि तिच्यावर सुमारे $1 कर लागतो."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 करमुक्त आहे आणि $2 वर कर लागेल, सुमारे $3. मोजलेली सेवा: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "पूर्णपणे करमुक्त आहे. मोजलेली सेवा: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "तुमची सेवा $1 ची आहे, आणि अशा प्रकारे सेवा संपल्यास $2 वर्षे लागतात. शेवटच्या दिवसापर्यंत सूत्रानुसार $3 झाले असते. तुम्ही जवळ आहात; HR ला विचारा की ते तुमची सेवा पाच वर्षे धरतात का."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "तुमची सेवा $1 ची आहे, आणि अशा प्रकारे सेवा संपल्यास $2 वर्षे लागतात. शेवटच्या दिवसापर्यंत सूत्रानुसार $3 झाले असते."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर म्हणजे करपात्र भागासह आणि त्याशिवाय तुमच्या $1 वरील करातील फरक, $2 करप्रणालीच्या दराने. " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर म्हणजे याच्यासह आणि याशिवाय तुमच्या $1 वरील करातील फरक, $2 करप्रणालीच्या दराने. " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नियम.</b> तुमचा मूळ पगार आणि DA एकूण पगाराच्या निम्म्यापेक्षा कमी आहे, म्हणून कामगार संहिता तुमचे वेतन वाढवून $1 करतात. "
     "तरीही करमुक्त भाग फक्त मूळ पगार आणि DA ($2) वरून मोजला जातो, म्हणून ग्रॅच्युइटीचे $3 करपात्र आहेत."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "तुमचा मूळ पगार आणि DA एकूण पगाराच्या निम्म्यापेक्षा कमी आहे, म्हणून कामगार संहिता तुमचे वेतन वाढवून $1 करतात. "
     "तरीही करमुक्त भाग फक्त मूळ पगार आणि DA ($2) वरून मोजला जातो, म्हणून ग्रॅच्युइटीचे $3 करपात्र आहेत."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>कमाल मर्यादा.</b> सूत्रानुसार $1 होतात, पण कायद्यात ग्रॅच्युइटी ₹20 लाखांपर्यंत मर्यादित आहे. नियोक्ता यापेक्षा जास्त जे देईल ते त्याच्या मर्जीने, आणि त्यावर कर लागतो."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्रानुसार $1 होतात, पण कायद्यात ग्रॅच्युइटी ₹20 लाखांपर्यंत मर्यादित आहे. नियोक्ता यापेक्षा जास्त जे देईल ते त्याच्या मर्जीने, आणि त्यावर कर लागतो."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "माझी ग्रॅच्युइटी $1 होते, त्यापैकी $2 करमुक्त आहे."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "नोकरी चालू असताना मिळालेली माझी ग्रॅच्युइटी $1 आहे, पूर्ण करपात्र."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>एका वर्षापेक्षा कमी काळाबाबत निश्चित नाही.</b> ठराविक मुदत संपल्यावर कलम 53 पाच वर्षांची अट काढते आणि एका वर्षाची किमान अट सांगत नाही. पण सरकारी प्रेस नोट म्हणतात की ग्रॅच्युइटी “एका वर्षाच्या सलग सेवेनंतर” सुरू होते. नियोक्ता नकार देऊ शकतो; कारण लेखी मागा.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "हे शेवटच्या तारखेपर्यंत चाललेल्या लेखी करारासाठी आहे. तुम्ही आधीच राजीनामा दिला असेल, तर पाच वर्षांची अट तरीही लागू शकते.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "अपूर्ण वर्ष कसे मोजायचे ते संहिता स्पष्ट सांगत नाही, म्हणून हा अंदाज समजा. या पानावर दाखवलेला कर मुख्य निकालावर आहे, या आकड्यावर नाही.",
    "Contract ended, death, still working, government job":
        "करार संपला, मृत्यू, अजून नोकरीत, सरकारी नोकरी",
    "DA and total pay. Can raise your gratuity":
        "DA आणि एकूण पगार. यामुळे ग्रॅच्युइटी वाढू शकते",
    "Salary, regime and age":
        "पगार, करप्रणाली आणि वय",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "एका वर्षापेक्षा कमी काळाबाबत निश्चित नाही. ठराविक मुदत संपल्यावर कलम 53 पाच वर्षांची अट काढते आणि एका वर्षाची किमान अट सांगत नाही. पण सरकारी प्रेस नोट म्हणतात की ग्रॅच्युइटी “एका वर्षाच्या सलग सेवेनंतर” सुरू होते. नियोक्ता नकार देऊ शकतो; कारण लेखी मागा.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवेच्या नेमक्या काळानुसार: सुमारे $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजिक सुरक्षा संहिता, 2020 सांगते की ठराविक मुदतीच्या कराराची ग्रॅच्युइटी “प्रमाणशीर आधारावर” दिली जाते: तुम्ही जितका काळ काम केले त्या प्रमाणात. नेमके $1 मोजल्यास: $2 × 15 ÷ 26 × $3 वर्षे = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचाऱ्याचा मृत्यू झाला असेल, तर सामाजिक सुरक्षा संहिता, 2020 सांगते की ग्रॅच्युइटी “प्रमाणशीर आधारावर” दिली जाते: जितका काळ काम केले त्या प्रमाणात. अपंगत्वासाठी ती असे सांगत नाही. नेमके $1 मोजल्यास: $2 × 15 ÷ 26 × $3 वर्षे = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जी $1 च्या कमाल मर्यादेपर्यंत मर्यादित आहे"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "या पानाचा मुख्य निकाल $1 दाखवतो, कारण तो फक्त पूर्ण वर्षे मोजतो."),
]
