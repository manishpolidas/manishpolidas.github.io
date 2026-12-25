"""Hindi page hi/vehicle-loan-emi-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/vehicle_basic.py (_emi, the form), static/t/veh-b-emi.js with t/veh-b-lib.js and t/loan-lib.js.
The words shared by the four vehicle-loan basics pages (kind of vehicle, rate, tenure, loan-to-value, the schedule table,
loan-lib.js spans such as "3 years 6 months") are here too; the other vehicle pages repeat the ones they need."""
import re

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, LNK as _LNK, RATE as _R

_LK = r"(₹[\d,.]+(?: lakh| crore)?)"          # T.lakh() or T.money(): ₹9.6 lakh, ₹74,000
_SP = r"(\d+ years?(?: \d+ months?)?|\d+ months?)"  # TB.loan.span(): 5 years, 1 year 6 months, 10 months
_SAMPLE = ("दर, अवधि या लोन-टू-वैल्यू का खाना खाली छोड़ने पर जो आँकड़े दिखते हैं, वे चुनी गई गाड़ी के लिए सिर्फ़ उदाहरण हैं, "
           "किसी बैंक का आज का ऑफ़र नहीं। उनकी जगह अपना ऑफ़र लिखें।")

PAGE = dict(
    name="वाहन लोन EMI कैलकुलेटर",
    title="वाहन लोन EMI कैलकुलेटर: कार और बाइक | TaxBachat",
    desc="गाड़ी की ऑन-रोड कीमत जोड़ें, डाउन पेमेंट चुनें और देखें कार या बाइक लोन की EMI, कुल ब्याज, फ़ीस समेत असली दर और हर महीने का हिसाब।",
    blurb="ऑन-रोड कीमत जोड़ें, डाउन पेमेंट चुनें और देखें EMI, लोन की असली लागत और हर महीने का हिसाब।",
    h1="वाहन लोन EMI कैलकुलेटर",
    lede="गाड़ी की ऑन-रोड कीमत जोड़ें, डाउन पेमेंट चुनें और देखें आपकी EMI, कुल ब्याज, प्रोसेसिंग फ़ीस गिनकर सालाना असली दर, और महीने-दर-महीने "
         "लोन चुकाने का पूरा हिसाब। कार, दोपहिया, कमर्शियल और पुरानी गाड़ी, सबके लिए।",
    small="ब्याज हर महीने घटते बकाये (reducing balance) पर लगाया गया है; आपके बैंक की राउंडिंग से कुछ रुपये का फ़र्क़ हो सकता है। " + _SAMPLE + " " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "ऑन-रोड कीमत: एक्स-शोरूम कीमत + रजिस्ट्रेशन और रोड टैक्स + बीमा + एक्सेसरीज़ + वारंटी + बाक़ी ख़र्च। रजिस्ट्रेशन, रोड टैक्स और GST "
        "राज्य और गाड़ी के हिसाब से बदलते हैं, इसलिए डीलर के कोटेशन के आँकड़े लें।",
        "लोन: ऑन-रोड कीमत घटा आपका डाउन पेमेंट, पर उतना ही जितना बैंक कीमत का हिस्सा देता है (लोन-टू-वैल्यू)। सीमा आड़े आए तो बाक़ी रकम भी आप देते हैं। "
        "लोन-टू-वैल्यू बैंक की नीति है: अपना लोन एग्रीमेंट देखें।",
        "प्रोसेसिंग फ़ीस: लोन से काटी जाए तो आपको कम रकम मिलती है पर चुकाते पूरी पर हैं; लोन में जोड़ी जाए तो उस पर भी ब्याज लगता है। "
        "दोनों तरह असली दर बढ़ती है, जो यहाँ प्रभावी दर (effective rate) के रूप में दिखती है।",
        "EMI = लोन × r × (1 + r)<sup>n</sup> ÷ ((1 + r)<sup>n</sup> − 1), जहाँ r महीने की दर है और n किस्तों की संख्या। हर महीने बचे लोन पर r का ब्याज लगता है; "
        "EMI का बाक़ी हिस्सा लोन चुकाता है।",
        "प्रभावी दर वह सालाना दर है जिस पर आपको असल में मिली रकम (लोन घटा काटी गई फ़ीस) उन्हीं EMI से चुकती है; इसे आज़माकर (trial) ढूँढा जाता है।"]),
          ("एक उदाहरण", [
        "₹10 लाख एक्स-शोरूम की कार, ₹1 लाख रजिस्ट्रेशन और रोड टैक्स, ₹40,000 बीमा और ₹20,000 एक्सेसरीज़: ऑन-रोड कीमत ₹11,60,000।",
        "₹2 लाख डाउन पेमेंट के बाद लोन ₹9,60,000; 9.5% पर 5 साल के लिए EMI ₹20,162 और कुल ब्याज ₹2,49,707।",
        "ये क़दम दिखाने के लिए गढ़े गए गोल आँकड़े हैं, कोई कोटेशन नहीं।"]),
          ("गाड़ी के प्रकार", [
        "कार, दोपहिया, कमर्शियल, पुरानी: हर एक के लिए दर, अवधि और लोन के हिस्से का एक उदाहरण पहले से भरा है; इसकी जगह अपना ऑफ़र लिखें। आम तौर पर पुरानी गाड़ी "
        "पर अवधि छोटी और लोन का हिस्सा कम होता है, और कमर्शियल गाड़ी का लोन कारोबार के लिए होता है।",
        "गाड़ी की कीमत पर लगने वाले टैक्स (GST, रोड टैक्स, रजिस्ट्रेशन) राज्य, ईंधन और गाड़ी के हिसाब से बदलते हैं: किसी नियम के बजाय डीलर के कोटेशन से लें।"]),
          ("सवाल", [
        "क्या बैंक पूरी ऑन-रोड कीमत देता है? अक्सर नहीं। कई बैंक एक्स-शोरूम या ऑन-रोड कीमत का एक हिस्सा देते हैं और बाक़ी डाउन पेमेंट के रूप में माँगते हैं। "
        "यह हिस्सा बैंक की नीति है: अपना लोन एग्रीमेंट देखें।",
        "प्रभावी दर बताई गई दर से ज़्यादा क्यों है? क्योंकि फ़ीस से आपके हाथ में आने वाली रकम घटती है, जबकि EMI वही रहती है।",
        "क्या वाहन लोन पर टैक्स छूट मिलती है? निजी कार लोन के ब्याज पर नहीं। गाड़ी कारोबार या पेशे में इस्तेमाल होती है तो ब्याज और घिसाई (depreciation) का "
        "दावा हो सकता है: कार लोन टैक्स कैलकुलेटर (car loan tax calculator) देखें।"])])

