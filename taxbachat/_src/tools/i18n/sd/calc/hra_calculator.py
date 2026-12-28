"""Sindhi page hi/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sd.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA ڪيلڪيوليٽر",
    title=f"HRA ڪيلڪيوليٽر سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="گهر جي ڪرائي ڀتي (HRA) جو ٽيڪس کان آزاد حصو ڳڻيو: ٽن حدن مان جيڪا سڀ کان گهٽ هجي، ۽ پراڻي ۽ نئين نظام ۾ ان جو اثر.",
    blurb="گهر جي ڪرائي ڀتي (HRA) جو ٽيڪس کان آزاد حصو، ۽ ان سان ڪيترو ٽيڪس بچي ٿو.",
    h1="HRA ڪيلڪيوليٽر",
    lede="بنيادي پگهار، HRA ۽ ڪرايو وجهو، ۽ ڏسو ته توهان جي گهر جي ڪرائي ڀتي جو ڪيترو حصو ٽيڪس کان آزاد آهي، ۽ پراڻي نظام ۾ ان سان ڪيترو ٽيڪس بچي ٿو.",
    small="فرض ڪيو ويو آهي ته پگهار، HRA ۽ ڪرايو توهان جي ڏنل مهينن ۾ برابر ورهايل آهن، ۽ توهان رهاڪو آهيو. " + SHORT,
    secs=[("ٽي حدون", [
        "ٽيڪس کان آزاد HRA انهن ٽنهي مان سڀ کان گهٽ هوندو آهي: توهان کي مليل HRA؛ ڪرايو گهٽ بنيادي پگهار ۽ DA جو 10%؛ ۽ بنيادي پگهار ۽ DA جو 50% (ممبئي، دهلي، ڪولڪاتا، چنائي، بينگلورو، حيدرآباد، پوني، احمد آباد ۾) يا 40% (ٻين هنڌن).",
        "HRA جي هي ڇوٽ رڳو پراڻي نظام ۾ ملي ٿي.",
        "سال ۾ ₹1 لک کان مٿي ڪرايو هجي ته آجر کي گهر جي مالڪ جو PAN ڏيڻو پوي ٿو.",
        "ڪرائي جو معاهدو (rent agreement) ۽ ڪرائي جون رسيدون يا بئنڪ رڪارڊ سنڀالي رکو."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "پراڻي ۽ نئين نظام جي ڀيٽ ڪريو",
    "Needs your gross salary":
        "توهان جي ڪل پگهار گهرجي",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA، بدليل يا سال جي ڪجهه حصي جو ڪرايو، ۽ مڪان مالڪ ڪير آهي، ثبوتن جي فهرست لاءِ",
})
