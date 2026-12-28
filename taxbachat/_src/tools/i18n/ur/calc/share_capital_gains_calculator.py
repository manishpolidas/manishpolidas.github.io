"""Urdu page hi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_UR = ("<b>وراثت یا تحفہ۔</b> آپ کی لاگت وہ ہے جو پچھلے مالک نے ادا کی تھی، اور ان کے رکھنے کا وقت آپ کا گنا جاتا ہے "
           "(انکم ٹیکس ایکٹ، 2025، دفعہ 73(1)، جدول نمبر 1؛ دفعات 2(101)(c) اور 90(9)-(10)؛ پرانی دفعات 49(1) اور 2(42A))۔ "
           "31 جنوری 2018 کا قاعدہ پچھلے مالک کی خریداری کی تاریخ سے لگتا ہے۔")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Urdu page, so the other two go up a level.
_NEXT_UR = ('<b>آگے کیا کریں:</b> <a href="../advance-tax-calculator/">منافع پر پیشگی ٹیکس لگ سکتا ہے</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">کون سا ITR فارم؟ (قلیل مدتی منافع، یا ₹1.25 لاکھ سے اوپر کا طویل مدتی منافع ہو تو عام طور پر ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">بروکر کا اسٹیٹمنٹ ہے؟</a>')

PAGE = dict(
    name="شیئرز پر کیپیٹل گین (capital gains) کیلکولیٹر",
    title=f"شیئرز پر کیپیٹل گین کیلکولیٹر: STCG، LTCG، ₹1.25 لاکھ کی چھوٹ، اردو میں، {Y} | {C.SITE_NAME}",
    desc="بیچے گئے شیئرز درج کریں: ہر فروخت پر منافع یا نقصان، قلیل مدتی یا طویل مدتی، ₹1.25 لاکھ کی ٹیکس سے مستثنیٰ حد، 2018 کی لاگت کا قاعدہ "
         "اور آپ کی دیگر آمدنی کے اوپر لگنے والا ٹیکس۔",
    blurb="بیچے گئے شیئرز پر منافع یا نقصان، قلیل مدتی یا طویل مدتی، ₹1.25 لاکھ کی چھوٹ اور ٹیکس۔",
    h1="شیئرز پر کیپیٹل گین (capital gains) کیلکولیٹر",
    lede="اپنے بیچے ہوئے شیئرز درج کریں: کب خریدے اور کب بیچے، کتنے، اور دونوں قیمتیں۔ آپ کو ہر فروخت پر منافع یا نقصان ملے گا، وہ قلیل مدتی ہے یا "
         "طویل مدتی، اس کا کتنا حصہ ٹیکس سے مستثنیٰ ہے، اور آپ کی دیگر آمدنی کے اوپر اس پر کتنا ٹیکس لگتا ہے۔",
    small="مان کر چلا گیا ہے کہ شیئرز بھارتی ایکسچینج پر STT ادا کر کے بیچے گئے، آپ انہیں سرمایہ کار کی طرح رکھتے ہیں، ٹریڈر کی طرح نہیں، اور آپ کی ساری "
          "فروخت ایک ہی ٹیکس سال میں ہے۔ شرحیں 23 جولائی 2024 سے ہوئی فروخت کے لیے ہیں۔ " + SHORT,
    secs=[("شیئرز پر ٹیکس کیسے نکلتا ہے", [
        "منافع: فروخت کی رقم، منہا بیچنے کی بروکریج اور دیگر چارجز، منہا شیئرز کی لاگت (خریدنے کے چارجز سمیت)۔ STT نہیں گھٹتا۔",
        "کتنے مہینے رکھے: لسٹڈ (listed) شیئرز 12 مہینے سے زیادہ رکھیں تو طویل مدتی، اَن لسٹڈ (unlisted) 24 مہینے سے زیادہ۔ "
        "مدت کے بالکل آخری دن کی فروخت ابھی بھی قلیل مدتی ہے۔",
        "2018 کا قاعدہ: 1 فروری 2018 سے پہلے خریدے لسٹڈ شیئرز کی لاگت، آپ کی دی ہوئی قیمت اور (31 جنوری 2018 کی قیمت اور فروخت کی قیمت میں سے کم) "
        "میں سے جو زیادہ ہو، وہ مانی جاتی ہے۔",
        "نقصان کی ایڈجسٹمنٹ: قلیل مدتی نقصان کسی بھی منافع سے گھٹتا ہے، طویل مدتی نقصان صرف طویل مدتی منافع سے۔ بچا نقصان 8 سال آگے جاتا ہے، اگر ریٹرن وقت پر بھرا ہو۔",
        "₹1.25 لاکھ کی چھوٹ: لسٹڈ شیئرز اور ایکویٹی فنڈز کے طویل مدتی منافع کے پہلے ₹1,25,000 ہر سال ٹیکس سے مستثنیٰ ہیں۔ یہ سال بھر کی ساری فروخت اور فنڈز کے لیے ایک ہی حد ہے۔",
        "ٹیکس: لسٹڈ شیئرز کا قلیل مدتی منافع 20%، طویل مدتی 12.5%۔ اَن لسٹڈ شیئرز کا قلیل مدتی منافع آپ کی آمدنی میں جڑ کر سلیب کی شرح پر۔ "
        "پھر سرچارج (surcharge)، ان منافعوں پر 15% تک محدود، اور 4% سیس (cess)۔"]),
          ("دھیان رکھیں", [
        "₹1.25 لاکھ، 2018 کا قاعدہ اور سرچارج کی 15% حد پرانے اور نئے، دونوں نظاموں میں ایک جیسے ہیں۔ نئے نظام میں 87A کی چھوٹ (rebate) "
        "ان منافعوں کا ٹیکس نہیں گھٹاتی۔",
        "مقیم شخص کی دیگر آمدنی بنیادی چھوٹ کی حد سے کم ہو، تو بچا حصہ پہلے منافع سے گھٹتا ہے۔",
        "ڈیمیٹ اکاؤنٹ کے شیئرز اسی ترتیب میں بکے مانے جاتے ہیں جس میں خریدے گئے (پہلے آیا، پہلے گیا)۔ کئی دن خریدے ہوں تو ہر کھیپ کی الگ قطار درج کریں۔",
        "وراثت یا تحفے میں ملے شیئرز: پچھلے مالک کی لاگت اور ان کے رکھنے کا وقت آپ کا گنا جاتا ہے۔",
        "انٹرا ڈے اور F&O کے سودے کاروبار کی آمدنی ہیں، کیپیٹل گین نہیں۔ 2026-27 سے کمپنی کا بائی بیک (buyback) بھی کیپیٹل گین ہے: اسے بائی بیک کی قیمت پر فروخت کی طرح درج کریں۔"])])

W = {
    "Jan": "جنوری", "Feb": "فروری", "Mar": "مارچ", "Apr": "اپریل", "Jun": "جون", "Jul": "جولائی", "Aug": "اگست",
    "Sep": "ستمبر", "Oct": "اکتوبر", "Nov": "نومبر", "Dec": "دسمبر",
    "the purchase date": "خریداری کی تاریخ", "the sale date": "فروخت کی تاریخ", "the quantity": "تعداد",
    "the buy price": "خرید کی قیمت", "the sell price": "فروخت کی قیمت",
    "long-term, 12.5% over ₹1.25 lakh": "طویل مدتی، ₹1.25 لاکھ سے اوپر 12.5%", "short-term, 20%": "قلیل مدتی، 20%",
    "long-term, 12.5%": "طویل مدتی، 12.5%", "short-term, slab rate": "قلیل مدتی، سلیب کی شرح",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "شیئرز کیسے ملے",
    "Did you buy the shares you sold, or inherit them?": "بیچے گئے شیئرز آپ نے خریدے تھے، یا وراثت میں ملے؟",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>خریدے تھے</b>: اپنی خریداری کی تاریخ اور قیمت درج کریں۔ <b>وراثت، تحفے یا وصیت سے ملے</b>: پچھلے مالک کی خریداری کی تاریخ اور لاگت درج کریں، "
        "کیونکہ ان کے رکھنے کا وقت اور لاگت آپ کے گنے جاتے ہیں۔",
    "Bought them": "خریدے تھے", "Inherited, or got by gift or will": "وراثت، تحفے یا وصیت سے ملے",
    "Your sales": "آپ کی فروخت", "Sale": "فروخت",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "بیچی گئی ہر خریداری کی ایک قطار۔ الگ الگ دن خریدے شیئرز بیچے؟ ہر دن کی ایک قطار شامل کریں۔",
    "Share name": "شیئر کا نام", "Optional, to tell the sales apart": "اختیاری، فروخت کو الگ پہچاننے کے لیے",
    "Kind of share": "شیئر کی قسم", "Listed share, bought and sold on an exchange": "لسٹڈ (listed) شیئر، ایکسچینج پر خریدا اور بیچا",
    "Listed share, STT not paid when you bought it": "لسٹڈ شیئر، خریدتے وقت STT ادا نہیں کیا", "Unlisted share": "اَن لسٹڈ (unlisted) شیئر",
    "Bought on": "خریدنے کی تاریخ", "Sold on": "بیچنے کی تاریخ", "Quantity": "تعداد", "Number of shares sold": "بیچے گئے شیئرز کی تعداد",
    "Buy price a share": "ہر شیئر کی خرید قیمت", "₹, without charges. 0 for bonus shares.": "₹، چارجز کے بغیر۔ بونس شیئرز کے لیے 0۔",
    "Sell price a share": "ہر شیئر کی فروخت قیمت", "₹, without charges": "₹، چارجز کے بغیر",
    "Charges and the 2018 price": "چارجز اور 2018 کی قیمت",
    "Charges when buying": "خریدتے وقت کے چارجز", "Brokerage, stamp duty, GST on them. Leave out STT.": "بروکریج، اسٹامپ ڈیوٹی، ان پر GST۔ STT نہ جوڑیں۔",
    "Charges when selling": "بیچتے وقت کے چارجز", "Brokerage, DP charges, GST on them. Leave out STT.": "بروکریج، DP چارجز، ان پر GST۔ STT نہ جوڑیں۔",
    "Price on 31 January 2018 a share": "31 جنوری 2018 کو ہر شیئر کی قیمت",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "صرف 1 فروری 2018 سے پہلے خریدے لسٹڈ شیئرز کے لیے: اس دن کی سب سے اونچی قیمت",
    "Add another sale": "ایک اور فروخت شامل کریں",
    "Your income": "آپ کی آمدنی", "Your other taxable income this year": "اس سال آپ کی دیگر قابلِ ٹیکس آمدنی",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "تنخواہ، سود، کرایہ وغیرہ، کٹوتیوں کے بعد، ان منافعوں کے بغیر۔ نہ ہو تو 0۔",
    "Tax regime": "ٹیکس نظام",     "Where you live for tax": "ٹیکس کے لیے آپ کی رہائشی حیثیت",
    "The rest of your year": "آپ کے سال کا باقی حصہ",
    "Other long-term gains on listed shares and equity funds this year": "اس سال لسٹڈ شیئرز اور ایکویٹی فنڈز کے دیگر طویل مدتی منافع",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "کہیں اور بیچے گئے۔ ₹1.25 لاکھ کی ٹیکس سے مستثنیٰ حد ان سب میں بٹتی ہے۔",
    "Other short-term gains on listed shares and equity funds this year": "اس سال لسٹڈ شیئرز اور ایکویٹی فنڈز کے دیگر قلیل مدتی منافع",
    "Taxed at 20%": "20% پر ٹیکس",
    "Long-term capital losses brought forward": "پچھلے سالوں سے آگے لایا گیا طویل مدتی کیپیٹل نقصان",
    "From returns for the last 8 years, filed on time": "پچھلے 8 سال کے وقت پر بھرے ریٹرن سے",
    "Short-term capital losses brought forward": "پچھلے سالوں سے آگے لایا گیا قلیل مدتی کیپیٹل نقصان",
    "Can meet any capital gain": "کسی بھی کیپیٹل گین سے گھٹ سکتا ہے",
    "Previous owner’s purchase date": "پچھلے مالک کی خریداری کی تاریخ", "Previous owner’s cost a share": "پچھلے مالک کی ہر شیئر کی لاگت",
    "Previous owner’s charges when buying": "پچھلے مالک کے خریدتے وقت کے چارجز",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "منافع اور ٹیکس دیکھنے کے لیے ایک فروخت شامل کریں۔",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ایک فروخت شامل کریں: خریدنے اور بیچنے کی تاریخیں، تعداد اور دونوں قیمتیں۔",
    "No tax": "کوئی ٹیکس نہیں", "<em>No tax</em> on these sales": "اس فروخت پر <em>کوئی ٹیکس نہیں</em>",
    "Losses cancel the gains.": "نقصان نے منافع کو برابر کر دیا۔",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "یہ منافع لسٹڈ شیئرز اور ایکویٹی فنڈز کے طویل مدتی منافع ہیں، سال کے ₹1.25 لاکھ کے اندر جو ٹیکس سے مستثنیٰ ہیں۔",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "آپ کی دیگر آمدنی اتنی کم ہے کہ بچی ہوئی بنیادی چھوٹ یا چھوٹ (rebate) ٹیکس کو ڈھانپ لیتی ہے۔",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "لسٹڈ شیئرز اور ایکویٹی فنڈز پر آپ کے طویل مدتی منافع ₹1.25 لاکھ کی مستثنیٰ حد کے اندر ہیں۔",
    "Held": "کتنا رکھا", "Taxed as": "ٹیکس کس طرح", "Cost": "لاگت", "Sale value less charges": "فروخت کی رقم، منہا چارجز", "Gain or loss": "منافع یا نقصان",
    "Short-term, listed shares (20%)": "قلیل مدتی، لسٹڈ شیئرز (20%)", "Short-term, unlisted shares (your slab rate)": "قلیل مدتی، اَن لسٹڈ شیئرز (آپ کی سلیب کی شرح)",
    "Long-term, listed shares": "طویل مدتی، لسٹڈ شیئرز", "Long-term, unlisted shares (12.5%)": "طویل مدتی، اَن لسٹڈ شیئرز (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "طویل مدتی، ₹1.25 لاکھ سے اوپر 12.5%", "Short-term, 20%": "قلیل مدتی، 20%",
    "Long-term, 12.5%": "طویل مدتی، 12.5%", "Short-term, slab rate": "قلیل مدتی، سلیب کی شرح",
    "Of which tax-free, up to ₹1.25 lakh a year": "اس میں ٹیکس سے مستثنیٰ، سال میں ₹1.25 لاکھ تک",
    "Your tax with these gains": "ان منافعوں کے ساتھ آپ کا ٹیکس", "Your tax without them": "ان کے بغیر آپ کا ٹیکس", "Extra tax": "اضافی ٹیکس",
    "Next steps:": "آگے کیا کریں:", "Gains can mean advance tax": "منافع پر پیشگی ٹیکس لگ سکتا ہے",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "کون سا ITR فارم؟ (قلیل مدتی منافع، یا ₹1.25 لاکھ سے اوپر کا طویل مدتی منافع ہو تو عام طور پر ITR-2)",
    "Got a broker statement?": "بروکر کا اسٹیٹمنٹ ہے؟",
    _NEXT_EN: _NEXT_UR,
    "Inherited or gifted.": "وراثت یا تحفہ۔", _INH: _INH_UR,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_UR.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“چارجز اور 2018 کی قیمت” میں 31 جنوری 2018 کی سب سے اونچی قیمت درج کریں؛ آپ کی لاگت بڑھ سکتی ہے، جس سے منافع گھٹتا ہے۔",
    "Other gains you entered": "آپ کے درج کیے دیگر منافع", "Losses set off": "نقصان کی ایڈجسٹمنٹ",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "قلیل مدتی نقصان کسی بھی منافع سے گھٹتا ہے، طویل مدتی نقصان صرف طویل مدتی منافع سے۔ آگے لائے گئے نقصان بھی ایسے ہی چلتے ہیں۔",
    "Tax-free long-term gains on listed shares and equity funds": "لسٹڈ شیئرز اور ایکویٹی فنڈز کے ٹیکس سے مستثنیٰ طویل مدتی منافع",
    "Tax on your income and these gains": "آپ کی آمدنی اور ان منافعوں پر ٹیکس",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "سلیب، خاص شرحیں، چھوٹ (rebate)، سرچارج (surcharge) اور سیس (cess)، سلیب کیلکولیٹر والے اسی حساب سے",
    "Less tax without them": "منہا: ان کے بغیر ٹیکس", "Your other income, and any other gains you entered": "آپ کی دیگر آمدنی، اور آپ کے درج کیے کوئی دیگر منافع",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (سکیورٹیز ٹرانزیکشن ٹیکس) منافع سے نہیں گھٹتا۔ قلیل مدتی منافع کے لیے فروخت پر STT ادا ہونا چاہیے؛ لسٹڈ شیئرز کے طویل مدتی منافع کے لیے "
        "خریداری پر بھی، حکومت کی نوٹیفائی کی گئی استثنیات کو چھوڑ کر۔ شرحیں 23 جولائی 2024 سے ہوئی فروخت کے لیے ہیں۔",
    "Bought": "خریدا", "Sold": "بیچا",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "فروخت $1"),
    (r"^Trade (\d+)$", "سودا $1"),
    (r"^Table: (.+) \(scrollable\)$", "جدول: $1 (اسکرول کریں)"),
    (r"^1 month$", "1 مہینہ"),
    (r"^(\d+) months?$", "$1 مہینے"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 اور $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 اور $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "فروخت $1 ابھی نہیں گنی گئی: $2 درج کریں۔"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "فروخت $1: فروخت کی تاریخ خریداری کی تاریخ سے پہلے ہے۔ دونوں تاریخیں جانچیں۔"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "فروخت $1، 23 جولائی 2024 سے پہلے کی ہے، جب آج کی کیپیٹل گین شرحیں شروع ہوئیں۔ یہ کیلکولیٹر اس تاریخ کو یا اس کے بعد کی فروخت کے لیے ہے۔"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "آپ کی فروخت الگ الگ ٹیکس سالوں میں ہے ($1)۔ ہر سال کی اپنی ₹1.25 لاکھ کی چھوٹ اور سلیب ہیں، اس لیے ایک وقت میں ایک سال کی فروخت درج کریں۔"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "اس فروخت پر ٹیکس: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> کا نقصان، اس لیے کوئی ٹیکس نہیں"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "یہ آپ کے $2 کے منافع کا $1 ہے۔"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 کا نقصان 8 سال آگے جاتا ہے، اگر آپ آخری تاریخ تک ریٹرن بھریں۔"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "یہ فروخت ٹیکس سال $1 کے بعد کی ہے؛ اعداد و شمار $2 کے سلیب سے ہیں۔"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>فروخت $1، 1 فروری 2018 سے پہلے خریدی گئی تھی۔</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "فروخت $1، 1 فروری 2018 سے پہلے خریدی گئی تھی۔"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>فروخت $1:</b> $2"),
    (r"^Sale (\d+):$", "فروخت $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 جنوری 2018 کی مالیت کی وجہ سے لاگت $1 سے بڑھ کر $2 ہو گئی ہے۔"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>فروخت $1 طویل مدتی ہونے سے $2 دن پیچھے ہے۔</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "فروخت $1 طویل مدتی ہونے سے $2 دن پیچھے ہے۔"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 کو یا اس کے بعد بیچتے، تو منافع پر 20% کی جگہ 12.5% ٹیکس لگتا۔"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1؛ لاگت $2۔ $3 رکھے: $4۔"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 فروخت$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 چارجز = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", "، منہا $1 چارجز"),
    (r"^, raised to " + A + r" for 31 January 2018$", "، 31 جنوری 2018 کے لیے بڑھ کر $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "طویل مدتی $1، قلیل مدتی $2۔ یہ انہی حدوں میں گنے جاتے ہیں۔"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "سال کے پہلے $1 (انکم ٹیکس ایکٹ، 2025 کی دفعہ 198؛ پہلے 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 میں میری شیئر فروخت پر ٹیکس: $3 کے منافع پر $2۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "لسٹڈ مانا گیا",
    "Regime and residence":
        "نظام اور رہائش",
    "New, resident":
        "نیا، مقیم",
    "Inherited, a gift?":
        "وراثت میں ملا، یا تحفہ؟",
})
