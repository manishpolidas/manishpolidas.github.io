"""Urdu page hi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ur.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ہاتھ میں آنے والی تنخواہ",
    title=f"اِن ہینڈ سیلری کیلکولیٹر اردو میں، {Y} | {C.SITE_NAME}",
    desc="سالانہ CTC درج کریں اور دیکھیں کہ PF، پیشہ ورانہ ٹیکس اور انکم ٹیکس کٹنے کے بعد ہر مہینے بینک اکاؤنٹ میں کتنا آئے گا، دونوں ٹیکس نظاموں میں۔",
    blurb="سالانہ CTC سے ہر مہینے ہاتھ میں آنے والی تنخواہ، دونوں ٹیکس نظاموں میں۔",
    h1="اِن ہینڈ سیلری کیلکولیٹر",
    lede="اپنا سالانہ CTC درج کریں، اور دیکھیں کہ PF، پیشہ ورانہ ٹیکس اور انکم ٹیکس کٹنے کے بعد ہر مہینے آپ کے بینک اکاؤنٹ میں کتنا آئے گا، نئے اور پرانے، دونوں نظاموں میں۔",
    small="آپ کا ٹیکس سال کے ٹیکس کو 12 مہینوں میں برابر بانٹ کر نکالا گیا ہے، صرف مقررہ تنخواہ پر۔ مان لیا گیا ہے کہ آپ مقیم ہیں، 60 سے کم عمر کے ہیں، اور اس نوکری کے علاوہ کوئی آمدنی نہیں ہے۔ " + SHORT,
    secs=[("یہ کیسے کام کرتا ہے", [
        "CTC وہ کل رقم ہے جو کمپنی آپ پر سال بھر میں خرچ کرتی ہے۔ اس میں آجر کا PF اور گریجویٹی بھی ہو سکتی ہے، جو آپ کے ہاتھ میں نہیں آتی۔",
        "مقررہ تنخواہ میں سے آپ کا اپنا PF، پیشہ ورانہ ٹیکس اور انکم ٹیکس (TDS) گھٹتا ہے، اور جو بچے وہ مہینے کی اِن ہینڈ تنخواہ ہے۔",
        "متغیر تنخواہ (بونس، انسینٹو) مہینے کے عدد میں نہیں گنی جاتی؛ وہ ملنے پر اوپر سے آتی ہے۔",
        "آخری بات آپ کی تنخواہ کی پرچی (payslip) کی ہے: آجر کچھ مہینوں میں زیادہ TDS کاٹ سکتے ہیں۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "متغیر تنخواہ، بنیادی تنخواہ، PF، کرایہ یا پرانا نظام۔ ان میں سے کچھ بھی لاگو ہو تو کھولیں",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "میری تنخواہ کی پرچی (payslip) سے ملائیں",
})
