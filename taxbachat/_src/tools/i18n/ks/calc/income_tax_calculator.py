"""Kashmiri page ks/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ks.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="انکم ٹیکس کیلکولیٹر",
    title=f"انکم ٹیکس کیلکولیٹر کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="تنخواہ تہٕ باقی آمدنی درج کٔرِو: پرون تہٕ نۆو، دۄشوٕنی نظامن منٛز تُہُنٛد ٹیکس، کُس سستہٕ چھُ تہٕ TDS پتہٕ کوٗتاہ بَرُن باقی چھُ۔",
    blurb="پرٛتھ قسمٕچ آمدنی پؠٹھٕ دۄشوٕنی نظامن منٛز تُہُنٛد ٹیکس، تہٕ وُنہِ کوٗتاہ بَرُن باقی چھُ۔",
    h1="انکم ٹیکس کیلکولیٹر",
    lede="پنٕنۍ تنخواہ تہٕ باقی آمدنی درج کٔرِو، تہٕ ؤرِیُک ٹیکس نٔوِس تہٕ پرٲنِس نظامس منٛز اَکہِ وَٹہٕ ؤچھِو: کُس سستہٕ چھُ، کیازِ، تہٕ TDS پتہٕ وُنہِ کوٗتاہ بَرُن باقی چھُ۔ 2023-24 پؠٹھٕ 2026-27 تام۔",
    small="اَکِس فردس خٲطرٕ، پوٚرٕ ؤرِیُک عددن سٟتۍ۔ کیپٹل گینز چھِ یِمہِ ؤرِیہِ کِس نُقصانہٕ پتہٕ۔ دیرِ سان بَرنُک سوٗد، برونٛہہ نیوٚمُت نُقصان تہٕ زرٲعتی آمدنی چھِ نہٕ شٲمِل۔ " + SHORT,
    secs=[("یہِ کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "تُہٕنٛدٮ۪ن درج کٔرمٕتٮ۪ن عددن پؠٹھٕ چھُ ٹیکس دۄشوٕنی نظامن منٛز الگ الگ نیران، تہٕ یَتھ منٛز کم آسہِ سُہ چھُ سارِوٕے پؠٹھ ہاونہٕ یِوان۔",
        "نٔوِس نظامس منٛز چھُ ₹75,000 سٹینڈرڈ کٹوتی تہٕ ₹12 لَچھ تام ٹیکس لایق آمدنی پؠٹھ رِبیٹ (rebate) مِلان؛ HRA تہٕ 80C ہِش زیادٕ تر کٹوتیہٕ چھےٚ نہٕ مِلان۔",
        "پرٲنِس نظامس منٛز چھےٚ HRA، 80C، 80D تہٕ گرٕ قرضُک سوٗد ہِش کٹوتیہٕ مِلان۔",
        "بۄنِمِس حسابس منٛز چھُ پرٛتھ قدم ہاونہٕ یِوان، تاکہ توٚہۍ ہیٚکِو پنٕنِس Form 16 سٟتۍ مِلٲوِتھ۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "اگر آجِر یہِ 12 رٮ۪تھن منٛز بٲگراوِ، تیٚلہِ پرٛتھ رٮ۪تھ تقریبن یوٗت TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "اگر آجِر یہِ 12 رٮ۪تھن منٛز بٲگراوِ، تیٚلہِ پرٛتھ رٮ۪تھ تقریبن یوٗت TDS (تہٕ توٚہۍ چھُ تِمن ووٚنمُت زِ توٚہہِ چھُ پرون نظام یژھان)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "اگر تُہٕنٛز وٲنٛس 60 یا زیادٕ چھےٚ، توٚہۍ غٲر رہائشی چھِو، یا بیٚیہِ کانٛہہ ؤری گژھہِ، تیٚلہِ کھولِو",
})
