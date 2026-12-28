"""Kashmiri page ks/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>وراثت یا تحفہٕ۔</b> تُہُنٛد لاگت چھُ سُہ یُس برونٛہِمِس مالکن دیوٚت، تہٕ تِمن ہُنٛد تھاونُک وقت چھُ تُہُنٛد گٔنٛزرنہٕ یِوان (Income-tax Act, 2025، سیکشن 73(1)، Table Sl. No. 1؛ سیکشن 2(101)(c) تہٕ 90(9)-(10)؛ پرٲنۍ سیکشن 49(1) تہٕ 2(42A))۔ 31 جنوری 2018 ہُنٛد قاعدٕ چھُ برونٛہِمِس مالکس ہٕنٛزِ ہیٚنہٕ تٲریخہِ مطٲبق لاگوٗ۔")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on ks/<slug>/ only advance-tax-calculator has a Kashmiri page, so the other two go up a level.
_NEXT_HI = ("<b>پتہٕ کیاہ:</b> <a href=\"../advance-tax-calculator/\">گینن سٟتۍ ہیٚکہِ اؠڈوانس ٹیکس آسِتھ</a> · <a hreflang=\"en-IN\" href=\"../../which-itr-form/\">کُس ITR فارم؟ (شارٹ ٹرم گین، یا ₹1.25 لَچھ کھوتہٕ زیادٕ لانٛگ ٹرم گین، عام طور ITR-2)</a> · <a hreflang=\"en-IN\" href=\"../../capital-gains-statement-analyser/\">بروکرُک سٹیٹمنٹ چھا؟</a>")

PAGE = dict(
    name="شیئر کیپٹل گینز (capital gains) کیلکولیٹر",
    title=f"شیئر کیپٹل گینز کیلکولیٹر: STCG، LTCG، ₹1.25 لَچھ چھوٗٹ، کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="کوٚنمٕتۍ شیئر درج کٔرِو: پرٛتھ کِنِتھ پؠٹھ مُنافع یا نُقصان، شارٹ ٹرم یا لانٛگ ٹرم، ₹1.25 لَچھ ٹیکس فری حد، 2018 ہُنٛد لاگتُک قاعدٕ تہٕ تُہٕنٛزِ باقی آمدنی پؠٹھ لگن وول ٹیکس۔",
    blurb="کوٚنمتٮ۪ن شیئرن پؠٹھ مُنافع یا نُقصان، شارٹ ٹرم یا لانٛگ ٹرم، ₹1.25 لَچھ چھوٗٹ تہٕ ٹیکس۔",
    h1="شیئر کیپٹل گینز (capital gains) کیلکولیٹر",
    lede="پنٕنۍ کوٚنمٕتۍ شیئر درج کٔرِو: کر ہیٚتۍ تہٕ کر کٕنۍ، کوٚتؠن، تہٕ دۄشوٕنی قیمتہٕ۔ توٚہۍ مِلیہِ پرٛتھ کِنِتھ پؠٹھ مُنافع یا نُقصان، سُہ چھا شارٹ ٹرم کِنہٕ لانٛگ ٹرم، امیُک کوٗتاہ حصہٕ ٹیکس فری چھُ، تہٕ تُہٕنٛزِ باقی آمدنی پؠٹھ امہِ پؠٹھ کوٗتاہ ٹیکس لگان چھُ۔",
    small="مانِتھ چھُ زِ شیئر آیہٕ ہِندوستانی ایکسچینجس پؠٹھ STT بٔرِتھ کِننہٕ، توٚہۍ چھِو تِم سرمایہٕ کارٕ سٕنٛدۍ پٲٹھۍ تھاوان، ٹریڈرٕ سٕنٛدۍ پٲٹھۍ نہٕ، تہٕ تُہٕنٛز سٲری کِنِتھ چھےٚ اَکی ٹیکس ؤرِیس منٛز۔ شرحہٕ چھِ 23 جوٗلایی 2024 پؠٹھٕ گوٚمژِ کِنِتھ خٲطرٕ۔ " + SHORT,
    secs=[("شیئرن پؠٹھ ٹیکس کِتھٕ پٲٹھۍ نیران چھُ", [
        "مُنافع: کِنِتھ رقم، منٛزٕ کِننُک بروکریج تہٕ باقی خرچ کم، منٛزٕ شیئرن ہُنٛد لاگت (ہیٚنُک خرچ شٲمِل) کم۔ STT چھُنہٕ کم گژھان۔",
        "کوٚتؠن رٮ۪تن تھٲوِو: لِسٹڈ (listed) شیئر 12 رٮ۪تن کھوتہٕ زیادٕ تھٲوِو تیٚلہِ لانٛگ ٹرم، اَن لِسٹڈ (unlisted) 24 رٮ۪تن کھوتہٕ زیادٕ۔ مُدتہِ ہٕنٛدِس عین آخری دۄہس کِنِتھ چھےٚ وُنہِ تہِ شارٹ ٹرم۔",
        "2018 ہُنٛد قاعدٕ: 1 فروری 2018 برونٛہہ ہیوٚتمتٮ۪ن لِسٹڈ شیئرن ہُنٛد لاگت چھُ، تُہٕنٛز دِژمٕژ قیمت تہٕ (31 جنوری 2018 ہٕنٛز قیمت تہٕ کِنِتھ قیمت منٛزٕ کم) منٛزٕ یُس زیادٕ آسہِ، سُہ مانِنہٕ یِوان۔",
        "نُقصانُک سیٹ آف: شارٹ ٹرم نُقصان چھُ کُنہِ تہِ گینس منٛزٕ کم گژھان، لانٛگ ٹرم نُقصان صرف لانٛگ ٹرم گینس منٛزٕ۔ بچمُت نُقصان چھُ 8 ؤری برونٛہہ گژھان، اگر رِٹَرن وقتس پؠٹھ بوٚرمُت آسہِ۔",
        "₹1.25 لَچھ چھوٗٹ: لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن ہٕنٛدِس لانٛگ ٹرم گینُک گۄڈنیُک ₹1,25,000 چھُ پرٛتھ ؤری ٹیکس فری۔ یہِ چھےٚ ؤرِیہِ ہٕنٛزِ سارِنی کِنِتھ تہٕ فنڈن خٲطرٕ اَکُے حد۔",
        "ٹیکس: لِسٹڈ شیئرن ہُنٛد شارٹ ٹرم گین 20%، لانٛگ ٹرم 12.5%۔ اَن لِسٹڈ شیئرن ہُنٛد شارٹ ٹرم گین تُہٕنٛزِ آمدنی منٛز جمع گٔژِتھ سلیب شرحہِ پؠٹھ۔ پتہٕ سرچارج (surcharge)، یِمن گینن پؠٹھ 15% تام محدود، تہٕ 4% سیس (cess)۔"]),
          ("یاد تھٲوِو", [
        "₹1.25 لَچھ، 2018 ہُنٛد قاعدٕ تہٕ سرچارجٕچ 15% حد چھےٚ پرون تہٕ نۆو، دۄشوٕنی نظامن منٛز اَکی ہِش۔ نٔوِس نظامس منٛز چھُنہٕ 87A ہُنٛد رِبیٹ (rebate) یِمن گینن ہُنٛد ٹیکس کم کران۔",
        "رہائشی سٕنٛز باقی آمدنی بُنیٲدی چھوٗٹ حدِ کھوتہٕ کم آسہِ، تیٚلہِ چھُ بچمُت حصہٕ گۄڈٕ گینس منٛزٕ کم گژھان۔",
        "ڈیمیٹ کھاتس ہٕنٛدۍ شیئر چھِ تَتھی ترتیبہِ منٛز کوٚنمٕتۍ مانِنہٕ یِوان یَتھ منٛز تِم ہیٚنہٕ آیہٕ (گۄڈٕ آو، گۄڈٕ گوٚو)۔ واریاہ دۄہ ہیٚتۍ آسن تیٚلہِ ژٕھنِو پرٛتھ کھیپہِ خٲطرٕ الگ قطار۔",
        "وراثتس یا تحفس منٛز مِلمٕتۍ شیئر: برونٛہِمِس مالکُک لاگت تہٕ تِمن ہُنٛد تھاونُک وقت چھُ تُہُنٛد گٔنٛزرنہٕ یِوان۔",
        "اِنٹرا ڈے تہٕ F&O سودٕ چھِ کاروبٲری آمدنی، کیپٹل گین نہٕ۔ 2026-27 پؠٹھٕ چھُ کمپنی ہُنٛد بائی بیک (buyback) تہِ کیپٹل گین: امہِ کٔرِو بائی بیک قیمتس پؠٹھ کِنِتھ ہِشہِ پٲٹھۍ درج۔"])])

W = {
    "Jan": "جنوری", "Feb": "فروری", "Mar": "مارٕچ", "Apr": "اپریل", "Jun": "جوٗن", "Jul": "جوٗلایی", "Aug": "اگست",
    "Sep": "ستمبر", "Oct": "اکتوبر", "Nov": "نومبر", "Dec": "دسمبر",
    "the purchase date": "ہیٚنہٕ تٲریخ", "the sale date": "کِنِتھ تٲریخ", "the quantity": "تعداد",
    "the buy price": "ہیٚنُک قیمت", "the sell price": "کِننُک قیمت",
    "long-term, 12.5% over ₹1.25 lakh": "لانٛگ ٹرم، ₹1.25 لَچھ کھوتہٕ زیادٕ پؠٹھ 12.5%", "short-term, 20%": "شارٹ ٹرم، 20%",
    "long-term, 12.5%": "لانٛگ ٹرم، 12.5%", "short-term, slab rate": "شارٹ ٹرم، سلیب شرح",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "یِم کِتھٕ پٲٹھۍ مِلیہٕ",
    "Did you buy the shares you sold, or inherit them?": "یِم شیئر توٚہۍ کٕنۍ، تِم ٲسۍ ہیٚتۍ کِنہٕ وراثتس منٛز مِلمٕتۍ؟",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>ہیٚتۍ</b>: پنٕنۍ ہیٚنہٕ تٲریخ تہٕ قیمت درج کٔرِو۔ <b>وراثتس منٛز، یا تحفس یا وصیتس ذٔریعہٕ مِلمٕتۍ</b>: برونٛہِمِس مالکٕچ ہیٚنہٕ تٲریخ تہٕ لاگت درج کٔرِو، کیازِ تِمن ہُنٛد تھاونُک وقت تہٕ لاگت چھُ تُہُنٛد گٔنٛزرنہٕ یِوان۔",
    "Bought them": "ہیٚتۍ", "Inherited, or got by gift or will": "وراثتس منٛز، یا تحفس یا وصیتس ذٔریعہٕ مِلمٕتۍ",
    "Your sales": "تُہٕنٛز کِنِتھ", "Sale": "کِنِتھ",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "پرٛتھ کوٚنمتِس خریدس خٲطرٕ اَکھ قطار۔ الگ الگ دۄہ ہیٚتۍ شیئر کٕنۍ؟ پرٛتھ دۄہس خٲطرٕ ژٕھنِو قطار۔",
    "Share name": "شیئرُک ناو", "Optional, to tell the sales apart": "اختیٲری، کِنِتھ الگ زاننہٕ خٲطرٕ",
    "Kind of share": "شیئرُک قسم", "Listed share, bought and sold on an exchange": "لِسٹڈ شیئر، ایکسچینجس پؠٹھ ہیوٚتمُت تہٕ کوٚنمُت",
    "Listed share, STT not paid when you bought it": "لِسٹڈ شیئر، ہیٚنہٕ وِزِ STT نہٕ بوٚرمُت", "Unlisted share": "اَن لِسٹڈ شیئر",
    "Bought on": "ہیوٚتمُت", "Sold on": "کوٚنمُت", "Quantity": "تعداد", "Number of shares sold": "کوٚنمتٮ۪ن شیئرن ہٕنٛز تعداد",
    "Buy price a share": "اَکِس شیئرُک ہیٚنُک قیمت", "₹, without charges. 0 for bonus shares.": "₹، خرچن بغٲر۔ بونس شیئرن خٲطرٕ 0۔",
    "Sell price a share": "اَکِس شیئرُک کِننُک قیمت", "₹, without charges": "₹، خرچن بغٲر",
    "Charges and the 2018 price": "خرچ تہٕ 2018 ہٕنٛز قیمت",
    "Charges when buying": "ہیٚنہٕ وِزِ خرچ", "Brokerage, stamp duty, GST on them. Leave out STT.": "بروکریج، سٹامپ ڈیوٹی، امہِ پؠٹھ GST۔ STT ترٛٲوِو۔",
    "Charges when selling": "کِننہٕ وِزِ خرچ", "Brokerage, DP charges, GST on them. Leave out STT.": "بروکریج، DP چارج، امہِ پؠٹھ GST۔ STT ترٛٲوِو۔",
    "Price on 31 January 2018 a share": "31 جنوری 2018 پؠٹھ اَکِس شیئرٕچ قیمت",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "صرف 1 فروری 2018 برونٛہہ ہیوٚتمتٮ۪ن لِسٹڈ شیئرن خٲطرٕ: تَمہِ دۄہُک سارِوٕے کھوتہٕ زیادٕ قیمت",
    "Add another sale": "بیٚیہ کِنِتھ ژٕھنِو",
    "Your income": "تُہٕنٛز آمدنی", "Your other taxable income this year": "یِمہِ ؤرِیہِ تُہٕنٛز باقی ٹیکس لایق آمدنی",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "تنخواہ، سوٗد، کرایہٕ وغٲرٕ کٹوتین پتہٕ، یِمن گینن بغٲر۔ نہٕ آسہِ تیٚلہِ 0۔",
    "Tax regime": "ٹیکس نظام",     "Where you live for tax": "ٹیکسہٕ خٲطرٕ توٚہۍ کتہِ چھِو روزان",
    "The rest of your year": "تُہٕنٛدِ ؤرِیہِ ہُنٛد باقی",
    "Other long-term gains on listed shares and equity funds this year": "یِمہِ ؤرِیہِ لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن پؠٹھ باقی لانٛگ ٹرم گین",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "بیٚیہِ جایہِ کوٚنمٕتۍ۔ ₹1.25 لَچھ ٹیکس فری حد چھےٚ سارِنی منٛز شریک۔",
    "Other short-term gains on listed shares and equity funds this year": "یِمہِ ؤرِیہِ لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن پؠٹھ باقی شارٹ ٹرم گین",
    "Taxed at 20%": "20% پؠٹھ ٹیکس",
    "Long-term capital losses brought forward": "برونٛہہ اَنمٕتۍ لانٛگ ٹرم کیپٹل نُقصان",
    "From returns for the last 8 years, filed on time": "پتمٮ۪ن 8 ؤرِیَن ہٕنٛدٮ۪ن وقتس پؠٹھ فائل کٔرمٕتٮ۪ن رِٹَرنن پؠٹھٕ",
    "Short-term capital losses brought forward": "برونٛہہ اَنمٕتۍ شارٹ ٹرم کیپٹل نُقصان",
    "Can meet any capital gain": "کُنہِ تہِ کیپٹل گینس منٛزٕ کم ہیٚکہِ گٔژِتھ",
    "Previous owner’s purchase date": "برونٛہِمِس مالکٕچ ہیٚنہٕ تٲریخ", "Previous owner’s cost a share": "برونٛہِمِس مالکُک اَکِس شیئرُک لاگت",
    "Previous owner’s charges when buying": "برونٛہِمِس مالکُک ہیٚنہٕ وِزِ خرچ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "گین تہٕ ٹیکس وُچھنہٕ خٲطرٕ ژٕھنِو اَکھ کِنِتھ۔",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "اَکھ کِنِتھ ژٕھنِو: ہیٚنہٕ تہٕ کِننہٕ تٲریخہٕ، تعداد تہٕ دۄشوٕنی قیمتہٕ۔",
    "No tax": "ٹیکس نہٕ", "<em>No tax</em> on these sales": "یِمن کِنِتھن پؠٹھ <em>ٹیکس نہٕ</em>",
    "Losses cancel the gains.": "نُقصان چھِ گین ختم کران۔",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "گین چھِ لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن پؠٹھ لانٛگ ٹرم گین، ؤرِیس ₹1.25 لَچھ ٹیکس فری حدِ اَندر۔",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "تُہٕنٛز باقی آمدنی چھےٚ یوٗت کم زِ نہٕ ورتاومٕژ بُنیٲدی چھوٗٹ یا رِبیٹ چھُ ٹیکس پوٗرٕ کران۔",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن پؠٹھ تُہٕنٛدۍ لانٛگ ٹرم گین چھِ ₹1.25 لَچھ فری حدِ اَندر۔",
    "Held": "تھوٚومُت", "Taxed as": "ٹیکس بٔنِتھ", "Cost": "لاگت", "Sale value less charges": "کِنِتھ قیمت منٛزٕ خرچ کم کٔرِتھ", "Gain or loss": "مُنافع یا نُقصان",
    "Short-term, listed shares (20%)": "شارٹ ٹرم، لِسٹڈ شیئر (20%)", "Short-term, unlisted shares (your slab rate)": "شارٹ ٹرم، اَن لِسٹڈ شیئر (تُہٕنٛز سلیب شرح)",
    "Long-term, listed shares": "لانٛگ ٹرم، لِسٹڈ شیئر", "Long-term, unlisted shares (12.5%)": "لانٛگ ٹرم، اَن لِسٹڈ شیئر (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "لانٛگ ٹرم، ₹1.25 لَچھ کھوتہٕ زیادٕ پؠٹھ 12.5%", "Short-term, 20%": "شارٹ ٹرم، 20%",
    "Long-term, 12.5%": "لانٛگ ٹرم، 12.5%", "Short-term, slab rate": "شارٹ ٹرم، سلیب شرح",
    "Of which tax-free, up to ₹1.25 lakh a year": "امہِ منٛزٕ ٹیکس فری، ؤرِیس ₹1.25 لَچھ تام",
    "Your tax with these gains": "یِمن گینن سٟتۍ تُہُنٛد ٹیکس", "Your tax without them": "یِمن بغٲر تُہُنٛد ٹیکس", "Extra tax": "اِضٲفی ٹیکس",
    "Next steps:": "پتہٕ کیاہ:", "Gains can mean advance tax": "گینن سٟتۍ ہیٚکہِ اؠڈوانس ٹیکس آسِتھ",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "کُس ITR فارم؟ (شارٹ ٹرم گین، یا ₹1.25 لَچھ کھوتہٕ زیادٕ لانٛگ ٹرم گین، عام طور ITR-2)",
    "Got a broker statement?": "بروکرُک سٹیٹمنٹ چھا؟",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "وراثت یا تحفہٕ۔", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“خرچ تہٕ 2018 ہٕنٛز قیمت” تَل 31 جنوری 2018 ہٕنٛز سارِوٕے کھوتہٕ زیادٕ قیمت ژٕھنِو تہٕ تُہُنٛد لاگت ہیٚکہِ ہُرِتھ، یُس گین کم کران چھُ۔",
    "Other gains you entered": "باقی گین یِم توٚہۍ درج کٔرۍ", "Losses set off": "سیٹ آف نُقصان",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "شارٹ ٹرم نُقصان چھُ کُنہِ تہِ گینس منٛزٕ کم گژھان، لانٛگ ٹرم نُقصان صرف لانٛگ ٹرم گینن منٛزٕ۔ برونٛہہ اَنمٕتۍ نُقصان تہِ چھِ تِتھۍ کٲم کران۔",
    "Tax-free long-term gains on listed shares and equity funds": "لِسٹڈ شیئرن تہٕ ایکویٹی فنڈن پؠٹھ ٹیکس فری لانٛگ ٹرم گین",
    "Tax on your income and these gains": "تُہٕنٛزِ آمدنی تہٕ یِمن گینن پؠٹھ ٹیکس",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "سلیب، خاص شرحہٕ، رِبیٹ، سرچارج تہٕ سیس، سلیب کیلکولیٹرُک سُے انجن کٔرِتھ حساب",
    "Less tax without them": "یِمن بغٲر ٹیکس کم کٔرِتھ", "Your other income, and any other gains you entered": "تُہٕنٛز باقی آمدنی، تہٕ باقی کانٛہہ گین یِم توٚہۍ درج کٔرۍ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (سیکیورٹیز ٹرانزیکشن ٹیکس) چھُنہٕ گینس منٛزٕ کم گژھان۔ شارٹ ٹرم گینن خٲطرٕ چھُ کِنِتھ پؠٹھ STT ضروری؛ لِسٹڈ شیئرن ہٕنٛدٮ۪ن لانٛگ ٹرم گینن خٲطرٕ ہیٚنہٕ وِزِ تہِ، سرکارن نوٹیفائی کٔرمٕتٮ۪ن استثنا سان۔ شرحہٕ چھِ 23 جوٗلایی 2024 پؠٹھٕ کِنِتھ خٲطرٕ۔",
    "Bought": "ہیوٚتمُت", "Sold": "کوٚنمُت",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "کِنِتھ $1"),
    (r"^Trade (\d+)$", "سودٕ $1"),
    (r"^Table: (.+) \(scrollable\)$", "جدول: $1 (سکرول کٔرِو)"),
    (r"^1 month$", "1 رٮ۪تھ"),
    (r"^(\d+) months?$", "$1 رٮ۪تھ"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 تہٕ $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 تہٕ $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "کِنِتھ $1 چھےٚ نہٕ وُنہِ گٔنٛزرنہٕ آمٕژ: $2 ژٕھنِو۔"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "کِنِتھ $1: کِنِتھ تٲریخ چھےٚ ہیٚنہٕ تٲریخہِ برونٛہہ۔ دۄشوٕنی تٲریخہٕ جانٛچِو۔"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "کِنِتھ $1 چھےٚ 23 جوٗلایی 2024 برونٛہہ، ییٚلہِ اَزٕچ کیپٹل گین شرحہٕ شروٗع گیہٕ۔ یہِ کیلکولیٹر چھُ تَمہِ تٲریخہِ یا امہِ پتہٕ ہٕنٛز کِنِتھ گٔنٛزران۔"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "تُہٕنٛز کِنِتھ چھےٚ الگ الگ ٹیکس ؤرِیَن منٛز ($1)۔ پرٛتھ ؤرِیس چھےٚ پنٕنۍ ₹1.25 لَچھ چھوٗٹ تہٕ سلیب، امہِ کِنۍ درج کٔرِو اَکہِ لٹہِ اَکِس ؤرِیہِ ہٕنٛز کِنِتھ۔"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "یِمن کِنِتھن پؠٹھ ٹیکس: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> نُقصان، امہِ کِنۍ ٹیکس نہٕ"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "یہِ چھُ تُہٕنٛدِ $2 گینُک $1۔"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 نُقصان چھُ 8 ؤری برونٛہہ گژھان اگر توٚہۍ آخری تٲریخ تام رِٹَرن فائل کٔرِو۔"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "یہِ کِنِتھ چھےٚ ٹیکس ؤری $1 پتہٕ؛ عدد چھِ $2 ہٕنٛدٮ۪ن سلیبن پؠٹھ۔"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>کِنِتھ $1 ٲس 1 فروری 2018 برونٛہہ ہیٚنہٕ آمٕژ۔</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "کِنِتھ $1 ٲس 1 فروری 2018 برونٛہہ ہیٚنہٕ آمٕژ۔"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>کِنِتھ $1:</b> $2"),
    (r"^Sale (\d+):$", "کِنِتھ $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 جنوری 2018 ہٕنٛزِ قیمتہِ کِنۍ چھُ لاگت $1 پؠٹھٕ $2 تام ہُرنہٕ آمُت۔"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>کِنِتھ $1 چھےٚ لانٛگ ٹرمس $2 دُہ کم۔</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "کِنِتھ $1 چھےٚ لانٛگ ٹرمس $2 دُہ کم۔"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 یا امہِ پتہٕ کِننہٕ سٟتۍ لگِہ گینس پؠٹھ 20% بجاے 12.5% ٹیکس۔"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1؛ لاگت $2۔ تھوٚومُت $3: $4۔"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 کِنِتھ$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 خرچ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", "، $1 خرچ کم کٔرِتھ"),
    (r"^, raised to " + A + r" for 31 January 2018$", "، 31 جنوری 2018 خٲطرٕ $1 تام ہُرنہٕ آمُت"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "لانٛگ ٹرم $1، شارٹ ٹرم $2۔ یِم چھِ تَتھی حدن منٛز گٔنٛزرنہٕ یِوان۔"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "ؤرِیس گۄڈنیُک $1 (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 198؛ برونٛہہ 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 خٲطرٕ میٲنۍ شیئر کِنِتھ پؠٹھ ٹیکس: $3 گینن پؠٹھ $2۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "لِسٹڈ ماننہٕ آمُت",
    "Regime and residence":
        "نظام تہٕ رِہٲیِش",
    "New, resident":
        "نۆو، رہائشی",
    "Inherited, a gift?":
        "وِراثتس منٛز مِلیوٚومُت، یا تحفہٕ؟",
})
