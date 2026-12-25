"""Sanskrit page sa/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "मुद्राङ्कमूल्यम्"   # stamp duty value

PAGE = dict(
    name="सम्पत्तिक्रये TDS",
    title=f"सम्पत्तिक्रये TDS गणकम् (क्रेतृभ्यः), संस्कृते | {C.SITE_NAME}",
    desc="निवासिनः गृहं, फ्लैट, भूखण्डं वा क्रीणाति? प्रत्येककिस्ते 1% TDS, प्रत्येकक्रेतुः भागः, विक्रेत्रे प्राप्यमाणं धनम्, "
         "Form 141 अन्तिमतिथिः च पश्यतु।",
    blurb="निवासिनः सम्पत्तिं क्रीणाति? प्रत्येककिस्ते 1% TDS, प्रत्येकक्रेतुः भागः, विक्रेत्रे प्राप्यमाणं धनम्, Form 141 "
          "अन्तिमतिथयः च।",
    h1="सम्पत्तिक्रये TDS गणकम्: क्रेतृभ्यः 1% TDS",
    lede=f"यदि भवान् कस्माच्चित् निवासिनः गृहं, फ्लैट, भूखण्डं वा क्रीणाति मूल्यं वा {_SDV} ₹50 लक्षं तदधिकं वा भवति, तर्हि विक्रेत्रे "
         "धनदानात् पूर्वं भवान् द्वयोः यत् अधिकं तस्य 1% कर्तयति। मूल्यं, क्रेतॄन्, विक्रेतॄन्, प्रत्येकं भुगतानं च लिखतु, TDS, "
         "विक्रेत्रे प्राप्यमाणं धनं, निक्षेपान्तिमतिथिं च पश्यतु।",
    small=f"करवर्षम् {Y}, निवासिविक्रेतुः गृहस्य, फ्लैट इत्यस्य, अकृषिभूमेः वा क्रयः। विलम्बकर्तनस्य विलम्बनिक्षेपस्य वा व्याजः शुल्कं च अत्र "
          "न गण्येते। " + SHORT,
    secs=[("गणना कथं भवति", [
        f"<b>मूल्यं {_SDV} च परीक्षताम्।</b> TDS तदा भवति यदा मूल्यं {_SDV} वा ₹50 लक्षं तदधिकं वा, एतत् च द्वयोः यत् अधिकं "
        "तस्य 1%, सम्पूर्णधने, न केवलं ₹50 लक्षात् उपरितनभागे। आयकर-अधिनियम, 2025 इत्यस्य धारा 393(1), तालिका "
        "(Table) item 3(i) (पुरातनी धारा 194IA) तस्य Note 3 च; Finance Act, 2026 इत्यस्य धारा 84(a) इमं Note 1 अप्रैल 2026 तः item "
        "3(i) उपरि प्रवर्तयति। ग्रामीणक्षेत्रस्य कृषिभूमौ न; विक्रेता अनिवासी चेत् अपि न।",
        f"<b>प्रत्येकभुगताने दरं प्रयुङ्क्ताम्।</b> प्रत्येककिस्तस्य 1%, अग्रिमधनं (token, advance) अपि। यत्र {_SDV} अधिकं, तत्र प्रत्येकभुगतानस्य TDS तदनुसारं "
        f"वर्धते: {_SDV} मध्ये तस्य भुगतानस्य भागः। कस्यचित् विक्रेतुः PAN नास्ति निष्क्रियं (inoperative) वा चेत्, तस्य विक्रेतुः "
        "भागे 20% (धारा 397)।",
        "<b>विभजतु।</b> प्रत्येकः क्रेता स्वभागे TDS कर्तयति; प्रत्येकविक्रेतुः भागे PAN पृथक् दृश्यते।",
        "<b>निक्षिपतु।</b> कर्तनमासस्य समाप्तेः 30 दिनानाम् अन्तः, ई-फाइलिंग पोर्टल इत्यत्र Form 141 चालान-सह-विवरणेन। TAN "
        "आवश्यकं नास्ति। विक्रेता TDS प्रमाणपत्रं TRACES पोर्टल तः अवारोपयितुं शक्नोति (Form 141 FAQs 11 22 च)।"]),
          ("उदाहरणम्", [
        "₹75 लक्षं, ₹25 लक्षस्य त्रिषु किस्तेषु। मूल्यं ₹50 लक्षात् उपरि, अतः प्रत्येककिस्ते 1%: ₹25,000 कर्तितं विक्रेत्रे च "
        "₹24,75,000 दत्तं, सकलं ₹75,000 TDS। द्वौ समक्रेतारौ चेत् प्रत्येककिस्तात् प्रत्येकः ₹12,500 कर्तयति।"]),
          ("विशेषस्थितयः", [
        f"<b>मूल्यं ₹49 लक्षम्, {_SDV} ₹52 लक्षम्।</b> {_SDV} ₹50 लक्षं तदधिकं वा, अतः TDS भवति: ₹52 लक्षस्य 1%, ₹52,000, "
        "यद्यपि भवान् विक्रेत्रे ₹49 लक्षात् ₹52,000 न्यूनीकृत्य ददाति।",
        f"<b>मूल्यं ₹60 लक्षम्, {_SDV} ₹55 लक्षम्।</b> मूल्यम् अधिकम्, अतः TDS ₹60 लक्षस्य 1%, ₹60,000।",
        "<b>प्रत्येकक्रेतुः भागः ₹50 लक्षात् न्यूनः, किन्तु सकलं ततः अधिकम्।</b> सीमा सर्वैः क्रेतृभिः सर्वेभ्यः विक्रेतृभ्यः दत्ते सकल"
        "धने दृश्यते (Note 1), अतः प्रत्येकः क्रेता स्वभागे TDS कर्तयति।",
        "<b>अनिवासी (NRI) विक्रेता।</b> भिन्नः नियमः, मूलधनलाभदरेण: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI सम्पत्ति-TDS गणकम्</a> (आङ्ग्लभाषायाम्) पश्यतु।',
        "<b>ग्रामीणक्षेत्रस्य कृषिभूमौ</b> अयं TDS न भवति।",
        "विलम्बकर्तनस्य विलम्बनिक्षेपस्य वा व्याजः विलम्बशुल्कं च अत्र न गण्येते; पुरातनदराः मासे 1% 1.5% च आसन्, वर्तमाननियमान् पश्यतु।"]),
          ("प्रश्नाः", [
        "<b>किं TAN आवश्यकम्?</b> न। व्यक्तयः ई-फाइलिंग पोर्टल इत्यत्र Form 141 चालान-सह-विवरणं पूरयन्ति।",
        "<b>TDS भारः कस्मिन्?</b> विक्रेतरि। भवान् तस्मै मूल्यात् TDS न्यूनीकृत्य ददाति, सः स्वविवरणपत्रे TDS याचते।",
        f"<b>TDS {_SDV} इत्यस्मिन् उत मूल्ये भवति?</b> यत् अधिकं तस्मिन् (धारा 393(1) Table item 3(i) Note 3 च)। {_SDV} लिखतु, "
        "एतत् गणकम् अधिकम् अङ्कं गृह्णाति।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "प्रत्येकभुगतानस्य 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN-रहिते विक्रेतरि 20%, अन्येषु 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "सम्पत्तिः",
    "Price you pay, in all": "भवान् सकलं कियत् मूल्यं ददाति", "As in the agreement": "यथा अनुबन्धे (agreement) लिखितम्",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्येन निर्धारितं मूल्यं, पञ्जीकरणपत्रेभ्यः। एतत् मूल्यात् अधिकं चेत् TDS अस्मिन् एव भवति। रिक्तं त्यजति चेत् मूल्येन समम्",
    "What is it?": "एतत् किम्?", "House, flat, shop or plot": "गृहं, फ्लैट, आपणः, भूखण्डः वा",
    "Agricultural land in a rural area": "ग्रामीणक्षेत्रस्य कृषिभूमिः",
    "Is the seller a resident?": "किं विक्रेता निवासी?", "Resident in India": "भारतस्य निवासी", "Non-resident (NRI)": "अनिवासी (NRI)",
    "Sellers": "विक्रेतारः", "Seller": "विक्रेतारः", "Add a seller": "एकं विक्रेतारं योजयतु",
    "Share of the price (%)": "मूल्ये भागः (%)", "Blank: shared equally": "रिक्तं त्यजति चेत् समं विभज्यते",
    "Valid PAN": "मान्यं PAN", "No PAN or inoperative": "PAN नास्ति, निष्क्रियं वा",
    "Buyers (you and co-buyers)": "क्रेतारः (भवान् सहक्रेतारः च)", "Buyer": "क्रेता", "Add a buyer": "एकं क्रेतारं योजयतु",
    "Payments (instalments)": "भुगतानानि (किस्ताः)", "Payment": "भुगतानम्", "Add a payment": "एकं भुगतानं योजयतु",
    "Date": "तिथिः", "Amount": "धनम्",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "अग्रिमधनं प्रत्येकः किस्तः च। रिक्तं त्यजति चेत् सम्पूर्णं मूल्यम् एकवारं दत्तं मन्यते, तिथिं विना।",
    f"Property TDS, tax year {Y}": f"सम्पत्तौ TDS, करवर्षम् {Y}",
    "Enter the price to see the TDS.": "TDS द्रष्टुं मूल्यं लिखतु।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "भवान् यत् मूल्यं ददाति, तत् लिखतु।",
    "No TDS on agricultural land in a rural area": "ग्रामीणक्षेत्रस्य कृषिभूमौ TDS नास्ति",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "अयं TDS गृहाय, फ्लैट इत्यस्मै, आपणाय, अन्यभूम्यै च। परीक्षताम् यत् भूमिः अधिनियमपरिभाषानुसारं ग्रामीणकृषिभूमिः अस्ति।",
    "An NRI seller is a different rule": "NRI विक्रेतुः कृते भिन्नः नियमः",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% न, मूलधनलाभदरेण कर्तयतु। NRI सम्पत्ति-TDS गणकं (आङ्ग्लभाषायाम्) पश्यतु।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS नास्ति: मूल्यं {_SDV} च उभे ₹50 लक्षात् न्यूने",
    "No TDS: the price is under ₹50 lakh": "TDS नास्ति: मूल्यं ₹50 लक्षात् न्यूनम्",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS तदा भवति यदा मूल्यं {_SDV} वा ₹50 लक्षं तदधिकं वा, द्वयोः यत् अधिकं तस्य 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आयकर-अधिनियम, 2025 इत्यस्य धारा 393(1) Table item 3(i) तस्य Note 3 च (पुरातनी 194IA)। सूचना, परामर्शः न।",
    "Information, not advice.": "सूचना, परामर्शः न।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "प्रत्येकक्रेतुः भागः ₹50 लक्षात् न्यूनः, किन्तु सम्पूर्णं मूल्यं न। सीमा अस्मिन् दृश्यते यत् सर्वे क्रेतारः सर्वेभ्यः विक्रेतृभ्यः मिलित्वा "
        "कियत् ददति (Table item 3 इत्यस्य Note 1), अतः प्रत्येकः क्रेता TDS कर्तयति।",
    # the payments table
    "Paid to seller": "विक्रेत्रे दत्तम्", "Form 141 due": "Form 141 अन्तिमतिथिः", "Add the date": "तिथिं लिखतु",
    "Total": "सकलम्",
    # result rows and working
    "Price": "मूल्यम्", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS अस्मिन् एव गणितम्)",
    "TDS rate": "TDS दरः", "1% (20% for a seller with no PAN)": "1% (PAN-रहिताय विक्रेत्रे 20%)",
    "Total TDS": "सकलं TDS", "Net paid to seller": "विक्रेत्रे सकलं दत्तम्",
    "Test": "परीक्षा",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"मूल्यं {_SDV} वा ₹50 लक्षं तदधिकं वा; TDS अधिके, अर्थात् {_SDV} इत्यस्मिन्",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"मूल्यं {_SDV} वा ₹50 लक्षं तदधिकं वा; TDS अधिके, अर्थात् मूल्ये",
    "Rate": "दरः", "1%, 20% where the seller gave no PAN (section 397)": "1%, यत्र विक्रेत्रा PAN न दत्तं तत्र 20% (धारा 397)",
    "Section 393(1) item 3(i)": "धारा 393(1) item 3(i)",
    "Each payment, each seller’s share": "प्रत्येकं भुगतानं, प्रत्येकविक्रेतुः भागः",
    # what to do (hint)
    "What to do.": "किं करणीयम्।",
    "Get each seller’s PAN before the first payment.": "प्रथमभुगतानात् पूर्वं प्रत्येकविक्रेतुः PAN गृह्णातु।",
    "Deduct from every payment, the token and advances too.": "प्रत्येकभुगतानात् कर्तयतु, अग्रिमधनात् अपि।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कर्तनमासस्य समाप्तेः 30 दिनानाम् अन्तः ई-फाइलिंग पोर्टल इत्यत्र Form 141 चालान-सह-विवरणेन TDS निक्षिपतु। TAN आवश्यकं नास्ति।",
    "Give the seller the certificate from the portal.": "विक्रेत्रे पोर्टल तः प्राप्तं प्रमाणपत्रं ददातु।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>किं करणीयम्।</b><ol><li>प्रथमभुगतानात् पूर्वं प्रत्येकविक्रेतुः PAN गृह्णातु।</li><li>प्रत्येकभुगतानात् कर्तयतु, अग्रिमधनात् अपि।</li>"
        "<li>कर्तनमासस्य समाप्तेः 30 दिनानाम् अन्तः ई-फाइलिंग पोर्टल इत्यत्र Form 141 चालान-सह-विवरणेन TDS निक्षिपतु। TAN "
        "आवश्यकं नास्ति।</li><li>विक्रेत्रे पोर्टल तः प्राप्तं प्रमाणपत्रं ददातु।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "भागाः योजिताः 100% न भवन्ति: ते 100% अनुपाते परिवर्तिताः।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} इत्यस्मिन् गणितं TDS एकस्मात् भुगतानात् अधिकम्, अतः तत् सम्पूर्णभुगतानेन समं दर्शितम्: भवता लिखितं {_SDV} परीक्षताम्।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 अन्तिमतिथीः द्रष्टुं प्रत्येकभुगतानस्य तिथिं लिखतु।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "विलम्बकर्तनस्य विलम्बनिक्षेपस्य वा व्याजः शुल्कं च अत्र न गण्येते। सूचना, परामर्शः न।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% न, मूलधनलाभदरेण कर्तयतु। <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI सम्पत्ति-TDS '
     'गणकम्</a> (आङ्ग्लभाषायाम्) पश्यतु।'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "क्रेतुः $1 TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "क्रेतुः $1 TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "विक्रेता $1 प्राप्नोति ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "सकलं TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 भुगतानानि, सकलम् $2: विक्रेता $3 प्राप्नोति। $4, {_SDV} अनुसारं वर्धितम्।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 भुगतानानि, सकलम् $2: विक्रेता $3 प्राप्नोति। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, मूल्यात् अधिकम्, अतः TDS {_SDV} इत्यस्य 1%: प्रत्येकभुगताने, $2 मध्ये तस्य भागः। विक्रेता तथापि मूल्यात् "
     "इदं TDS न्यूनीकृत्य एव प्राप्नोति।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "भुगतानानि योजयित्वा $1 भवति, मूल्यं $2 न: परीक्षताम्।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"सम्पत्तौ TDS: $2 मूल्ये $1 ({_SDV} $3)। विक्रेता $4 प्राप्नोति।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "सम्पत्तौ TDS: $2 मूल्ये $1। विक्रेता $3 प्राप्नोति।"),
]
