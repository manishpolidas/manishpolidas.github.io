"""Marathi page mr/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.mr.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "मुद्रांक शुल्क मूल्य"   # stamp duty value

PAGE = dict(
    name="मालमत्ता खरेदीवरील TDS",
    title=f"मालमत्ता खरेदीवरील TDS कॅल्क्युलेटर (खरेदीदारासाठी), मराठीत | {C.SITE_NAME}",
    desc="रहिवाशाकडून घर, फ्लॅट किंवा प्लॉट खरेदी करताय? प्रत्येक हप्त्यावर 1% TDS, प्रत्येक खरेदीदाराचा वाटा, विक्रेत्याला मिळणारी रक्कम "
         "आणि Form 141 ची शेवटची तारीख पाहा.",
    blurb="रहिवाशाकडून मालमत्ता खरेदी करताय? प्रत्येक हप्त्यावर 1% TDS, प्रत्येक खरेदीदाराचा वाटा, विक्रेत्याला मिळणारी रक्कम आणि Form 141 च्या "
          "शेवटच्या तारखा.",
    h1="मालमत्ता खरेदीवरील TDS कॅल्क्युलेटर: खरेदीदारासाठी 1% TDS",
    lede=f"जर तुम्ही एखाद्या रहिवाशाकडून घर, फ्लॅट किंवा प्लॉट खरेदी करत असाल आणि किंमत किंवा {_SDV} ₹50 लाख किंवा त्याहून जास्त असेल, तर विक्रेत्याला "
         "पैसे देण्यापूर्वी तुम्ही या दोन्हींपैकी जे जास्त असेल त्याच्या 1% कापता. किंमत, खरेदीदार, विक्रेते आणि प्रत्येक भरणा भरा, आणि TDS, "
         "विक्रेत्याला मिळणारी रक्कम आणि जमा करण्याची शेवटची तारीख पाहा.",
    small=f"कर वर्ष {Y}, रहिवासी विक्रेत्याकडून घर, फ्लॅट किंवा बिगरशेती जमिनीची खरेदी. उशिरा कापल्याचे किंवा जमा केल्याचे व्याज आणि शुल्क इथे "
          "काढले जात नाही. " + SHORT,
    secs=[("हिशोब कसा होतो", [
        f"<b>किंमत आणि {_SDV} तपासा.</b> TDS तेव्हा लागतो जेव्हा किंमत किंवा {_SDV} ₹50 लाख किंवा त्याहून जास्त असते, आणि तो दोन्हींपैकी जे जास्त "
        "असेल त्याच्या 1% असतो, संपूर्ण रकमेवर, फक्त ₹50 लाखांवरील भागावर नाही. आयकर कायदा, 2025 चे कलम 393(1), तक्ता "
        "(Table) item 3(i) (जुने कलम 194IA) आणि त्याची Note 3; Finance Act, 2026 चे कलम 84(a) ही Note 1 एप्रिल 2026 पासून item "
        "3(i) ला लागू करते. ग्रामीण भागातील शेतजमिनीवर नाही; विक्रेता अनिवासी असेल तरीही नाही.",
        f"<b>प्रत्येक भरण्यावर दर लावा.</b> प्रत्येक हप्त्याच्या 1%, टोकन आणि आगाऊ रकमेवरही. जिथे {_SDV} जास्त आहे, तिथे प्रत्येक भरण्याचा TDS त्या "
        f"प्रमाणात वाढतो: {_SDV} मधील त्या भरण्याचा वाटा. एखाद्या विक्रेत्याचा PAN नसेल किंवा निष्क्रिय (inoperative) असेल, तर त्या विक्रेत्याच्या "
        "वाट्यावर 20% (कलम 397).",
        "<b>वाटा.</b> प्रत्येक खरेदीदार आपल्या वाट्यावर TDS कापतो; प्रत्येक विक्रेत्याच्या वाट्यावर PAN वेगळा पाहिला जातो.",
        "<b>जमा करा.</b> कपातीचा महिना संपल्यापासून 30 दिवसांच्या आत, ई-फायलिंग पोर्टलवर Form 141 चलन-सह-विवरणाने. TAN "
        "ची गरज नाही. विक्रेता TDS प्रमाणपत्र TRACES पोर्टलवरून डाउनलोड करू शकतो (Form 141 FAQs 11 आणि 22)."]),
          ("उदाहरण", [
        "₹75 लाख, ₹25 लाखांच्या तीन हप्त्यांत. किंमत ₹50 लाखांपेक्षा जास्त आहे, म्हणून प्रत्येक हप्त्यावर 1%: ₹25,000 कापले आणि विक्रेत्याला "
        "₹24,75,000 दिले, एकूण ₹75,000 TDS. दोन समान खरेदीदार असतील तर प्रत्येक हप्त्यातून प्रत्येकजण ₹12,500 कापतो."]),
          ("विशेष परिस्थिती", [
        f"<b>किंमत ₹49 लाख, {_SDV} ₹52 लाख.</b> {_SDV} ₹50 लाख किंवा त्याहून जास्त आहे, म्हणून TDS लागतो: ₹52 लाखांच्या 1%, ₹52,000, "
        "जरी तुम्ही विक्रेत्याला ₹49 लाखांतून ₹52,000 वजा करून देता.",
        f"<b>किंमत ₹60 लाख, {_SDV} ₹55 लाख.</b> किंमत जास्त आहे, म्हणून TDS ₹60 लाखांच्या 1%, ₹60,000.",
        "<b>प्रत्येक खरेदीदाराचा वाटा ₹50 लाखांपेक्षा कमी, पण एकूण त्याहून जास्त.</b> मर्यादा सर्व खरेदीदारांनी सर्व विक्रेत्यांना दिलेल्या एकूण "
        "रकमेवर पाहिली जाते (Note 1), म्हणून प्रत्येक खरेदीदार आपल्या वाट्यावर TDS कापतो.",
        "<b>अनिवासी (NRI) विक्रेता.</b> वेगळा नियम, भांडवली नफ्याच्या दराने: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI मालमत्ता TDS कॅल्क्युलेटर</a> (इंग्रजीत) पाहा.',
        "<b>ग्रामीण भागातील शेतजमिनीवर</b> हा TDS लागत नाही.",
        "उशिरा कापल्याचे किंवा जमा केल्याचे व्याज आणि विलंब शुल्क इथे काढले जात नाही; जुने दर दरमहा 1% आणि 1.5% होते, सध्याचे नियम पाहा."]),
          ("प्रश्न", [
        "<b>TAN लागतो का?</b> नाही. व्यक्ती ई-फायलिंग पोर्टलवर Form 141 चलन-सह-विवरण भरतात.",
        "<b>TDS चा भार कोणावर आहे?</b> विक्रेत्यावर. तुम्ही त्याला किमतीतून TDS वजा करून देता, आणि तो त्याच्या रिटर्नमध्ये TDS चा दावा करतो.",
        f"<b>TDS {_SDV} वर लागतो की किमतीवर?</b> जे जास्त असेल त्यावर (कलम 393(1) Table item 3(i) आणि Note 3). {_SDV} भरा, "
        "हा कॅल्क्युलेटर जास्त असलेला आकडा घेतो."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "प्रत्येक भरण्याच्या 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN नसलेल्या विक्रेत्यावर 20%, इतरांवर 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "मालमत्ता",
    "Price you pay, in all": "तुम्ही एकूण किती किंमत देता", "As in the agreement": "करारात (agreement) लिहिल्याप्रमाणे",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्याने ठरवलेले मूल्य, नोंदणीच्या कागदपत्रांतून. हे किमतीपेक्षा जास्त असेल तर TDS यावरच लागतो. रिकामे ठेवल्यास किमतीइतके",
    "What is it?": "हे काय आहे?", "House, flat, shop or plot": "घर, फ्लॅट, दुकान किंवा प्लॉट",
    "Agricultural land in a rural area": "ग्रामीण भागातील शेतजमीन",
    "Is the seller a resident?": "विक्रेता रहिवासी आहे का?", "Resident in India": "भारताचा रहिवासी", "Non-resident (NRI)": "अनिवासी (NRI)",
    "Sellers": "विक्रेता", "Seller": "विक्रेता", "Add a seller": "एक विक्रेता जोडा",
    "Share of the price (%)": "किमतीतील वाटा (%)", "Blank: shared equally": "रिकामे ठेवल्यास समान वाटला जातो",
    "Valid PAN": "वैध PAN", "No PAN or inoperative": "PAN नाही, किंवा निष्क्रिय",
    "Buyers (you and co-buyers)": "खरेदीदार (तुम्ही आणि सह-खरेदीदार)", "Buyer": "खरेदीदार", "Add a buyer": "एक खरेदीदार जोडा",
    "Payments (instalments)": "भरणे (हप्ते)", "Payment": "भरणा", "Add a payment": "एक भरणा जोडा",
    "Date": "तारीख", "Amount": "रक्कम",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टोकन, आगाऊ रक्कम आणि प्रत्येक हप्ता. रिकामे ठेवल्यास संपूर्ण किंमत एकाच वेळी दिली असे धरले जाते, तारखेशिवाय.",
    f"Property TDS, tax year {Y}": f"मालमत्तेवरील TDS, कर वर्ष {Y}",
    "Enter the price to see the TDS.": "TDS पाहण्यासाठी किंमत भरा.",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "तुम्ही देत असलेली किंमत भरा.",
    "No TDS on agricultural land in a rural area": "ग्रामीण भागातील शेतजमिनीवर TDS नाही",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "हा TDS घर, फ्लॅट, दुकान आणि इतर जमिनीसाठी आहे. जमीन कायद्याच्या व्याख्येनुसार ग्रामीण शेतजमीन आहे याची खात्री करा.",
    "An NRI seller is a different rule": "NRI विक्रेत्यासाठी वेगळा नियम आहे",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% नाही, भांडवली नफ्याच्या दराने कापा. NRI मालमत्ता TDS कॅल्क्युलेटर (इंग्रजीत) पाहा.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS नाही: किंमत आणि {_SDV} दोन्ही ₹50 लाखांपेक्षा कमी आहेत",
    "No TDS: the price is under ₹50 lakh": "TDS नाही: किंमत ₹50 लाखांपेक्षा कमी आहे",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS तेव्हा लागतो जेव्हा किंमत किंवा {_SDV} ₹50 लाख किंवा त्याहून जास्त असते, दोन्हींपैकी जे जास्त असेल त्याच्या 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आयकर कायदा, 2025 चे कलम 393(1) Table item 3(i) आणि त्याची Note 3 (जुने 194IA). ही माहिती आहे, सल्ला नाही.",
    "Information, not advice.": "ही माहिती आहे, सल्ला नाही.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "प्रत्येक खरेदीदाराचा वाटा ₹50 लाखांपेक्षा कमी आहे, पण संपूर्ण किंमत नाही. मर्यादा सर्व खरेदीदार सर्व विक्रेत्यांना मिळून "
        "किती देतात यावर पाहिली जाते (Table item 3 ची Note 1), म्हणून प्रत्येक खरेदीदार TDS कापतो.",
    # the payments table
    "Paid to seller": "विक्रेत्याला दिले", "Form 141 due": "Form 141 ची शेवटची तारीख", "Add the date": "तारीख भरा",
    "Total": "एकूण",
    # result rows and working
    "Price": "किंमत", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS यावरच काढला)",
    "TDS rate": "TDS चा दर", "1% (20% for a seller with no PAN)": "1% (PAN नसलेल्या विक्रेत्यासाठी 20%)",
    "Total TDS": "एकूण TDS", "Net paid to seller": "विक्रेत्याला एकूण दिलेले",
    "Test": "तपासणी",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"किंमत किंवा {_SDV} ₹50 लाख किंवा त्याहून जास्त; TDS जास्त असलेल्यावर, म्हणजे {_SDV} वर",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"किंमत किंवा {_SDV} ₹50 लाख किंवा त्याहून जास्त; TDS जास्त असलेल्यावर, म्हणजे किमतीवर",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, जिथे विक्रेत्याने PAN दिला नाही तिथे 20% (कलम 397)",
    "Section 393(1) item 3(i)": "कलम 393(1) item 3(i)",
    "Each payment, each seller’s share": "प्रत्येक भरणा, प्रत्येक विक्रेत्याचा वाटा",
    # what to do (hint)
    "What to do.": "काय करावे.",
    "Get each seller’s PAN before the first payment.": "पहिल्या भरण्यापूर्वी प्रत्येक विक्रेत्याचा PAN घ्या.",
    "Deduct from every payment, the token and advances too.": "प्रत्येक भरण्यातून कापा, टोकन आणि आगाऊ रकमेतूनही.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कपातीचा महिना संपल्यापासून 30 दिवसांच्या आत ई-फायलिंग पोर्टलवर Form 141 चलन-सह-विवरणाने TDS जमा करा. TAN ची गरज नाही.",
    "Give the seller the certificate from the portal.": "विक्रेत्याला पोर्टलवरून मिळालेले प्रमाणपत्र द्या.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>काय करावे.</b><ol><li>पहिल्या भरण्यापूर्वी प्रत्येक विक्रेत्याचा PAN घ्या.</li><li>प्रत्येक भरण्यातून कापा, टोकन आणि आगाऊ रकमेतूनही.</li>"
        "<li>कपातीचा महिना संपल्यापासून 30 दिवसांच्या आत ई-फायलिंग पोर्टलवर Form 141 चलन-सह-विवरणाने TDS जमा करा. TAN ची "
        "गरज नाही.</li><li>विक्रेत्याला पोर्टलवरून मिळालेले प्रमाणपत्र द्या.</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "वाटे जोडून 100% होत नाहीत: ते 100% च्या प्रमाणात बदलले आहेत.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} वर काढलेला TDS एका भरण्यापेक्षा जास्त आहे, म्हणून तो संपूर्ण भरण्याइतका दाखवला आहे: तुम्ही भरलेले {_SDV} तपासा.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 च्या शेवटच्या तारखा पाहण्यासाठी प्रत्येक भरण्याची तारीख भरा.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "उशिरा कापल्याचे किंवा जमा केल्याचे व्याज आणि शुल्क इथे काढले जात नाही. ही माहिती आहे, सल्ला नाही.",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% नाही, भांडवली नफ्याच्या दराने कापा. <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI मालमत्ता TDS '
     'कॅल्क्युलेटर</a> (इंग्रजीत) पाहा.'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "खरेदीदार $1 चा TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "खरेदीदार $1 चा TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "विक्रेता $1 ला मिळते ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "एकूण TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 भरणे, एकूण $2: विक्रेत्याला $3 मिळतात. $4, {_SDV} च्या प्रमाणात वाढवून."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 भरणे, एकूण $2: विक्रेत्याला $3 मिळतात. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, किमतीपेक्षा जास्त आहे, म्हणून TDS {_SDV} च्या 1% आहे: प्रत्येक भरण्यावर, $2 मधील त्याचा वाटा. तरीही विक्रेत्याला किमतीतून "
     "हा TDS वजा करूनच मिळते."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "भरणे जोडून $1 होतात, किंमत $2 नाही: तपासा."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"मालमत्तेवरील TDS: $2 च्या किमतीवर $1 ({_SDV} $3). विक्रेत्याला $4 मिळतात."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "मालमत्तेवरील TDS: $2 च्या किमतीवर $1. विक्रेत्याला $3 मिळतात."),
]
