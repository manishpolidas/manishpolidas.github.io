"""Hindi page hi/rent-receipt-generator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/engage.py (the form), static/t/eg-rent.js (the receipts).

The receipts carry the rent in words ("Rupees One lakh twenty-five thousand only"); _NUM below gives the Hindi word for
each English number word from one to ninety-nine, and the patterns at the end put crore, lakh, thousand and hundred
together, matching only those words."""
import config as C

from tools.i18n.rx import A, EM, EM2, MON

PAGE = dict(
    name="किराया रसीद बनाने का टूल",
    title=f"किराया रसीद (rent receipt) जनरेटर, HRA के लिए, हिन्दी में | {C.SITE_NAME}",
    desc="HRA के दावे के लिए किराये की रसीदें छापें: हर महीने या हर तिमाही की एक, हस्ताक्षर की लाइन और स्टांप के खाने के साथ।",
    blurb="HRA के दावे के लिए किराये की रसीदें छापें: हर महीने या तिमाही की एक, हस्ताक्षर की लाइन और स्टांप के खाने के साथ।",
    h1="किराया रसीद बनाने का टूल",
    lede="कौन किसे कितना किराया देता है, यह भरें, और हर महीने या तिमाही की छापने लायक रसीदें पाएँ। इन्हें छापें, हर एक पर मकान-मालिक "
         "के हस्ताक्षर लें, और किराये के अनुबंध के साथ रखें।",
    small="हर रसीद पर मकान-मालिक के हस्ताक्षर ज़रूरी हैं। एक सेट में ज़्यादा से ज़्यादा 12 महीने का किराया। नाम, पता और PAN न सहेजे जाते "
          "हैं न कहीं भेजे जाते हैं: ये इसी फ़ॉर्म में रहते हैं। सिर्फ़ उसी किराये के लिए इस्तेमाल करें जो आपने सच में भरा।",
    secs=[
        ("सिर्फ़ उसी किराये के लिए जो आपने सच में भरा", [
            "<b>मकान-मालिक को हर रसीद पर हस्ताक्षर करने होंगे।</b> न भरे गए किराये की, या भरे से ज़्यादा की रसीद झूठा दस्तावेज़ है, और "
            "झूठे HRA दावे पर कर, ब्याज और जुर्माना लग सकता है।",
            "बैंक ट्रांसफ़र या UPI से भरते हैं तो आपका बैंक स्टेटमेंट ज़्यादा मज़बूत सबूत है: उसे रसीदों के साथ रखें। आप क्या माँग सकते "
            "हैं, यह HRA कैलकुलेटर से देखें।"]),
        ("नियम छोटे में", [
            "<b>मकान-मालिक का PAN।</b> साल में भरा किराया ₹1 लाख से ज़्यादा हो तो आप नियोक्ता को मकान-मालिक का नाम, पता और PAN देते हैं "
            "(Form 124, जिसने Form 12BB की जगह ली; आयकर नियम, 2026 का नियम 205)। चुने गए महीनों का किराया ₹1 लाख पार करे तो यह पन्ना "
            "PAN माँगता है। मकान-मालिक के पास PAN न हो तो नियोक्ता आम तौर पर लिखित घोषणा माँगते हैं: अपनी पेरोल टीम से पूछें।",
            "<b>HRA पुरानी व्यवस्था का दावा है।</b> नई व्यवस्था में HRA की छूट नहीं है, इसलिए रसीदें तभी काम की हैं जब आप पुरानी व्यवस्था "
            "चुनें।",
            "<b>रेवेन्यू स्टांप।</b> ₹5,000 से ज़्यादा की नकद रसीद पर आम तौर पर भारतीय स्टांप अधिनियम, 1899 के तहत ₹1 का रेवेन्यू स्टांप "
            "लगता है। राज्यों के नियम और छूटें अलग हैं, और बैंक ट्रांसफ़र, UPI या चेक से भरे किराये की रसीदों पर आम तौर पर स्टांप नहीं "
            "लगता। यह हर राज्य के लिए पक्का नहीं: भरोसा करने से पहले अपने राज्य का नियम देखें।",
            "<b>मासिक या तिमाही।</b> नियोक्ता दोनों मानते हैं, बशर्ते रसीदें भरे गए किराये को पूरा करें। मासिक रसीदें मासिक भुगतान से "
            "सबसे अच्छी तरह मेल खाती हैं।"]),
        ("सवाल", [
            "<b>बैंक ट्रांसफ़र से भरता हूँ, तो क्या रसीदें चाहिए?</b> कई नियोक्ता साल के आख़िर में फिर भी माँगते हैं। बैंक स्टेटमेंट "
            "भुगतान दिखाता है; रसीद बताती है कि वह किस लिए था।",
            "<b>क्या फ़ोन से छाप सकते हैं?</b> हाँ: “प्रिंट करें या PDF में सहेजें” चुनें, फिर प्रिंट खिड़की में “Save as PDF”। हर रसीद "
            "एक A4 पन्ने पर रहती है।"]),
    ])