W = {}

_TERMS = ("लोन-टू-वैल्यू, प्रोसेसिंग फ़ीस, लोन जल्दी चुकाने के चार्ज और अवधि आपके बैंक की शर्तें हैं: अपना लोन एग्रीमेंट देखें। खाली छोड़ने पर दिखने वाली दर, "
          "अवधि और लोन-टू-वैल्यू चुनी गई गाड़ी के लिए सिर्फ़ उदाहरण हैं, किसी बैंक का आज का ऑफ़र नहीं।")

E = {
    # the form (tools/vehicle_basic.py): shared with the other vehicle-loan basics pages
    "The vehicle": "गाड़ी", "Kind of vehicle": "गाड़ी का प्रकार",
    "Sets the example rate, tenure and loan share when you leave those blank": "ये खाने खाली छोड़ें तो इससे दर, अवधि और लोन के हिस्से का उदाहरण तय होता है",
    "Car": "कार", "Two-wheeler": "दोपहिया", "Commercial": "कमर्शियल",
    "Ex-showroom price": "एक्स-शोरूम कीमत", "Or the full price if that is all you know": "या पूरी कीमत, अगर सिर्फ़ वही पता हो",
    "Registration and road tax": "रजिस्ट्रेशन और रोड टैक्स", "Varies by state and vehicle: use your dealer’s quote": "राज्य और गाड़ी के हिसाब से बदलता है: डीलर का कोटेशन देखें",
    "Insurance": "बीमा", "First-year premium": "पहले साल का प्रीमियम", "Accessories": "एक्सेसरीज़", "Extended warranty": "एक्सटेंडेड वारंटी",
    "Other charges": "बाक़ी ख़र्च", "Handling, fastag, anything else on the quote": "हैंडलिंग, फ़ास्टैग, कोटेशन में और जो भी हो",
    "Paying for it": "भुगतान कैसे", "Down payment": "डाउन पेमेंट", "What you pay yourself": "जो आप अपनी जेब से देते हैं",
    "Down payment is": "डाउन पेमेंट है", "Rupees": "रुपये में", "% of on-road price": "ऑन-रोड कीमत का %",
    "Share of the price your lender funds, %": "कीमत का कितना हिस्सा बैंक देता है, %", "Loan-to-value: check your loan agreement": "लोन-टू-वैल्यू (LTV): अपना लोन एग्रीमेंट देखें",
    "That share is of the": "यह हिस्सा किसका है", "On-road price": "ऑन-रोड कीमत",
    "The loan": "लोन", "Interest rate, % a year": "ब्याज दर, % सालाना", "As in your offer; blank uses an example": "जैसी आपके ऑफ़र में है; खाली छोड़ें तो उदाहरण लिया जाएगा",
    "Tenure": "अवधि", "Blank uses an example for the kind of vehicle": "खाली छोड़ें तो गाड़ी के प्रकार का उदाहरण लिया जाएगा",
    "Tenure is in": "अवधि किसमें है", "Years": "साल",
    "Processing fee": "प्रोसेसिंग फ़ीस", "Include any GST: check your loan agreement": "GST हो तो जोड़ें: अपना लोन एग्रीमेंट देखें",
    "Fee is": "फ़ीस है", "% of the loan": "लोन का %", "The fee is": "फ़ीस",
    "Deducted from the loan": "लोन से काटी जाती है", "Added to the loan": "लोन में जोड़ी जाती है", "Paid separately": "अलग से दी जाती है",
    # what static/t/veh-b-emi.js writes
    "Enter the ex-showroom price. If you only know the final on-road price, enter it here and leave the other prices blank.":
        "एक्स-शोरूम कीमत डालें। अगर सिर्फ़ आख़िरी ऑन-रोड कीमत पता है तो वही यहाँ डालें और बाक़ी कीमतें खाली छोड़ें।",
    "A down payment can’t be more than 100% of the price.": "डाउन पेमेंट कीमत के 100% से ज़्यादा नहीं हो सकता।",
    "Your down payment covers the whole price, so there is no loan to work out.": "आपका डाउन पेमेंट पूरी कीमत चुका देता है, इसलिए निकालने को कोई लोन नहीं है।",
    "Loan-to-value can’t be more than 100%.": "लोन-टू-वैल्यू 100% से ज़्यादा नहीं हो सकता।",
    "Enter the share of the price your lender funds, such as 85, or leave it blank.": "कीमत का जितना हिस्सा बैंक देता है वह डालें, जैसे 85, या खाली छोड़ें।",
    "Enter a tenure of at least 1 month.": "कम से कम 1 महीने की अवधि डालें।",
    "Enter a tenure of 10 years (120 months) or less.": "10 साल (120 महीने) या उससे कम की अवधि डालें।",
    "That rate looks too high: enter the yearly rate in per cent, such as 9.5.": "यह दर बहुत ज़्यादा लगती है: सालाना दर प्रतिशत में डालें, जैसे 9.5।",
    "The loan works out to less than ₹1: check the prices, the down payment and the share your lender funds.":
        "लोन ₹1 से कम बनता है: कीमतें, डाउन पेमेंट और बैंक का हिस्सा जाँचें।",
    "Enter the processing fee as a percentage of the loan, from 0 to 100, such as 1.": "प्रोसेसिंग फ़ीस लोन के प्रतिशत में डालें, 0 से 100 तक, जैसे 1।",
    "Added to the on-road price": "ऑन-रोड कीमत में जुड़ा", "Everything above added up": "ऊपर का सब जोड़कर",
    "Most the lender funds": "बैंक ज़्यादा से ज़्यादा कितना देगा", "Loan": "लोन",
    "The smaller of price − down payment and that limit": "कीमत − डाउन पेमेंट और उस सीमा में से जो कम हो",
    "As entered": "जैसा आपने डाला", "Amount the EMI is worked on": "जिस रकम पर EMI निकली", "Loan + fee": "लोन + फ़ीस",
    "Monthly rate": "महीने की दर", "Number of EMIs": "EMI की संख्या", "Growth factor": "बढ़ोतरी गुणक (factor)",
    "(1 + monthly rate) multiplied by itself once for each EMI": "(1 + महीने की दर) को हर EMI के लिए एक बार ख़ुद से गुणा करके",
    "EMI": "EMI", "Amount × monthly rate × factor ÷ (factor − 1)": "रकम × महीने की दर × गुणक ÷ (गुणक − 1)",
    "At 0% the EMI is the amount ÷ the number of EMIs": "0% पर EMI = रकम ÷ EMI की संख्या",
    "Interest": "ब्याज", "Cost of borrowing": "लोन की लागत", "Interest + processing fee": "ब्याज + प्रोसेसिंग फ़ीस",
    "Effective rate": "प्रभावी दर (effective rate)",
    "Rate −1%": "दर −1%", "Rate +1%": "दर +1%", "12 months shorter": "12 महीने कम", "12 months longer": "12 महीने ज़्यादा",
    "What if": "अगर ऐसा हो तो",
    "Loan from the lender": "बैंक से लोन", "You also pay, above the lender’s limit": "बैंक की सीमा से ऊपर, यह भी आप देंगे",
    "Interest in your first EMI": "पहली EMI में ब्याज", "Total interest": "कुल ब्याज", "Total of all EMIs": "सारी EMI का जोड़",
    "Cost of borrowing (interest and fee)": "लोन की लागत (ब्याज और फ़ीस)", "Effective rate with the fee": "फ़ीस समेत प्रभावी दर",
    "Paid from your pocket on day one": "पहले दिन आपकी जेब से", "Total you pay for the vehicle": "गाड़ी के लिए आप कुल कितना देंगे",
    "Loan repaid": "चुकाया गया लोन", "Borrowed": "उधार ली गई रकम", "Principal": "मूलधन",
    "Owed at start": "शुरू में बकाया", "EMI paid": "दी गई EMI", "Owed at end": "आख़िर में बकाया", "Month": "महीना",
    "The fee is added to the loan, so you pay interest on it too.": "फ़ीस लोन में जुड़ी है, इसलिए उस पर भी ब्याज देना होता है।",
    "Loan-to-value, processing fee, charges for paying early and the tenure are your lender’s terms: check your loan agreement. The rate, tenure and loan-to-value shown when you leave them blank are only examples for the kind of vehicle you chose, not what any lender offers now.":
        _TERMS,
}

