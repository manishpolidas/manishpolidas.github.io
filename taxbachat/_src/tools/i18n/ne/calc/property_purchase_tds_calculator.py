"""Nepali page hi/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.ne.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "स्टाम्प शुल्क मूल्य"   # stamp duty value

PAGE = dict(
    name="सम्पत्ति खरिदमा TDS",
    title=f"सम्पत्ति खरिदमा TDS क्याल्कुलेटर (किन्नेका लागि), नेपालीमा | {C.SITE_NAME}",
    desc="बासिन्दाबाट घर, फ्ल्याट वा प्लट किन्दै हुनुहुन्छ? हरेक किस्तामा 1% TDS, हरेक किन्नेको भाग, बेच्नेले पाउने रकम "
         "र Form 141 को अन्तिम मिति हेर्नुहोस्।",
    blurb="बासिन्दाबाट सम्पत्ति किन्दै हुनुहुन्छ? हरेक किस्तामा 1% TDS, हरेक किन्नेको भाग, बेच्नेले पाउने रकम र Form 141 का "
          "अन्तिम मिति।",
    h1="सम्पत्ति खरिदमा TDS क्याल्कुलेटर: किन्नेका लागि 1% TDS",
    lede=f"तपाईं कुनै बासिन्दाबाट घर, फ्ल्याट वा प्लट किन्नुहुन्छ र मूल्य वा {_SDV} ₹50 लाख वा बढी छ भने, बेच्नेलाई "
         "पैसा दिनुअघि तपाईंले दुईमध्ये जुन बढी हुन्छ त्यसको 1% काट्नुहुन्छ। मूल्य, किन्ने, बेच्ने र हरेक भुक्तानी हाल्नुहोस्, र TDS, "
         "बेच्नेले पाउने रकम र जम्मा गर्ने अन्तिम मिति हेर्नुहोस्।",
    small=f"कर वर्ष {Y}, बासिन्दा बेच्नेबाट घर, फ्ल्याट वा गैर-कृषि जग्गाको खरिद। ढिलो काट्दा वा जम्मा गर्दाको ब्याज र शुल्क यहाँ "
          "निकालिँदैनन्। " + SHORT,
    secs=[("हिसाब कसरी निकालिन्छ", [
        f"<b>मूल्य र {_SDV} जाँच्नुहोस्।</b> मूल्य वा {_SDV} ₹50 लाख वा बढी भए TDS लाग्छ, र यो दुईमध्ये जुन बढी "
        "हुन्छ त्यसको 1% हुन्छ, पूरै रकममा, ₹50 लाखभन्दा माथिको भागमा मात्र होइन। आयकर ऐन, 2025 को धारा 393(1), तालिका "
        "(Table) item 3(i) (पुरानो धारा 194IA) र त्यसको Note 3; Finance Act, 2026 को धारा 84(a) ले यो Note लाई 1 अप्रिल 2026 देखि item "
        "3(i) मा लागू गर्छ। ग्रामीण क्षेत्रको कृषि भूमिमा लाग्दैन; बेच्ने गैर-बासिन्दा भए पनि लाग्दैन।",
        f"<b>हरेक भुक्तानीमा दर लगाउनुहोस्।</b> हरेक किस्ताको 1%, टोकन र एडभान्स पनि। जहाँ {_SDV} बढी छ, त्यहाँ हरेक भुक्तानीको TDS त्यसैको "
        f"हिसाबले बढ्छ: {_SDV} मा त्यो भुक्तानीको भाग। कुनै बेच्नेको PAN छैन वा निष्क्रिय (inoperative) छ भने, त्यो बेच्नेको "
        "भागमा 20% (धारा 397)।",
        "<b>बाँड्नुहोस्।</b> हरेक किन्नेले आफ्नो भागमा TDS काट्छ; हरेक बेच्नेको भागमा PAN छुट्टै हेरिन्छ।",
        "<b>जम्मा गर्नुहोस्।</b> कटौतीको महिना सकिएको 30 दिनभित्र, ई-फाइलिङ पोर्टलमा Form 141 चलान-सह-विवरणबाट। TAN "
        "चाहिँदैन। बेच्नेले TDS प्रमाणपत्र TRACES पोर्टलबाट डाउनलोड गर्न सक्छ (Form 141 FAQs 11 र 22)।"]),
          ("उदाहरण", [
        "₹75 लाख, ₹25 लाखका तीन किस्तामा। मूल्य ₹50 लाखभन्दा माथि छ, त्यसैले हरेक किस्तामा 1%: ₹25,000 काटियो र बेच्नेलाई "
        "₹24,75,000 दिइयो, कुल ₹75,000 TDS। दुई बराबर किन्ने भए हरेक किस्ताबाट हरेकले ₹12,500 काट्छ।"]),
          ("विशेष अवस्था", [
        f"<b>मूल्य ₹49 लाख, {_SDV} ₹52 लाख।</b> {_SDV} ₹50 लाख वा बढी छ, त्यसैले TDS लाग्छ: ₹52 लाखको 1%, ₹52,000, "
        "तपाईंले बेच्नेलाई ₹49 लाखबाट ₹52,000 घटाएर दिनुभए पनि।",
        f"<b>मूल्य ₹60 लाख, {_SDV} ₹55 लाख।</b> मूल्य बढी छ, त्यसैले TDS ₹60 लाखको 1%, ₹60,000।",
        "<b>हरेक किन्नेको भाग ₹50 लाखभन्दा कम, तर जम्मा त्योभन्दा बढी।</b> सीमा सबै किन्नेले सबै बेच्नेलाई दिएको कुल "
        "रकममा हेरिन्छ (Note 1), त्यसैले हरेक किन्नेले आफ्नो भागमा TDS काट्छ।",
        "<b>गैर-बासिन्दा (NRI) बेच्ने।</b> छुट्टै नियम, पुँजीगत लाभको दरमा: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI सम्पत्ति TDS क्याल्कुलेटर</a> (अङ्ग्रेजीमा) हेर्नुहोस्।',
        "<b>ग्रामीण क्षेत्रको कृषि भूमि</b> मा यो TDS लाग्दैन।",
        "ढिलो काट्दा वा जम्मा गर्दाको ब्याज र लेट शुल्क यहाँ निकालिँदैनन्; पुराना दर महिनाको 1% र 1.5% थिए, हालका नियम हेर्नुहोस्।"]),
          ("प्रश्न", [
        "<b>के TAN चाहिन्छ?</b> चाहिँदैन। व्यक्तिले ई-फाइलिङ पोर्टलमा Form 141 चलान-सह-विवरण भर्छन्।",
        "<b>TDS को भार कसमाथि हो?</b> बेच्नेमाथि। तपाईं उसलाई मूल्यबाट TDS घटाएर दिनुहुन्छ, र उसले आफ्नो रिटर्नमा TDS दाबी गर्छ।",
        f"<b>TDS {_SDV} मा लाग्छ कि मूल्यमा?</b> जुन बढी हुन्छ त्यसमा (धारा 393(1) Table item 3(i) र Note 3)। {_SDV} हाल्नुहोस्, "
        "यो क्याल्कुलेटरले बढी भएको अङ्क लिन्छ।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "हरेक भुक्तानीको 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN नभएको बेच्नेमा 20%, बाँकीमा 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "सम्पत्ति",
    "Price you pay, in all": "तपाईं जम्मा कति मूल्य तिर्नुहुन्छ", "As in the agreement": "सम्झौता (agreement) मा लेखिएअनुसार",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राज्यले तोकेको मूल्य, रजिस्ट्रेसनका कागजबाट। यो मूल्यभन्दा बढी भए TDS यसैमा लाग्छ। खाली छोडे मूल्य बराबर",
    "What is it?": "यो के हो?", "House, flat, shop or plot": "घर, फ्ल्याट, पसल वा प्लट",
    "Agricultural land in a rural area": "ग्रामीण क्षेत्रको कृषि भूमि",
    "Is the seller a resident?": "के बेच्ने बासिन्दा हो?", "Resident in India": "भारतको बासिन्दा", "Non-resident (NRI)": "गैर-बासिन्दा (NRI)",
    "Sellers": "बेच्ने", "Seller": "बेच्ने", "Add a seller": "एउटा बेच्ने थप्नुहोस्",
    "Share of the price (%)": "मूल्यमा भाग (%)", "Blank: shared equally": "खाली छोडे बराबर बाँडिन्छ",
    "Valid PAN": "मान्य PAN", "No PAN or inoperative": "PAN छैन, वा निष्क्रिय",
    "Buyers (you and co-buyers)": "किन्ने (तपाईं र साथका किन्ने)", "Buyer": "किन्ने", "Add a buyer": "एउटा किन्ने थप्नुहोस्",
    "Payments (instalments)": "भुक्तानी (किस्ता)", "Payment": "भुक्तानी", "Add a payment": "एउटा भुक्तानी थप्नुहोस्",
    "Date": "मिति", "Amount": "रकम",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टोकन, एडभान्स र हरेक किस्ता। खाली छोडे पूरै मूल्य एकै पटक, मितिबिना, दिएको मानिन्छ।",
    f"Property TDS, tax year {Y}": f"सम्पत्तिमा TDS, कर वर्ष {Y}",
    "Enter the price to see the TDS.": "TDS हेर्न मूल्य हाल्नुहोस्।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "तपाईंले तिर्ने मूल्य हाल्नुहोस्।",
    "No TDS on agricultural land in a rural area": "ग्रामीण क्षेत्रको कृषि भूमिमा TDS छैन",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "यो TDS घर, फ्ल्याट, पसल र अन्य जग्गाका लागि हो। जग्गा ऐनको परिभाषाअनुसार ग्रामीण कृषि भूमि हो कि होइन जाँच्नुहोस्।",
    "An NRI seller is a different rule": "NRI बेच्नेका लागि छुट्टै नियम छ",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% होइन, पुँजीगत लाभको दरमा काट्नुहोस्। NRI सम्पत्ति TDS क्याल्कुलेटर (अङ्ग्रेजीमा) हेर्नुहोस्।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS छैन: मूल्य र {_SDV} दुवै ₹50 लाखभन्दा कम छन्",
    "No TDS: the price is under ₹50 lakh": "TDS छैन: मूल्य ₹50 लाखभन्दा कम छ",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"मूल्य वा {_SDV} ₹50 लाख वा बढी भए TDS लाग्छ, दुईमध्ये जुन बढी हुन्छ त्यसको 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आयकर ऐन, 2025 को धारा 393(1) Table item 3(i) र त्यसको Note 3 (पुरानो 194IA)। जानकारी, सल्लाह होइन।",
    "Information, not advice.": "जानकारी, सल्लाह होइन।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "हरेक किन्नेको भाग ₹50 लाखभन्दा कम छ, तर पूरै मूल्य होइन। सीमा सबै किन्नेले सबै बेच्नेलाई मिलाएर "
        "कति दिन्छन् भन्नेमा हेरिन्छ (Table item 3 को Note 1), त्यसैले हरेक किन्नेले TDS काट्छ।",
    # the payments table
    "Paid to seller": "बेच्नेलाई दिइएको", "Form 141 due": "Form 141 को अन्तिम मिति", "Add the date": "मिति हाल्नुहोस्",
    "Total": "जम्मा",
    # result rows and working
    "Price": "मूल्य", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS यसैमा निकालिएको)",
    "TDS rate": "TDS को दर", "1% (20% for a seller with no PAN)": "1% (PAN नभएको बेच्नेका लागि 20%)",
    "Total TDS": "कुल TDS", "Net paid to seller": "बेच्नेलाई दिइएको कुल",
    "Test": "जाँच",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"मूल्य वा {_SDV} ₹50 लाख वा बढी; TDS बढी भएकोमा, अर्थात् {_SDV} मा",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"मूल्य वा {_SDV} ₹50 लाख वा बढी; TDS बढी भएकोमा, अर्थात् मूल्यमा",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, जहाँ बेच्नेले PAN दिएको छैन त्यहाँ 20% (धारा 397)",
    "Section 393(1) item 3(i)": "धारा 393(1) item 3(i)",
    "Each payment, each seller’s share": "हरेक भुक्तानी, हरेक बेच्नेको भाग",
    # what to do (hint)
    "What to do.": "के गर्ने।",
    "Get each seller’s PAN before the first payment.": "पहिलो भुक्तानीअघि हरेक बेच्नेको PAN लिनुहोस्।",
    "Deduct from every payment, the token and advances too.": "हरेक भुक्तानीबाट काट्नुहोस्, टोकन र एडभान्सबाट पनि।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "कटौतीको महिना सकिएको 30 दिनभित्र ई-फाइलिङ पोर्टलमा Form 141 चलान-सह-विवरणबाट TDS जम्मा गर्नुहोस्। TAN चाहिँदैन।",
    "Give the seller the certificate from the portal.": "बेच्नेलाई पोर्टलबाट पाएको प्रमाणपत्र दिनुहोस्।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>के गर्ने।</b><ol><li>पहिलो भुक्तानीअघि हरेक बेच्नेको PAN लिनुहोस्।</li><li>हरेक भुक्तानीबाट काट्नुहोस्, टोकन र एडभान्सबाट पनि।</li>"
        "<li>कटौतीको महिना सकिएको 30 दिनभित्र ई-फाइलिङ पोर्टलमा Form 141 चलान-सह-विवरणबाट TDS जम्मा गर्नुहोस्। TAN "
        "चाहिँदैन।</li><li>बेच्नेलाई पोर्टलबाट पाएको प्रमाणपत्र दिनुहोस्।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "भागहरू जोड्दा 100% बन्दैन: तिनलाई 100% को अनुपातमा बदलिएको छ।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} मा निकालिएको TDS एउटा भुक्तानीभन्दा बढी छ, त्यसैले त्यसलाई पूरै भुक्तानी बराबर देखाइएको छ: तपाईंले हालेको {_SDV} जाँच्नुहोस्।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 का अन्तिम मिति हेर्न हरेक भुक्तानीको मिति हाल्नुहोस्।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "ढिलो काट्दा वा जम्मा गर्दाको ब्याज र शुल्क यहाँ निकालिँदैनन्। जानकारी, सल्लाह होइन।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% होइन, पुँजीगत लाभको दरमा काट्नुहोस्। <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI सम्पत्ति TDS '
     'क्याल्कुलेटर</a> (अङ्ग्रेजीमा) हेर्नुहोस्।'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "किन्ने $1 को TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "किन्ने $1 को TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "बेच्ने $1 ले पाउँछ ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "कुल TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 भुक्तानी, जम्मा $2: बेच्नेले $3 पाउँछ। $4, {_SDV} को हिसाबले बढाएर।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 भुक्तानी, जम्मा $2: बेच्नेले $3 पाउँछ। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, मूल्यभन्दा बढी छ, त्यसैले TDS {_SDV} को 1% हो: हरेक भुक्तानीमा, $2 मा त्यसको भाग। बेच्नेले तैपनि मूल्यबाट "
     "यो TDS घटाएरै पाउँछ।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "भुक्तानी जोड्दा $1 बन्छ, मूल्य $2 होइन: जाँच्नुहोस्।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"सम्पत्तिमा TDS: $2 को मूल्यमा $1 ({_SDV} $3)। बेच्नेले $4 पाउँछ।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "सम्पत्तिमा TDS: $2 को मूल्यमा $1। बेच्नेले $3 पाउँछ।"),
]
