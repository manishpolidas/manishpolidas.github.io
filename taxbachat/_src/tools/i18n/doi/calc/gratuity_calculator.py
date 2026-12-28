"""Dogri page doi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "तुंदा नियोक्ता TDS बक्खरा चाल्ली थमां कट्टी सकदा ऐ।"

PAGE = dict(
    name="ग्रेच्युटी कैलकुलेटर",
    title=f"ग्रेच्युटी कैलकुलेटर डोगरी च, {Y} | {C.SITE_NAME}",
    desc="नौकरी शुरू करने दी तरीक, आखरी कार्य-दिवस ते तनखाह पाओ: तुंदी ग्रेच्युटी किन्नी बनदी ऐ, उस च थमां किन्नी टैक्स-मुक्त ऐ ते बाकी पर किन्ना टैक्स लग्गग।",
    blurb="नौकरी छोड़ने पर मिलने आह्ली ग्रेच्युटी, उसदा टैक्स-मुक्त हिस्सा ते बाकी पर टैक्स।",
    h1="ग्रेच्युटी कैलकुलेटर",
    lede="नौकरी शुरू करने दी तरीक, आखरी कार्य-दिवस ते तनखाह पाओ, ते दिक्खो जे तुंदी ग्रेच्युटी किन्नी होनी चाहिदा, तुस इसदे हकदार होए "
         "जां नेईं, इस च थमां किन्नी टैक्स-मुक्त ऐ ते बाकी पर किन्ना टैक्स लग्गग।",
    small=f"टैक्स {Y} दा ऐ, ते ग्रेच्युटी दा टैक्स जोग हिस्सा तुंदे पाए तनखाह दे उप्पर तनखाह मन्नियै जोड़ेआ गेआ ऐ। टैक्स-मुक्त सीमा मूल तनखाह ते "
          "महंगाई भत्ते (DA) थमां निकलदी ऐ। कानूनी रकम श्रम संहिताएं (labour codes) दी मजदूरी थमां निकलदी ऐ, जेह्ड़ा मता होई सकदी ऐ। " + SHORT,
    secs=[("ग्रेच्युटी कियां निकलदी ऐ", [
        "नौकरी शुरू करने दी तरीक थमां आखरी कार्य-दिवस तगर दी सेवा गिनो। छे म्हीने शा मता दा अधूरा साल पूरा साल गिनेआ जंदा ऐ; छे म्हीने जां घट्ट छोड़ी दित्ता जंदा ऐ।",
        "आखरी म्हीने दी मजदूरी: मूल तनखाह ते महंगाई भत्ता (DA)। श्रम संहिताएं च, जेकर बाकी भत्ते (HRA, विशेष भत्ता वगैरह) कुल तनखाह दे अद्धे थमां "
        "मता होन, तां मता हिस्सा मजदूरी च वापस जोड़ेआ जंदा ऐ, तां जे मजदूरी कुल तनखाह दे 50% शा घट्ट नेईं होऐ।",
        "सूत्र: हर साल आस्तै 15 दिन दी मजदूरी, यानी म्हीने दी मजदूरी × 15 ÷ 26 × सेवा दे साल। 26 म्हीने दे कार्य-दिवस न।",
        "कानूनी अधिकतम सीमा ₹20 लाख ऐ। नियोक्ता अपनी मर्जी शा मता देई सकदा ऐ, पर पूरे करियर च ₹20 लाख शा उप्पर कोई टैक्स-छूट नेईं।"]),
          ("केह्ड़ा हकदार ऐ", [
        "मते सारे लोकें आस्तै लगातार पंज साल दी सेवा, जदूं तुस इस्तीफा देओ, सेवानिवृत्त होन जां नौकरी थमां कड्ढे जाओ।",
        "तय अवधि (fixed-term) दे कर्मचारी इक साल बाद हकदार न: सामाजिक सुरक्षा संहिता, 2020 (21 नवंबर 2025 थमां लागू) उनेंगी कीती गेई सेवा दे अनुपात च ग्रेच्युटी दिंदी ऐ।",
        "मृत्यु जां अपंगता पर कोई न्यूनतम सेवा नेईं: ग्रेच्युटी तुसें गी जां तुंदे नामित व्यक्ति (nominee) गी मिलदी ऐ।",
        "गंभीर दुराचार आस्तै बर्खास्तगी पर ग्रेच्युटी घटाई जां रोकी जाई सकदी ऐ। एह् कानूनी सुआल ऐ; कुसै वकील थमां पुच्छो।"]),
          ("टैक्स कियां लगदा ऐ", [
        "सरकारी कर्मचारी: पूरी ग्रेच्युटी टैक्स-मुक्त।",
        "ग्रेच्युटी कानून दे दायरे च औने आह्ला निजी नियोक्ता: इनें त्रौनें च सारें शा घट्ट टैक्स-मुक्त ऐ: ₹20 लाख (पूरे करियर च), 15 ÷ 26 × आखरी म्हीने दी मूल तनखाह ते DA × साल, ते जेह्ड़ा तुसें गी मिलेआ।",
        "दायरे थमां बाह्र दा निजी नियोक्ता: ₹20 लाख, पिछले 10 म्हीनें दे औसत मूल तनखाह ते DA दा अद्धा × पूरे कीते साल, ते जेह्ड़ा मिलेआ, इंदे च सारें शा घट्ट।",
        "टैक्स-मुक्त हिस्सा इन्कम टैक्स अधिनियम, 2025 दी धारा 19 (परानी धारा 10(10)) च दौनें व्यवस्थाएं च तनखाह थमां घटदा ऐ। बाकी तुंदी स्लैब दरें पर तनखाह आंह्गर टैक्स जोग ऐ। "
        "नौकरी दे दौरान मिली ग्रेच्युटी पूरी टैक्स जोग ऐ।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "तुंदी नौकरी",
    "Who is your employer": "तुंदा नियोक्ता केह्ड़ा ऐ",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "दुकानां, कारखाने, खदानां, बागान, बंदरगाह, रेलवे ते 10 जां मता कर्मचारियें आह्ले मते सारे प्रतिष्ठान इसदे दायरे च न। पक्का नेईं होऐ तां पैह्ला विकल्प चुनो।",
    "A private employer covered by the gratuity law": "ग्रेच्युटी कानून दे दायरे च औने आह्ला निजी नियोक्ता",
    "A private employer not covered by it": "इस कानून दे दायरे थमां बाह्र दा निजी नियोक्ता",
    "Government (central, state or local body)": "सरकारी (केंद्र, राज्य जां स्थानीय निकाय)",
    "How your service ends": "तुंदी सेवा कियां खत्म होंदी ऐ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "जेकर तुस अजें नौकरी च ओ, तां सिर्फ मिली ग्रेच्युटी पानी ऐ, “तुसें गी असल च किन्ना मिलेआ” दे थल्लै।",
    "Resignation, retirement or termination": "इस्तीफा, सेवानिवृत्ति जां नौकरी थमां कड्ढेआ जाना",
    "A fixed-term contract ends": "तय अवधि (fixed-term) दा अनुबंध खत्म होना",
    "Death or disablement": "मृत्यु जां अपंगता",
    "Still working (paid during the job)": "अजें नौकरी च (नौकरी दे दौरान मिली)",
    "Date you joined": "नौकरी शुरू करने दी तरीक",
    "Your last working day": "तुंदा आखरी कार्य-दिवस",
    "The gratuity runs to the end of this day": "ग्रेच्युटी इस दिन दे अंत तगर गिनी जंदी ऐ",
    "Your pay each month": "तुंदा म्हीने दी तनखाह",
    "Per month, in the last month you were paid": "म्हीने दा, जिस आखरी म्हीने दी तनखाह मिलेआ",
    "Dearness allowance": "महंगाई भत्ता (DA)",
    "Per month, if your pay has it": "म्हीने दा, जेकर तुंदे तनखाह च ऐ",
    "Total monthly pay, all allowances included": "म्हीने दी कुल तनखाह, सारे भत्ते मलाइयै",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूल तनखाह, DA, HRA, विशेष भत्ता, नियोक्ता दा PF ते बाकी सब, कुसै कटौती शा पैह्लें। थल्लै दे 50% नियम आस्तै।",
    "Apply the 50% rule of the labour codes": "श्रम संहिताएं (labour codes) दा 50% नियम लागू करो",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहिताएं च ग्रेच्युटी कड्ढदे समां मूल तनखाह ते DA तुंदे कुल तनखाह दा घट्टोघट्ट अद्धा होने चाहिदा। सिर्फ मूल तनखाह ते DA लैने आस्तै निशान हटाओ।",
    "Average monthly basic and DA of the last 10 months": "पिछले 10 म्हीनें दा औसत मासिक मूल तनखाह ते DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "सिर्फ कानून दे दायरे थमां बाह्र दे नियोक्ताएं आस्तै। इस म्हीने दी मूल तनखाह ते DA लैने आस्तै खाल्ली छोड़ो।",
    "What you actually received, and earlier gratuity": "तुसें गी असल च किन्ना मिलेआ, ते पैह्लें दी ग्रेच्युटी",
    "Gratuity your employer paid or offered": "नियोक्ता दी दित्ती जां पेश कीती गेई ग्रेच्युटी",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "इत्थें निकली रकम लैने आस्तै खाल्ली छोड़ो। सरकारी कर्मचारी इसगी जरूर पाओ।",
    "Gratuity already treated as tax-free earlier in your career": "करियर च पैह्लें टैक्स-मुक्त मन्नी जाई चुकी ग्रेच्युटी",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "पैह्लें दे नियोक्ताएं थमां। ₹20 लाख दी सीमा पूरे करियर आस्तै ऐ।",
    "Your tax this year": "इस साल तुंदा टैक्स",
    "Your other salary this year": "इस साल तुंदा बाकी तनखाह",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "इस टैक्स साल च सारे नियोक्ताएं थमां कुल तनखाह, मानक कटौती शा पैह्लें, ग्रेच्युटी छोड़ियै। जिनें म्हीनें च तुस कम्म करी चुके ओ उंदा तनखाह बी जोड़ो।",
    "Over 60 or 80 changes the old regime only": "60 जां 80 शा उप्पर दी उमर सिर्फ परानी व्यवस्था दा टैक्स बदलदी ऐ",
    "Other income and deductions": "दूई आमदनी ते कटौतियां",
    "Interest, rent after 30%, and so on": "ब्याज, 30% घटाने दे बाद कराया, वगैरह",
    "Deductions in the old regime": "परानी व्यवस्था च कटौतियां",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D ते बाकी; नमीं व्यवस्था च एह् नेईं गिनी जंदियां",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D ते बाकी (हून धारा 123 थमां 154); नमीं व्यवस्था च एह् नेईं गिनी जंदियां",  # R62 section numbers: add-only
    "Work out your full and final settlement": "अपना फुल एंड फाइनल सेटलमेंट (नौकरी छोड़ने पर आखरी हिसाब) कड्ढो",
    "Leave encashment calculator": "छुट्टी नकदीकरण (leave encashment) कैलकुलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्रेच्युटी दिक्खने आस्तै नौकरी शुरू करने दी तरीक ते आखरी दिन पाओ।",
    "Enter the date you joined and your last working day.": "नौकरी शुरू करने दी तरीक ते आखरी कार्य-दिवस पाओ।",
    "Now enter your last working day to see your gratuity.": "हून ग्रेच्युटी दिक्खने आस्तै अपना आखरी कार्य-दिवस पाओ।",
    "Your last working day must be on or after the day you joined.": "आखरी कार्य-दिवस नौकरी शुरू करने दे दिन जां उसदे बाद दा होना चाहिदा।",
    "Enter your monthly basic pay.": "अपना मासिक मूल तनखाह पाओ।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "नौकरी दे दौरान मिली ग्रेच्युटी “तुसें गी असल च किन्ना मिलेआ” दे थल्लै पाओ।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "तुसें गी मिली ग्रेच्युटी पाओ। सरकारी ग्रेच्युटी तुंदे सेवा नियमें थमां तय होंदी ऐ, इस करी एह् सफा उसगी नेईं कड्ढी सकदा।",
    "Gratuity paid": "मिली ग्रेच्युटी", "Gratuity received": "मिली ग्रेच्युटी",
    "Tax-free": "टैक्स-मुक्त", "Taxable": "टैक्स जोग", "Extra tax this year": "इस साल दा अतिरिक्त टैक्स", "You keep": "तुंदे हत्थ च",
    "Your service": "तुंदी सेवा", "Years counted": "गिने गे साल",
    "A part year over six months counts as a full year": "छे म्हीने शा मता दा अधूरा साल पूरा साल गिनेआ जंदा ऐ",
    "Completed years only": "सिर्फ पूरे कीते साल",
    "Monthly wages": "म्हीने दी मजदूरी (wages)", "Average monthly salary": "औसत मासिक तनखाह",
    "Last 10 months’ basic and DA": "पिछले 10 म्हीनें दी मूल तनखाह ते DA",
    "Gratuity by the formula": "सूत्र थमां ग्रेच्युटी",
    "Ceiling": "अधिकतम सीमा", "The legal ceiling is ₹20 lakh": "कानूनी अधिकतम सीमा ₹20 लाख ऐ",
    "You have not qualified yet": "तुस अजें हकदार नेईं होए",
    "As above": "उप्पर जनेहा", "The amount you entered": "तुंदी पाई रकम", "As you entered it": "जनेहा तुसें पाया",
    "Limit for tax-free": "टैक्स-मुक्त दी सीमा", "₹20 lakh over your career": "पूरे करियर च ₹20 लाख",
    "Tax-free formula amount": "टैक्स-मुक्त सूत्र दी रकम",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूल तनखाह ते DA × साल",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × औसत तनखाह × पूरे कीते साल",
    "Tax-free part": "टैक्स-मुक्त हिस्सा",
    "The least of the limit, the formula amount and the amount paid": "सीमा, सूत्र दी रकम ते मिली रकम च सारें शा घट्ट",
    "Taxable part": "टैक्स जोग हिस्सा", "Added to your salary": "तुंदे तनखाह च जुड़दा ऐ",
    "Extra tax": "अतिरिक्त टैक्स",
    "Tax with the gratuity less tax without it, cess included": "ग्रेच्युटी कन्नै टैक्स घटा उसदे बिना टैक्स, उपकर (cess) समेत",
    "Your gratuity": "तुंदी ग्रेच्युटी", "Tax-free part plus taxable part": "टैक्स-मुक्त हिस्सा जोड़ी टैक्स जोग हिस्सा",
    "No gratuity is due yet": "अजें कोई ग्रेच्युटी देय नेईं",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारी कर्मचारी ग्रेच्युटी पर कुसै बी व्यवस्था च कोई टैक्स नेईं दिंदे।",
    "Tax on it": "इस पर टैक्स", "All of it for government staff": "सरकारी कर्मचारियें आस्तै पूरी",
    "None while you are still in the job": "नौकरी दे दौरान किश नेईं", "All of it, added to your salary": "पूरी, तुंदे तनखाह च जुड़दी ऐ",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“नौकरी दे दौरान मिली ग्रेच्युटी पर टैक्स लगदा ऐ।” इस करी पूरी रकम पर तनखाह आंह्गर टैक्स लगदा ऐ।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>अजें नौकरी च।</b> पंज साल दी सेवा दी शर्त, 15 दिन दा सूत्र ते ₹20 लाख दी सीमा नौकरी छोड़ने पर मिली ग्रेच्युटी पर लागू होंदे न, इस करी इत्थें इंदा इस्तेमाल नेईं होआ।",
    "Still in the job.": "अजें नौकरी च।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पंज साल दी सेवा दी शर्त, 15 दिन दा सूत्र ते ₹20 लाख दी सीमा नौकरी छोड़ने पर मिली ग्रेच्युटी पर लागू होंदे न, इस करी इत्थें इंदा इस्तेमाल नेईं होआ।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>तय अवधि दा अनुबंध।</b> सामाजिक सुरक्षा संहिता च ग्रेच्युटी इक साल बाद देय ऐ, तुंदी सेवा दे अनुपात च।",
    "Fixed-term contract.": "तय अवधि दा अनुबंध।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजिक सुरक्षा संहिता च ग्रेच्युटी इक साल बाद देय ऐ, तुंदी सेवा दे अनुपात च।",
    "The 50% rule.": "50% नियम।", "Ceiling.": "अधिकतम सीमा।",
    "less than a day": "इक दिन शा घट्ट",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 साल"),
    (r"^(\d+) days?$", "$1 दिन"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 थमां $2 तगर, आखरी दिन मलाइयै"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "म्हीने दी मजदूरी × 15 ÷ 26 × $1 साल"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "औसत मासिक तनखाह × 15 ÷ 30 × $1 पूरे कीते साल"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूल तनखाह ते DA $1 तुंदे कुल तनखाह दे अद्धे शा घट्ट ऐ, इस करी मजदूरी $2 दा 50% ऐ"),
    (r"^You need (\d+) years of service for this kind of exit$", "इस चाल्ली सेवा खत्म होने पर $1 साल दी सेवा चाहिदा"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "पूरे करियर च ₹20 लाख, घटा पैह्लें इस्तेमाल होए $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "तुंदी ग्रेच्युटी: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "इस ग्रेच्युटी दे पूरे $1$2$3 पर टैक्स लग्गग"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "तुंदी $1$2$3 दी ग्रेच्युटी पूरी टैक्स-मुक्त ऐ"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "नौकरी दे दौरान मिली ग्रेच्युटी दा कोई हिस्सा टैक्स-मुक्त नेईं। एह् तुंदे तनखाह च जुड़दी ऐ, ते इस पर लगभग $1 टैक्स लगदा ऐ।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 टैक्स-मुक्त ऐ ते $2 पर टैक्स लग्गग, लगभग $3। गिनी गेई सेवा: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "पूरी टैक्स-मुक्त ऐ। गिनी गेई सेवा: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "तुंदी सेवा $1 कीती ऐ, ते इस चाल्ली सेवा खत्म होने पर $2 साल चाहिदा। आखरी दिन तगर सूत्र थमां $3 बनदे। तुस लगभग ओ; HR थमां पुच्छो जे केह् ओह् तुंदी सेवा पंज साल गिनदे न।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "तुंदी सेवा $1 कीती ऐ, ते इस चाल्ली सेवा खत्म होने पर $2 साल चाहिदा। आखरी दिन तगर सूत्र थमां $3 बनदे।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "टैक्स, टैक्स जोग हिस्से कन्नै ते उसदे बिना तुंदे $1 दे टैक्स दा अंतर ऐ, $2 व्यवस्था दी दरें पर। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "टैक्स, इसदे कन्नै ते इसदे बिना तुंदे $1 दे टैक्स दा अंतर ऐ, $2 व्यवस्था दी दरें पर। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नियम।</b> तुंदी मूल तनखाह ते DA कुल तनखाह दे अद्धे शा घट्ट ऐ, इस करी श्रम संहितां तुंदी मजदूरी बधाइयै $1 करी दिंदी न। "
     "टैक्स-मुक्त हिस्सा फ्ही बी सिर्फ मूल तनखाह ते DA ($2) थमां गिनेआ जंदा ऐ, इस करी ग्रेच्युटी दा $3 टैक्स जोग ऐ।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "तुंदी मूल तनखाह ते DA कुल तनखाह दे अद्धे शा घट्ट ऐ, इस करी श्रम संहितां तुंदी मजदूरी बधाइयै $1 करी दिंदी न। "
     "टैक्स-मुक्त हिस्सा फ्ही बी सिर्फ मूल तनखाह ते DA ($2) थमां गिनेआ जंदा ऐ, इस करी ग्रेच्युटी दा $3 टैक्स जोग ऐ।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>अधिकतम सीमा।</b> सूत्र थमां $1 बनदे न, पर कानून च ग्रेच्युटी ₹20 लाख तगर सीमित ऐ। नियोक्ता इस कन्नै उप्पर जेह्ड़ा देई ओह् उसदी मर्जी ऐ, ते उस पर टैक्स लगदा ऐ।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्र थमां $1 बनदे न, पर कानून च ग्रेच्युटी ₹20 लाख तगर सीमित ऐ। नियोक्ता इस कन्नै उप्पर जेह्ड़ा देई ओह् उसदी मर्जी ऐ, ते उस पर टैक्स लगदा ऐ।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "मेरी ग्रेच्युटी $1 बनदी ऐ, जिस च थमां $2 टैक्स-मुक्त ऐ।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "नौकरी दे दौरान मिली मेरी ग्रेच्युटी $1 ऐ, पूरी टैक्स जोग।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>इक साल थमां घट्ट दी गल्ल तय नेईं ऐ।</b> तय अवधि पूरी होने पर धारा 53 पंज साल दी शर्त हटांदी ऐ ते इक साल दा कोई न्यूनतम नेईं दसदी। पर सरकारी प्रेस नोट आखदे न जे ग्रेच्युटी “इक साल दी लगातार सेवा दे बाद” शुरू होंदी ऐ। नियोक्ता मना करी सकदा ऐ; उस थमां वजह लिखत च मंगो।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "एह् उस लिखत अनुबंध आस्तै ऐ जेह्ड़ा अपनी आखरी तरीक तगर चलेआ। तुसें पैह्लें इस्तीफा दित्ता होऐ, तां पंज साल दी शर्त फ्ही बी लग्गी सकदी ऐ।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "संहिता साफ नेईं दसदी जे अधूरा साल कि’यां गिनचै, इस करी इसगी अंदाजा मन्नो। इस सफे पर दस्सेआ टैक्स मुक्ख नतीजे पर ऐ, इस आंकड़े पर नेईं।",
    "Contract ended, death, still working, government job":
        "अनुबंध खत्म, मौत, अजें नौकरी च, सरकारी नौकरी",
    "DA and total pay. Can raise your gratuity":
        "DA ते कुल तनखाह। इस कन्नै तुंदी ग्रेच्युटी बधी सकदी ऐ",
    "Salary, regime and age":
        "तनखाह, व्यवस्था ते उमर",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "इक साल थमां घट्ट दी गल्ल तय नेईं ऐ। तय अवधि पूरी होने पर धारा 53 पंज साल दी शर्त हटांदी ऐ ते इक साल दा कोई न्यूनतम नेईं दसदी। पर सरकारी प्रेस नोट आखदे न जे ग्रेच्युटी “इक साल दी लगातार सेवा दे बाद” शुरू होंदी ऐ। नियोक्ता मना करी सकदा ऐ; उस थमां वजह लिखत च मंगो।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवा दे ठीक-ठीक समें थमां: लगभग $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजिक सुरक्षा संहिता, 2020 आखदी ऐ जे तय अवधि दे अनुबंध दी ग्रेच्युटी “आनुपातिक आधार पर” दित्ती जंदी ऐ: जिन्ना समां तुसें कम्म कीता, उस्सै स्हाबें। ठीक $1 गिनने पर: $2 × 15 ÷ 26 × $3 साल = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचारी दी मौत होई होऐ, तां सामाजिक सुरक्षा संहिता, 2020 आखदी ऐ जे ग्रेच्युटी “आनुपातिक आधार पर” दित्ती जंदी ऐ: जिन्ना समां कम्म कीता, उस्सै स्हाबें। अपंगता आस्तै ओह् ऐसा नेईं आखदी। ठीक $1 गिनने पर: $2 × 15 ÷ 26 × $3 साल = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जेह्ड़ी $1 दी मती शा मती सीमा तगर सीमित ऐ"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "इस सफे दा मुक्ख नतीजा $1 दसदा ऐ, कीजे ओह् सिर्फ पूरे साल गिनदा ऐ।"),
]
