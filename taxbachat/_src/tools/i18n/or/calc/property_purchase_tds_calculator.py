"""Odia page or/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ"   # stamp duty value

PAGE = dict(
    name="ସମ୍ପତ୍ତି କିଣାରେ TDS",
    title=f"ସମ୍ପତ୍ତି କିଣାରେ TDS କାଲକୁଲେଟର (କିଣାଳି ପାଇଁ), ଓଡ଼ିଆରେ | {C.SITE_NAME}",
    desc="ବାସିନ୍ଦାଙ୍କଠାରୁ ଘର, ଫ୍ଲାଟ ବା ପ୍ଲଟ କିଣୁଛନ୍ତି? ପ୍ରତ୍ୟେକ କିସ୍ତିରେ 1% TDS, ପ୍ରତ୍ୟେକ କିଣାଳିଙ୍କ ଅଂଶ, ବିକ୍ରେତାଙ୍କୁ ମିଳୁଥିବା ରାଶି "
         "ଓ Form 141 ର ଶେଷ ତାରିଖ ଦେଖନ୍ତୁ।",
    blurb="ବାସିନ୍ଦାଙ୍କଠାରୁ ସମ୍ପତ୍ତି କିଣୁଛନ୍ତି? ପ୍ରତ୍ୟେକ କିସ୍ତିରେ 1% TDS, ପ୍ରତ୍ୟେକ କିଣାଳିଙ୍କ ଅଂଶ, ବିକ୍ରେତାଙ୍କୁ ମିଳୁଥିବା ରାଶି ଓ Form 141 ର "
          "ଶେଷ ତାରିଖ।",
    h1="ସମ୍ପତ୍ତି କିଣାରେ TDS କାଲକୁଲେଟର: କିଣାଳି ପାଇଁ 1% TDS",
    lede=f"ଯଦି ଆପଣ କୌଣସି ବାସିନ୍ଦାଙ୍କଠାରୁ ଘର, ଫ୍ଲାଟ ବା ପ୍ଲଟ କିଣନ୍ତି ଏବଂ ଦାମ ବା {_SDV} ₹50 ଲକ୍ଷ ବା ତା’ଠାରୁ ଅଧିକ, ତେବେ ବିକ୍ରେତାଙ୍କୁ "
         "ଟଙ୍କା ଦେବା ଆଗରୁ ଆପଣ ଦୁଇଟି ମଧ୍ୟରୁ ଯାହା ଅଧିକ ତାହାର 1% କାଟନ୍ତି। ଦାମ, କିଣାଳି, ବିକ୍ରେତା ଓ ପ୍ରତ୍ୟେକ ପୈଠ ଲେଖନ୍ତୁ, ଏବଂ TDS, "
         "ବିକ୍ରେତାଙ୍କୁ ମିଳୁଥିବା ରାଶି ଓ ଜମା କରିବାର ଶେଷ ତାରିଖ ଦେଖନ୍ତୁ।",
    small=f"ଟିକସ ବର୍ଷ {Y}, ବାସିନ୍ଦା ବିକ୍ରେତାଙ୍କଠାରୁ ଘର, ଫ୍ଲାଟ ବା ଅଣ-କୃଷି ଜମି କିଣା। ଡେରିରେ କାଟିବା ବା ଜମା କରିବାର ସୁଧ ଓ ଫି ଏଠାରେ "
          "ହିସାବ ହୁଏ ନାହିଁ। " + SHORT,
    secs=[("ହିସାବ କିପରି ହୁଏ", [
        f"<b>ଦାମ ଓ {_SDV} ଯାଞ୍ଚ କରନ୍ତୁ।</b> TDS ସେତେବେଳେ ଲାଗେ ଯେତେବେଳେ ଦାମ ବା {_SDV} ₹50 ଲକ୍ଷ ବା ତା’ଠାରୁ ଅଧିକ, ଏବଂ ଏହା ଦୁଇଟି ମଧ୍ୟରୁ ଯାହା ଅଧିକ "
        "ତାହାର 1%, ପୂରା ରାଶି ଉପରେ, କେବଳ ₹50 ଲକ୍ଷରୁ ଅଧିକ ଅଂଶ ଉପରେ ନୁହେଁ। ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 393(1), ସାରଣୀ "
        "(Table) item 3(i) (ପୁରୁଣା ଧାରା 194IA) ଓ ତାହାର Note 3; Finance Act, 2026 ର ଧାରା 84(a) ଏହି Note କୁ 1 ଏପ୍ରିଲ 2026 ରୁ item "
        "3(i) ରେ ଲାଗୁ କରେ। ଗ୍ରାମାଞ୍ଚଳର କୃଷି ଜମିରେ ନୁହେଁ; ବିକ୍ରେତା ଅଣବାସିନ୍ଦା ହେଲେ ବି ନୁହେଁ।",
        f"<b>ପ୍ରତ୍ୟେକ ପୈଠରେ ହାର ଲଗାନ୍ତୁ।</b> ପ୍ରତ୍ୟେକ କିସ୍ତିର 1%, ଟୋକେନ ଓ ଆଡଭାନ୍ସ ବି। ଯେଉଁଠି {_SDV} ଅଧିକ, ସେଠାରେ ପ୍ରତ୍ୟେକ ପୈଠର TDS ତାହା "
        f"ଅନୁସାରେ ବଢ଼େ: {_SDV} ରେ ସେହି ପୈଠର ଅଂଶ। କୌଣସି ବିକ୍ରେତାଙ୍କ PAN ନଥିଲେ ବା ନିଷ୍କ୍ରିୟ (inoperative) ଥିଲେ, ସେହି ବିକ୍ରେତାଙ୍କ "
        "ଅଂଶ ଉପରେ 20% (ଧାରା 397)।",
        "<b>ବାଣ୍ଟନ୍ତୁ।</b> ପ୍ରତ୍ୟେକ କିଣାଳି ନିଜ ଅଂଶ ଉପରେ TDS କାଟନ୍ତି; ପ୍ରତ୍ୟେକ ବିକ୍ରେତାଙ୍କ ଅଂଶ ଉପରେ PAN ଅଲଗା ଦେଖାଯାଏ।",
        "<b>ଜମା କରନ୍ତୁ।</b> କଟାଣ ମାସ ଶେଷ ହେବାର 30 ଦିନ ଭିତରେ, ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 ଚାଲାନ-ସହ-ଷ୍ଟେଟମେଣ୍ଟରେ। TAN "
        "ଦରକାର ନାହିଁ। ବିକ୍ରେତା TDS ପ୍ରମାଣପତ୍ର TRACES ପୋର୍ଟାଲରୁ ଡାଉନଲୋଡ୍ କରିପାରିବେ (Form 141 FAQs 11 ଓ 22)।"]),
          ("ଉଦାହରଣ", [
        "₹75 ଲକ୍ଷ, ₹25 ଲକ୍ଷର ତିନି କିସ୍ତିରେ। ଦାମ ₹50 ଲକ୍ଷରୁ ଅଧିକ, ତେଣୁ ପ୍ରତ୍ୟେକ କିସ୍ତିରେ 1%: ₹25,000 କାଟି ବିକ୍ରେତାଙ୍କୁ "
        "₹24,75,000 ଦିଆଗଲା, ମୋଟ ₹75,000 TDS। ଦୁଇ ଜଣ ସମାନ କିଣାଳି ଥିଲେ ପ୍ରତ୍ୟେକ କିସ୍ତିରୁ ପ୍ରତ୍ୟେକ ₹12,500 କାଟନ୍ତି।"]),
          ("ବିଶେଷ ସ୍ଥିତି", [
        f"<b>ଦାମ ₹49 ଲକ୍ଷ, {_SDV} ₹52 ଲକ୍ଷ।</b> {_SDV} ₹50 ଲକ୍ଷ ବା ତା’ଠାରୁ ଅଧିକ, ତେଣୁ TDS ଲାଗେ: ₹52 ଲକ୍ଷର 1%, ₹52,000, "
        "ଯଦିଓ ଆପଣ ବିକ୍ରେତାଙ୍କୁ ₹49 ଲକ୍ଷରୁ ₹52,000 କମାଇ ଦିଅନ୍ତି।",
        f"<b>ଦାମ ₹60 ଲକ୍ଷ, {_SDV} ₹55 ଲକ୍ଷ।</b> ଦାମ ଅଧିକ, ତେଣୁ TDS ₹60 ଲକ୍ଷର 1%, ₹60,000।",
        "<b>ପ୍ରତ୍ୟେକ କିଣାଳିଙ୍କ ଅଂଶ ₹50 ଲକ୍ଷରୁ କମ୍, କିନ୍ତୁ ମୋଟ ତା’ଠାରୁ ଅଧିକ।</b> ସୀମା ସମସ୍ତ କିଣାଳିଙ୍କ ତରଫରୁ ସମସ୍ତ ବିକ୍ରେତାଙ୍କୁ ଦିଆଯାଇଥିବା ମୋଟ "
        "ରାଶି ଉପରେ ଦେଖାଯାଏ (Note 1), ତେଣୁ ପ୍ରତ୍ୟେକ କିଣାଳି ନିଜ ଅଂଶ ଉପରେ TDS କାଟନ୍ତି।",
        "<b>ଅଣବାସିନ୍ଦା (NRI) ବିକ୍ରେତା।</b> ଅଲଗା ନିୟମ, ପୁଞ୍ଜିଗତ ଲାଭ ହାରରେ: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ସମ୍ପତ୍ତି TDS କାଲକୁଲେଟର</a> (ଇଂରାଜୀରେ) ଦେଖନ୍ତୁ।',
        "<b>ଗ୍ରାମାଞ୍ଚଳର କୃଷି ଜମି</b> ଉପରେ ଏହି TDS ଲାଗେ ନାହିଁ।",
        "ଡେରିରେ କାଟିବା ବା ଜମା କରିବାର ସୁଧ ଓ ଲେଟ୍ ଫି ଏଠାରେ ହିସାବ ହୁଏ ନାହିଁ; ପୁରୁଣା ହାର ମାସକୁ 1% ଓ 1.5% ଥିଲା, ବର୍ତ୍ତମାନର ନିୟମ ଦେଖନ୍ତୁ।"]),
          ("ପ୍ରଶ୍ନ", [
        "<b>TAN ଦରକାର କି?</b> ନା। ବ୍ୟକ୍ତିମାନେ ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 ଚାଲାନ-ସହ-ଷ୍ଟେଟମେଣ୍ଟ ଭରନ୍ତି।",
        "<b>TDS ର ଭାର କାହା ଉପରେ?</b> ବିକ୍ରେତାଙ୍କ ଉପରେ। ଆପଣ ତାଙ୍କୁ ଦାମରୁ TDS କମାଇ ଦିଅନ୍ତି, ଏବଂ ସେ ନିଜ ରିଟର୍ନରେ TDS ଦାବି କରନ୍ତି।",
        f"<b>TDS {_SDV} ଉପରେ ଲାଗେ ନା ଦାମ ଉପରେ?</b> ଯାହା ଅଧିକ ତାହା ଉପରେ (ଧାରା 393(1) Table item 3(i) ଓ Note 3)। {_SDV} ଲେଖନ୍ତୁ, "
        "ଏହି କାଲକୁଲେଟର ଅଧିକ ଅଙ୍କଟି ନିଏ।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ପ୍ରତ୍ୟେକ ପୈଠର 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN ନଥିବା ବିକ୍ରେତାଙ୍କ ଉପରେ 20%, ବାକି ଉପରେ 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "ସମ୍ପତ୍ତି",
    "Price you pay, in all": "ଆପଣ ମୋଟ କେତେ ଦାମ ଦିଅନ୍ତି", "As in the agreement": "ଯେମିତି ଚୁକ୍ତି (agreement) ରେ ଲେଖାଅଛି",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "ରାଜ୍ୟ ସ୍ଥିର କରିଥିବା ମୂଲ୍ୟ, ରେଜିଷ୍ଟ୍ରି କାଗଜରୁ। ଏହା ଦାମଠାରୁ ଅଧିକ ହେଲେ TDS ଏହା ଉପରେ ହିଁ ଲାଗେ। ଖାଲି ଛାଡ଼ିଲେ ଦାମ ସହ ସମାନ",
    "What is it?": "ଏହା କ’ଣ?", "House, flat, shop or plot": "ଘର, ଫ୍ଲାଟ, ଦୋକାନ ବା ପ୍ଲଟ",
    "Agricultural land in a rural area": "ଗ୍ରାମାଞ୍ଚଳର କୃଷି ଜମି",
    "Is the seller a resident?": "ବିକ୍ରେତା ବାସିନ୍ଦା କି?", "Resident in India": "ଭାରତର ବାସିନ୍ଦା", "Non-resident (NRI)": "ଅଣବାସିନ୍ଦା (NRI)",
    "Sellers": "ବିକ୍ରେତା", "Seller": "ବିକ୍ରେତା", "Add a seller": "ଜଣେ ବିକ୍ରେତା ଯୋଡ଼ନ୍ତୁ",
    "Share of the price (%)": "ଦାମରେ ଅଂଶ (%)", "Blank: shared equally": "ଖାଲି ଛାଡ଼ିଲେ ସମାନ ଭାବେ ବଣ୍ଟାଯାଏ",
    "Valid PAN": "ବୈଧ PAN", "No PAN or inoperative": "PAN ନାହିଁ, ବା ନିଷ୍କ୍ରିୟ",
    "Buyers (you and co-buyers)": "କିଣାଳି (ଆପଣ ଓ ସାଥୀ କିଣାଳି)", "Buyer": "କିଣାଳି", "Add a buyer": "ଜଣେ କିଣାଳି ଯୋଡ଼ନ୍ତୁ",
    "Payments (instalments)": "ପୈଠ (କିସ୍ତି)", "Payment": "ପୈଠ", "Add a payment": "ଗୋଟିଏ ପୈଠ ଯୋଡ଼ନ୍ତୁ",
    "Date": "ତାରିଖ", "Amount": "ରାଶି",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ଟୋକେନ, ଆଡଭାନ୍ସ ଓ ପ୍ରତ୍ୟେକ କିସ୍ତି। ଖାଲି ଛାଡ଼ିଲେ ପୂରା ଦାମ ଥରକେ ଦିଆଯାଇଛି ବୋଲି ଧରାଯାଏ, ତାରିଖ ବିନା।",
    f"Property TDS, tax year {Y}": f"ସମ୍ପତ୍ତିରେ TDS, ଟିକସ ବର୍ଷ {Y}",
    "Enter the price to see the TDS.": "TDS ଦେଖିବା ପାଇଁ ଦାମ ଲେଖନ୍ତୁ।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "ଆପଣ ଦେଉଥିବା ଦାମ ଲେଖନ୍ତୁ।",
    "No TDS on agricultural land in a rural area": "ଗ୍ରାମାଞ୍ଚଳର କୃଷି ଜମିରେ TDS ନାହିଁ",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "ଏହି TDS ଘର, ଫ୍ଲାଟ, ଦୋକାନ ଓ ଅନ୍ୟ ଜମି ପାଇଁ। ଯାଞ୍ଚ କରନ୍ତୁ ଯେ ଜମି ଅଧିନିୟମର ସଂଜ୍ଞା ଅନୁସାରେ ଗ୍ରାମୀଣ କୃଷି ଜମି କି।",
    "An NRI seller is a different rule": "NRI ବିକ୍ରେତାଙ୍କ ପାଇଁ ଅଲଗା ନିୟମ ଅଛି",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% ନୁହେଁ, ପୁଞ୍ଜିଗତ ଲାଭ ହାରରେ କାଟନ୍ତୁ। NRI ସମ୍ପତ୍ତି TDS କାଲକୁଲେଟର (ଇଂରାଜୀରେ) ଦେଖନ୍ତୁ।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ନାହିଁ: ଦାମ ଓ {_SDV} ଦୁଇଟି ₹50 ଲକ୍ଷରୁ କମ୍",
    "No TDS: the price is under ₹50 lakh": "TDS ନାହିଁ: ଦାମ ₹50 ଲକ୍ଷରୁ କମ୍",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS ସେତେବେଳେ ଲାଗେ ଯେତେବେଳେ ଦାମ ବା {_SDV} ₹50 ଲକ୍ଷ ବା ତା’ଠାରୁ ଅଧିକ, ଦୁଇଟି ମଧ୍ୟରୁ ଯାହା ଅଧିକ ତାହାର 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 393(1) Table item 3(i) ଓ ତାହାର Note 3 (ପୁରୁଣା 194IA)। ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ।",
    "Information, not advice.": "ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ପ୍ରତ୍ୟେକ କିଣାଳିଙ୍କ ଅଂଶ ₹50 ଲକ୍ଷରୁ କମ୍, କିନ୍ତୁ ପୂରା ଦାମ ନୁହେଁ। ସୀମା ଏହା ଉପରେ ଦେଖାଯାଏ ଯେ ସମସ୍ତ କିଣାଳି ସମସ୍ତ ବିକ୍ରେତାଙ୍କୁ ମିଶାଇ "
        "କେତେ ଦିଅନ୍ତି (Table item 3 ର Note 1), ତେଣୁ ପ୍ରତ୍ୟେକ କିଣାଳି TDS କାଟନ୍ତି।",
    # the payments table
    "Paid to seller": "ବିକ୍ରେତାଙ୍କୁ ଦିଆଗଲା", "Form 141 due": "Form 141 ର ଶେଷ ତାରିଖ", "Add the date": "ତାରିଖ ଲେଖନ୍ତୁ",
    "Total": "ମୋଟ",
    # result rows and working
    "Price": "ଦାମ", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ଏହା ଉପରେ ହିଁ ହିସାବ ହେଲା)",
    "TDS rate": "TDS ହାର", "1% (20% for a seller with no PAN)": "1% (PAN ନଥିବା ବିକ୍ରେତାଙ୍କ ପାଇଁ 20%)",
    "Total TDS": "ମୋଟ TDS", "Net paid to seller": "ବିକ୍ରେତାଙ୍କୁ ମୋଟ ଦିଆଗଲା",
    "Test": "ଯାଞ୍ଚ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"ଦାମ ବା {_SDV} ₹50 ଲକ୍ଷ ବା ତା’ଠାରୁ ଅଧିକ; TDS ଅଧିକଟି ଉପରେ, ଅର୍ଥାତ୍ {_SDV} ଉପରେ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"ଦାମ ବା {_SDV} ₹50 ଲକ୍ଷ ବା ତା’ଠାରୁ ଅଧିକ; TDS ଅଧିକଟି ଉପରେ, ଅର୍ଥାତ୍ ଦାମ ଉପରେ",
    "Rate": "ହାର", "1%, 20% where the seller gave no PAN (section 397)": "1%, ଯେଉଁଠି ବିକ୍ରେତା PAN ଦେଇନାହାନ୍ତି ସେଠାରେ 20% (ଧାରା 397)",
    "Section 393(1) item 3(i)": "ଧାରା 393(1) item 3(i)",
    "Each payment, each seller’s share": "ପ୍ରତ୍ୟେକ ପୈଠ, ପ୍ରତ୍ୟେକ ବିକ୍ରେତାଙ୍କ ଅଂଶ",
    # what to do (hint)
    "What to do.": "କ’ଣ କରିବେ।",
    "Get each seller’s PAN before the first payment.": "ପ୍ରଥମ ପୈଠ ଆଗରୁ ପ୍ରତ୍ୟେକ ବିକ୍ରେତାଙ୍କ PAN ନିଅନ୍ତୁ।",
    "Deduct from every payment, the token and advances too.": "ପ୍ରତ୍ୟେକ ପୈଠରୁ କାଟନ୍ତୁ, ଟୋକେନ ଓ ଆଡଭାନ୍ସରୁ ବି।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "କଟାଣ ମାସ ଶେଷ ହେବାର 30 ଦିନ ଭିତରେ ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 ଚାଲାନ-ସହ-ଷ୍ଟେଟମେଣ୍ଟରେ TDS ଜମା କରନ୍ତୁ। TAN ଦରକାର ନାହିଁ।",
    "Give the seller the certificate from the portal.": "ବିକ୍ରେତାଙ୍କୁ ପୋର୍ଟାଲରୁ ମିଳିଥିବା ପ୍ରମାଣପତ୍ର ଦିଅନ୍ତୁ।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>କ’ଣ କରିବେ।</b><ol><li>ପ୍ରଥମ ପୈଠ ଆଗରୁ ପ୍ରତ୍ୟେକ ବିକ୍ରେତାଙ୍କ PAN ନିଅନ୍ତୁ।</li><li>ପ୍ରତ୍ୟେକ ପୈଠରୁ କାଟନ୍ତୁ, ଟୋକେନ ଓ ଆଡଭାନ୍ସରୁ ବି।</li>"
        "<li>କଟାଣ ମାସ ଶେଷ ହେବାର 30 ଦିନ ଭିତରେ ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 ଚାଲାନ-ସହ-ଷ୍ଟେଟମେଣ୍ଟରେ TDS ଜମା କରନ୍ତୁ। TAN "
        "ଦରକାର ନାହିଁ।</li><li>ବିକ୍ରେତାଙ୍କୁ ପୋର୍ଟାଲରୁ ମିଳିଥିବା ପ୍ରମାଣପତ୍ର ଦିଅନ୍ତୁ।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "ଅଂଶଗୁଡ଼ିକ ଯୋଡ଼ିଲେ 100% ହୁଏ ନାହିଁ: ସେଗୁଡ଼ିକୁ 100% ଅନୁପାତରେ ବଦଳାଯାଇଛି।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} ଉପରେ ହିସାବ ହୋଇଥିବା TDS ଗୋଟିଏ ପୈଠଠାରୁ ଅଧିକ, ତେଣୁ ତାହାକୁ ପୂରା ପୈଠ ସହ ସମାନ ଦେଖାଯାଇଛି: ଆପଣ ଲେଖିଥିବା {_SDV} ଯାଞ୍ଚ କରନ୍ତୁ।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 ର ଶେଷ ତାରିଖ ଦେଖିବା ପାଇଁ ପ୍ରତ୍ୟେକ ପୈଠର ତାରିଖ ଲେଖନ୍ତୁ।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "ଡେରିରେ କାଟିବା ବା ଜମା କରିବାର ସୁଧ ଓ ଫି ଏଠାରେ ହିସାବ ହୁଏ ନାହିଁ। ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% ନୁହେଁ, ପୁଞ୍ଜିଗତ ଲାଭ ହାରରେ କାଟନ୍ତୁ। <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ସମ୍ପତ୍ତି TDS '
     'କାଲକୁଲେଟର</a> (ଇଂରାଜୀରେ) ଦେଖନ୍ତୁ।'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "କିଣାଳି $1 ର TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "କିଣାଳି $1 ର TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "ବିକ୍ରେତା $1 ପାଆନ୍ତି ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "ମୋଟ TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 ପୈଠ, ମୋଟ $2: ବିକ୍ରେତା $3 ପାଆନ୍ତି। $4, {_SDV} ଅନୁସାରେ ବଢ଼ାଇ।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 ପୈଠ, ମୋଟ $2: ବିକ୍ରେତା $3 ପାଆନ୍ତି। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, ଦାମଠାରୁ ଅଧିକ, ତେଣୁ TDS {_SDV} ର 1%: ପ୍ରତ୍ୟେକ ପୈଠରେ, $2 ରେ ତାହାର ଅଂଶ। ବିକ୍ରେତା ତଥାପି ଦାମରୁ "
     "ଏହି TDS କମାଇ ହିଁ ପାଆନ୍ତି।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ପୈଠଗୁଡ଼ିକ ଯୋଡ଼ିଲେ $1 ହୁଏ, ଦାମ $2 ନୁହେଁ: ଯାଞ୍ଚ କରନ୍ତୁ।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"ସମ୍ପତ୍ତିରେ TDS: $2 ଦାମରେ $1 ({_SDV} $3)। ବିକ୍ରେତା $4 ପାଆନ୍ତି।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "ସମ୍ପତ୍ତିରେ TDS: $2 ଦାମରେ $1। ବିକ୍ରେତା $3 ପାଆନ୍ତି।"),
]
