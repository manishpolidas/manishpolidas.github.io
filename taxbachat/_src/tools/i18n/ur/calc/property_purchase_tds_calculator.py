"""Urdu page hi/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "اسٹامپ ڈیوٹی ویلیو"   # stamp duty value

PAGE = dict(
    name="جائیداد کی خریداری پر TDS",
    title=f"جائیداد کی خریداری پر TDS کیلکولیٹر (خریدار کے لیے)، اردو میں | {C.SITE_NAME}",
    desc="مقیم شخص سے مکان، فلیٹ یا پلاٹ خرید رہے ہیں؟ ہر قسط پر 1% TDS، ہر خریدار کا حصہ، بیچنے والے کو ملنے والی رقم "
         "اور Form 141 کی آخری تاریخ دیکھیں۔",
    blurb="مقیم شخص سے جائیداد خرید رہے ہیں؟ ہر قسط پر 1% TDS، ہر خریدار کا حصہ، بیچنے والے کو ملنے والی رقم اور Form 141 کی "
          "آخری تاریخیں۔",
    h1="جائیداد کی خریداری پر TDS کیلکولیٹر: خریدار کے لیے 1% TDS",
    lede=f"اگر آپ کسی مقیم شخص سے مکان، فلیٹ یا پلاٹ خریدتے ہیں اور قیمت یا {_SDV} ₹50 لاکھ یا اس سے زیادہ ہے، تو بیچنے والے کو "
         "پیسہ دینے سے پہلے آپ دونوں میں سے جو زیادہ ہو اس کا 1% کاٹتے ہیں۔ قیمت، خریدار، بیچنے والے اور ہر ادائیگی درج کریں، اور TDS، "
         "بیچنے والے کو ملنے والی رقم اور جمع کرنے کی آخری تاریخ دیکھیں۔",
    small=f"ٹیکس سال {Y}، مقیم بیچنے والے سے مکان، فلیٹ یا غیر زرعی زمین کی خریداری۔ دیر سے کاٹنے یا جمع کرنے کا سود اور فیس یہاں "
          "نہیں نکالے جاتے۔ " + SHORT,
    secs=[("حساب کیسے لگتا ہے", [
        f"<b>قیمت اور {_SDV} جانچیں۔</b> TDS تب لگتا ہے جب قیمت یا {_SDV} ₹50 لاکھ یا اس سے زیادہ ہو، اور یہ دونوں میں سے جو زیادہ "
        "ہو اس کا 1% ہوتا ہے، پوری رقم پر، صرف ₹50 لاکھ سے اوپر کے حصے پر نہیں۔ انکم ٹیکس ایکٹ، 2025 کی دفعہ 393(1)، جدول "
        "(Table) item 3(i) (پرانی دفعہ 194IA) اور اس کا Note 3؛ Finance Act، 2026 کی دفعہ 84(a) اس Note کو 1 اپریل 2026 سے item "
        "3(i) پر لاگو کرتی ہے۔ دیہی علاقے کی زرعی زمین پر نہیں؛ بیچنے والا غیر مقیم ہو تب بھی نہیں۔",
        f"<b>ہر ادائیگی پر شرح لگائیں۔</b> ہر قسط کا 1%، ٹوکن اور ایڈوانس بھی۔ جہاں {_SDV} زیادہ ہے، وہاں ہر ادائیگی کا TDS اس کے "
        f"حساب سے بڑھتا ہے: {_SDV} میں اس ادائیگی کا حصہ۔ کسی بیچنے والے کا PAN نہ ہو یا غیر فعال (inoperative) ہو، تو اس بیچنے والے "
        "کے حصے پر 20% (دفعہ 397)۔",
        "<b>بانٹیں۔</b> ہر خریدار اپنے حصے پر TDS کاٹتا ہے؛ ہر بیچنے والے کے حصے پر PAN الگ سے دیکھا جاتا ہے۔",
        "<b>جمع کریں۔</b> کٹوتی کے مہینے کے ختم ہونے سے 30 دن کے اندر، ای فائلنگ پورٹل پر Form 141 چالان کم اسٹیٹمنٹ سے۔ TAN "
        "کی ضرورت نہیں۔ بیچنے والا TDS سرٹیفکیٹ TRACES پورٹل سے ڈاؤن لوڈ کر سکتا ہے (Form 141 FAQs 11 اور 22)۔"]),
          ("مثال", [
        "₹75 لاکھ، ₹25 لاکھ کی تین قسطوں میں۔ قیمت ₹50 لاکھ سے اوپر ہے، اس لیے ہر قسط پر 1%: ₹25,000 کاٹے اور بیچنے والے کو "
        "₹24,75,000 دیے، کل ₹75,000 TDS۔ دو برابر کے خریدار ہوں تو ہر قسط سے ہر ایک ₹12,500 کاٹتا ہے۔"]),
          ("خاص صورتیں", [
        f"<b>قیمت ₹49 لاکھ، {_SDV} ₹52 لاکھ۔</b> {_SDV} ₹50 لاکھ یا اس سے زیادہ ہے، اس لیے TDS لگتا ہے: ₹52 لاکھ کا 1%، ₹52,000، "
        "چاہے آپ بیچنے والے کو ₹49 لاکھ میں سے ₹52,000 گھٹا کر دیتے ہیں۔",
        f"<b>قیمت ₹60 لاکھ، {_SDV} ₹55 لاکھ۔</b> قیمت زیادہ ہے، اس لیے TDS ₹60 لاکھ کا 1%، ₹60,000۔",
        "<b>ہر خریدار کا حصہ ₹50 لاکھ سے کم، لیکن کل اس سے زیادہ۔</b> حد تمام خریداروں کی طرف سے تمام بیچنے والوں کو دی گئی کل "
        "رقم پر دیکھی جاتی ہے (Note 1)، اس لیے ہر خریدار اپنے حصے پر TDS کاٹتا ہے۔",
        "<b>غیر مقیم (NRI) بیچنے والا۔</b> الگ قاعدہ، کیپیٹل گین کی شرح پر: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI جائیداد TDS کیلکولیٹر</a> (انگریزی میں) دیکھیں۔',
        "<b>دیہی علاقے کی زرعی زمین</b> پر یہ TDS نہیں لگتا۔",
        "دیر سے کاٹنے یا جمع کرنے کا سود اور لیٹ فیس یہاں نہیں نکالے جاتے؛ پرانی شرحیں 1% اور 1.5% ماہانہ تھیں، موجودہ قواعد دیکھیں۔"]),
          ("سوالات", [
        "<b>کیا TAN چاہیے؟</b> نہیں۔ افراد ای فائلنگ پورٹل پر Form 141 چالان کم اسٹیٹمنٹ بھرتے ہیں۔",
        "<b>TDS کا بوجھ کس پر ہے؟</b> بیچنے والے پر۔ آپ اسے قیمت میں سے TDS گھٹا کر دیتے ہیں، اور وہ اپنے ریٹرن میں TDS کا کلیم کرتا ہے۔",
        f"<b>TDS {_SDV} پر لگتا ہے یا قیمت پر؟</b> جو زیادہ ہو اس پر (دفعہ 393(1) Table item 3(i) اور Note 3)۔ {_SDV} درج کریں، "
        "یہ کیلکولیٹر زیادہ والا عدد لیتا ہے۔"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ہر ادائیگی کا 1%",
    "20% on a seller with no PAN, 1% on the rest": "بغیر PAN والے بیچنے والے پر 20%، باقی پر 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "جائیداد",
    "Price you pay, in all": "آپ کل کتنی قیمت دیتے ہیں", "As in the agreement": "جیسا معاہدے (agreement) میں لکھا ہے",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "ریاست کی طے کی ہوئی ویلیو، رجسٹری کے کاغذات سے۔ یہ قیمت سے زیادہ ہو تو TDS اسی پر لگتا ہے۔ خالی چھوڑیں تو قیمت کے برابر",
    "What is it?": "یہ کیا ہے؟", "House, flat, shop or plot": "مکان، فلیٹ، دکان یا پلاٹ",
    "Agricultural land in a rural area": "دیہی علاقے کی زرعی زمین",
    "Is the seller a resident?": "کیا بیچنے والا مقیم ہے؟", "Resident in India": "بھارت کا مقیم", "Non-resident (NRI)": "غیر مقیم (NRI)",
    "Sellers": "بیچنے والے", "Seller": "بیچنے والا", "Add a seller": "ایک بیچنے والا شامل کریں",
    "Share of the price (%)": "قیمت میں حصہ (%)", "Blank: shared equally": "خالی چھوڑیں تو برابر بانٹا جاتا ہے",
    "Valid PAN": "درست PAN", "No PAN or inoperative": "PAN نہیں، یا غیر فعال",
    "Buyers (you and co-buyers)": "خریدار (آپ اور ساتھ کے خریدار)", "Buyer": "خریدار", "Add a buyer": "ایک خریدار شامل کریں",
    "Payments (instalments)": "ادائیگیاں (قسطیں)", "Payment": "ادائیگی", "Add a payment": "ایک ادائیگی شامل کریں",
    "Date": "تاریخ", "Amount": "رقم",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ٹوکن، ایڈوانس اور ہر قسط۔ خالی چھوڑیں تو پوری قیمت ایک بار میں دی گئی مانی جاتی ہے، بغیر تاریخ کے۔",
    f"Property TDS, tax year {Y}": f"جائیداد پر TDS، ٹیکس سال {Y}",
    "Enter the price to see the TDS.": "TDS دیکھنے کے لیے قیمت درج کریں۔",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "آپ جو قیمت دیتے ہیں، وہ درج کریں۔",
    "No TDS on agricultural land in a rural area": "دیہی علاقے کی زرعی زمین پر TDS نہیں",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "یہ TDS مکان، فلیٹ، دکان اور دیگر زمین کے لیے ہے۔ جانچ لیں کہ زمین ایکٹ کی تعریف کے مطابق دیہی زرعی زمین ہے۔",
    "An NRI seller is a different rule": "NRI بیچنے والے کے لیے الگ قاعدہ ہے",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% نہیں، کیپیٹل گین کی شرح پر کاٹیں۔ NRI جائیداد TDS کیلکولیٹر (انگریزی میں) دیکھیں۔",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS نہیں: قیمت اور {_SDV} دونوں ₹50 لاکھ سے کم ہیں",
    "No TDS: the price is under ₹50 lakh": "TDS نہیں: قیمت ₹50 لاکھ سے کم ہے",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS تب لگتا ہے جب قیمت یا {_SDV} ₹50 لاکھ یا اس سے زیادہ ہو، دونوں میں سے جو زیادہ ہو اس کا 1%۔",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "انکم ٹیکس ایکٹ، 2025 کی دفعہ 393(1) Table item 3(i) اور اس کا Note 3 (پرانی 194IA)۔ معلومات، مشورہ نہیں۔",
    "Information, not advice.": "معلومات، مشورہ نہیں۔",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ہر خریدار کا حصہ ₹50 لاکھ سے کم ہے، لیکن پوری قیمت نہیں۔ حد اس پر دیکھی جاتی ہے کہ تمام خریدار تمام بیچنے والوں کو ملا کر "
        "کتنا دیتے ہیں (Table item 3 کا Note 1)، اس لیے ہر خریدار TDS کاٹتا ہے۔",
    # the payments table
    "Paid to seller": "بیچنے والے کو دیا", "Form 141 due": "Form 141 کی آخری تاریخ", "Add the date": "تاریخ درج کریں",
    "Total": "کل",
    # result rows and working
    "Price": "قیمت", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS اسی پر نکالا گیا)",
    "TDS rate": "TDS کی شرح", "1% (20% for a seller with no PAN)": "1% (بغیر PAN والے بیچنے والے کے لیے 20%)",
    "Total TDS": "کل TDS", "Net paid to seller": "بیچنے والے کو کل دیا گیا",
    "Test": "جانچ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"قیمت یا {_SDV} ₹50 لاکھ یا اس سے زیادہ؛ TDS زیادہ والے پر، یعنی {_SDV} پر",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"قیمت یا {_SDV} ₹50 لاکھ یا اس سے زیادہ؛ TDS زیادہ والے پر، یعنی قیمت پر",
    "Rate": "شرح", "1%, 20% where the seller gave no PAN (section 397)": "1%، جہاں بیچنے والے نے PAN نہیں دیا وہاں 20% (دفعہ 397)",
    "Section 393(1) item 3(i)": "دفعہ 393(1) item 3(i)",
    "Each payment, each seller’s share": "ہر ادائیگی، ہر بیچنے والے کا حصہ",
    # what to do (hint)
    "What to do.": "کیا کریں۔",
    "Get each seller’s PAN before the first payment.": "پہلی ادائیگی سے پہلے ہر بیچنے والے کا PAN لے لیں۔",
    "Deduct from every payment, the token and advances too.": "ہر ادائیگی سے کاٹیں، ٹوکن اور ایڈوانس سے بھی۔",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "کٹوتی کے مہینے کے ختم ہونے سے 30 دن کے اندر ای فائلنگ پورٹل پر Form 141 چالان کم اسٹیٹمنٹ سے TDS جمع کریں۔ TAN کی ضرورت نہیں۔",
    "Give the seller the certificate from the portal.": "بیچنے والے کو پورٹل سے ملا سرٹیفکیٹ دیں۔",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>کیا کریں۔</b><ol><li>پہلی ادائیگی سے پہلے ہر بیچنے والے کا PAN لے لیں۔</li><li>ہر ادائیگی سے کاٹیں، ٹوکن اور ایڈوانس سے بھی۔</li>"
        "<li>کٹوتی کے مہینے کے ختم ہونے سے 30 دن کے اندر ای فائلنگ پورٹل پر Form 141 چالان کم اسٹیٹمنٹ سے TDS جمع کریں۔ TAN کی "
        "ضرورت نہیں۔</li><li>بیچنے والے کو پورٹل سے ملا سرٹیفکیٹ دیں۔</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "حصے جوڑ کر 100% نہیں بنتے: انہیں 100% کے تناسب میں بدلا گیا ہے۔",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} پر نکالا گیا TDS ایک ادائیگی سے زیادہ ہے، اس لیے اسے پوری ادائیگی کے برابر دکھایا گیا ہے: آپ کی درج کی ہوئی {_SDV} جانچ لیں۔",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 کی آخری تاریخیں دیکھنے کے لیے ہر ادائیگی کی تاریخ درج کریں۔",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "دیر سے کاٹنے یا جمع کرنے کا سود اور فیس یہاں نہیں نکالے جاتے۔ معلومات، مشورہ نہیں۔",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% نہیں، کیپیٹل گین کی شرح پر کاٹیں۔ <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI جائیداد TDS '
     'کیلکولیٹر</a> (انگریزی میں) دیکھیں۔'),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "خریدار $1 کا TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "خریدار $1 کا TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "بیچنے والے $1 کو ملتا ہے ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "کل TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 ادائیگیاں، کل $2: بیچنے والے کو $3 ملتے ہیں۔ $4، {_SDV} کے حساب سے بڑھا کر۔"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 ادائیگیاں، کل $2: بیچنے والے کو $3 ملتے ہیں۔ $4۔"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}، $1، قیمت سے زیادہ ہے، اس لیے TDS {_SDV} کا 1% ہے: ہر ادائیگی پر، $2 میں اس کا حصہ۔ بیچنے والے کو پھر بھی قیمت میں سے "
     "یہ TDS گھٹا کر ہی ملتا ہے۔"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "ادائیگیاں جوڑ کر $1 بنتی ہیں، قیمت $2 نہیں: جانچ لیں۔"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"جائیداد پر TDS: $2 کی قیمت پر $1 ({_SDV} $3)۔ بیچنے والے کو $4 ملتے ہیں۔"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "جائیداد پر TDS: $2 کی قیمت پر $1۔ بیچنے والے کو $3 ملتے ہیں۔"),
]
