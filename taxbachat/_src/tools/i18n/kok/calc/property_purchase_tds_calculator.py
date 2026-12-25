"""Konkani page kok/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.kok.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "मुद्रांक शुल्क मोल"   # stamp duty value

PAGE = dict(
    name="मालमत्ता खरेदेचेर TDS",
    title=f"मालमत्ता खरेदेचेर TDS कॅल्क्युलेटर (विकतें घेवप्या खातीर), कोंकणींत | {C.SITE_NAME}",
    desc="निवासी कडल्यान घर, फ्लॅट वा प्लॉट विकतें घेतात? दर एका हप्त्याचेर 1% TDS, दर एका विकतें घेवप्याचो वांटो, विकप्याक मेळपी रकम आनी Form 141 ची निमणी तारीक पळयात.",
    blurb="निवासी कडल्यान मालमत्ता विकतें घेतात? दर एका हप्त्याचेर 1% TDS, दर एका विकतें घेवप्याचो वांटो, विकप्याक मेळपी रकम आनी Form 141 च्यो निमण्यो तारखो.",
    h1="मालमत्ता खरेदेचेर TDS कॅल्क्युलेटर: विकतें घेवप्या खातीर 1% TDS",
    lede=f"तुमी एखाद्या निवासी कडल्यान घर, फ्लॅट वा प्लॉट विकतें घेतात आनी मोल वा {_SDV} ₹50 लाख वा चड आसा जाल्यार, विकप्याक "
         "पयशे दिवचे आदीं तुमी दोगांतलें जें चड तें, ताचे 1% कापतात. मोल, विकतें घेवपी, विकपी आनी दर एक पेमेंट घालात, आनी TDS, "
         "विकप्याक मेळपी रकम आनी जमा करपाची निमणी तारीक पळयात.",
    small=f"कर वर्स {Y}, निवासी विकप्या कडल्यान घर, फ्लॅट वा बिगरशेती जमनीची खरेदी. उशिरा कापपाचें वा जमा करपाचें व्याज आनी फी हांगा "
          "काडना. " + SHORT,
    secs=[("हिशोब कसो जाता", [
        f"<b>मोल आनी {_SDV} तपासात.</b> मोल वा {_SDV} ₹50 लाख वा चड आसल्यार TDS लागता, आनी तो दोगांतलें जें चड "
        "ताचे 1%, सगळ्या रकमेचेर, फकत ₹50 लाखां वयल्या भागाचेर न्हय. आयकर कायदो, 2025 चें कलम 393(1), तक्तो "
        "(Table) item 3(i) (पोरनें कलम 194IA) आनी ताचो Note 3; Finance Act, 2026 चें कलम 84(a) हो Note 1 एप्रील 2026 सावन item "
        "3(i) क लागू करता. ग्रामीण वाठारांतल्या शेत जमनीक न्हय; विकपी अनिवासी आसल्यारूय न्हय.",
        f"<b>दर एका पेमेंटाचेर दर लायात.</b> दर एका हप्त्याचे 1%, टोकन आनी आगाव लेगीत. जंय {_SDV} चड आसा, थंय दर एका पेमेंटाचो TDS ताच्या "
        f"प्रमाणांत वाडटा: {_SDV} त त्या पेमेंटाचो वांटो. एखाद्या विकप्याचो PAN ना वा निष्क्रीय (inoperative) आसल्यार, त्या विकप्याच्या "
        "वांट्याचेर 20% (कलम 397).",
        "<b>वांटात.</b> दर एक विकतें घेवपी आपल्या वांट्याचेर TDS कापता; दर एका विकप्याच्या वांट्याचेर PAN वेगळो पळयतात.",
        "<b>जमा करात.</b> कापणेचो म्हयनो सोंपल्या उपरांत 30 दिसां भितर, ई-फायलिंग पोर्टलाचेर Form 141 चलन-सह-स्टेटमेंटा वरवीं. TAN गरजेचो ना. विकपी TDS प्रमाणपत्र TRACES पोर्टला वयल्यान डाउनलोड करूं येता (Form 141 FAQs 11 आनी 22)."]),
          ("देख", [
        "₹75 लाख, ₹25 लाखांच्या तीन हप्त्यांनी. मोल ₹50 लाखां परस चड, देखून दर एका हप्त्याचेर 1%: ₹25,000 कापले आनी विकप्याक ₹24,75,000 दिले, एकूण ₹75,000 TDS. दोन सारके विकतें घेवपी आसल्यार दर एका हप्त्यांतल्यान दर एकलो ₹12,500 कापता."]),
          ("खाशेले प्रसंग", [
        f"<b>मोल ₹49 लाख, {_SDV} ₹52 लाख.</b> {_SDV} ₹50 लाख वा चड आसा, देखून TDS लागता: ₹52 लाखांचे 1%, ₹52,000, "
        "तुमी विकप्याक ₹49 लाखांतल्यान ₹52,000 वजा करून दितात तरी.",
        f"<b>मोल ₹60 लाख, {_SDV} ₹55 लाख.</b> मोल चड आसा, देखून TDS ₹60 लाखांचे 1%, ₹60,000.",
        "<b>दर एका विकतें घेवप्याचो वांटो ₹50 लाखां परस उणो, पूण एकूण ताचे परस चड.</b> मर्यादा सगळ्या विकतें घेवप्यां वतीन सगळ्या विकप्यांक दिल्ल्या एकूण रकमेचेर पळयतात (Note 1), देखून दर एक विकतें घेवपी आपल्या वांट्याचेर TDS कापता.",
        "<b>अनिवासी (NRI) विकपी.</b> वेगळो नेम, भांडवली फायद्याच्या दरान: <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI मालमत्ता TDS कॅल्क्युलेटर</a> (इंग्लीशींत) पळयात.",
        "<b>ग्रामीण वाठारांतल्या शेत जमनीचेर</b> हो TDS लागना.",
        "उशिरा कापपाचें वा जमा करपाचें व्याज आनी उशिराची फी हांगा काडना; पोरणे दर म्हयन्याक 1% आनी 1.5% आशिल्ले, आतांचे नेम पळयात."]),
          ("प्रस्न", [
        "<b>TAN जाय काय?</b> ना. व्यक्ती ई-फायलिंग पोर्टलाचेर Form 141 चलन-सह-स्टेटमेंट भरतात.",
        "<b>TDS चो भार कोणाचेर?</b> विकप्याचेर. तुमी ताका मोलांतल्यान TDS वजा करून दितात, आनी तो आपल्या रिटर्नांत TDS चो दावो करता.",
        f"<b>TDS {_SDV} चेर लागता वा मोलाचेर?</b> जें चड ताचेर (कलम 393(1) Table item 3(i) आनी Note 3). {_SDV} घालात, "
        "हो कॅल्क्युलेटर चड आशिल्लो आंकडो घेता."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "दर एका पेमेंटाचे 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN नाशिल्ल्या विकप्याचेर 20%, उरिल्ल्यांचेर 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "मालमत्ता",
    "Price you pay, in all": "तुमी एकूण दिवपी मोल", "As in the agreement": "करारांत (agreement) बरयलां तशें",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्यान थारायिल्लें मोल, नोंदणेच्या कागदां वयल्यान. हें मोला परस चड आसल्यार TDS हाचेरूच लागता. रितें दवरल्यार मोला इतलें",
    "What is it?": "हें कितें?", "House, flat, shop or plot": "घर, फ्लॅट, दुकान वा प्लॉट",
    "Agricultural land in a rural area": "ग्रामीण वाठारांतली शेत जमीन",
    "Is the seller a resident?": "विकपी निवासी आसा काय?", "Resident in India": "भारताचो निवासी", "Non-resident (NRI)": "अनिवासी (NRI)",
    "Sellers": "विकपी", "Seller": "विकपी", "Add a seller": "विकपी जोडात",
    "Share of the price (%)": "मोलांत वांटो (%)", "Blank: shared equally": "रितें दवरल्यार सारको वांटतात",
    "Valid PAN": "मान्य PAN", "No PAN or inoperative": "PAN ना, वा निष्क्रीय",
    "Buyers (you and co-buyers)": "विकतें घेवपी (तुमी आनी सांगाती विकतें घेवपी)", "Buyer": "विकतें घेवपी", "Add a buyer": "विकतें घेवपी जोडात",
    "Payments (instalments)": "पेमेंट (हप्ते)", "Payment": "पेमेंट", "Add a payment": "पेमेंट जोडात",
    "Date": "तारीक", "Amount": "रकम",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टोकन, आगाव आनी दर एक हप्तो. रितें दवरल्यार सगळें मोल एकाच फावटीं दिलें अशें मानतात, तारखे बगर.",
    f"Property TDS, tax year {Y}": f"मालमत्तेचेर TDS, कर वर्स {Y}",
    "Enter the price to see the TDS.": "TDS पळोवंक मोल घालात.",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "तुमी दिवपी मोल घालात.",
    "No TDS on agricultural land in a rural area": "ग्रामीण वाठारांतल्या शेत जमनीचेर TDS ना",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "हो TDS घर, फ्लॅट, दुकान आनी हेर जमनी खातीर. जमीन कायद्याच्या व्याख्ये प्रमाण ग्रामीण शेत जमीन आसा काय तें तपासात.",
    "An NRI seller is a different rule": "NRI विकप्या खातीर वेगळो नेम आसा",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% न्हय, भांडवली फायद्याच्या दरान कापात. NRI मालमत्ता TDS कॅल्क्युलेटर (इंग्लीशींत) पळयात.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ना: मोल आनी {_SDV} दोनूय ₹50 लाखां परस उणे",
    "No TDS: the price is under ₹50 lakh": "TDS ना: मोल ₹50 लाखां परस उणें",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"मोल वा {_SDV} ₹50 लाख वा चड आसल्यार TDS लागता, दोगांतलें जें चड ताचे 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आयकर कायदो, 2025 चें कलम 393(1) Table item 3(i) आनी ताचो Note 3 (पोरनें 194IA). ही म्हायती, सल्लो न्हय.",
    "Information, not advice.": "ही म्हायती, सल्लो न्हय.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "दर एका विकतें घेवप्याचो वांटो ₹50 लाखां परस उणो, पूण सगळें मोल न्हय. सगळे विकतें घेवपी सगळ्या विकप्यांक मेळून कितलें दितात ताचेर मर्यादा पळयतात (Table item 3 चो Note 1), देखून दर एक विकतें घेवपी TDS कापता.",
    # the payments table
    "Paid to seller": "विकप्याक दिल्लें", "Form 141 due": "Form 141 ची निमणी तारीक", "Add the date": "तारीक घालात",
    "Total": "एकूण",
    # result rows and working
    "Price": "मोल", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS हाचेरूच काडला)",
    "TDS rate": "TDS चो दर", "1% (20% for a seller with no PAN)": "1% (PAN नाशिल्ल्या विकप्या खातीर 20%)",
    "Total TDS": "एकूण TDS", "Net paid to seller": "विकप्याक एकूण दिल्लें",
    "Test": "तपासणी",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"मोल वा {_SDV} ₹50 लाख वा चड; TDS चड आशिल्ल्याचेर, म्हळ्यार {_SDV} चेर",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"मोल वा {_SDV} ₹50 लाख वा चड; TDS चड आशिल्ल्याचेर, म्हळ्यार मोलाचेर",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, विकप्यान PAN दिवंक ना थंय 20% (कलम 397)",
    "Section 393(1) item 3(i)": "कलम 393(1) item 3(i)",
    "Each payment, each seller’s share": "दर एक पेमेंट, दर एका विकप्याचो वांटो",
    # what to do (hint)
    "What to do.": "कितें करचें.",
    "Get each seller’s PAN before the first payment.": "पयल्या पेमेंटा आदीं दर एका विकप्याचो PAN घेयात.",
    "Deduct from every payment, the token and advances too.": "दर एका पेमेंटांतल्यान कापात, टोकन आनी आगावांतल्यानूय.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कापणेचो म्हयनो सोंपल्या उपरांत 30 दिसां भितर ई-फायलिंग पोर्टलाचेर Form 141 चलन-सह-स्टेटमेंटा वरवीं TDS जमा करात. TAN गरजेचो ना.",
    "Give the seller the certificate from the portal.": "विकप्याक पोर्टला वयल्यान मेळिल्लें प्रमाणपत्र दियात.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>कितें करचें.</b><ol><li>पयल्या पेमेंटा आदीं दर एका विकप्याचो PAN घेयात.</li><li>दर एका पेमेंटांतल्यान कापात, टोकन आनी आगावांतल्यानूय.</li><li>कापणेचो म्हयनो सोंपल्या उपरांत 30 दिसां भितर ई-फायलिंग पोर्टलाचेर Form 141 चलन-सह-स्टेटमेंटा वरवीं TDS जमा करात. TAN गरजेचो ना.</li><li>विकप्याक पोर्टला वयल्यान मेळिल्लें प्रमाणपत्र दियात.</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "वांटे जोडून 100% जायनात: ते 100% च्या प्रमाणांत बदलल्यात.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} चेर काडिल्लो TDS एका पेमेंटा परस चड आसा, देखून तो पुराय पेमेंटा इतलो दाखयला: तुमी घाल्लें {_SDV} तपासात.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 च्यो निमण्यो तारखो पळोवंक दर एका पेमेंटाची तारीक घालात.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "उशिरा कापपाचें वा जमा करपाचें व्याज आनी फी हांगा काडना. ही म्हायती, सल्लो न्हय.",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% न्हय, भांडवली फायद्याच्या दरान कापात. <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI मालमत्ता TDS कॅल्क्युलेटर</a> (इंग्लीशींत) पळयात."),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "विकतें घेवपी $1 चो TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "विकतें घेवपी $1 चो TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "विकपी $1 क मेळटा ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "एकूण TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 पेमेंट, एकूण $2: विकप्याक $3 मेळटात. $4, {_SDV} प्रमाण वाडोवन."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 पेमेंट, एकूण $2: विकप्याक $3 मेळटात. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, मोला परस चड आसा, देखून TDS {_SDV} चे 1%: दर एका पेमेंटाचेर, $2 त ताचो वांटो. तरी लेगीत विकप्याक मोलांतल्यान "
     "हो TDS वजा करूनूच मेळटा."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "पेमेंट जोडून $1 जातात, मोल $2 न्हय: तपासात."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"मालमत्तेचेर TDS: $2 च्या मोलाचेर $1 ({_SDV} $3). विकप्याक $4 मेळटात."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "मालमत्तेचेर TDS: $2 च्या मोलाचेर $1. विकप्याक $3 मेळटात."),
]
