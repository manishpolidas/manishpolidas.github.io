"""Kashmiri page ks/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="بقایا کرایہٕ پؠٹھ ٹیکس".format(P=_P, K=_K),
    title="بقایا کرایہٕ پؠٹھ ٹیکس کیلکولیٹر (سیکشن 23، پرون 25A)، کٲشرِس منٛز".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="کرایہ دار سٕنٛدِ نِشہِ پرون بقایا کرایہٕ یا ڈوٗبمُت کرایہٕ واپس مولُک؟ سیدٕ {P} کٹوتی پتہٕ ٹیکس لایق {K} حصہٕ تہٕ دۄشوٕنی نظامن منٛز اِضٲفی ٹیکس وُچھِو۔".format(P=_P, K=_K),
    blurb="پرون بقایا یا ڈوٗبمُت کرایہٕ واپس مولُک؟ {P} کم کٔرِتھ ٹیکس لایق حصہٕ تہٕ پرٛتھ نظامس منٛز اِضٲفی ٹیکس وُچھِو۔".format(P=_P, K=_K),
    h1="بقایا کرایہٕ پؠٹھ ٹیکس کیلکولیٹر".format(P=_P, K=_K),
    lede="تِمن مالکِ مکانن خٲطرٕ یِمن پرون کرایہٕ چیر سان میلان چھُ: کرایہٕ بڑنہٕ یا جھگڑٕ پتہٕ بقایا، یا سُہ کرایہٕ یُس ڈوٗبمُت مٲنِتھ ترٛوومُت اوس تہٕ پتہٕ وصول گوو۔ رقم تہٕ پنٕنۍ باقی آمدنی دِیُت، تہٕ وُچھِو زِ کوتاہس پؠٹھ ٹیکس لگِ تہٕ پرٛتھ نظامس منٛز کوتاہ اِضٲفی ٹیکس بنِ۔".format(P=_P, K=_K),
    small="یَتھ ٹیکس ؤری منٛز پونٛسہٕ مۆلۍ، تَتھۍ ؤری چھُ یَتھ رقمِ پؠٹھ ٹیکس لگان، گرٕ جایدادِ پؠٹھٕ آمدنی ہِشہِ، سیدٕ {P} کٹوتی پتہٕ (سیکشن 23)۔ اِضٲفی ٹیکس چھُ یَتھ رقمِ سان تہٕ بغٲر تُہٕنٛدِس ٹیکسس منٛز فرق، ریبیٹ، سرچارج تہٕ سیس شٲمل کٔرِتھ۔".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("حساب کِتھ پٲٹھۍ گژھان چھُ", [
            "بقایا کرایہٕ، یا پتہٕ وصول گومُت ڈوٗبمُت کرایہٕ، چھُ تَتھ ٹیکس ؤرِچ آمدنی یَتھ منٛز پونٛسہٕ مۆلۍ، نہٕ تَتھ ؤرِچ یَمِچ کرایہٕ اوس (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 23(1)، پرون 25A)۔".format(P=_P, K=_K),
            "کانٛہہ بِل بغٲر چھُ {P} کم گژھان (سیکشن 23(3))؛ امہِ علاوٕ چھُنہٕ کینٛہہ کم گژھان، نہٕ قرضُک سوٗد، نہٕ میونسپل ٹیکس۔ باقی {K} پؠٹھ چھُ تُہٕنٛدۍ سلیب شرحن سان ٹیکس لگان۔".format(P=_P, K=_K),
            "جایداد اگر وۅنۍ تُہٕنٛز آسہِ نہٕ، تیٚلہِ تہِ چھُ ٹیکس تۄہۍ پؠٹھے (سیکشن 23(2))۔ {P} کٹوتی چھےٚ نوِس نظامس منٛز تہِ میلان: سیکشن 202(2) چھُنہٕ یہِ ہٹاوان۔".format(P=_P, K=_K),
        ]),
        ("یہِ وُچھِو", [
            "یُس کرایہٕ مولُنہٕ، سُہ چھُ تَتھ ؤرِچ آمدنی منٛزٕ تیٚلی نیبر روزان ییٚلہِ انکم ٹیکس رولز، 2026 کِس رول 21 کۍ شرط پوٗرۍ سپدن: پزٕ کرایہ داری، کرایہ دارن ترٛوو جاے یا تَس کڈنہٕ خٲطرٕ قدم تُلۍ، تہٕ وصولی خٲطرٕ قٲنوٗنی قدم تُلۍ یا تِم بےٚ فایدٕ۔ یَتھ کرایس پؠٹھ تیٚلی ٹیکس لوٚگ، سُہ مَہ گٔنِو دوبارٕ۔".format(P=_P, K=_K),
            "یہِ رقم ہٲوِو پنٕنِس ریٹرنس کِس Schedule HP منٛز، تہٕ کرایہ دارٕ سٕنٛدۍ ادایگی ہٕنٛد ریکارڈ تہٕ عدالت یا سمجھوتہٕ چہِ کاغذ تھٲوِو۔".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "چیر سان مولمُت کرایہٕ",
    "Arrears of rent received":
        "مولمُت بقایا کرایہٕ",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "برونٛہہ کِس وقتُک کرایہٕ یُس کرایہ دارن چیر سان دیُت، مثلاً کرایہٕ بڑنہٕ پتہٕ بقایا",
    "Unpaid rent recovered":
        "وصول گومُت ڈوٗبمُت کرایہٕ",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "سُہ کرایہٕ یُس کُنہِ برونٛہِمہِ ؤری کہِ آمدنی منٛزٕ ڈوٗبمُت مٲنِتھ ترٛوومُت اوس تہٕ وۅنۍ واپس مولُک",
    "Do you still own the property?":
        "کیاہ جایداد چھےٚ وۅنۍ تہِ تُہٕنٛز؟",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "کٔنِتھ یا تحفس منٛز دِتھ؟ تیٚلہِ تہِ چھُ یَتھ رقمِ پؠٹھ ٹیکس تۄہۍ پؠٹھے لگُن۔",
    "Tax on rent received late":
        "چیر سان مولمتِس کرایس پؠٹھ ٹیکس",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ٹیکس وُچھنہٕ خٲطرٕ مولمُت بقایا یا ڈوٗبمُت کرایہٕ دِیُت۔",
    "Tax on this year’s rent":
        "یَتھ ؤری کِس کرایس پؠٹھ ٹیکس",
    "With this rent, your tax for the year is the same in both regimes.":
        "یَتھ کرایس سان، ؤرِیُک تُہٕنٛد ٹیکس چھُ دۄشوٕنی نظامن منٛز برابر۔",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "جایداد چھےٚنہٕ وۅنۍ تُہٕنٛز، پھِر تہِ چھےٚ یہِ رقم تُہٕنٛزٕے آمدنی (سیکشن 23(2))۔",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "یَتھ رقمِ منٛزٕ چھُنہٕ باقی کینٛہہ کم گژھان: نہٕ قرضُک سوٗد، نہٕ میونسپل ٹیکس۔",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ڈوٗبمُت کرایہٕ گٔنِو یتھ تیٚلی ییٚلہِ سُہ رول 21 تحت کُنہِ برونٛہِمہِ ؤری کہِ آمدنی منٛزٕ نیبر تھوومُت اوس۔ اگر تیٚلی تَتھ پؠٹھ ٹیکس لوٚگمُت اوس، تیٚلہِ مَہ گٔنِو دوبارٕ۔",
    "Received":
        "مولُک",
    "Arrears and unpaid rent recovered":
        "بقایا تہٕ وصول گومُت ڈوٗبمُت کرایہٕ",
    "Section 23(3), no bills needed":
        "سیکشن 23(3)، بِلچ ضرورت نہٕ",
    "Taxed as income from house property":
        "گرٕ جایدادِ پؠٹھٕ آمدنی ہِشہِ ٹیکس لایق",
    "Extra tax, new regime":
        "اِضٲفی ٹیکس، نوٚو نظام",
    "Extra tax, old regime":
        "اِضٲفی ٹیکس، پرون نظام",
    "Without this rent":
        "یَتھ کرایس بغٲر",
    "With this rent":
        "یَتھ کرایس سان",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 کم کٔرِو"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "گرٕ جایدادِ پؠٹھٕ آمدنی ہِشہِ ٹیکس لایق: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ٹیکس ؤری $2 منٛز $1 مۆلۍ، $3 کم کٔرِتھ (سیکشن 23(3))۔ اِضٲفی ٹیکس: نوِس نظامس منٛز $4، پرانِس نظامس منٛز $5۔"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "یَتھ کرایس سان، ؤرِیُک تُہٕنٛد ٹیکس چھُ نوِس نظامس منٛز $1 کم۔"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "یَتھ کرایس سان، ؤرِیُک تُہٕنٛد ٹیکس چھُ پرانِس نظامس منٛز $1 کم۔"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 23 چھُ یَتھ رقمِ پؠٹھ تَتھ ٹیکس ؤری منٛز ٹیکس لاگان یَتھ منٛز یہِ میٖج، گرٕ جایدادِ پؠٹھٕ آمدنی ہِشہِ، سیدٕ $1 کٹوتی پتہٕ۔"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 23 چھُ یَتھ رقمِ پؠٹھ تَتھ ٹیکس ؤری منٛز ٹیکس لاگان یَتھ منٛز یہِ میٖج، گرٕ جایدادِ پؠٹھٕ آمدنی ہِشہِ، سیدٕ $1 کٹوتی پتہٕ۔ 2026-27 برونٛہہ کِس ٹیکس ؤری خٲطرٕ چھُ یہی قاعدٕ انکم ٹیکس ایکٹ، 1961 کِس سیکشن 25A منٛز۔"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ٹیکس ؤری $1 کِس تُہٕنٛدِس آمدنی منٛز جوڑنہٕ آمُت"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "امہِ سان ٹیکس $1، بغٲر $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "چیر سان مولمُت کرایہٕ $1، ٹیکس ؤری $2: $4 کم کٔرِتھ $3 پؠٹھ ٹیکس۔ اِضٲفی ٹیکس $5 (نوٚو نظام)، $6 (پرون نظام)۔"),
]
