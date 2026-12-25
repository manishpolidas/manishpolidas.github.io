"""Urdu page hi/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RS
from tools.partner_pay import RULE as R

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        s = ",".join(g) + "," + t
    return "₹" + s


_d = entity()
_E, _CESS = _d["E"], _d["cess"]
_F, _C, _C2 = _E["firm"], _E["company"], _E["company200"]
_FIRM_R, _C2_R = _pc(_F["rate"]), _pc(_C2["rate"])
_C2_ALL = _pc(round(_C2["rate"] * (1 + _C2["sur"][0][1]) * (1 + _CESS), 6))

PAGE = dict(
    name="پروپرائٹر، فرم یا کمپنی: ٹیکس کا موازنہ",
    title=f"پروپرائٹر، فرم یا کمپنی: ٹیکس کا موازنہ، {Y} | {C.SITE_NAME}",
    desc=f"ایک ہی کاروباری منافع پر {Y} کا انکم ٹیکس دیکھیں: اکیلے مالک، شراکتی فرم یا LLP، اور نجی کمپنی کے طور پر، مالکان کے "
         "پیسہ نکالنے کا ٹیکس ملا کر۔",
    blurb="ایک ہی کاروباری منافع پر اکیلے مالک، شراکتی فرم یا LLP، اور چھوٹی نجی کمپنی کا ٹیکس، مالکان کے پیسہ نکالنے کے ٹیکس سمیت۔",
    h1="پروپرائٹر، فرم یا کمپنی: ٹیکس کا موازنہ",
    lede=f"ایک سال کا کاروباری منافع درج کریں۔ ٹیکس سال {Y} کا ٹیکس دیکھیں: اگر آپ اسے خود اکیلے مالک (sole proprietor) کے طور پر چلائیں، "
         "شراکتی فرم یا LLP کے طور پر، یا چھوٹی نجی کمپنی کے طور پر، مالکان کے پیسہ نکالنے پر لگنے والا ٹیکس ملا کر۔ صرف ٹیکس "
         "گنا گیا ہے، ہر ڈھانچے کے دیگر اخراجات نہیں۔",
    small="یہ معلومات ہے، مشورہ نہیں؛ یہ انکم ٹیکس محکمہ یا کوئی سرکاری ادارہ نہیں۔ صرف انکم ٹیکس گنا گیا ہے: تعمیلی اخراجات، آڈٹ، حساب کتاب اور "
          "ذمہ داری (liability) نہیں۔ ہر مالک مقیم فرد مانا گیا ہے، برابر حصوں اور ایک جیسی دیگر آمدنی کے ساتھ، اور ہر مالک سستا "
          "نظام چنتا ہے۔ کاروبار کا ڈھانچہ چننے یا بدلنے سے پہلے چارٹرڈ اکاؤنٹنٹ سے ملیں۔ " + SHORT,
    secs=[("ہر ڈھانچے کا حساب کیسے لگتا ہے", [
        "اکیلا مالک: پورا منافع آپ کی کاروباری آمدنی ہے، سستے نظام میں آپ کی سلیب شرحوں پر۔ ٹرن اوور تخمینی ٹیکس اسکیم "
        "(presumptive scheme) میں آتا ہو اور اس کا منافع (ٹرن اوور کا 6% یا 8%، پیشے کی وصولیوں کا 50%) آپ کے اصل منافع سے کم "
        "ہو، تو وہ عدد بھی دکھایا جاتا ہے۔",
        f"فرم یا LLP: فرم سرمائے پر سود ({R['intMax']}% تک) اور کام کرنے والے شراکت داروں کی تنخواہ دفعہ 35(e) کی حد تک گھٹاتی ہے: "
        f"بک پرافٹ کے پہلے {_inr(R['slab'])} پر {_inr(R['floor'])} یا {R['pct1']}%، جو زیادہ ہو، اور باقی کا {R['pct2']}%۔ "
        f"فرم بچی رقم پر {_FIRM_R} (اور سیس) ادا کرتی ہے؛ شراکت دار تنخواہ اور سود پر اپنی سلیب شرحوں پر (دفعہ 26(2)(g))؛ منافع میں "
        "ان کا حصہ ٹیکس سے مستثنیٰ ہے (شیڈول III، نمبر 2)۔",
        f"کمپنی: کمپنی ڈائریکٹروں کی تنخواہ گھٹاتی ہے اور باقی پر دفعہ 200 کے تحت {_C2_R} (سیس اور سرچارج ملا کر {_C2_ALL}) ادا کرتی ہے، یا "
        "عام شرح، اگر کم ہو۔ اس کے ٹیکس کے بعد بچا پیسہ ڈیویڈنڈ (dividend) کے طور پر بٹتا ہے یا کمپنی میں رہتا ہے۔ ڈائریکٹر تنخواہ "
        "(معیاری کٹوتی کے بعد) اور ڈیویڈنڈ پر اپنی سلیب شرحوں پر ٹیکس ادا کرتے ہیں۔ آپ تنخواہ درج نہ کریں تو بغیر تنخواہ سے پورے منافع تک، 1% کے "
        "قدموں میں ہر تقسیم آزمائی جاتی ہے۔",
        "موازنہ: کل رقم کاروبار پر ٹیکس اور اس کی وجہ سے مالکان پر لگا اضافی ٹیکس ہے۔ کمپنی میں رکھا پیسہ صرف ایک بار ٹیکس ادا کر چکا ہے، "
        "اس لیے اسے الگ دکھایا جاتا ہے: بانٹنے پر اور ٹیکس لگے گا۔"]),
          ("اور کیا جانیں", [
        "یہ صرف انکم ٹیکس کا موازنہ ہے۔ رجسٹریشن، کمپنی یا LLP کی سالانہ فائلنگ اور آڈٹ، حساب کتاب کی فیس، GST اور LLP یا کمپنی سے "
        "ملنے والی محدود ذمہ داری اس میں نہیں ہیں، اور اکثر ٹیکس کے فرق سے زیادہ اہم ہوتی ہیں۔",
        f"کمپنی ہمیشہ سستی نہیں: {_C2_ALL} کی شرح صرف کمپنی میں رکھے پیسے پر ہے۔ ڈیویڈنڈ کے طور پر بانٹنے پر شیئر ہولڈر اس پر پھر "
        "سلیب کی شرح سے ٹیکس ادا کرتا ہے (دفعہ 92(2)(a))۔",
        "شیئر ہولڈر ڈائریکٹر کی تنخواہ کام کے حساب سے مناسب ہونی چاہیے۔ متعلقہ شخص کو دی گئی ادائیگی اسیسنگ آفیسر کو زیادہ لگے تو "
        "وہ نہیں گھٹتی (دفعہ 36(2)، پرانی 40A(2))۔",
        "دفعہ 200 کا اختیار ایک بار لینے کے بعد واپس نہیں ہوتا، اور کمپنی اس کے لیے زیادہ تر خاص کٹوتیاں چھوڑتی ہے۔ فرم اور کمپنی "
        "کی شرحیں فائنانس ایکٹ، 2026 سے ہیں۔",
        "LLP پر انکم ٹیکس فرم کی طرح ہی لگتا ہے۔ کاروبار کی تخمینی ٹیکس اسکیم LLP کے لیے نہیں ہے؛ یہ کیلکولیٹر اسے صرف اکیلے مالک "
        "کے لیے دکھاتا ہے۔",
        "صرف ٹیکس کے لیے ڈھانچہ نہ بدلیں: بدلنے کے اپنے اخراجات اور ٹیکس کے نتائج ہیں۔ اسے پہلی نظر مانیں اور اعداد و شمار چارٹرڈ اکاؤنٹنٹ کے "
        "پاس لے جائیں۔"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Urdu)
    "Sole proprietor": "اکیلے مالک (sole proprietor)", "Sole proprietor (presumptive)": "اکیلے مالک (تخمینی ٹیکس)",
    "Firm or LLP": "فرم یا LLP", "Private company": "نجی کمپنی",
    "sole proprietor": "اکیلے مالک", "sole proprietor (presumptive)": "اکیلے مالک (تخمینی ٹیکس)",
    "firm or LLP": "فرم یا LLP", "firm or llp": "فرم یا LLP", "private company": "نجی کمپنی",
    "Receipts": "وصولیاں",
    " with surcharge and marginal relief": " سرچارج (surcharge) اور مارجنل ریلیف کے ساتھ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "کاروبار", "Profit a year, before paying the owners": "سال کا منافع، مالکان کو ادائیگی سے پہلے",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "وصولیاں منہا کاروباری اخراجات، مالکان کو کسی تنخواہ، شراکت داروں کی ادائیگی یا سود سے پہلے",
    "How many owners": "کتنے مالک",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "فرم میں کام کرنے والے شراکت دار، یا کمپنی کے شیئر رکھنے والے ڈائریکٹر۔ اکیلے مالک کا کاروبار ہمیشہ ایک کا ہوتا ہے۔",
    "Each owner’s own position": "ہر مالک کی اپنی صورتِ حال", "Each owner’s other income": "ہر مالک کی دیگر آمدنی",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "سود، 30% کٹوتی کے بعد کرایہ وغیرہ۔ ہر مالک کے لیے ایک جیسی مانی گئی",
    "Each owner’s deductions, old regime only": "ہر مالک کی کٹوتیاں، صرف پرانے نظام میں",
    "Presumptive tax for the sole proprietor": "اکیلے مالک کے لیے تخمینی ٹیکس (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "اختیاری: تخمینی ٹیکس اسکیم دیکھنے کے لیے (پرانی 44AD اور 44ADA)",
    "What the business does": "کاروبار کیا کرتا ہے",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "پیشہ: فہرست والے پیشے، جیسے ڈاکٹر، وکیل، انجینئر، آرکیٹیکٹ، اکاؤنٹنٹ اور تکنیکی مشیر",
    "Turnover or gross receipts": "ٹرن اوور یا کل وصولیاں", "Of which received in cash": "اس میں نقد ملا",
    "The firm or LLP": "فرم یا LLP", "Optional: partners’ pay and interest": "اختیاری: شراکت داروں کی ادائیگی اور سود",
    "Pay to working partners, all of them": "کام کرنے والے تمام شراکت داروں کی ادائیگی",
    "Leave blank to use the most the firm can deduct": "فرم زیادہ سے زیادہ جتنا گھٹا سکتی ہے، وہ لینے کے لیے خالی چھوڑیں",
    "Partners’ capital, all of them": "تمام شراکت داروں کا سرمایہ", "For interest on capital": "سرمائے پر سود کے لیے",
    "Interest on capital, % a year": "سرمائے پر سود، % سالانہ",
    "The company": "کمپنی", "Optional: salary, dividend or keep it in": "اختیاری: تنخواہ، ڈیویڈنڈ یا کمپنی میں ہی رکھیں",
    "Salary to directors, all of them, a year": "تمام ڈائریکٹروں کی تنخواہ، سالانہ",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "تنخواہ اور ڈیویڈنڈ کی ہر تقسیم آزما کر سب سے کم ٹیکس والی لینے کے لیے خالی چھوڑیں",
    "Profit left after the company’s tax": "کمپنی کے ٹیکس کے بعد بچا منافع",
    "Paid out as dividend": "ڈیویڈنڈ (dividend) کے طور پر بانٹا", "Kept in the company": "کمپنی میں رکھا",
    "Partner salary and interest a firm can deduct": "فرم کتنی شراکت دار تنخواہ اور سود گھٹا سکتی ہے",
    "Presumptive tax calculator": "تخمینی ٹیکس کیلکولیٹر", "Dividend tax calculator": "ڈیویڈنڈ ٹیکس کیلکولیٹر",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "مالکان کو ادائیگی سے پہلے، سال کا کاروباری منافع درج کریں۔ یہ منافع پر ٹیکس کا موازنہ کرتا ہے، اس لیے صفر سے زیادہ رقم درج کریں۔",
    "Sole proprietor": "اکیلا مالک", "Firm or LLP": "فرم یا LLP", "Private company": "نجی کمپنی",
    "Business income": "کاروبار کی آمدنی", "Money with you": "آپ کے پاس پیسہ",
    "Firm’s tax": "فرم کا ٹیکس", "Partners’ tax": "شراکت داروں کا ٹیکس", "Money with partners": "شراکت داروں کے پاس پیسہ",
    "Company’s tax": "کمپنی کا ٹیکس", "Directors’ tax": "ڈائریکٹروں کا ٹیکس", "Money with directors": "ڈائریکٹروں کے پاس پیسہ",
    "Profit": "منافع", "Owners": "مالکان",
    "Sole proprietor, on actual profit": "اکیلا مالک، اصل منافع پر", "Sole proprietor, presumptive": "اکیلا مالک، تخمینی ٹیکس",
    "Firm or LLP, firm and partners together": "فرم یا LLP، فرم اور شراکت دار ملا کر",
    "Private company, company and directors together": "نجی کمپنی، کمپنی اور ڈائریکٹر ملا کر",
    "Kept in the company, taxed once": "کمپنی میں رکھا، ایک بار ٹیکس لگا",
    "Your turnover is less than your profit. Check the two figures.": "آپ کا ٹرن اوور آپ کے منافع سے کم ہے۔ دونوں اعداد جانچیں۔",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ایک مالک کی فرم نہیں ہوتی۔</b> شراکت میں کم از کم دو شراکت دار چاہئیں۔ اسے دیکھنے کے لیے 2 یا زیادہ مالک درج کریں۔",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "صرف انکم ٹیکس گنا گیا ہے۔ رجسٹریشن، سالانہ فائلنگ، آڈٹ، حساب کتاب کی فیس، GST اور ذمہ داری نہیں گنے گئے، اور اکثر وہی فیصلہ طے کرتے ہیں۔",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "یہ معلومات ہے، مشورہ نہیں؛ یہ انکم ٹیکس محکمہ نہیں ہے۔ شرحیں: فائنانس ایکٹ، 2026 اور انکم ٹیکس ایکٹ، 2025 کی دفعہ 200۔",
    "Sole proprietor: business income": "اکیلا مالک: کاروبار کی آمدنی", "The whole profit, taxed to one owner": "پورا منافع، ایک مالک پر ٹیکس",
    "Sole proprietor: tax": "اکیلا مالک: ٹیکس",
    "Sole proprietor, presumptive: profit taken": "اکیلا مالک، تخمینی ٹیکس: مانا گیا منافع",
    "6% of receipts by bank or UPI, 8% of cash": "بینک یا UPI سے ملی وصولیوں کا 6%، نقد کا 8%",
    "50% of gross receipts": "کل وصولیوں کا 50%", "Sole proprietor, presumptive: tax": "اکیلا مالک، تخمینی ٹیکس: ٹیکس",
    "Firm: interest on capital": "فرم: سرمائے پر سود", "Firm: book profit": "فرم: بک پرافٹ", "Profit less interest": "منافع منہا سود",
    "Firm: limit on partners’ pay": "فرم: شراکت داروں کی ادائیگی کی حد", "Firm: partners’ pay deducted": "فرم: گھٹائی گئی شراکت داروں کی ادائیگی",
    "The most it can deduct, up to the book profit": "زیادہ سے زیادہ جتنا گھٹا سکتی ہے، بک پرافٹ تک",
    "What you entered, up to the limit": "جو آپ نے درج کیا، حد تک", "Firm: taxable profit": "فرم: قابلِ ٹیکس منافع",
    "Book profit less partners’ pay": "بک پرافٹ منہا شراکت داروں کی ادائیگی", "Firm: tax": "فرم: ٹیکس",
    "Partners: tax on pay and interest": "شراکت دار: ادائیگی اور سود پر ٹیکس", "Partners: share of profit": "شراکت دار: منافع میں حصہ",
    "Tax-free in their hands": "ان کے ہاتھ میں ٹیکس سے مستثنیٰ",
    "Company: directors’ salary": "کمپنی: ڈائریکٹروں کی تنخواہ", "The split with the least tax, of every 1% step": "1% کے ہر قدم میں سے سب سے کم ٹیکس والی تقسیم",
    "What you entered": "جو آپ نے درج کیا", "Company: taxable profit": "کمپنی: قابلِ ٹیکس منافع", "Profit less salary": "منافع منہا تنخواہ",
    "Company: tax": "کمپنی: ٹیکس", "Normal rate with cess": "عام شرح، سیس سمیت",
    "Company: tax at the normal rate, for comparison": "کمپنی: عام شرح پر ٹیکس، موازنے کے لیے",
    "Company: profit kept after its tax": "کمپنی: ٹیکس کے بعد رکھا منافع", "Not paid out this year": "اس سال نہیں بانٹا",
    "Company: dividend paid out": "کمپنی: بانٹا گیا ڈیویڈنڈ", "All the profit left after its tax": "کمپنی کے ٹیکس کے بعد بچا سارا منافع",
    "Directors: tax on salary and dividend": "ڈائریکٹر: تنخواہ اور ڈیویڈنڈ پر ٹیکس",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 مارچ $1 کو عمر"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "پورا، ٹیکس سال $1 کے لیے"),
    (r"^The firm can deduct up to (\d+)% simple$", "فرم $1% تک سادہ سود گھٹا سکتی ہے"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "سب سے کم ٹیکس $1 کے طور پر: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 کے طور پر ٹیکس: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 کے منافع پر، $2 سے سال میں $1 کم۔"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>تخمینی ٹیکس اسکیم نہیں ملتی۔</b> $2 کا $1 اسکیم کی $3 کی حد سے زیادہ ہے۔"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>یہاں تخمینی ٹیکس سے فائدہ نہیں۔</b> اسکیم آپ کا منافع کم از کم $1 مانتی ہے، جو آپ کے $2 سے زیادہ ہے۔ اس سے کم دکھانے کے لیے "
     "حساب کتاب کی کتابیں (books of account) چاہئیں، اور شاید آڈٹ بھی۔"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>کمپنی $1 اپنے پاس رکھتی ہے۔</b> اب تک اس کا ٹیکس $2 ہے، لیکن اس پیسے پر صرف ایک بار ٹیکس لگا ہے: ڈیویڈنڈ کے طور پر بانٹنے پر شیئر ہولڈر "
     "اس پر اپنی سلیب شرحوں سے ٹیکس ادا کریں گے۔ اس لیے یہاں کمپنی کو درجہ بندی میں نہیں رکھا گیا۔"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ڈائریکٹروں کی تنخواہ مناسب ہونی چاہیے۔</b> ہر ایک کا $1 قابلِ کٹوتی مانا گیا ہے؛ اسیسنگ آفیسر (Assessing Officer) کو متعلقہ شخص "
     "کی ادائیگی کام کے حساب سے زیادہ لگے، تو زائد حصہ نہیں گھٹتا (دفعہ 36(2))۔"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "اکیلے مالک کا کاروبار ایک شخص کا ہوتا ہے، اس لیے اس کا عدد پورے منافع پر ایک شخص کا ٹیکس ہے۔ فرم یا کمپنی سے فرق کا ایک حصہ "
     "منافع کا $1 مالکان میں بٹنا ہے۔"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "سرمائے پر $1 کا سود منافع سے زیادہ ہے؛ صرف $2 دیا ہوا مانا گیا ہے۔"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "سال میں $1% سے اوپر کا سود فرم نہیں گھٹا سکتی، اس لیے $2% لیا گیا ہے۔"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "شراکت داروں کی $1 کی ادائیگی $2 کی حد سے زیادہ ہے: فرم $3 گھٹاتی ہے، اور باقی پر فرم میں ٹیکس لگتا ہے۔"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "شراکت داروں کی ادائیگی کے بعد فرم کو $1 کا نقصان ہے: اس سال اس پر کوئی ٹیکس نہیں؛ نقصان آگے لے جایا جا سکتا ہے۔"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 کی تنخواہ منافع سے زیادہ ہے؛ $2 لیا گیا ہے، اس لیے کمپنی کا کوئی قابلِ ٹیکس منافع نہیں۔"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "سلیب کی شرحیں، $1، صرف دیگر آمدنی پر ٹیکس کے اوپر"),
    (r"^Slab rates, " + _RG + r"$", "سلیب کی شرحیں، $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 یا بک پرافٹ کا $2%، جو زیادہ ہو"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 یا $3 کا $2%، جو زیادہ ہو، اور باقی کا $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2، سیس سمیت"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ہر ایک پر $3 کا ٹیکس، $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "دفعہ 200: $1%، $2% کے یکمشت سرچارج اور سیس کے ساتھ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 تک کے ٹرن اوور پر $1%، سیس سمیت"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ہر ایک: تنخواہ $3، ڈیویڈنڈ $4، $5)"),
]