# loan-lib.js and veh-b-lib.js: spans, the schedule table and its year rows, written on every vehicle-loan page. Each
# page's browser chunk holds only its own module's patterns, so the other vehicle pages add VEH_P to their P.
VEH_P = [
    # loan-lib.js and veh-b-lib.js: spans, the schedule table and the chart legend (shared by the vehicle-loan pages)
    (r"^1 year$", "1 साल"),
    (r"^(\d+) years$", "$1 साल"),
    (r"^1 month$", "1 महीना"),
    (r"^(\d+) months$", "$1 महीने"),
    (r"^(\d+) years? 1 month$", "$1 साल 1 महीना"),
    (r"^(\d+) years? (\d+) months$", "$1 साल $2 महीने"),
    (r"^Year[\s\u00a0](\d+) total$", "साल $1 का जोड़"),
    (r"^Year[\s\u00a0](\d+)$", "साल $1"),
    (r"^" + _R + r" a year$", "$1 सालाना"),
    (r"^Month (\d+)$", "महीना $1"),
]


def _strip(rx, t):
    """A pattern and its template without the tags: <em>, <b>, and links captured as (<a [^>]+>)..(</a>) (whose $n
    are dropped from the template and the rest renumbered)."""
    tag = re.compile(r'</?(?:em|b)>|<b class=\\"ok\\">|<span class=\\"bad\\">|</span>')
    out, keep, i, n = [], {}, 0, 0
    while i < len(rx):
        for lit in (_LNK, "(</a>)"):
            if rx.startswith(lit, i):
                n += 1
                i += len(lit)
                break
        else:
            c = rx[i]
            if c == "\\":
                out.append(rx[i:i + 2])
                i += 2
                continue
            if c == "(" and not rx.startswith("(?", i):
                n += 1
                keep[n] = len(keep) + 1
            out.append(c)
            i += 1
    rx2 = tag.sub("", "".join(out))
    t2 = re.sub(r"\$(\d)", lambda m: "$" + str(keep[int(m.group(1))]) if int(m.group(1)) in keep else "", t)
    t2 = re.sub(r'</?(?:em|b)>|<b class="ok">|<span class="bad">|</span>', "", t2)
    return rx2, t2


