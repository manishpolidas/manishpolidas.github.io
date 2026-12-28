"""Sindhi page hi/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "توهان جو آجر TDS مختلف طريقي سان ڪٽي سگهي ٿو."

PAGE = dict(
    name="گريچوئٽي ڪيلڪيوليٽر",
    title=f"گريچوئٽي ڪيلڪيوليٽر سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="نوڪري شروع ڪرڻ جي تاريخ، آخري ڪم جو ڏينهن ۽ پگهار وجهو: توهان جي گريچوئٽي ڪيتري بڻجي ٿي، ان مان ڪيتري ٽيڪس کان آزاد آهي ۽ باقي تي ڪيترو ٽيڪس لڳندو.",
    blurb="نوڪري ڇڏڻ تي ملندڙ گريچوئٽي، ان جو ٽيڪس کان آزاد حصو ۽ باقي تي ٽيڪس.",
    h1="گريچوئٽي ڪيلڪيوليٽر",
    lede="نوڪري شروع ڪرڻ جي تاريخ، آخري ڪم جو ڏينهن ۽ پگهار وجهو، ۽ ڏسو ته توهان جي گريچوئٽي ڪيتري هئڻ گهرجي، توهان ان جا حقدار ٿيا "
         "يا نه، ان مان ڪيتري ٽيڪس کان آزاد آهي ۽ باقي تي ڪيترو ٽيڪس لڳندو.",
    small=f"ٽيڪس {Y} جو آهي، ۽ گريچوئٽي جو ٽيڪس لائق حصو توهان جي وڌل پگهار مٿان پگهار سمجهي شامل ڪيو ويو آهي. ٽيڪس کان آزاد حد بنيادي پگهار ۽ "
          "مهانگائي ڀتي (DA) مان نڪري ٿي. قانوني رقم ليبر ڪوڊن (labour codes) جي اجرت مان نڪري ٿي، جيڪا وڌيڪ ٿي سگهي ٿي. " + SHORT,
    secs=[("گريچوئٽي ڪيئن نڪري ٿي", [
        "نوڪري شروع ڪرڻ جي تاريخ کان آخري ڪم جي ڏينهن تائين جي سروس ڳڻيو. ڇهن مهينن کان وڌيڪ جو اڌورو سال پورو سال ڳڻيو وڃي ٿو؛ ڇهه مهينا يا گهٽ ڇڏيا وڃن ٿا.",
        "آخري مهيني جي اجرت: بنيادي پگهار ۽ مهانگائي ڀتو (DA). ليبر ڪوڊن ۾، جيڪڏهن باقي ڀتا (HRA، خاص ڀتو وغيره) ڪل پگهار جي اڌ کان "
        "وڌيڪ هجن، ته وڌيڪ حصو اجرت ۾ واپس شامل ڪيو وڃي ٿو، ته جيئن اجرت ڪل پگهار جي 50% کان گهٽ نه هجي.",
        "فارمولا: هر سال لاءِ 15 ڏينهن جي اجرت، يعني مهيني جي اجرت × 15 ÷ 26 × سروس جا سال. 26 مهيني جا ڪم جا ڏينهن آهن.",
        "قانوني وڌ ۾ وڌ حد ₹20 لک آهي. آجر پنهنجي مرضي سان وڌيڪ ڏئي سگهي ٿو، پر سڄي ڪيريئر ۾ ₹20 لک کان مٿي ڪا ٽيڪس ڇوٽ ناهي."]),
          ("ڪير حقدار آهي", [
        "گهڻن ماڻهن لاءِ لڳاتار پنج سال سروس، جڏهن توهان استعيفا ڏيو، رٽائر ٿيو يا نوڪري مان ڪڍيا وڃو.",
        "مقرر مدي (fixed-term) جا ملازم هڪ سال کان پوءِ حقدار آهن: سوشل سيڪيورٽي ڪوڊ 2020 (21 نومبر 2025 کان لاڳو) انهن کي ڪيل سروس جي تناسب ۾ گريچوئٽي ڏئي ٿو.",
        "وفات يا معذوري تي ڪا گهٽ ۾ گهٽ سروس ناهي: گريچوئٽي توهان کي يا توهان جي نامزد ماڻهوءَ (nominee) کي ملي ٿي.",
        "سخت بدعنواني تي برطرفي جي صورت ۾ گريچوئٽي گهٽائي يا روڪي سگهجي ٿي. هي قانوني سوال آهي؛ ڪنهن وڪيل کان پڇو."]),
          ("ٽيڪس ڪيئن لڳي ٿو", [
        "سرڪاري ملازم: سڄي گريچوئٽي ٽيڪس کان آزاد.",
        "گريچوئٽي قانون جي دائري ۾ ايندڙ خانگي آجر: انهن ٽنهي مان سڀ کان گهٽ ٽيڪس کان آزاد آهي: ₹20 لک (سڄي ڪيريئر ۾)، 15 ÷ 26 × آخري مهيني جي بنيادي پگهار ۽ DA × سال، ۽ جيڪو توهان کي مليو.",
        "دائري کان ٻاهر خانگي آجر: ₹20 لک، پوين 10 مهينن جي سراسري بنيادي پگهار ۽ DA جو اڌ × پورا ڪيل سال، ۽ جيڪو مليو، انهن مان سڀ کان گهٽ.",
        "ٽيڪس کان آزاد حصو انڪم ٽيڪس ايڪٽ 2025 جي سيڪشن 19 (پراڻو سيڪشن 10(10)) ۾ ٻنهي نظامن ۾ پگهار مان گهٽجي ٿو. باقي توهان جي سليب جي شرحن تي پگهار وانگر ٽيڪس لائق آهي. "
        "نوڪري دوران مليل گريچوئٽي سڄي ٽيڪس لائق آهي."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "توهان جي نوڪري",
    "Who is your employer": "توهان جو آجر ڪير آهي",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "دڪان، ڪارخانا، کاڻيون، باغ، بندرگاهه، ريلوي ۽ 10 يا وڌيڪ ملازمن وارا گهڻا ادارا دائري ۾ آهن. پڪ نه هجي ته پهريون اختيار چونڊيو.",
    "A private employer covered by the gratuity law": "گريچوئٽي قانون جي دائري ۾ خانگي آجر",
    "A private employer not covered by it": "ان قانون جي دائري کان ٻاهر خانگي آجر",
    "Government (central, state or local body)": "سرڪاري (مرڪزي، رياستي يا مقامي ادارو)",
    "How your service ends": "توهان جي سروس ڪيئن ختم ٿئي ٿي",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "جيڪڏهن توهان اڃا نوڪري ۾ آهيو، ته رڳو مليل گريچوئٽي وجهڻي آهي، “توهان کي اصل ۾ ڇا مليو” هيٺ.",
    "Resignation, retirement or termination": "استعيفا، رٽائرمينٽ يا نوڪري مان ڪڍڻ",
    "A fixed-term contract ends": "مقرر مدي (fixed-term) جو معاهدو ختم ٿيڻ",
    "Death or disablement": "وفات يا معذوري",
    "Still working (paid during the job)": "اڃا نوڪري ۾ (نوڪري دوران ادا ڪيل)",
    "Date you joined": "نوڪري شروع ڪرڻ جي تاريخ",
    "Your last working day": "توهان جو آخري ڪم جو ڏينهن",
    "The gratuity runs to the end of this day": "گريچوئٽي هن ڏينهن جي آخر تائين ڳڻجي ٿي",
    "Your pay each month": "توهان جي مهيني جي پگهار",
    "Per month, in the last month you were paid": "مهيني جي، آخري مهيني ۾ جڏهن پگهار ملي",
    "Dearness allowance": "مهانگائي ڀتو",
    "Per month, if your pay has it": "مهيني جو، جيڪڏهن توهان جي پگهار ۾ هجي",
    "Total monthly pay, all allowances included": "ڪل مهيني جي پگهار، سڀ ڀتا شامل",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "بنيادي پگهار، DA، HRA، خاص ڀتو، آجر جو PF ۽ باقي، ڪنهن به ڪٽوتي کان اڳ. هيٺ ڏنل 50% اصول لاءِ استعمال ٿئي ٿي.",
    "Apply the 50% rule of the labour codes": "ليبر ڪوڊن جو 50% اصول لاڳو ڪريو",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "ڪوڊن موجب، گريچوئٽي ڳڻڻ وقت بنيادي پگهار ۽ DA توهان جي ڪل پگهار جو گهٽ ۾ گهٽ اڌ هئڻ گهرجن. رڳو بنيادي پگهار ۽ DA وٺڻ لاءِ نشان هٽايو.",
    "Average monthly basic and DA of the last 10 months": "پوين 10 مهينن جي سراسري مهيني جي بنيادي پگهار ۽ DA",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "رڳو قانون جي دائري کان ٻاهر آجرن لاءِ. هن مهيني جي بنيادي پگهار ۽ DA وٺڻ لاءِ خالي ڇڏيو.",
    "What you actually received, and earlier gratuity": "توهان کي اصل ۾ ڇا مليو، ۽ اڳين گريچوئٽي",
    "Gratuity your employer paid or offered": "توهان جي آجر جي ادا ڪيل يا آڇيل گريچوئٽي",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "هتي ڳڻيل رقم وٺڻ لاءِ خالي ڇڏيو. سرڪاري ملازمن کي اها وجهڻي آهي.",
    "Gratuity already treated as tax-free earlier in your career": "ڪيريئر ۾ اڳ ۾ ٽيڪس کان آزاد مڃيل گريچوئٽي",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "اڳين آجرن کان. ₹20 لک جي حد سڄي ڪيريئر لاءِ آهي.",
    "Your tax this year": "هن سال توهان جو ٽيڪس",
    "Your other salary this year": "هن سال توهان جي ٻي پگهار",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "هن ٽيڪس سال سڀني آجرن کان ڪل پگهار، معياري ڪٽوتي کان اڳ، گريچوئٽي کان سواءِ. جيڪي مهينا ڪم ڪري چڪا آهيو انهن جي پگهار شامل ڪريو.",
    "Over 60 or 80 changes the old regime only": "60 يا 80 کان مٿي هئڻ سان رڳو پراڻو نظام بدلجي ٿو",
    "Other income and deductions": "ٻي آمدني ۽ ڪٽوتيون",
    "Interest, rent after 30%, and so on": "وياج، 30% کان پوءِ ڪرايو، وغيره",
    "Deductions in the old regime": "پراڻي نظام ۾ ڪٽوتيون",
    "80C, 80D and the rest; ignored in the new regime": "80C، 80D ۽ باقي؛ نئين نظام ۾ نه ڳڻيون وينديون",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C، 80D ۽ باقي (هاڻي سيڪشن 123 کان 154)؛ نئين نظام ۾ نه ڳڻيون وينديون",  # R62 section numbers: add-only
    "Work out your full and final settlement": "پنهنجو مڪمل ۽ آخري حساب (full and final) ڳڻيو",
    "Leave encashment calculator": "موڪلن جي رقم (leave encashment) ڪيلڪيوليٽر",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "پنهنجي گريچوئٽي ڏسڻ لاءِ نوڪري شروع ڪرڻ جي تاريخ ۽ آخري ڏينهن وجهو.",
    "Enter the date you joined and your last working day.": "نوڪري شروع ڪرڻ جي تاريخ ۽ آخري ڪم جو ڏينهن وجهو.",
    "Now enter your last working day to see your gratuity.": "هاڻي پنهنجي گريچوئٽي ڏسڻ لاءِ آخري ڪم جو ڏينهن وجهو.",
    "Your last working day must be on or after the day you joined.": "توهان جو آخري ڪم جو ڏينهن نوڪري شروع ڪرڻ واري ڏينهن يا ان کان پوءِ هئڻ گهرجي.",
    "Enter your monthly basic pay.": "پنهنجي مهيني جي بنيادي پگهار وجهو.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "نوڪري دوران مليل گريچوئٽي وجهو، “توهان کي اصل ۾ ڇا مليو” هيٺ.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "مليل گريچوئٽي وجهو. سرڪاري گريچوئٽي توهان جي سروس جي ضابطن موجب ٿئي ٿي، تنهنڪري هي صفحو اها ڳڻي نٿو سگهي.",
    "Gratuity paid": "ادا ڪيل گريچوئٽي", "Gratuity received": "ادا ڪيل گريچوئٽي",
    "Tax-free": "ٽيڪس کان آزاد", "Taxable": "ٽيڪس لائق", "Extra tax this year": "هن سال اضافي ٽيڪس", "You keep": "توهان وٽ رهي ٿو",
    "Your service": "توهان جي سروس", "Years counted": "ڳڻيل سال",
    "A part year over six months counts as a full year": "ڇهن مهينن کان وڌيڪ جو اڌورو سال پورو سال ڳڻجي ٿو",
    "Completed years only": "رڳو پورا ڪيل سال",
    "Monthly wages": "مهيني جي اجرت", "Average monthly salary": "سراسري مهيني جي پگهار",
    "Last 10 months’ basic and DA": "پوين 10 مهينن جي بنيادي پگهار ۽ DA",
    "Gratuity by the formula": "فارمولي موجب گريچوئٽي",
    "Ceiling": "وڌ ۾ وڌ حد", "The legal ceiling is ₹20 lakh": "قانوني وڌ ۾ وڌ حد ₹20 لک آهي",
    "You have not qualified yet": "توهان اڃا حقدار نه ٿيا آهيو",
    "As above": "جيئن مٿي", "The amount you entered": "توهان جي وڌل رقم", "As you entered it": "جيئن توهان وڌو",
    "Limit for tax-free": "ٽيڪس کان آزاد جي حد", "₹20 lakh over your career": "سڄي ڪيريئر ۾ ₹20 لک",
    "Tax-free formula amount": "فارمولي جي ٽيڪس کان آزاد رقم",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × بنيادي پگهار ۽ DA × سال",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × سراسري پگهار × پورا ڪيل سال",
    "Tax-free part": "ٽيڪس کان آزاد حصو",
    "The least of the limit, the formula amount and the amount paid": "حد، فارمولي جي رقم ۽ ادا ڪيل رقم مان سڀ کان گهٽ",
    "Taxable part": "ٽيڪس لائق حصو", "Added to your salary": "توهان جي پگهار ۾ شامل",
    "Extra tax": "اضافي ٽيڪس",
    "Tax with the gratuity less tax without it, cess included": "گريچوئٽي سان ٽيڪس گهٽ ان کان سواءِ ٽيڪس، سيس سميت",
    "Your gratuity": "توهان جي گريچوئٽي", "Tax-free part plus taxable part": "ٽيڪس کان آزاد حصو ۽ ٽيڪس لائق حصو",
    "No gratuity is due yet": "اڃا ڪا گريچوئٽي ڏيڻي ناهي",
    "Government employees pay no tax on gratuity, under both regimes.": "سرڪاري ملازم گريچوئٽي تي ڪو ٽيڪس نٿا ڏين، ٻنهي نظامن ۾.",
    "Tax on it": "ان تي ٽيڪس", "All of it for government staff": "سرڪاري ملازمن لاءِ سڄي",
    "None while you are still in the job": "نوڪري دوران ڪجهه به نه", "All of it, added to your salary": "سڄي، توهان جي پگهار ۾ شامل",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“نوڪري دوران ادا ڪيل گريچوئٽي تي ٽيڪس لڳي ٿو.” تنهنڪري سڄي رقم پگهار طور ٽيڪس لائق آهي.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>اڃا نوڪري ۾.</b> پنجن سالن جي سروس، 15 ڏينهن جو فارمولا ۽ ₹20 لک جي حد نوڪري ڇڏڻ واري گريچوئٽي تي لاڳو ٿين ٿا، تنهنڪري هتي استعمال نه ٿيا آهن.",
    "Still in the job.": "اڃا نوڪري ۾.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "پنجن سالن جي سروس، 15 ڏينهن جو فارمولا ۽ ₹20 لک جي حد نوڪري ڇڏڻ واري گريچوئٽي تي لاڳو ٿين ٿا، تنهنڪري هتي استعمال نه ٿيا آهن.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>مقرر مدي جو معاهدو.</b> سوشل سيڪيورٽي ڪوڊ موجب گريچوئٽي هڪ سال کان پوءِ ڏيڻي آهي، توهان جي سروس جي تناسب ۾.",
    "Fixed-term contract.": "مقرر مدي جو معاهدو.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "سوشل سيڪيورٽي ڪوڊ موجب گريچوئٽي هڪ سال کان پوءِ ڏيڻي آهي، توهان جي سروس جي تناسب ۾.",
    "The 50% rule.": "50% اصول.", "Ceiling.": "وڌ ۾ وڌ حد.",
    "less than a day": "هڪ ڏينهن کان گهٽ",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 سال"),
    (r"^(\d+) days?$", "$1 ڏينهن"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 کان $2 تائين، آخري ڏينهن سميت"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "مهيني جي اجرت × 15 ÷ 26 × $1 سال"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "سراسري مهيني جي پگهار × 15 ÷ 30 × $1 پورا ڪيل سال"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "بنيادي پگهار ۽ DA $1 توهان جي ڪل پگهار جي اڌ کان گهٽ آهي، تنهنڪري اجرت $2 جو 50% آهي"),
    (r"^You need (\d+) years of service for this kind of exit$", "سروس هن طرح ختم ٿيڻ تي $1 سال سروس گهرجي"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "سڄي ڪيريئر ۾ ₹20 لک، گهٽ اڳ ۾ استعمال ٿيل $1"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "توهان جي گريچوئٽي: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "هن گريچوئٽي جي پوري $1$2$3 تي ٽيڪس لڳندو"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "توهان جي $1$2$3 جي گريچوئٽي سڄي ٽيڪس کان آزاد آهي"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "نوڪري دوران مليل گريچوئٽي جو ڪو حصو ٽيڪس کان آزاد ناهي. اها توهان جي پگهار ۾ شامل ٿئي ٿي، ۽ ان تي لڳ ڀڳ $1 ٽيڪس لڳي ٿو."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 ٽيڪس کان آزاد آهي ۽ $2 تي ٽيڪس لڳندو، لڳ ڀڳ $3. ڳڻيل سروس: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "سڄي ٽيڪس کان آزاد آهي. ڳڻيل سروس: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "توهان جي سروس $1 جي آهي، ۽ سروس هن طرح ختم ٿيڻ تي $2 سال گهرجن. آخري ڏينهن تائين فارمولي سان $3 ٿين ها. توهان ويجهو آهيو؛ HR کان پڇو ته ڇا اهي توهان جي سروس پنج سال ڳڻين ٿا."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "توهان جي سروس $1 جي آهي، ۽ سروس هن طرح ختم ٿيڻ تي $2 سال گهرجن. آخري ڏينهن تائين فارمولي سان $3 ٿين ها."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ٽيڪس، ٽيڪس لائق حصي سان ۽ ان کان سواءِ توهان جي $1 جي ٽيڪس جو فرق آهي، $2 نظام جي شرحن تي. " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ٽيڪس، ان سان ۽ ان کان سواءِ توهان جي $1 جي ٽيڪس جو فرق آهي، $2 نظام جي شرحن تي. " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% اصول.</b> توهان جي بنيادي پگهار ۽ DA ڪل پگهار جي اڌ کان گهٽ آهن، تنهنڪري ليبر ڪوڊ توهان جي اجرت وڌائي $1 ڪن ٿا. "
     "ٽيڪس کان آزاد حصو تڏهن به رڳو بنيادي پگهار ۽ DA ($2) مان ڳڻيو وڃي ٿو، تنهنڪري گريچوئٽي جو $3 ٽيڪس لائق آهي."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "توهان جي بنيادي پگهار ۽ DA ڪل پگهار جي اڌ کان گهٽ آهن، تنهنڪري ليبر ڪوڊ توهان جي اجرت وڌائي $1 ڪن ٿا. "
     "ٽيڪس کان آزاد حصو تڏهن به رڳو بنيادي پگهار ۽ DA ($2) مان ڳڻيو وڃي ٿو، تنهنڪري گريچوئٽي جو $3 ٽيڪس لائق آهي."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>وڌ ۾ وڌ حد.</b> فارمولي سان $1 ٿين ٿا، پر قانون ۾ گريچوئٽي ₹20 لک تائين محدود آهي. آجر ان کان مٿي جيڪو ڏئي اها ان جي مرضي آهي، ۽ ان تي ٽيڪس لڳي ٿو."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "فارمولي سان $1 ٿين ٿا، پر قانون ۾ گريچوئٽي ₹20 لک تائين محدود آهي. آجر ان کان مٿي جيڪو ڏئي اها ان جي مرضي آهي، ۽ ان تي ٽيڪس لڳي ٿو."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "منهنجي گريچوئٽي $1 بڻجي ٿي، جنهن مان $2 ٽيڪس کان آزاد آهي."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "نوڪري دوران مليل منهنجي گريچوئٽي $1 آهي، سڄي ٽيڪس لائق."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>هڪ سال کان گهٽ جي ڳالهه طئي ناهي.</b> مقرر مدو پورو ٿيڻ تي دفعه 53 پنجن سالن جو شرط هٽائي ٿو ۽ هڪ سال جو ڪو گهٽ ۾ گهٽ مدو نٿو ٻڌائي. پر سرڪاري پريس نوٽ چون ٿا ته گريچوئٽي “هڪ سال جي لاڳيتي سروس کان پوءِ” شروع ٿئي ٿي. آجر انڪار ڪري سگهي ٿو؛ کانئس سبب لکت ۾ گهرو.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "هي ان لکت واري معاهدي لاءِ آهي جيڪو پنهنجي آخري تاريخ تائين هليو. توهان اڳ ۾ استعيفا ڏني هجي، ته پنجن سالن جو شرط پوءِ به لڳي سگهي ٿو.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "ڪوڊ صاف نٿو ٻڌائي ته اڻپورو سال ڪيئن ڳڻجي، تنهنڪري ان کي اندازو سمجهو. هن صفحي تي ڏيکاريل ٽيڪس مکيه نتيجي تي آهي، هن رقم تي نه.",
    "Contract ended, death, still working, government job":
        "معاهدو ختم، موت، اڃا نوڪري ۾، سرڪاري نوڪري",
    "DA and total pay. Can raise your gratuity":
        "DA ۽ ڪل پگهار. ان سان گريچوئٽي وڌي سگهي ٿي",
    "Salary, regime and age":
        "پگهار، نظام ۽ عمر",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "هڪ سال کان گهٽ جي ڳالهه طئي ناهي. مقرر مدو پورو ٿيڻ تي دفعه 53 پنجن سالن جو شرط هٽائي ٿو ۽ هڪ سال جو ڪو گهٽ ۾ گهٽ مدو نٿو ٻڌائي. پر سرڪاري پريس نوٽ چون ٿا ته گريچوئٽي “هڪ سال جي لاڳيتي سروس کان پوءِ” شروع ٿئي ٿي. آجر انڪار ڪري سگهي ٿو؛ کانئس سبب لکت ۾ گهرو.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "سروس جي بلڪل صحيح وقت مطابق: لڳ ڀڳ $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "سوشل سيڪيورٽي ڪوڊ، 2020 چوي ٿو ته مقرر مدي جي معاهدي جي گريچوئٽي “تناسب جي بنياد تي” ڏني ويندي آهي: جيترو وقت توهان ڪم ڪيو، ان ئي حساب سان. بلڪل $1 ڳڻڻ تي: $2 × 15 ÷ 26 × $3 سال = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ملازم جو موت ٿيو هجي، ته سوشل سيڪيورٽي ڪوڊ، 2020 چوي ٿو ته گريچوئٽي “تناسب جي بنياد تي” ڏني ويندي آهي: جيترو وقت ڪم ڪيو، ان ئي حساب سان. معذوري لاءِ اهو ائين نٿو چوي. بلڪل $1 ڳڻڻ تي: $2 × 15 ÷ 26 × $3 سال = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     "، جيڪا $1 جي وڌ ۾ وڌ حد تائين محدود آهي"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "هن صفحي جو مکيه نتيجو $1 ڏيکاري ٿو، ڇاڪاڻ ته اهو رڳو پورا سال ڳڻي ٿو."),
]
