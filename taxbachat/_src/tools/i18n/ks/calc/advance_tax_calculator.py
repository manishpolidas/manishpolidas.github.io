"""Kashmiri page ks/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ks.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="اؠڈوانس ٹیکس کیلکولیٹر",
    title=f"اؠڈوانس ٹیکس کیلکولیٹر کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="ؤرِیُک ٹیکس درج کٔرِو تہٕ ؤچھِو اؠڈوانس ٹیکسُک (advance tax) پرٛتھ قسط کر تہٕ کوٗتاہ بَرُن چھُ، تہٕ دیر گژھنہٕ پؠٹھ 234C ہُنٛد سوٗد کوٗتاہ بنہِ۔",
    blurb="اؠڈوانس ٹیکسُک پرٛتھ قسط، امہِ ہٕنٛز تٲریخ تہٕ دیر گژھنہٕ پؠٹھ سوٗد۔",
    h1="اؠڈوانس ٹیکس کیلکولیٹر",
    lede="ؤرِیُک پنُن ٹیکس درج کٔرِو، یا آمدنی پؠٹھٕ کڈِو، تہٕ ؤچھِو اؠڈوانس ٹیکسُک پرٛتھ قسط کر تہٕ کوٗتاہ بَرُن چھُ، وۄنۍ تام کوٗتاہ بوٚرمُت چھُ، تہٕ دیر گژھنہٕ پؠٹھ سوٗد کوٗتاہ بنہِ۔",
    small="یہِ چھُ مانان زِ ؤرِیہِ کِس ٹیکسُک تُہُنٛد اَندازٕ چھُ صحیح؛ آمدنی بدلیہِ تیٚلہِ کٔرِو دوبارٕ حساب تہٕ بدلٲوِو یِنہٕ وٲلۍ قسط۔ " + SHORT,
    secs=[("قسطہٕ تہٕ تٲریخہٕ", [
        "یٕمن TDS تہٕ TCS پتہٕ ؤرِیُک ٹیکس ₹10,000 یا زیادٕ بنہِ، تِمن چھُ اؠڈوانس ٹیکس بَرُن۔",
        "قسطہٕ چھےٚ 15 جوٗن (15%)، 15 ستمبر (45%)، 15 دسمبر (75%) تہٕ 15 مارٕچ (100%) تام۔",
        "60 ؤری یا امہِ کھوتہٕ بٔڈۍ رہائشی یٕمن کانٛہہ کاروبارُک آمدنی نہٕ آسہِ، تِمن چھُنہٕ اؠڈوانس ٹیکس بَرُن۔",
        "اندازٕ (presumptive) آمدنی وٲلۍ ہیٚکن پوٗرٕ اؠڈوانس ٹیکس 15 مارٕچ تام اَکہِ لٹہِ بٔرِتھ۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "اِنکم ٹیکسٕکِس ای فائلنگ پورٹلس پؠٹھ کھولِو e-Pay Tax۔",
    "Pay, then keep the challan: you enter it in your return.":
        "بَرِو، پتہٕ تھٲوِو چالان: یہِ چھُ توٚہہِ رِٹَرنس منٛز دِیُن۔",
    "300, self-assessment tax":
        "300، سیلف اسیسمنٹ ٹیکس (self-assessment tax)",
    "100, advance tax":
        "100، اؠڈوانس ٹیکس (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 کِتھہٕ پٲٹھۍ بَرُن"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "چالان ITNS 280N، ٹیکس ؤری $1 تہٕ مائنر ہیڈ (minor head) $2 ژٲرِو۔"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "چالان ITNS 280N، ٹیکس ؤری $1 تہٕ مائنر ہیڈ (minor head) $2 ژٲرِو۔ سوٗد $3 جمع کٔرِو: کُل $4۔"),
]
