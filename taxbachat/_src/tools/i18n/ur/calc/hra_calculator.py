"""Urdu page hi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ur.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA کیلکولیٹر",
    title=f"HRA کیلکولیٹر اردو میں، {Y} | {C.SITE_NAME}",
    desc="مکان کرایہ الاؤنس (HRA) کا ٹیکس سے مستثنیٰ حصہ نکالیں: تین حدوں میں جو سب سے کم ہو، اور پرانے اور نئے نظام میں اس کا اثر۔",
    blurb="مکان کرایہ الاؤنس (HRA) کا ٹیکس سے مستثنیٰ حصہ، اور اس سے کتنا ٹیکس بچتا ہے۔",
    h1="HRA کیلکولیٹر",
    lede="بنیادی تنخواہ، HRA اور کرایہ درج کریں، اور دیکھیں کہ آپ کے مکان کرایہ الاؤنس کا کتنا حصہ ٹیکس سے مستثنیٰ ہے، اور پرانے نظام میں اس سے کتنا ٹیکس بچتا ہے۔",
    small="مان کر چلا گیا ہے کہ تنخواہ، HRA اور کرایہ آپ کے دیے ہوئے مہینوں میں برابر بٹے ہیں، اور آپ مقیم ہیں۔ " + SHORT,
    secs=[("تین حدیں", [
        "ٹیکس سے مستثنیٰ HRA ان تینوں میں سب سے کم ہوتا ہے: آپ کو ملا ہوا HRA؛ کرایہ منہا بنیادی تنخواہ اور DA کا 10%؛ اور بنیادی تنخواہ اور DA کا 50% (ممبئی، دہلی، کولکاتا، چنئی، بنگلورو، حیدرآباد، پونے، احمد آباد میں) یا 40% (باقی جگہ)۔",
        "HRA کی یہ چھوٹ صرف پرانے نظام میں ملتی ہے۔",
        "سال میں ₹1 لاکھ سے اوپر کا کرایہ ہو تو آجر کو مالک مکان کا PAN دینا ہوتا ہے۔",
        "کرایہ نامہ (rent agreement) اور کرائے کی رسیدیں یا بینک ریکارڈ سنبھال کر رکھیں۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "پرانے اور نئے نظام کا موازنہ کریں",
    "Needs your gross salary":
        "آپ کی کل تنخواہ چاہیے",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA، بدلا ہوا یا سال کے کچھ حصے کا کرایہ، اور مکان مالک کون ہے، ثبوتوں کی فہرست کے لیے",
})
