"""Dogri page doi/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.doi.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "स्टांप शुल्क मूल्य"   # stamp duty value

PAGE = dict(
    name="संपत्ति खरीद पर TDS",
    title=f"संपत्ति खरीद पर TDS कैलकुलेटर (खरीदार आस्तै), डोगरी च | {C.SITE_NAME}",
    desc="निवासी थमां मकान, फ्लैट जां प्लॉट खरीददे ओ? हर किस्त पर 1% TDS, हर खरीदार दा हिस्सा, विक्रेता गी मिलने आह्ली रकम "
         "ते Form 141 दी आखरी तरीक दिक्खो।",
    blurb="निवासी थमां संपत्ति खरीददे ओ? हर किस्त पर 1% TDS, हर खरीदार दा हिस्सा, विक्रेता गी मिलने आह्ली रकम ते Form 141 दी "
          "आखरी तरीकां।",
    h1="संपत्ति खरीद पर TDS कैलकुलेटर: खरीदार आस्तै 1% TDS",
    lede=f"जेकर तुस कुसै निवासी थमां मकान, फ्लैट जां प्लॉट खरीददे ओ ते कीमत जां {_SDV} ₹50 लाख जां उस थमां मता ऐ, तां विक्रेता गी "
         "पैसा देने शा पैह्लें तुस दौनें च थमां जेह्ड़ा मता होऐ उसदा 1% कट्टदे ओ। कीमत, खरीदार, विक्रेता ते हर भुगतान पाओ, ते TDS, "
         "विक्रेता गी मिलने आह्ली रकम ते जमा करने दी आखरी तरीक दिक्खो।",
    small=f"टैक्स साल {Y}, निवासी विक्रेता थमां मकान, फ्लैट जां गैर-कृषि जमीन दी खरीद। चिरें कट्टने जां जमा करने दा ब्याज ते फीस इत्थें "
          "नेईं कड्ढे जंदे। " + SHORT,
    secs=[("हिसाब कियां लगदा ऐ", [
        f"<b>कीमत ते {_SDV} जांचो।</b> TDS तां लगदा ऐ जदूं कीमत जां {_SDV} ₹50 लाख जां उस थमां मता होऐ, ते एह् दौनें च थमां जेह्ड़ा मता "
        "होऐ उसदा 1% होंदा ऐ, पूरी रकम पर, सिर्फ ₹50 लाख शा उप्पर दे हिस्से पर नेईं। इन्कम टैक्स अधिनियम, 2025 दी धारा 393(1), तालिका "
        "(Table) item 3(i) (परानी धारा 194IA) ते उसदा Note 3; Finance Act, 2026 दी धारा 84(a) इस Note गी 1 अप्रैल 2026 थमां item "
        "3(i) पर लागू करदी ऐ। ग्रामीण इलाके दी कृषि भूमि पर नेईं; विक्रेता अनिवासी होऐ तां बी नेईं।",
        f"<b>हर भुगतान पर दर लाओ।</b> हर किस्त दा 1%, टोकन ते एडवांस बी। जित्थें {_SDV} मता ऐ, उत्थें हर भुगतान दा TDS उसदे "
        f"हिसाब थमां बधदा ऐ: {_SDV} च उस भुगतान दा हिस्सा। कुसै विक्रेता दा PAN नेईं होऐ जां निष्क्रिय (inoperative) होऐ, तां उस विक्रेता "
        "दे हिस्से पर 20% (धारा 397)।",
        "<b>बांटें।</b> हर खरीदार अपने हिस्से पर TDS कट्टदा ऐ; हर विक्रेता दे हिस्से पर PAN बक्खरा थमां देखा जंदा ऐ।",
        "<b>जमा करो।</b> कटौती दे म्हीने दे खत्म होने थमां 30 दिन दे अंदर, ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट थमां। TAN "
        "दी लोड़ नेईं। विक्रेता TDS प्रमाणपत्र TRACES पोर्टल थमां डाउनलोड करी सकदा ऐ (Form 141 FAQs 11 ते 22)।"]),
          ("उदाहरण", [
        "₹75 लाख, ₹25 लाख दी त्रै किस्तें च। कीमत ₹50 लाख शा उप्पर ऐ, इस करी हर किस्त पर 1%: ₹25,000 कट्टे ते विक्रेता गी "
        "₹24,75,000 दित्ते, कुल ₹75,000 TDS। दो बराबर दे खरीदार होन तां हर किस्त थमां हर इक ₹12,500 कट्टदा ऐ।"]),
          ("खास स्थितियां", [
        f"<b>कीमत ₹49 लाख, {_SDV} ₹52 लाख।</b> {_SDV} ₹50 लाख जां उस थमां मता ऐ, इस करी TDS लगदा ऐ: ₹52 लाख दा 1%, ₹52,000, "
        "भामें गै तुस विक्रेता गी ₹49 लाख च थमां ₹52,000 घटाइयै दिंदे ओ।",
        f"<b>कीमत ₹60 लाख, {_SDV} ₹55 लाख।</b> कीमत मता ऐ, इस करी TDS ₹60 लाख दा 1%, ₹60,000।",
        "<b>हर खरीदार दा हिस्सा ₹50 लाख शा घट्ट, पर कुल उस थमां मता।</b> सीमा सारे खरीदारें दी ओर थमां सारे विक्रेताएं गी दित्ती गेई कुल "
        "रकम पर देखी जंदी ऐ (Note 1), इस करी हर खरीदार अपने हिस्से पर TDS कट्टदा ऐ।",
        "<b>अनिवासी (NRI) विक्रेता।</b> बक्खरा नियम, पूंजीगत लाभ दी दर पर: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI संपत्ति TDS कैलकुलेटर</a> (अंग्रेजी च) दिक्खो।',
        "<b>ग्रामीण इलाके दी कृषि भूमि</b> पर एह् TDS नेईं लगदा।",
        "चिरें कट्टने जां जमा करने दा ब्याज ते लेट फीस इत्थें नेईं कड्ढे जंदे; परानी दरां 1% ते 1.5% म्हीना हियां, मौजूदा नियम दिक्खो।"]),
          ("सुआल", [
        "<b>केह् TAN चाहिदा?</b> नेईं। व्यक्ति ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट भरदे न।",
        "<b>TDS दा बोझ केह्ड़े पर ऐ?</b> विक्रेता पर। तुस उसगी कीमत च थमां TDS घटाइयै दिंदे ओ, ते ओह् अपने रिटर्न च TDS दा दावा करदा ऐ।",
        f"<b>TDS {_SDV} पर लगदा ऐ जां कीमत पर?</b> जेह्ड़ा मता होऐ उस पर (धारा 393(1) Table item 3(i) ते Note 3)। {_SDV} पाओ, "
        "एह् कैलकुलेटर मता आह्ला आंकड़ा लैंदा ऐ।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "हर भुगतान दा 1%",
    "20% on a seller with no PAN, 1% on the rest": "बिना PAN आह्ले विक्रेता पर 20%, बाकी पर 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "संपत्ति",
    "Price you pay, in all": "तुस कुल किन्नी कीमत दिंदे ओ", "As in the agreement": "जनेहा अनुबंध (agreement) च लिखेआ ऐ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्य दा तय कीता मूल्य, रजिस्ट्री दे कागजें थमां। एह् कीमत शा मता होऐ तां TDS इस्सै पर लगदा ऐ। खाल्ली छोड़ो तां कीमत दे बराबर",
    "What is it?": "एह् केह् ऐ?", "House, flat, shop or plot": "मकान, फ्लैट, दुकान जां प्लॉट",
    "Agricultural land in a rural area": "ग्रामीण इलाके दी कृषि भूमि",
    "Is the seller a resident?": "केह् विक्रेता निवासी ऐ?", "Resident in India": "भारत दा निवासी", "Non-resident (NRI)": "अनिवासी (NRI)",
    "Sellers": "विक्रेता", "Seller": "विक्रेता", "Add a seller": "इक विक्रेता जोड़ो",
    "Share of the price (%)": "कीमत च हिस्सा (%)", "Blank: shared equally": "खाल्ली छोड़ो तां बराबर बंडेआ जंदा ऐ",
    "Valid PAN": "मान्य PAN", "No PAN or inoperative": "PAN नेईं, जां निष्क्रिय",
    "Buyers (you and co-buyers)": "खरीदार (तुस ते कन्नै दे खरीदार)", "Buyer": "खरीदार", "Add a buyer": "इक खरीदार जोड़ो",
    "Payments (instalments)": "भुगतान (किस्तां)", "Payment": "भुगतान", "Add a payment": "इक भुगतान जोड़ो",
    "Date": "तरीक", "Amount": "रकम",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टोकन, एडवांस ते हर किस्त। खाल्ली छोड़ो तां पूरी कीमत इक बारी च दित्ती गेई मन्नी जंदी ऐ, बिना तरीक दे।",
    f"Property TDS, tax year {Y}": f"संपत्ति पर TDS, टैक्स साल {Y}",
    "Enter the price to see the TDS.": "TDS दिक्खने आस्तै कीमत पाओ।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "तुस जेह्ड़ा कीमत दिंदे ओ, ओह् पाओ।",
    "No TDS on agricultural land in a rural area": "ग्रामीण इलाके दी कृषि भूमि पर TDS नेईं",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "एह् TDS मकान, फ्लैट, दुकान ते दूई जमीन आस्तै ऐ। जांची लैओ जे जमीन अधिनियम दी परिभाषा दे हिसाब थमां ग्रामीण कृषि भूमि ऐ।",
    "An NRI seller is a different rule": "NRI विक्रेता आस्तै बक्खरा नियम ऐ",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% नेईं, पूंजीगत लाभ दी दर पर काटें। NRI संपत्ति TDS कैलकुलेटर (अंग्रेजी च) दिक्खो।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS नेईं: कीमत ते {_SDV} दौनें ₹50 लाख शा घट्ट न",
    "No TDS: the price is under ₹50 lakh": "TDS नेईं: कीमत ₹50 लाख शा घट्ट ऐ",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS तां लगदा ऐ जदूं कीमत जां {_SDV} ₹50 लाख जां उस थमां मता होऐ, दौनें च थमां जेह्ड़ा मता होऐ उसदा 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "इन्कम टैक्स अधिनियम, 2025 दी धारा 393(1) Table item 3(i) ते उसदा Note 3 (परानी 194IA)। जानकारी, सलाह् नेईं।",
    "Information, not advice.": "जानकारी, सलाह् नेईं।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "हर खरीदार दा हिस्सा ₹50 लाख शा घट्ट ऐ, पर पूरी कीमत नेईं। सीमा इस पर देखी जंदी ऐ जे सारे खरीदार सारे विक्रेताएं गी मलाइयै "
        "किन्ना दिंदे न (Table item 3 दा Note 1), इस करी हर खरीदार TDS कट्टदा ऐ।",
    # the payments table
    "Paid to seller": "विक्रेता गी दित्ता", "Form 141 due": "Form 141 दी आखरी तरीक", "Add the date": "तरीक पाओ",
    "Total": "कुल",
    # result rows and working
    "Price": "कीमत", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS इस्सै पर कड्ढेआ गेआ)",
    "TDS rate": "TDS दी दर", "1% (20% for a seller with no PAN)": "1% (बिना PAN आह्ले विक्रेता आस्तै 20%)",
    "Total TDS": "कुल TDS", "Net paid to seller": "विक्रेता गी कुल दित्ता गेआ",
    "Test": "जांच",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"कीमत जां {_SDV} ₹50 लाख जां उस थमां मता; TDS मता आह्ले पर, यानी {_SDV} पर",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"कीमत जां {_SDV} ₹50 लाख जां उस थमां मता; TDS मता आह्ले पर, यानी कीमत पर",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, जित्थें विक्रेता नै PAN नेईं दित्ता उत्थें 20% (धारा 397)",
    "Section 393(1) item 3(i)": "धारा 393(1) item 3(i)",
    "Each payment, each seller’s share": "हर भुगतान, हर विक्रेता दा हिस्सा",
    # what to do (hint)
    "What to do.": "केह् करो।",
    "Get each seller’s PAN before the first payment.": "पैह्लें भुगतान शा पैह्लें हर विक्रेता दा PAN लेई लैओ।",
    "Deduct from every payment, the token and advances too.": "हर भुगतान थमां काटें, टोकन ते एडवांस थमां बी।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कटौती दे म्हीने दे खत्म होने थमां 30 दिन दे अंदर ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट थमां TDS जमा करो। TAN दी लोड़ नेईं।",
    "Give the seller the certificate from the portal.": "विक्रेता गी पोर्टल थमां मिलेआ प्रमाणपत्र देओ।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>केह् करो।</b><ol><li>पैह्लें भुगतान शा पैह्लें हर विक्रेता दा PAN लेई लैओ।</li><li>हर भुगतान थमां काटें, टोकन ते एडवांस थमां बी।</li>"
        "<li>कटौती दे म्हीने दे खत्म होने थमां 30 दिन दे अंदर ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट थमां TDS जमा करो। TAN दी "
        "लोड़ नेईं।</li><li>विक्रेता गी पोर्टल थमां मिलेआ प्रमाणपत्र देओ।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "हिस्से जोड़ियै 100% नेईं बनदे: उनेंगी 100% दे अनुपात च बदलेआ गेआ ऐ।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} पर कड्ढेआ गेआ TDS इक भुगतान शा मता ऐ, इस करी उसगी पूरे भुगतान दे बराबर दस्सेआ गेआ ऐ: तुंदा पाया {_SDV} जांची लैओ।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 दी आखरी तरीकां दिक्खने आस्तै हर भुगतान दी तरीक पाओ।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "चिरें कट्टने जां जमा करने दा ब्याज ते फीस इत्थें नेईं कड्ढे जंदे। जानकारी, सलाह् नेईं।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% नेईं, पूंजीगत लाभ दी दर पर काटें। <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI संपत्ति TDS '
     'कैलकुलेटर</a> (अंग्रेजी च) दिक्खो।'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "खरीदार $1 दा TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "खरीदार $1 दा TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "विक्रेता $1 गी मिलदा ऐ ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "कुल TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 भुगतान, कुल $2: विक्रेता गी $3 मिलदे न। $4, {_SDV} दे हिसाब थमां बधाइयै।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 भुगतान, कुल $2: विक्रेता गी $3 मिलदे न। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, कीमत शा मता ऐ, इस करी TDS {_SDV} दा 1% ऐ: हर भुगतान पर, $2 च उसदा हिस्सा। विक्रेता गी फ्ही बी कीमत च थमां "
     "एह् TDS घटाइयै गै मिलदा ऐ।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "भुगतान जोड़ियै $1 बनदे न, कीमत $2 नेईं: जांची लैओ।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"संपत्ति पर TDS: $2 दी कीमत पर $1 ({_SDV} $3)। विक्रेता गी $4 मिलदे न।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "संपत्ति पर TDS: $2 दी कीमत पर $1। विक्रेता गी $3 मिलदे न।"),
]
