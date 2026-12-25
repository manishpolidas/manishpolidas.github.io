"""Hindi page hi/employer-perks-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/perks_check.py (the form), static/t/perks-check.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="नियोक्ता की सुविधाओं (perks) पर कर",
    title=f"नियोक्ता की सुविधाओं (perks) पर कर की जाँच हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="तोहफ़े, लोन, भोजन, बच्चों की पढ़ाई और हॉस्टल भत्ते और फ़ोन बिल अप्रैल 2026 की सीमाओं से जाँचें, और बाक़ी पर कर देखें।",
    blurb="तोहफ़े, लोन, भोजन, बच्चों की पढ़ाई और हॉस्टल भत्ते और फ़ोन बिल अप्रैल 2026 की सीमाओं से जाँचें, और बाक़ी पर कर।",
    h1="नियोक्ता की सुविधाओं (perks) पर कर की जाँच",
    lede="अप्रैल 2026 से आपके पैकेज की कई सुविधाओं की कर-मुक्त सीमाएँ नई हैं। आपको जो मिलता है वह डालें, और हर चीज़ के लिए देखें कि क्या कर-मुक्त है, "
         "क्या कर योग्य है और उससे कितना अतिरिक्त कर बनता है, ताकि आप जानें कि payroll से क्या पूछना है।",
    small="निवासी वेतनभोगी कर्मचारी। रकमें एक कर वर्ष की हैं। हर सुविधा का मूल्य और रिपोर्टिंग नियोक्ता का payroll तय करता है; यह पन्ना इस साइट पर दी "
          "सीमाओं से काम करता है और एक जाँच है, वेतन पर्ची (payslip) नहीं। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "तोहफ़े और वाउचर: सामान के रूप में तोहफ़े, वाउचर और टोकन साल में मिलाकर तय सीमा से कम हों तो कर-मुक्त। सीमा या उससे ज़्यादा हों तो यह पन्ना पूरी रकम को कर योग्य मानता है। नक़द तोहफ़े पर हमेशा कर लगता है।",
        "लोन: नियोक्ता के लोन कुल मिलाकर तय सीमा तक हों तो अनुलाभ नहीं। उससे ऊपर, बचा हुआ ब्याज (आपकी डाली बेंचमार्क दर से तुलना करके) वेतन की तरह कर योग्य है। सूचीबद्ध बीमारियों के लिए लोन किसी भी रकम पर छूट में है।",
        "भोजन और सिर्फ़ खाने के वाउचर प्रति भोजन तय सीमा तक कर-मुक्त हैं; ऊपर का हिस्सा यहाँ कर योग्य दिखाया गया है।",
        "बच्चों की पढ़ाई और हॉस्टल भत्ते सिर्फ़ पुरानी व्यवस्था में, अधिकतम दो बच्चों के लिए। सरकारी काम के फ़ोन बिलों का भुगतान, बिलों के बदले, कर योग्य अनुलाभ नहीं है।"]),
          ("payroll से क्या पूछें", [
        "क्या तोहफ़े और वाउचर साल की सीमा तक जुड़ते हैं, और अप्रैल से मार्च तक गिने जाते हैं?",
        "लोन कैसे गिने जाते हैं: दी गई रकम या बकाया? कौन-सी बेंचमार्क दर और तारीख़ इस्तेमाल होती है?",
        "सीमा से महँगे भोजन पर कर सिर्फ़ ऊपर के हिस्से पर लगता है या पूरे पर?",
        "क्या इंटरनेट बिल फ़ोन बिल की तरह गिना जाता है? नियम में टेलीफ़ोन का नाम है, ब्रॉडबैंड का नहीं।"])])

W = {}

E = {
    # employer-perks-tax-checker: the form (tools/perks_check.py)
    "Your tax": "आपका कर", "Your regime": "आपकी व्यवस्था",
    "Gross salary a year, without these perks": "साल का कुल वेतन, इन सुविधाओं के बिना",
    "To work out the extra tax": "अतिरिक्त कर निकालने के लिए",
    "Or your tax rate at the top of your income, %": "या आपकी आय की सबसे ऊँची कर दर, %",
    "Used only if you leave salary blank. Include 4% cess.": "सिर्फ़ तब लिया जाता है जब वेतन खाली हो। 4% उपकर (cess) मिलाकर डालें।",
    "Gifts and vouchers": "तोहफ़े और वाउचर",
    "Gifts in kind, gift vouchers and tokens in the year": "साल में सामान के रूप में तोहफ़े, गिफ़्ट वाउचर और टोकन",
    "Festival hampers, vouchers, tokens, all together": "त्योहार के हैंपर, वाउचर, टोकन, सब मिलाकर",
    "Cash gifts in the year": "साल में नक़द तोहफ़े",
    "Separately, because cash is treated differently": "अलग से, क्योंकि नक़द पर नियम अलग है",
    "Loans from your employer": "नियोक्ता से लोन",
    "Loan": "लोन",
    "What the loan is for": "लोन किस लिए है",
    "Ordinary: house, vehicle, personal, festival advance": "आम: घर, वाहन, निजी, त्योहार अग्रिम",
    "Treatment of a disease listed in the rules": "नियमों में सूचीबद्ध बीमारी का इलाज",
    "Loan outstanding, on average through the year": "बकाया लोन, साल भर का औसत",
    "Interest your employer charges you, % a year": "नियोक्ता आपसे जो ब्याज लेता है, % सालाना",
    "0 if none": "न हो तो 0",
    "Months you had it in the year": "साल में कितने महीने लोन रहा",
    "Up to 12": "12 तक",
    "Add another loan": "एक और लोन जोड़ें",
    "Loan benchmark": "लोन की बेंचमार्क दर",
    "Benchmark interest rate, % a year": "बेंचमार्क ब्याज दर, % सालाना",
    "SBI’s rate for the same kind of loan on 1 April, the first day of the tax year. Find it on SBI’s website or ask payroll; this page does not carry it.":
        "कर वर्ष के पहले दिन, 1 अप्रैल को उसी तरह के लोन पर SBI की दर। यह SBI की वेबसाइट पर मिलेगी या payroll से पूछें; यह पन्ना इसे नहीं रखता।",
    "SBI's rate for the same kind of loan on 1 April, the first day of the tax year. Find it on SBI's website or ask payroll; this page does not carry it.":
        "कर वर्ष के पहले दिन, 1 अप्रैल को उसी तरह के लोन पर SBI की दर। यह SBI की वेबसाइट पर मिलेगी या payroll से पूछें; यह पन्ना इसे नहीं रखता।",
    "Meals": "भोजन",
    "Meals or meal vouchers a month": "महीने में भोजन या मील वाउचर",
    "Meals at work, and vouchers usable only where food is sold": "काम पर भोजन, और वाउचर जो सिर्फ़ खाने की जगहों पर चलें",
    "Value of one meal, ₹": "एक भोजन का मूल्य, ₹",
    "Children’s allowances": "बच्चों के भत्ते", "Children's allowances": "बच्चों के भत्ते",
    "Children’s education allowance received in the year": "साल में मिला बच्चों की पढ़ाई का भत्ता",
    "Children's education allowance received in the year": "साल में मिला बच्चों की पढ़ाई का भत्ता",
    "Children it is paid for": "कितने बच्चों के लिए मिलता है",
    "Hostel allowance received in the year": "साल में मिला हॉस्टल भत्ता",
    "Children living in a hostel": "हॉस्टल में रहने वाले बच्चे",
    "Phone": "फ़ोन",
    "Phone bills your employer repaid in the year": "साल में नियोक्ता के चुकाए फ़ोन बिल",
    "It is a flat allowance paid without bills": "यह बिना बिल के मिलने वाला तय भत्ता है",
    "Repaid against the bills for official use is the other case": "सरकारी (दफ़्तर के) काम के बिलों के बदले भुगतान दूसरी स्थिति है",
    "Your perks": "आपकी सुविधाएँ",
    # employer-perks-tax-checker: what static/t/perks-check.js writes
    "Enter the perks you receive to see what is taxable.": "आपको मिलने वाली सुविधाएँ डालें और देखें कि किस पर कर लगता है।",
    "Gifts, vouchers and tokens": "तोहफ़े, वाउचर और टोकन",
    "None entered": "कुछ नहीं डाला", "Under the limit, so tax-free": "सीमा से कम, इसलिए कर-मुक्त",
    "Cash gifts": "नक़द तोहफ़े", "None: always taxed": "कोई नहीं: हमेशा कर योग्य",
    "Cash is taxed as salary, whatever the size": "नक़द पर वेतन की तरह कर लगता है, रकम चाहे जितनी हो",
    "Meals and food-only vouchers": "भोजन और सिर्फ़ खाने के वाउचर",
    "Children's education allowance": "बच्चों की पढ़ाई का भत्ता", "Children’s education allowance": "बच्चों की पढ़ाई का भत्ता",
    "Old regime only": "सिर्फ़ पुरानी व्यवस्था",
    "New regime: the whole allowance is taxable": "नई व्यवस्था: पूरा भत्ता कर योग्य",
    "Only two children count": "सिर्फ़ दो बच्चे गिने जाते हैं", "Above the limit": "सीमा से ऊपर", "Within the limit": "सीमा के भीतर",
    "Hostel allowance": "हॉस्टल भत्ता",
    "Phone bills": "फ़ोन बिल", "Repaid against bills for official use": "दफ़्तर के काम के बिलों के बदले भुगतान",
    "A flat allowance without bills is taxed": "बिना बिल का तय भत्ता कर योग्य है",
    "Repaid against the bills: not a perk. Ask payroll about an internet bill": "बिलों के बदले भुगतान: अनुलाभ नहीं। इंटरनेट बिल के बारे में payroll से पूछें",
    "The loan perk here is the balance × (benchmark − rate you pay) × months ÷ 12. Payroll may value it month by month: check with your payroll team.":
        "यहाँ लोन का अनुलाभ = बकाया × (बेंचमार्क − आपकी दर) × महीने ÷ 12। payroll इसे हर महीने के हिसाब से आँक सकता है: अपनी payroll टीम से जाँच लें।",
    "Enter your salary, or your tax rate, to see the extra tax.": "अतिरिक्त कर देखने के लिए अपना वेतन या कर दर डालें।",
    "Add your salary or tax rate to see the tax it costs.": "इससे कितना कर लगता है, यह देखने के लिए वेतन या कर दर डालें।",
    "Everything you entered is within the limits.": "आपकी डाली हर चीज़ सीमाओं के भीतर है।",
    "Gifts and vouchers": "तोहफ़े और वाउचर", "Always taxed": "हमेशा कर योग्य", "Employer loans": "नियोक्ता के लोन",
    "Interest saved over the benchmark": "बेंचमार्क के मुक़ाबले बचा ब्याज",
    "Education allowance": "पढ़ाई का भत्ता", "Over the limit for two children": "दो बच्चों की सीमा से ऊपर", "New regime: all taxable": "नई व्यवस्था: सब कर योग्य",
    "Flat allowance without bills": "बिना बिल का तय भत्ता",
    "Total taxable perks": "कुल कर योग्य अनुलाभ",
    "Your tax without the perks": "सुविधाओं के बिना आपका कर", "Your tax with them": "उनके साथ आपका कर",
    "Old regime": "पुरानी व्यवस्था", "New regime": "नई व्यवस्था",
    "Extra tax": "अतिरिक्त कर", "Total × your rate": "कुल × आपकी दर", "The difference": "अंतर",
    "Item": "मद", "Limit": "सीमा", "Yours": "आपका", "Tax-free": "कर-मुक्त", "Taxable perk": "कर योग्य अनुलाभ", "Why": "क्यों", "Total": "कुल",
    "Information, not advice. Check each figure with your payroll team.": "यह जानकारी है, सलाह नहीं। हर आँकड़ा अपनी payroll टीम से जाँच लें।",
    "My employer perks are within the tax-free limits.": "मेरी नियोक्ता की सुविधाएँ कर-मुक्त सीमाओं के भीतर हैं।",
    "salary structure optimiser": "वेतन ढाँचा ऑप्टिमाइज़र", "payslip checker": "वेतन पर्ची जाँच", "company car perquisite calculator": "कंपनी कार अनुलाभ कैलकुलेटर",
}

P = [
    (r"^Worked on tax year (\d{4}-\d{2})\. (https?://\S+)$", "कर वर्ष $1 के हिसाब से। $2"),
    # employer-perks-tax-checker: what static/t/perks-check.js writes
    (r"^Under " + A + r" in the year$", "साल में $1 से कम"),
    (r"^At " + A + r" or more the whole amount is taxed$", "$1 या ज़्यादा हो तो पूरी रकम कर योग्य"),
    (r"^Ordinary loans total " + A + r", " + A + r" or less: no perk(; disease loans of " + A + r" are exempt)?$", "आम लोन कुल $1, यानी $2 या कम: अनुलाभ नहीं$3"),
    (r"^Over " + A + r"\. Enter the benchmark rate to value it(; disease loans of " + A + r" are exempt)?$", "$1 से ज़्यादा। मूल्य निकालने के लिए बेंचमार्क दर डालें$2"),
    (r"^Over " + A + r": the interest saved against ([\d.]+)% is taxed \(estimate\)(; disease loans of " + A + r" are exempt)?$", "$1 से ज़्यादा: $2% के मुक़ाबले बचे ब्याज पर कर (अनुमान)$3"),
    (r"^; disease loans of " + A + r" are exempt$", "; बीमारी के लिए $1 के लोन छूट में हैं"),
    (r"^" + A + r" in total; listed diseases any size$", "कुल $1; सूचीबद्ध बीमारियाँ किसी भी रकम पर"),
    (r"^" + A + r" a meal$", "प्रति भोजन $1"),
    (r"^Above " + A + r" a meal: shown as the excess, ask payroll if they tax it in full$", "प्रति भोजन $1 से ऊपर: ऊपर का हिस्सा दिखाया गया है, payroll से पूछें कि क्या वे पूरे पर कर लगाते हैं"),
    (r"^At or under " + A + r" a meal: tax-free$", "प्रति भोजन $1 या कम: कर-मुक्त"),
    (r"^" + A + r" a month for up to two children: " + A + r" a year$", "अधिकतम दो बच्चों के लिए महीने में $1: साल में $2"),
    (r"^Your ordinary loans are over " + A + r", so a perk is likely\. Enter the benchmark rate \(SBI's rate for the same kind of loan on 1 April\) to see its value\.$",
     "आपके आम लोन $1 से ज़्यादा हैं, इसलिए अनुलाभ बनने की संभावना है। उसका मूल्य देखने के लिए बेंचमार्क दर (1 अप्रैल को उसी तरह के लोन पर SBI की दर) डालें।"),
    (r"^A meal above " + A + r": the rules say the part above is taxed as salary\. Check with your payroll team whether they tax the excess or the whole meal\.$",
     "प्रति भोजन $1 से ऊपर: नियमों के अनुसार ऊपर का हिस्सा वेतन की तरह कर योग्य है। अपनी payroll टीम से पूछें कि वे सिर्फ़ ऊपर के हिस्से पर कर लगाते हैं या पूरे भोजन पर।"),
    (r"^Gifts of " + A + r" or more in the year: the whole amount is taxed\. Check with your payroll team how they count them\.$",
     "साल में $1 या ज़्यादा के तोहफ़े: पूरी रकम कर योग्य है। अपनी payroll टीम से पूछें कि वे इन्हें कैसे गिनते हैं।"),
    (r"^Information, not advice\. Your employer's payroll decides how each perk is valued and reported\. See the " + LNK + r"salary structure optimiser(</a>), " + LNK
     + r"payslip checker(</a>) and " + LNK + r"company car perquisite calculator(</a>)\.$",
     "यह जानकारी है, सलाह नहीं। हर सुविधा का मूल्य और रिपोर्टिंग नियोक्ता का payroll तय करता है। $1वेतन ढाँचा ऑप्टिमाइज़र$2, $3वेतन पर्ची जाँच$4 और $5कंपनी कार अनुलाभ कैलकुलेटर$6 देखें।"),
    (r"^Information, not advice\. Your employer's payroll decides how each perk is valued and reported\. See the$", "यह जानकारी है, सलाह नहीं। हर सुविधा का मूल्य और रिपोर्टिंग नियोक्ता का payroll तय करता है। देखें:"),
    (r"^Taxable perks: " + _EM + A + _EM2 + r"$", "कर योग्य अनुलाभ: $1$2$3"),
    (r"^No taxable perk: " + _EM + A + _EM2 + r"$", "कोई कर योग्य अनुलाभ नहीं: $1$2$3"),
    (r"^That adds about " + A + r" of tax a year\.$", "इससे साल में लगभग $1 कर बढ़ता है।"),
    (r"^At or over " + A + r": all taxed$", "$1 या ज़्यादा: सब कर योग्य"),
    (r"^Under " + A + r": tax-free$", "$1 से कम: कर-मुक्त"),
    (r"^At or under " + A + r", or a listed disease: no perk$", "$1 या कम, या सूचीबद्ध बीमारी: अनुलाभ नहीं"),
    (r"^Above " + A + r" a meal$", "प्रति भोजन $1 से ऊपर"),
    (r"^My employer perks add " + A + r" to my taxable income\.$", "मेरी नियोक्ता की सुविधाओं से मेरी कर योग्य आय $1 बढ़ती है।"),
    (r"^Taxable perks " + A + r"; extra tax " + A + r"\.$", "कर योग्य अनुलाभ $1; अतिरिक्त कर $2।"),
]
