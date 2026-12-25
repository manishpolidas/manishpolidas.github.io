"""Hindi page hi/vehicle-down-payment-planner/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/vehicle_basic.py (_down, the form), static/t/veh-b-down.js with t/veh-b-lib.js and
t/loan-lib.js. Shared vehicle-loan words and spans are in calc/vehicle_loan_emi_calculator.py."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import VEH_P, untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, LNK as _LNK, RATE as _R

_LK = r"(₹[\d,.]+(?: lakh| crore)?)"
_SP = r"(\d+ years?(?: \d+ months?)?|\d+ months?)"

PAGE = dict(
    name="गाड़ी के डाउन पेमेंट की योजना",
    title="गाड़ी के डाउन पेमेंट का प्लानर | TaxBachat",
    desc="गाड़ी के लिए बचत: आपकी तय तारीख़ तक कितना डाउन पेमेंट जमा होगा, उसके बाद कितनी EMI बचेगी, और अभी ख़रीदना बनाम रुककर ख़रीदना।",
    blurb="गाड़ी के लिए बचत: तारीख़ तक कितना डाउन पेमेंट होगा, कितनी EMI बचेगी, और अभी ख़रीदना बनाम रुकना।",
    h1="गाड़ी के डाउन पेमेंट की योजना",
    lede="कीमत, ख़रीदने की तारीख़ और अपनी बचत डालें। देखें कि आपके पास कितना डाउन पेमेंट होगा, तब कितना लोन और कितनी EMI चाहिए, और एक तालिका जिसमें "
         "अभी बड़े लोन से ख़रीदने की तुलना रुककर कम लोन लेने से है।",
    small="रिटर्न पक्का नहीं है और उस पर लगने वाला टैक्स नहीं गिना गया है। दर, अवधि या लोन-टू-वैल्यू खाली छोड़ने पर दिखने वाले आँकड़े चुनी गई गाड़ी के लिए "
          "सिर्फ़ उदाहरण हैं, किसी बैंक का आज का ऑफ़र नहीं। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "आपकी बचत बढ़ती है: अभी की बचत अनुमानित रिटर्न पर हर महीने चक्रवृद्धि से बढ़ती है, और हर महीने की बचत महीने के आख़िर में जुड़ती है: बचत × (1 + i)<sup>t</sup> "
        "+ मासिक बचत × ((1 + i)<sup>t</sup> − 1) ÷ i, जहाँ i महीने का रिटर्न है और t महीने।",
        "तब की कीमत: आज की कीमत, ख़रीदने तक के सालों के लिए आपके अनुमानित दाम बढ़ने से बढ़ाई गई।",
        "तब का लोन: कीमत घटा डाउन पेमेंट, बैंक के हिस्से की सीमा के अंदर। EMI सामान्य EMI सूत्र से।",
        "अभी ख़रीदें या रुकें: तालिका अलग-अलग इंतज़ार के बाद ख़रीदना दिखाती है। ज़्यादा इंतज़ार का मतलब बड़ा डाउन पेमेंट और कम ब्याज, पर दाम बढ़ें तो ऊँची कीमत, "
        "और तब तक गाड़ी नहीं। तुलना के लिए सही आँकड़ा “कीमत और ब्याज” है।"]),
          ("इसमें क्या नहीं गिना", [
        "बचत के रिटर्न पर टैक्स, और बचत की क़ीमत में कोई गिरावट।",
        "ख़रीदने से पहले लोन की दर, रोड टैक्स या बीमा में बदलाव; और गाड़ी न होने की आपकी क़ीमत।"]),
          ("सवाल", [
        "कितना डाउन पेमेंट ठीक है? कई गाइड कीमत का 20% या ज़्यादा सुझाते हैं, क्योंकि गाड़ी की क़ीमत जल्दी घटती है और बड़ा डाउन पेमेंट ब्याज घटाता है। यह सलाह है: "
        "आपका बैंक भी कम से कम कुछ माँग सकता है।",
        "रुकना बेहतर है या अभी ख़रीदना? यह लोन की दर, बचत के रिटर्न और कीमत कितनी तेज़ी से बढ़ती है, इस पर निर्भर है। तालिका दोनों तरह का कुल भुगतान दिखाती है ताकि आप तुलना कर सकें।"])])

W = {}

E = {
    # the form (tools/vehicle_basic.py)
    "On-road price you are saving for": "जिस ऑन-रोड कीमत के लिए बचत कर रहे हैं", "At today’s prices": "आज के दाम पर",
    "Price rise a year, %": "सालाना दाम बढ़ोतरी, %", "Optional: vehicle prices often go up; enter your guess": "वैकल्पिक: गाड़ियों के दाम अक्सर बढ़ते हैं; अपना अनुमान डालें",
    "Months until you buy": "ख़रीदने में कितने महीने", "Or pick a date below": "या नीचे तारीख़ चुनें",
    "Or buy on": "या इस तारीख़ को ख़रीदें", "A date overrides the months": "तारीख़ डालने पर महीने नहीं गिने जाते",
    "Your savings": "आपकी बचत", "Savings you have now": "अभी की बचत", "Set aside for the down payment": "डाउन पेमेंट के लिए अलग रखी",
    "You add each month": "हर महीने आप जोड़ते हैं", "Expected return, % a year": "अनुमानित रिटर्न, % सालाना", "Not guaranteed; before tax": "पक्का नहीं; टैक्स से पहले",
    "Down payment you would like, % of price": "आप कितना डाउन पेमेंट चाहते हैं, कीमत का %",
    "The loan you would need": "जो लोन चाहिए होगा", "Blank uses an example": "खाली छोड़ें तो उदाहरण लिया जाएगा",
    # what static/t/veh-b-down.js writes
    "Enter the on-road price of the vehicle you are saving for, at today’s prices.": "जिस गाड़ी के लिए बचत कर रहे हैं उसकी ऑन-रोड कीमत डालें, आज के दाम पर।",
    "Enter how many months until you buy, or pick the date.": "ख़रीदने में कितने महीने हैं डालें, या तारीख़ चुनें।",
    "Enter 240 months (20 years) or fewer.": "240 महीने (20 साल) या उससे कम डालें।",
    "That return looks too high: enter the yearly return in per cent, such as 6.": "यह रिटर्न बहुत ज़्यादा लगता है: सालाना रिटर्न प्रतिशत में डालें, जैसे 6।",
    "That covers the whole price: no loan needed.": "इससे पूरी कीमत चुक जाती है: लोन की ज़रूरत नहीं।",
    "Buy now": "अभी ख़रीदें", "Now": "अभी", "Buy after": "कितने समय बाद ख़रीदें", "Vehicle price": "गाड़ी की कीमत",
    "Price plus interest": "कीमत और ब्याज", "Savings by the date": "उस तारीख़ तक बचत", "Vehicle price then": "तब गाड़ी की कीमत",
    "Loan needed": "ज़रूरी लोन", "All the EMIs less the loan": "सारी EMI घटा लोन", "Buying now instead": "इसके बजाय अभी ख़रीदें तो",
    "Returns are not guaranteed and tax on them is not counted. The rate, tenure and loan-to-value left blank use examples for the kind of vehicle, not current offers; the lender’s terms are in your loan agreement. Prices of the vehicle, road tax and insurance change: edit the price rise to suit.":
        "रिटर्न पक्का नहीं है और उस पर टैक्स नहीं गिना गया है। खाली छोड़ी गई दर, अवधि और लोन-टू-वैल्यू गाड़ी के प्रकार के उदाहरण हैं, आज के ऑफ़र नहीं; बैंक की शर्तें "
        "आपके लोन एग्रीमेंट में हैं। गाड़ी की कीमत, रोड टैक्स और बीमा बदलते हैं: दाम बढ़ोतरी अपने हिसाब से बदलें।",
}

# " At the date, your savings fall ₹.. short ...": the last sentence of the hint, when there is one ($n: the amount).
_SHORT = r" At the date, your savings fall " + A + r" short of what the lender would need up front, so you would have to find that too\."
_SHORT_HI = "उस तारीख़ पर बैंक शुरू में जितना चाहेगा, आपकी बचत उससे $2 कम पड़ती है, इसलिए वह भी जुटाना होगा।"
_WAIT = "इससे यह भी होता है कि तब तक गाड़ी आपके पास नहीं होगी, जिसकी क़ीमत यहाँ नहीं गिनी गई।"

P = [
    (r"^In " + _SP + r" you could put down <em>" + A + r"</em>$", "$1 में आप <em>$2</em> डाउन पेमेंट दे सकेंगे"),
    (r"^Buying now, your down payment is <em>" + A + r"</em>$", "अभी ख़रीदें तो आपका डाउन पेमेंट <em>$1</em> है"),
    (r"^That leaves a loan of " + _LK + r" and an EMI of " + A + r" over " + _SP + r" at " + _R + r"\.$",
     "इसके बाद $1 का लोन बचता है, और $4 पर $3 के लिए $2 की EMI।"),
    (r"^Buy in " + _SP + r"$", "$1 बाद ख़रीदें"),
    # the hint: built from up to four sentences
    (r"^Waiting " + _SP + r" saves " + A + r" of interest, but ([^<]+?\.) It also leaves you without the vehicle meanwhile, which this does not put a figure on\. ([^<]+)$",
     "$1 रुकने से ब्याज में $2 बचते हैं, $3 " + _WAIT + " $4"),
    (r"^Waiting " + _SP + r" adds " + A + r" of interest, but ([^<]+?\.) It also leaves you without the vehicle meanwhile, which this does not put a figure on\. ([^<]+)$",
     "$1 रुकने से ब्याज $2 बढ़ता है, $3 " + _WAIT + " $4"),
    (r"^the price you pay \(price plus interest\) is " + A + r" higher because of the price rise\.$", "पर दाम बढ़ने से आपका कुल भुगतान (कीमत और ब्याज) $1 ज़्यादा है।"),
    (r"^the price you pay \(price plus interest\) is " + A + r" lower\.$", "और आपका कुल भुगतान (कीमत और ब्याज) $1 कम है।"),
    (r"^the price plus interest is about the same\.$", "और कीमत व ब्याज मिलाकर लगभग उतना ही है।"),
    (r"^A down payment of " + _R + r" of the price is reached in no time: you already have it\." + _SHORT + r"$", "कीमत का $1 डाउन पेमेंट तुरंत हो जाता है: वह आपके पास पहले से है। " + _SHORT_HI),
    (r"^A down payment of " + _R + r" of the price is reached in no time: you already have it\.$", "कीमत का $1 डाउन पेमेंट तुरंत हो जाता है: वह आपके पास पहले से है।"),
    (r"^A down payment of " + _R + r" of the price is reached in " + _SP + r"\." + _SHORT + r"$", "कीमत का $1 डाउन पेमेंट $2 में जमा हो जाता है। " + _SHORT_HI.replace("$2", "$3")),
    (r"^A down payment of " + _R + r" of the price is reached in " + _SP + r"\.$", "कीमत का $1 डाउन पेमेंट $2 में जमा हो जाता है।"),
    (r"^A down payment of " + _R + r" is not reached within 20 years at this saving rate\." + _SHORT + r"$", "इस रफ़्तार की बचत से $1 डाउन पेमेंट 20 साल में भी नहीं होता। " + _SHORT_HI),
    (r"^A down payment of " + _R + r" is not reached within 20 years at this saving rate\.$", "इस रफ़्तार की बचत से $1 डाउन पेमेंट 20 साल में भी नहीं होता।"),
    # the working
    (r"^Today’s savings grown at " + _R + r" a year \(" + _R + r" a month\) for (\d+) months, plus " + A + r" added at the end of each month$",
     "आज की बचत $1 सालाना ($2 महीना) पर $3 महीने बढ़ी, साथ में हर महीने के आख़िर में $4 जुड़े"),
    (r"^" + A + r" raised " + _R + r" a year for ([\d.]+) years?$", "$1, $3 साल तक $2 सालाना बढ़ाकर"),
    (r"^" + A + r" \(no price rise assumed\)$", "$1 (दाम बढ़ना नहीं माना गया)"),
    (r"^The price less the down payment, kept within the lender’s " + _R + r" funding share$", "कीमत घटा डाउन पेमेंट, बैंक के $1 हिस्से की सीमा के अंदर"),
    (r"^Standard formula on that loan at " + _R + r" for (\d+) months$", "उस लोन पर $1 से $2 महीने का सामान्य सूत्र"),
    (r"^Your savings of " + A + r" as the down payment, on today’s price of " + A + r"$", "आपकी $1 की बचत डाउन पेमेंट के रूप में, आज की $2 की कीमत पर"),
    (r"^For the full month-by-month schedule on the loan, use the " + _LNK + r"vehicle loan EMI calculator(</a>)\.$",
     "लोन का महीने-दर-महीने पूरा हिसाब $1वाहन लोन EMI कैलकुलेटर$2 में देखें।"),
    (r"^Saving for a vehicle: in " + _SP + r" I could put down about " + _LK + r"\.$", "गाड़ी के लिए बचत: $1 में मैं लगभग $2 डाउन पेमेंट दे सकूँगा।"),
]
P = untag(P) + VEH_P
