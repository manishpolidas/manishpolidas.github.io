"""Urdu page hi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ur.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 مارچ سے پہلے ٹیکس بچت",
    title=f"31 مارچ سے پہلے 80C اور ٹیکس بچت، اردو میں | {C.SITE_NAME}",
    desc="دیکھیں کہ 80C، 80D اور NPS میں ابھی کتنی گنجائش باقی ہے، نہ بھرنے سے کتنا ٹیکس جاتا ہے، اور بھرنا پرانے نظام میں فائدہ مند ہے یا نہیں۔",
    blurb="80C، 80D اور NPS میں باقی گنجائش، اور نہ بھرنے سے ٹیکس کا نقصان۔",
    h1="31 مارچ سے پہلے کی ٹیکس بچت (80C سمیت)",
    lede=f"ٹیکس سال {Y} کے لیے جو پہلے ہی لگا چکے ہیں وہ درج کریں۔ یہ صفحہ ہر حد میں باقی گنجائش، ہر خالی جگہ سے ٹیکس کا نقصان، اور یہ دکھاتا ہے کہ انہیں بھرنے سے پرانا نظام واقعی فائدے میں آتا ہے یا نہیں۔",
    small=f"تنخواہ کی آمدنی والے مقیم فرد کے لیے، ٹیکس سال {Y}۔ گنتی آپ کے ڈیوائس کی تاریخ سے ہوتی ہے۔ " + SHORT,
    secs=[("دھیان رکھیں", [
        "80C کی حد ₹1.5 لاکھ ہے اور اس میں EPF، PPF، ELSS، لائف انشورنس، بچوں کی ٹیوشن فیس اور ہوم لون کی اصل رقم گنی جاتی ہے۔ 80D اور NPS کی گنجائش الگ ہے۔",
        "یہ ساری کٹوتیاں صرف پرانے نظام میں ملتی ہیں۔ نیا نظام سستا ہو تو صرف ٹیکس بچانے کے لیے سرمایہ کاری کا کوئی فائدہ نہیں۔",
        "صرف ٹیکس کے لیے ایسی سرمایہ کاری نہ کریں جس کا لاک اِن آپ برداشت نہ کر سکیں۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA، ہوم لون، ہیلتھ پریمیم، NPS، عمر۔ ان میں سے کوئی بھی جواب بدل سکتا ہے",
})
