"""Assamese page as/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "ষ্টাম্প মাচুল মূল্য"   # stamp duty value

PAGE = dict(
    name="সম্পত্তি ক্ৰয়ত TDS",
    title=f"সম্পত্তি ক্ৰয়ত TDS কেলকুলেটৰ (ক্ৰেতাৰ বাবে), অসমীয়াত | {C.SITE_NAME}",
    desc="নিবাসীৰ পৰা ঘৰ, ফ্লেট বা মাটি কিনিছে? প্ৰতিটো কিস্তিত 1% TDS, প্ৰতিজন ক্ৰেতাৰ অংশ, বিক্ৰেতাই পোৱা ধন আৰু Form 141 ৰ শেষ তাৰিখ চাওক।",
    blurb="নিবাসীৰ পৰা সম্পত্তি কিনিছে? প্ৰতিটো কিস্তিত 1% TDS, প্ৰতিজন ক্ৰেতাৰ অংশ, বিক্ৰেতাই পোৱা ধন আৰু Form 141 ৰ শেষ তাৰিখ।",
    h1="সম্পত্তি ক্ৰয়ত TDS কেলকুলেটৰ: ক্ৰেতাৰ বাবে 1% TDS",
    lede=f"যদি আপুনি কোনো নিবাসীৰ পৰা ঘৰ, ফ্লেট বা মাটি কিনে আৰু দাম বা {_SDV} ₹50 লাখ বা তাতকৈ বেছি হয়, তেন্তে বিক্ৰেতাক ধন দিয়াৰ আগতে আপুনি দুয়োটাৰ ভিতৰত যিটো বেছি তাৰ 1% কাটে। দাম, ক্ৰেতা, বিক্ৰেতা আৰু প্ৰতিটো পৰিশোধ দিয়ক, আৰু TDS, বিক্ৰেতাই পোৱা ধন আৰু জমা দিয়াৰ শেষ তাৰিখ চাওক।",
    small=f"কৰ বৰ্ষ {Y}, নিবাসী বিক্ৰেতাৰ পৰা ঘৰ, ফ্লেট বা অকৃষি মাটিৰ ক্ৰয়। পলমকৈ কটা বা জমা দিয়াৰ সুত আৰু মাচুল ইয়াত উলিওৱা নহয়। " + SHORT,
    secs=[("হিচাপ কেনেকৈ কৰা হয়", [
        f"<b>দাম আৰু {_SDV} পৰীক্ষা কৰক।</b> দাম বা {_SDV} ₹50 লাখ বা তাতকৈ বেছি হ’লে TDS লাগে, আৰু ই দুয়োটাৰ ভিতৰত যিটো বেছি তাৰ 1%, সম্পূৰ্ণ ধনত, কেৱল ₹50 লাখৰ ওপৰৰ অংশত নহয়। আয়কৰ আইন, 2025 ৰ ধাৰা 393(1), তালিকা (Table) item 3(i) (পুৰণি ধাৰা 194IA) আৰু তাৰ Note 3; Finance Act, 2026 ৰ ধাৰা 84(a) এ এই Note 1 এপ্ৰিল 2026 ৰ পৰা item 3(i) ত প্ৰযোজ্য কৰে। গাঁওলীয়া অঞ্চলৰ কৃষিভূমিত নহয়; বিক্ৰেতা অনিবাসী হ’লেও নহয়।",
        f"<b>প্ৰতিটো পৰিশোধত হাৰ লগাওক।</b> প্ৰতিটো কিস্তিৰ 1%, টোকেন আৰু অগ্ৰিমো। য’ত {_SDV} বেছি, তাত প্ৰতিটো পৰিশোধৰ TDS সেই অনুপাতে বাঢ়ে: {_SDV} ত সেই পৰিশোধৰ অংশ। কোনো বিক্ৰেতাৰ PAN নাথাকিলে বা নিষ্ক্ৰিয় (inoperative) হ’লে সেই বিক্ৰেতাৰ অংশত 20% (ধাৰা 397)।",
        "<b>ভাগ কৰক।</b> প্ৰতিজন ক্ৰেতাই নিজৰ অংশত TDS কাটে; প্ৰতিজন বিক্ৰেতাৰ অংশত PAN সুকীয়াকৈ চোৱা হয়।",
        "<b>জমা দিয়ক।</b> কৰ্তনৰ মাহ শেষ হোৱাৰ 30 দিনৰ ভিতৰত, ই-ফাইলিং প’ৰ্টেলত Form 141 চালান-তথা-বিবৃতিৰে। TAN নালাগে। বিক্ৰেতাই TRACES প’ৰ্টেলৰ পৰা TDS প্ৰমাণপত্ৰ ডাউনলোড কৰিব পাৰে (Form 141 FAQs 11 আৰু 22)।"]),
          ("উদাহৰণ", [
        "₹75 লাখ, ₹25 লাখৰ তিনিটা কিস্তিত। দাম ₹50 লাখৰ ওপৰত, সেয়েহে প্ৰতিটো কিস্তিত 1%: ₹25,000 কাটক আৰু বিক্ৰেতাক ₹24,75,000 দিয়ক, মুঠ ₹75,000 TDS। দুজন সমান অংশৰ ক্ৰেতা হ’লে প্ৰতিটো কিস্তিৰ পৰা প্ৰত্যেকে ₹12,500 কাটে।"]),
          ("বিশেষ পৰিস্থিতি", [
        f"<b>দাম ₹49 লাখ, {_SDV} ₹52 লাখ।</b> {_SDV} ₹50 লাখ বা তাতকৈ বেছি, সেয়েহে TDS লাগে: ₹52 লাখৰ 1%, ₹52,000, যদিও আপুনি বিক্ৰেতাক ₹49 লাখৰ পৰা ₹52,000 কাটি দিয়ে।",
        f"<b>দাম ₹60 লাখ, {_SDV} ₹55 লাখ।</b> দাম বেছি, সেয়েহে TDS ₹60 লাখৰ 1%, ₹60,000।",
        "<b>প্ৰতিজন ক্ৰেতাৰ অংশ ₹50 লাখতকৈ কম, কিন্তু মুঠ তাতকৈ বেছি।</b> সীমা সকলো ক্ৰেতাই সকলো বিক্ৰেতাক দিয়া মুঠ ধনৰ ওপৰত চোৱা হয় (Note 1), সেয়েহে প্ৰতিজন ক্ৰেতাই নিজৰ অংশত TDS কাটে।",
        "<b>অনিবাসী (NRI) বিক্ৰেতা।</b> বেলেগ নিয়ম, মূলধনী লাভৰ হাৰত: <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI সম্পত্তি TDS কেলকুলেটৰ</a> (ইংৰাজীত) চাওক।",
        "<b>গাঁওলীয়া অঞ্চলৰ কৃষিভূমিত</b> এই TDS নালাগে।",
        "পলমকৈ কটা বা জমা দিয়াৰ সুত আৰু লেট মাচুল ইয়াত উলিওৱা নহয়; পুৰণি হাৰ মাহত 1% আৰু 1.5% আছিল, বৰ্তমানৰ নিয়ম চাওক।"]),
          ("প্ৰশ্ন", [
        "<b>TAN লাগিবনে?</b> নালাগে। ব্যক্তিয়ে ই-ফাইলিং প’ৰ্টেলত Form 141 চালান-তথা-বিবৃতি দাখিল কৰে।",
        "<b>TDS ৰ বোজা কাৰ ওপৰত?</b> বিক্ৰেতাৰ ওপৰত। আপুনি তেওঁক দামৰ পৰা TDS কাটি দিয়ে, আৰু তেওঁ নিজৰ ৰিটাৰ্ণত TDS দাবী কৰে।",
        f"<b>TDS {_SDV} ত লাগে নে দামত?</b> যিটো বেছি তাত (ধাৰা 393(1) Table item 3(i) আৰু Note 3)। {_SDV} দিয়ক, এই কেলকুলেটৰে বেছিটো লয়।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "প্ৰতিটো পৰিশোধৰ 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN নথকা বিক্ৰেতাৰ ক্ষেত্ৰত 20%, বাকীবোৰত 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "সম্পত্তি",
    "Price you pay, in all": "আপুনি মুঠ কিমান দাম দিয়ে", "As in the agreement": "চুক্তি (agreement) ত লিখাৰ দৰে",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "ৰাজ্যই নিৰ্ধাৰণ কৰা মূল্য, পঞ্জীয়নৰ কাগজৰ পৰা। ই দামতকৈ বেছি হ’লে TDS ইয়াৰ ওপৰত লাগে। খালী থাকিলে দামৰ সমান",
    "What is it?": "এইটো কি?", "House, flat, shop or plot": "ঘৰ, ফ্লেট, দোকান বা মাটি",
    "Agricultural land in a rural area": "গাঁওলীয়া অঞ্চলৰ কৃষিভূমি",
    "Is the seller a resident?": "বিক্ৰেতা নিবাসী নেকি?", "Resident in India": "ভাৰতৰ নিবাসী", "Non-resident (NRI)": "অনিবাসী (NRI)",
    "Sellers": "বিক্ৰেতা", "Seller": "বিক্ৰেতা", "Add a seller": "এজন বিক্ৰেতা যোগ কৰক",
    "Share of the price (%)": "দামত অংশ (%)", "Blank: shared equally": "খালী থাকিলে সমানে ভাগ কৰা হয়",
    "Valid PAN": "বৈধ PAN", "No PAN or inoperative": "PAN নাই, বা নিষ্ক্ৰিয়",
    "Buyers (you and co-buyers)": "ক্ৰেতা (আপুনি আৰু সহ-ক্ৰেতা)", "Buyer": "ক্ৰেতা", "Add a buyer": "এজন ক্ৰেতা যোগ কৰক",
    "Payments (instalments)": "পৰিশোধ (কিস্তি)", "Payment": "পৰিশোধ", "Add a payment": "এটা পৰিশোধ যোগ কৰক",
    "Date": "তাৰিখ", "Amount": "ধনৰ পৰিমাণ",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "টোকেন, অগ্ৰিম আৰু প্ৰতিটো কিস্তি। খালী থাকিলে সম্পূৰ্ণ দাম এবাৰতে দিয়া বুলি ধৰা হয়, তাৰিখ অবিহনে।",
    f"Property TDS, tax year {Y}": f"সম্পত্তিত TDS, কৰ বৰ্ষ {Y}",
    "Enter the price to see the TDS.": "TDS চাবলৈ দাম দিয়ক।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "আপুনি দিয়া দাম দিয়ক।",
    "No TDS on agricultural land in a rural area": "গাঁওলীয়া অঞ্চলৰ কৃষিভূমিত TDS নাই",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "এই TDS ঘৰ, ফ্লেট, দোকান আৰু অন্য মাটিৰ বাবে। মাটি আইনৰ সংজ্ঞা অনুসৰি গাঁওলীয়া কৃষিভূমি হয় নে নহয় পৰীক্ষা কৰক।",
    "An NRI seller is a different rule": "NRI বিক্ৰেতাৰ বাবে বেলেগ নিয়ম",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% নহয়, মূলধনী লাভৰ হাৰত কাটক। NRI সম্পত্তি TDS কেলকুলেটৰ (ইংৰাজীত) চাওক।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS নাই: দাম আৰু {_SDV} দুয়োটা ₹50 লাখতকৈ কম",
    "No TDS: the price is under ₹50 lakh": "TDS নাই: দাম ₹50 লাখতকৈ কম",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"দাম বা {_SDV} ₹50 লাখ বা তাতকৈ বেছি হ’লে TDS লাগে, দুয়োটাৰ ভিতৰত যিটো বেছি তাৰ 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "আয়কৰ আইন, 2025 ৰ ধাৰা 393(1) Table item 3(i) আৰু তাৰ Note 3 (পুৰণি 194IA)। এয়া তথ্য, পৰামৰ্শ নহয়।",
    "Information, not advice.": "এয়া তথ্য, পৰামৰ্শ নহয়।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "প্ৰতিজন ক্ৰেতাৰ অংশ ₹50 লাখতকৈ কম, কিন্তু সম্পূৰ্ণ দাম নহয়। সীমা সকলো ক্ৰেতাই সকলো বিক্ৰেতাক মিলাই কিমান দিয়ে তাৰ ওপৰত চোৱা হয় (Table item 3 ৰ Note 1), সেয়েহে প্ৰতিজন ক্ৰেতাই TDS কাটে।",
    # the payments table
    "Paid to seller": "বিক্ৰেতাক দিয়া", "Form 141 due": "Form 141 ৰ শেষ তাৰিখ", "Add the date": "তাৰিখ দিয়ক",
    "Total": "মুঠ",
    # result rows and working
    "Price": "দাম", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS ইয়াৰ ওপৰতে উলিওৱা)",
    "TDS rate": "TDS ৰ হাৰ", "1% (20% for a seller with no PAN)": "1% (PAN নথকা বিক্ৰেতাৰ বাবে 20%)",
    "Total TDS": "মুঠ TDS", "Net paid to seller": "বিক্ৰেতাক মুঠ দিয়া",
    "Test": "পৰীক্ষা",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"দাম বা {_SDV} ₹50 লাখ বা তাতকৈ বেছি; TDS বেছিটোত, অৰ্থাৎ {_SDV} ত",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"দাম বা {_SDV} ₹50 লাখ বা তাতকৈ বেছি; TDS বেছিটোত, অৰ্থাৎ দামত",
    "Rate": "হাৰ", "1%, 20% where the seller gave no PAN (section 397)": "1%, য’ত বিক্ৰেতাই PAN দিয়া নাই তাত 20% (ধাৰা 397)",
    "Section 393(1) item 3(i)": "ধাৰা 393(1) item 3(i)",
    "Each payment, each seller’s share": "প্ৰতিটো পৰিশোধ, প্ৰতিজন বিক্ৰেতাৰ অংশ",
    # what to do (hint)
    "What to do.": "কি কৰিব।",
    "Get each seller’s PAN before the first payment.": "প্ৰথম পৰিশোধৰ আগতে প্ৰতিজন বিক্ৰেতাৰ PAN লৈ লওক।",
    "Deduct from every payment, the token and advances too.": "প্ৰতিটো পৰিশোধৰ পৰা কাটক, টোকেন আৰু অগ্ৰিমৰ পৰাও।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "কৰ্তনৰ মাহ শেষ হোৱাৰ 30 দিনৰ ভিতৰত ই-ফাইলিং প’ৰ্টেলত Form 141 চালান-তথা-বিবৃতিৰে TDS জমা দিয়ক। TAN নালাগে।",
    "Give the seller the certificate from the portal.": "বিক্ৰেতাক প’ৰ্টেলৰ পৰা পোৱা প্ৰমাণপত্ৰ দিয়ক।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>কি কৰিব।</b><ol><li>প্ৰথম পৰিশোধৰ আগতে প্ৰতিজন বিক্ৰেতাৰ PAN লৈ লওক।</li><li>প্ৰতিটো পৰিশোধৰ পৰা কাটক, টোকেন আৰু অগ্ৰিমৰ পৰাও।</li><li>কৰ্তনৰ মাহ শেষ হোৱাৰ 30 দিনৰ ভিতৰত ই-ফাইলিং প’ৰ্টেলত Form 141 চালান-তথা-বিবৃতিৰে TDS জমা দিয়ক। TAN নালাগে।</li><li>বিক্ৰেতাক প’ৰ্টেলৰ পৰা পোৱা প্ৰমাণপত্ৰ দিয়ক।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "অংশবোৰ যোগ কৰিলে 100% নহয়: সেইবোৰ 100% ৰ অনুপাতলৈ সলনি কৰা হৈছে।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} ত উলিওৱা TDS এটা পৰিশোধতকৈ বেছি, সেয়েহে ইয়াক সম্পূৰ্ণ পৰিশোধৰ সমান দেখুওৱা হৈছে: আপুনি দিয়া {_SDV} পৰীক্ষা কৰক।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 ৰ শেষ তাৰিখ চাবলৈ প্ৰতিটো পৰিশোধৰ তাৰিখ দিয়ক।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "পলমকৈ কটা বা জমা দিয়াৰ সুত আৰু মাচুল ইয়াত উলিওৱা নহয়। এয়া তথ্য, পৰামৰ্শ নহয়।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% নহয়, মূলধনী লাভৰ হাৰত কাটক। <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI সম্পত্তি TDS কেলকুলেটৰ</a> (ইংৰাজীত) চাওক।"),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ক্ৰেতা $1 ৰ TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ক্ৰেতা $1 ৰ TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "বিক্ৰেতা $1 এ পায় ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "মুঠ TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 টা পৰিশোধ, মুঠ $2: বিক্ৰেতাই $3 পায়। $4, {_SDV} অনুসৰি বঢ়াই।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 টা পৰিশোধ, মুঠ $2: বিক্ৰেতাই $3 পায়। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, দামতকৈ বেছি, সেয়েহে TDS {_SDV} ৰ 1%: প্ৰতিটো পৰিশোধত, $2 ত তাৰ অংশ। বিক্ৰেতাই তথাপি দামৰ পৰা এই TDS কাটিহে পায়।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "পৰিশোধবোৰ যোগ কৰিলে $1 হয়, দাম $2 নহয়: পৰীক্ষা কৰক।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"সম্পত্তিত TDS: $2 দামত $1 ({_SDV} $3)। বিক্ৰেতাই $4 পায়।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "সম্পত্তিত TDS: $2 দামত $1। বিক্ৰেতাই $3 পায়।"),
]
