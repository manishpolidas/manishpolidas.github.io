"""Sindhi page hi/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.sd.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="اڳواٽ ٽيڪس ڪيلڪيوليٽر",
    title=f"اڳواٽ ٽيڪس ڪيلڪيوليٽر سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="سال جو ٽيڪس وجهو ۽ ڏسو ته اڳواٽ ٽيڪس (advance tax) جي هر قسط ڪڏهن ۽ ڪيتري ڀرڻي آهي، ۽ دير ٿيڻ تي 234C جو وياج ڪيترو ٿيندو.",
    blurb="اڳواٽ ٽيڪس جي هر قسط، ان جي تاريخ ۽ دير ٿيڻ تي وياج.",
    h1="اڳواٽ ٽيڪس ڪيلڪيوليٽر",
    lede="سال جو پنهنجو ٽيڪس وجهو، يا آمدني مان ڳڻيو، ۽ ڏسو ته اڳواٽ ٽيڪس جي هر قسط ڪڏهن ۽ ڪيتري ڀرڻي آهي، اڃا تائين ڪيتري ادائگي ٿي آهي، ۽ دير ٿيڻ تي وياج ڪيترو ٿيندو.",
    small="فرض ڪيو ويو آهي ته سال جي ٽيڪس جو توهان جو اندازو صحيح آهي؛ آمدني بدلجي ته وري ڳڻيو ۽ ايندڙ قسط بدلايو. " + SHORT,
    secs=[("قسطون ۽ تاريخون", [
        "جن جو TDS ۽ TCS کان پوءِ سال جو ٽيڪس ₹10,000 يا وڌيڪ بڻجي ٿو، انهن کي اڳواٽ ٽيڪس ڀرڻو پوي ٿو.",
        "قسطون 15 جون (15%)، 15 سيپٽمبر (45%)، 15 ڊسمبر (75%) ۽ 15 مارچ (100%) تائين آهن.",
        "60 سال يا وڌيڪ عمر جا رهاڪو جن جي ڪا ڪاروباري آمدني ناهي، انهن کي اڳواٽ ٽيڪس ڀرڻو نٿو پوي.",
        "اندازي واري (presumptive) آمدني وارا سڄو اڳواٽ ٽيڪس 15 مارچ تائين هڪ ئي ڀيري ڀري سگهن ٿا."])])

E, W, P = {}, {}, []
