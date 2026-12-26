"""Urdu page ur/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="بقایا کرائے پر ٹیکس".format(P=_P, K=_K),
    title="بقایا کرائے پر ٹیکس کیلکولیٹر (دفعہ 23، پرانی 25A)، اردو میں".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="کرایہ دار سے پرانا بقایا کرایہ یا ڈوبا ہوا کرایہ واپس ملا؟ سیدھی {P} کٹوتی کے بعد قابلِ ٹیکس {K} حصہ اور دونوں نظاموں میں اضافی ٹیکس دیکھیں۔".format(P=_P, K=_K),
    blurb="پرانا بقایا یا ڈوبا ہوا کرایہ واپس ملا؟ {P} گھٹا کر قابلِ ٹیکس حصہ اور ہر نظام میں اضافی ٹیکس دیکھیں۔".format(P=_P, K=_K),
    h1="بقایا کرائے پر ٹیکس کیلکولیٹر".format(P=_P, K=_K),
    lede="ان مالک مکانوں کے لیے جنہیں پرانا کرایہ دیر سے ملتا ہے: کرایہ بڑھنے یا جھگڑے کے بعد کا بقایا، یا وہ کرایہ جسے ڈوبا ہوا مان کر چھوڑ دیا تھا اور بعد میں وصول ہوا۔ رقم اور اپنی دوسری آمدنی درج کریں، اور دیکھیں کہ کتنے پر ٹیکس لگے گا اور ہر نظام میں کتنا اضافی ٹیکس بنے گا۔".format(P=_P, K=_K),
    small="جس ٹیکس سال میں پیسہ ملا اسی سال اس رقم پر ٹیکس لگتا ہے، مکان کی جائیداد سے آمدنی کے طور پر، سیدھی {P} کٹوتی کے بعد (دفعہ 23)۔ اضافی ٹیکس اس رقم کے ساتھ اور اس کے بغیر آپ کے ٹیکس کا فرق ہے، ریبیٹ، سرچارج اور سیس سمیت۔".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("حساب کیسے ہوتا ہے", [
            "بقایا کرایہ، یا بعد میں وصول ہوا ڈوبا ہوا کرایہ، اس ٹیکس سال کی آمدنی ہے جس میں پیسہ ملا، نہ کہ اس سال کی جس کا کرایہ تھا (انکم ٹیکس ایکٹ، 2025 کی دفعہ 23(1)، پرانی 25A)۔".format(P=_P, K=_K),
            "کسی بل کے بغیر {P} گھٹتا ہے (دفعہ 23(3))؛ اس کے علاوہ کچھ نہیں گھٹتا، نہ قرض کا سود، نہ میونسپل ٹیکس۔ باقی {K} پر آپ کی سلیب شرحوں سے ٹیکس لگتا ہے۔".format(P=_P, K=_K),
            "جائیداد اب آپ کی نہ ہو تب بھی ٹیکس آپ پر ہی ہے (دفعہ 23(2))۔ {P} کٹوتی نئے نظام میں بھی ملتی ہے: دفعہ 202(2) اسے نہیں ہٹاتی۔".format(P=_P, K=_K),
        ]),
        ("یہ دیکھ لیں", [
            "نہ ملا کرایہ اس سال کی آمدنی سے تبھی باہر رہتا ہے جب انکم ٹیکس قواعد، 2026 کے قاعدہ 21 کی شرطیں پوری ہوں: کرایہ داری اصلی ہو، کرایہ دار جگہ چھوڑ چکا ہو یا اسے نکالنے کے قدم اٹھائے گئے ہوں، اور وصولی کے لیے قانونی قدم اٹھائے گئے ہوں یا بے فائدہ ہوں۔ جس کرائے پر تب ٹیکس لگ چکا، اسے دوبارہ نہ گنیں۔".format(P=_P, K=_K),
            "یہ رقم اپنے ریٹرن کے Schedule HP میں دکھائیں، اور کرایہ دار کی ادائیگی کے ریکارڈ اور عدالت یا سمجھوتے کے کاغذات رکھیں۔".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "دیر سے ملا کرایہ",
    "Arrears of rent received":
        "ملا ہوا بقایا کرایہ",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "پچھلی مدت کا کرایہ جو کرایہ دار نے دیر سے دیا، جیسے کرایہ بڑھنے کے بعد کا بقایا",
    "Unpaid rent recovered":
        "وصول ہوا ڈوبا ہوا کرایہ",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "وہ کرایہ جسے کسی پچھلے سال کی آمدنی سے ڈوبا ہوا مان کر چھوڑا تھا اور اب واپس ملا",
    "Do you still own the property?":
        "کیا جائیداد اب بھی آپ کی ہے؟",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "بیچ دی یا تحفے میں دے دی؟ تب بھی اس رقم پر ٹیکس آپ پر ہی لگے گا۔",
    "Tax on rent received late":
        "دیر سے ملے کرائے پر ٹیکس",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ٹیکس دیکھنے کے لیے ملا ہوا بقایا یا ڈوبا ہوا کرایہ درج کریں۔",
    "Tax on this year’s rent":
        "اس سال کے کرائے پر ٹیکس",
    "With this rent, your tax for the year is the same in both regimes.":
        "اس کرائے کے ساتھ، سال کا آپ کا ٹیکس دونوں نظاموں میں برابر ہے۔",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "جائیداد اب آپ کی نہیں، پھر بھی یہ رقم آپ کی ہی آمدنی ہے (دفعہ 23(2))۔",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "اس رقم سے اور کچھ نہیں گھٹتا: نہ قرض کا سود، نہ میونسپل ٹیکس۔",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ڈوبا ہوا کرایہ یہاں تبھی گنیں جب وہ قاعدہ 21 کے تحت کسی پچھلے سال کی آمدنی سے باہر رکھا گیا ہو۔ اگر تب اس پر ٹیکس لگ چکا تھا تو دوبارہ نہ گنیں۔",
    "Received":
        "ملا",
    "Arrears and unpaid rent recovered":
        "بقایا اور وصول ہوا ڈوبا ہوا کرایہ",
    "Section 23(3), no bills needed":
        "دفعہ 23(3)، بل کی ضرورت نہیں",
    "Taxed as income from house property":
        "مکان کی جائیداد سے آمدنی کے طور پر قابلِ ٹیکس",
    "Extra tax, new regime":
        "اضافی ٹیکس، نیا نظام",
    "Extra tax, old regime":
        "اضافی ٹیکس، پرانا نظام",
    "Without this rent":
        "اس کرائے کے بغیر",
    "With this rent":
        "اس کرائے کے ساتھ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 گھٹائیں"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "مکان کی جائیداد سے آمدنی کے طور پر قابلِ ٹیکس: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ٹیکس سال $2 میں $1 ملے، $3 گھٹا کر (دفعہ 23(3))۔ اضافی ٹیکس: نئے نظام میں $4، پرانے نظام میں $5۔"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "اس کرائے کے ساتھ، سال کا آپ کا ٹیکس نئے نظام میں $1 کم ہے۔"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "اس کرائے کے ساتھ، سال کا آپ کا ٹیکس پرانے نظام میں $1 کم ہے۔"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "انکم ٹیکس ایکٹ، 2025 کی دفعہ 23 اس رقم پر اس ٹیکس سال میں ٹیکس لگاتی ہے جس میں یہ ملی، مکان کی جائیداد سے آمدنی کے طور پر، سیدھی $1 کٹوتی کے بعد۔"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "انکم ٹیکس ایکٹ، 2025 کی دفعہ 23 اس رقم پر اس ٹیکس سال میں ٹیکس لگاتی ہے جس میں یہ ملی، مکان کی جائیداد سے آمدنی کے طور پر، سیدھی $1 کٹوتی کے بعد۔ 2026-27 سے پہلے کے ٹیکس سال کے لیے یہی قاعدہ انکم ٹیکس ایکٹ، 1961 کی دفعہ 25A میں ہے۔"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ٹیکس سال $1 کی آپ کی آمدنی میں جوڑا گیا"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "اس کے ساتھ ٹیکس $1، بغیر $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "دیر سے ملا کرایہ $1، ٹیکس سال $2: $4 گھٹا کر $3 پر ٹیکس۔ اضافی ٹیکس $5 (نیا نظام)، $6 (پرانا نظام)۔"),
]
