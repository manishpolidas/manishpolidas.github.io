"""Kashmiri page ks/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "سٹامپ ڈیوٹی قیمت"   # stamp duty value

PAGE = dict(
    name="جایداد ہیٚنہٕ پؠٹھ TDS",
    title=f"جایداد ہیٚنہٕ پؠٹھ TDS کیلکولیٹر (ہیٚنہٕ وٲلِس خٲطرٕ)، کٲشرِس منٛز | {C.SITE_NAME}",
    desc="رہائشی سٕنٛدِ نِشہِ گرٕ، فلیٹ یا پلاٹ ہیوان چھِو؟ پرٛتھ قسطہِ پؠٹھ 1% TDS، پرٛتھ ہیٚنہٕ وٲلِس ہُنٛد حصہٕ، کِننہٕ وٲلِس مِلنہٕ وٲلۍ رقم تہٕ Form 141 ہٕنٛز آخری تٲریخ ؤچھِو۔",
    blurb="رہائشی سٕنٛدِ نِشہِ جایداد ہیوان چھِو؟ پرٛتھ قسطہِ پؠٹھ 1% TDS، پرٛتھ ہیٚنہٕ وٲلِس ہُنٛد حصہٕ، کِننہٕ وٲلِس مِلنہٕ وٲلۍ رقم تہٕ Form 141 ہٕنٛز آخری تٲریخہٕ۔",
    h1="جایداد ہیٚنہٕ پؠٹھ TDS کیلکولیٹر: ہیٚنہٕ وٲلِس خٲطرٕ 1% TDS",
    lede=f"اگر توٚہۍ کُنہِ رہائشی سٕنٛدِ نِشہِ گرٕ، فلیٹ یا پلاٹ ہیٚیِو تہٕ قیمت یا {_SDV} ₹50 لَچھ یا امہِ کھوتہٕ زیادٕ آسہِ، تیٚلہِ کٹِو توٚہۍ کِننہٕ وٲلِس پونٛسہٕ دِنہٕ برونٛہہ دۄشوٕنی منٛزٕ یُس زیادٕ آسہِ تمیُک 1%۔ قیمت، ہیٚنہٕ وٲلۍ، کِننہٕ وٲلۍ تہٕ پرٛتھ اداییگی درج کٔرِو، تہٕ TDS، کِننہٕ وٲلِس مِلنہٕ وٲلۍ رقم تہٕ جمع کرنٕچ آخری تٲریخ ؤچھِو۔",
    small=f"ٹیکس ؤری {Y}، رہائشی کِننہٕ وٲلِس نِشہِ گرٕ، فلیٹ یا غٲر زرٲعتی زمین ہیٚنُن۔ دیرِ سان کٹنُک یا جمع کرنُک سوٗد تہٕ فیس چھِ نہٕ یتیٚن حساب گژھان۔ " + SHORT,
    secs=[("حساب کِتھٕ پٲٹھۍ گژھان چھُ", [
        f"<b>قیمت تہٕ {_SDV} جانٛچِو۔</b> TDS چھُ تیٚلہِ لگان ییٚلہِ قیمت یا {_SDV} ₹50 لَچھ یا امہِ کھوتہٕ زیادٕ آسہِ، تہٕ یہِ چھُ دۄشوٕنی منٛزٕ یُس زیادٕ آسہِ تمیُک 1%، پوٚرٕ رقمہِ پؠٹھ، صرف ₹50 لَچھ کھوتہٕ زیادٕ حصس پؠٹھ نہٕ۔ انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 393(1)، جدول (Table) item 3(i) (پرون سیکشن 194IA) تہٕ امیُک Note 3؛ Finance Act، 2026 ہُنٛد سیکشن 84(a) چھُ یہِ Note 1 اپریل 2026 پؠٹھٕ item 3(i) پؠٹھ لاگوٗ کران۔ گامہٕ علاقہٕ کِس زرٲعتی زمینہِ پؠٹھ نہٕ؛ کِننہٕ وول غٲر رہائشی آسہِ تیٚلہِ تہِ نہٕ۔",
        f"<b>پرٛتھ اداییگی پؠٹھ شرح لگٲوِو۔</b> پرٛتھ قسطہِ ہُنٛد 1%، ٹوکن تہٕ ایڈوانس تہِ۔ یتیٚن {_SDV} زیادٕ چھےٚ، تتہِ چھُ پرٛتھ اداییگی ہُنٛد TDS امہِ حسابہٕ ہُران: {_SDV} منٛز تَمہِ اداییگی ہُنٛد حصہٕ۔ کُنہِ کِننہٕ وٲلِس PAN نہٕ آسہِ یا غٲر فعال (inoperative) آسہِ، تیٚلہِ تَمہِ کِننہٕ وٲلِس ہٕنٛدِس حصس پؠٹھ 20% (سیکشن 397)۔",
        "<b>بٲگرِو۔</b> پرٛتھ ہیٚنہٕ وول چھُ پنٕنِس حصس پؠٹھ TDS کٹان؛ پرٛتھ کِننہٕ وٲلِس ہٕنٛدِس حصس پؠٹھ چھُ PAN الگ وُچھنہٕ یِوان۔",
        "<b>جمع کٔرِو۔</b> کٹوتی ہٕنٛدِس رٮ۪تس ختم گژھنہٕ پؠٹھٕ 30 دۄہن اَندر، ای فائلنگ پورٹلس پؠٹھ Form 141 چالان کم سٹیٹمنٹ ذٔریعہٕ۔ TAN چھُنہٕ ضروری۔ کِننہٕ وول ہیٚکہِ TDS سند TRACES پورٹلہٕ پؠٹھٕ ڈاؤن لوڈ کٔرِتھ (Form 141 FAQs 11 تہٕ 22)۔"]),
          ("مثال", [
        "₹75 لَچھ، ₹25 لَچھ ہٕنٛدٮ۪ن ترٛٮ۪ن قسطن منٛز۔ قیمت چھےٚ ₹50 لَچھ کھوتہٕ زیادٕ، امہِ کِنۍ پرٛتھ قسطہِ پؠٹھ 1%: ₹25,000 کٹِو تہٕ کِننہٕ وٲلِس دِیِو ₹24,75,000، کُل ₹75,000 TDS۔ زٕ برابر ہیٚنہٕ وٲلۍ آسن تیٚلہِ چھُ پرٛتھ قسطہِ منٛزٕ پرٛتھ اَکھ ₹12,500 کٹان۔"]),
          ("خاص حالتہٕ", [
        f"<b>قیمت ₹49 لَچھ، {_SDV} ₹52 لَچھ۔</b> {_SDV} چھےٚ ₹50 لَچھ یا امہِ کھوتہٕ زیادٕ، امہِ کِنۍ چھُ TDS لگان: ₹52 لَچھ ہُنٛد 1%، ₹52,000، حالانکہ توٚہۍ چھِو کِننہٕ وٲلِس ₹49 لَچھ منٛزٕ ₹52,000 کم کٔرِتھ دِوان۔",
        f"<b>قیمت ₹60 لَچھ، {_SDV} ₹55 لَچھ۔</b> قیمت چھےٚ زیادٕ، امہِ کِنۍ TDS ₹60 لَچھ ہُنٛد 1%، ₹60,000۔",
        "<b>پرٛتھ ہیٚنہٕ وٲلِس ہُنٛد حصہٕ ₹50 لَچھ کھوتہٕ کم، مگر کُل امہِ کھوتہٕ زیادٕ۔</b> حد چھےٚ سارِنی ہیٚنہٕ وٲلٮ۪ن ہٕنٛدِ طرفہٕ سارِنی کِننہٕ وٲلٮ۪ن دِتمٕژِ کُل رقمہِ پؠٹھ وُچھنہٕ یِوان (Note 1)، امہِ کِنۍ چھُ پرٛتھ ہیٚنہٕ وول پنٕنِس حصس پؠٹھ TDS کٹان۔",
        "<b>غٲر رہائشی (NRI) کِننہٕ وول۔</b> الگ قاعدٕ، کیپٹل گینٕچ شرحہِ پؠٹھ: <a hreflang=\"en-IN\" href=\"/taxbachat/nri-property-tds-calculator/\">NRI جایداد TDS کیلکولیٹر</a> (انگریزی منٛز) ؤچھِو۔",
        "<b>گامہٕ علاقہٕ کِس زرٲعتی زمینہِ</b> پؠٹھ چھُنہٕ یہِ TDS لگان۔",
        "دیرِ سان کٹنُک یا جمع کرنُک سوٗد تہٕ لیٹ فیس چھِ نہٕ یتیٚن حساب گژھان؛ پرٲنۍ شرحہٕ ٲسۍ رٮ۪تھس 1% تہٕ 1.5%، موجودٕ قاعدٕ ؤچھِو۔"]),
          ("سوال", [
        "<b>چھا TAN ضروری؟</b> نہٕ۔ فرد چھِ ای فائلنگ پورٹلس پؠٹھ Form 141 چالان کم سٹیٹمنٹ بَران۔",
        "<b>TDS ہُنٛد بوجھ کٔمِس پؠٹھ؟</b> کِننہٕ وٲلِس پؠٹھ۔ توٚہۍ چھِو تَمِس قیمتہِ منٛزٕ TDS کم کٔرِتھ دِوان، تہٕ سُہ چھُ پنٕنِس رِٹَرنس منٛز TDS کلیم کران۔",
        f"<b>TDS چھا {_SDV} پؠٹھ لگان کِنہٕ قیمتہِ پؠٹھ؟</b> یُس زیادٕ آسہِ تمہِ پؠٹھ (سیکشن 393(1) Table item 3(i) تہٕ Note 3)۔ {_SDV} درج کٔرِو، یہِ کیلکولیٹر چھُ زیادٕ وول عدد ہیوان۔"])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "پرٛتھ اداییگی ہُنٛد 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN بغٲر کِننہٕ وٲلِس پؠٹھ 20%، باقین پؠٹھ 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "جایداد",
    "Price you pay, in all": "یۄس قیمت توٚہۍ دِوان چھِو، کُل", "As in the agreement": "ایگریمنٹس منٛز یِتھہٕ پٲٹھۍ",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "رِیاستُک قیمت، رجسٹریشن کاغذن پؠٹھٕ۔ اگر یہِ قیمتہِ کھوتہٕ زیادٕ آسہِ تیٚلہِ چھُ TDS امہِ پؠٹھ۔ خٲلی: قیمتہِ برابر",
    "What is it?": "یہِ کیاہ چھُ؟", "House, flat, shop or plot": "گرٕ، فلیٹ، دُکان یا پلاٹ",
    "Agricultural land in a rural area": "گامہٕ علاقس منٛز زرٲعتی زمین",
    "Is the seller a resident?": "چھا کِننہٕ وول رہائشی؟", "Resident in India": "ہِندوستانُک رہائشی", "Non-resident (NRI)": "غٲر رہائشی (NRI)",
    "Sellers": "کِننہٕ وٲلۍ", "Seller": "کِننہٕ وٲلۍ", "Add a seller": "کِننہٕ وول ژٕھنِو",
    "Share of the price (%)": "قیمتہِ منٛز حصہٕ (%)", "Blank: shared equally": "خٲلی: برابر بٲگرِتھ",
    "Valid PAN": "صحیح PAN", "No PAN or inoperative": "PAN نہٕ یا غٲر فعال",
    "Buyers (you and co-buyers)": "ہیٚنہٕ وٲلۍ (توٚہۍ تہٕ شریک ہیٚنہٕ وٲلۍ)", "Buyer": "ہیٚنہٕ وول", "Add a buyer": "ہیٚنہٕ وول ژٕھنِو",
    "Payments (instalments)": "اداییگی (قسطہٕ)", "Payment": "اداییگی", "Add a payment": "اداییگی ژٕھنِو",
    "Date": "تٲریخ", "Amount": "رقم",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "ٹوکن، ایڈوانس تہٕ پرٛتھ قسط۔ خٲلی: پوٗرٕ قیمت اَکہِ لٹہِ، تٲریخہِ بغٲر۔",
    f"Property TDS, tax year {Y}": f"جایدادِ پؠٹھ TDS، ٹیکس ؤری {Y}",
    "Enter the price to see the TDS.": "TDS وُچھنہٕ خٲطرٕ درج کٔرِو قیمت۔",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "یۄس قیمت توٚہۍ دِوان چھِو سۄ درج کٔرِو۔",
    "No TDS on agricultural land in a rural area": "گامہٕ علاقس منٛز زرٲعتی زمینہِ پؠٹھ TDS نہٕ",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "یہِ TDS چھُ گرن، فلیٹن، دُکانن تہٕ باقی زمینہِ خٲطرٕ۔ جانٛچِو زِ زمین چھا ایکٹٕچ تعریفہِ مطٲبق گامہٕ علاقُک زرٲعتی زمین۔",
    "An NRI seller is a different rule": "NRI کِننہٕ وٲلِس خٲطرٕ چھُ الگ قاعدٕ",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% نہٕ، کیپٹل گینٕچ شرحہِ پؠٹھ کٹِو۔ NRI جایداد TDS کیلکولیٹر ؤچھِو۔",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS نہٕ: قیمت تہٕ {_SDV} دۄشوٕنی چھےٚ ₹50 لَچھ کھوتہٕ کم",
    "No TDS: the price is under ₹50 lakh": "TDS نہٕ: قیمت چھےٚ ₹50 لَچھ کھوتہٕ کم",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"TDS چھُ تیٚلہِ لگان ییٚلہِ قیمت یا {_SDV} ₹50 لَچھ یا امہِ کھوتہٕ زیادٕ آسہِ، دۄشوٕنی منٛزٕ یُس زیادٕ آسہِ تمیُک 1%۔",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 393(1) Table item 3(i) تہٕ امیُک Note 3 (پرون 194IA)۔ یہِ چھےٚ معلومات، مشورٕ نہٕ۔",
    "Information, not advice.": "یہِ چھےٚ معلومات، مشورٕ نہٕ۔",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "پرٛتھ ہیٚنہٕ وٲلِس ہُنٛد حصہٕ چھُ ₹50 لَچھ کھوتہٕ کم، مگر پوٗرٕ قیمت نہٕ۔ حد چھےٚ تمہِ پؠٹھ وُچھنہٕ یِوان یُس سٲری ہیٚنہٕ وٲلۍ سارِنی کِننہٕ وٲلٮ۪ن اَکہِ وَٹہٕ دِوان چھِ (Table item 3 ہُنٛد Note 1)، امہِ کِنۍ چھُ پرٛتھ ہیٚنہٕ وول کٹان۔",
    # the payments table
    "Paid to seller": "کِننہٕ وٲلِس دِتمُت", "Form 141 due": "Form 141 ہٕنٛز آخری تٲریخ", "Add the date": "تٲریخ ژٕھنِو",
    "Total": "کُل",
    # result rows and working
    "Price": "قیمت", "Stamp duty value (TDS worked on this)": f"{_SDV} (TDS امہِ پؠٹھ نیوٚمُت)",
    "TDS rate": "TDS شرح", "1% (20% for a seller with no PAN)": "1% (PAN بغٲر کِننہٕ وٲلِس خٲطرٕ 20%)",
    "Total TDS": "کُل TDS", "Net paid to seller": "کِننہٕ وٲلِس خالص دِتمُت",
    "Test": "جانٛچ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"قیمت یا {_SDV} ₹50 لَچھ یا امہِ کھوتہٕ زیادٕ؛ TDS زیادٕ وٲلِس پؠٹھ، یعنی {_SDV} پؠٹھ",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"قیمت یا {_SDV} ₹50 لَچھ یا امہِ کھوتہٕ زیادٕ؛ TDS زیادٕ وٲلِس پؠٹھ، یعنی قیمتہِ پؠٹھ",
    "Rate": "شرح", "1%, 20% where the seller gave no PAN (section 397)": "1%، یتیٚن کِننہٕ وٲلۍ PAN دیوٚت نہٕ تتہِ 20% (سیکشن 397)",
    "Section 393(1) item 3(i)": "سیکشن 393(1) item 3(i)",
    "Each payment, each seller’s share": "پرٛتھ اداییگی، پرٛتھ کِننہٕ وٲلِس ہُنٛد حصہٕ",
    # what to do (hint)
    "What to do.": "کیاہ کرُن۔",
    "Get each seller’s PAN before the first payment.": "گۄڈنِچ اداییگی برونٛہہ نِیِو پرٛتھ کِننہٕ وٲلِس ہُنٛد PAN۔",
    "Deduct from every payment, the token and advances too.": "پرٛتھ اداییگی منٛزٕ کٹِو، ٹوکن تہٕ ایڈوانس تہِ۔",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "کٹوتی ہٕنٛدِس رٮ۪تس ختم گژھنہٕ پؠٹھٕ 30 دۄہن اَندر ای فائلنگ پورٹلس پؠٹھ Form 141 چالان کم سٹیٹمنٹ ذٔریعہٕ بَرِو TDS۔ TAN چھُنہٕ ضروری۔",
    "Give the seller the certificate from the portal.": "کِننہٕ وٲلِس دِیِو پورٹلہٕ پؠٹھٕ سند۔",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>کیاہ کرُن۔</b><ol><li>گۄڈنِچ اداییگی برونٛہہ نِیِو پرٛتھ کِننہٕ وٲلِس ہُنٛد PAN۔</li><li>پرٛتھ اداییگی منٛزٕ کٹِو، ٹوکن تہٕ ایڈوانس تہِ۔</li><li>کٹوتی ہٕنٛدِس رٮ۪تس ختم گژھنہٕ پؠٹھٕ 30 دۄہن اَندر ای فائلنگ پورٹلس پؠٹھ Form 141 چالان کم سٹیٹمنٹ ذٔریعہٕ بَرِو TDS۔ TAN چھُنہٕ ضروری۔</li><li>کِننہٕ وٲلِس دِیِو پورٹلہٕ پؠٹھٕ سند۔</li></ol>",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "حصہٕ چھِ نہٕ 100% بنان: یِم چھِ 100% تام برابر کرنہٕ آمٕتۍ۔",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"{_SDV} پؠٹھ نیوٚمُت TDS چھُ اَکِس اداییگی کھوتہٕ زیادٕ، امہِ کِنۍ چھُ سُہ پوٚرٕ اداییگی برابر ہاونہٕ آمُت: پنٕنۍ درج کٔرمٕژ {_SDV} جانٛچِو۔",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 ہٕنٛز آخری تٲریخہٕ وُچھنہٕ خٲطرٕ ژٕھنِو پرٛتھ اداییگی ہٕنٛز تٲریخ۔",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "دیرِ سان کٹنُک یا جمع کرنُک سوٗد تہٕ فیس چھِ نہٕ یتیٚن حساب گژھان۔ یہِ چھےٚ معلومات، مشورٕ نہٕ۔",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     "1% نہٕ، کیپٹل گینٕچ شرحہِ پؠٹھ کٹِو۔ <a href=\"../nri-property-tds-calculator/\">NRI جایداد TDS کیلکولیٹر</a> ؤچھِو۔"),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "ہیٚنہٕ وول $1 TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "ہیٚنہٕ وول $1 TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "کِننہٕ وول $1 چھُ مِلان ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "کُل TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 اداییگی، کُل $2: کِننہٕ وٲلِس چھُ $3 مِلان۔ $4، {_SDV} حسابہٕ ہُرٲوِتھ۔"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 اداییگی، کُل $2: کِننہٕ وٲلِس چھُ $3 مِلان۔ $4۔"),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}، $1، چھےٚ قیمتہِ کھوتہٕ زیادٕ، امہِ کِنۍ چھُ TDS {_SDV} ہُنٛد 1%: پرٛتھ اداییگی پؠٹھ، $2 منٛز امیُک حصہٕ۔ کِننہٕ وٲلِس چھُ پھِرِ تہِ قیمتہِ منٛزٕ یہِ TDS کم کٔرِتھ مِلان۔"),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "اداییگی چھےٚ $1 بنان، قیمت $2 نہٕ: جانٛچِو۔"),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"جایدادِ پؠٹھ TDS: $2 قیمتہِ پؠٹھ $1 ({_SDV} $3)۔ کِننہٕ وٲلِس چھُ $4 مِلان۔"),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "جایدادِ پؠٹھ TDS: $2 قیمتہِ پؠٹھ $1۔ کِننہٕ وٲلِس چھُ $3 مِلان۔"),
]
