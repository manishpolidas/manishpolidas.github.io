"""Hindi page hi/full-and-final-settlement-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/leaving.py (the form, taxbox()), static/t/leave-fnf.js and static/t/leave-lib.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

_N = r"([\d.]+)"

PAGE = dict(
    name="फ़ुल एंड फ़ाइनल सेटलमेंट कैलकुलेटर",
    title=f"फ़ुल एंड फ़ाइनल सेटलमेंट (F&F) कैलकुलेटर, हिन्दी में | {C.SITE_NAME}",
    desc="नौकरी छोड़ने पर आख़िरी हिसाब: वेतन, छुट्टी, ग्रेच्युटी और बोनस, घटा नोटिस की कमी, PF और कर, और पैसा मिलने की अंतिम तारीख़।",
    blurb="आख़िरी वेतन में क्या मिलेगा: वेतन, छुट्टी, ग्रेच्युटी, बोनस, घटा नोटिस की कमी, PF और कर, और भुगतान की तारीख़।",
    h1="फ़ुल एंड फ़ाइनल सेटलमेंट कैलकुलेटर",
    lede="नौकरी छोड़ते समय नियोक्ता पर आपका जो बकाया है वह जोड़ें, जो वह वसूल सकता है वह घटाएँ, और देखें कि बैंक खाते में कितना आएगा, "
         "उस पर कितना कर लगेगा और भुगतान कब तक होना है।",
    small="कर 2026-27 का है, साल के पूरे वेतन और सेटलमेंट को मिलाकर। नियोक्ता की वसूली गई नोटिस की कमी कर योग्य वेतन घटाती है, ऐसा "
          "माना गया है। सारी छुट्टी आपकी डाली दर पर नकद मानी गई है। " + SHORT,
    secs=[
        ("फ़ुल एंड फ़ाइनल सेटलमेंट में क्या आता है", [
            "<b>काम किए दिनों का वेतन।</b> आख़िरी महीने के लिए: मासिक कुल वेतन × भुगतान वाले दिन ÷ महीने के दिन।",
            "<b>छुट्टी नकदीकरण।</b> बची छुट्टी के दिन × एक दिन का वेतन, जैसा आपकी छुट्टी नीति तय करे, आम तौर पर मूल वेतन ÷ 30।",
            "<b>ग्रेच्युटी।</b> ज़्यादातर लोगों को पाँच साल की सेवा पर मिलती है। ग्रेच्युटी कैलकुलेटर इस्तेमाल करें। कर-मुक्त हिस्से के "
            "लिए छह महीने से ज़्यादा का अधूरा साल पूरा साल गिना जाता है; छह महीने या कम छोड़ दिया जाता है।",
            "<b>बोनस और दूसरे बकाया।</b> प्रदर्शन बोनस, परिवर्तनीय वेतन, प्रतिपूर्ति और ऑफ़र लेटर में किया गया हर वादा।",
            "<b>मुआवज़ा।</b> छँटनी (retrenchment) का मुआवज़ा या स्वैच्छिक सेवानिवृत्ति (VRS) की रकम, दोनों का कुछ हिस्सा कर-मुक्त।",
            "<b>घटाएँ, जो नियोक्ता वसूल सकता है।</b> नोटिस अवधि की कमी, जॉइनिंग या रिटेंशन बोनस की वापसी, आपका PF, पेशेवर कर और TDS।"]),
        ("भुगतान कब तक होना चाहिए", [
            "वेतन संहिता (Code on Wages), 2019 की धारा 17(2) के तहत, जो 21 नवंबर 2025 से लागू है, हटाए गए, बर्ख़ास्त, छँटनी किए गए "
            "या इस्तीफ़ा देने वाले व्यक्ति का बकाया वेतन <b>दो कार्य दिवसों</b> में देना होता है।",
            "कैलकुलेटर आपके आख़िरी दिन में दो कार्य दिवस जोड़ता है (शनिवार-रविवार छोड़कर; उसे आपकी छुट्टियों का पता नहीं)। घड़ी इस्तीफ़े "
            "के दिन से चलती है या आख़िरी दिन से, इस पर राय अलग है; नियोक्ता आम तौर पर आख़िरी दिन से गिनते हैं।",
            "ग्रेच्युटी की अपनी समय सीमा सामाजिक सुरक्षा संहिता में है। भुगतान देर से हो तो पहले HR को लिखें, फिर अपने राज्य के श्रम "
            "प्राधिकरण को।"]),
        ("नोटिस अवधि का जोखिम", [
            "पूरा नोटिस दिए बिना जाएँ तो, अनुबंध में लिखा हो तो, नियोक्ता कम दिनों का वेतन वसूल सकता है। कैलकुलेटर एक दिन = मासिक वेतन "
            "÷ 30 लेता है, मूल वेतन या कुल वेतन पर, जैसा आप चुनें। अनुबंध अलग-अलग होते हैं: अपना पढ़ें।",
            "कुल वेतन पर वसूली मूल वेतन वाली से दोगुनी से भी ज़्यादा हो सकती है। इस्तीफ़े से पहले देखें कि आपका पत्र कौन सा लिखता है।",
            "वसूली आपके बकाये से ज़्यादा हो तो आप पर पैसा बकाया हो सकता है। वेतन संहिता वेतन से कटौती सीमित करती है (धारा 18); बाकी "
            "आपके और नियोक्ता के बीच का दीवानी मामला है।",
            "HR से लिखित में नोटिस माफ़ करने, घटाने, छुट्टी में समायोजित करने या ख़रीदने को कहें। जवाब रखें।",
            "विवाद कुछ भी हो, रिलीविंग लेटर और Form 130 आपका हक़ है; सेटलमेंट रोका जाए तो माँगते रहें।"]),
        ("स्टेटमेंट पर क्या जाँचें", [
            "भुगतान वाले दिन आपके आख़िरी कार्य दिवस से मेल खाते हैं, और बिना वेतन वाली छुट्टी सही है।",
            "छुट्टी का बैलेंस छुट्टी रिकॉर्ड से, और दिन की दर नीति से मेल खाती है।",
            "पाँच साल की सेवा हो (निश्चित अवधि वाले कर्मचारियों के लिए एक साल) तो ग्रेच्युटी दिखती है।",
            "नोटिस की वसूली अनुबंध में लिखे आधार पर, सही दिनों के लिए है।",
            "कटा कर: साल का कुल TDS आपके वेतन के कर से मेल खाता है; कोई रिफंड हो तो रिटर्न में माँगें।",
            "महीने का नियोक्ता PF जमा है; आपके UAN में नौकरी छोड़ने की तारीख़ दिखती है। PF का दावा और ट्रांसफ़र अलग से करें।"]),
        ("कर कैसे निकलता है", [
            "<b>आख़िरी महीने का वेतन, बोनस, नोटिस वेतन।</b> वेतन की तरह कर योग्य।",
            "<b>छुट्टी नकदीकरण।</b> कर योग्य, सिवाय रिटायरमेंट या इस्तीफ़े पर छूट वाले हिस्से के: रकम, ₹25 लाख, 10 महीने का वेतन और सेवा "
            "के हर साल के 30 दिन के वेतन में सबसे कम।",
            "<b>ग्रेच्युटी।</b> ग्रेच्युटी कैलकुलेटर की सीमाओं तक कर-मुक्त।",
            "<b>छँटनी का मुआवज़ा।</b> रकम, ₹5 लाख, और सेवा के हर साल के 15 दिन के औसत वेतन में सबसे कम तक कर-मुक्त।",
            "<b>VRS का मुआवज़ा।</b> ₹5 लाख तक कर-मुक्त, जीवन में एक बार, अगर योजना नियमों पर खरी हो।",
            "<b>लौटाया गया बोनस।</b> इस टूल में कर के लिए नहीं घटाया जाता; अगले साल लौटाएँ तो रिटर्न के बारे में CA से पूछें।"]),
        ("सवाल", [
            "<b>समय पर भुगतान न हो तो?</b> HR से लिखित में पूछें और दो कार्य दिवस का नियम बताएँ। कुछ न हो तो अपने राज्य के श्रम "
            "प्राधिकरण से शिकायत करें; वकील मदद कर सकता है।",
            "<b>क्या लैपटॉप लौटाने तक नियोक्ता सेटलमेंट रोक सकता है?</b> कई अनुबंध ऐसा कहते हैं। वेतन संहिता भुगतान को क्लियरेंस पर "
            "निर्भर नहीं करती, पर विवाद धीमा हो सकता है; कंपनी का सामान लौटाकर रसीद लें।",
            "<b>नोटिस ख़रीदने (buy-out) पर कर लगता है?</b> आप नियोक्ता को कमी का पैसा दें तो यह वसूली है; नियोक्ता आपको नोटिस वेतन दे "
            "तो वह कर योग्य वेतन है।"]),
    ])

W = {}

E = {
    # the form (tools/leaving.py)
    "Your last month": "आपका आख़िरी महीना", "Employer": "नियोक्ता",
    "Needed for the tax-free parts of leave, gratuity and retrenchment compensation": "छुट्टी, ग्रेच्युटी और छँटनी मुआवज़े के कर-मुक्त हिस्से के लिए ज़रूरी",
    "Shows the date your payment is due, and ends your service": "इससे भुगतान की अंतिम तारीख़ दिखती है, और आपकी सेवा ख़त्म होती है",
    "Monthly gross pay": "मासिक कुल वेतन", "All pay for a full month, before deductions": "पूरे महीने का सारा वेतन, कटौतियों से पहले",
    "Monthly basic pay and DA": "मासिक मूल वेतन और DA", "Days you are paid for in the last month": "आख़िरी महीने में जितने दिनों का वेतन मिलेगा",
    "Days in that month": "उस महीने के दिन", "Your payslip may use 30 or 26": "आपकी वेतन पर्ची 30 या 26 ले सकती है",
    "What you are owed": "आपका बकाया", "Leave days to be encashed": "नकद होने वाली छुट्टी के दिन",
    "Tax-free for at most 30 days for each year of service": "सेवा के हर साल के ज़्यादा से ज़्यादा 30 दिन तक कर-मुक्त",
    "Pay for one day of leave": "एक दिन की छुट्टी का वेतन", "Leave blank to use basic pay ÷ 30": "खाली छोड़ें तो मूल वेतन ÷ 30 लिया जाएगा",
    "Gratuity": "ग्रेच्युटी", "Use the gratuity calculator; blank if none": "ग्रेच्युटी कैलकुलेटर इस्तेमाल करें; न हो तो खाली",
    "Bonus, incentive or other dues": "बोनस, इंसेंटिव या दूसरे बकाया", "Notice pay the employer pays you": "नियोक्ता से मिलने वाला नोटिस वेतन",
    "Only if the employer ends your job and pays in place of notice": "सिर्फ़ तब, जब नियोक्ता नौकरी ख़त्म करे और नोटिस के बदले वेतन दे",
    "Compensation for losing your job": "नौकरी जाने का मुआवज़ा", "Retrenchment compensation": "छँटनी (retrenchment) का मुआवज़ा",
    "Voluntary retirement scheme": "स्वैच्छिक सेवानिवृत्ति योजना (VRS)", "Amount of that compensation": "उस मुआवज़े की रकम",
    "What may be taken off": "क्या कट सकता है", "Notice period in your contract, in days": "अनुबंध में नोटिस अवधि, दिनों में",
    "Notice days you serve": "जितने दिन नोटिस में काम करेंगे",
    "Count days you work, not days the employer waives": "काम के दिन गिनें, नियोक्ता के माफ़ किए दिन नहीं",
    "Shortfall is recovered on": "कमी की वसूली किस पर", "Gross pay": "कुल वेतन", "Your offer letter says which": "आपका ऑफ़र लेटर बताता है कौन सा",
    "Joining or retention bonus to repay": "लौटाना वाला जॉइनिंग या रिटेंशन बोनस", "Repaid out of the settlement": "सेटलमेंट में से लौटाया जाता है",
    "PF taken from this month’s pay": "इस महीने के वेतन से कटा PF", "Your share, usually 12% of basic": "आपका हिस्सा, आम तौर पर मूल वेतन का 12%",
    "Tax (TDS) already deducted this year": "इस साल पहले से कटा कर (TDS)",
    "Add up your payslips; this month’s TDS is worked out below": "अपनी वेतन पर्चियाँ जोड़ें; इस महीने का TDS नीचे निकाला गया है",
    "Salary paid earlier this year": "इस साल पहले मिला वेतन",
    "Gross salary from all employers this tax year, before the standard deduction, not counting this settlement. Include pay for the months you already worked.":
        "इस कर वर्ष में सभी नियोक्ताओं से कुल वेतन, मानक कटौती से पहले, इस सेटलमेंट के बिना। जिन महीनों में काम कर चुके हैं उनका वेतन भी जोड़ें।",
    "Gratuity calculator": "ग्रेच्युटी कैलकुलेटर", "Tax on an EPF withdrawal": "EPF निकासी पर कर",
    # the result (static/t/leave-fnf.js)
    "Enter your monthly gross pay and basic pay.": "अपना मासिक कुल वेतन और मूल वेतन डालें।",
    "Days paid in the last month can’t be more than the days in that month.": "आख़िरी महीने के भुगतान वाले दिन उस महीने के दिनों से ज़्यादा नहीं हो सकते।",
    "Notice days can’t be negative.": "नोटिस के दिन शून्य से कम नहीं हो सकते।",
    "Enter the date you joined and your last working day. The tax-free parts of leave encashment, gratuity and retrenchment compensation count your years of service.":
        "नौकरी शुरू करने की तारीख़ और आख़िरी कार्य दिवस डालें। छुट्टी नकदीकरण, ग्रेच्युटी और छँटनी मुआवज़े के कर-मुक्त हिस्से आपकी सेवा के साल गिनते हैं।",
    "Your last working day must be on or after the day you joined.": "आख़िरी कार्य दिवस नौकरी शुरू करने के दिन या उसके बाद का होना चाहिए।",
    "Your service": "आपकी सेवा", "Years counted": "गिने गए साल",
    "For gratuity and retrenchment, a part year over six months counts as a full year": "ग्रेच्युटी और छँटनी के लिए छह महीने से ज़्यादा का अधूरा साल पूरा साल गिना जाता है",
    "Salary for the last month": "आख़िरी महीने का वेतन", "Leave encashment": "छुट्टी नकदीकरण", "As you entered it": "जैसा आपने डाला",
    "Bonus and other dues": "बोनस और दूसरे बकाया", "Notice pay from the employer": "नियोक्ता से नोटिस वेतन",
    "Voluntary retirement compensation": "स्वैच्छिक सेवानिवृत्ति का मुआवज़ा", "Total you are owed": "आपका कुल बकाया",
    "Less joining or retention bonus repaid": "घटाएँ: लौटाया गया जॉइनिंग या रिटेंशन बोनस", "Less PF": "घटाएँ: PF",
    "Less professional tax": "घटाएँ: पेशेवर कर", "Tax-free leave encashment": "कर-मुक्त छुट्टी नकदीकरण", "Tax-free gratuity": "कर-मुक्त ग्रेच्युटी",
    "Tax-free parts": "कर-मुक्त हिस्से", "Taxable settlement": "कर योग्य सेटलमेंट",
    "Total owed less tax-free parts and the notice shortfall": "कुल बकाया, घटा कर-मुक्त हिस्से और नोटिस की कमी",
    "Tax on the year": "साल का कर", "Less tax already deducted this year": "घटाएँ: इस साल पहले से कटा कर",
    "TDS to deduct now": "अभी काटने वाला TDS", "Never below nil": "कभी शून्य से कम नहीं", "Net amount to your bank": "आपके बैंक में आने वाली रकम",
    "Notice shortfall": "नोटिस की कमी", "Bonus repaid": "लौटाया गया बोनस", "Tax (TDS) now": "अभी का कर (TDS)", "Net amount": "शुद्ध रकम",
    "Check each line against the statement from HR. Ask for Form 130 (the salary tax certificate) and your relieving letter.":
        "हर पंक्ति HR के स्टेटमेंट से मिलाएँ। Form 130 (वेतन का कर प्रमाणपत्र) और रिलीविंग लेटर माँगें।",
}

P = [
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 से $2 तक, आख़िरी दिन मिलाकर"),
    (r"^You receive " + EM + A + EM2 + r"$", "आपको $1$2$3 मिलेंगे"),
    (r"^You owe about " + EM + A + EM2 + r"$", "आप पर लगभग $1$2$3 बकाया है"),
    (r"^Due by " + D + r" \(two working days after your last day, weekends skipped\)\. Total owed " + A + r"; tax on it about " + A + r"\.$",
     "$1 तक देय (आख़िरी दिन के दो कार्य दिवस बाद, शनिवार-रविवार छोड़कर)। कुल बकाया $2; उस पर कर लगभग $3।"),
    (r"^Total owed " + A + r"; tax on it about " + A + r"\.$", "कुल बकाया $1; उस पर कर लगभग $2।"),
    (r"^" + A + r" × " + _N + r" ÷ " + _N + r" days$", "$1 × $2 ÷ $3 दिन"),
    (r"^" + _N + r" days × " + A + r"$", "$1 दिन × $2"),
    (r"^Less notice shortfall$", "घटाएँ: नोटिस की कमी"),
    (r"^" + _N + r" days ÷ 30 × " + A + r" gross pay$", "$1 दिन ÷ 30 × $2 कुल वेतन"),
    (r"^" + _N + r" days ÷ 30 × " + A + r" basic pay$", "$1 दिन ÷ 30 × $2 मूल वेतन"),
    (r"^The lowest of the cash, ₹25 lakh, 10 months’ basic pay and " + _N + r" days ÷ 30 × " + A + r" \(at most 30 days × " + _N
     + r" years of service = " + _N + r" days\)$",
     "नकद रकम, ₹25 लाख, 10 महीने का मूल वेतन और $1 दिन ÷ 30 × $2 में सबसे कम (ज़्यादा से ज़्यादा 30 दिन × $3 साल की सेवा = $4 दिन)"),
    (r"^The lowest of the gratuity, ₹20 lakh and basic pay × 15 ÷ 26 × (\d+) years$", "ग्रेच्युटी, ₹20 लाख और मूल वेतन × 15 ÷ 26 × $1 साल में सबसे कम"),
    (r"^Leave " + A + r", gratuity " + A + r", compensation " + A + r"$", "छुट्टी $1, ग्रेच्युटी $2, मुआवज़ा $3"),
    (r"^Your salary " + A + r" plus the taxable settlement, (\d{4}-\d{2}) (new|old) regime$", "आपका वेतन $1 और कर योग्य सेटलमेंट, $2 $3 व्यवस्था"),
    (r"^<b>You may owe your employer\.</b> The deductions are more than the payment, by " + A + r"\. The Code on Wages limits deductions from wages \(section 18\); ask HR how a shortfall will be settled and get it in writing\.$",
     "<b>आप पर नियोक्ता का पैसा बकाया हो सकता है।</b> कटौतियाँ भुगतान से $1 ज़्यादा हैं। वेतन संहिता (Code on Wages) वेतन से कटौती सीमित "
     "करती है (धारा 18); HR से पूछें कि कमी कैसे निपटेगी, और लिखित में लें।"),
    (r"^<b>More leave than the law counts\.</b> You have " + _N + r" days to encash, but for the tax-free part only " + _N + r" days count \(30 days for each year of service\)\. The rest is taxed as salary\.$",
     "<b>क़ानून जितनी गिनता है उससे ज़्यादा छुट्टी।</b> आपके $1 दिन नकद होने हैं, पर कर-मुक्त हिस्से के लिए सिर्फ़ $2 दिन गिने जाते हैं "
     "(सेवा के हर साल के 30 दिन)। बाकी पर वेतन की तरह कर लगता है।"),
    (r"^<b>Notice period\.</b> You are " + _N + r" days short of the " + _N + r"-day notice, which costs " + A + r" on gross pay\. Check your contract, and ask for a waiver or to adjust it against leave\.$",
     "<b>नोटिस अवधि।</b> आप $2 दिन के नोटिस से $1 दिन कम हैं, जिसकी क़ीमत कुल वेतन पर $3 है। अपना अनुबंध देखें, और माफ़ी या छुट्टी में "
     "समायोजन माँगें।"),
    (r"^<b>Notice period\.</b> You are " + _N + r" days short of the " + _N + r"-day notice, which costs " + A + r" on basic pay\. Check your contract, and ask for a waiver or to adjust it against leave\.$",
     "<b>नोटिस अवधि।</b> आप $2 दिन के नोटिस से $1 दिन कम हैं, जिसकी क़ीमत मूल वेतन पर $3 है। अपना अनुबंध देखें, और माफ़ी या छुट्टी में "
     "समायोजन माँगें।"),
    (r"^Salary paid earlier in the year was entered as " + A + r"; leave it at 0 and the tax shown will be wrong if you earned before this month\.$",
     "साल में पहले मिला वेतन $1 डाला गया है; इस महीने से पहले कमाई हुई हो और इसे 0 छोड़ें, तो दिखाया गया कर गलत होगा।"),
    (r"^My full and final settlement works out at " + A + r" after tax and recoveries\.$", "कर और वसूली के बाद मेरा फ़ुल एंड फ़ाइनल सेटलमेंट $1 बनता है।"),
]

# Keys another Hindi page already translates: its wording is kept.
for _k in ("Your last working day must be on or after the day you joined.",):
    E.pop(_k, None)
