"""Maithili page mai/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.mai.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "स्टांप शुल्क मूल्य"   # stamp duty value

PAGE = dict(
    name="संपत्ति खरीद पर TDS",
    title=f"संपत्ति खरीद पर TDS कैलकुलेटर (खरीदार लेल), मैथिलीमे | {C.SITE_NAME}",
    desc="निवासीसँ मकान, फ्लैट वा प्लॉट कीनि रहल छी? प्रत्येक किस्त पर 1% TDS, प्रत्येक खरीदारक भाग, विक्रेता केँ भेटय बला रकम आ Form 141 क अंतिम तारीख देखू।",
    blurb="निवासीसँ संपत्ति कीनि रहल छी? प्रत्येक किस्त पर 1% TDS, प्रत्येक खरीदारक भाग, विक्रेता केँ भेटय बला रकम आ Form 141 क अंतिम तारीख।",
    h1="संपत्ति खरीद पर TDS कैलकुलेटर: खरीदार लेल 1% TDS",
    lede=f"जँ अहाँ कोनो निवासीसँ मकान, फ्लैट वा प्लॉट कीनैत छी आ कीमत वा {_SDV} ₹50 लाख वा ओहिसँ बेसी अछि, तँ विक्रेता केँ पाइ देबासँ पहिने अहाँ दुनूमेसँ जे बेसी हो ओकर 1% कटैत छी। कीमत, खरीदार, विक्रेता आ प्रत्येक भुगतान भरू, आ TDS, विक्रेता केँ भेटय बला रकम आ जमा करबाक अंतिम तारीख देखू।",
    small=f"कर वर्ष {Y}, निवासी विक्रेतासँ मकान, फ्लैट वा गैर-कृषि जमीनक खरीद। देरीसँ काटबा वा जमा करबाक सूद आ फीस एतय नहि निकालल जाइत अछि। " + SHORT,
    secs=[("हिसाब कोना लगैत अछि", [
        f"<b>कीमत आ {_SDV} जाँचू।</b> TDS तखन लगैत अछि जखन कीमत वा {_SDV} ₹50 लाख वा ओहिसँ बेसी हो, आ ई दुनूमेसँ जे बेसी हो ओकर 1% होइत अछि, पूरा रकम पर, मात्र ₹50 लाखसँ ऊपरक भाग पर नहि। आयकर अधिनियम, 2025 क धारा 393(1), तालिका (Table) item 3(i) (पुरान धारा 194IA) आ ओकर Note 3; Finance Act, 2026 क धारा 84(a) एहि Note केँ 1 अप्रैल 2026 सँ item 3(i) पर लागू करैत अछि। ग्रामीण इलाकाक कृषि भूमि पर नहि; विक्रेता अनिवासी होथि तैयो नहि।",
        f"<b>प्रत्येक भुगतान पर दर लगाउ।</b> प्रत्येक किस्तक 1%, टोकन आ एडवांस सेहो। जतय {_SDV} बेसी अछि, ओतय प्रत्येक भुगतानक TDS ओकर हिसाबसँ बढ़ैत अछि: {_SDV} मे ओहि भुगतानक भाग। कोनो विक्रेताक PAN नहि हो वा निष्क्रिय (inoperative) हो, तँ ओहि विक्रेताक भाग पर 20% (धारा 397)।",
        "<b>बाँटू।</b> प्रत्येक खरीदार अपन भाग पर TDS कटैत छथि; प्रत्येक विक्रेताक भाग पर PAN अलगसँ देखल जाइत अछि।",
        "<b>जमा करू।</b> कटौतीक मास समाप्त होबासँ 30 दिनक भीतर, ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंटसँ। TAN क जरूरति नहि। विक्रेता TDS प्रमाणपत्र TRACES पोर्टलसँ डाउनलोड क' सकैत छथि (Form 141 FAQs 11 आ 22)।"]),
          ("उदाहरण", [
        "₹75 लाख, ₹25 लाखक तीन किस्तमे। कीमत ₹50 लाखसँ ऊपर अछि, तेँ प्रत्येक किस्त पर 1%: ₹25,000 काटल आ विक्रेता केँ ₹24,75,000 देल, कुल ₹75,000 TDS। दू बराबरक खरीदार होथि तँ प्रत्येक किस्तसँ प्रत्येक ₹12,500 कटैत छथि।"]),
          ("खास स्थिति", [
        f"<b>कीमत ₹49 लाख, {_SDV} ₹52 लाख।</b> {_SDV} ₹50 लाख वा ओहिसँ बेसी अछि, तेँ TDS लगैत अछि: ₹52 लाखक 1%, ₹52,000, भने अहाँ विक्रेता केँ ₹49 लाखमेसँ ₹52,000 घटा क' दैत छी।",
        f"<b>कीमत ₹60 लाख, {_SDV} ₹55 लाख।</b> कीमत बेसी अछि, तेँ TDS ₹60 लाखक 1%, ₹60,000।",
        "<b>प्रत्येक खरीदारक भाग ₹50 लाखसँ कम, मुदा कुल ओहिसँ बेसी।</b> सीमा सभ खरीदारक दिससँ सभ विक्रेता केँ देल कुल रकम पर देखल जाइत अछि (Note 1), तेँ प्रत्येक खरीदार अपन भाग पर TDS कटैत छथि।",
        "<b>अनिवासी (NRI) विक्रेता।</b> अलग नियम, पूँजीगत लाभक दर पर: <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI संपत्ति TDS कैलकुलेटर</a> (अंग्रेजीमे) देखू।",
        "<b>ग्रामीण इलाकाक कृषि भूमि</b> पर ई TDS नहि लगैत अछि।",
        "देरीसँ काटबा वा जमा करबाक सूद आ लेट फीस एतय नहि निकालल जाइत अछि; पुरान दर 1% आ 1.5% मास छल, वर्तमान नियम देखू।"]),
          ("प्रश्न", [
        "<b>की TAN चाही?</b> नहि। व्यक्ति ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंट भरैत छथि।",
        "<b>TDS क बोझ ककरा पर अछि?</b> विक्रेता पर। अहाँ हुनका कीमतमेसँ TDS घटा क' दैत छी, आ ओ अपन रिटर्नमे TDS क दावा करैत छथि।",
        f"<b>TDS {_SDV} पर लगैत अछि वा कीमत पर?</b> जे बेसी हो ओहि पर (धारा 393(1) Table item 3(i) आ Note 3)। {_SDV} भरू, ई कैलकुलेटर बेसी बला आँकड़ा लैत अछि।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "प्रत्येक भुगतानक 1%",
    "20% on a seller with no PAN, 1% on the rest": "बिना PAN बला विक्रेता पर 20%, बाँकी पर 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "संपत्ति",
    "Price you pay, in all": "अहाँ कुल कतेक कीमत दैत छी", "As in the agreement": "जेना अनुबंध (agreement) मे लिखल अछि",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्यक तय कयल मूल्य, रजिस्ट्रीक कागजसँ। ई कीमतसँ बेसी हो तँ TDS एही पर लगैत अछि। खाली छोड़ब तँ कीमतक बराबर",
    "What is it?": "ई की अछि?", "House, flat, shop or plot": "मकान, फ्लैट, दोकान वा प्लॉट",
    "Agricultural land in a rural area": "ग्रामीण इलाकाक कृषि भूमि",
    "Is the seller a resident?": "की विक्रेता निवासी छथि?", "Resident in India": "भारतक निवासी", "Non-resident (NRI)": "अनिवासी (NRI)",
    "Sellers": "विक्रेता", "Seller": "विक्रेता", "Add a seller": "एक विक्रेता जोड़ू",
    "Share of the price (%)": "कीमतमे भाग (%)", "Blank: shared equally": "खाली छोड़ब तँ बराबर बाँटल जाइत अछि",
    "Valid PAN": "मान्य PAN", "No PAN or inoperative": "PAN नहि, वा निष्क्रिय",
    "Buyers (you and co-buyers)": "खरीदार (अहाँ आ संगक खरीदार)", "Buyer": "खरीदार", "Add a buyer": "एक खरीदार जोड़ू",
    "Payments (instalments)": "भुगतान (किस्त)", "Payment": "भुगतान", "Add a payment": "एक भुगतान जोड़ू",
    "Date": "तारीख", "Amount": "रकम",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टोकन, एडवांस आ प्रत्येक किस्त। खाली छोड़ब तँ पूरा कीमत एके बेरमे देल मानल जाइत अछि, बिना तारीखक।",
    f"Property TDS, tax year {Y}": f"संपत्ति पर TDS, कर वर्ष {Y}",
    "Enter the price to see the TDS.": "TDS देखबाक लेल कीमत भरू।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "अहाँ जे कीमत दैत छी, से भरू।",
    "No TDS on agricultural land in a rural area": "ग्रामीण इलाकाक कृषि भूमि पर TDS नहि",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "ई TDS मकान, फ्लैट, दोकान आ आन जमीन लेल अछि। जाँचि लिअ जे जमीन अधिनियमक परिभाषाक हिसाबसँ ग्रामीण कृषि भूमि अछि।",
    "An NRI seller is a different rule": "NRI विक्रेता लेल अलग नियम अछि",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% नहि, पूँजीगत लाभक दर पर काटू। NRI संपत्ति TDS कैलकुलेटर (अंग्रेजीमे) देखू।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS नहि: कीमत आ {_SDV} दुनू ₹50 लाखसँ कम अछि",
    "No TDS: the price is under ₹50 lakh": "TDS नहि: कीमत ₹50 लाखसँ कम अछि",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS तखन लगैत अछि जखन कीमत वा {_SDV} ₹50 लाख वा ओहिसँ बेसी हो, दुनूमेसँ जे बेसी हो ओकर 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आयकर अधिनियम, 2025 क धारा 393(1) Table item 3(i) आ ओकर Note 3 (पुरान 194IA)। जानकारी, सलाह नहि।",
    "Information, not advice.": "जानकारी, सलाह नहि।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "प्रत्येक खरीदारक भाग ₹50 लाखसँ कम अछि, मुदा पूरा कीमत नहि। सीमा एहि पर देखल जाइत अछि जे सभ खरीदार सभ विक्रेता केँ मिला क' कतेक दैत छथि (Table item 3 क Note 1), तेँ प्रत्येक खरीदार TDS कटैत छथि।",
    # the payments table
    "Paid to seller": "विक्रेता केँ देल", "Form 141 due": "Form 141 क अंतिम तारीख", "Add the date": "तारीख भरू",
    "Total": "कुल",
    # result rows and working
    "Price": "कीमत", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS एही पर निकालल गेल)",
    "TDS rate": "TDS क दर", "1% (20% for a seller with no PAN)": "1% (बिना PAN बला विक्रेता लेल 20%)",
    "Total TDS": "कुल TDS", "Net paid to seller": "विक्रेता केँ कुल देल गेल",
    "Test": "जाँच",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"कीमत वा {_SDV} ₹50 लाख वा ओहिसँ बेसी; TDS बेसी बला पर, माने {_SDV} पर",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"कीमत वा {_SDV} ₹50 लाख वा ओहिसँ बेसी; TDS बेसी बला पर, माने कीमत पर",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, जतय विक्रेता PAN नहि देलनि ओतय 20% (धारा 397)",
    "Section 393(1) item 3(i)": "धारा 393(1) item 3(i)",
    "Each payment, each seller’s share": "प्रत्येक भुगतान, प्रत्येक विक्रेताक भाग",
    # what to do (hint)
    "What to do.": "की करी।",
    "Get each seller’s PAN before the first payment.": "पहिल भुगतानसँ पहिने प्रत्येक विक्रेताक PAN ल' लिअ।",
    "Deduct from every payment, the token and advances too.": "प्रत्येक भुगतानसँ काटू, टोकन आ एडवांससँ सेहो।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कटौतीक मास समाप्त होबासँ 30 दिनक भीतर ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंटसँ TDS जमा करू। TAN क जरूरति नहि।",
    "Give the seller the certificate from the portal.": "विक्रेता केँ पोर्टलसँ भेटल प्रमाणपत्र दिअ।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>की करी।</b><ol><li>पहिल भुगतानसँ पहिने प्रत्येक विक्रेताक PAN ल' लिअ।</li><li>प्रत्येक भुगतानसँ काटू, टोकन आ एडवांससँ सेहो।</li><li>कटौतीक मास समाप्त होबासँ 30 दिनक भीतर ई-फाइलिंग पोर्टल पर Form 141 चालान-सह-स्टेटमेंटसँ TDS जमा करू। TAN क जरूरति नहि।</li><li>विक्रेता केँ पोर्टलसँ भेटल प्रमाणपत्र दिअ।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "भाग जोड़ि क' 100% नहि बनैत अछि: ओकरा 100% क अनुपातमे बदलल गेल अछि।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} पर निकालल TDS एक भुगतानसँ बेसी अछि, तेँ ओकरा पूरा भुगतानक बराबर देखाओल गेल अछि: अहाँक भरल {_SDV} जाँचि लिअ।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 क अंतिम तारीख देखबाक लेल प्रत्येक भुगतानक तारीख भरू।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "देरीसँ काटबा वा जमा करबाक सूद आ फीस एतय नहि निकालल जाइत अछि। जानकारी, सलाह नहि।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% नहि, पूँजीगत लाभक दर पर काटू। <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI संपत्ति TDS कैलकुलेटर</a> (अंग्रेजीमे) देखू।"),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "खरीदार $1 क TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "खरीदार $1 क TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "विक्रेता $1 केँ भेटैत अछि ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "कुल TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 भुगतान, कुल $2: विक्रेता केँ $3 भेटैत अछि। $4, {_SDV} क हिसाबसँ बढ़ा क'।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 भुगतान, कुल $2: विक्रेता केँ $3 भेटैत अछि। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, कीमतसँ बेसी अछि, तेँ TDS {_SDV} क 1% अछि: प्रत्येक भुगतान पर, $2 मे ओकर भाग। विक्रेता केँ तैयो कीमतमेसँ ई TDS घटा क' भेटैत अछि।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "भुगतान जोड़ि क' $1 बनैत अछि, कीमत $2 नहि: जाँचि लिअ।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"संपत्ति पर TDS: $2 क कीमत पर $1 ({_SDV} $3)। विक्रेता केँ $4 भेटैत अछि।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "संपत्ति पर TDS: $2 क कीमत पर $1। विक्रेता केँ $3 भेटैत अछि।"),
]
