"""Sindhi page hi/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sd.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 مارچ کان اڳ ٽيڪس بچت",
    title=f"31 مارچ کان اڳ 80C ۽ ٽيڪس بچت، سنڌي ۾ | {C.SITE_NAME}",
    desc="ڏسو ته 80C، 80D ۽ NPS ۾ اڃا ڪيتري گنجائش باقي آهي، نه ڀرڻ سان ڪيترو ٽيڪس وڃي ٿو، ۽ ڀرڻ پراڻي نظام ۾ فائديمند آهي يا نه.",
    blurb="80C، 80D ۽ NPS ۾ باقي گنجائش، ۽ نه ڀرڻ سان ٽيڪس جو نقصان.",
    h1="31 مارچ کان اڳ جي ٽيڪس بچت (80C سميت)",
    lede=f"ٽيڪس سال {Y} لاءِ جيڪو اڳ ۾ ئي لڳائي چڪا آهيو اهو وجهو. هي صفحو هر حد ۾ باقي گنجائش، هر خالي جاءِ سان ٽيڪس جو نقصان، ۽ اهو ڏيکاري ٿو ته انهن کي ڀرڻ سان پراڻو نظام واقعي فائدي ۾ اچي ٿو يا نه.",
    small=f"پگهار جي آمدني وارن رهاڪو فردن لاءِ، ٽيڪس سال {Y}. ڳڻپ توهان جي ڊوائيس جي تاريخ موجب ٿئي ٿي. " + SHORT,
    secs=[("ڌيان ۾ رکو", [
        "80C جي حد ₹1.5 لک آهي ۽ ان ۾ EPF، PPF، ELSS، زندگي جو بيمو، ٻارن جي ٽيوشن فيس ۽ گهر جي قرض جي اصل رقم ڳڻي وڃي ٿي. 80D ۽ NPS جي گنجائش الڳ آهي.",
        "اهي سڀ ڪٽوتيون رڳو پراڻي نظام ۾ ملن ٿيون. نئون نظام سستو هجي ته رڳو ٽيڪس بچائڻ لاءِ سيڙپ ڪرڻ جو ڪو فائدو ناهي.",
        "رڳو ٽيڪس لاءِ اهڙي سيڙپ نه ڪريو جنهن جو لاڪ ان توهان سهي نه سگهو."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA، هوم لون، هيلٿ پريميم، NPS، عمر. انهن مان ڪو به جواب بدلائي سگهي ٿو",
})
