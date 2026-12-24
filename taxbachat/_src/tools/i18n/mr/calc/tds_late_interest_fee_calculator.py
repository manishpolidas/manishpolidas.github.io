"""Marathi page mr/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS विलंबाचे व्याज आणि विलंब शुल्क",
    title=f"TDS विलंबाचे व्याज आणि विलंब शुल्क कॅल्क्युलेटर, मराठीत | {C.SITE_NAME}",
    desc=f"TDS उशिरा कापला, कापलाच नाही किंवा उशिरा जमा केला? {_R1} आणि {_R15} दरमहा व्याज आणि उशिरा भरलेल्या स्टेटमेंटचे "
         f"{_FEE} रोजचे शुल्क, प्रत्येक टप्प्यासह पाहा.",
    blurb=f"TDS उशिरा कापल्यास किंवा जमा केल्यास {_R1} आणि {_R15} दरमहा व्याज, आणि उशिरा भरलेल्या स्टेटमेंटचे {_FEE} रोजचे शुल्क.",
    h1="TDS विलंबाचे व्याज आणि विलंब शुल्क कॅल्क्युलेटर",
    lede="नियोक्ता, व्यवसाय, भाड्यावर TDS कापणारा भाडेकरू किंवा मालमत्ता खरेदी करणाऱ्यासाठी. TDS ची रक्कम, तो कापायची तारीख, "
         "तुम्ही केव्हा कापला आणि केव्हा जमा केला, आणि स्टेटमेंट केव्हा भरले, हे भरा. विलंबाच्या प्रत्येक महिन्याचे व्याज आणि विलंब शुल्क पाहा, हिशोबाच्या "
         "प्रत्येक टप्प्यासह.",
    small="1 एप्रिल 2026 पासून देय TDS साठी, आयकर कायदा, 2025 अंतर्गत, सरकारी कार्यालय नसलेल्या भरणाऱ्यासाठी. TDS ची एक "
          "रक्कम, एकाच वेळी जमा. व्याज भरलेल्या TDS रकमेवर, जवळच्या रुपयापर्यंत. हे एक कार्यपत्रक (worksheet) आहे: मागितली जाणारी "
          "रक्कम TRACES वरील TDS प्रक्रिया ठरवते. " + SHORT,
    secs=[("काय लागते, आणि केव्हापासून", [
        f"TDS कापला नाही, किंवा उशिरा कापला: जी तारीख कापायची होती तिथपासून कापल्याच्या तारखेपर्यंत, प्रत्येक महिन्यासाठी किंवा महिन्याच्या भागासाठी {_R1} व्याज "
        "(कलम 398(3)(a)(i), जुने 201(1A)(i)).",
        f"कापला, पण उशिरा जमा केला: कापल्याच्या तारखेपासून (जमेच्या शेवटच्या तारखेपासून नाही) जमा केल्याच्या तारखेपर्यंत, प्रत्येक महिन्यासाठी किंवा महिन्याच्या "
        f"भागासाठी {_R15} व्याज (कलम 398(3)(a)(ii), जुने 201(1A)(ii)).",
        f"स्टेटमेंट उशिरा भरले: शेवटच्या तारखेच्या दुसऱ्या दिवसापासून भरण्याच्या दिवसापर्यंत {_FEE} प्रतिदिन, स्टेटमेंटमधील TDS पर्यंत मर्यादित (कलम 427, जुने 234E).",
        "व्याज साधे व्याज आहे. एकाच TDS वर दोन्ही भाग लागू शकतात. व्याज स्टेटमेंट भरण्यापूर्वी भरावे लागते (कलम 398(3)(b)), "
        "आणि शुल्कही (कलम 427(2)(b))."]),
          ("वापरलेल्या शेवटच्या तारखा", [
        "जमा, Form 138, 140, 144: पुढच्या महिन्याच्या 7 तारखेपर्यंत; मार्चमध्ये कापलेला TDS 30 एप्रिलपर्यंत (आयकर नियम, 2026 चा नियम 218(2)).",
        "जमा आणि स्टेटमेंट, Form 141: कपातीचा महिना संपल्यापासून 30 दिवसांच्या आत (नियम 218(3) आणि 219(5)).",
        "तिमाही स्टेटमेंट, Form 138, 140, 144: 31 जुलै (एप्रिल ते जून), 31 ऑक्टोबर (जुलै ते सप्टेंबर), 31 जानेवारी (ऑक्टोबर ते "
        "डिसेंबर), 31 मे (जानेवारी ते मार्च) (नियम 219(4)).",
        "उशिरा कापला असेल तर जमा आणि स्टेटमेंटच्या तारखा तुम्ही प्रत्यक्ष ज्या महिन्यात कापला त्या महिन्यापासून चालतात; कधीच कापला नसेल तर त्या महिन्यापासून "
        "ज्यात TDS देय होता. तुमच्या स्टेटमेंटची शेवटची तारीख वेगळी असेल, उदा. वाढवलेली, तर ती भरा."]),
          ("महिने कसे मोजले जातात", [
        "महिन्याचा भाग म्हणजे पूर्ण महिना: कलम 398(3)(a) मध्ये “every month or part of a month” लिहिले आहे, आणि नियम 269(b) मध्ये “any "
        "fraction of a month shall be deemed to be a full month”.",
        "कोणता महिना, हे मजकूर ठरवत नाही. एका अर्थानुसार कालावधी ज्या कॅलेंडर महिन्यांना स्पर्श करतो ते सर्व मोजले जातात: 31 मे रोजी देय, "
        "1 जूनला कापला तर 2 महिने. दुसऱ्या अर्थानुसार सुरुवातीच्या तारखेपासून महिने मोजले जातात: 31 मे ते 1 जून 1 महिना. हे पान कॅलेंडर महिने "
        "घेते, जोपर्यंत तुम्ही दुसरा पर्याय निवडत नाही, आणि दुसऱ्या अर्थाचा निकालही दाखवते. तुमच्या अकाउंटंटकडून किंवा TRACES च्या डिफॉल्ट सारांशावरून "
        "तपासून घ्या.",
        "पूर्णांकन: नियम 269(c) “payable by the assessee” व्याजासाठी रक्कम खालच्या ₹100 च्या पटीत आणतो. TDS ची प्रक्रिया "
        "भरणाऱ्यावर हे लागू करते की नाही, हे निश्चित नाही, म्हणून पान पूर्ण रकमेवर हिशोब करते आणि वेगळा असल्यास पूर्णांकित "
        "आकडा टिपेत दाखवते.",
        "स्टेटमेंट उशिरा भरल्यास कर निर्धारण अधिकारी (Assessing Officer) ₹10,000 ते ₹1,00,000 पर्यंत दंडही लावू शकतो "
        "(कलम 461, जुने 271H); TDS, शुल्क आणि व्याज भरून शेवटच्या तारखेपासून एका महिन्याच्या आत स्टेटमेंट भरले तर विलंबाचा दंड "
        "नाही.",
        "1 एप्रिल 2026 पूर्वी देय TDS वर (भरणा किंवा क्रेडिट, जे आधी असेल, 31 मार्च 2026 रोजी किंवा त्यापूर्वी) 1961 चा कायदा लागू आहे "
        "(कलमे 201(1A) आणि 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "स्पर्श केलेले कॅलेंडर महिने", "months from the start date": "सुरुवातीच्या तारखेपासून मोजलेले महिने",
    "calendar months": "कॅलेंडर महिने", "months counted from the start date": "सुरुवातीच्या तारखेपासून मोजलेले महिने",
    "for deducting late": "उशिरा कापल्याचे", "for not deducting": "न कापल्याचे", "for depositing late": "उशिरा जमा केल्याचे",
    "late fee": "विलंब शुल्क",
    ", the date you deducted it": " (ज्या दिवशी तुम्ही कापला)", ", the date you deposited it": " (ज्या दिवशी तुम्ही जमा केला)",
    ", the date of the payee’s return (398(3)(c))": " (प्राप्तकर्त्याच्या रिटर्नची तारीख, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS ची रक्कम",
    "The tax that should have been deducted on this payment": "या भरण्यावर जितका कर कापायला हवा होता",
    "Date it should have been deducted": "जी तारीख कापायचा होता",
    "The date you paid or credited the amount, whichever came first": "ज्या दिवशी तुम्ही रक्कम दिली किंवा खात्यात जमा केली, जे आधी झाले",
    "Did you deduct it?": "तुम्ही कापला का?", "Yes, late": "होय, उशिरा", "Yes, on time": "होय, वेळेवर", "No, not deducted": "नाही, कापला नाही",
    "Date you actually deducted it": "ज्या दिवशी तुम्ही प्रत्यक्ष कापला", "Only if you deducted it late": "फक्त तेव्हा, जेव्हा तुम्ही उशिरा कापला",
    "Date you deposited it": "ज्या दिवशी तुम्ही जमा केला", "Or the day you plan to deposit it": "किंवा ज्या दिवशी जमा करायचा विचार आहे",
    "The statement": "स्टेटमेंट", "Statement or return": "स्टेटमेंट किंवा रिटर्न",
    "This also sets the deposit due date": "यावरूनच जमेची शेवटची तारीखही ठरते",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: तिमाही स्टेटमेंट, रहिवाशांना भरणा (जुना 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: तिमाही स्टेटमेंट, पगार (जुना 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: तिमाही स्टेटमेंट, अनिवासींना भरणा (जुना 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चलन-सह-विवरण, व्यक्तीचे भाडे किंवा मालमत्ता खरेदी, 194M भरणा, क्रिप्टो",
    "Due date of the statement": "स्टेटमेंटची शेवटची तारीख",
    "Blank: worked out from the Rules for the quarter or month of deduction": "रिकामे ठेवल्यास कपातीच्या तिमाहीवरून किंवा महिन्यावरून, नियमांनुसार काढली जाते",
    "Date you filed it": "ज्या दिवशी तुम्ही भरले",
    "Or the day you plan to file it. Blank: no late fee is worked out": "किंवा ज्या दिवशी भरायचा विचार आहे. रिकामे ठेवल्यास विलंब शुल्क काढले जात नाही",
    "TDS in the whole statement": "संपूर्ण स्टेटमेंटचा TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "शुल्क यापेक्षा जास्त असू शकत नाही. रिकामे ठेवल्यास वरची TDS रक्कम",
    "Counting months, and the payee’s own return": "महिने कसे मोजायचे, आणि प्राप्तकर्त्याचे स्वतःचे रिटर्न",
    "Count part of a month as": "महिन्याचा भाग कसा मोजायचा",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "कायदा “every month or part of a month” म्हणतो, पण कोणता महिना हे नाही. कॅलेंडर महिन्यांनी तितकेच किंवा जास्त होते.",
    "Each calendar month touched": "स्पर्श केलेला प्रत्येक कॅलेंडर महिना", "Months from the start date": "सुरुवातीच्या तारखेपासून महिने",
    "Payee filed their return on": "प्राप्तकर्त्याने रिटर्न या दिवशी भरले",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "फक्त तेव्हा, जेव्हा तुम्ही कापला नाही, आणि प्राप्तकर्त्याने रिटर्न भरून हे उत्पन्न दाखवले आणि कर भरला, आणि अकाउंटंट Form 149 मध्ये तसे प्रमाणपत्र देतो",
    "Interest and fee on this TDS": "या TDS वर व्याज आणि शुल्क",
    "Keep a TDS ledger for the year": "वर्षभराचे TDS खाते ठेवा", "Check the TDS rate and limit": "TDS चा दर आणि मर्यादा पाहा",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दर लोड झाले नाहीत. पान पुन्हा उघडा.",
    "Enter the TDS amount and the date it should have been deducted.": "TDS ची रक्कम आणि तो कापायची तारीख भरा.",
    "The TDS amount can’t be below zero.": "TDS ची रक्कम शून्यापेक्षा कमी असू शकत नाही.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS कापायची तारीख भरा: ज्या दिवशी तुम्ही रक्कम दिली किंवा खात्यात जमा केली, जे आधी झाले.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "ज्या दिवशी तुम्ही प्रत्यक्ष TDS कापला ती तारीख भरा, किंवा “होय, वेळेवर” किंवा “नाही, कापला नाही” निवडा.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "कापल्याची तारीख कापायच्या तारखेपूर्वीची असू शकत नाही. आधीच कापला असेल तर “होय, वेळेवर” निवडा.",
    "Enter the date you deposited the TDS, or the day you plan to.": "ज्या दिवशी तुम्ही TDS जमा केला, किंवा ज्या दिवशी जमा करायचा विचार आहे, ती भरा.",
    "The deposit date can’t be before the date you deducted the TDS.": "जमेची तारीख TDS कापल्याच्या तारखेपूर्वीची असू शकत नाही.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जमेची तारीख TDS कापायच्या तारखेपूर्वीची असू शकत नाही.",
    "No interest or fee <em>on these dates</em>": "<em>या तारखांवर</em> कोणतेही व्याज किंवा शुल्क नाही",
    "No interest or fee on these dates": "या तारखांवर कोणतेही व्याज किंवा शुल्क नाही",
    "No interest or fee on these dates.": "या तारखांवर कोणतेही व्याज किंवा शुल्क नाही.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS वेळेवर कापला आणि जमा केला, आणि स्टेटमेंट शेवटच्या तारखेपर्यंत भरले.",
    "TDS deducted and deposited on time.": "TDS वेळेवर कापला आणि जमा केला.",
    "Late statement fee": "उशिरा भरलेल्या स्टेटमेंटचे शुल्क", "Days late": "किती दिवस उशीर", "Not entered": "भरलेले नाही",
    "Deposit was due by": "जमेची शेवटची तारीख", "Statement was due by": "स्टेटमेंटची शेवटची तारीख",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "स्टेटमेंट भरण्यापूर्वी व्याज भरा (कलम 398(3)(b)). विलंब शुल्क पाहण्यासाठी भरण्याची तारीख भरा.",
    "Should have been deducted on": "या दिवशी कापायचा होता", "The date of payment or credit, whichever came first": "भरण्याची किंवा क्रेडिटची तारीख, जी आधी असेल",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "उशिरा कापल्याचे व्याज, 398(3)(a)(i), जुने 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "न कापल्याचे व्याज, 398(3)(a)(i), जुने 201(1A)",
    "Deducted on time, so nothing is charged": "वेळेवर कापला, म्हणून काहीही लागत नाही",
    "Deposit due date": "जमेची शेवटची तारीख",
    "The 7th of the next month after you deducted it (rule 218)": "ज्या महिन्यात तुम्ही कापला, त्याच्या पुढच्या महिन्याची 7 तारीख (नियम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "ज्या महिन्यात TDS देय होता, त्याच्या पुढच्या महिन्याची 7 तारीख (नियम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्चमध्ये कापलेल्या TDS साठी 30 एप्रिल (नियम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्चमध्ये देय TDS साठी 30 एप्रिल (नियम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "ज्या महिन्यात तुम्ही कापला, तो संपल्यापासून 30 दिवस (नियम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "ज्या महिन्यात TDS देय होता, तो संपल्यापासून 30 दिवस (नियम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "उशिरा जमा केल्याचे व्याज, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "उशिरा जमा केल्याचे व्याज, 398(3)(a)(ii), जुने 201(1A)",
    "Nothing was deducted, so this part does not apply": "काहीच कापले नाही, म्हणून हा भाग लागू नाही",
    "Statement due date": "स्टेटमेंटची शेवटची तारीख",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: महिना संपल्यापासून 30 दिवस (नियम 219(5))",
    "Late fee, section 427, old 234E": "विलंब शुल्क, कलम 427, जुने 234E",
    "Enter the date you filed or plan to file to work it out": "हे काढण्यासाठी भरण्याची तारीख, किंवा ज्या दिवशी भरायचा विचार आहे, ती भरा",
    "Interest and fee in all": "एकूण व्याज आणि शुल्क",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% प्राप्तकर्त्याच्या रिटर्नपर्यंतच चालते जेव्हा तुम्हाला कसूरदार (in default) मानले जात नाही: प्राप्तकर्त्याने उत्पन्न दाखवले, कर भरला, आणि अकाउंटंट "
        "Form 149 मध्ये तसे प्रमाणपत्र देतो (कलम 398(2)).",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "कायदा 1% त्या तारखेपर्यंत चालवतो जेव्हा कर “is deducted”. जिथे कधीच कापला नाही, तिथे आम्ही जमेच्या तारखेपर्यंत मोजतो. हा अर्थ "
        "निश्चित नाही; प्राप्तकर्त्याने रिटर्न भरून कर भरला असेल, तर प्राप्तकर्त्याच्या रिटर्नचा पर्यायी कप्पा पाहा.",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "स्टेटमेंटची तारीख TDS ज्या महिन्यात देय होता त्या महिन्यापासून चालते. तुमचे स्टेटमेंट दुसऱ्या तारखेपर्यंत देय होते, तर ती भरा.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "व्याज आणि शुल्क: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. महिने मोजण्याची पद्धत: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 आणि $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "उशिरा कापणे, $1 महिना"),
    (r"^Depositing late, " + RATE + r" a month$", "उशिरा जमा करणे, $1 महिना"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>दंडाचा धोका.</b> $1 नंतर एका महिन्यापेक्षा जास्त काळाने भरले, म्हणून कर निर्धारण अधिकारी (Assessing Officer) $2 ते $3 पर्यंत दंडही "
     "लावू शकतो (कलम 461, जुने 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>विलंबाचा कोणताही दंड नाही</b>, जर TDS, शुल्क आणि व्याज भरण्यापूर्वी चुकते केले आणि तुम्ही $1 पर्यंत भरले (कलम 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 ते $2$3 पर्यंत: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 रोजी जमा केला, शेवटच्या तारखेपर्यंत, म्हणून काहीही लागत नाही"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 रोजी जमा केला, शेवटच्या तारखेनंतर, म्हणून व्याज कापल्याच्या तारखेपासून $2 चालते: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: तिमाहीची शेवटची तारीख (नियम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 रोजी भरले, शेवटच्या तारखेपर्यंत, म्हणून कोणतेही शुल्क नाही"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 ते $2 पर्यंत: $3 × $4 = $5, कापायच्या कर $6 पर्यंत मर्यादित"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 ते $2 पर्यंत: $3 × $4 = $5, $6 च्या मर्यादेत"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>मोजण्याची दुसरी पद्धत.</b> $1 ने व्याज $3 ऐवजी $2 होते ($4), एकूण $5. कोणता महिना अभिप्रेत आहे हे कायदा सांगत नाही."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 वर $1, $4 वर $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 वर $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "जर TDS आधी $1 पर्यंत खाली पूर्णांकित केला (नियम 269(c); TDS च्या व्याजासाठी निश्चित नाही), तर व्याज $2 होते."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जमा आणि स्टेटमेंटच्या तारखा $1 पासून चालतात, ज्या महिन्यात तुम्ही कापला. त्या भरण्याचे स्टेटमेंट दुसऱ्या तारखेपर्यंत देय होते, तर ती भरा."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "संपूर्ण स्टेटमेंटचा TDS या TDS पेक्षा कमी असू शकत नाही, म्हणून मर्यादा $1 आहे."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "हे आयकर कायदा, 2025 अंतर्गत $1 पासून देय TDS साठी आहे. जिथे भरणा किंवा क्रेडिट 31 मार्च 2026 रोजी किंवा त्यापूर्वी झाले, तिथे 1961 चा कायदा लागू आहे (कलमे 201(1A) आणि 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS विलंबाचे व्याज आणि शुल्क: $1 (उशिरा कापल्याचे $2, उशिरा जमा केल्याचे $3, विलंब शुल्क $4). TaxBachat वर काढले; सल्ला नाही."),
]
