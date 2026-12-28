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

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "انڪم ٽيڪس جي اي فائلنگ پورٽل تي e-Pay Tax کوليو.",
    "Pay, then keep the challan: you enter it in your return.":
        "ڀريو، پوءِ چالان سنڀالي رکو: اهو توهان ريٽرن ۾ داخل ڪندا.",
    "300, self-assessment tax":
        "300، سيلف اسيسمينٽ ٽيڪس (self-assessment tax)",
    "100, advance tax":
        "100، اڳواٽ ٽيڪس (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 ڪيئن ڀريو"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "چالان ITNS 280N، ٽيڪس سال $1 ۽ مائنر هيڊ (minor head) $2 چونڊيو."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "چالان ITNS 280N، ٽيڪس سال $1 ۽ مائنر هيڊ (minor head) $2 چونڊيو. وياج جا $3 جوڙيو: ڪل $4."),
]