def untag(P):
    """P with a tag-less copy after each pattern that has tags or links: "Copy result" and the WhatsApp message carry
    the verdict and the line below it with their tags stripped (static/tools.js T.strip)."""
    out = []
    for rx, t in P:
        out.append((rx, t))
        r2, t2 = _strip(rx, t)
        if r2 != rx:
            out.append((r2, t2))
    return out


P = [
    # vehicle-loan-emi-calculator: the verdict and the result
    (r"^Your EMI: <em>" + A + r"</em>$", "आपकी EMI: <em>$1</em>"),
    (r"^On a " + _LK + r" loan at " + _R + r" for " + _SP + r", you pay " + _LK + r" of interest and " + A + r" as a fee\.$",
     "$1 के लोन पर $2 की दर से $3 में आप $4 ब्याज और $5 फ़ीस देंगे।"),
    (r"^On a " + _LK + r" loan at " + _R + r" for " + _SP + r", you pay " + _LK + r" of interest\.$",
     "$1 के लोन पर $2 की दर से $3 में आप $4 ब्याज देंगे।"),
    (r"^On a " + _LK + r" loan at " + _R + r" for " + _SP + r", you pay " + _LK + r" of interest and " + A
     + r" as a fee\. Rate or tenure not typed, so the example for this kind of vehicle is used: change it to match your offer\.$",
     "$1 के लोन पर $2 की दर से $3 में आप $4 ब्याज और $5 फ़ीस देंगे। दर या अवधि नहीं लिखी, इसलिए इस तरह की गाड़ी का उदाहरण लिया गया है: इसे अपने ऑफ़र के हिसाब से बदलें।"),
    (r"^On a " + _LK + r" loan at " + _R + r" for " + _SP + r", you pay " + _LK
     + r" of interest\. Rate or tenure not typed, so the example for this kind of vehicle is used: change it to match your offer\.$",
     "$1 के लोन पर $2 की दर से $3 में आप $4 ब्याज देंगे। दर या अवधि नहीं लिखी, इसलिए इस तरह की गाड़ी का उदाहरण लिया गया है: इसे अपने ऑफ़र के हिसाब से बदलें।"),
    (r"^(\d+) EMIs \(" + _SP + r"\)$", "$1 EMI ($2)"),
    (r"^EMI " + A + r", interest ([+−]₹[\d,]+) vs now$", "EMI $1, ब्याज अभी के मुक़ाबले $2"),
    (r"^The fee is deducted, so you receive " + A + r" but repay on " + A + r": that is why the effective rate above is higher than " + _R + r"\.$",
     "फ़ीस लोन से कटती है, इसलिए आपको $1 मिलते हैं पर चुकाना $2 पर होता है: इसीलिए ऊपर की प्रभावी दर $3 से ज़्यादा है।"),
    (r"^A processing fee deducted from the loan can’t be as large as the loan \(" + A + r"\)\.$",
     "लोन से कटने वाली प्रोसेसिंग फ़ीस लोन ($1) जितनी बड़ी नहीं हो सकती।"),
    # the working
    (r"^" + _R + r" of the on-road price \(your lender’s limit\)$", "ऑन-रोड कीमत का $1 (आपके बैंक की सीमा)"),
    (r"^" + _R + r" of the ex-showroom price \(your lender’s limit\)$", "एक्स-शोरूम कीमत का $1 (आपके बैंक की सीमा)"),
    (r"^The smaller of price − down payment and that limit; you cover the " + A + r" above it$",
     "कीमत − डाउन पेमेंट और उस सीमा में से जो कम हो; उससे ऊपर के $1 आप देंगे"),
    (r"^" + _R + r" of the on-road price$", "ऑन-रोड कीमत का $1"),
    (r"^" + _R + r" of the loan$", "लोन का $1"),
    (r"^" + _R + r" a year ÷ 12$", "$1 सालाना ÷ 12"),
    (r"^([\d.]+) years × 12$", "$1 साल × 12"),
    (r"^The example tenure, (\d+) months$", "उदाहरण वाली अवधि, $1 महीने"),
    (r"^All the EMIs \(" + A + r" × (\d+)\) − " + A + r"$", "सारी EMI ($1 × $2) − $3"),
    (r"^The yearly rate at which " + A + r" received is repaid by (\d+) EMIs of " + A + r" \(found by trial\)$",
     "वह सालाना दर जिस पर मिले $1, $3 की $2 EMI से चुकते हैं (आज़माकर निकाली गई)"),
    (r"^Registration, road tax and GST differ by state and vehicle, so enter what your dealer’s quote shows\. Using the vehicle for business\? See the "
     + _LNK + r"car loan tax calculator(</a>)\. Electric vehicle\? See the " + _LNK + r"EV tax benefit calculator(</a>)\. For the same loan with a prepayment or a rate change, use the "
     + _LNK + r"EMI calculator(</a>)\.$",
     "रजिस्ट्रेशन, रोड टैक्स और GST राज्य और गाड़ी के हिसाब से बदलते हैं, इसलिए डीलर के कोटेशन के आँकड़े डालें। गाड़ी कारोबार में इस्तेमाल होती है? "
     "$1कार लोन टैक्स कैलकुलेटर$2 देखें। इलेक्ट्रिक गाड़ी? $3EV टैक्स लाभ कैलकुलेटर$4 देखें। इसी लोन पर प्रीपेमेंट या दर बदलने का असर $5EMI कैलकुलेटर$6 से देखें।"),
    (r"^My vehicle loan: " + _LK + r" at " + _R + r" for " + _SP + r" is an EMI of " + A + r"\.$", "मेरा वाहन लोन: $1, $2 पर $3 के लिए, यानी EMI $4।"),
]
P = untag(P) + VEH_P
