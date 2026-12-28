"""Konkani page kok/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "तुमचो मालक TDS वेगळ्या तरेन काडूं शकता."

PAGE = dict(
    name="ग्रॅच्युइटी कॅल्क्युलेटर",
    title=f"ग्रॅच्युइटी कॅल्क्युलेटर कोंकणींत, {Y} | {C.SITE_NAME}",
    desc="नोकरी सुरू केल्ली तारीक, निमणो कामाचो दीस आनी पगार घालात: तुमची ग्रॅच्युइटी कितली जाता, तातूंतली कितली करमुक्त आनी उरिल्ल्याचेर कितलो कर लागतलो.",
    blurb="नोकरी सोडटना मेळपी ग्रॅच्युइटी, ताचो करमुक्त भाग आनी उरिल्ल्याचेर कर.",
    h1="ग्रॅच्युइटी कॅल्क्युलेटर",
    lede="नोकरी सुरू केल्ली तारीक, निमणो कामाचो दीस आनी पगार घालात, आनी तुमची ग्रॅच्युइटी कितली जावंक जाय, तुमी ताका पात्र जाल्यात वा ना, तातूंतली कितली करमुक्त आनी उरिल्ल्याचेर कितलो कर लागतलो तें पळयात.",
    small=f"कर {Y} चो, आनी ग्रॅच्युइटीचो कर लागपी भाग तुमी घाल्ल्या पगाराच्या वयर पगार म्हूण जोडला. करमुक्त मर्यादा मूळ पगार आनी "
          "म्हारगाय भत्त्या (DA) वयल्यान काडटात. कायद्या प्रमाण रकम कामगार संहितांच्या (labour codes) मजुरे वयल्यान काडटात, जी चड आसूं येता. " + SHORT,
    secs=[("ग्रॅच्युइटी कशी काडटात", [
        "नोकरी सुरू केल्ल्या तारखे सावन निमण्या कामाच्या दिसा मेरेनची सेवा मेजात. स म्हयन्यां परस चड आशिल्लें अपुरें वर्स पुराय वर्स म्हूण मेजतात; स म्हयने वा उणें सोडून दितात.",
        "निमण्या म्हयन्याची मजुरी: मूळ पगार आनी म्हारगाय भत्तो (DA). कामगार संहितांनी, हेर भत्ते (HRA, खाशेलो भत्तो आदी) एकूण पगाराच्या अर्द्या परस चड आसल्यार, चड आशिल्लो भाग परत मजुरेंत जोडटात, मजुरी एकूण पगाराच्या 50% परस उणी जावंक फावना म्हूण.",
        "सूत्र: दर एका वर्सा खातीर 15 दिसांची मजुरी, म्हळ्यार म्हयन्याची मजुरी × 15 ÷ 26 × सेवेचीं वर्सां. 26 म्हळ्यार म्हयन्यांतले कामाचे दीस.",
        "कायद्या प्रमाण चडांत चड मर्यादा ₹20 लाख. मालक आपल्या खुशेन चड दिवंक शकता, पूण पुराय करियरांत ₹20 लाखां वयर कराची सूट ना."]),
          ("कोण पात्र", [
        "चडशा लोकां खातीर सलग पांच वर्सांची सेवा, जेन्ना तुमी राजीनामो दितात, निवृत्त जातात वा नोकरेंतल्यान काडटात.",
        "थारायिल्ल्या मुदतीचे (fixed-term) कामगार एका वर्सा उपरांत पात्र: सामाजीक सुरक्षा संहिता, 2020 (21 नोव्हेंबर 2025 सावन लागू) तांकां केल्ल्या सेवेच्या प्रमाणांत ग्रॅच्युइटी दिता.",
        "मरण वा अपंगपण आयल्यार उण्यांत उणी सेवा गरजेची ना: ग्रॅच्युइटी तुमकां वा तुमच्या नामनिर्देशीत व्यक्तीक (nominee) मेळटा.",
        "गंभीर गैरवर्तणुकेखातीर काडून उडयल्यार ग्रॅच्युइटी उणी वा आडावंक येता. हो कायद्याचो प्रस्न; वकिलाक विचारात."]),
          ("कर कसो लागता", [
        "सरकारी कामगार: सगळी ग्रॅच्युइटी करमुक्त.",
        "ग्रॅच्युइटी कायद्याच्या कक्षेंत येवपी खाजगी मालक: ह्या तिगांतलें सगळ्यांत उणें करमुक्त: ₹20 लाख (पुराय करियरांत), 15 ÷ 26 × निमण्या म्हयन्याचो मूळ पगार आनी DA × वर्सां, आनी तुमकां मेळिल्लें.",
        "कक्षे भायलो खाजगी मालक: ₹20 लाख, निमण्या 10 म्हयन्यांच्या सरासरी मूळ पगार आनी DA चें अर्दें × पुराय केल्लीं वर्सां, आनी मेळिल्लें, हांतलें सगळ्यांत उणें.",
        "करमुक्त भाग आयकर कायदो, 2025 च्या कलम 19 (पोरनें कलम 10(10)) प्रमाण दोनूय पद्दतींनी पगारांतल्यान वजा जाता. उरिल्ल्याचेर तुमच्या स्लॅब दरांनी पगारा भशेन कर लागता. नोकरी चालू आसतना मेळिल्ल्या ग्रॅच्युइटीचेर सगळ्याचेर कर लागता."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "तुमची नोकरी",
    "Who is your employer": "तुमचो मालक कोण",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "दुकानां, कारखाने, खणी, मळे, बंदरां, रेल्वे आनी 10 वा चड कामगार आशिल्लीं चडशीं आस्थापनां हाच्या कक्षेंत येतात. खात्री नासल्यार पयलो पर्याय वेंचात.",
    "A private employer covered by the gratuity law": "ग्रॅच्युइटी कायद्याच्या कक्षेंत येवपी खाजगी मालक",
    "A private employer not covered by it": "ह्या कायद्याच्या कक्षे भायलो खाजगी मालक",
    "Government (central, state or local body)": "सरकारी (केंद्र, राज्य वा स्थानीक संस्था)",
    "How your service ends": "तुमची सेवा कशी सोंपता",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "तुमी अजून नोकरेंत आसल्यार, फकत मेळिल्ली ग्रॅच्युइटी घालची, “तुमकां खरेंच कितें मेळ्ळें” हाचे सकयल.",
    "Resignation, retirement or termination": "राजीनामो, निवृत्ती वा नोकरेंतल्यान काडप",
    "A fixed-term contract ends": "थारायिल्ल्या मुदतीचो (fixed-term) करार सोंपप",
    "Death or disablement": "मरण वा अपंगपण",
    "Still working (paid during the job)": "अजून नोकरेंत (नोकरी चालू आसतना मेळिल्ली)",
    "Date you joined": "नोकरी सुरू केल्ली तारीक",
    "Your last working day": "तुमचो निमणो कामाचो दीस",
    "The gratuity runs to the end of this day": "ग्रॅच्युइटी ह्या दिसाच्या शेवटा मेरेन मेजतात",
    "Your pay each month": "तुमचो म्हयन्याचो पगार",
    "Per month, in the last month you were paid": "म्हयन्याचो, निमण्या पगार मेळिल्ल्या म्हयन्याचो",
    "Dearness allowance": "म्हारगाय भत्तो (DA)",
    "Per month, if your pay has it": "म्हयन्याचो, तुमच्या पगारांत आसल्यार",
    "Total monthly pay, all allowances included": "म्हयन्याचो एकूण पगार, सगळे भत्ते धरून",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूळ पगार, DA, HRA, खाशेलो भत्तो, मालकाचो PF आनी हेर सगळें, खंयचीय वजावट करचे आदीं. सकयल्या 50% नेमा खातीर.",
    "Apply the 50% rule of the labour codes": "कामगार संहितांचो (labour codes) 50% नेम लागू करात",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहितां प्रमाण ग्रॅच्युइटी काडटना मूळ पगार आनी DA तुमच्या एकूण पगाराच्या उण्यांत उणे अर्दे आसूंक जाय. फकत मूळ पगार आनी DA घेवंक खूण काडात.",
    "Average monthly basic and DA of the last 10 months": "निमण्या 10 म्हयन्यांचो सरासरी म्हयन्याचो मूळ पगार आनी DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "फकत कायद्याच्या कक्षे भायल्या मालकां खातीर. ह्या म्हयन्याचो मूळ पगार आनी DA घेवंक रितें दवरात.",
    "What you actually received, and earlier gratuity": "तुमकां खरेंच कितें मेळ्ळें, आनी आदली ग्रॅच्युइटी",
    "Gratuity your employer paid or offered": "मालकान दिल्ली वा दिवंक सांगिल्ली ग्रॅच्युइटी",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "हांगा काडिल्ली रकम घेवंक रितें दवरात. सरकारी कामगारांनी ही खंडीत घालची.",
    "Gratuity already treated as tax-free earlier in your career": "करियरांत आदीं करमुक्त मानिल्ली ग्रॅच्युइटी",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "आदल्या मालकां कडल्यान. ₹20 लाखांची मर्यादा पुराय करियरा खातीर.",
    "Your tax this year": "ह्या वर्सा तुमचो कर",
    "Your other salary this year": "ह्या वर्सा तुमचो हेर पगार",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ह्या कर वर्सांत सगळ्या मालकां कडल्यान एकूण पगार, प्रमाणीत वजावटी आदीं, ग्रॅच्युइटी सोडून. तुमी काम केल्ल्या म्हयन्यांचो पगारूय जोडात.",
    "Over 60 or 80 changes the old regime only": "60 वा 80 परस चड पिराय फकत पोरणे पद्दतींतलो कर बदलता",
    "Other income and deductions": "हेर उत्पन्न आनी वजावटी",
    "Interest, rent after 30%, and so on": "व्याज, 30% वजा केल्या उपरांतचें भाडें, आदी",
    "Deductions in the old regime": "पोरणे पद्दतींतल्यो वजावटी",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D आनी हेर; नव्या पद्दतींत तीं मेजनात",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D आनी हेर (आतां कलम 123 ते 154); नव्या पद्दतींत तीं मेजनात",  # R62 section numbers: add-only
    "Work out your full and final settlement": "तुमचें फुल अँड फायनल सेटलमेंट (नोकरी सोडटना निमणो हिशोब) काडात",
    "Leave encashment calculator": "रजा रोखीकरण (leave encashment) कॅल्क्युलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्रॅच्युइटी पळोवंक नोकरी सुरू केल्ली तारीक आनी निमणो दीस घालात.",
    "Enter the date you joined and your last working day.": "नोकरी सुरू केल्ली तारीक आनी निमणो कामाचो दीस घालात.",
    "Now enter your last working day to see your gratuity.": "आतां ग्रॅच्युइटी पळोवंक तुमचो निमणो कामाचो दीस घालात.",
    "Your last working day must be on or after the day you joined.": "निमणो कामाचो दीस नोकरी सुरू केल्ल्या दिसा वा ते उपरांतचो आसूंक जाय.",
    "Enter your monthly basic pay.": "तुमचो म्हयन्याचो मूळ पगार घालात.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "नोकरी चालू आसतना मेळिल्ली ग्रॅच्युइटी “तुमकां खरेंच कितें मेळ्ळें” हाचे सकयल घालात.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "तुमकां मेळिल्ली ग्रॅच्युइटी घालात. सरकारी ग्रॅच्युइटी तुमच्या सेवा नेमां प्रमाण थारता, देखून हें पान ती काडूंक शकना.",
    "Gratuity paid": "मेळिल्ली ग्रॅच्युइटी", "Gratuity received": "मेळिल्ली ग्रॅच्युइटी",
    "Tax-free": "करमुक्त", "Taxable": "कर लागपी", "Extra tax this year": "ह्या वर्साचो चड कर", "You keep": "तुमच्या हातांत",
    "Your service": "तुमची सेवा", "Years counted": "मेजिल्लीं वर्सां",
    "A part year over six months counts as a full year": "स म्हयन्यां परस चड आशिल्लें अपुरें वर्स पुराय वर्स म्हूण मेजतात",
    "Completed years only": "फकत पुराय केल्लीं वर्सां",
    "Monthly wages": "म्हयन्याची मजुरी (wages)", "Average monthly salary": "सरासरी म्हयन्याचो पगार",
    "Last 10 months’ basic and DA": "निमण्या 10 म्हयन्यांचो मूळ पगार आनी DA",
    "Gratuity by the formula": "सूत्रा प्रमाण ग्रॅच्युइटी",
    "Ceiling": "चडांत चड मर्यादा", "The legal ceiling is ₹20 lakh": "कायद्या प्रमाण चडांत चड मर्यादा ₹20 लाख",
    "You have not qualified yet": "तुमी अजून पात्र जावंक नात",
    "As above": "वयर आसा तशें", "The amount you entered": "तुमी घाल्ली रकम", "As you entered it": "तुमी घाल्ला तशें",
    "Limit for tax-free": "करमुक्ताची मर्यादा", "₹20 lakh over your career": "पुराय करियरांत ₹20 लाख",
    "Tax-free formula amount": "करमुक्त सूत्राची रकम",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूळ पगार आनी DA × वर्सां",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × सरासरी पगार × पुराय केल्लीं वर्सां",
    "Tax-free part": "करमुक्त भाग",
    "The least of the limit, the formula amount and the amount paid": "मर्यादा, सूत्राची रकम आनी मेळिल्ली रकम हांतली सगळ्यांत उणी",
    "Taxable part": "कर लागपी भाग", "Added to your salary": "तुमच्या पगारांत जोडटा",
    "Extra tax": "चड कर",
    "Tax with the gratuity less tax without it, cess included": "ग्रॅच्युइटी धरून कर वजा ती बगर कर, उपकर (cess) धरून",
    "Your gratuity": "तुमची ग्रॅच्युइटी", "Tax-free part plus taxable part": "करमुक्त भाग आनी कर लागपी भाग मेळून",
    "No gratuity is due yet": "अजून कसलीच ग्रॅच्युइटी देणें ना",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारी कामगार ग्रॅच्युइटीचेर खंयच्याच पद्दतींत कर भरनात.",
    "Tax on it": "ताचेर कर", "All of it for government staff": "सरकारी कामगारां खातीर सगळी",
    "None while you are still in the job": "नोकरी चालू आसतना कांयच ना", "All of it, added to your salary": "सगळी, तुमच्या पगारांत जोडटा",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“नोकरी चालू आसतना मेळिल्ल्या ग्रॅच्युइटीचेर कर लागता.” देखून सगळ्या रकमेचेर पगारा भशेन कर लागता.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>अजून नोकरेंत.</b> पांच वर्सांच्या सेवेची अट, 15 दिसांचें सूत्र आनी ₹20 लाखांची मर्यादा नोकरी सोडटना मेळपी ग्रॅच्युइटीक लागू जातात, देखून हांगा तांचो वापर केल्लो ना.",
    "Still in the job.": "अजून नोकरेंत.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पांच वर्सांच्या सेवेची अट, 15 दिसांचें सूत्र आनी ₹20 लाखांची मर्यादा नोकरी सोडटना मेळपी ग्रॅच्युइटीक लागू जातात, देखून हांगा तांचो वापर केल्लो ना.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>थारायिल्ल्या मुदतीचो करार.</b> सामाजीक सुरक्षा संहिते प्रमाण ग्रॅच्युइटी एका वर्सा उपरांत देणें, तुमच्या सेवेच्या प्रमाणांत.",
    "Fixed-term contract.": "थारायिल्ल्या मुदतीचो करार.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजीक सुरक्षा संहिते प्रमाण ग्रॅच्युइटी एका वर्सा उपरांत देणें, तुमच्या सेवेच्या प्रमाणांत.",
    "The 50% rule.": "50% नेम.", "Ceiling.": "चडांत चड मर्यादा.",
    "less than a day": "एका दिसा परस उणें",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 वर्सां"),
    (r"^(\d+) days?$", "$1 दीस"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 सावन $2 मेरेन, निमणो दीस धरून"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "म्हयन्याची मजुरी × 15 ÷ 26 × $1 वर्सां"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "सरासरी म्हयन्याचो पगार × 15 ÷ 30 × $1 पुराय केल्लीं वर्सां"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूळ पगार आनी DA $1 तुमच्या एकूण पगाराच्या अर्द्या परस उणो आसा, देखून मजुरी $2 चे 50%"),
    (r"^You need (\d+) years of service for this kind of exit$", "अशे तरेन सेवा सोंपल्यार $1 वर्सांची सेवा जाय"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "पुराय करियरांत ₹20 लाख, वजा आदीं वापरिल्ले $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "तुमची ग्रॅच्युइटी: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ह्या ग्रॅच्युइटीच्या सगळ्या $1$2$3 चेर कर लागतलो"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "तुमची $1$2$3 ची ग्रॅच्युइटी पुराय करमुक्त आसा"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "नोकरी चालू आसतना मेळिल्ल्या ग्रॅच्युइटीचो खंयचोच भाग करमुक्त ना. ती तुमच्या पगारांत जोडटा, आनी ताचेर सुमार $1 कर लागता."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 करमुक्त आसा आनी $2 चेर कर लागतलो, सुमार $3. मेजिल्ली सेवा: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "सगळी करमुक्त आसा. मेजिल्ली सेवा: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "तुमची सेवा $1 ची आसा, आनी अशे तरेन सेवा सोंपल्यार $2 वर्सां जाय. निमण्या दिसा मेरेन सूत्रा प्रमाण $3 जाताले. तुमी लागीं आसात; तुमची सेवा पांच वर्सां म्हूण मेजतात काय तें HR क विचारात."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "तुमची सेवा $1 ची आसा, आनी अशे तरेन सेवा सोंपल्यार $2 वर्सां जाय. निमण्या दिसा मेरेन सूत्रा प्रमाण $3 जाताले."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर म्हळ्यार कर लागपी भाग धरून आनी ताचे बगर तुमच्या $1 च्या करांतलो फरक, $2 पद्दतीच्या दरांनी." + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर म्हळ्यार ही धरून आनी हिचे बगर तुमच्या $1 च्या करांतलो फरक, $2 पद्दतीच्या दरांनी." + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नेम.</b> तुमचो मूळ पगार आनी DA एकूण पगाराच्या अर्द्या परस उणो आसा, देखून कामगार संहिता तुमची मजुरी वाडोवन $1 करतात. तरी लेगीत करमुक्त भाग फकत मूळ पगार आनी DA ($2) वयल्यान मेजतात, देखून ग्रॅच्युइटीच्या $3 चेर कर लागता."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "तुमचो मूळ पगार आनी DA एकूण पगाराच्या अर्द्या परस उणो आसा, देखून कामगार संहिता तुमची मजुरी वाडोवन $1 करतात. तरी लेगीत करमुक्त भाग फकत मूळ पगार आनी DA ($2) वयल्यान मेजतात, देखून ग्रॅच्युइटीच्या $3 चेर कर लागता."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>चडांत चड मर्यादा.</b> सूत्रा प्रमाण $1 जातात, पूण कायद्यांत ग्रॅच्युइटी ₹20 लाखां मेरेन मर्यादीत आसा. मालक हाचे वयर जें दिता तें ताच्या खुशेन, आनी ताचेर कर लागता."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्रा प्रमाण $1 जातात, पूण कायद्यांत ग्रॅच्युइटी ₹20 लाखां मेरेन मर्यादीत आसा. मालक हाचे वयर जें दिता तें ताच्या खुशेन, आनी ताचेर कर लागता."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "म्हजी ग्रॅच्युइटी $1 जाता, तातूंतली $2 करमुक्त."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "नोकरी चालू आसतना मेळिल्ली म्हजी ग्रॅच्युइटी $1, सगळ्याचेर कर लागता."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>एका वर्सा परस उण्या काळाची गजाल थारूंक ना.</b> थारायिल्ली मुदत सोंपतकच कलम 53 पांच वर्सांची अट काडटा आनी एका वर्साची उण्यांत उणी मुदत सांगना. पूण सरकारी प्रेस नोट म्हणटात की ग्रॅच्युइटी “एका वर्साच्या अखंड सेवे उपरांत” सुरू जाता. मालक न्हयकारूं शकता; कारण बरोवन मागात.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "हें निमण्या तारखे मेरेन चलिल्ल्या बरयल्ल्या करारा खातीर. तुमी आदींच राजीनामो दिला जाल्यार, पांच वर्सांची अट तरीय लागूं शकता.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "अपुरें वर्स कशें मेजप तें संहिता स्पश्ट सांगना, देखून हो अदमास मानात. ह्या पानार दाखयिल्लो कर मुखेल निकालाचेर आसा, ह्या आंकड्याचेर न्हय.",
    "Contract ended, death, still working, government job":
        "करार सोंपलो, मरण, अजून नोकरेंत, सरकारी नोकरी",
    "DA and total pay. Can raise your gratuity":
        "DA आनी एकूण पगार. हाका लागून ग्रॅच्युइटी वाडूंक शकता",
    "Salary, regime and age":
        "पगार, पद्दत आनी पिराय",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "एका वर्सा परस उण्या काळाची गजाल थारूंक ना. थारायिल्ली मुदत सोंपतकच कलम 53 पांच वर्सांची अट काडटा आनी एका वर्साची उण्यांत उणी मुदत सांगना. पूण सरकारी प्रेस नोट म्हणटात की ग्रॅच्युइटी “एका वर्साच्या अखंड सेवे उपरांत” सुरू जाता. मालक न्हयकारूं शकता; कारण बरोवन मागात.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवेच्या खऱ्या काळा प्रमाण: अदमासान $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजीक सुरक्षा संहिता, 2020 सांगता की थारायिल्ल्या मुदतीच्या कराराची ग्रॅच्युइटी “प्रमाणशीर आदाराचेर” दितात: तुमी जितलो काळ काम केलें त्या प्रमाणांत. बरोबर $1 मेजल्यार: $2 × 15 ÷ 26 × $3 वर्सां = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचाऱ्याक मरण आयलां जाल्यार, सामाजीक सुरक्षा संहिता, 2020 सांगता की ग्रॅच्युइटी “प्रमाणशीर आदाराचेर” दितात: जितलो काळ काम केलें त्या प्रमाणांत. अपंगत्वा खातीर ती अशें सांगना. बरोबर $1 मेजल्यार: $2 × 15 ÷ 26 × $3 वर्सां = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जी $1 च्या चडांत चड मर्यादे मेरेन मर्यादित आसा"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ह्या पानाचो मुखेल निकाल $1 दाखयता, कारण तो फकत पुराय वर्सां मेजता."),
]
