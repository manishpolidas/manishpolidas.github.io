"""Hindi page hi/vehicle-loan-eligibility-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/vehicle_basic.py (_elig, the form), static/t/veh-b-elig.js with t/veh-b-lib.js and
t/loan-lib.js. The words it shares with the vehicle loan EMI page (kind of vehicle, rate, tenure, spans) are in
calc/vehicle_loan_emi_calculator.py."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import VEH_P, untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, LNK as _LNK, RATE as _R

_LK = r"(₹[\d,.]+(?: lakh| crore)?)"
_SP = r"(\d+ years?(?: \d+ months?)?|\d+ months?)"

PAGE = dict(
    name="वाहन लोन पात्रता कैलकुलेटर",
    title="वाहन लोन पात्रता कैलकुलेटर | TaxBachat",
    desc="अपनी आय, चल रही EMI और बैंक की EMI-से-आय सीमा डालें: देखें कितना वाहन लोन मिल सकता है, कितनी महँगी गाड़ी ले सकते हैं, और मोटे नियम से जाँच।",
    blurb="आपकी आय कितना वाहन लोन सँभाल सकती है, गाड़ी की ज़्यादा से ज़्यादा कीमत, और ख़रीदने से पहले एक मोटे नियम की जाँच।",
    h1="वाहन लोन पात्रता कैलकुलेटर",
    lede="अपनी आय, अभी चल रही EMI और बैंक की EMI-से-आय सीमा डालें, और देखें सबसे बड़ी EMI, सबसे बड़ा लोन और गाड़ी की ज़्यादा से ज़्यादा कीमत। "
         "फिर किसी कीमत को एक आसान मोटे नियम (rule of thumb) से जाँचें।",
    small="यह अनुमान है, लोन की मंज़ूरी नहीं: बैंक क्रेडिट हिस्ट्री, नौकरी और उम्र भी देखते हैं। दर, अवधि या लोन-टू-वैल्यू खाली छोड़ने पर दिखने वाले आँकड़े "
          "चुनी गई गाड़ी के लिए सिर्फ़ उदाहरण हैं, किसी बैंक का आज का ऑफ़र नहीं। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "EMI की गुंजाइश: आय (आपकी और सह-आवेदक की) × बैंक की EMI-से-आय सीमा, घटा अभी चल रही EMI। यही सबसे बड़ी नई EMI है। सीमा बैंक की नीति है; "
        "कई बैंक आय का लगभग आधा मानते हैं, पर यह कम या ज़्यादा हो सकता है।",
        "सबसे बड़ा लोन: वह लोन जिसकी EMI आपकी अवधि में इतनी हो: EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r।",
        "गाड़ी की सबसे ऊँची कीमत: डाउन पेमेंट + लोन, या लोन ÷ बैंक का हिस्सा, जो भी बड़ा हो: बैंक के हिस्से की सीमा से कम से कम डाउन पेमेंट तय होता है।",
        "मोटा नियम: एक आम सलाह “20/4/10” है: कम से कम 20% डाउन पेमेंट, 4 साल से ज़्यादा का लोन नहीं, और गाड़ी का ख़र्च आय के 10% से कम। यह सलाह है, "
        "कोई क़ानून या बैंक की शर्त नहीं, और हर अंक बदला जा सकता है। यहाँ यह सिर्फ़ EMI पर लगाया गया है, जो नरम रूप है, क्योंकि ईंधन, बीमा और रखरखाव भी ख़र्च हैं।"]),
          ("एक उदाहरण", [
        "₹80,000 महीने की शुद्ध आय, ₹8,000 की चल रही EMI, 50% सीमा, 9.5% पर 5 साल, बैंक 85% देता है।",
        "EMI की गुंजाइश ₹40,000; चल रही EMI के बाद ₹32,000; सबसे बड़ा लोन ₹15,23,674; गाड़ी की सबसे ऊँची कीमत ₹17,92,558।",
        "ये क़दम दिखाने के लिए गढ़े गए गोल आँकड़े हैं; आपके बैंक के आँकड़े अलग होंगे।"]),
          ("सह-आवेदक", [
        "सह-आवेदक की आय जोड़ने से सबसे बड़ी EMI बढ़ती है, पर लोन की ज़िम्मेदारी उनकी भी उतनी ही होती है। उनकी चल रही EMI भी अपनी EMI में जोड़ें।",
        "बैंक किराया या बोनस जैसी कुछ आय का सिर्फ़ एक हिस्सा गिन सकते हैं। उतनी ही रकम डालें जिसका आपको भरोसा हो।"]),
          ("सवाल", [
        "FOIR क्या है? Fixed obligations to income ratio: महीने की आय का वह हिस्सा जो EMI में जाता है। कितनी सीमा मानी जाए, यह बैंक तय करता है: उससे पूछें।",
        "क्या मोटा नियम मेरे लिए सही है? यह समझदारी की सलाह है, शर्त नहीं। बड़ा डाउन पेमेंट या छोटी अवधि ब्याज कम रखती है; पक्की और ऊँची आय हो तो ज़्यादा भी चल सकता है।",
        "क्या क्रेडिट स्कोर मायने रखता है? हाँ, और अक्सर इससे मिलने वाली दर बदलती है। यह कैलकुलेटर उसे नहीं देखता; अलग-अलग दरें डालकर असर देखें।"])])

W = {}

E = {
    # the form (tools/vehicle_basic.py)
    "Income": "आय",
    "Your net monthly income": "आपकी महीने की शुद्ध आय", "Take-home pay or business income after tax": "हाथ में आने वाला वेतन या टैक्स के बाद कारोबार की आय",
    "Co-applicant’s net monthly income": "सह-आवेदक की महीने की शुद्ध आय", "Optional: a spouse or parent who applies with you": "वैकल्पिक: पति/पत्नी या माता-पिता जो आपके साथ आवेदन करें",
    "EMIs you already pay each month": "हर महीने अभी चल रही EMI", "Add the co-applicant’s too": "सह-आवेदक की भी जोड़ें",
    "Lender’s terms": "बैंक की शर्तें", "EMI-to-income limit, %": "EMI-से-आय सीमा, %",
    "Often called FOIR. Lenders differ: blank uses an example of 50": "इसे अक्सर FOIR कहते हैं। बैंक अलग-अलग होते हैं: खाली छोड़ें तो 50 का उदाहरण लिया जाएगा",
    "Your plan": "आपकी योजना", "Down payment you have": "आपके पास डाउन पेमेंट", "In rupees": "रुपये में",
    "A price you have in mind": "आपके मन में कोई कीमत",
    "Optional: on-road price, to check it against the limit and the rule of thumb": "वैकल्पिक: ऑन-रोड कीमत, ताकि उसे सीमा और मोटे नियम से जाँचा जाए",
    "Rule of thumb, editable": "मोटा नियम (rule of thumb), बदला जा सकता है",
    "Down payment at least, %": "डाउन पेमेंट कम से कम, %", "Blank uses 20": "खाली छोड़ें तो 20",
    "Tenure at most, years": "अवधि ज़्यादा से ज़्यादा, साल", "Blank uses 4": "खाली छोड़ें तो 4",
    "Vehicle costs at most, % of income": "गाड़ी का ख़र्च ज़्यादा से ज़्यादा, आय का %", "Blank uses 10": "खाली छोड़ें तो 10",
    # what static/t/veh-b-elig.js writes
    "Enter your net monthly income: what reaches your account each month after tax and deductions.":
        "अपनी महीने की शुद्ध आय डालें: टैक्स और कटौतियों के बाद हर महीने खाते में जो आता है।",
    "Enter the share of income your lender lets you commit to EMIs, from 1 to 100 per cent.": "आय का जितना हिस्सा बैंक EMI के लिए मानता है वह डालें, 1 से 100 प्रतिशत तक।",
    "Enter the share of the price your lender funds, from 1 to 100 per cent.": "कीमत का जितना हिस्सा बैंक देता है वह डालें, 1 से 100 प्रतिशत तक।",
    "Income counted": "गिनी गई आय", "Most the lender allows in EMIs": "बैंक EMI में ज़्यादा से ज़्यादा कितना मानता है",
    "Left after existing EMIs": "चल रही EMI के बाद बचा", "Monthly rate and EMIs": "महीने की दर और EMI",
    "Largest loan": "सबसे बड़ा लोन", "Largest vehicle price": "गाड़ी की सबसे ऊँची कीमत", "Down payment that price needs": "उस कीमत के लिए ज़रूरी डाउन पेमेंट",
    "Price − loan": "कीमत − लोन", "Rule of thumb: EMI cap": "मोटा नियम: EMI की सीमा", "Rule of thumb: loan": "मोटा नियम: लोन",
    "Rule of thumb: price": "मोटा नियम: कीमत", "Your price": "आपकी कीमत",
    "The loan whose EMI is that amount: EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r": "वह लोन जिसकी EMI इतनी हो: EMI × (1 − (1 + r)<sup>−n</sup>) ÷ r",
    "Your net monthly income": "आपकी महीने की शुद्ध आय",
    "Vehicle price you have in mind": "आपके मन में गाड़ी की कीमत",
    "Loan it needs (after your down payment and the lender’s share)": "इसके लिए ज़रूरी लोन (आपके डाउन पेमेंट और बैंक के हिस्से के बाद)",
    "None: your down payment covers the price": "कोई नहीं: आपका डाउन पेमेंट पूरी कीमत चुका देता है", "EMI on it": "इस पर EMI",
    "What the lender’s limit allows": "बैंक की सीमा कितना देती है", "What the rule of thumb suggests": "मोटा नियम क्या कहता है",
    "Largest EMI": "सबसे बड़ी EMI", "Down payment needed": "ज़रूरी डाउन पेमेंट",
    "The EMI-to-income limit (often called FOIR), the loan-to-value share, the rate and the income a lender counts are the lender’s own: check your loan agreement or sanction letter. The numbers left blank use examples for the kind of vehicle, not current offers.":
        "EMI-से-आय सीमा (अक्सर FOIR कहते हैं), लोन-टू-वैल्यू का हिस्सा, दर और बैंक कितनी आय गिनता है, ये सब बैंक के अपने हैं: अपना लोन एग्रीमेंट या मंज़ूरी पत्र "
        "(sanction letter) देखें। खाली छोड़े गए खानों में गाड़ी के प्रकार के उदाहरण लिए गए हैं, आज के ऑफ़र नहीं।",
}

P = [
    (r"^You could borrow about <em>" + _LK + r"</em>$", "आपको लगभग <em>$1</em> का लोन मिल सकता है"),
    (r"^An EMI of up to " + A + r" a month at " + _R + r" over " + _SP + r" supports a vehicle priced up to about " + _LK + r"\.$",
     "$2 पर $3 के लिए महीने में $1 तक की EMI से लगभग $4 तक की गाड़ी ली जा सकती है।"),
    (r"^No room for a new EMI at <em>" + _R + r"</em>$", "<em>$1</em> पर नई EMI की गुंजाइश नहीं"),
    (r"^Your existing EMIs of " + A + r" already use up the " + A + r" a month that a " + _R + r" limit allows\. Lenders differ: check yours\.$",
     "आपकी चल रही $1 की EMI पहले ही $3 सीमा से मिलने वाले महीने के $2 पूरे कर देती है। बैंक अलग-अलग होते हैं: अपने बैंक से पूछें।"),
    (r"^Largest EMI \(" + _R + r" of income\)$", "सबसे बड़ी EMI (आय का $1)"),
    (r"^Loan over " + _SP + r"$", "$1 का लोन"),
    (r"^Down payment \(" + _R + r"\)$", "डाउन पेमेंट ($1)"),
    (r"^Lender’s limit \(" + _R + r" of income\)$", "बैंक की सीमा (आय का $1)"),
    (r"^Within the limit: " + A + r" against " + A + r" of room$", "सीमा के अंदर: $2 की गुंजाइश में $1"),
    (r"^Over the limit: " + A + r" against " + A + r" of room$", "सीमा से ऊपर: $2 की गुंजाइश में $1"),
    (r"^Rule of thumb: down payment " + _R + r" or more$", "मोटा नियम: डाउन पेमेंट $1 या ज़्यादा"),
    (r"^Rule of thumb: tenure ([\d.]+) years or less$", "मोटा नियम: अवधि $1 साल या कम"),
    (r"^Rule of thumb: EMI " + _R + r" of income or less$", "मोटा नियम: EMI आय का $1 या कम"),
    (r"^Yes: " + _R + r"$", "हाँ: $1"),
    (r"^No: " + _R + r"$", "नहीं: $1"),
    (r"^Yes: " + _SP + r"$", "हाँ: $1"),
    (r"^No: " + _SP + r"$", "नहीं: $1"),
    (r"^The “([\d.]+)/([\d.]+)/([\d.]+)” idea is a rule of thumb, not a lender’s test: put at least ([\d.]+)% down, borrow for no more than ([\d.]+) years, and keep vehicle costs under ([\d.]+)% of income\. It is only a guideline; here it is applied to the EMI alone, and you can change all three numbers\.$",
     "“$1/$2/$3” एक मोटा नियम है, बैंक की शर्त नहीं: कम से कम $4% डाउन पेमेंट दें, $5 साल से ज़्यादा का लोन न लें, और गाड़ी का ख़र्च आय के $6% से कम रखें। "
     "यह सिर्फ़ सलाह है; यहाँ इसे सिर्फ़ EMI पर लगाया गया है, और आप तीनों अंक बदल सकते हैं।"),
    (r"^" + A + r" yours \+ " + A + r" co-applicant$", "$1 आपकी + $2 सह-आवेदक की"),
    (r"^" + _R + r" of that income$", "उस आय का $1"),
    (r"^" + A + r" − " + A + r"$", "$1 − $2"),
    (r"^" + _R + r" ÷ 12, over (\d+) months$", "$1 ÷ 12, $2 महीनों में"),
    (r"^The larger of loan \+ your down payment \(" + A + r"\) and loan ÷ the lender’s " + _R + r" funding share$",
     "लोन + आपका डाउन पेमेंट ($1) और लोन ÷ बैंक का $2 हिस्सा, इनमें से जो बड़ा हो"),
    (r"^" + _R + r" of " + A + r"$", "$2 का $1"),
    (r"^That EMI over " + _SP + r"$", "वही EMI, $1 तक"),
    (r"^Loan ÷ \(1 − " + _R + r" down payment\)$", "लोन ÷ (1 − $1 डाउन पेमेंट)"),
    (r"^EMI on " + A + r" over (\d+) months$", "$1 पर $2 महीनों की EMI"),
    (r"^A lender also looks at your credit history, job and age, and may count only part of some incomes\. This is an estimate, not a sanction\. To see the EMI on a price, use the "
     + _LNK + r"vehicle loan EMI calculator(</a>)\.$",
     "बैंक आपकी क्रेडिट हिस्ट्री, नौकरी और उम्र भी देखता है, और कुछ आय का सिर्फ़ एक हिस्सा गिन सकता है। यह अनुमान है, लोन की मंज़ूरी नहीं। किसी कीमत पर EMI देखने के लिए "
     "$1वाहन लोन EMI कैलकुलेटर$2 इस्तेमाल करें।"),
    (r"^Based on my income, a vehicle loan could be about " + _LK + r", for a vehicle up to about " + _LK + r"\.$",
     "मेरी आय के हिसाब से लगभग $1 का वाहन लोन मिल सकता है, लगभग $2 तक की गाड़ी के लिए।"),
    # "Copy result" lines "label: value" (TB.msg translates a whole line, else only the label before ": ")
    (r"^(Rule of thumb: (?:down payment|tenure|EMI) [^:<]+): ((?:Yes|No): [^:<]+)$", "$1: $2"),
    (r"^(Lender’s limit \(" + _R + r" of income\)): ((?:Within|Over) the limit: [^<]+)$", "$1: $2"),
    (r"^(Loan it needs \(after your down payment and the lender’s share\)): (None: your down payment covers the price)$", "$1: $2"),
]
P = untag(P) + VEH_P
