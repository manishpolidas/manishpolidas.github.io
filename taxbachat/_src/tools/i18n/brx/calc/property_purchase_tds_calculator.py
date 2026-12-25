"""Bodo page brx/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.brx.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "स्टाम्प फि दाम"   # stamp duty value

PAGE = dict(
    name="सम्पत्ति बायनायाव TDS",
    title=f"सम्पत्ति बायनायाव TDS कैलकुलेटर (बायग्रानि थाखाय), बड़ो रावआव | {C.SITE_NAME}",
    desc="थाग्रानिफ्राय न, फ्लेट एबा प्लट बायदोंमा? किस्ति फ्रोमबोआव 1% TDS, बायग्रा फ्रोमबोनि बाहागो, फानग्राया मोननाय रां "
         "आरो Form 141 नि जोबथा तारिख नाय।",
    blurb="थाग्रानिफ्राय सम्पत्ति बायदोंमा? किस्ति फ्रोमबोआव 1% TDS, बायग्रा फ्रोमबोनि बाहागो, फानग्राया मोननाय रां आरो Form 141 नि "
          "जोबथा तारिखफोर।",
    h1="सम्पत्ति बायनायाव TDS कैलकुलेटर: बायग्रानि थाखाय 1% TDS",
    lede=f"नोंथां मोनसे थाग्रानिफ्राय न, फ्लेट एबा प्लट बायब्ला आरो दाम एबा {_SDV} ₹50 लाख एबा बांसिन जायोब्ला, फानग्रानो "
         "रां होनायनि सिगां मोननैनि गेजेराव जेबे बांसिन बेनि 1% खावो। दाम, बायग्रा, फानग्रा आरो होनाय फ्रोमबो लिर, आरो TDS, "
         "फानग्राया मोननाय रां आरो जमा खालामनायनि जोबथा तारिख नाय।",
    small=f"खाजना बोसोर {Y}, थाग्रा फानग्रानिफ्राय न, फ्लेट एबा आबाद नङै हा बायनाय। देरिआव खावनाय एबा जमा खालामनायनि सुद आरो फि बेयाव "
          "दिहुना। " + SHORT,
    secs=[("हिसाब माबोरै जायो", [
        f"<b>दाम आरो {_SDV} नायसं।</b> दाम एबा {_SDV} ₹50 लाख एबा बांसिन जायोब्ला TDS लागो, आरो बेयो मोननैनि गेजेराव जेबे बांसिन "
        "बेनि 1%, गासै रांआव, ₹50 लाखनिख्रुइ बांसिन बाहागोआवल' नङा। आय खाजना आइन, 2025 नि दफा 393(1), टेबुल "
        "(Table) item 3(i) (गोजाम दफा 194IA) आरो बेनि Note 3; Finance Act, 2026 नि दफा 84(a) आ बे Note खौ 1 एप्रिल 2026 निफ्राय item "
        "3(i) आव लागायो। गामिनि आबादनि हायाव नङा; फानग्रा थाग्रा नङाब्लाबो नङा।",
        f"<b>होनाय फ्रोमबोआव दर लागाय।</b> किस्ति फ्रोमबोनि 1%, टकेन आरो एडभान्सबो। जेराव {_SDV} बांसिन, बेयाव होनाय फ्रोमबोनि TDS आ बेनि "
        f"हिसाबै बांगोन: {_SDV} आव बै होनायनि बाहागो। जायखिजाया फानग्रानि PAN गैयाब्ला एबा हाबा मावाब्ला (inoperative), बै फानग्रानि "
        "बाहागोआव 20% (दफा 397)।",
        "<b>रान।</b> बायग्रा फ्रोमबोआ गावनि बाहागोआव TDS खावो; फानग्रा फ्रोमबोनि बाहागोआव PAN गुबुनै नायसंनाय जायो।",
        "<b>जमा खालाम।</b> खावनाय दान जोबनायनिफ्राय 30 सान सिङाव, इ-फाइलिं पर्टेलआव Form 141 चालान-आरो-स्टेटमेन्टजों। TAN "
        "नांगौ नङा। फानग्राया TDS सार्टिफिकेटखौ TRACES पर्टेलनिफ्राय डाउनल'ड खालामनो हायो (Form 141 FAQs 11 आरो 22)।"]),
          ("बिदिन्थि", [
        "₹75 लाख, ₹25 लाखनि थाम किस्तियाव। दामआ ₹50 लाखनिख्रुइ बांसिन, बेनिखायनो किस्ति फ्रोमबोआव 1%: ₹25,000 खावदों आरो फानग्रानो "
        "₹24,75,000 होदों, गासै ₹75,000 TDS। सानै समान बायग्रा थाब्ला किस्ति फ्रोमबोनिफ्राय सासे सासेआ ₹12,500 खावो।"]),
          ("गुबुन जाथायफोर", [
        f"<b>दाम ₹49 लाख, {_SDV} ₹52 लाख।</b> {_SDV} ₹50 लाख एबा बांसिन, बेनिखायनो TDS लागो: ₹52 लाखनि 1%, ₹52,000, "
        "नोंथां फानग्रानो ₹49 लाखनिफ्राय ₹52,000 खमनानै होबोब्लाबो।",
        f"<b>दाम ₹60 लाख, {_SDV} ₹55 लाख।</b> दामआ बांसिन, बेनिखायनो TDS ₹60 लाखनि 1%, ₹60,000।",
        "<b>बायग्रा फ्रोमबोनि बाहागो ₹50 लाखनिख्रुइ खम, नाथाय गासैआ बेनिख्रुइ बांसिन।</b> सिमाखौ गासै बायग्रानिफ्राय गासै फानग्रानो होनाय गासै "
        "रांआव नायो (Note 1), बेनिखायनो बायग्रा फ्रोमबोआ गावनि बाहागोआव TDS खावो।",
        "<b>थाग्रा नङै (NRI) फानग्रा।</b> गुबुन आइन, केपिटेल गेइननि दराव: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI सम्पत्ति TDS कैलकुलेटर</a> (इंराजियाव) नाय।',
        "<b>गामिनि आबादनि हा</b> आव बे TDS लागा।",
        "देरिआव खावनाय एबा जमा खालामनायनि सुद आरो लेट फि बेयाव दिहुना; गोजाम दरफोरा दानाव 1% आरो 1.5% जादोंमोन, दिनैनि नियम नाय।"]),
          ("सोंथि", [
        "<b>TAN नांगौमा?</b> नङा। मानसिफोरा इ-फाइलिं पर्टेलआव Form 141 चालान-आरो-स्टेटमेन्ट फाइल खालामो।",
        "<b>TDS नि बोजा सोर सायाव?</b> फानग्रानि सायाव। नोंथां बिनो दामनिफ्राय TDS खमनानै होयो, आरो बियो गावनि रिटार्नआव TDS नि दाबि खालामो।",
        f"<b>TDS {_SDV} आव लागो एबा दामआव?</b> जेबे बांसिन बेयाव (दफा 393(1) Table item 3(i) आरो Note 3)। {_SDV} लिर, "
        "बे कैलकुलेटरआ बांसिन अनजिमाखौ लायो।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "होनाय फ्रोमबोनि 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN गैयि फानग्राव 20%, बाकियाव 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "सम्पत्ति",
    "Price you pay, in all": "नोंथां गासै बेसेबां दाम होयो", "As in the agreement": "गावजानाय (agreement) आव लिरनाय बादि",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "राइज'आ थिक खालामनाय दाम, रेजिस्ट्रिनि कागजनिफ्राय। बेयो दामनिख्रुइ बांसिन जायोब्ला TDS बेयावनो लागो। लांदां दोनब्ला दामनि समान",
    "What is it?": "बेयो मा?", "House, flat, shop or plot": "न, फ्लेट, दकान एबा प्लट",
    "Agricultural land in a rural area": "गामिनि आबादनि हा",
    "Is the seller a resident?": "फानग्राया थाग्रा नामा?", "Resident in India": "भारतनि थाग्रा", "Non-resident (NRI)": "थाग्रा नङा (NRI)",
    "Sellers": "फानग्रा", "Seller": "फानग्रा", "Add a seller": "मोनसे फानग्रा दाजाब",
    "Share of the price (%)": "दामआव बाहागो (%)", "Blank: shared equally": "लांदां दोनब्ला समानै रानो",
    "Valid PAN": "थार PAN", "No PAN or inoperative": "PAN गैया, एबा हाबा मावा",
    "Buyers (you and co-buyers)": "बायग्रा (नोंथां आरो लोगो बायग्राफोर)", "Buyer": "बायग्रा", "Add a buyer": "मोनसे बायग्रा दाजाब",
    "Payments (instalments)": "होनाय (किस्ति)", "Payment": "होनाय", "Add a payment": "मोनसे होनाय दाजाब",
    "Date": "तारिख", "Amount": "रां",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "टकेन, एडभान्स आरो किस्ति फ्रोमबो। लांदां दोनब्ला गासै दामखौ खेबसेयाव होनाय होनना गनायो, तारिख गैयि।",
    f"Property TDS, tax year {Y}": f"सम्पत्तियाव TDS, खाजना बोसोर {Y}",
    "Enter the price to see the TDS.": "TDS नायनो दाम लिर।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "नोंथांनि होनाय दाम लिर।",
    "No TDS on agricultural land in a rural area": "गामिनि आबादनि हायाव TDS गैया",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "बे TDS आ न, फ्लेट, दकान आरो गुबुन हानि थाखाय। हाया आइननि ओंथि बादि गामिनि आबादनि हा नामा नायसं।",
    "An NRI seller is a different rule": "NRI फानग्रानि थाखाय गुबुन आइन दं",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% नङा, केपिटेल गेइननि दरजों खाव। NRI सम्पत्ति TDS कैलकुलेटर (इंराजियाव) नाय।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS गैया: दाम आरो {_SDV} मोननैबो ₹50 लाखनिख्रुइ खम",
    "No TDS: the price is under ₹50 lakh": "TDS गैया: दामआ ₹50 लाखनिख्रुइ खम",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"दाम एबा {_SDV} ₹50 लाख एबा बांसिन जायोब्ला TDS लागो, मोननैनि गेजेराव जेबे बांसिन बेनि 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "आय खाजना आइन, 2025 नि दफा 393(1) Table item 3(i) आरो बेनि Note 3 (गोजाम 194IA)। फोरमायथि, बुद्धि नङा।",
    "Information, not advice.": "फोरमायथि, बुद्धि नङा।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "बायग्रा फ्रोमबोनि बाहागो ₹50 लाखनिख्रुइ खम, नाथाय गासै दाम नङा। सिमाखौ गासै बायग्राया गासै फानग्रानो दाजाबनानै "
        "बेसेबां होयो बेनि सायाव नायो (Table item 3 नि Note 1), बेनिखायनो बायग्रा फ्रोमबोआ TDS खावो।",
    # the payments table
    "Paid to seller": "फानग्रानो होनाय", "Form 141 due": "Form 141 नि जोबथा तारिख", "Add the date": "तारिख लिर",
    "Total": "गासै",
    # result rows and working
    "Price": "दाम", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS बेयावनो दिहुननाय)",
    "TDS rate": "TDS नि दर", "1% (20% for a seller with no PAN)": "1% (PAN गैयि फानग्रानि थाखाय 20%)",
    "Total TDS": "गासै TDS", "Net paid to seller": "फानग्रानो गासै होनाय",
    "Test": "नायसंनाय",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"दाम एबा {_SDV} ₹50 लाख एबा बांसिन; TDS बांसिनआव, बेनि ओंथि {_SDV} आव",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"दाम एबा {_SDV} ₹50 लाख एबा बांसिन; TDS बांसिनआव, बेनि ओंथि दामआव",
    "Rate": "दर", "1%, 20% where the seller gave no PAN (section 397)": "1%, फानग्राया PAN होआखै जायगायाव 20% (दफा 397)",
    "Section 393(1) item 3(i)": "दफा 393(1) item 3(i)",
    "Each payment, each seller’s share": "होनाय फ्रोमबो, फानग्रा फ्रोमबोनि बाहागो",
    # what to do (hint)
    "What to do.": "मा मावगोन।",
    "Get each seller’s PAN before the first payment.": "गिबि होनायनि सिगां फानग्रा फ्रोमबोनि PAN ला।",
    "Deduct from every payment, the token and advances too.": "होनाय फ्रोमबोनिफ्राय खाव, टकेन आरो एडभान्सनिफ्रायबो।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "खावनाय दान जोबनायनिफ्राय 30 सान सिङाव इ-फाइलिं पर्टेलआव Form 141 चालान-आरो-स्टेटमेन्टजों TDS जमा खालाम। TAN नांगौ नङा।",
    "Give the seller the certificate from the portal.": "फानग्रानो पर्टेलनिफ्राय मोननाय सार्टिफिकेट हो।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>मा मावगोन।</b><ol><li>गिबि होनायनि सिगां फानग्रा फ्रोमबोनि PAN ला।</li><li>होनाय फ्रोमबोनिफ्राय खाव, टकेन आरो एडभान्सनिफ्रायबो।</li>"
        "<li>खावनाय दान जोबनायनिफ्राय 30 सान सिङाव इ-फाइलिं पर्टेलआव Form 141 चालान-आरो-स्टेटमेन्टजों TDS जमा खालाम। TAN "
        "नांगौ नङा।</li><li>फानग्रानो पर्टेलनिफ्राय मोननाय सार्टिफिकेट हो।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "बाहागोफोरा दाजाबब्ला 100% जाया: बेफोरखौ 100% नि अनुपातआव सोलायनाय जादों।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} आव दिहुननाय TDS आ मोनसे होनायनिख्रुइ बांसिन, बेनिखायनो बेखौ गासै होनायनि समान दिन्थिनाय जादों: नोंथांनि लिरनाय {_SDV} नायसं।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 नि जोबथा तारिखफोर नायनो होनाय फ्रोमबोनि तारिख लिर।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "देरिआव खावनाय एबा जमा खालामनायनि सुद आरो फि बेयाव दिहुना। फोरमायथि, बुद्धि नङा।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% नङा, केपिटेल गेइननि दरजों खाव। <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI सम्पत्ति TDS '
     'कैलकुलेटर</a> (इंराजियाव) नाय।'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "बायग्रा $1 नि TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "बायग्रा $1 नि TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "फानग्रा $1 आ मोनो ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "गासै TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 होनाय, गासै $2: फानग्राया $3 मोनो। $4, {_SDV} नि हिसाबै बांहोनानै।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 होनाय, गासै $2: फानग्राया $3 मोनो। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, दामनिख्रुइ बांसिन, बेनिखायनो TDS आ {_SDV} नि 1%: होनाय फ्रोमबोआव, $2 आव बेनि बाहागो। फानग्राया जेरैबादिबो दामनिफ्राय "
     "बे TDS खमनानैल' मोनो।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "होनायफोर दाजाबब्ला $1 जायो, दाम $2 नङा: नायसं।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"सम्पत्तियाव TDS: $2 नि दामआव $1 ({_SDV} $3)। फानग्राया $4 मोनो।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "सम्पत्तियाव TDS: $2 नि दामआव $1। फानग्राया $3 मोनो।"),
]
