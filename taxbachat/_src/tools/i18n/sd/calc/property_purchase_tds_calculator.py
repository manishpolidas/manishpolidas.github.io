"""Sindhi page hi/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "اسٽامپ ڊيوٽي قيمت"   # stamp duty value

PAGE = dict(
    name="ملڪيت جي خريد تي TDS",
    title=f"ملڪيت جي خريد تي TDS ڪيلڪيوليٽر (خريد ڪندڙ لاءِ)، سنڌي ۾ | {C.SITE_NAME}",
    desc="رهاڪو کان گهر، فليٽ يا پلاٽ خريد ڪري رهيا آهيو؟ هر قسط تي 1% TDS، هر خريد ڪندڙ جو حصو، وڪڻندڙ کي ملندڙ رقم "
         "۽ Form 141 جي آخري تاريخ ڏسو.",
    blurb="رهاڪو کان ملڪيت خريد ڪري رهيا آهيو؟ هر قسط تي 1% TDS، هر خريد ڪندڙ جو حصو، وڪڻندڙ کي ملندڙ رقم ۽ Form 141 جون "
          "آخري تاريخون.",
    h1="ملڪيت جي خريد تي TDS ڪيلڪيوليٽر: خريد ڪندڙ لاءِ 1% TDS",
    lede=f"جيڪڏهن توهان ڪنهن رهاڪو کان گهر، فليٽ يا پلاٽ خريد ڪريو ٿا ۽ قيمت يا {_SDV} ₹50 لک يا ان کان وڌيڪ آهي، ته وڪڻندڙ کي "
         "پئسا ڏيڻ کان اڳ توهان ٻنهي مان جيڪو وڌيڪ هجي ان جو 1% ڪٽيو ٿا. قيمت، خريد ڪندڙ، وڪڻندڙ ۽ هر ادائگي وجهو، ۽ TDS، "
         "وڪڻندڙ کي ملندڙ رقم ۽ جمع ڪرائڻ جي آخري تاريخ ڏسو.",
    small=f"ٽيڪس سال {Y}، رهاڪو وڪڻندڙ کان گهر، فليٽ يا غير زرعي زمين جي خريد. دير سان ڪٽڻ يا جمع ڪرائڻ جو وياج ۽ في هتي "
          "نه ڳڻيا ويندا آهن. " + SHORT,
    secs=[("حساب ڪيئن ٿئي ٿو", [
        f"<b>قيمت ۽ {_SDV} جانچيو.</b> TDS تڏهن لڳي ٿو جڏهن قيمت يا {_SDV} ₹50 لک يا ان کان وڌيڪ هجي، ۽ اهو ٻنهي مان جيڪو وڌيڪ "
        "هجي ان جو 1% هوندو آهي، سڄي رقم تي، رڳو ₹50 لک کان مٿئين حصي تي نه. انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 393(1)، جدول "
        "(Table) item 3(i) (پراڻو سيڪشن 194IA) ۽ ان جو Note 3؛ Finance Act 2026 جو سيڪشن 84(a) هي Note 1 اپريل 2026 کان item "
        "3(i) تي لاڳو ڪري ٿو. ڳوٺاڻي علائقي جي زرعي زمين تي نه؛ وڪڻندڙ غير رهاڪو هجي تڏهن به نه.",
        f"<b>هر ادائگي تي شرح لڳايو.</b> هر قسط جو 1%، ٽوڪن ۽ ايڊوانس به. جتي {_SDV} وڌيڪ آهي، اتي هر ادائگي جو TDS ان "
        f"موجب وڌي ٿو: {_SDV} ۾ ان ادائگي جو حصو. جيڪڏهن ڪنهن وڪڻندڙ جو PAN نه هجي يا غير فعال (inoperative) هجي، ته ان وڪڻندڙ "
        "جي حصي تي 20% (سيڪشن 397).",
        "<b>ورهايو.</b> هر خريد ڪندڙ پنهنجي حصي تي TDS ڪٽي ٿو؛ هر وڪڻندڙ جي حصي تي PAN الڳ ڏٺو وڃي ٿو.",
        "<b>جمع ڪرايو.</b> ڪٽوتي واري مهيني جي ختم ٿيڻ کان 30 ڏينهن اندر، اي فائلنگ پورٽل تي Form 141 چالان سميت اسٽيٽمينٽ ذريعي. TAN "
        "جي ضرورت ناهي. وڪڻندڙ TDS سرٽيفڪيٽ TRACES پورٽل تان ڊائونلوڊ ڪري سگهي ٿو (Form 141 FAQs 11 ۽ 22)."]),
          ("مثال", [
        "₹75 لک، ₹25 لک جي ٽن قسطن ۾. قيمت ₹50 لک کان مٿي آهي، تنهنڪري هر قسط تي 1%: ₹25,000 ڪٽيو ۽ وڪڻندڙ کي "
        "₹24,75,000 ڏنا، ڪل ₹75,000 TDS. ٻه برابر خريد ڪندڙ هجن ته هر قسط مان هر هڪ ₹12,500 ڪٽي ٿو."]),
          ("خاص حالتون", [
        f"<b>قيمت ₹49 لک، {_SDV} ₹52 لک.</b> {_SDV} ₹50 لک يا ان کان وڌيڪ آهي، تنهنڪري TDS لڳي ٿو: ₹52 لک جو 1%، ₹52,000، "
        "ڀلي توهان وڪڻندڙ کي ₹49 لک مان ₹52,000 گهٽائي ڏيو ٿا.",
        f"<b>قيمت ₹60 لک، {_SDV} ₹55 لک.</b> قيمت وڌيڪ آهي، تنهنڪري TDS ₹60 لک جو 1%، ₹60,000.",
        "<b>هر خريد ڪندڙ جو حصو ₹50 لک کان گهٽ، پر ڪل ان کان وڌيڪ.</b> حد سڀني خريد ڪندڙن طرفان سڀني وڪڻندڙن کي ڏنل ڪل "
        "رقم تي ڏٺي وڃي ٿي (Note 1)، تنهنڪري هر خريد ڪندڙ پنهنجي حصي تي TDS ڪٽي ٿو.",
        "<b>غير رهاڪو (NRI) وڪڻندڙ.</b> الڳ ضابطو، سرمائي جي نفعي جي شرح تي: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ملڪيت TDS ڪيلڪيوليٽر</a> (انگريزي ۾) ڏسو.',
        "<b>ڳوٺاڻي علائقي جي زرعي زمين</b> تي هي TDS نٿو لڳي.",
        "دير سان ڪٽڻ يا جمع ڪرائڻ جو وياج ۽ ليٽ في هتي نه ڳڻيا ويندا آهن؛ پراڻيون شرحون 1% ۽ 1.5% مهيني هيون، موجوده ضابطا ڏسو."]),
          ("سوال", [
        "<b>ڇا TAN گهرجي؟</b> نه. فرد اي فائلنگ پورٽل تي Form 141 چالان سميت اسٽيٽمينٽ ڀرين ٿا.",
        "<b>TDS جو بار ڪنهن تي آهي؟</b> وڪڻندڙ تي. توهان ان کي قيمت مان TDS گهٽائي ڏيو ٿا، ۽ اهو پنهنجي ريٽرن ۾ TDS جي دعويٰ ڪري ٿو.",
        f"<b>TDS {_SDV} تي لڳي ٿو يا قيمت تي؟</b> جيڪو وڌيڪ هجي ان تي (سيڪشن 393(1) Table item 3(i) ۽ Note 3). {_SDV} وجهو، "
        "هي ڪيلڪيوليٽر وڌيڪ وارو انگ وٺي ٿو."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "هر ادائگي جو 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN کان سواءِ وڪڻندڙ تي 20%، باقي تي 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "ملڪيت",
    "Price you pay, in all": "ڪل قيمت جيڪا توهان ڏيو ٿا", "As in the agreement": "معاهدي موجب",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "رياست جي قيمت، رجسٽريشن جي ڪاغذن مان. جيڪڏهن قيمت کان وڌيڪ هجي ته TDS ان تي. خالي: قيمت جيترو",
    "What is it?": "اها ڇا آهي؟", "House, flat, shop or plot": "گهر، فليٽ، دڪان يا پلاٽ",
    "Agricultural land in a rural area": "ڳوٺاڻي علائقي ۾ زرعي زمين",
    "Is the seller a resident?": "ڇا وڪڻندڙ رهاڪو آهي؟", "Resident in India": "ڀارت جو رهاڪو", "Non-resident (NRI)": "غير رهاڪو (NRI)",
    "Sellers": "وڪڻندڙ", "Seller": "وڪڻندڙ", "Add a seller": "وڪڻندڙ شامل ڪريو",
    "Share of the price (%)": "قيمت ۾ حصو (%)", "Blank: shared equally": "خالي: برابر ورهايل",
    "Valid PAN": "صحيح PAN", "No PAN or inoperative": "PAN ناهي يا غير فعال آهي",
    "Buyers (you and co-buyers)": "خريد ڪندڙ (توهان ۽ گڏيل خريد ڪندڙ)", "Buyer": "خريد ڪندڙ", "Add a buyer": "خريد ڪندڙ شامل ڪريو",
    "Payments (instalments)": "ادائگيون (قسطون)", "Payment": "ادائگي", "Add a payment": "ادائگي شامل ڪريو",
    "Date": "تاريخ", "Amount": "رقم",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ٽوڪن، ايڊوانس ۽ هر قسط. خالي: سڄي قيمت هڪ ئي ڀيري ادا ڪئي وئي، تاريخ کان سواءِ.",
    f"Property TDS, tax year {Y}": f"ملڪيت تي TDS، ٽيڪس سال {Y}",
    "Enter the price to see the TDS.": "TDS ڏسڻ لاءِ قيمت وجهو.",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "توهان جي ڏنل قيمت وجهو.",
    "No TDS on agricultural land in a rural area": "ڳوٺاڻي علائقي جي زرعي زمين تي TDS ناهي",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "هي TDS گهرن، فليٽن، دڪانن ۽ ٻي زمين لاءِ آهي. جانچيو ته زمين ايڪٽ جي وصف موجب ڳوٺاڻي زرعي زمين آهي.",
    "An NRI seller is a different rule": "NRI وڪڻندڙ لاءِ ٻيو ضابطو آهي",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% نه، سرمائي جي نفعي جي شرح تي ڪٽيو. NRI ملڪيت TDS ڪيلڪيوليٽر ڏسو.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS ناهي: قيمت ۽ {_SDV} ٻئي ₹50 لک کان گهٽ آهن",
    "No TDS: the price is under ₹50 lakh": "TDS ناهي: قيمت ₹50 لک کان گهٽ آهي",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS تڏهن لڳي ٿو جڏهن قيمت يا {_SDV} ₹50 لک يا ان کان وڌيڪ هجي، ٻنهي مان جيڪو وڌيڪ هجي ان جو 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 393(1) Table item 3(i) ۽ ان جو Note 3 (پراڻو 194IA). معلومات، صلاح نه.",
    "Information, not advice.": "معلومات، صلاح نه.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "هر خريد ڪندڙ جو حصو ₹50 لک کان گهٽ آهي، پر سڄي قيمت نه. حد ان تي ڏٺي وڃي ٿي ته سڀ خريد ڪندڙ سڀني وڪڻندڙن کي گڏجي "
        "ڪيترو ڏين ٿا (Table item 3 جو Note 1)، تنهنڪري هر خريد ڪندڙ TDS ڪٽي ٿو.",
    # the payments table
    "Paid to seller": "وڪڻندڙ کي ادا ڪيل", "Form 141 due": "Form 141 جي آخري تاريخ", "Add the date": "تاريخ وجهو",
    "Total": "ڪل",
    # result rows and working
    "Price": "قيمت", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ان تي ڳڻيو ويو)",
    "TDS rate": "TDS جي شرح", "1% (20% for a seller with no PAN)": "1% (PAN کان سواءِ وڪڻندڙ لاءِ 20%)",
    "Total TDS": "ڪل TDS", "Net paid to seller": "وڪڻندڙ کي خالص ادائگي",
    "Test": "جانچ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"قيمت يا {_SDV} ₹50 لک يا ان کان وڌيڪ؛ TDS وڌيڪ واري تي، يعني {_SDV} تي",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"قيمت يا {_SDV} ₹50 لک يا ان کان وڌيڪ؛ TDS وڌيڪ واري تي، يعني قيمت تي",
    "Rate": "شرح", "1%, 20% where the seller gave no PAN (section 397)": "1%، 20% جتي وڪڻندڙ PAN نه ڏنو (سيڪشن 397)",
    "Section 393(1) item 3(i)": "سيڪشن 393(1) item 3(i)",
    "Each payment, each seller’s share": "هر ادائگي، هر وڪڻندڙ جو حصو",
    # what to do (hint)
    "What to do.": "ڇا ڪجي.",
    "Get each seller’s PAN before the first payment.": "پهرين ادائگي کان اڳ هر وڪڻندڙ جو PAN وٺو.",
    "Deduct from every payment, the token and advances too.": "هر ادائگي مان ڪٽيو، ٽوڪن ۽ ايڊوانس مان به.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "ڪٽوتي واري مهيني جي ختم ٿيڻ کان 30 ڏينهن اندر اي فائلنگ پورٽل تي Form 141 چالان سميت اسٽيٽمينٽ ذريعي TDS جمع ڪرايو. TAN جي ضرورت ناهي.",
    "Give the seller the certificate from the portal.": "وڪڻندڙ کي پورٽل تان مليل سرٽيفڪيٽ ڏيو.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>ڇا ڪجي.</b><ol><li>پهرين ادائگي کان اڳ هر وڪڻندڙ جو PAN وٺو.</li><li>هر ادائگي مان ڪٽيو، ٽوڪن ۽ ايڊوانس مان به.</li>"
        "<li>ڪٽوتي واري مهيني جي ختم ٿيڻ کان 30 ڏينهن اندر اي فائلنگ پورٽل تي Form 141 چالان سميت اسٽيٽمينٽ ذريعي TDS جمع ڪرايو. TAN جي "
        "ضرورت ناهي.</li><li>وڪڻندڙ کي پورٽل تان مليل سرٽيفڪيٽ ڏيو.</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "حصا جوڙڻ سان 100% نٿا ٿين: انهن کي 100% تائين ماپيو ويو آهي.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} تي ڳڻيل TDS هڪ ادائگي کان وڌيڪ آهي، تنهنڪري ان کي پوري ادائگي جيترو ڏيکاريو ويو آهي: پنهنجي وڌل {_SDV} جانچيو.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 جون آخري تاريخون ڏسڻ لاءِ هر ادائگي جي تاريخ وجهو.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "دير سان ڪٽڻ يا جمع ڪرائڻ جو وياج ۽ في هتي نه ڳڻيا ويندا آهن. معلومات، صلاح نه.",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% نه، سرمائي جي نفعي جي شرح تي ڪٽيو. <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ملڪيت TDS '
     'ڪيلڪيوليٽر</a> (انگريزي ۾) ڏسو.'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "خريد ڪندڙ $1 جو TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "خريد ڪندڙ $1 جو TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "وڪڻندڙ $1 کي ملي ٿو ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "ڪل TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 ادائگيون، ڪل $2: وڪڻندڙ کي $3 ملن ٿا. $4، {_SDV} موجب وڌائي."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 ادائگيون، ڪل $2: وڪڻندڙ کي $3 ملن ٿا. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}، $1، قيمت کان وڌيڪ آهي، تنهنڪري TDS {_SDV} جو 1% آهي: هر ادائگي تي، $2 ۾ ان جو حصو. وڪڻندڙ کي تڏهن به قيمت مان "
     "هي TDS گهٽائي ئي ملي ٿو."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ادائگيون جوڙڻ سان $1 ٿين ٿيون، قيمت $2 نه: جانچ ڪريو."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"ملڪيت تي TDS: $2 جي قيمت تي $1 ({_SDV} $3). وڪڻندڙ کي $4 ملن ٿا."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "ملڪيت تي TDS: $2 جي قيمت تي $1. وڪڻندڙ کي $3 ملن ٿا."),
]
