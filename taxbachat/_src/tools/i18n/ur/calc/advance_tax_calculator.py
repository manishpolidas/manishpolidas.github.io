"""Urdu page hi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ur.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="پیشگی ٹیکس کیلکولیٹر",
    title=f"پیشگی ٹیکس کیلکولیٹر اردو میں، {Y} | {C.SITE_NAME}",
    desc="سال کا ٹیکس درج کریں اور دیکھیں کہ پیشگی ٹیکس (advance tax) کی ہر قسط کب اور کتنی ادا کرنی ہے، اور تاخیر ہونے پر 234C کا سود کتنا بنے گا۔",
    blurb="پیشگی ٹیکس کی ہر قسط، اس کی تاریخ اور تاخیر ہونے پر سود۔",
    h1="پیشگی ٹیکس کیلکولیٹر",
    lede="سال کا اپنا ٹیکس درج کریں، یا آمدنی سے نکالیں، اور دیکھیں کہ پیشگی ٹیکس کی ہر قسط کب اور کتنی ادا کرنی ہے، اب تک کتنی ادائیگی ہوئی ہے، اور تاخیر ہونے پر سود کتنا بنے گا۔",
    small="مان کر چلا گیا ہے کہ سال کے ٹیکس کا آپ کا اندازہ صحیح ہے؛ آمدنی بدلے تو پھر سے نکالیں اور اگلی قسط بدل لیں۔ " + SHORT,
    secs=[("قسطیں اور تاریخیں", [
        "جن کا TDS اور TCS کے بعد سال کا ٹیکس ₹10,000 یا زیادہ بنتا ہے، انہیں پیشگی ٹیکس ادا کرنا ہوتا ہے۔",
        "قسطیں 15 جون (15%)، 15 ستمبر (45%)، 15 دسمبر (75%) اور 15 مارچ (100%) تک ہیں۔",
        "60 سال یا اوپر کے مقیم افراد جن کی کوئی کاروباری آمدنی نہیں، انہیں پیشگی ٹیکس ادا نہیں کرنا پڑتا۔",
        "تخمینی (presumptive) آمدنی والے پورا پیشگی ٹیکس 15 مارچ تک ایک بار میں ادا کر سکتے ہیں۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "انکم ٹیکس کے ای فائلنگ پورٹل پر ای پے ٹیکس (e-Pay Tax) کھولیں۔",
    "Pay, then keep the challan: you enter it in your return.":
        "ادا کریں، پھر چالان سنبھال کر رکھیں: اسے آپ ریٹرن میں درج کریں گے۔",
    "300, self-assessment tax":
        "300، خود تشخیصی ٹیکس (self-assessment tax)",
    "100, advance tax":
        "100، پیشگی ٹیکس (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 کیسے ادا کریں"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "چالان ITNS 280N، ٹیکس سال $1 اور مائنر ہیڈ (minor head) $2 چنیں۔"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "چالان ITNS 280N، ٹیکس سال $1 اور مائنر ہیڈ (minor head) $2 چنیں۔ سود کے $3 جوڑیں: کل $4۔"),
]
