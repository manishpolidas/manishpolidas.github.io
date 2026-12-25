"""Sindhi page sd/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="ٽيڪس ڊيمانڊ تي وياج",
    title="ٽيڪس ڊيمانڊ وياج ڪيلڪيوليٽر (سيڪشن 411)، سنڌي ۾" + " | " + C.SITE_NAME,
    desc=f"ڊيمانڊ نوٽيس مليو؟ ادائگي جي {_N} ڏينهن جي آخري تاريخ، پوءِ مهيني جو {_R} وياج، ۽ قسطون يا وياج جي معافي ڪڏهن گهرجي، ڏسو.",
    blurb=f"ڊيمانڊ نوٽيس جي آخري تاريخ، پوءِ مهيني جو {_R} وياج، ۽ قسطن ۽ معافي جا رستا.",
    h1="ٽيڪس ڊيمانڊ وياج ڪيلڪيوليٽر",
    lede="انڪم ٽيڪس کاتي کان ڊيمانڊ نوٽيس (notice of demand) مليو هجي ته. رقم، نوٽيس ملڻ جي تاريخ ۽ جيڪو ادا ڪيو آهي سو وجهو. ادائگي جي آخري تاريخ، پوءِ هر مهيني جو وياج، ۽ قسطون، وڌيڪ وقت يا وياج جي معافي ڪڏهن گهري سگهجي ٿي، ڏسو.",
    small="1 اپريل 2026 کان مليل ڊيمانڊ نوٽيس لاءِ، انڪم ٽيڪس ايڪٽ، 2025 تحت. هر ادائگي نوٽيس جي رقم مان گهٽجي ٿي، پهرين واري پهرين. هي هڪ ورڪ شيٽ (worksheet) آهي: ادا ڪرڻ واري رقم اي فائلنگ پورٽل تي ڏيکاريل ڊيمانڊ آهي." + " " + SHORT,
    secs=[("ايڪٽ ڇا ٿو چوي", [
        f"نوٽيس ملڻ واري ڏينهن کان {_N} ڏينهن اندر ادا ڪريو، يا نوٽيس ۾ لکيل گهٽ مدت ۾ (سيڪشن 411(1)، پراڻو 220(1)).",
        f"پوءِ آخري تاريخ جي ٻئي ڏينهن کان ادائگي واري ڏينهن تائين، هر مهيني يا مهيني جي حصي جو {_R} سادو وياج (سيڪشن 411(3)، پراڻو 220(2)). مهيني جو حصو پورو مهينو ڳڻيو وڃي ٿو (قاعدو 269(b))، ۽ رقم {_RS} جي ضرب تائين هيٺ ڪئي وڃي ٿي (قاعدو 269(c)).",
        "ڪهڙو مهينو، اهو ايڪٽ جو متن طي نٿو ڪري: هي صفحو مدت جي شروعات کان مهينا ڳڻي ٿو، جيستائين توهان ڪئلينڊر مهينا نه چونڊيو، ۽ ٻئي طريقي جو نتيجو به ڏيکاري ٿو. هر ادائگي نوٽيس جي رقم مان گهٽجي ٿي، پهرين واري پهرين؛ کاتو ادائگي کي ٽيڪس ۽ وياج ۾ ڪيئن ورهائي ٿو، اهو هتي پڪو ناهي.",
    ]), ("قسطون، معافي ۽ اپيل", [
        "وڌيڪ وقت يا قسطون: آخري تاريخ کان اڳ ٽيڪس آفيسر (Assessing Officer) کي درخواست ڏيو (سيڪشن 411(5)). پوءِ ڪا قسط رهجي وئي ته باقي پوري رقم ان ئي ڏينهن کان ڊيفالٽ ۾ (سيڪشن 411(11)).",
        "وياج جي معافي: ٽيئي شرطون هجن ته درخواست تي وياج گهٽائي يا معاف ڪري سگهجي ٿو: ادائگي سان سچي ڏکيائي، دير توهان جي وس کان ٻاهر، ۽ توهان اسيسمينٽ ۽ وصولي ۾ سهڪار ڪيو (سيڪشن 411(7)). درخواست ملڻ واري مهيني جي آخر کان 12 مهينن اندر حڪم (سيڪشن 411(8)).",
        "اپيل ڪئي هجي ته: اپيل التوا ۾ هجڻ دوران تڪراري رقم تي ٽيڪس آفيسر توهان کي ڊيفالٽر نه مڃڻ جو فيصلو ڪري سگهي ٿو (سيڪشن 411(12))؛ ان سان وصولي رڪجي ٿي، وياج نه. اپيل ۾ ڊيمانڊ گهٽي ته وياج به گهٽجي ٿو ۽ وڌيڪ ادا ڪيل واپس ملي ٿو (سيڪشن 411(6)). سيڪشن 439 جي ڏنڊ واري ڊيمانڊ تي اپيل جي حڪم جي تاريخ تائين وياج ناهي (سيڪشن 411(3)(b)، فنانس ايڪٽ، 2026).",
        "1 اپريل 2026 کان اڳ مليل نوٽيس 1961 جي ايڪٽ (سيڪشن 220) هيٺ اچي ٿو؛ ان جو حساب هتي ناهي.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ڇهيل ڪئلينڊر مهينا",
    "months from the start date": "شروع جي تاريخ کان مهينا",
    "calendar months": "ڪئلينڊر مهينا",
    "months counted from the start date": "شروع جي تاريخ کان ڳڻيل مهينا",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "مهيني جو حصو ڳڻيو",
    "Each calendar month touched":
        "هر ڇهيل ڪئلينڊر مهينو",
    "Months from the start date":
        "شروع جي تاريخ کان مهينا",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ايڪٽ “every month or part of a month” چوي ٿو پر اهو نٿو ٻڌائي ته ڪهڙو مهينو. ڪئلينڊر مهينا ساڳيو يا وڌيڪ ڏين ٿا.",
    "The notice of demand":
        "ڊيمانڊ نوٽيس",
    "Amount in the notice":
        "نوٽيس جي رقم",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ڊيمانڊ نوٽيس ۾ گهريل ٽيڪس، وياج يا ڏنڊ",
    "Date the notice was served on you":
        "نوٽيس توهان کي ملڻ جي تاريخ",
    "The day you received it, not the date printed on it":
        "جنهن ڏينهن توهان کي مليو، ان تي ڇپيل تاريخ نه",
    "Days allowed to pay":
        "ادائگي لاءِ ڏنل ڏينهن",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"خالي ڇڏيو ته {_N}. گهٽ مدت تڏهن ئي وجهو جڏهن نوٽيس ۾ ڏنل هجي",
    "What you have paid":
        "توهان ڇا ادا ڪيو",
    "Paid on":
        "ادائگي جي تاريخ",
    "Blank if nothing is paid yet":
        "اڃا ڪجهه ادا نه ڪيو هجي ته خالي ڇڏيو",
    "Blank if nothing more was paid":
        "وڌيڪ ڪجهه ادا نه ڪيو هجي ته خالي ڇڏيو",
    "Work out interest up to":
        "هن تاريخ تائين وياج ڪڍو",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "باقي رقم لاءِ: جنهن ڏينهن ادا ڪرڻ جو ارادو آهي. خالي ڇڏيو ته اڄ",
    "Appeal, and counting months":
        "اپيل، ۽ مهينا ڪيئن ڳڻجن",
    "Have you filed an appeal against this demand?":
        "ڇا توهان هن ڊيمانڊ خلاف اپيل ڪئي آهي؟",
    "Interest on this demand":
        "هن ڊيمانڊ تي وياج",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "وياج ڏسڻ لاءِ نوٽيس جي رقم ۽ ان جي ملڻ جي تاريخ وجهو.",
    "Understand the notice":
        "نوٽيس سمجهو",
    "Check a 143(1) intimation":
        "143(1) جي اطلاع جانچيو",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "شرحون لوڊ نه ٿيون. صفحو ٻيهر لوڊ ڪريو.",
    "Enter the amount in the notice and the date it was served on you.":
        "نوٽيس جي رقم ۽ ان جي توهان کي ملڻ جي تاريخ وجهو.",
    "The amount can’t be below zero.":
        "رقم صفر کان گهٽ نٿي ٿي سگهي.",
    "A payment can’t be below zero.":
        "ادائگي صفر کان گهٽ نٿي ٿي سگهي.",
    "Each payment needs both an amount and the date it was paid.":
        "هر ادائگي جي رقم ۽ ادائگي جي تاريخ، ٻئي گهرجن.",
    "A payment can’t be dated before the notice was served.":
        "ادائگي جي تاريخ نوٽيس ملڻ کان اڳ جي نٿي ٿي سگهي.",
    "The payments add up to more than the amount in the notice.":
        "ادائگين جو جوڙ نوٽيس جي رقم کان وڌيڪ آهي.",
    "The date to work out interest up to can’t be before the notice was served.":
        "جنهن تاريخ تائين وياج ڪڍڻو آهي، اها نوٽيس ملڻ کان اڳ جي نٿي ٿي سگهي.",
    "As you entered":
        "جيئن توهان وڌو",
    "Last date to pay, section 411(1)":
        "ادائگي جي آخري تاريخ، سيڪشن 411(1)",
    "Paid by the last date: no interest":
        "آخري تاريخ تائين ادا ڪيو: ڪو وياج ناهي",
    "Interest in all, section 411(3)":
        "ڪل وياج، سيڪشن 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>اپيل ڪئي آهي.</b> اپيل التوا ۾ هجڻ دوران تڪراري رقم تي ٽيڪس آفيسر توهان کي ڊيفالٽر نه مڃڻ جو فيصلو ڪري سگهي ٿو (سيڪشن 411(12)). ان سان وصولي رڪجي ٿي، پر وياج نٿو رڪجي. اپيل ۾ ڊيمانڊ گهٽي ته وياج به گهٽبو ۽ وڌيڪ ادا ڪيل واپس ملندو (سيڪشن 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "جيڪڏهن هي ڊيمانڊ سيڪشن 439 جي ڏنڊ جي آهي، ته اپيل جي حڪم جي تاريخ تائين ڪو وياج نٿو لڳي (سيڪشن 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>معافي.</b> هي وياج ادا ڪرڻ سان سچي ڏکيائي ٿئي، دير توهان جي وس کان ٻاهر رهي هجي، ۽ توهان اسيسمينٽ ۽ وصولي ۾ سهڪار ڪيو هجي، ته ان کي گهٽائڻ يا معاف ڪرڻ جي درخواست ڏئي سگهو ٿا (سيڪشن 411(7)).",
    "No interest on these dates.":
        "انهن تاريخن تي ڪو وياج ناهي.",
    "No interest <em>on these dates</em>":
        "<em>انهن تاريخن تي</em> ڪو وياج ناهي",
    "No interest on these dates": "انهن تاريخن تي ڪو وياج ناهي",
    "Last date to pay":
        "ادائگي جي آخري تاريخ",
    "Interest starts":
        "وياج شروع",
    "Paid":
        "ادا ڪيل",
    "Still unpaid":
        "اڃا باقي",
    "Interest":
        "وياج",
    "Total with the unpaid amount":
        "باقي رقم سميت ڪل",
    "Step":
        "قدم",
    "How":
        "ڪيئن",
    "Amount":
        "رقم",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ادائگي $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "وياج: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ادائگي جي آخري تاريخ: $1. مهينا ڳڻڻ جو طريقو: $2."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "هي انڪم ٽيڪس ايڪٽ، 2025 تحت $1 کان مليل نوٽيس لاءِ آهي. اڳ واري نوٽيس تي ان تاريخ کان اڳ واري وقت لاءِ 1961 جو ايڪٽ (سيڪشن 220) لاڳو آهي."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ادائگي لاءِ ڏنل ڏينهن $1 کان وڌيڪ نٿا ٿي سگهن (سيڪشن 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 کان $1 ڏينهن، جنهن ڏينهن نوٽيس مليو"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 تي $1 ادا ڪيا"),
    (r"^Still unpaid: " + A + r"$",
     "اڃا باقي: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 تي آخري تاريخ نه گذري: ڪو وياج ناهي"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 کان $2 تائين: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ڳڻڻ جو ٻيو طريقو.</b> $1 سان وياج $3 بدران $2 ٿئي ٿو. ايڪٽ اهو نٿو ٻڌائي ته ڪهڙو مهينو مراد آهي."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "وياج ڪڍڻ کان اڳ هر رقم $1 جي ضرب تائين هيٺ ڪئي وئي (قاعدو 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>وڌيڪ وقت يا قسطون گهرجن؟</b> $1 کان اڳ ٽيڪس آفيسر (Assessing Officer) کي درخواست ڏيو (سيڪشن 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>آخري تاريخ گذري وئي.</b> باقي رقم تي هر مهيني $1 وياج هلي ٿو، ۽ توهان کي ڊيفالٽر (in default) مڃيو وڃي ٿو (سيڪشن 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ٽيڪس ڊيمانڊ تي وياج: $2 جي نوٽيس تي $1، ادائگي جي آخري تاريخ $3. TaxBachat تي ڳڻيل؛ صلاح نه."),
]
