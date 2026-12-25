"""Kashmiri page ks/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.ks.ui import SHORT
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
    name="پروپرائیٹر، فرم یا کمپنی: ٹیکسُک مقابلہٕ",
    title=f"پروپرائیٹر، فرم یا کمپنی: ٹیکسُک مقابلہٕ، {Y} | {C.SITE_NAME}",
    desc=f"اَکی کاروبٲری مُنافعس پؠٹھ {Y} ہُنٛد انکم ٹیکس ؤچھِو: کُنُے مالِک، شراکت فرم یا LLP، تہٕ پرائیویٹ کمپنی بٔنِتھ، مالکن ہٕنٛز پونٛسہٕ کڈنُک ٹیکس شٲمِل کٔرِتھ۔",
    blurb="اَکی کاروبٲری مُنافعس پؠٹھ کُنُے مالِک، شراکت فرم یا LLP، تہٕ لۄکٕٹ پرائیویٹ کمپنی ہُنٛد ٹیکس، مالکن ہٕنٛز پونٛسہٕ کڈنُک ٹیکس شٲمِل کٔرِتھ۔",
    h1="پروپرائیٹر، فرم یا کمپنی: ٹیکسُک مقابلہٕ",
    lede=f"اَکِس ؤرِیُک کاروبٲری مُنافع درج کٔرِو۔ ٹیکس ؤری {Y} ہُنٛد ٹیکس ؤچھِو: اگر توٚہۍ امہِ پانہٕ کُنُے مالِک (sole proprietor) بٔنِتھ چلٲوِو، شراکت فرم یا LLP بٔنِتھ، یا لۄکٕٹ پرائیویٹ کمپنی بٔنِتھ، مالکن ہٕنٛز پونٛسہٕ کڈنس پؠٹھ لگن وول ٹیکس شٲمِل کٔرِتھ۔ صرف ٹیکس چھُ گٔنٛزرنہٕ آمُت، پرٛتھ ڈھانچہٕ کِس باقی خرچس نہٕ۔",
    small="یہِ چھےٚ معلومات، مشورٕ نہٕ؛ انکم ٹیکس محکمہٕ یا کانٛہہ سرکٲری اِدارٕ نہٕ۔ صرف انکم ٹیکس چھُ گٔنٛزرنہٕ آمُت: پابندی (compliance)، آڈٹ، حساب کتاب تہٕ ذمہٕ داری (liability) نہٕ۔ پرٛتھ مالِک چھُ رہائشی فرد مانِتھ، برابر حصن تہٕ اَکی ہِشہِ باقی آمدنی سٟتۍ، تہٕ پرٛتھ مالِک چھُ سستہٕ نظام ژاران۔ کاروبارُک ڈھانچہٕ ژارنہٕ یا بدلاونہٕ برونٛہہ مِلِو چارٹرڈ اکاؤنٹنٹس سٟتۍ۔ " + SHORT,
    secs=[("پرٛتھ ڈھانچُک حساب کِتھٕ پٲٹھۍ گژھان چھُ", [
        "کُنُے مالِک: سورُے مُنافع چھُ تُہٕنٛز کاروبٲری آمدنی، سستہٕ نظامس منٛز تُہٕنٛدٮ۪ن سلیب شرحن پؠٹھ۔ اگر ٹرن اوور اندازٕ ٹیکس سکیمس (presumptive scheme) منٛز یِوان آسہِ تہٕ امیُک مُنافع (ٹرن اوورُک 6% یا 8%، پیشہٕ چہِ آمدنی ہُنٛد 50%) تُہٕنٛدِ اصل مُنافعہٕ کھوتہٕ کم آسہِ، تیٚلہِ چھُ سُہ عدد تہِ ہاونہٕ یِوان۔",
        f"فرم یا LLP: فرم چھےٚ سرمایہِ پؠٹھ سوٗد ({R['intMax']}% تام) تہٕ کٲم کرن وٲلٮ۪ن شراکت دارن ہٕنٛز تنخواہ سیکشن 35(e) کِس حدس تام کم کران: بُک پرافِٹ کِس گۄڈنِکِس {_inr(R['slab'])} پؠٹھ {_inr(R['floor'])} یا {R['pct1']}%، یُس زیادٕ آسہِ، تہٕ باقی ہُنٛد {R['pct2']}%۔ فرم چھےٚ باقی رقمہِ پؠٹھ {_FIRM_R} (تہٕ سیس) بَران؛ شراکت دار چھِ تنخواہ تہٕ سوٗدس پؠٹھ پنٕنٮ۪ن سلیب شرحن پؠٹھ بَران (سیکشن 26(2)(g))؛ مُنافعس منٛز تِہُنٛد حصہٕ چھُ ٹیکس فری (Schedule III، نمبر 2)۔",
        f"کمپنی: کمپنی چھےٚ ڈائریکٹرن ہٕنٛز تنخواہ کم کران تہٕ باقی پؠٹھ سیکشن 200 تحت {_C2_R} (سیس تہٕ سرچارج سٟتۍ {_C2_ALL}) بَران، یا عام شرح، اگر کم آسہِ۔ امہِ ہٕنٛدِ ٹیکسہٕ پتہٕ بچمُت پونٛسہٕ چھُ ڈِوِڈینڈ (dividend) بٔنِتھ بٲگرنہٕ یِوان یا کمپنی منٛز روزان۔ ڈائریکٹر چھِ تنخواہ (سٹینڈرڈ کٹوتی پتہٕ) تہٕ ڈِوِڈینڈس پؠٹھ پنٕنٮ۪ن سلیب شرحن پؠٹھ ٹیکس بَران۔ اگر توٚہۍ تنخواہ درج کٔرِو نہٕ، تیٚلہِ چھُ تنخواہ بغٲر پؠٹھٕ پوٗرٕ مُنافعس تام، 1% قدمن منٛز پرٛتھ بٲگرٕ آزماونہٕ یِوان۔",
        "مقابلہٕ: کُل رقم چھےٚ کاروبارس پؠٹھ ٹیکس تہٕ امہِ کِنۍ مالکن پؠٹھ لگمُت اِضٲفی ٹیکس۔ کمپنی منٛز تھوٚومُت پونٛسہٕ چھُ صرف اَکہِ لٹہِ ٹیکس بوٚرمُت، امہِ کِنۍ چھُ سُہ الگ ہاونہٕ یِوان: بٲگرنہٕ پؠٹھ لگہِ بیٚیہ ٹیکس۔"]),
          ("بیٚیہ کیاہ زانُن", [
        "یہِ چھُ صرف انکم ٹیکسُک مقابلہٕ۔ رجسٹریشن، کمپنی یا LLP ہٕنٛز ؤرِیہِ ہٕنٛز فائلنگ تہٕ آڈٹ، حساب کتابٕچ فیس، GST تہٕ LLP یا کمپنی پؠٹھٕ مِلنہٕ وٲلۍ محدود ذمہٕ داری چھےٚ نہٕ یَتھ منٛز، تہٕ اکثر چھےٚ یِمہٕ ٹیکسہٕ کِس فرقہٕ کھوتہٕ زیادٕ اہم۔",
        f"کمپنی چھےٚ نہٕ ہمیشہ سستہٕ: {_C2_ALL} ہٕنٛز شرح چھےٚ صرف کمپنی منٛز تھوٚومتِس پونٛسس پؠٹھ۔ ڈِوِڈینڈ بٔنِتھ بٲگرنہٕ پؠٹھ چھُ شیئر ہولڈر امہِ پؠٹھ دوبارٕ سلیب شرحہِ پؠٹھ ٹیکس بَران (سیکشن 92(2)(a))۔",
        "شیئر ہولڈر ڈائریکٹرٕ سٕنٛز تنخواہ گژھہِ کٲمہِ مطٲبق مناسب آسٕنۍ۔ رِشتہٕ دارس دِتمٕژ اداییگی اگر اسیسنگ آفیسرس زیادٕ باسہِ تیٚلہِ چھےٚ نہٕ یہِ کم گژھان (سیکشن 36(2)، پرون 40A(2))۔",
        "سیکشن 200 ہُنٛد اختیار اَکہِ لٹہِ ہیٚنہٕ پتہٕ چھُنہٕ واپس گژھان، تہٕ کمپنی چھےٚ امہِ خٲطرٕ زیادٕ تر خاص کٹوتیہٕ ترٛاوان۔ فرم تہٕ کمپنی ہٕنٛدۍ شرحہٕ چھِ فائنانس ایکٹ، 2026 پؠٹھٕ۔",
        "LLP پؠٹھ چھُ انکم ٹیکس فرمہِ ہِشہِ پٲٹھۍ لگان۔ کاروبارٕچ اندازٕ ٹیکس سکیم چھےٚ نہٕ LLP خٲطرٕ؛ یہِ کیلکولیٹر چھُ سۄ صرف کُنِس مالکس خٲطرٕ ہاوان۔",
        "صرف ٹیکسہٕ خٲطرٕ مَہ بدلٲوِو ڈھانچہٕ: بدلاونُک پنُن خرچ تہٕ ٹیکس نتیجہٕ چھِ۔ یہِ مانِو گۄڈنِچ نظر تہٕ عدد نِیِو چارٹرڈ اکاؤنٹنٹس نِش۔"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Kashmiri)
    "Sole proprietor": "کُنُے مالِک", "Sole proprietor (presumptive)": "کُنُے مالِک (اندازٕ)",
    "Firm or LLP": "فرم یا LLP", "Private company": "پرائیویٹ کمپنی",
    "sole proprietor": "کُنُے مالِک", "sole proprietor (presumptive)": "کُنُے مالِک (اندازٕ)",
    "firm or LLP": "فرم یا LLP", "firm or llp": "فرم یا LLP", "private company": "پرائیویٹ کمپنی",
    "Receipts": "آمدنی (receipts)",
    " with surcharge and marginal relief": " سرچارج تہٕ مارجنل رِلیف سٟتۍ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "کاروبار", "Profit a year, before paying the owners": "ؤرِیس مُنافع، مالکن دِنہٕ برونٛہہ",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "آمدنی منٛزٕ کاروبٲری خرچ کم کٔرِتھ، مالکن کانٛہہ تنخواہ، شراکت دارن ہٕنٛز اُجرت یا سوٗد دِنہٕ برونٛہہ",
    "How many owners": "کوٚتؠن مالِک",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "فرمس منٛز کٲم کرن وٲلۍ شراکت دار، یا کمپنی منٛز شیئرن ہٕنٛدۍ مالِک ڈائریکٹر۔ کُنِس مالِک وٲلِس کاروبارس چھُ ہمیشہ اَکھ۔",
    "Each owner’s own position": "پرٛتھ مالکٕچ پنٕنۍ حالت", "Each owner’s other income": "پرٛتھ مالکٕچ باقی آمدنی",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "سوٗد، 30% کٹوتی پتہٕ کرایہٕ تہٕ باقی۔ پرٛتھ مالکس خٲطرٕ اَکُے مانِتھ",
    "Each owner’s deductions, old regime only": "پرٛتھ مالکٕچ کٹوتیہٕ، صرف پرون نظام",
    "Presumptive tax for the sole proprietor": "کُنِس مالکس خٲطرٕ اندازٕ ٹیکس",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "اختیٲری: اندازٕ ٹیکس سکیم (presumptive scheme) وُچھنہٕ خٲطرٕ (پرون 44AD تہٕ 44ADA)",
    "What the business does": "کاروبار کیاہ کران چھُ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "پیشہٕ: لِسٹس منٛز درج، یِتھہٕ ڈاکٹر، وکیل، انجینئر، آرکیٹیکٹ، اکاؤنٹنٹ تہٕ تکنیکی کنسلٹنٹ",
    "Turnover or gross receipts": "ٹرن اوور یا کُل آمدنی", "Of which received in cash": "امہِ منٛزٕ نقدٕ مِلمُت",
    "The firm or LLP": "فرم یا LLP", "Optional: partners’ pay and interest": "اختیٲری: شراکت دارن ہٕنٛز اُجرت تہٕ سوٗد",
    "Pay to working partners, all of them": "کٲم کرن وٲلٮ۪ن شراکت دارن ہٕنٛز اُجرت، سارِنی ہٕنٛز",
    "Leave blank to use the most the firm can deduct": "فرم یوٗت زیادٕ کھوتہٕ زیادٕ کم کٔرِتھ ہیٚکہِ، سُہ ورتاونہٕ خٲطرٕ ترٛٲوِو خٲلی",
    "Partners’ capital, all of them": "شراکت دارن ہُنٛد سرمایہٕ، سارِنی ہُنٛد", "For interest on capital": "سرمایہِ پؠٹھ سوٗدہٕ خٲطرٕ",
    "Interest on capital, % a year": "سرمایہِ پؠٹھ سوٗد، ؤرِیس %",
    "The company": "کمپنی", "Optional: salary, dividend or keep it in": "اختیٲری: تنخواہ، ڈِوِڈینڈ یا اَندر تھاوُن",
    "Salary to directors, all of them, a year": "ڈائریکٹرن تنخواہ، سارِنی، ؤرِیس",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "تنخواہ تہٕ ڈِوِڈینڈُک پرٛتھ بٲگرٕ آزماونہٕ تہٕ کم کھوتہٕ کم ٹیکس وول ورتاونہٕ خٲطرٕ ترٛٲوِو خٲلی",
    "Profit left after the company’s tax": "کمپنی ہٕنٛدِ ٹیکسہٕ پتہٕ بچمُت مُنافع",
    "Paid out as dividend": "ڈِوِڈینڈ بٔنِتھ دِتمُت", "Kept in the company": "کمپنی منٛز تھوٚومُت",
    "Partner salary and interest a firm can deduct": "شراکت دارن ہٕنٛز تنخواہ تہٕ سوٗد یُس فرم کم کٔرِتھ ہیٚکہِ",
    "Presumptive tax calculator": "اندازٕ ٹیکس کیلکولیٹر", "Dividend tax calculator": "ڈِوِڈینڈ ٹیکس کیلکولیٹر",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "اَکِس ؤرِیُک کاروبٲری مُنافع درج کٔرِو، مالکن دِنہٕ برونٛہہ۔ یہِ چھُ مُنافعس پؠٹھ ٹیکسُک مقابلہٕ کران، امہِ کِنۍ درج کٔرِو صِفرٕ کھوتہٕ زیادٕ عدد۔",
    "Sole proprietor": "کُنُے مالِک", "Firm or LLP": "فرم یا LLP", "Private company": "پرائیویٹ کمپنی",
    "Business income": "کاروبٲری آمدنی", "Money with you": "تُہٕنٛدِس اَتھس منٛز پونٛسہٕ",
    "Firm’s tax": "فرمُک ٹیکس", "Partners’ tax": "شراکت دارن ہُنٛد ٹیکس", "Money with partners": "شراکت دارن نِش پونٛسہٕ",
    "Company’s tax": "کمپنی ہُنٛد ٹیکس", "Directors’ tax": "ڈائریکٹرن ہُنٛد ٹیکس", "Money with directors": "ڈائریکٹرن نِش پونٛسہٕ",
    "Profit": "مُنافع", "Owners": "مالِک",
    "Sole proprietor, on actual profit": "کُنُے مالِک، اصل مُنافعس پؠٹھ", "Sole proprietor, presumptive": "کُنُے مالِک، اندازٕ",
    "Firm or LLP, firm and partners together": "فرم یا LLP، فرم تہٕ شراکت دار اَکہِ وَٹہٕ",
    "Private company, company and directors together": "پرائیویٹ کمپنی، کمپنی تہٕ ڈائریکٹر اَکہِ وَٹہٕ",
    "Kept in the company, taxed once": "کمپنی منٛز تھوٚومُت، اَکہِ لٹہِ ٹیکس",
    "Your turnover is less than your profit. Check the two figures.": "تُہُنٛد ٹرن اوور چھُ تُہٕنٛدِ مُنافعہٕ کھوتہٕ کم۔ دۄشوٕنی عدد جانٛچِو۔",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>اَکِس مالکس سٟتۍ چھےٚ نہٕ فرم۔</b> شراکتس چھِ کم از کم زٕ شراکت دار ضروری۔ امہِ وُچھنہٕ خٲطرٕ درج کٔرِو 2 یا زیادٕ مالِک۔",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "صرف انکم ٹیکس چھُ گٔنٛزرنہٕ آمُت۔ رجسٹریشن، ؤرِیہِ ہٕنٛز فائلنگ، آڈٹ، حساب کتابٕچ فیس، GST تہٕ ذمہٕ داری چھےٚ نہٕ گٔنٛزرنہٕ آمٕژ، تہٕ اکثر چھےٚ یِمے انتخاب کران۔",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "یہِ چھےٚ معلومات، مشورٕ نہٕ؛ انکم ٹیکس محکمہٕ نہٕ۔ شرحہٕ: فائنانس ایکٹ، 2026 تہٕ انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 200۔",
    "Sole proprietor: business income": "کُنُے مالِک: کاروبٲری آمدنی", "The whole profit, taxed to one owner": "سورُے مُنافع، اَکِس مالکس پؠٹھ ٹیکس",
    "Sole proprietor: tax": "کُنُے مالِک: ٹیکس",
    "Sole proprietor, presumptive: profit taken": "کُنُے مالِک، اندازٕ: ہیوٚتمُت مُنافع",
    "6% of receipts by bank or UPI, 8% of cash": "بینک یا UPI ذٔریعہٕ آمدنی ہُنٛد 6%، نقدُک 8%",
    "50% of gross receipts": "کُل آمدنی ہُنٛد 50%", "Sole proprietor, presumptive: tax": "کُنُے مالِک، اندازٕ: ٹیکس",
    "Firm: interest on capital": "فرم: سرمایہِ پؠٹھ سوٗد", "Firm: book profit": "فرم: بُک پرافِٹ", "Profit less interest": "مُنافع منٛزٕ سوٗد کم کٔرِتھ",
    "Firm: limit on partners’ pay": "فرم: شراکت دارن ہٕنٛزِ اُجرتہِ ہٕنٛز حد", "Firm: partners’ pay deducted": "فرم: کم کٔرمٕژ شراکت دارن ہٕنٛز اُجرت",
    "The most it can deduct, up to the book profit": "یوٗت زیادٕ کھوتہٕ زیادٕ کم ہیٚکہِ گٔژِتھ، بُک پرافِٹس تام",
    "What you entered, up to the limit": "یُس توٚہۍ درج کوٚر، حدس تام", "Firm: taxable profit": "فرم: ٹیکس لایق مُنافع",
    "Book profit less partners’ pay": "بُک پرافِٹ منٛزٕ شراکت دارن ہٕنٛز اُجرت کم کٔرِتھ", "Firm: tax": "فرم: ٹیکس",
    "Partners: tax on pay and interest": "شراکت دار: اُجرت تہٕ سوٗدس پؠٹھ ٹیکس", "Partners: share of profit": "شراکت دار: مُنافعس منٛز حصہٕ",
    "Tax-free in their hands": "تِہٕنٛدِس اَتھس منٛز ٹیکس فری",
    "Company: directors’ salary": "کمپنی: ڈائریکٹرن ہٕنٛز تنخواہ", "The split with the least tax, of every 1% step": "پرٛتھ 1% قدمس منٛزٕ کم کھوتہٕ کم ٹیکس وول بٲگرٕ",
    "What you entered": "یُس توٚہۍ درج کوٚر", "Company: taxable profit": "کمپنی: ٹیکس لایق مُنافع", "Profit less salary": "مُنافع منٛزٕ تنخواہ کم کٔرِتھ",
    "Company: tax": "کمپنی: ٹیکس", "Normal rate with cess": "سیس سٟتۍ عام شرح",
    "Company: tax at the normal rate, for comparison": "کمپنی: عام شرحہِ پؠٹھ ٹیکس، مقابلہٕ خٲطرٕ",
    "Company: profit kept after its tax": "کمپنی: ٹیکسہٕ پتہٕ تھوٚومُت مُنافع", "Not paid out this year": "یِمہِ ؤرِیہِ دِنہٕ آمُت نہٕ",
    "Company: dividend paid out": "کمپنی: دِتمُت ڈِوِڈینڈ", "All the profit left after its tax": "ٹیکسہٕ پتہٕ بچمُت سورُے مُنافع",
    "Directors: tax on salary and dividend": "ڈائریکٹر: تنخواہ تہٕ ڈِوِڈینڈس پؠٹھ ٹیکس",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 مارٕچ $1 پؠٹھ عمر"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "سورُے، ٹیکس ؤری $1 خٲطرٕ"),
    (r"^The firm can deduct up to (\d+)% simple$", "فرم ہیٚکہِ $1% سادٕ تام کم کٔرِتھ"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "$1 چھُ کم کھوتہٕ کم ٹیکس بَران: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 بٔنِتھ ٹیکس: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$2 کھوتہٕ ؤرِیس $1 کم، $3 مُنافعس پؠٹھ۔"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>اندازٕ ٹیکس چھُنہٕ کھلہٕ۔</b> $2 ہُنٛد $1 چھُ سکیمہِ ہٕنٛزِ $3 حدِ کھوتہٕ زیادٕ۔"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>اندازٕ ٹیکس چھُنہٕ یتیٚن فایدٕ دِوان۔</b> سکیم چھےٚ تُہُنٛد مُنافع کم از کم $1 مانان، یُس تُہٕنٛدِ $2 کھوتہٕ زیادٕ چھُ۔ کم ظٲہِر کرنہٕ خٲطرٕ چھِ حساب کِتابٕچ کتابہٕ، تہٕ شاید آڈٹ ضروری۔"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>کمپنی چھےٚ $1 تھاوان۔</b> امیُک ٹیکس چھُ وۄنۍ تام $2، مگر یَتھ پونٛسس پؠٹھ چھُ صرف اَکہِ لٹہِ ٹیکس لوٚگمُت: ییٚلہِ یہِ ڈِوِڈینڈ بٔنِتھ دِنہٕ یِیہ، شیئر ہولڈر بَرن امہِ پؠٹھ پنٕنٮ۪ن سلیب شرحن پؠٹھ ٹیکس۔ امہِ کِنۍ چھےٚ نہٕ کمپنی یتیٚن درجس منٛز۔"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ڈائریکٹرن ہٕنٛز تنخواہ گژھہِ مناسب آسٕنۍ۔</b> پرٛتھ اَکِس $1 چھُ کٹوتی لایق مانِتھ؛ اگر اسیسنگ آفیسرس رِشتہٕ دارس دِتمٕژ اُجرت کٲمہِ کھوتہٕ زیادٕ باسہِ، تیٚلہِ چھُ زیادٕ حصہٕ نہٕ مانِنہٕ یِوان (سیکشن 36(2))۔"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "کُنِس مالِک وٲلِس کاروبارس چھُ اَکھ مالِک، امہِ کِنۍ چھُ امیُک عدد سورُے مُنافع اَکِس انسانس پؠٹھ ٹیکس۔ فرم یا کمپنی سٟتۍ فرقُک کیہہ حصہٕ چھُ مُنافع $1 مالکن منٛز بٲگرنہٕ کِنۍ۔"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "سرمایہِ پؠٹھ $1 سوٗد چھُ مُنافعہٕ کھوتہٕ زیادٕ؛ صرف $2 چھُ دِتمُت مانِنہٕ آمُت۔"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "ؤرِیس $1% کھوتہٕ زیادٕ سوٗد ہیٚکہِ نہٕ فرم کم کٔرِتھ، امہِ کِنۍ چھُ $2% ورتاونہٕ آمُت۔"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "شراکت دارن ہٕنٛز اُجرت $1 چھےٚ $2 حدِ کھوتہٕ زیادٕ: فرم چھےٚ $3 کم کران، تہٕ باقی پؠٹھ چھُ فرمس منٛز ٹیکس۔"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "شراکت دارن ہٕنٛزِ اُجرتہِ پتہٕ چھُ فرمس $1 نُقصان: یِمہِ ؤرِیہِ امہِ پؠٹھ ٹیکس نہٕ؛ نُقصان ہیٚکہِ برونٛہہ نِنہٕ یِتھ۔"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 تنخواہ چھےٚ مُنافعہٕ کھوتہٕ زیادٕ؛ $2 چھُ ورتاونہٕ آمُت، امہِ کِنۍ چھُنہٕ کمپنی ہُنٛد کانٛہہ ٹیکس لایق مُنافع۔"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "سلیب شرحہٕ، $1، صرف باقی آمدنی ہٕنٛدِ ٹیکسہٕ پؠٹھ"),
    (r"^Slab rates, " + _RG + r"$", "سلیب شرحہٕ، $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 یا بُک پرافِٹُک $2%، یُس زیادٕ آسہِ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 یا $3 ہُنٛد $2%، یُس زیادٕ آسہِ، تہٕ باقی ہُنٛد $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2، سیس سٟتۍ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (پرٛتھ اَکِس $3 پؠٹھ ٹیکس، $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "سیکشن 200: $1% فلیٹ $2% سرچارج تہٕ سیس سٟتۍ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 تام ٹرن اوور خٲطرٕ $1%، سیس سٟتۍ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (پرٛتھ اَکھ $3 تنخواہ، $4 ڈِوِڈینڈ، $5)"),
]
