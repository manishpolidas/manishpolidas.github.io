"""Urdu page hi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ur.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="انکم ٹیکس کیلکولیٹر",
    title=f"انکم ٹیکس کیلکولیٹر اردو میں، {Y} | {C.SITE_NAME}",
    desc="تنخواہ اور دیگر آمدنی درج کریں: پرانے اور نئے، دونوں نظاموں میں آپ کا ٹیکس، کون سا سستا ہے اور TDS کے بعد کتنا ادا کرنا باقی ہے۔",
    blurb="ہر طرح کی آمدنی سے دونوں نظاموں میں آپ کا ٹیکس، اور ابھی کتنا ادا کرنا باقی ہے۔",
    h1="انکم ٹیکس کیلکولیٹر",
    lede="اپنی تنخواہ اور باقی آمدنی درج کریں، اور سال کا ٹیکس نئے اور پرانے نظام میں ساتھ ساتھ دیکھیں: کون سا سستا ہے، کیوں، اور TDS کے بعد ابھی کتنا ادا کرنا باقی ہے۔ 2023-24 سے 2026-27 تک کے لیے۔",
    small="ایک فرد کے لیے، پورے سال کے اعداد و شمار کے ساتھ۔ کیپیٹل گین اس سال کے نقصانات کے بعد کے ہیں۔ تاخیر سے ادائیگی کا سود، آگے لے جائے گئے نقصانات اور زرعی آمدنی شامل نہیں ہیں۔ " + SHORT,
    secs=[("یہ کیسے کام کرتا ہے", [
        "آپ کے درج کیے اعداد و شمار سے ٹیکس دونوں نظاموں میں الگ الگ نکلتا ہے، اور جس میں کم ہو وہ سب سے اوپر دکھتا ہے۔",
        "نئے نظام میں ₹75,000 کی معیاری کٹوتی اور ₹12 لاکھ تک کی قابلِ ٹیکس آمدنی پر چھوٹ (rebate) ملتی ہے؛ HRA اور 80C جیسی زیادہ تر کٹوتیاں نہیں ملتیں۔",
        "پرانے نظام میں HRA، 80C، 80D اور ہوم لون کا سود جیسی کٹوتیاں ملتی ہیں۔",
        "نیچے کے حساب میں ہر قدم دکھتا ہے، تاکہ آپ اپنے Form 16 سے ملان کر سکیں۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "اگر آجر اسے 12 مہینوں میں بانٹے، تو ہر مہینے تقریباً اتنا TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "اگر آجر اسے 12 مہینوں میں بانٹے، تو ہر مہینے تقریباً اتنا TDS (اور آپ نے انہیں بتایا ہے کہ آپ پرانا نظام چاہتے ہیں)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "آپ کی عمر 60 یا زیادہ ہے، آپ غیر مقیم ہیں، یا کوئی اور سال چاہیے، تو کھولیں",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "اپنی شیئرز کی فروخت سے نکالیں",
    "Use this in the income tax calculator":
        "اسے انکم ٹیکس کیلکولیٹر میں استعمال کریں",
    "Filled in from the other calculator.":
        "دوسرے کیلکولیٹر سے بھرا گیا۔",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "اس خانے میں پہلے سے ایک عدد تھا، اس لیے ہم نے اسے رہنے دیا۔ یہ منافع خود جوڑیں:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 واپس پانے کے لیے $1 تک ریٹرن بھریں۔"),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "اب اور کچھ ادا نہیں کرنا۔ $1 تک ریٹرن بھریں۔"),
]
