"""Hindi page hi/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "स्टांप शुल्क मूल्य"   # stamp duty value

PAGE = dict(
    name="संपत्ति ख़रीद पर TDS",
    title=f"संपत्ति ख़रीद पर TDS कैलकुलेटर (ख़रीदार के लिए), हिन्दी में | {C.SITE_NAME}",
    desc="निवासी से मकान, फ़्लैट या प्लॉट ख़रीद रहे हैं? हर किस्त पर 1% TDS, हर ख़रीदार का हिस्सा, विक्रेता को मिलने वाली रकम "
         "और Form 141 की अंतिम तारीख़ देखें।",
    blurb="निवासी से संपत्ति ख़रीद रहे हैं? हर किस्त पर 1% TDS, हर ख़रीदार का हिस्सा, विक्रेता को मिलने वाली रकम और Form 141 की "
          "अंतिम तारीख़ें।",
    h1="संपत्ति ख़रीद पर TDS कैलकुलेटर: ख़रीदार के लिए 1% TDS",
    lede=f"अगर आप किसी निवासी से मकान, फ़्लैट या प्लॉट ख़रीदते हैं और क़ीमत या {_SDV} ₹50 लाख या उससे ज़्यादा है, तो विक्रेता को "
         "पैसा देने से पहले आप दोनों में से जो ज़्यादा हो उसका 1% काटते हैं। क़ीमत, ख़रीदार, विक्रेता और हर भुगतान डालें, और TDS, "
         "विक्रेता को मिलने वाली रकम और जमा करने की अंतिम तारीख़ देखें।",
    small=f"कर वर्ष {Y}, निवासी विक्रेता से मकान, फ़्लैट या ग़ैर-कृषि ज़मीन की ख़रीद। देर से काटने या जमा करने का ब्याज और फ़ीस यहाँ "
          "नहीं निकाले जाते। " + SHORT,
    secs=[("हिसाब कैसे लगता है", [
        f"<b>क़ीमत और {_SDV} जाँचें।</b> TDS तब लगता है जब क़ीमत या {_SDV} ₹50 लाख या उससे ज़्यादा हो, और यह दोनों में से जो ज़्यादा "
        "हो उसका 1% होता है, पूरी रकम पर, सिर्फ़ ₹50 लाख से ऊपर के हिस्से पर नहीं। आयकर अधिनियम, 2025 की धारा 393(1), तालिका "
        "(Table) item 3(i) (पुरानी धारा 194IA) और उसका Note 3; Finance Act, 2026 की धारा 84(a) इस Note को 1 अप्रैल 2026 से item "
        "3(i) पर लागू करती है। ग्रामीण इलाक़े की कृषि भूमि पर नहीं; विक्रेता अनिवासी हो तब भी नहीं।",
        f"<b>हर भुगतान पर दर लगाएँ।</b> हर किस्त का 1%, टोकन और एडवांस भी। जहाँ {_SDV} ज़्यादा है, वहाँ हर भुगतान का TDS उसके "
        f"हिसाब से बढ़ता है: {_SDV} में उस भुगतान का हिस्सा। किसी विक्रेता का PAN न हो या निष्क्रिय (inoperative) हो, तो उस विक्रेता "
        "के हिस्से पर 20% (धारा 397)।",
        "<b>बाँटें।</b> हर ख़रीदार अपने हिस्से पर TDS काटता है; हर विक्रेता के हिस्से पर PAN अलग से देखा जाता है।",
        "<b>जमा करें।</b> कटौती के महीने के ख़त्म होने से 30 दिन के भीतर, ई-फ़ाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट से। TAN "
        "की ज़रूरत नहीं। विक्रेता TDS प्रमाणपत्र TRACES पोर्टल से डाउनलोड कर सकता है (Form 141 FAQs 11 और 22)।"]),
          ("उदाहरण", [
        "₹75 लाख, ₹25 लाख की तीन किस्तों में। क़ीमत ₹50 लाख से ऊपर है, इसलिए हर किस्त पर 1%: ₹25,000 काटे और विक्रेता को "
        "₹24,75,000 दिए, कुल ₹75,000 TDS। दो बराबर के ख़रीदार हों तो हर किस्त से हर एक ₹12,500 काटता है।"]),
          ("ख़ास स्थितियाँ", [
        f"<b>क़ीमत ₹49 लाख, {_SDV} ₹52 लाख।</b> {_SDV} ₹50 लाख या उससे ज़्यादा है, इसलिए TDS लगता है: ₹52 लाख का 1%, ₹52,000, "
        "भले ही आप विक्रेता को ₹49 लाख में से ₹52,000 घटाकर देते हैं।",
        f"<b>क़ीमत ₹60 लाख, {_SDV} ₹55 लाख।</b> क़ीमत ज़्यादा है, इसलिए TDS ₹60 लाख का 1%, ₹60,000।",
        "<b>हर ख़रीदार का हिस्सा ₹50 लाख से कम, पर कुल उससे ज़्यादा।</b> सीमा सभी ख़रीदारों की ओर से सभी विक्रेताओं को दी गई कुल "
        "रकम पर देखी जाती है (Note 1), इसलिए हर ख़रीदार अपने हिस्से पर TDS काटता है।",
        "<b>अनिवासी (NRI) विक्रेता।</b> अलग नियम, पूंजीगत लाभ की दर पर: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI संपत्ति TDS कैलकुलेटर</a> (अंग्रेज़ी में) देखें।',
        "<b>ग्रामीण इलाक़े की कृषि भूमि</b> पर यह TDS नहीं लगता।",
        "देर से काटने या जमा करने का ब्याज और लेट फ़ीस यहाँ नहीं निकाले जाते; पुरानी दरें 1% और 1.5% महीना थीं, मौजूदा नियम देखें।"]),
          ("सवाल", [
        "<b>क्या TAN चाहिए?</b> नहीं। व्यक्ति ई-फ़ाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट भरते हैं।",
        "<b>TDS का बोझ किस पर है?</b> विक्रेता पर। आप उसे क़ीमत में से TDS घटाकर देते हैं, और वह अपने रिटर्न में TDS का दावा करता है।",
        f"<b>TDS {_SDV} पर लगता है या क़ीमत पर?</b> जो ज़्यादा हो उस पर (धारा 393(1) Table item 3(i) और Note 3)। {_SDV} डालें, "
        "यह कैलकुलेटर ज़्यादा वाला आँकड़ा लेता है।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "हर भुगतान का 1%",
    "20% on a seller with no PAN, 1% on the rest": "बिना PAN वाले विक्रेता पर 20%, बाक़ी पर 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "संपत्ति",
    "Price you pay, in all": "आप कुल कितनी क़ीमत देते हैं", "As in the agreement": "जैसा अनुबंध (agreement) में लिखा है",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्य का तय किया मूल्य, रजिस्ट्री के काग़ज़ों से। यह क़ीमत से ज़्यादा हो तो TDS इसी पर लगता है। खाली छोड़ें तो क़ीमत के बराबर",
    "What is it?": "यह क्या है?", "House, flat, shop or plot": "मकान, फ़्लैट, दुकान या प्लॉट",
    "Agricultural land in a rural area": "ग्रामीण इलाक़े की कृषि भूमि",
    "Is the seller a resident?": "क्या विक्रेता निवासी है?", "Resident in India": "भारत का निवासी", "Non-resident (NRI)": "अनिवासी (NRI)",
    "Sellers": "विक्रेता", "Seller": "विक्रेता", "Add a seller": "एक विक्रेता जोड़ें",
    "Share of the price (%)": "क़ीमत में हिस्सा (%)", "Blank: shared equally": "खाली छोड़ें तो बराबर बाँटा जाता है",
    "Valid PAN": "मान्य PAN", "No PAN or inoperative": "PAN नहीं, या निष्क्रिय",
    "Buyers (you and co-buyers)": "ख़रीदार (आप और साथ के ख़रीदार)", "Buyer": "ख़रीदार", "Add a buyer": "एक ख़रीदार जोड़ें",
    "Payments (instalments)": "भुगतान (किस्तें)", "Payment": "भुगतान", "Add a payment": "एक भुगतान जोड़ें",
    "Date": "तारीख़", "Amount": "रकम",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टोकन, एडवांस और हर किस्त। खाली छोड़ें तो पूरी क़ीमत एक बार में दी गई मानी जाती है, बिना तारीख़ के।",
    f"Property TDS, tax year {Y}": f"संपत्ति पर TDS, कर वर्ष {Y}",
    "Enter the price to see the TDS.": "TDS देखने के लिए क़ीमत डालें।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "आप जो क़ीमत देते हैं, वह डालें।",
    "No TDS on agricultural land in a rural area": "ग्रामीण इलाक़े की कृषि भूमि पर TDS नहीं",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "यह TDS मकान, फ़्लैट, दुकान और दूसरी ज़मीन के लिए है। जाँच लें कि ज़मीन अधिनियम की परिभाषा के हिसाब से ग्रामीण कृषि भूमि है।",
    "An NRI seller is a different rule": "NRI विक्रेता के लिए अलग नियम है",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% नहीं, पूंजीगत लाभ की दर पर काटें। NRI संपत्ति TDS कैलकुलेटर (अंग्रेज़ी में) देखें।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS नहीं: क़ीमत और {_SDV} दोनों ₹50 लाख से कम हैं",
    "No TDS: the price is under ₹50 lakh": "TDS नहीं: क़ीमत ₹50 लाख से कम है",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS तब लगता है जब क़ीमत या {_SDV} ₹50 लाख या उससे ज़्यादा हो, दोनों में से जो ज़्यादा हो उसका 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आयकर अधिनियम, 2025 की धारा 393(1) Table item 3(i) और उसका Note 3 (पुरानी 194IA)। जानकारी, सलाह नहीं।",
    "Information, not advice.": "जानकारी, सलाह नहीं।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "हर ख़रीदार का हिस्सा ₹50 लाख से कम है, पर पूरी क़ीमत नहीं। सीमा इस पर देखी जाती है कि सभी ख़रीदार सभी विक्रेताओं को मिलाकर "
        "कितना देते हैं (Table item 3 का Note 1), इसलिए हर ख़रीदार TDS काटता है।",
    # the payments table
    "Paid to seller": "विक्रेता को दिया", "Form 141 due": "Form 141 की अंतिम तारीख़", "Add the date": "तारीख़ डालें",
    "Total": "कुल",
    # result rows and working
    "Price": "क़ीमत", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS इसी पर निकाला गया)",
    "TDS rate": "TDS की दर", "1% (20% for a seller with no PAN)": "1% (बिना PAN वाले विक्रेता के लिए 20%)",
    "Total TDS": "कुल TDS", "Net paid to seller": "विक्रेता को कुल दिया गया",
    "Test": "जाँच",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"क़ीमत या {_SDV} ₹50 लाख या उससे ज़्यादा; TDS ज़्यादा वाले पर, यानी {_SDV} पर",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"क़ीमत या {_SDV} ₹50 लाख या उससे ज़्यादा; TDS ज़्यादा वाले पर, यानी क़ीमत पर",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, जहाँ विक्रेता ने PAN नहीं दिया वहाँ 20% (धारा 397)",
    "Section 393(1) item 3(i)": "धारा 393(1) item 3(i)",
    "Each payment, each seller’s share": "हर भुगतान, हर विक्रेता का हिस्सा",
    # what to do (hint)
    "What to do.": "क्या करें।",
    "Get each seller’s PAN before the first payment.": "पहले भुगतान से पहले हर विक्रेता का PAN ले लें।",
    "Deduct from every payment, the token and advances too.": "हर भुगतान से काटें, टोकन और एडवांस से भी।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कटौती के महीने के ख़त्म होने से 30 दिन के भीतर ई-फ़ाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट से TDS जमा करें। TAN की ज़रूरत नहीं।",
    "Give the seller the certificate from the portal.": "विक्रेता को पोर्टल से मिला प्रमाणपत्र दें।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>क्या करें।</b><ol><li>पहले भुगतान से पहले हर विक्रेता का PAN ले लें।</li><li>हर भुगतान से काटें, टोकन और एडवांस से भी।</li>"
        "<li>कटौती के महीने के ख़त्म होने से 30 दिन के भीतर ई-फ़ाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट से TDS जमा करें। TAN की "
        "ज़रूरत नहीं।</li><li>विक्रेता को पोर्टल से मिला प्रमाणपत्र दें।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "हिस्से जोड़कर 100% नहीं बनते: उन्हें 100% के अनुपात में बदला गया है।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} पर निकाला गया TDS एक भुगतान से ज़्यादा है, इसलिए उसे पूरे भुगतान के बराबर दिखाया गया है: आपका डाला {_SDV} जाँच लें।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 की अंतिम तारीख़ें देखने के लिए हर भुगतान की तारीख़ डालें।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "देर से काटने या जमा करने का ब्याज और फ़ीस यहाँ नहीं निकाले जाते। जानकारी, सलाह नहीं।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% नहीं, पूंजीगत लाभ की दर पर काटें। <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI संपत्ति TDS '
     'कैलकुलेटर</a> (अंग्रेज़ी में) देखें।'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ख़रीदार $1 का TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ख़रीदार $1 का TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "विक्रेता $1 को मिलता है ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "कुल TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 भुगतान, कुल $2: विक्रेता को $3 मिलते हैं। $4, {_SDV} के हिसाब से बढ़ाकर।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 भुगतान, कुल $2: विक्रेता को $3 मिलते हैं। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, क़ीमत से ज़्यादा है, इसलिए TDS {_SDV} का 1% है: हर भुगतान पर, $2 में उसका हिस्सा। विक्रेता को फिर भी क़ीमत में से "
     "यह TDS घटाकर ही मिलता है।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "भुगतान जोड़कर $1 बनते हैं, क़ीमत $2 नहीं: जाँच लें।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"संपत्ति पर TDS: $2 की क़ीमत पर $1 ({_SDV} $3)। विक्रेता को $4 मिलते हैं।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "संपत्ति पर TDS: $2 की क़ीमत पर $1। विक्रेता को $3 मिलते हैं।"),
]
