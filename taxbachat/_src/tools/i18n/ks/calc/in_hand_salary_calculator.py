"""Kashmiri page ks/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ks.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="اَتھس منٛز تنخواہ",
    title=f"اَتھس منٛز تنخواہ کیلکولیٹر کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="ؤرِیُک CTC درج کٔرِو تہٕ ؤچھِو PF، پیشہ ٹیکس تہٕ انکم ٹیکس کٹنہٕ پتہٕ پرٛتھ رٮ۪تھ بینک کھاتس منٛز کوٗتاہ یِیہ، دۄشوٕنی ٹیکس نظامن منٛز۔",
    blurb="ؤرِیُک CTC پؠٹھٕ پرٛتھ رٮ۪تھ اَتھس منٛز یِنہٕ وٲلۍ تنخواہ، دۄشوٕنی ٹیکس نظامن منٛز۔",
    h1="اَتھس منٛز تنخواہ کیلکولیٹر",
    lede="پنُن ؤرِیُک CTC درج کٔرِو، تہٕ ؤچھِو PF، پیشہ ٹیکس تہٕ انکم ٹیکس کٹنہٕ پتہٕ پرٛتھ رٮ۪تھ تُہٕنٛدِس بینک کھاتس منٛز کوٗتاہ یِیہ، نۆو تہٕ پرون، دۄشوٕنی نظامن منٛز۔",
    small="تُہُنٛد ٹیکس چھُ ؤرِیہِ کِس ٹیکسس 12 رٮ۪تن منٛز برابر بٲگرِتھ کڈنہٕ آمُت، صرف مقرر تنخواہِ پؠٹھ۔ مانِتھ چھُ زِ توٚہۍ چھِو رہائشی، 60 کھوتہٕ کم عمرِ ہٕنٛدۍ، تہٕ یَتھ نوکری علاوٕ چھُنہٕ کانٛہہ آمدنی۔ " + SHORT,
    secs=[("یہِ کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "CTC چھُ سُہ کُل رقم یۄس کمپنی تُہٕنٛدِ پؠٹھ ؤرِیس خرچ کران چھےٚ۔ امہِ منٛز ہیٚکہِ آجِر سُنٛد PF تہٕ گریچویٹی تہِ آسِتھ، یۄس تُہٕنٛدِس اَتھس منٛز یِوان چھےٚ نہٕ۔",
        "مقرر تنخواہِ منٛزٕ چھُ تُہُنٛد پنُن PF، پیشہ ٹیکس تہٕ انکم ٹیکس (TDS) کم گژھان، تہٕ یُس بچہِ سُہ چھُ رٮ۪تھٕچ اَتھس منٛز تنخواہ۔",
        "ویریبل پے (بونس، اِنسینٹو) چھُ نہٕ رٮ۪تھٕکِس عددس منٛز گٔنٛزرنہٕ یِوان؛ سُہ چھُ مِلنہٕ وِزِ پؠٹھٕ یِوان۔",
        "آخری کتھ چھےٚ تُہٕنٛزِ تنخواہ پرچی (payslip) ہٕنٛز: آجِر ہیٚکن کینٛہہ رٮ۪تن زیادٕ TDS کٹِتھ۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "بدلوُن تنخواہ، بنیٲدی تنخواہ، PF، کرایہٕ یا پرون نظام۔ یِمو منٛزٕ کینٛہہ لاگوٗ آسہِ تیٚلہِ کھولِو",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "مؠنہِ تنخواہ پرچی (payslip) سٟتۍ مِلٲوِو",
})
