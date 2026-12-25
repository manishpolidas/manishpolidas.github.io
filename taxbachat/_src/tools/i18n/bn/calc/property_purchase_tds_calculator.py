"""Bengali page bn/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "স্ট্যাম্প ডিউটি মূল্য"   # stamp duty value

PAGE = dict(
    name="সম্পত্তি কেনায় TDS",
    title=f"সম্পত্তি কেনায় TDS ক্যালকুলেটর (ক্রেতার জন্য), বাংলায় | {C.SITE_NAME}",
    desc="বাসিন্দার থেকে বাড়ি, ফ্ল্যাট বা প্লট কিনছেন? প্রতিটি কিস্তিতে 1% TDS, প্রত্যেক ক্রেতার ভাগ, বিক্রেতার হাতে আসা টাকা "
         "আর Form 141-এর শেষ তারিখ দেখুন।",
    blurb="বাসিন্দার থেকে সম্পত্তি কিনছেন? প্রতিটি কিস্তিতে 1% TDS, প্রত্যেক ক্রেতার ভাগ, বিক্রেতার হাতে আসা টাকা আর Form 141-এর "
          "শেষ তারিখ।",
    h1="সম্পত্তি কেনায় TDS ক্যালকুলেটর: ক্রেতার জন্য 1% TDS",
    lede=f"আপনি যদি কোনো বাসিন্দার থেকে বাড়ি, ফ্ল্যাট বা প্লট কেনেন আর দাম বা {_SDV} ₹50 লাখ বা তার বেশি হয়, তবে বিক্রেতাকে "
         "টাকা দেওয়ার আগে আপনি দুটোর মধ্যে যেটা বেশি তার 1% কাটেন। দাম, ক্রেতা, বিক্রেতা আর প্রতিটি পেমেন্ট লিখুন, আর TDS, "
         "বিক্রেতার হাতে আসা টাকা আর জমার শেষ তারিখ দেখুন।",
    small=f"কর বছর {Y}, বাসিন্দা বিক্রেতার থেকে বাড়ি, ফ্ল্যাট বা অকৃষি জমি কেনা। দেরিতে কাটা বা জমার সুদ আর ফি এখানে "
          "হিসাব করা হয় না। " + SHORT,
    secs=[("হিসাব কীভাবে হয়", [
        f"<b>দাম আর {_SDV} যাচাই করুন।</b> TDS তখন লাগে যখন দাম বা {_SDV} ₹50 লাখ বা তার বেশি হয়, আর এটা দুটোর মধ্যে যেটা বেশি "
        "তার 1%, পুরো অঙ্কে, শুধু ₹50 লাখের ওপরের অংশে নয়। আয়কর আইন, 2025-এর ধারা 393(1), সারণি "
        "(Table) item 3(i) (পুরনো ধারা 194IA) আর তার Note 3; Finance Act, 2026-এর ধারা 84(a) এই Note-কে 1 এপ্রিল 2026 থেকে item "
        "3(i)-এ প্রযোজ্য করে। গ্রামাঞ্চলের কৃষিজমিতে নয়; বিক্রেতা অনাবাসী হলেও নয়।",
        f"<b>প্রতিটি পেমেন্টে হার লাগান।</b> প্রতিটি কিস্তির 1%, টোকেন আর অ্যাডভান্সেও। যেখানে {_SDV} বেশি, সেখানে প্রতিটি পেমেন্টের TDS সেই "
        f"অনুপাতে বাড়ে: {_SDV} হিসেবে সেই পেমেন্টের ভাগ। কোনো বিক্রেতার PAN না থাকলে বা নিষ্ক্রিয় (inoperative) হলে, সেই বিক্রেতার "
        "ভাগে 20% (ধারা 397)।",
        "<b>ভাগ করুন।</b> প্রত্যেক ক্রেতা নিজের ভাগে TDS কাটেন; প্রত্যেক বিক্রেতার ভাগে PAN আলাদা করে দেখা হয়।",
        "<b>জমা দিন।</b> কাটার মাস শেষ হওয়ার 30 দিনের মধ্যে, ই-ফাইলিং পোর্টালে Form 141 চালান-কাম-স্টেটমেন্ট দিয়ে। TAN "
        "লাগে না। বিক্রেতা TDS সার্টিফিকেট TRACES পোর্টাল থেকে ডাউনলোড করতে পারেন (Form 141 FAQs 11 আর 22)।"]),
          ("উদাহরণ", [
        "₹75 লাখ, ₹25 লাখের তিন কিস্তিতে। দাম ₹50 লাখের বেশি, তাই প্রতিটি কিস্তিতে 1%: ₹25,000 কেটে বিক্রেতাকে "
        "₹24,75,000 দেওয়া, মোট ₹75,000 TDS। দুজন সমান ভাগের ক্রেতা হলে প্রতিটি কিস্তি থেকে প্রত্যেকে ₹12,500 কাটেন।"]),
          ("বিশেষ ক্ষেত্র", [
        f"<b>দাম ₹49 লাখ, {_SDV} ₹52 লাখ।</b> {_SDV} ₹50 লাখ বা তার বেশি, তাই TDS লাগে: ₹52 লাখের 1%, ₹52,000, "
        "যদিও আপনি বিক্রেতাকে ₹49 লাখ থেকে ₹52,000 কেটে দেন।",
        f"<b>দাম ₹60 লাখ, {_SDV} ₹55 লাখ।</b> দাম বেশি, তাই TDS ₹60 লাখের 1%, ₹60,000।",
        "<b>প্রত্যেক ক্রেতার ভাগ ₹50 লাখের কম, কিন্তু মোট তার বেশি।</b> সীমা দেখা হয় সব ক্রেতা মিলে সব বিক্রেতাকে মোট যা দেন "
        "তার ওপর (Note 1), তাই প্রত্যেক ক্রেতা নিজের ভাগে TDS কাটেন।",
        "<b>অনাবাসী (NRI) বিক্রেতা।</b> আলাদা নিয়ম, মূলধনী লাভের হারে: "
        "<a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI সম্পত্তি TDS ক্যালকুলেটর</a> (ইংরেজিতে) দেখুন।",
        "<b>গ্রামাঞ্চলের কৃষিজমিতে</b> এই TDS লাগে না।",
        "দেরিতে কাটা বা জমার সুদ আর লেট ফি এখানে হিসাব করা হয় না; পুরনো হার ছিল মাসে 1% আর 1.5%, এখনকার নিয়ম দেখুন।"]),
          ("প্রশ্ন", [
        "<b>TAN কি লাগে?</b> না। ব্যক্তিরা ই-ফাইলিং পোর্টালে Form 141 চালান-কাম-স্টেটমেন্ট জমা দেন।",
        "<b>TDS-এর ভার কার ওপর?</b> বিক্রেতার। আপনি তাঁকে দাম থেকে TDS কেটে দেন, আর তিনি নিজের রিটার্নে TDS দাবি করেন।",
        f"<b>TDS {_SDV} অনুযায়ী লাগে, না দাম অনুযায়ী?</b> যেটা বেশি সেই অনুযায়ী (ধারা 393(1) Table item 3(i) আর Note 3)। {_SDV} লিখুন, "
        "এই ক্যালকুলেটর বেশি অঙ্কটা নেয়।"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "প্রতিটি পেমেন্টের 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN ছাড়া বিক্রেতার ভাগে 20%, বাকিতে 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "সম্পত্তি",
    "Price you pay, in all": "আপনি মোট কত দাম দেন", "As in the agreement": "যেমন চুক্তিতে (agreement) লেখা আছে",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "রাজ্যের ঠিক করা মূল্য, রেজিস্ট্রির কাগজ থেকে। এটা দামের চেয়ে বেশি হলে TDS এর ওপরই লাগে। খালি রাখলে দামের সমান",
    "What is it?": "এটা কী?", "House, flat, shop or plot": "বাড়ি, ফ্ল্যাট, দোকান বা প্লট",
    "Agricultural land in a rural area": "গ্রামাঞ্চলের কৃষিজমি",
    "Is the seller a resident?": "বিক্রেতা কি বাসিন্দা?", "Resident in India": "ভারতের বাসিন্দা", "Non-resident (NRI)": "অনাবাসী (NRI)",
    "Sellers": "বিক্রেতা", "Seller": "বিক্রেতা", "Add a seller": "একজন বিক্রেতা যোগ করুন",
    "Share of the price (%)": "দামে ভাগ (%)", "Blank: shared equally": "খালি রাখলে সমান ভাগ হয়",
    "Valid PAN": "বৈধ PAN", "No PAN or inoperative": "PAN নেই, বা নিষ্ক্রিয়",
    "Buyers (you and co-buyers)": "ক্রেতা (আপনি আর সহ-ক্রেতা)", "Buyer": "ক্রেতা", "Add a buyer": "একজন ক্রেতা যোগ করুন",
    "Payments (instalments)": "পেমেন্ট (কিস্তি)", "Payment": "পেমেন্ট", "Add a payment": "একটা পেমেন্ট যোগ করুন",
    "Date": "তারিখ", "Amount": "অঙ্ক",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "টোকেন, অ্যাডভান্স আর প্রতিটি কিস্তি। খালি রাখলে পুরো দাম একবারে দেওয়া ধরা হয়, তারিখ ছাড়া।",
    f"Property TDS, tax year {Y}": f"সম্পত্তিতে TDS, কর বছর {Y}",
    "Enter the price to see the TDS.": "TDS দেখতে দাম লিখুন।",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "আপনি যে দাম দেন, তা লিখুন।",
    "No TDS on agricultural land in a rural area": "গ্রামাঞ্চলের কৃষিজমিতে TDS নেই",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "এই TDS বাড়ি, ফ্ল্যাট, দোকান আর অন্য জমির জন্য। যাচাই করে নিন জমিটা আইনের সংজ্ঞা অনুযায়ী গ্রামাঞ্চলের কৃষিজমি কি না।",
    "An NRI seller is a different rule": "NRI বিক্রেতার জন্য আলাদা নিয়ম",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% নয়, মূলধনী লাভের হারে কাটুন। NRI সম্পত্তি TDS ক্যালকুলেটর (ইংরেজিতে) দেখুন।",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS নেই: দাম আর {_SDV} দুটোই ₹50 লাখের কম",
    "No TDS: the price is under ₹50 lakh": "TDS নেই: দাম ₹50 লাখের কম",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS তখন লাগে যখন দাম বা {_SDV} ₹50 লাখ বা তার বেশি হয়, দুটোর মধ্যে যেটা বেশি তার 1%।",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "আয়কর আইন, 2025-এর ধারা 393(1) Table item 3(i) আর তার Note 3 (পুরনো 194IA)। তথ্য, পরামর্শ নয়।",
    "Information, not advice.": "তথ্য, পরামর্শ নয়।",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "প্রত্যেক ক্রেতার ভাগ ₹50 লাখের কম, কিন্তু পুরো দাম নয়। সীমা দেখা হয় সব ক্রেতা সব বিক্রেতাকে মিলিয়ে "
        "কত দেন তার ওপর (Table item 3-এর Note 1), তাই প্রত্যেক ক্রেতা TDS কাটেন।",
    # the payments table
    "Paid to seller": "বিক্রেতাকে দেওয়া", "Form 141 due": "Form 141-এর শেষ তারিখ", "Add the date": "তারিখ লিখুন",
    "Total": "মোট",
    # result rows and working
    "Price": "দাম", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS এর ওপরই হিসাব করা)",
    "TDS rate": "TDS-এর হার", "1% (20% for a seller with no PAN)": "1% (PAN ছাড়া বিক্রেতার জন্য 20%)",
    "Total TDS": "মোট TDS", "Net paid to seller": "বিক্রেতাকে মোট দেওয়া",
    "Test": "যাচাই",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"দাম বা {_SDV} ₹50 লাখ বা তার বেশি; TDS বেশিটার ওপর, মানে {_SDV} অনুযায়ী",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"দাম বা {_SDV} ₹50 লাখ বা তার বেশি; TDS বেশিটার ওপর, মানে দামের ওপর",
    "Rate": "হার", "1%, 20% where the seller gave no PAN (section 397)": "1%, যেখানে বিক্রেতা PAN দেননি সেখানে 20% (ধারা 397)",
    "Section 393(1) item 3(i)": "ধারা 393(1) item 3(i)",
    "Each payment, each seller’s share": "প্রতিটি পেমেন্ট, প্রত্যেক বিক্রেতার ভাগ",
    # what to do (hint)
    "What to do.": "কী করবেন।",
    "Get each seller’s PAN before the first payment.": "প্রথম পেমেন্টের আগে প্রত্যেক বিক্রেতার PAN নিয়ে নিন।",
    "Deduct from every payment, the token and advances too.": "প্রতিটি পেমেন্ট থেকে কাটুন, টোকেন আর অ্যাডভান্স থেকেও।",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "কাটার মাস শেষ হওয়ার 30 দিনের মধ্যে ই-ফাইলিং পোর্টালে Form 141 চালান-কাম-স্টেটমেন্ট দিয়ে TDS জমা দিন। TAN লাগে না।",
    "Give the seller the certificate from the portal.": "বিক্রেতাকে পোর্টাল থেকে পাওয়া সার্টিফিকেট দিন।",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>কী করবেন।</b><ol><li>প্রথম পেমেন্টের আগে প্রত্যেক বিক্রেতার PAN নিয়ে নিন।</li><li>প্রতিটি পেমেন্ট থেকে কাটুন, টোকেন আর অ্যাডভান্স থেকেও।</li>"
        "<li>কাটার মাস শেষ হওয়ার 30 দিনের মধ্যে ই-ফাইলিং পোর্টালে Form 141 চালান-কাম-স্টেটমেন্ট দিয়ে TDS জমা দিন। TAN "
        "লাগে না।</li><li>বিক্রেতাকে পোর্টাল থেকে পাওয়া সার্টিফিকেট দিন।</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "ভাগগুলি যোগ করে 100% হয় না: সেগুলিকে 100%-এর অনুপাতে বদলানো হয়েছে।",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} ধরে হিসাব করা TDS একটা পেমেন্টের চেয়ে বেশি, তাই সেটা পুরো পেমেন্টের সমান দেখানো হয়েছে: আপনার লেখা {_SDV} যাচাই করে নিন।",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141-এর শেষ তারিখ দেখতে প্রতিটি পেমেন্টের তারিখ লিখুন।",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "দেরিতে কাটা বা জমার সুদ আর ফি এখানে হিসাব করা হয় না। তথ্য, পরামর্শ নয়।",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% নয়, মূলধনী লাভের হারে কাটুন। <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI সম্পত্তি TDS "
     "ক্যালকুলেটর</a> (ইংরেজিতে) দেখুন।"),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ক্রেতা $1-এর TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ক্রেতা $1-এর TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "বিক্রেতা $1 পান ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "মোট TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1টি পেমেন্ট, মোট $2: বিক্রেতা পান $3। $4, {_SDV} অনুযায়ী বাড়িয়ে।"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1টি পেমেন্ট, মোট $2: বিক্রেতা পান $3। $4।"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, দামের চেয়ে বেশি, তাই TDS {_SDV} ধরে তার 1%: প্রতিটি পেমেন্টে, $2-এ তার ভাগ। বিক্রেতা তবুও দাম থেকে "
     "এই TDS কেটেই পান।"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "পেমেন্টগুলি যোগ করে $1 হয়, দাম $2 নয়: যাচাই করুন।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"সম্পত্তিতে TDS: $2 দামে $1 ({_SDV} $3)। বিক্রেতা পান $4।"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "সম্পত্তিতে TDS: $2 দামে $1। বিক্রেতা পান $3।"),
]
