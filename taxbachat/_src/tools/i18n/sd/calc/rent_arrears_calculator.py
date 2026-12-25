"""Sindhi page sd/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="بقايا ڪرائي تي ٽيڪس".format(P=_P, K=_K),
    title="بقايا ڪرائي تي ٽيڪس ڪيلڪيوليٽر (سيڪشن 23، پراڻو 25A)، سنڌي ۾".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="ڪرائيدار کان پراڻو بقايا ڪرايو يا ٻڏل ڪرايو واپس مليو؟ سڌي {P} ڪٽوتي کان پوءِ ٽيڪس لائق {K} حصو ۽ ٻنهي نظامن ۾ اضافي ٽيڪس ڏسو.".format(P=_P, K=_K),
    blurb="پراڻو بقايا يا ٻڏل ڪرايو واپس مليو؟ {P} گهٽائي ٽيڪس لائق حصو ۽ هر نظام ۾ اضافي ٽيڪس ڏسو.".format(P=_P, K=_K),
    h1="بقايا ڪرائي تي ٽيڪس ڪيلڪيوليٽر".format(P=_P, K=_K),
    lede="انهن گهر مالڪن لاءِ جن کي پراڻو ڪرايو دير سان ملي ٿو: ڪرايو وڌڻ يا جهيڙي کان پوءِ جو بقايا، يا اهو ڪرايو جيڪو ٻڏل سمجهي ڇڏي ڏنو هو ۽ پوءِ وصول ٿيو. رقم ۽ پنهنجي ٻي آمدني لکو، ۽ ڏسو ته ڪيتري تي ٽيڪس لڳندو ۽ هر نظام ۾ ڪيترو اضافي ٽيڪس ٿيندو.".format(P=_P, K=_K),
    small="جنهن ٽيڪس سال ۾ پئسا مليا ان ئي سال هن رقم تي ٽيڪس لڳي ٿو، گهر جي ملڪيت مان آمدني طور، سڌي {P} ڪٽوتي کان پوءِ (سيڪشن 23). اضافي ٽيڪس هن رقم سان ۽ ان کان سواءِ توهان جي ٽيڪس جو فرق آهي، ريبيٽ، سرچارج ۽ سيس سميت.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("حساب ڪيئن ٿئي ٿو", [
            "بقايا ڪرايو، يا پوءِ وصول ٿيل ٻڏل ڪرايو، ان ٽيڪس سال جي آمدني آهي جنهن ۾ پئسا مليا، نه ان سال جي جنهن جو ڪرايو هو (انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 23(1)، پراڻو 25A).".format(P=_P, K=_K),
            "ڪنهن به بل کان سواءِ {P} گهٽجي ٿو (سيڪشن 23(3))؛ ان کان سواءِ ڪجهه به نه گهٽجي، نه قرض جو وياج، نه ميونسپل ٽيڪس. باقي {K} تي توهان جي سليب شرحن سان ٽيڪس لڳي ٿو.".format(P=_P, K=_K),
            "ملڪيت هاڻي توهان جي نه هجي تڏهن به ٽيڪس توهان تي ئي آهي (سيڪشن 23(2)). {P} ڪٽوتي نئين نظام ۾ به ملي ٿي: سيڪشن 202(2) ان کي نٿو هٽائي.".format(P=_P, K=_K),
        ]),
        ("هي جانچيو", [
            "نه مليل ڪرايو ان سال جي آمدني کان تڏهن ئي ٻاهر رهي ٿو جڏهن انڪم ٽيڪس قاعدا، 2026 جي قاعدي 21 جون شرطون پوريون ٿين: سچي ڪرائيداري، ڪرائيدار جاءِ ڇڏي چڪو هجي يا ان کي ڪڍڻ لاءِ قدم کنيا ويا هجن، ۽ وصولي لاءِ قانوني قدم کنيا ويا هجن يا اهي بيڪار هجن. جنهن ڪرائي تي تڏهن ٽيڪس لڳي چڪو، ان کي ٻيهر نه ڳڻيو.".format(P=_P, K=_K),
            "هيءَ رقم پنهنجي ريٽرن جي Schedule HP ۾ ڏيکاريو، ۽ ڪرائيدار جي ادائگي جا رڪارڊ ۽ عدالت يا ٺاهه جا ڪاغذ رکو.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "دير سان مليل ڪرايو",
    "Arrears of rent received":
        "مليل بقايا ڪرايو",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "اڳئين عرصي جو ڪرايو جيڪو ڪرائيدار دير سان ڏنو، جيئن ڪرايو وڌڻ کان پوءِ جو بقايا",
    "Unpaid rent recovered":
        "وصول ٿيل ٻڏل ڪرايو",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "اهو ڪرايو جيڪو ڪنهن اڳئين سال جي آمدني مان ٻڏل سمجهي ڇڏيو هو ۽ هاڻي واپس مليو",
    "Do you still own the property?":
        "ڇا ملڪيت اڃا توهان جي آهي؟",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "وڪڻي ڇڏي يا تحفي ۾ ڏئي ڇڏي؟ تڏهن به هن رقم تي ٽيڪس توهان تي ئي لڳندو.",
    "Tax on rent received late":
        "دير سان مليل ڪرائي تي ٽيڪس",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "ٽيڪس ڏسڻ لاءِ مليل بقايا يا ٻڏل ڪرايو لکو.",
    "Tax on this year’s rent":
        "هن سال جي ڪرائي تي ٽيڪس",
    "With this rent, your tax for the year is the same in both regimes.":
        "هن ڪرائي سان، سال جو توهان جو ٽيڪس ٻنهي نظامن ۾ برابر آهي.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "ملڪيت هاڻي توهان جي ناهي، تڏهن به هيءَ رقم توهان جي ئي آمدني آهي (سيڪشن 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "هن رقم مان ٻيو ڪجهه به نه گهٽجي: نه قرض جو وياج، نه ميونسپل ٽيڪس.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "ٻڏل ڪرايو هتي تڏهن ئي ڳڻيو جڏهن اهو قاعدي 21 تحت ڪنهن اڳئين سال جي آمدني کان ٻاهر رکيو ويو هجي. جيڪڏهن تڏهن ان تي ٽيڪس لڳي چڪو هو، ته ٻيهر نه ڳڻيو.",
    "Received":
        "مليو",
    "Arrears and unpaid rent recovered":
        "بقايا ۽ وصول ٿيل ٻڏل ڪرايو",
    "Section 23(3), no bills needed":
        "سيڪشن 23(3)، بل جي ضرورت ناهي",
    "Taxed as income from house property":
        "گهر جي ملڪيت مان آمدني طور ٽيڪس لائق",
    "Extra tax, new regime":
        "اضافي ٽيڪس، نئون نظام",
    "Extra tax, old regime":
        "اضافي ٽيڪس، پراڻو نظام",
    "Without this rent":
        "هن ڪرائي کان سواءِ",
    "With this rent":
        "هن ڪرائي سان",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 گهٽايو"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "گهر جي ملڪيت مان آمدني طور ٽيڪس لائق: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "ٽيڪس سال $2 ۾ $1 مليا، $3 گهٽائي (سيڪشن 23(3)). اضافي ٽيڪس: نئين نظام ۾ $4، پراڻي نظام ۾ $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "هن ڪرائي سان، سال جو توهان جو ٽيڪس نئين نظام ۾ $1 گهٽ آهي."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "هن ڪرائي سان، سال جو توهان جو ٽيڪس پراڻي نظام ۾ $1 گهٽ آهي."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 23 هن رقم تي ان ٽيڪس سال ۾ ٽيڪس لڳائي ٿو جنهن ۾ اها ملي، گهر جي ملڪيت مان آمدني طور، سڌي $1 ڪٽوتي کان پوءِ."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 23 هن رقم تي ان ٽيڪس سال ۾ ٽيڪس لڳائي ٿو جنهن ۾ اها ملي، گهر جي ملڪيت مان آمدني طور، سڌي $1 ڪٽوتي کان پوءِ. 2026-27 کان اڳ جي ٽيڪس سال لاءِ اهو ئي قاعدو انڪم ٽيڪس ايڪٽ، 1961 جي سيڪشن 25A ۾ آهي."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "ٽيڪس سال $1 جي توهان جي آمدني ۾ جوڙيو ويو"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ان سان ٽيڪس $1، ان کان سواءِ $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "دير سان مليل ڪرايو $1، ٽيڪس سال $2: $4 گهٽائي $3 تي ٽيڪس. اضافي ٽيڪس $5 (نئون نظام)، $6 (پراڻو نظام)."),
]
