"""Sindhi page hi/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "عام طور تي ائين ٿيندو آهي؛ توهان جي آجر جو پيرول مختلف ٿي سگهي ٿو."

PAGE = dict(
    name="باقي سال جو TDS",
    title=f"باقي سال جو TDS: جنوري کان مارچ جون پگهار سلپون، سنڌي ۾ | {C.SITE_NAME}",
    desc="سال جو ٽيڪس ۽ اڃا تائين ڪٽيل TDS وجهو: مارچ تائين باقي مهينن ۾ هر مهيني پگهار مان ڪيترو TDS ڪٽبو، ۽ ڇا توهان اڳ ۾ ئي وڌيڪ ڀري چڪا آهيو.",
    blurb="مارچ تائين باقي مهينن ۾ توهان جي پگهار سلپ مان هر مهيني ڪيترو TDS ڪٽبو.",
    h1="باقي سال جو TDS",
    lede="سال جو پنهنجو ٽيڪس ۽ آجر جو اڃا تائين ڪٽيل TDS وجهو. ڏسو ته پگهار مان اڃا ڪيترو ٽيڪس ڪٽبو، مارچ تائين هر مهيني "
         "اهو ڪيترو ٿئي ٿو، ۽ ڇا توهان اڳ ۾ ئي ضرورت کان وڌيڪ ڀري چڪا آهيو.",
    small=f"هڪ آجر کان پگهار وٺندڙ رهاڪو لاءِ، ٽيڪس سال {Y}. باقي ٽيڪس باقي مهينن ۾ برابر ورهايو ويو آهي، ويجهي رپئي تائين، "
          "۽ بچيل هڪ ٻه رپيا آخري مهيني ۾ وڃن ٿا. عام طور تي ائين ئي ٿيندو آهي؛ توهان جي آجر جو پيرول مختلف ٿي سگهي ٿو، "
          "جهڙوڪ بونس، دير سان ڏنل اعلان يا نه مڃيل ثبوتن کان پوءِ. " + SHORT,
    secs=[("هي ڪيئن ڪم ڪري ٿو", [
        "آجر پگهار ڏيندي TDS ڪٽي ٿو (انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 392(1))، سال جي اندازي واري آمدني، ڪٽوتين ۽ نظام جي بنياد تي.",
        "هر مهيني پيرول سڄي سال جو ٽيڪس ڳڻي ٿو، اڃا تائين ڪٽيل TDS گهٽائي ٿو ۽ باقي کي باقي مهينن سان ورهائي ٿو. هي صفحو توهان جي انگن سان اهو ئي ڪري ٿو.",
        "هي مهينو به ڳڻجي ٿو: جنوري ۾ 3 مهينا باقي (جنوري، فيبروري، مارچ)، فيبروري ۾ 2 ۽ مارچ ۾ 1. اپريل کان ڊسمبر تائين، "
        "مارچ تائين جا مهينا، هي مهينو سميت: اپريل ۾ 12، ڊسمبر ۾ 4. تاريخ ڀارت جي مڃي وڃي ٿي.",
        "اڃا تائين جو TDS سال جي ٽيڪس کان وڌيڪ هجي ته پيرول عام طور تي وڌيڪ ڪجهه نٿو ڪٽي. وڌيڪ ڪٽيل پئسو ريٽرن ڀرڻ تي ريفنڊ طور موٽي ٿو.",
        "ڪو مهينو باقي نه هجي ته باقي ٽيڪس هن سال جي پگهار مان نٿو ڪٽجي سگهي: ريٽرن ڀرڻ کان اڳ اهو پاڻ ڀريو."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "هي انگ هڪ لنڪ مان آيا آهن، تنهنڪري محفوظ نه ٿيا ۽ توهان جا پنهنجا محفوظ انگ ساڳيا آهن.",
    "Keep these": "اهي رکو",
    "March": "مارچ", "Information, not advice.": "معلومات، صلاح نه.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "توهان جو ٽيڪس ۽ TDS",
    "Tax for the year, estimated": "سال جو ٽيڪس، اندازو",
    "TDS deducted so far": "اڃا تائين ڪٽيل TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "اپريل کان پگهار سلپن تي TDS گڏ ڪريو، يا پنهنجي آخري پگهار سلپ مان پڙهو",
    "Months left, this month included": "باقي مهينا، هي مهينو سميت",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "خالي: ڀارت جي اڄ جي تاريخ کان ڳڻيو ويندو: جنوري 3، فيبروري 2، مارچ 1؛ اپريل کان ڊسمبر، مارچ تائين جا مهينا هي مهينو سميت",
    "Your TDS to March": "مارچ تائين توهان جو TDS",
    "Enter your tax for the year to see the months left.": "باقي مهينا ڏسڻ لاءِ سال جو ٽيڪس وجهو.",
    "Check your figures": "پنهنجا انگ جانچيو",
    "The tax for the year and the TDS so far can’t be below zero.": "سال جو ٽيڪس ۽ اڃا تائين جو TDS صفر کان گهٽ نٿا ٿي سگهن.",
    "Check the months left": "باقي مهينا جانچيو",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "باقي مهينا 0 کان 12 تائين پورو انگ آهي. ڀارت جي اڄ جي تاريخ کان ڳڻڻ لاءِ خالي ڇڏيو.",
    "No months are left in this tax year": "هن ٽيڪس سال ۾ ڪو مهينو باقي ناهي",
    "The TDS so far matches the tax for the year.": "اڃا تائين جو TDS سال جي ٽيڪس جي برابر آهي.",
    "No more TDS is needed": "وڌيڪ TDS جي ضرورت ناهي", "Nothing to deduct": "ڪٽڻ لاءِ ڪجهه ناهي",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "جيڪڏهن آجر جو پنهنجو سال جو انگ وڌيڪ آهي ته اهو اڃا به ڪٽي سگهي ٿو. جيڪڏهن توهان کي گهڻو لڳي، ته پيرول کان ان جو حساب گهرو.",
    "Tax for the year": "سال جو ٽيڪس", "Paid over the tax for the year": "سال جي ٽيڪس کان وڌيڪ ڀريل",
    "Tax left": "باقي ٽيڪس", "Months left": "باقي مهينا", "TDS each month from now": "هاڻي کان هر مهيني TDS",
    "In March, with the rupees left over": "مارچ ۾، بچيل رپين سان", "Average a month so far": "اڃا تائين مهيني جو سراسري",
    "Refund when you file, on these figures": "ريٽرن ڀرڻ تي ريفنڊ، انهن انگن موجب",
    "As you entered": "جيئن توهان وڌو", "Less TDS so far": "گهٽايو: اڃا تائين جو TDS", "Paid over": "وڌيڪ ڀريل",
    "TDS so far minus the tax for the year": "اڃا تائين جو TDS گهٽ سال جو ٽيڪس",
    "Tax for the year minus TDS so far": "سال جو ٽيڪس گهٽ اڃا تائين جو TDS",
    "Each month": "هر مهيني", "Average so far": "اڃا تائين جو سراسري", "Each month from now": "هاڻي کان هر مهيني",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "معلومات، صلاح نه. برابر ورهاست پيرول جو عام طريقو آهي؛ توهان جو آجر آخري TDS پنهنجي رڪارڊ، مڃيل ثبوتن ۽ ڪنهن بونس موجب ڳڻي ٿو.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "باقي مهينا، هي مهينو سميت: جنوري 3، فيبروري 2، مارچ 1؛ اپريل کان ڊسمبر، مارچ تائين جا مهينا. ويجهي رپئي تائين گول؛ آخري مهينو باقي بچيل وٺي ٿو.",
    "I worked out my TDS for the rest of the year.": "مون باقي سال لاءِ پنهنجو TDS ڳڻيو.",
    "Cut the tax before 31 March": "31 مارچ کان اڳ ٽيڪس گهٽايو",
    "Check your declaration and proofs": "پنهنجو اعلان ۽ ثبوت جانچيو",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 کان مارچ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ٽيڪس سال $1 جو توهان جو سڄو ٽيڪس، سيس (cess) سميت"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "سال جو پنهنجو ٽيڪس خبر ناهي؟ ان کي $1انڪم ٽيڪس ڪيلڪيوليٽر$2 تي ڳڻيو ۽ پوءِ هتي موٽي اچو."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 جو ٽيڪس اڃا باقي آهي. اهو هاڻي هن سال جي پگهار مان نٿو ڪٽجي سگهي: ريٽرن ڀرڻ کان اڳ اهو پاڻ ڀريو."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "توهان سال جي ٽيڪس کان $1 وڌيڪ ڀريو آهي. اهو ريٽرن ڀرڻ تي ريفنڊ طور موٽي ٿو."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "وڌيڪ TDS نه: توهان <em>$1</em> وڌيڪ ڀري چڪا آهيو"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "اڃا تائين جو TDS سال جي ٽيڪس کان وڌيڪ آهي، تنهنڪري پيرول عام طور تي $1 تائين وڌيڪ ڪجهه نٿو ڪٽي. وڌيڪ ڪٽيل $2 ريٽرن ڀرڻ تي ريفنڊ طور موٽن ٿا. " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "اڃا تائين جو TDS سال جي ٽيڪس کي اڳ ۾ ئي پورو ڪري ٿو، تنهنڪري پيرول عام طور تي $1 تائين ڪجهه نٿو ڪٽي. " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "سال جو ڪو ٽيڪس ناهي، تنهنڪري $1 تائين ڪٽڻ لاءِ ڪو TDS ناهي."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 تائين هر مهيني لڳ ڀڳ <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "مارچ ۾ لڳ ڀڳ <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "باقي ٽيڪس $1، $2 ۾ برابر ورهايل، مارچ ۾ $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "باقي ٽيڪس $1، $2 ۾ برابر ورهايل. " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>اڳ کان وڌيڪ:</b> اڃا تائين جي توهان جي مهيني جي سراسري $2 کان هر مهيني $1 وڌيڪ ($4 ۾ $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>اڳ کان گهٽ:</b> اڃا تائين جي توهان جي مهيني جي سراسري $2 کان هر مهيني $1 گهٽ ($4 ۾ $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "اڃا تائين جي توهان جي مهيني جي سراسري $1 جي برابر."),
    (r"^" + _N + r" as you entered$", "$1، جيئن توهان وڌو"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ڀارت جي اڄ جي تاريخ ($2) کان $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2، ويجهي رپئي تائين گول ڪيل"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 تائين منهنجو TDS: هر مهيني لڳ ڀڳ $2."),
]
