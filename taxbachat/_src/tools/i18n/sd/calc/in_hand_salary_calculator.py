"""Sindhi page hi/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sd.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="هٿ ۾ ايندڙ پگهار",
    title=f"هٿ ۾ ايندڙ پگهار (in-hand salary) ڪيلڪيوليٽر سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="سالياني CTC وجهو ۽ ڏسو ته PF، پروفيشنل ٽيڪس ۽ انڪم ٽيڪس ڪٽجڻ کان پوءِ هر مهيني بئنڪ کاتي ۾ ڪيترو ايندو، ٻنهي ٽيڪس نظامن ۾.",
    blurb="سالياني CTC مان هر مهيني هٿ ۾ ايندڙ پگهار، ٻنهي ٽيڪس نظامن ۾.",
    h1="هٿ ۾ ايندڙ پگهار جو ڪيلڪيوليٽر",
    lede="پنهنجو سالياني CTC وجهو، ۽ ڏسو ته PF، پروفيشنل ٽيڪس ۽ انڪم ٽيڪس ڪٽجڻ کان پوءِ هر مهيني توهان جي بئنڪ کاتي ۾ ڪيترو ايندو، نئين ۽ پراڻي، ٻنهي نظامن ۾.",
    small="توهان جو ٽيڪس سال جي ٽيڪس کي 12 مهينن ۾ برابر ورهائي ڳڻيو ويو آهي، رڳو مقرر پگهار تي. فرض ڪيو ويو آهي ته توهان رهاڪو آهيو، 60 کان گهٽ عمر جا آهيو، ۽ هن نوڪري کان سواءِ ڪا آمدني ناهي. " + SHORT,
    secs=[("هي ڪيئن ڪم ڪري ٿو", [
        "CTC اها ڪل رقم آهي جيڪا ڪمپني توهان تي سڄي سال ۾ خرچ ڪري ٿي. ان ۾ آجر جو PF ۽ گريچوئٽي به ٿي سگهن ٿا، جيڪي توهان جي هٿ ۾ نٿا اچن.",
        "مقرر پگهار مان توهان جو پنهنجو PF، پروفيشنل ٽيڪس ۽ انڪم ٽيڪس (TDS) گهٽجي ٿو، ۽ جيڪو بچي اهو مهيني جي هٿ ۾ ايندڙ پگهار آهي.",
        "بدلجندڙ پگهار (بونس، انسينٽو) مهيني جي انگ ۾ نه ڳڻي ويندي آهي؛ اها ملڻ تي مٿان اچي ٿي.",
        "آخري ڳالهه توهان جي پگهار سلپ (payslip) جي آهي: آجر ڪجهه مهينن ۾ وڌيڪ TDS ڪٽي سگهن ٿا."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "بدلجندڙ پگهار، بنيادي پگهار، PF، ڪرايو يا پراڻو نظام. انهن مان ڪجهه به لاڳو هجي ته کوليو",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "منهنجي پگهار سلپ (payslip) سان ملايو",
})
