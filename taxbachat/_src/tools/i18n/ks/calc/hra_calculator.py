"""Kashmiri page ks/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ks.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA کیلکولیٹر",
    title=f"HRA کیلکولیٹر کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="مکان کرایہٕ بَتہٕ (HRA) ہُنٛد ٹیکس فری حصہٕ کڈِو: ترٛٮ۪ن حدن منٛزٕ یُس سارِوٕے کھوتہٕ کم آسہِ، تہٕ پرٲنِس تہٕ نٔوِس نظامس منٛز امیُک اثر۔",
    blurb="مکان کرایہٕ بَتہٕ (HRA) ہُنٛد ٹیکس فری حصہٕ، تہٕ امہِ سٟتۍ کوٗتاہ ٹیکس بچان چھُ۔",
    h1="HRA کیلکولیٹر",
    lede="بُنیٲدی تنخواہ، HRA تہٕ کرایہٕ درج کٔرِو، تہٕ ؤچھِو تُہٕنٛدِ مکان کرایہٕ بَتُک کوٗتاہ حصہٕ چھُ ٹیکس فری، تہٕ پرٲنِس نظامس منٛز امہِ سٟتۍ کوٗتاہ ٹیکس بچان چھُ۔",
    small="یہِ چھُ مانان زِ تنخواہ، HRA تہٕ کرایہٕ چھِ تُہٕنٛدٮ۪ن دِتمٕتٮ۪ن رٮ۪تن منٛز برابر بٲگرِتھ، تہٕ توٚہۍ چھِو رہائشی۔ " + SHORT,
    secs=[("ترٛےٚ حد", [
        "ٹیکس فری HRA چھُ یِمن ترٛٮ۪ن منٛزٕ سارِوٕے کھوتہٕ کم: تُہٕنٛدِ مِلیوٚمُت HRA؛ کرایہٕ منٛزٕ بُنیٲدی تنخواہ تہٕ DA ہُنٛد 10% کم؛ تہٕ بُنیٲدی تنخواہ تہٕ DA ہُنٛد 50% (ممبئی، دِلّی، کولکتہ، چنئی، بنگلورو، حیدرآباد، پُنے، احمد آبادس منٛز) یا 40% (باقی جایہِ)۔",
        "HRA ہٕنٛز یہِ چھوٗٹ چھےٚ صرف پرٲنِس نظامس منٛز مِلان۔",
        "ؤرِیس ₹1 لَچھ کھوتہٕ زیادٕ کرایہٕ آسہِ تیٚلہِ چھُ آجِرس مالِک مکانس ہُنٛد PAN دِیُن۔",
        "کرایہٕ ایگریمنٹ (rent agreement) تہٕ کرایہٕ رسیدہٕ یا بینک ریکارڈ تھٲوِو سنبھٲلِتھ۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "پرون تہٕ نۆو نظام کٔرِو مُقابلہٕ",
    "Needs your gross salary":
        "تُہٕنٛز کُل تنخواہ چھےٚ ضروری",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA، بدلیوٚومُت یا ؤرِیہِ کِس کینٛہہ حِصس ہُنٛد کرایہٕ، تہٕ مکان مٲلِک کُس چھُ، ثبوتن ہٕنٛزِ فہرستہِ خٲطرٕ",
})
