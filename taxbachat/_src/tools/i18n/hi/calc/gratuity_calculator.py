"""Hindi page hi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "आपका नियोक्ता TDS अलग तरह से काट सकता है।"

PAGE = dict(
    name="ग्रेच्युटी कैलकुलेटर",
    title=f"ग्रेच्युटी कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
    desc="नौकरी शुरू करने की तारीख़, आख़िरी कार्य-दिवस और वेतन डालें: आपकी ग्रेच्युटी कितनी बनती है, उसमें से कितनी कर-मुक्त है और बाक़ी पर कितना कर लगेगा।",
    blurb="नौकरी छोड़ने पर मिलने वाली ग्रेच्युटी, उसका कर-मुक्त हिस्सा और बाक़ी पर कर।",
    h1="ग्रेच्युटी कैलकुलेटर",
    lede="नौकरी शुरू करने की तारीख़, आख़िरी कार्य-दिवस और वेतन डालें, और देखें कि आपकी ग्रेच्युटी कितनी होनी चाहिए, आप इसके हक़दार हुए "
         "या नहीं, इसमें से कितनी कर-मुक्त है और बाक़ी पर कितना कर लगेगा।",
    small=f"कर {Y} का है, और ग्रेच्युटी का कर योग्य हिस्सा आपके डाले वेतन के ऊपर वेतन मानकर जोड़ा गया है। कर-मुक्त सीमा मूल वेतन और "
          "महँगाई भत्ते (DA) से निकलती है। क़ानूनी रकम श्रम संहिताओं (labour codes) की मज़दूरी से निकलती है, जो ज़्यादा हो सकती है। " + SHORT,
    secs=[("ग्रेच्युटी कैसे निकलती है", [
        "नौकरी शुरू करने की तारीख़ से आख़िरी कार्य-दिवस तक की सेवा गिनें। छह महीने से ज़्यादा का अधूरा साल पूरा साल गिना जाता है; छह महीने या कम छोड़ दिया जाता है।",
        "आख़िरी महीने की मज़दूरी: मूल वेतन और महँगाई भत्ता (DA)। श्रम संहिताओं में, अगर बाक़ी भत्ते (HRA, विशेष भत्ता वग़ैरह) कुल वेतन के आधे से "
        "ज़्यादा हों, तो ज़्यादा हिस्सा मज़दूरी में वापस जोड़ा जाता है, ताकि मज़दूरी कुल वेतन के 50% से कम न हो।",
        "सूत्र: हर साल के लिए 15 दिन की मज़दूरी, यानी महीने की मज़दूरी × 15 ÷ 26 × सेवा के साल। 26 महीने के कार्य-दिवस हैं।",
        "क़ानूनी अधिकतम सीमा ₹20 लाख है। नियोक्ता अपनी मर्ज़ी से ज़्यादा दे सकता है, पर पूरे करियर में ₹20 लाख से ऊपर कोई कर-छूट नहीं।"]),
          ("कौन हक़दार है", [
        "ज़्यादातर लोगों के लिए लगातार पाँच साल की सेवा, जब आप इस्तीफ़ा दें, सेवानिवृत्त हों या नौकरी से निकाले जाएँ।",
        "तय अवधि (fixed-term) के कर्मचारी एक साल बाद हक़दार हैं: सामाजिक सुरक्षा संहिता, 2020 (21 नवंबर 2025 से लागू) उन्हें की गई सेवा के अनुपात में ग्रेच्युटी देती है।",
        "मृत्यु या अपंगता पर कोई न्यूनतम सेवा नहीं: ग्रेच्युटी आपको या आपके नामित व्यक्ति (nominee) को मिलती है।",
        "गंभीर दुराचार के लिए बर्ख़ास्तगी पर ग्रेच्युटी घटाई या रोकी जा सकती है। यह क़ानूनी सवाल है; किसी वकील से पूछें।"]),
          ("कर कैसे लगता है", [
        "सरकारी कर्मचारी: पूरी ग्रेच्युटी कर-मुक्त।",
        "ग्रेच्युटी क़ानून के दायरे में आने वाला निजी नियोक्ता: इन तीनों में सबसे कम कर-मुक्त है: ₹20 लाख (पूरे करियर में), 15 ÷ 26 × आख़िरी महीने का मूल वेतन और DA × साल, और जो आपको मिला।",
        "दायरे से बाहर का निजी नियोक्ता: ₹20 लाख, पिछले 10 महीनों के औसत मूल वेतन और DA का आधा × पूरे किए साल, और जो मिला, इनमें सबसे कम।",
        "कर-मुक्त हिस्सा आयकर अधिनियम, 2025 की धारा 19 (पुरानी धारा 10(10)) में दोनों व्यवस्थाओं में वेतन से घटता है। बाक़ी आपकी स्लैब दरों पर वेतन की तरह कर योग्य है। "
        "नौकरी के दौरान मिली ग्रेच्युटी पूरी कर योग्य है।"])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "आपकी नौकरी",
    "Who is your employer": "आपका नियोक्ता कौन है",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "दुकानें, कारख़ाने, खदानें, बाग़ान, बंदरगाह, रेलवे और 10 या ज़्यादा कर्मचारियों वाले ज़्यादातर प्रतिष्ठान इसके दायरे में हैं। पक्का न हो तो पहला विकल्प चुनें।",
    "A private employer covered by the gratuity law": "ग्रेच्युटी क़ानून के दायरे में आने वाला निजी नियोक्ता",
    "A private employer not covered by it": "इस क़ानून के दायरे से बाहर का निजी नियोक्ता",
    "Government (central, state or local body)": "सरकारी (केंद्र, राज्य या स्थानीय निकाय)",
    "How your service ends": "आपकी सेवा कैसे ख़त्म होती है",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "अगर आप अभी नौकरी में हैं, तो सिर्फ़ मिली ग्रेच्युटी डालनी है, “आपको असल में कितना मिला” के नीचे।",
    "Resignation, retirement or termination": "इस्तीफ़ा, सेवानिवृत्ति या नौकरी से निकाला जाना",
    "A fixed-term contract ends": "तय अवधि (fixed-term) का अनुबंध ख़त्म होना",
    "Death or disablement": "मृत्यु या अपंगता",
    "Still working (paid during the job)": "अभी नौकरी में (नौकरी के दौरान मिली)",
    "Date you joined": "नौकरी शुरू करने की तारीख़",
    "Your last working day": "आपका आख़िरी कार्य-दिवस",
    "The gratuity runs to the end of this day": "ग्रेच्युटी इस दिन के अंत तक गिनी जाती है",
    "Your pay each month": "आपका महीने का वेतन",
    "Per month, in the last month you were paid": "महीने का, जिस आख़िरी महीने का वेतन मिला",
    "Dearness allowance": "महँगाई भत्ता (DA)",
    "Per month, if your pay has it": "महीने का, अगर आपके वेतन में है",
    "Total monthly pay, all allowances included": "महीने का कुल वेतन, सभी भत्ते मिलाकर",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "मूल वेतन, DA, HRA, विशेष भत्ता, नियोक्ता का PF और बाक़ी सब, किसी कटौती से पहले। नीचे के 50% नियम के लिए।",
    "Apply the 50% rule of the labour codes": "श्रम संहिताओं (labour codes) का 50% नियम लागू करें",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "संहिताओं में ग्रेच्युटी निकालते समय मूल वेतन और DA आपके कुल वेतन का कम से कम आधा होने चाहिए। सिर्फ़ मूल वेतन और DA लेने के लिए निशान हटाएँ।",
    "Average monthly basic and DA of the last 10 months": "पिछले 10 महीनों का औसत मासिक मूल वेतन और DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "सिर्फ़ क़ानून के दायरे से बाहर के नियोक्ताओं के लिए। इस महीने का मूल वेतन और DA लेने के लिए खाली छोड़ें।",
    "What you actually received, and earlier gratuity": "आपको असल में कितना मिला, और पहले की ग्रेच्युटी",
    "Gratuity your employer paid or offered": "नियोक्ता की दी या पेश की गई ग्रेच्युटी",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "यहाँ निकली रकम लेने के लिए खाली छोड़ें। सरकारी कर्मचारी इसे ज़रूर डालें।",
    "Gratuity already treated as tax-free earlier in your career": "करियर में पहले कर-मुक्त मानी जा चुकी ग्रेच्युटी",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "पहले के नियोक्ताओं से। ₹20 लाख की सीमा पूरे करियर के लिए है।",
    "Your tax this year": "इस साल आपका कर",
    "Your other salary this year": "इस साल आपका बाक़ी वेतन",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "इस कर वर्ष में सभी नियोक्ताओं से कुल वेतन, मानक कटौती से पहले, ग्रेच्युटी छोड़कर। जिन महीनों में आप काम कर चुके हैं उनका वेतन भी जोड़ें।",
    "Over 60 or 80 changes the old regime only": "60 या 80 से ऊपर की उम्र सिर्फ़ पुरानी व्यवस्था का कर बदलती है",
    "Other income and deductions": "दूसरी आय और कटौतियाँ",
    "Interest, rent after 30%, and so on": "ब्याज, 30% घटाने के बाद किराया, वग़ैरह",
    "Deductions in the old regime": "पुरानी व्यवस्था में कटौतियाँ",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D और बाक़ी; नई व्यवस्था में ये नहीं गिनी जातीं",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D और बाक़ी (अब धारा 123 से 154); नई व्यवस्था में ये नहीं गिनी जातीं",  # R62 section numbers: add-only
    "Work out your full and final settlement": "अपना फ़ुल एंड फ़ाइनल सेटलमेंट (नौकरी छोड़ने पर अंतिम हिसाब) निकालें",
    "Leave encashment calculator": "छुट्टी नक़दीकरण (leave encashment) कैलकुलेटर",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ग्रेच्युटी देखने के लिए नौकरी शुरू करने की तारीख़ और आख़िरी दिन डालें।",
    "Enter the date you joined and your last working day.": "नौकरी शुरू करने की तारीख़ और आख़िरी कार्य-दिवस डालें।",
    "Now enter your last working day to see your gratuity.": "अब ग्रेच्युटी देखने के लिए अपना आख़िरी कार्य-दिवस डालें।",
    "Your last working day must be on or after the day you joined.": "आख़िरी कार्य-दिवस नौकरी शुरू करने के दिन या उसके बाद का होना चाहिए।",
    "Enter your monthly basic pay.": "अपना मासिक मूल वेतन डालें।",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "नौकरी के दौरान मिली ग्रेच्युटी “आपको असल में कितना मिला” के नीचे डालें।",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "आपको मिली ग्रेच्युटी डालें। सरकारी ग्रेच्युटी आपके सेवा नियमों से तय होती है, इसलिए यह पन्ना उसे नहीं निकाल सकता।",
    "Gratuity paid": "मिली ग्रेच्युटी", "Gratuity received": "मिली ग्रेच्युटी",
    "Tax-free": "कर-मुक्त", "Taxable": "कर योग्य", "Extra tax this year": "इस साल का अतिरिक्त कर", "You keep": "आपके हाथ में",
    "Your service": "आपकी सेवा", "Years counted": "गिने गए साल",
    "A part year over six months counts as a full year": "छह महीने से ज़्यादा का अधूरा साल पूरा साल गिना जाता है",
    "Completed years only": "सिर्फ़ पूरे किए साल",
    "Monthly wages": "महीने की मज़दूरी (wages)", "Average monthly salary": "औसत मासिक वेतन",
    "Last 10 months’ basic and DA": "पिछले 10 महीनों का मूल वेतन और DA",
    "Gratuity by the formula": "सूत्र से ग्रेच्युटी",
    "Ceiling": "अधिकतम सीमा", "The legal ceiling is ₹20 lakh": "क़ानूनी अधिकतम सीमा ₹20 लाख है",
    "You have not qualified yet": "आप अभी हक़दार नहीं हुए",
    "As above": "ऊपर जैसा", "The amount you entered": "आपकी डाली रकम", "As you entered it": "जैसा आपने डाला",
    "Limit for tax-free": "कर-मुक्त की सीमा", "₹20 lakh over your career": "पूरे करियर में ₹20 लाख",
    "Tax-free formula amount": "कर-मुक्त सूत्र की रकम",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × मूल वेतन और DA × साल",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × औसत वेतन × पूरे किए साल",
    "Tax-free part": "कर-मुक्त हिस्सा",
    "The least of the limit, the formula amount and the amount paid": "सीमा, सूत्र की रकम और मिली रकम में सबसे कम",
    "Taxable part": "कर योग्य हिस्सा", "Added to your salary": "आपके वेतन में जुड़ता है",
    "Extra tax": "अतिरिक्त कर",
    "Tax with the gratuity less tax without it, cess included": "ग्रेच्युटी के साथ कर घटा उसके बिना कर, उपकर (cess) समेत",
    "Your gratuity": "आपकी ग्रेच्युटी", "Tax-free part plus taxable part": "कर-मुक्त हिस्सा जोड़ कर योग्य हिस्सा",
    "No gratuity is due yet": "अभी कोई ग्रेच्युटी देय नहीं",
    "Government employees pay no tax on gratuity, under both regimes.": "सरकारी कर्मचारी ग्रेच्युटी पर किसी भी व्यवस्था में कोई कर नहीं देते।",
    "Tax on it": "इस पर कर", "All of it for government staff": "सरकारी कर्मचारियों के लिए पूरी",
    "None while you are still in the job": "नौकरी के दौरान कुछ नहीं", "All of it, added to your salary": "पूरी, आपके वेतन में जुड़ती है",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“नौकरी के दौरान मिली ग्रेच्युटी पर कर लगता है।” इसलिए पूरी रकम पर वेतन की तरह कर लगता है।",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>अभी नौकरी में।</b> पाँच साल की सेवा की शर्त, 15 दिन का सूत्र और ₹20 लाख की सीमा नौकरी छोड़ने पर मिली ग्रेच्युटी पर लागू होते हैं, इसलिए यहाँ इनका इस्तेमाल नहीं हुआ।",
    "Still in the job.": "अभी नौकरी में।",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "पाँच साल की सेवा की शर्त, 15 दिन का सूत्र और ₹20 लाख की सीमा नौकरी छोड़ने पर मिली ग्रेच्युटी पर लागू होते हैं, इसलिए यहाँ इनका इस्तेमाल नहीं हुआ।",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>तय अवधि का अनुबंध।</b> सामाजिक सुरक्षा संहिता में ग्रेच्युटी एक साल बाद देय है, आपकी सेवा के अनुपात में।",
    "Fixed-term contract.": "तय अवधि का अनुबंध।",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "सामाजिक सुरक्षा संहिता में ग्रेच्युटी एक साल बाद देय है, आपकी सेवा के अनुपात में।",
    "The 50% rule.": "50% नियम।", "Ceiling.": "अधिकतम सीमा।",
    "less than a day": "एक दिन से कम",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 साल"),
    (r"^(\d+) days?$", "$1 दिन"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 से $2 तक, आख़िरी दिन मिलाकर"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "महीने की मज़दूरी × 15 ÷ 26 × $1 साल"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "औसत मासिक वेतन × 15 ÷ 30 × $1 पूरे किए साल"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "मूल वेतन और DA $1 आपके कुल वेतन के आधे से कम है, इसलिए मज़दूरी $2 का 50% है"),
    (r"^You need (\d+) years of service for this kind of exit$", "इस तरह सेवा ख़त्म होने पर $1 साल की सेवा चाहिए"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "पूरे करियर में ₹20 लाख, घटा पहले इस्तेमाल हुए $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "आपकी ग्रेच्युटी: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "इस ग्रेच्युटी के पूरे $1$2$3 पर कर लगेगा"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "आपकी $1$2$3 की ग्रेच्युटी पूरी कर-मुक्त है"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "नौकरी के दौरान मिली ग्रेच्युटी का कोई हिस्सा कर-मुक्त नहीं। यह आपके वेतन में जुड़ती है, और इस पर लगभग $1 कर लगता है।"),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 कर-मुक्त है और $2 पर कर लगेगा, लगभग $3। गिनी गई सेवा: $4।"),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "पूरी कर-मुक्त है। गिनी गई सेवा: $1।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "आपकी सेवा $1 की है, और इस तरह सेवा ख़त्म होने पर $2 साल चाहिए। आख़िरी दिन तक सूत्र से $3 बनते। आप क़रीब हैं; HR से पूछें कि क्या वे आपकी सेवा पाँच साल गिनते हैं।"),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "आपकी सेवा $1 की है, और इस तरह सेवा ख़त्म होने पर $2 साल चाहिए। आख़िरी दिन तक सूत्र से $3 बनते।"),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर, कर योग्य हिस्से के साथ और उसके बिना आपके $1 के कर का अंतर है, $2 व्यवस्था की दरों पर। " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "कर, इसके साथ और इसके बिना आपके $1 के कर का अंतर है, $2 व्यवस्था की दरों पर। " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% नियम।</b> आपका मूल वेतन और DA कुल वेतन के आधे से कम है, इसलिए श्रम संहिताएँ आपकी मज़दूरी बढ़ाकर $1 कर देती हैं। "
     "कर-मुक्त हिस्सा फिर भी सिर्फ़ मूल वेतन और DA ($2) से गिना जाता है, इसलिए ग्रेच्युटी का $3 कर योग्य है।"),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "आपका मूल वेतन और DA कुल वेतन के आधे से कम है, इसलिए श्रम संहिताएँ आपकी मज़दूरी बढ़ाकर $1 कर देती हैं। "
     "कर-मुक्त हिस्सा फिर भी सिर्फ़ मूल वेतन और DA ($2) से गिना जाता है, इसलिए ग्रेच्युटी का $3 कर योग्य है।"),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>अधिकतम सीमा।</b> सूत्र से $1 बनते हैं, पर क़ानून में ग्रेच्युटी ₹20 लाख तक सीमित है। नियोक्ता इससे ऊपर जो दे वह उसकी मर्ज़ी है, और उस पर कर लगता है।"),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "सूत्र से $1 बनते हैं, पर क़ानून में ग्रेच्युटी ₹20 लाख तक सीमित है। नियोक्ता इससे ऊपर जो दे वह उसकी मर्ज़ी है, और उस पर कर लगता है।"),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "मेरी ग्रेच्युटी $1 बनती है, जिसमें से $2 कर-मुक्त है।"),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "नौकरी के दौरान मिली मेरी ग्रेच्युटी $1 है, पूरी कर योग्य।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>एक साल से कम की बात तय नहीं है।</b> तय अवधि पूरी होने पर धारा 53 पाँच साल की शर्त हटाती है और एक साल का कोई न्यूनतम नहीं बताती। पर सरकारी प्रेस नोट कहते हैं कि ग्रेच्युटी “एक साल की लगातार सेवा के बाद” शुरू होती है। नियोक्ता मना कर सकता है; उससे वजह लिखित में माँगें।",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "यह उस लिखित अनुबंध के लिए है जो अपनी आख़िरी तारीख़ तक चला। आपने पहले इस्तीफ़ा दिया हो, तो पाँच साल की शर्त फिर भी लग सकती है।",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "संहिता यह साफ़ नहीं बताती कि अधूरा साल कैसे गिनें, इसलिए इसे अंदाज़ा मानें। इस पन्ने पर दिखा कर मुख्य नतीजे पर है, इस आँकड़े पर नहीं।",
    "Contract ended, death, still working, government job":
        "अनुबंध ख़त्म, मृत्यु, अभी नौकरी में, सरकारी नौकरी",
    "DA and total pay. Can raise your gratuity":
        "DA और कुल वेतन। इससे आपकी ग्रेच्युटी बढ़ सकती है",
    "Salary, regime and age":
        "वेतन, व्यवस्था और उम्र",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "एक साल से कम की बात तय नहीं है। तय अवधि पूरी होने पर धारा 53 पाँच साल की शर्त हटाती है और एक साल का कोई न्यूनतम नहीं बताती। पर सरकारी प्रेस नोट कहते हैं कि ग्रेच्युटी “एक साल की लगातार सेवा के बाद” शुरू होती है। नियोक्ता मना कर सकता है; उससे वजह लिखित में माँगें।",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "सेवा के ठीक-ठीक समय से: लगभग $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "सामाजिक सुरक्षा संहिता, 2020 कहती है कि तय अवधि के अनुबंध की ग्रेच्युटी “आनुपातिक आधार पर” दी जाती है: जितने समय आपने काम किया, उसी हिसाब से। ठीक $1 गिनने पर: $2 × 15 ÷ 26 × $3 साल = $4$5।"),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "कर्मचारी की मृत्यु हुई हो, तो सामाजिक सुरक्षा संहिता, 2020 कहती है कि ग्रेच्युटी “आनुपातिक आधार पर” दी जाती है: जितने समय काम किया, उसी हिसाब से। अपंगता के लिए वह ऐसा नहीं कहती। ठीक $1 गिनने पर: $2 × 15 ÷ 26 × $3 साल = $4$5।"),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", जो $1 की अधिकतम सीमा तक सीमित है"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "इस पन्ने का मुख्य नतीजा $1 दिखाता है, क्योंकि वह सिर्फ़ पूरे साल गिनता है।"),
]
