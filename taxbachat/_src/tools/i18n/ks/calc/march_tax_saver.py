"""Kashmiri page ks/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ks.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 مارٕچ برونٛہہ ٹیکس بچت",
    title=f"31 مارٕچ برونٛہہ 80C تہٕ ٹیکس بچت، کٲشرِس منٛز | {C.SITE_NAME}",
    desc="ؤچھِو 80C، 80D تہٕ NPS منٛز وُنہِ کوٗتاہ گنجٲیش باقی چھےٚ، نہٕ بَرنہٕ سٟتۍ کوٗتاہ ٹیکس گژھان چھُ، تہٕ بَرُن چھا پرٲنِس نظامس منٛز فایدٕ مَنٛد کِنہٕ نہٕ۔",
    blurb="80C، 80D تہٕ NPS منٛز باقی گنجٲیش، تہٕ نہٕ بَرنہٕ سٟتۍ ٹیکسُک نُقصان۔",
    h1="31 مارٕچ برونٛہہ ٹیکس بچت (80C سمیت)",
    lede=f"ٹیکس ؤری {Y} خٲطرٕ یُس توٚہۍ پہلے لگوومُت چھُ سُہ درج کٔرِو۔ یہِ صفحہٕ چھُ پرٛتھ حدس منٛز باقی گنجٲیش، پرٛتھ خٲلی جایہِ پؠٹھٕ ٹیکسُک نُقصان، تہٕ یہِ ہاوان زِ یِمن بَرنہٕ سٟتۍ چھا پرون نظام واقعی فایدس منٛز یِوان کِنہٕ نہٕ۔",
    small=f"تنخواہ ہٕنٛزِ آمدنی وٲلِس رہائشی فردس خٲطرٕ، ٹیکس ؤری {Y}۔ گنتی چھےٚ تُہٕنٛدِس ڈیوائسٕچ تٲریخ پؠٹھٕ گژھان۔ " + SHORT,
    secs=[("یاد تھٲوِو", [
        "80C ہٕنٛز حد چھےٚ ₹1.5 لَچھ تہٕ امہِ منٛز چھِ EPF، PPF، ELSS، لایف اِنشورنس، شُرٮ۪ن ہٕنٛز ٹیوشن فیس تہٕ گرٕ قرضُک اصل گٔنٛزرنہٕ یِوان۔ 80D تہٕ NPS ہٕنٛز گنجٲیش چھےٚ الگ۔",
        "یِمہٕ سٲری کٹوتیہٕ چھےٚ صرف پرٲنِس نظامس منٛز مِلان۔ نۆو نظام سستہٕ آسہِ تیٚلہِ چھُ صرف ٹیکس بچاونہٕ خٲطرٕ لگاونُک کانٛہہ فایدٕ نہٕ۔",
        "صرف ٹیکسہٕ خٲطرٕ مَہ کٔرِو تِژھ سرمایہٕ کٲری یٕمِچ لاک اِن توٚہۍ برداشت کٔرِتھ ہیٚکِو نہٕ۔"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA، ہوم لون، ہیلتھ پریمیم، NPS، وٲنٛس۔ یِمو منٛزٕ ہیٚکہِ کانٛہہ تہِ جواب بدلٲوِتھ",
})
