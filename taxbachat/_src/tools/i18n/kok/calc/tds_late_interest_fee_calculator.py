"""Konkani page kok/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS उशिराचें व्याज आनी उशिराची फी",
    title=f"TDS उशिराचें व्याज आनी उशिराची फी कॅल्क्युलेटर, कोंकणींत | {C.SITE_NAME}",
    desc=f"TDS उशिरा कापलो, कापूंकूच ना वा उशिरा जमा केलो? {_R1} आनी {_R15} म्हयन्याचें व्याज आनी उशिरा भरिल्ल्या स्टेटमेंटाची "
         f"{_FEE} दिसाची फी, दर एका पावला सयत पळयात.",
    blurb=f"TDS उशिरा कापल्यार वा जमा केल्यार {_R1} आनी {_R15} म्हयन्याचें व्याज, आनी उशिरा भरिल्ल्या स्टेटमेंटाची {_FEE} दिसाची फी.",
    h1="TDS उशिराचें व्याज आनी उशिराची फी कॅल्क्युलेटर",
    lede="मालक, धंदो, भाड्याचेर TDS कापपी भाडेकार वा मालमत्ता विकतें घेवपी हांचे खातीर. TDS ची रकम, तो कापपाची तारीक, तुमी केन्ना कापलो आनी केन्ना जमा केलो, आनी स्टेटमेंट केन्ना भरलें तें घालात. उशिराच्या दर एका म्हयन्याचें व्याज आनी उशिराची फी पळयात, हिशोबाच्या दर एका पावला सयत.",
    small="1 एप्रील 2026 सावन देणें आशिल्ल्या TDS खातीर, आयकर कायदो, 2025 खाला, सरकारी कार्यालय नाशिल्ल्या पेमेंट करप्या खातीर. TDS ची एक रकम, एकाच फावटीं जमा. व्याज घाल्ल्या TDS रकमेचेर, लागींच्या रुपया मेरेन. हें एक कार्यपत्रक (worksheet): मागपाची रकम TRACES चेर TDS ची प्रक्रिया थारायता." + SHORT,
    secs=[("कितें लागता, आनी केन्ना सावन", [
        f"TDS कापूंक ना, वा उशिरा कापलो: कापपाची तारीक सावन कापिल्ल्या तारखे मेरेन, दर म्हयन्याचें वा म्हयन्याच्या भागाचें {_R1} व्याज "
        "(कलम 398(3)(a)(i), पोरनें 201(1A)(i)).",
        f"कापलो, पूण उशिरा जमा केलो: कापिल्ल्या तारखे सावन (जमाच्या निमण्या तारखे सावन न्हय) जमा केल्ल्या तारखे मेरेन, दर म्हयन्याचें वा म्हयन्याच्या "
        f"भागाचें {_R15} व्याज (कलम 398(3)(a)(ii), पोरनें 201(1A)(ii)).",
        f"स्टेटमेंट उशिरा भरलें: निमण्या तारखेच्या दुसऱ्या दिसा सावन भरिल्ल्या दिसा मेरेन दिसाक {_FEE}, स्टेटमेंटांतल्या TDS मेरेन मर्यादीत (कलम 427, पोरनें 234E).",
        "व्याज सादें व्याज. एकाच TDS चेर दोनूय भाग लागूं येतात. व्याज स्टेटमेंट भरचे आदीं भरपाक जाय (कलम 398(3)(b)), आनी फीय (कलम 427(2)(b))."]),
          ("वापरिल्ल्यो निमण्यो तारखो", [
        "जमा, Form 138, 140, 144: फुडल्या म्हयन्याच्या 7 तारखे मेरेन; मार्चांत कापिल्लो TDS 30 एप्रील मेरेन (आयकर नेम, 2026 चो नेम 218(2)).",
        "जमा आनी स्टेटमेंट, Form 141: कापणेचो म्हयनो सोंपल्या उपरांत 30 दिसां भितर (नेम 218(3) आनी 219(5)).",
        "तिमायेचें स्टेटमेंट, Form 138, 140, 144: 31 जुलय (एप्रील ते जून), 31 ऑक्टोबर (जुलय ते सप्टेंबर), 31 जानेवारी (ऑक्टोबर ते डिसेंबर), 31 मे (जानेवारी ते मार्च) (नेम 219(4)).",
        "उशिरा कापला जाल्यार जमा आनी स्टेटमेंटाच्यो तारखो तुमी खरेंच कापिल्ल्या म्हयन्या सावन चलतात; केन्नाच कापूंक ना जाल्यार TDS देणें जाल्ल्या म्हयन्या सावन. तुमच्या स्टेटमेंटाची निमणी तारीक वेगळी आशिल्ली, जशी वाडयल्ली, जाल्यार ती घालात."]),
          ("म्हयने कशे मेजतात", [
        "म्हयन्याचो भाग म्हळ्यार पुराय म्हयनो: कलम 398(3)(a) त “every month or part of a month” बरयलां, आनी नेम 269(b) त “any fraction of a month shall be deemed to be a full month”.",
        "खंयचो म्हयनो, तें मजकूर थारायना. एका वाचपांत मुदत जांकां शिवता ते सगळे कॅलेंडर म्हयने मेजतात: 31 मे दिसा देणें, 1 जून दिसा कापलो जाल्यार 2 म्हयने. दुसऱ्या वाचपांत सुरवातेच्या तारखे सावन म्हयने मेजतात: 31 मे ते 1 जून 1 म्हयनो. हें पान, तुमी दुसरें वेंचनात जाल्यार, कॅलेंडर म्हयने घेता, आनी दुसऱ्या वाचपाचो निकालूय दाखयता. तुमच्या अकाउंटंटा कडेन वा TRACES च्या डिफॉल्ट सारांशा कडेन तपासून पळयात.",
        "पुराय आंकडो: नेम 269(c) “payable by the assessee” व्याजा खातीर रकम ₹100 च्या पटींत सकयल करता. TDS ची प्रक्रिया पेमेंट करप्याक हो लागू करता काय ना तें निश्चीत ना, देखून पान सगळ्या रकमेचेर हिशोब करता आनी वेगळो आसल्यार पुराय केल्लो आंकडो टिपेंत दाखयता.",
        "स्टेटमेंट उशिरा भरल्यार कर मूल्यांकन अधिकारी (Assessing Officer) ₹10,000 ते ₹1,00,000 मेरेन दंडूय लावंक शकता (कलम 461, पोरनें 271H); TDS, फी आनी व्याज भरून निमण्या तारखे उपरांत एका म्हयन्या भितर स्टेटमेंट भरल्यार उशिराचो दंड ना.",
        "1 एप्रील 2026 आदीं देणें आशिल्ल्या TDS क (पेमेंट वा क्रेडिट, जें पयलीं जालें, 31 मार्च 2026 वा ताचे आदीं) 1961 चो कायदो लागू (कलमां 201(1A) आनी 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "शिविल्ले कॅलेंडर म्हयने", "months from the start date": "सुरवातेच्या तारखे सावन म्हयने",
    "calendar months": "कॅलेंडर म्हयन्यां", "months counted from the start date": "सुरवातेच्या तारखे सावन मेजिल्ल्या म्हयन्यां",
    "for deducting late": "उशिरा कापल्याचें", "for not deducting": "कापूंक नाशिल्ल्याचें", "for depositing late": "उशिरा जमा केल्ल्याचें",
    "late fee": "उशिराची फी",
    ", the date you deducted it": " (तुमी कापलो तो दीस)", ", the date you deposited it": " (तुमी जमा केलो तो दीस)",
    ", the date of the payee’s return (398(3)(c))": " (पावप्याच्या रिटर्नाची तारीक, 398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS ची रकम",
    "The tax that should have been deducted on this payment": "ह्या पेमेंटाचेर जितलो कर कापूंक जाय आशिल्लो",
    "Date it should have been deducted": "कापपाची आशिल्ली तारीक",
    "The date you paid or credited the amount, whichever came first": "तुमी रकम दिली वा खात्यांत घाली तो दीस, जें पयलीं जालें",
    "Did you deduct it?": "तुमी कापलो काय?", "Yes, late": "हय, उशिरा", "Yes, on time": "हय, वेळार", "No, not deducted": "ना, कापूंक ना",
    "Date you actually deducted it": "तुमी खरेंच कापलो तो दीस", "Only if you deducted it late": "फकत तुमी उशिरा कापलो जाल्यार",
    "Date you deposited it": "तुमी जमा केलो तो दीस", "Or the day you plan to deposit it": "वा जमा करपाचें थारायलां तो दीस",
    "The statement": "स्टेटमेंट", "Statement or return": "स्टेटमेंट वा रिटर्न",
    "This also sets the deposit due date": "हाचे वयल्यानूच जमाची निमणी तारीक थारता",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: तिमायेचें स्टेटमेंट, निवासींक पेमेंट (पोरनो 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: तिमायेचें स्टेटमेंट, पगार (पोरनो 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: तिमायेचें स्टेटमेंट, अनिवासींक पेमेंट (पोरनो 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: चलन-सह-स्टेटमेंट, व्यक्तीचें भाडें वा मालमत्ता खरेदी, 194M पेमेंट, क्रिप्टो",
    "Due date of the statement": "स्टेटमेंटाची निमणी तारीक",
    "Blank: worked out from the Rules for the quarter or month of deduction": "रितें: कापणेच्या तिमाये वा म्हयन्या वयल्यान नेमां प्रमाण काडटात",
    "Date you filed it": "तुमी भरलें तो दीस",
    "Or the day you plan to file it. Blank: no late fee is worked out": "वा भरपाचें थारायलां तो दीस. रितें: उशिराची फी काडना",
    "TDS in the whole statement": "सगळ्या स्टेटमेंटांतलो TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "फी हाचे परस चड जावंक शकना. रितें: वयली TDS रकम",
    "Counting months, and the payee’s own return": "म्हयने कशे मेजचे, आनी पावप्याचो स्वताचो रिटर्न",
    "Count part of a month as": "म्हयन्याचो भाग कसो मेजचो",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "कायदो “every month or part of a month” सांगता, पूण खंयचो म्हयनो तें न्हय. कॅलेंडर म्हयन्यांनी तितलेंच वा चड जाता.",
    "Each calendar month touched": "शिविल्लो दर एक कॅलेंडर म्हयनो", "Months from the start date": "सुरवातेच्या तारखे सावन म्हयने",
    "Payee filed their return on": "पावप्यान रिटर्न ह्या दिसा भरलो",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "फकत तुमी कापूंक ना, आनी पावप्यान रिटर्न भरून हें उत्पन्न मेजलें आनी कर भरलो, आनी अकाउंटंट Form 149 त ताचें प्रमाणपत्र दिता जाल्यार",
    "Interest and fee on this TDS": "ह्या TDS चेर व्याज आनी फी",
    "Keep a TDS ledger for the year": "वर्साचें TDS खातें दवरात", "Check the TDS rate and limit": "TDS चो दर आनी मर्यादा पळयात",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "दर लोड जावंक नात. पान परत उगडात.",
    "Enter the TDS amount and the date it should have been deducted.": "TDS ची रकम आनी तो कापपाची तारीक घालात.",
    "The TDS amount can’t be below zero.": "TDS ची रकम शून्या परस उणी आसूंक शकना.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS कापपाची तारीक घालात: तुमी रकम दिली वा खात्यांत घाली तो दीस, जें पयलीं जालें.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "तुमी खरेंच TDS कापलो ती तारीक घालात, वा “हय, वेळार” वा “ना, कापूंक ना” वेंचात.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "कापिल्ली तारीक कापपाच्या तारखे आदीं आसूंक शकना. आदींच कापला जाल्यार “हय, वेळार” वेंचात.",
    "Enter the date you deposited the TDS, or the day you plan to.": "तुमी TDS जमा केलो तो दीस, वा जमा करपाचें थारायलां तो दीस, घालात.",
    "The deposit date can’t be before the date you deducted the TDS.": "जमाची तारीक TDS कापिल्ल्या तारखे आदीं आसूंक शकना.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "जमाची तारीक TDS कापपाच्या तारखे आदीं आसूंक शकना.",
    "No interest or fee <em>on these dates</em>": "<em>ह्या तारखांचेर</em> व्याज वा फी ना",
    "No interest or fee on these dates": "ह्या तारखांचेर व्याज वा फी ना",
    "No interest or fee on these dates.": "ह्या तारखांचेर व्याज वा फी ना.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS वेळार कापलो आनी जमा केलो, आनी स्टेटमेंट निमण्या तारखे मेरेन भरलें.",
    "TDS deducted and deposited on time.": "TDS वेळार कापलो आनी जमा केलो.",
    "Late statement fee": "उशिरा भरिल्ल्या स्टेटमेंटाची फी", "Days late": "कितले दीस उशीर", "Not entered": "घालूंक ना",
    "Deposit was due by": "जमाची निमणी तारीक", "Statement was due by": "स्टेटमेंटाची निमणी तारीक",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "स्टेटमेंट भरचे आदीं व्याज भरात (कलम 398(3)(b)). उशिराची फी पळोवंक भरपाची तारीक घालात.",
    "Should have been deducted on": "ह्या दिसा कापपाक जाय आशिल्लो", "The date of payment or credit, whichever came first": "पेमेंट वा क्रेडिटाची तारीक, जी पयलीं आसा ती",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "उशिरा कापल्याचें व्याज, 398(3)(a)(i), पोरनें 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "कापूंक नाशिल्ल्याचें व्याज, 398(3)(a)(i), पोरनें 201(1A)",
    "Deducted on time, so nothing is charged": "वेळार कापलो, देखून कांयच लागना",
    "Deposit due date": "जमाची निमणी तारीक",
    "The 7th of the next month after you deducted it (rule 218)": "तुमी कापिल्ल्या म्हयन्याच्या फुडल्या म्हयन्याची 7 तारीक (नेम 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS देणें जाल्ल्या म्हयन्याच्या फुडल्या म्हयन्याची 7 तारीक (नेम 218)",
    "30 April, for March after you deducted it (rule 218)": "मार्चांत कापिल्ल्या TDS खातीर 30 एप्रील (नेम 218)",
    "30 April, for March after the TDS fell due (rule 218)": "मार्चांत देणें आशिल्ल्या TDS खातीर 30 एप्रील (नेम 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "तुमी कापिल्लो म्हयनो सोंपल्या उपरांत 30 दीस (नेम 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS देणें जाल्लो म्हयनो सोंपल्या उपरांत 30 दीस (नेम 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "उशिरा जमा केल्ल्याचें व्याज, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "उशिरा जमा केल्ल्याचें व्याज, 398(3)(a)(ii), पोरनें 201(1A)",
    "Nothing was deducted, so this part does not apply": "कांयच कापूंक ना, देखून हो भाग लागू जायना",
    "Statement due date": "स्टेटमेंटाची निमणी तारीक",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: म्हयनो सोंपल्या उपरांत 30 दीस (नेम 219(5))",
    "Late fee, section 427, old 234E": "उशिराची फी, कलम 427, पोरनें 234E",
    "Enter the date you filed or plan to file to work it out": "ही काडपाक भरिल्ली, वा भरपाचें थारायल्या, तारीक घालात",
    "Interest and fee in all": "एकूण व्याज आनी फी",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% पावप्याच्या रिटर्ना मेरेन फकत तुमकां चुकपी (in default) मानूंक ना जाल्यारूच चलता: पावप्यान उत्पन्न मेजलें, कर भरलो, आनी अकाउंटंट Form 149 त ताचें प्रमाणपत्र दिता (कलम 398(2)).",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "कायदो 1% कर “is deducted” त्या तारखे मेरेन चलयता. जंय केन्नाच कापूंक ना, थंय आमी जमा केल्ल्या तारखे मेरेन मेजतात. हें वाचप निश्चीत ना; पावप्यान रिटर्न भरून कर फारीक केला जाल्यार, पावप्याच्या रिटर्नाचो पर्यायी खण पळयात.",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "स्टेटमेंटाची तारीक TDS देणें जाल्ल्या म्हयन्या सावन चलता. तुमचें स्टेटमेंट हेर तारखे मेरेन देणें आशिल्लें जाल्यार ती घालात.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "व्याज आनी फी: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. म्हयने मेजपाची पद्दत: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 आनी $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "उशिरा कापप, म्हयन्याक $1"),
    (r"^Depositing late, " + RATE + r" a month$", "उशिरा जमा करप, म्हयन्याक $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>दंडाचो धोको.</b> $1 उपरांत एका म्हयन्या परस चड तेंपान भरलें, देखून कर मूल्यांकन अधिकारी (Assessing Officer) $2 ते $3 मेरेन दंडूय लावंक शकता (कलम 461, पोरनें 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>उशिराचो दंड ना</b>, जर TDS, फी आनी व्याज भरचे आदीं फारीक केले आनी तुमी $1 मेरेन भरलें जाल्यार (कलम 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 सावन $2$3 मेरेन: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 दिसा जमा केलो, निमण्या तारखे मेरेन, देखून कांयच लागना"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 दिसा जमा केलो, निमण्या तारखे उपरांत, देखून व्याज कापिल्ल्या तारखे $2 सावन चलता: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: तिमायेची निमणी तारीक (नेम 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 दिसा भरलें, निमण्या तारखे मेरेन, देखून फी ना"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 सावन $2 मेरेन: $3 × $4 = $5, कापपा सारक्या करा मेरेन मर्यादीत $6"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 सावन $2 मेरेन: $3 × $4 = $5, $6 च्या मर्यादे भितर"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>मेजपाची दुसरी पद्दत.</b> $1 प्रमाण व्याज $3 बदला $2 जाता ($4), एकूण $5. कायदो खंयचो म्हयनो म्हळ्यार तें सांगना."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 चेर $1, $4 चेर $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 चेर $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS पयलीं $1 मेरेन सकयल पुराय केलो जाल्यार (नेम 269(c); TDS च्या व्याजा खातीर निश्चीत ना), व्याज $2 जाता."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "जमा आनी स्टेटमेंटाच्यो तारखो $1 सावन चलतात, तुमी कापिल्लो म्हयनो. त्या पेमेंटाचें स्टेटमेंट हेर तारखे मेरेन देणें आशिल्लें जाल्यार ती घालात."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "सगळ्या स्टेटमेंटांतलो TDS ह्या TDS परस उणो आसूंक शकना, देखून मर्यादा $1."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "हें आयकर कायदो, 2025 खाला $1 सावन देणें आशिल्ल्या TDS खातीर. जंय पेमेंट वा क्रेडिट 31 मार्च 2026 वा ताचे आदीं जालें, थंय 1961 चो कायदो लागू (कलमां 201(1A) आनी 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS उशिराचें व्याज आनी फी: $1 (उशिरा कापल्याचें $2, उशिरा जमा केल्ल्याचें $3, उशिराची फी $4). TaxBachat चेर काडलें; सल्लो न्हय."),
]
