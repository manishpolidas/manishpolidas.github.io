"""Sindhi page hi/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="ڪهڙو سال؟ ٽيڪس سال ۽ اسيسمينٽ سال",
    title=f"ڪهڙو سال؟ ٽيڪس سال، مالي سال ۽ اسيسمينٽ سال (AY)، سنڌي ۾ | {C.SITE_NAME}",
    desc="ڪا تاريخ يا مالي سال وجهو: اها آمدني ڪهڙي سال جي آهي، ان جو پراڻو اسيسمينٽ سال (AY) ڪهڙو آهي، ۽ ڪهڙو انڪم ٽيڪس ايڪٽ لاڳو ٿئي ٿو.",
    blurb="تاريخ مان مالي سال، پراڻو اسيسمينٽ سال (AY) ۽ لاڳو ٿيندڙ ايڪٽ.",
    h1="ڪهڙو سال؟ ٽيڪس سال ۽ اسيسمينٽ سال",
    lede="جنهن تاريخ تي آمدني ٿي اها وجهو، يا ڪو مالي سال. توهان کي ڏيکاريو ويندو ته آمدني ڪهڙي سال جي آهي، ان جو پراڻو اسيسمينٽ سال (assessment year) "
         "ڪهڙو آهي جيڪڏهن هجي، ۽ ڪهڙو ايڪٽ لاڳو ٿئي ٿو. 1 اپريل 2026 کان انڪم ٽيڪس ايڪٽ 2025 رڳو ٽيڪس سال (tax year) جي ڳالهه ڪري ٿو: "
         "ان ۾ اسيسمينٽ سال ناهي.",
    small=f"مالي سال 1 اپريل کان 31 مارچ تائين هلي ٿو. هي صفحو 2000-01 کان {Y} تائين جا سال ٻڌائي ٿو. سال جي وچ ۾ شروع ٿيل ڪاروبار جو پهريون "
          "ٽيڪس سال ننڍو هوندو آهي، پر نالو ساڳيو رهي ٿو. " + SHORT,
    secs=[("ضابطا", [
        "1 اپريل 2025 کان 31 مارچ 2026 تائين جي آمدني: مالي سال 2025-26 (پويون سال، previous year)، اسيسمينٽ سال 2026-27، انڪم ٽيڪس ايڪٽ 1961.",
        "1 اپريل 2026 کان 31 مارچ 2027 تائين جي آمدني: ٽيڪس سال 2026-27، ڪو اسيسمينٽ سال ناهي، انڪم ٽيڪس ايڪٽ 2025.",
        "1961 جي ايڪٽ ۾ هڪ مالي سال (پوئين سال) جي آمدني تي ايندڙ سال، يعني اسيسمينٽ سال ۾ ٽيڪس لڳندو هو: 2025-26 جي آمدني جو اسيسمينٽ سال 2026-27 آهي.",
        "2025 جو ايڪٽ انهن ٻنهي لفظن جي جاءِ تي ٽيڪس سال رکي ٿو: اهو ئي مالي سال جنهن ۾ آمدني ٿي. انڪم ٽيڪس کاتي جي FAQ موجب "
        "1 اپريل 2026 کان اڳ شروع ٿيل سڀني ٽيڪس سالن تي 1961 جي ايڪٽ جون شقون لاڳو رهنديون."]),
          ("ڌيان ۾ رکو", [
        "2026 ۾ 2025-26 جي آمدني جو ريٽرن ڀري رهيا آهيو ته 1961 جو ايڪٽ لاڳو آهي: مالي سال 2025-26، اسيسمينٽ سال 2026-27.",
        "“ٽيڪس سال 2026-27” ۽ “AY 2026-27” هڪ ناهن. AY 2026-27 مالي سال 2025-26 جي آمدني جو پراڻو نالو آهي؛ ٽيڪس سال 2026-27 "
        "1 اپريل 2026 کان 31 مارچ 2027 تائين جي آمدني آهي.",
        "هر سال جي ريٽرن جي مدت هوندي آهي: پهريان دير سان (belated) ۽ نظرثاني ٿيل (revised) ريٽرن، پوءِ تازو ڪيل ريٽرن (ITR-U). "
        "اهي گذري وڃن ته اهو سال رڳو نوٽيس يا دير جي معافي (condonation) سان کلي ٿو."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "آمدني ڪڏهن ٿي؟",
    "Look up by": "ڳوليو", "A date": "هڪ تاريخ", "A financial year": "هڪ مالي سال",
    "Date the income was earned": "آمدني ٿيڻ جي تاريخ",
    "A salary month, a sale date, the day interest was credited": "پگهار جو مهينو، وڪري جي تاريخ، وياج جمع ٿيڻ جو ڏينهن",
    "Or a financial year": "يا هڪ مالي سال",
    "Like 2021-22; used when you pick “A financial year”": "جهڙوڪ 2021-22؛ جڏهن توهان “هڪ مالي سال” چونڊيو",
    "Your year": "توهان جو سال",
    "Enter a date or a financial year.": "تاريخ يا مالي سال وجهو.",
    "Enter a financial year, like 2021-22.": "مالي سال وجهو، جهڙوڪ 2021-22.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "اهو مالي سال ناهي. ان کي 2021-22 وانگر لکو: لڳاتار ٻه سال.",
    "Enter the date the income was earned.": "آمدني ٿيڻ جي تاريخ وجهو.",
    "That isn’t a real date. Pick it from the calendar.": "اها صحيح تاريخ ناهي. ڪئلينڊر مان چونڊيو.",
    "Date or year": "تاريخ يا سال", "Year": "سال", "Law": "قانون", "Assessment year": "اسيسمينٽ سال",
    "Financial year (previous year)": "مالي سال (پويون سال)",
    "Income-tax Act, 2025": "انڪم ٽيڪس ايڪٽ 2025", "Income-tax Act, 1961": "انڪم ٽيڪس ايڪٽ 1961",
    "None: the 2025 Act dropped the term": "ڪو نه: 2025 جي ايڪٽ اهو لفظ ختم ڪيو",
    "The belated and revised windows have closed; an updated return may still be open.":
        "دير سان ۽ نظرثاني ٿيل ريٽرن جي مدت ختم ٿي وئي آهي؛ تازو ڪيل ريٽرن اڃا کليل ٿي سگهي ٿو.",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "مالي سال $1"),
    (r"^Earned on " + D + r"$", "آمدني جي تاريخ: $1"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ٽيڪس سال $1: <em>اڃا شامل ناهي</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "هي سائيٽ ٽيڪس سال $1 ($2 تائين) تائين جي آمدني ٻڌائي ٿي. $3 جون شرحون ۽ تاريخون اعلان ٿيڻ تي شامل ڪيون وينديون."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "مالي سال $1: <em>هن صفحي جي حد کان پراڻو</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "هي صفحو $1 تائين پوئتي وڃي ٿو. 1961 جي ايڪٽ ۾ اسيسمينٽ سال ايندڙ سال هوندو آهي: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ٽيڪس سال <em>$1</em>، انڪم ٽيڪس ايڪٽ 2025 هيٺ"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025 جي ايڪٽ ۾ اسيسمينٽ سال ناهي: $1 کان $2 تائين جي آمدني ٽيڪس سال $3 جي آهي، ۽ ان جي ريٽرن تي اهو ئي نالو هوندو آهي."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ٽيڪس سال $1 ($2 کان $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 کان $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "گهڻن ماڻهن لاءِ $1 جو ريٽرن $2 تائين ڀرڻو آهي."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ٽيڪس ڳڻيو: $1انڪم ٽيڪس ڪيلڪيوليٽر$2، $3پراڻو يا نئون نظام$4 ۽ $5اڳواٽ ٽيڪس ڪيلڪيوليٽر$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "مالي سال $1: <em>اسيسمينٽ سال $2</em>، انڪم ٽيڪس ايڪٽ 1961 هيٺ"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 کان اڳ جي مالي سال جي آمدني تي 1961 جي ايڪٽ هيٺ ايندڙ سال، يعني اسيسمينٽ سال ۾ ٽيڪس لڳي ٿو. ان جي ريٽرن ۽ نوٽيسن ۾ AY $1 لکيل هوندو آهي، ڀلي اهي 1 اپريل 2026 کان پوءِ ڀريا يا موڪليا وڃن."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26 جو دير سان (belated) ريٽرن $1 تائين ڀري سگهجي ٿو؛ ڀريل ريٽرن ۾ $2 تائين نظرثاني (revise) ڪري سگهجي ٿي."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "دير سان (belated) ريٽرن جي مدت $1 تي گذري وئي؛ ڀريل ريٽرن ۾ $2 تائين نظرثاني (revise) ڪري سگهجي ٿي."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "ڏسو: $1اڄ 2025-26 لاءِ توهان جا اختيار$2."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 جي دير سان (belated) ۽ نظرثاني ٿيل (revised) ريٽرن جي مدت گذري چڪي آهي. تازو ڪيل ريٽرن (ITR-U) $2 تائين کليل آهي، اضافي ٽيڪس سان."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1 جو ريٽرن ڀرڻ يا بدلائڻ جون سڀ مدتون گذري چڪيون آهن: دير سان، نظرثاني ٿيل ۽ تازو ڪيل (ITR-U، جيڪو $2 تائين کليل هو)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1 جو ريٽرن ڀرڻ يا بدلائڻ جون سڀ مدتون گذري چڪيون آهن: دير سان، نظرثاني ٿيل ۽ تازو ڪيل ريٽرن."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "ڏسو: $1نظرثاني ٿيل ريٽرن جي جانچ$2 ۽ $3تازو ڪيل ريٽرن ڪيلڪيوليٽر$4."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "هن سال جي ڪنهن نوٽيس لاءِ $1نوٽيس جي وضاحت$2 ڏسو."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1 جي صورتحال موجب. هي معلومات آهي، صلاح نه."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "مالي سال $1 جو اسيسمينٽ سال $2 آهي (انڪم ٽيڪس ايڪٽ 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 کان جي آمدني ٽيڪس سال $2 جي آهي (انڪم ٽيڪس ايڪٽ 2025، ڪو اسيسمينٽ سال ناهي)."),
]
