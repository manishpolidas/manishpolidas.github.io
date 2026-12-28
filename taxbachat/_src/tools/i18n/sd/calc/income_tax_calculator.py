"""Sindhi page hi/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sd.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="انڪم ٽيڪس ڪيلڪيوليٽر",
    title=f"انڪم ٽيڪس ڪيلڪيوليٽر سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="پگهار ۽ ٻي آمدني وجهو: پراڻي ۽ نئين، ٻنهي نظامن ۾ توهان جو ٽيڪس، ڪهڙو سستو آهي ۽ TDS کان پوءِ ڪيترو ڀرڻو باقي آهي.",
    blurb="هر قسم جي آمدني مان ٻنهي نظامن ۾ توهان جو ٽيڪس، ۽ اڃا ڪيترو ڀرڻو باقي آهي.",
    h1="انڪم ٽيڪس ڪيلڪيوليٽر",
    lede="پنهنجي پگهار ۽ باقي آمدني وجهو، ۽ سال جو ٽيڪس نئين ۽ پراڻي نظام ۾ گڏ گڏ ڏسو: ڪهڙو سستو آهي، ڇو، ۽ TDS کان پوءِ اڃا ڪيترو ڀرڻو باقي آهي. 2023-24 کان 2026-27 تائين لاءِ.",
    small="هڪ فرد لاءِ، سڄي سال جي انگن سان. سرمائي جا نفعا هن سال جي نقصانن کان پوءِ جا آهن. دير سان ڀرڻ جو وياج، اڳتي کنيل نقصان ۽ زراعت جي آمدني شامل ناهن. " + SHORT,
    secs=[("هي ڪيئن ڪم ڪري ٿو", [
        "توهان جي وڌل انگن مان ٽيڪس ٻنهي نظامن ۾ الڳ الڳ ڳڻيو وڃي ٿو، ۽ جنهن ۾ گهٽ هجي اهو سڀ کان مٿي ڏيکاريو وڃي ٿو.",
        "نئين نظام ۾ ₹75,000 جي معياري ڪٽوتي ۽ ₹12 لک تائين جي ٽيڪس لائق آمدني تي ڇوٽ (rebate) ملي ٿي؛ HRA ۽ 80C جهڙيون گهڻيون ڪٽوتيون نٿيون ملن.",
        "پراڻي نظام ۾ HRA، 80C، 80D ۽ گهر جي قرض جي وياج جهڙيون ڪٽوتيون ملن ٿيون.",
        "هيٺ ڏنل حساب ۾ هر قدم ڏسجي ٿو، ته جيئن توهان پنهنجي Form 16 سان ملان ڪري سگهو."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "جيڪڏهن آجر ان کي 12 مهينن ۾ ورهائي، ته هر مهيني لڳ ڀڳ ايترو TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "جيڪڏهن آجر ان کي 12 مهينن ۾ ورهائي، ته هر مهيني لڳ ڀڳ ايترو TDS (۽ توهان هن کي ٻڌايو آهي ته توهان پراڻو نظام چاهيو ٿا)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "توهان جي عمر 60 يا وڌيڪ آهي، توهان غير رهاڪو آهيو، يا ٻيو ڪو سال گهرجي، ته کوليو",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "پنهنجي شيئرن جي وڪري مان ڳڻيو",
    "Use this in the income tax calculator":
        "هن کي انڪم ٽيڪس ڪيلڪيوليٽر ۾ استعمال ڪريو",
    "Filled in from the other calculator.":
        "ٻئي ڪيلڪيوليٽر مان ڀريو ويو.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "هن خاني ۾ اڳ ۾ ئي هڪ انگ هو، تنهنڪري اسان اهو رهڻ ڏنو. هي نفعو پاڻ شامل ڪريو:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 واپس وٺڻ لاءِ $1 تائين ريٽرن ڀريو."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "هاڻي وڌيڪ ڪجهه ڀرڻو ناهي. $1 تائين ريٽرن ڀريو."),
]