_ONES = ["one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve", "thirteen",
         "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
_TENS = ["twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
# 1 to 99 in Hindi, in order.
_HI = ("एक दो तीन चार पाँच छह सात आठ नौ दस ग्यारह बारह तेरह चौदह पंद्रह सोलह सत्रह अठारह उन्नीस बीस इक्कीस बाईस तेईस चौबीस "
       "पच्चीस छब्बीस सत्ताईस अट्ठाईस उनतीस तीस इकतीस बत्तीस तैंतीस चौंतीस पैंतीस छत्तीस सैंतीस अड़तीस उनतालीस चालीस इकतालीस "
       "बयालीस तैंतालीस चवालीस पैंतालीस छियालीस सैंतालीस अड़तालीस उनचास पचास इक्यावन बावन तिरपन चौवन पचपन छप्पन सत्तावन अट्ठावन "
       "उनसठ साठ इकसठ बासठ तिरसठ चौंसठ पैंसठ छियासठ सड़सठ अड़सठ उनहत्तर सत्तर इकहत्तर बहत्तर तिहत्तर चौहत्तर पचहत्तर छिहत्तर "
       "सतहत्तर अठहत्तर उन्यासी अस्सी इक्यासी बयासी तिरासी चौरासी पचासी छियासी सत्तासी अट्ठासी नवासी नब्बे इक्यानवे बानवे तिरानवे "
       "चौरानवे पचानवे छियानवे सत्तानवे अट्ठानवे निन्यानवे").split()


def _en(n):
    """1..99 as eg-rent.js writes it: "twenty-five"."""
    return _ONES[n - 1] if n < 20 else _TENS[n // 10 - 2] + ("-" + _ONES[n % 10 - 1] if n % 10 else "")


assert len(_HI) == 99
_NUM = {}
for _i in range(1, 100):
    _w = _en(_i)
    _NUM[_w] = _NUM[_w[0].upper() + _w[1:]] = _HI[_i - 1]
_NW = "(" + "|".join(sorted(_NUM, key=len, reverse=True)) + ")"
_MODES = {"cash": "नकद", "bank transfer": "बैंक ट्रांसफ़र", "cheque": "चेक", "UPI": "UPI"}

W = dict(_NUM)

E = {
    # the form (tools/engage.py)
    "The people and the place": "लोग और जगह", "Your name (tenant)": "आपका नाम (किरायेदार)", "As on your rent agreement": "जैसा आपके किराये के अनुबंध में है",
    "Landlord’s name": "मकान-मालिक का नाम", "The person who owns the home": "जिस व्यक्ति का घर है", "Landlord’s PAN": "मकान-मालिक का PAN",
    "Needed once your rent is over ₹1 lakh a year: your employer asks for it with your HRA claim (Form 124, rule 205)":
        "किराया साल में ₹1 लाख से ज़्यादा हो तो ज़रूरी: नियोक्ता आपके HRA दावे के साथ इसे माँगता है (Form 124, नियम 205)",
    "Property address": "संपत्ति का पता", "As on the rent agreement": "जैसा किराये के अनुबंध में है",
    "The rent": "किराया", "Monthly rent": "मासिक किराया", "What you pay each month": "जो आप हर महीने देते हैं",
    "First month": "पहला महीना", "Last month": "आख़िरी महीना", "Up to 12 months": "ज़्यादा से ज़्यादा 12 महीने",
    "How you pay": "आप कैसे भरते हैं", "Bank transfer": "बैंक ट्रांसफ़र", "Cheque": "चेक", "Cash": "नकद",
    "One receipt for each": "हर एक के लिए एक रसीद", "Month": "महीना", "Quarter (3 months)": "तिमाही (3 महीने)",
    "Date on the receipt": "रसीद पर तारीख़", "Last day of the month": "महीने का आख़िरी दिन", "First day of the month": "महीने का पहला दिन",
    "Your receipts": "आपकी रसीदें",
    # the receipts (static/t/eg-rent.js)
    "Enter the tenant’s and landlord’s names, the property address and the monthly rent.": "किरायेदार और मकान-मालिक के नाम, संपत्ति का पता और मासिक किराया डालें।",
    "Choose a last month that is not before the first month.": "ऐसा आख़िरी महीना चुनें जो पहले महीने से पहले का न हो।",
    "Choose 12 months or fewer. Make a second set for the next year.": "12 या कम महीने चुनें। अगले साल के लिए दूसरा सेट बनाएँ।",
    "Rent over ₹1 lakh a year: add your landlord’s PAN. Your employer needs it with your HRA claim.":
        "किराया साल में ₹1 लाख से ज़्यादा: मकान-मालिक का PAN जोड़ें। नियोक्ता को आपके HRA दावे के साथ यह चाहिए।",
    "A PAN has 10 characters: five letters, four digits, one letter (like ABCDE1234F).": "PAN में 10 अक्षर होते हैं: पाँच अक्षर, चार अंक, एक अक्षर (जैसे ABCDE1234F)।",
    "Use only for rent you actually paid; the landlord must sign. False receipts are an offence.":
        "सिर्फ़ सच में भरे किराये के लिए इस्तेमाल करें; मकान-मालिक के हस्ताक्षर ज़रूरी हैं। झूठी रसीदें अपराध हैं।",
    "Use only for rent you actually paid. The landlord must sign. False receipts are an offence.":
        "सिर्फ़ सच में भरे किराये के लिए इस्तेमाल करें। मकान-मालिक के हस्ताक्षर ज़रूरी हैं। झूठी रसीदें अपराध हैं।",
    "Rent receipt": "किराया रसीद", "Signature of landlord": "मकान-मालिक के हस्ताक्षर",
    "Revenue stamp goes here: commonly needed for cash receipts above ₹5,000": "रेवेन्यू स्टांप यहाँ: ₹5,000 से ज़्यादा की नकद रसीद पर आम तौर पर ज़रूरी",
    "Revenue stamp box: commonly not needed for bank, UPI or cheque payments": "रेवेन्यू स्टांप का खाना: बैंक, UPI या चेक भुगतान पर आम तौर पर ज़रूरी नहीं",
    "Revenue stamps: a receipt for cash above ₹5,000 commonly needs a ₹1 revenue stamp under the Indian Stamp Act, 1899, but state rules differ. Check yours.":
        "रेवेन्यू स्टांप: ₹5,000 से ज़्यादा की नकद रसीद पर आम तौर पर भारतीय स्टांप अधिनियम, 1899 के तहत ₹1 का रेवेन्यू स्टांप लगता है, पर "
        "राज्यों के नियम अलग हैं। अपने राज्य का नियम देखें।",
    "Your rent for these months is ₹1 lakh or less, so the landlord’s PAN is not required for HRA.":
        "इन महीनों का आपका किराया ₹1 लाख या कम है, इसलिए HRA के लिए मकान-मालिक का PAN ज़रूरी नहीं।",
    "<b>Landlord’s PAN is required</b> because the rent is over ₹1 lakh a year.": "<b>मकान-मालिक का PAN ज़रूरी है</b> क्योंकि किराया साल में ₹1 लाख से ज़्यादा है।",
}

_MY = r"(" + MON + r" \d{4}(?: to " + MON + r" \d{4})?)"

P = [
    # the rent in words
    (r"^" + _NW + r" crore " + r"(.+)$", "$1 करोड़ $2"), (r"^" + _NW + r" crore$", "$1 करोड़"),
    (r"^" + _NW + r" lakh " + r"(.+)$", "$1 लाख $2"), (r"^" + _NW + r" lakh$", "$1 लाख"),
    (r"^" + _NW + r" thousand " + r"(.+)$", "$1 हज़ार $2"), (r"^" + _NW + r" thousand$", "$1 हज़ार"),
    (r"^" + _NW + r" hundred " + r"(.+)$", "$1 सौ $2"), (r"^" + _NW + r" hundred$", "$1 सौ"),
    # months
    (r"^(" + MON + r") (\d{4})$", "$1 $2"),
    (r"^(" + MON + r" \d{4}) to (" + MON + r" \d{4})$", "$1 से $2"),
    # a receipt
    (r"^Receipt (\d+) of (\d+)$", "रसीद $1, कुल $2 में से"),
    (r"^Date: (\d{1,2} " + MON + r" \d{4})$", "तारीख़: $1"),
    (r"^Received with thanks from <b>(.+?)</b> the sum of <b>" + A + r"</b> \(Rupees (.+?) only\) as rent for <b>" + _MY
     + r"</b>, for the property at (.+), paid by (cash|UPI|bank transfer|cheque)\.$",
     "<b>$1</b> से <b>$2</b> (रुपये $3 मात्र) की रकम <b>$4</b> के किराये के रूप में, $5 की संपत्ति के लिए, $6 से, धन्यवाद सहित प्राप्त हुई।"),
    (r"^Landlord: <b>(.+?)</b>\s+PAN: <b>(.+?)</b>$", "मकान-मालिक: <b>$1</b> &nbsp; PAN: <b>$2</b>"),
    (r"^Landlord: <b>(.+?)</b>$", "मकान-मालिक: <b>$1</b>"),
    # the result
    (r"^" + EM + r"(1) receipt" + EM2 + r" for " + A + r" of rent$", "$4 किराये की $1$2 रसीद$3"),
    (r"^" + EM + r"(\d+) receipts?" + EM2 + r" for " + A + r" of rent$", "$4 किराये की $1$2 रसीदें$3"),
    (r"^(\d+) months? at " + A + r" a month, " + _MY + r"\. Use “Print or save as PDF” below: each receipt stays on one page\.$",
     "$1 महीने, $2 महीना, $3। नीचे “प्रिंट करें या PDF में सहेजें” इस्तेमाल करें: हर रसीद एक पन्ने पर रहती है।"),
    (r"^Rent receipts: (\d+) for " + A + r" of rent$", "किराया रसीदें: $2 किराये की $1"),
]
W.update(_MODES)
