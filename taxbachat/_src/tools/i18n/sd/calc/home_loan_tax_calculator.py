"""Sindhi page hi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "پراڻي نظام ۾ "

PAGE = dict(
    name="گهر جي قرض (home loan) جو ٽيڪس ڪيلڪيوليٽر",
    title=f"گهر جي قرض جو ٽيڪس ڪيلڪيوليٽر: وياج، اصل رقم، 80EE، 80EEA، سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="قرض ڏيندڙ جي سرٽيفڪيٽ مان وياج ۽ اصل رقم وجهو: گهر جي قرض سان ٻنهي نظامن ۾ ڪيترو ٽيڪس بچي ٿو، پنهنجي يا ڪرائي واري گهر تي، اڪيلي يا گڏيل مالڪ سان.",
    blurb="گهر جي قرض سان ٻنهي نظامن ۾ ڪيترو ٽيڪس بچي ٿو: وياج، اصل رقم، ڪرائي وارو گهر، گڏيل قرض.",
    h1="گهر جي قرض (home loan) جو ٽيڪس ڪيلڪيوليٽر",
    lede="پنهنجي قرض ڏيندڙ جي سرٽيفڪيٽ مان هن سال جو وياج ۽ اصل رقم وجهو، ۽ ڏسو ته توهان جو گهر جو قرض هر نظام ۾ ڪيترو ٽيڪس بچائي ٿو، "
         "پنهنجي رهائش واري گهر لاءِ يا ڪرائي تي ڏنل گهر لاءِ، اڪيلي يا ڪنهن گڏيل مالڪ سان.",
    small="فرض ڪيو ويو آهي ته هڪ گهر ۽ هڪ قرض آهي، توهان 60 کان گهٽ عمر جا رهاڪو آهيو جيستائين عمر نه وجهو، ۽ گهر مان ڪا ٻي آمدني ناهي. " + SHORT,
    secs=[("هي ڪيئن ڪم ڪري ٿو", [
        "پنهنجي رهائش وارو گهر: پراڻي نظام ۾ سال ۾ ₹2 لک تائين وياج توهان جي آمدني مان گهر جي ملڪيت جي نقصان طور گهٽجي ٿو. جيڪڏهن قرض مرمت لاءِ آهي، "
        "يا گهر قرض واري سال جي آخر کان پنجن سالن کان پوءِ پورو ٿيو، ته حد ₹30,000 آهي. نئين نظام ۾ ڪجهه به نٿو ملي.",
        "ڪرائي تي ڏنل گهر: ڪرايو گهٽ ملڪيت ٽيڪس، گهٽ 30%، گهٽ سڄو وياج. ٻنهي نظامن ۾ وياج ڪرائي مان پورو گهٽجي ٿو. جيڪڏهن نقصان بچي ته پراڻو "
        "نظام ان جو ₹2 لک تائين پگهار مان گهٽائي ٿو ۽ باقي 8 سال اڳتي کڻي وڃي ٿو؛ نئون نظام ان کي نٿو ڳڻي.",
        "اصل رقم ۽ اسٽامپ ڊيوٽي: پراڻي نظام ۾ 80C ۾، توهان جي EPF، PPF ۽ بيمي سان گڏ ساڳي ₹1.5 لک اندر. هي ڪيلڪيوليٽر اصل رقم گهر پورو ٿيڻ واري سال کان ڳڻي ٿو.",
        "قبضي کان اڳ جو وياج: گهر پورو ٿيڻ واري سال کان پنجن برابر حصن ۾ گهٽجي ٿو. پنهنجي رهائش واري گهر لاءِ اهو ساڳي ₹2 لک جي حد ۾ آهي.",
        "گڏيل قرض: هر گڏيل مالڪ جيڪو گڏيل قرضدار به آهي، وياج ۽ اصل رقم جو پنهنجو حصو گهري ٿو، پنهنجي ₹2 لک ۽ ₹1.5 لک جي حدن سان."]),
          ("قانون هاڻي ڪٿي آهي", [
        "وياج: 1961 جي ايڪٽ جو سيڪشن 24(b) هاڻي انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 22 آهي. نقصان جي ڪاٽ ۽ اڳتي کڻڻ: سيڪشن 109 ۽ 110.",
        "نئون نظام: سيڪشن 202 (پراڻو 115BAC) پنهنجي رهائش واري گهر جو وياج ۽ گهر جي ملڪيت جو نقصان نٿو ڳڻي.",
        "اصل رقم ۽ اسٽامپ ڊيوٽي: 80C هاڻي سيڪشن 123 آهي. 80EE ۽ 80EEA هاڻي سيڪشن 130 ۽ 131 آهن، اڳين تاريخن ۽ حدن سان."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        " ڇو ته قرض مرمت لاءِ آهي يا گهر قرض واري سال کان پنجن سالن کان وڌيڪ پوءِ پورو ٿيو",
    ", after 80EE or 80EEA": "، 80EE يا 80EEA کان پوءِ", ", inside the same cap": "، ساڳي حد اندر",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "توهان جو گهر جو قرض", "The home": "گهر",
    "I live in it, or it’s empty": "مان ان ۾ رهان ٿو، يا خالي آهي", "It’s let out": "ڪرائي تي ڏنل آهي",
    "Interest this year": "هن سال جو وياج",
    "From your lender’s certificate, for the whole loan": "قرض ڏيندڙ جي سرٽيفڪيٽ مان، سڄي قرض لاءِ",
    "Principal repaid this year": "هن سال واپس ڪيل اصل رقم",
    "Your share of the loan and home, %": "قرض ۽ گهر ۾ توهان جو حصو، %",
    "For a joint loan with a co-owner; blank for 100%": "گڏيل مالڪ سان گڏيل قرض لاءِ؛ 100% لاءِ خالي",
    "Rent you receive a year": "سال ۾ ملندڙ ڪرايو", "Your whole home’s rent": "سڄي گهر جو ڪرايو",
    "Property tax you pay a year": "سال ۾ ڀريل ملڪيت ٽيڪس",
    "The loan was to": "قرض هن لاءِ هو", "Buy or build": "خريد ڪرڻ يا ٺاهڻ", "Repair or renovate": "مرمت يا نئون ڪرڻ",
    "Bought under construction, first-home deductions, stamp duty": "زير تعمير خريد، پهرين گهر جون ڪٽوتيون، اسٽامپ ڊيوٽي",
    "When you got possession": "جڏهن قبضو مليو", "Or when building was completed": "يا جڏهن تعمير پوري ٿي",
    "Before April 2022, or none": "اپريل 2022 کان اڳ، يا ڪجهه نه", "2026-27, this year": "2026-27، هي سال",
    "Not finished yet": "اڃا پورو ناهي",
    "Interest paid before that year, in total": "ان سال کان اڳ ڀريل وياج، ڪل",
    "Before possession; it comes off in five parts": "قبضي کان اڳ؛ اهو پنجن حصن ۾ گهٽجي ٿو",
    "Finished more than five years after the year you borrowed": "قرض واري سال کان پنجن سالن کان وڌيڪ پوءِ پورو ٿيو",
    "The limit for a home you live in drops to ₹30,000": "رهائش واري گهر جي حد گهٽجي ₹30,000 ٿي وڃي ٿي",
    "Extra deduction for a first home": "پهرين گهر لاءِ اضافي ڪٽوتي",
    "Only if the loan and home meet its conditions": "رڳو جيڪڏهن قرض ۽ گهر ان جون شرطون پوريون ڪن",
    "No, or not sure": "نه، يا پڪ ناهي",
    "80EE: loan sanctioned in 2016-17": "80EE: قرض 2016-17 ۾ منظور ٿيو",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: قرض اپريل 2019 کان مارچ 2022 تائين منظور ٿيو",
    "Stamp duty and registration paid this year": "هن سال ڀريل اسٽامپ ڊيوٽي ۽ رجسٽريشن",
    "For 80C, in the year you bought": "80C لاءِ، خريد واري سال ۾",
    "Tax-free HRA you claim": "ٽيڪس کان آزاد HRA جيڪو توهان گهرو ٿا",
    "Old regime only; work it out with the HRA calculator": "رڳو پراڻو نظام؛ HRA ڪيلڪيوليٽر سان ڳڻيو",
    "Interest and the like": "وياج ۽ اهڙي آمدني", "Your other old-regime deductions": "پراڻي نظام جون توهان جون ٻيون ڪٽوتيون",
    "Your own EPF a year": "سال جو توهان جو پنهنجو EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "اهو اصل رقم سان گڏ 80C جي ₹1.5 لک واري حد ورهائي ٿو",
    "Other 80C: PPF, ELSS, insurance, school fees": "ٻيو 80C: PPF، ELSS، بيمو، اسڪول جي في",
    "Other deductions: 80D, NPS and the like": "ٻيون ڪٽوتيون: 80D، NPS وغيره",
    "Prepay the loan or not?": "قرض اڳواٽ لاهجي يا نه؟",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "توهان جو حصو 0% کان وڌيڪ ۽ وڌ ۾ وڌ 100% هئڻ گهرجي.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "قرض ڏيندڙ جي سرٽيفڪيٽ مان هن سال جو وياج ۽ اصل رقم وجهو.",
    "The property tax is more than the rent. Check the two figures.": "ملڪيت ٽيڪس ڪرائي کان وڌيڪ آهي. ٻئي انگ جانچيو.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "گهر پورو ٿيڻ تائين گهٽائڻ لاءِ ڪجهه ناهي: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "گهر پورو ٿيڻ تائين گهٽائڻ لاءِ ڪجهه ناهي: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "قبضي کان اڳ ڀريل وياج گهر پورو ٿيڻ واري سال کان پنجن برابر حصن ۾ گهٽجي ٿو، ۽ هي ڪيلڪيوليٽر 80C لاءِ اصل رقم رڳو تڏهن کان ڳڻي ٿو.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "اهو ڏسڻ لاءِ ته ان سان ٽيڪس ۾ ڪيتري بچت ٿئي ٿي، ۽ ڪهڙو نظام سستو آهي، پنهنجي پگهار يا ٻي آمدني وجهو.",
    "Keep every interest certificate.": "وياج جو هر سرٽيفڪيٽ سنڀالي رکو.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "پورو ٿيڻ واري سال کان اڳ 31 مارچ تائين ڀريل وياج گڏ ڪريو؛ ان جو پنجون حصو تڏهن کان پنجن سالن تائين هر سال گهٽجي ٿو.",
    "The new regime can’t use the loss.": "نئون نظام نقصان استعمال نٿو ڪري سگهي.",
    "The new regime is still cheaper.": "نئون نظام اڃا به سستو آهي.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "توهان HRA به گهرو ٿا: اهو تڏهن ئي ٿئي ٿو جڏهن توهان ڪرائي واري گهر ۾ رهو، مثال طور ڇو ته توهان جو پنهنجو گهر ٻئي شهر ۾ آهي يا اڃا ٺهي رهيو آهي.",
    "Your share of the interest": "وياج ۾ توهان جو حصو", "Rent after property tax": "ملڪيت ٽيڪس کان پوءِ ڪرايو",
    "Less 30% for repairs": "گهٽايو: مرمت لاءِ 30%", "Interest deducted, old regime": "گهٽايل وياج، پراڻو نظام",
    "Interest above the limit": "حد کان مٿي وياج", "Principal and stamp duty in 80C": "80C ۾ اصل رقم ۽ اسٽامپ ڊيوٽي",
    "Income or loss from the house": "گهر مان آمدني يا نقصان", "Loss carried forward, old regime": "اڳتي کنيل نقصان، پراڻو نظام",
    "Loss lost in the new regime": "نئين نظام ۾ ضايع ٿيل نقصان", "Old regime tax": "پراڻي نظام جو ٽيڪس",
    "Your co-owner’s share: interest": "توهان جي گڏيل مالڪ جو حصو: وياج", "Your co-owner’s share: principal": "توهان جي گڏيل مالڪ جو حصو: اصل رقم",
    "Your share": "توهان جو حصو", "Rent less property tax": "ڪرايو گهٽ ملڪيت ٽيڪس",
    "Less 30% standard deduction": "گهٽايو: 30% معياري ڪٽوتي", "Whatever you spend on repairs": "مرمت تي جيڪو به خرچ ڪريو",
    "Less interest": "گهٽايو: وياج", "In full, in both regimes": "پورو، ٻنهي نظامن ۾", "Interest": "وياج",
    "Pre-construction interest": "تعمير کان اڳ جو وياج", "Income from the house": "گهر جي ملڪيت مان آمدني",
    "Loss from the house, old regime": "گهر مان نقصان، پراڻو نظام", "Negative is a loss": "منفي يعني نقصان",
    "Set off against other income, old regime": "ٻي آمدني مان ڪٽيل، پراڻو نظام",
    "Carried forward, old regime": "اڳتي کنيل، پراڻو نظام",
    "Against house income for up to 8 years": "8 سالن تائين گهر جي آمدني مان",
    "80C room left": "80C ۾ باقي گنجائش", "Principal and stamp duty used": "استعمال ٿيل اصل رقم ۽ اسٽامپ ڊيوٽي",
    "Old regime tax without the loan": "قرض کان سواءِ پراڻي نظام جو ٽيڪس",
    "New regime tax without the loan": "قرض کان سواءِ نئين نظام جو ٽيڪس", "New regime tax with it": "ان سان نئين نظام جو ٽيڪس",
    "Interest comes off the rent; a loss isn’t set off": "وياج ڪرائي مان گهٽجي ٿو؛ نقصان ڪٽجي نٿو",
    "Nothing for a home you live in": "رهائش واري گهر لاءِ ڪجهه ناهي", "Saved": "بچيو",
    "Cheaper regime without the loan minus cheaper regime with it": "قرض کان سواءِ سستو نظام گهٽ ان سان سستو نظام",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "پراڻو نظام رهائش واري گهر جو وياج، اصل رقم ۽ اسٽامپ ڊيوٽي، ۽ 80EE يا 80EEA ڳڻي ٿو؛ نئون نظام رڳو ڪرائي تي ڏنل گهر جو وياج، ان جي ڪرائي مان، ڳڻي ٿو.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "پراڻو نظام وٺڻ لاءِ توهان کي آخري تاريخ تائين ريٽرن ڀرڻو پوندو، گهڻن پگهاردارن لاءِ 31 جولاءِ.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE لاءِ 1 اپريل 2016 کان 31 مارچ 2017 تائين منظور ٿيل، ₹35 لک تائين جو قرض، ₹50 لک تائين قيمت وارو گهر، ۽ ان وقت ڪو ٻيو گهر نه هجڻ گهرجي.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA لاءِ 1 اپريل 2019 کان 31 مارچ 2022 تائين منظور ٿيل قرض، ₹45 لک تائين اسٽامپ ڊيوٽي قيمت وارو گهر، ان وقت ڪو ٻيو گهر نه، ۽ 80EE هيٺ ڪا دعويٰ نه هجڻ گهرجي.",
    "Interest deducted": "گهٽايل وياج", "Principal in 80C": "80C ۾ اصل رقم", "80EE or 80EEA": "80EE يا 80EEA",
    "Saved by the loan": "قرض سان بچيل", "Loss not used": "استعمال نه ٿيل نقصان", "Principal": "اصل رقم",
    "Tax without the loan": "قرض کان سواءِ ٽيڪس", "Tax with the loan": "قرض سان ٽيڪس",
    "My home isn’t finished yet, so nothing is deductible this year.": "منهنجو گهر اڃا پورو ناهي، تنهنڪري هن سال ڪجهه به گهٽجي نٿو سگهي.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "توهان <em>$1</em> گهٽائي سگهو ٿا"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "توهان $1 گهٽائي سگهو ٿا"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "توهان جو گهر جو قرض هن سال <em>$1</em> ٽيڪس بچائي ٿو"),
    (r"^Your home loan saves " + A + r" in tax this year$", "توهان جو گهر جو قرض هن سال $1 ٽيڪس بچائي ٿو"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "پراڻو نظام: $1 (قرض کان سواءِ کان $2 گهٽ). نئون نظام: $3 ($4 گهٽ). $5 نظام ۾ ٽيڪس $6 گهٽ آهي."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "پراڻو نظام: $1 (قرض کان سواءِ کان $2 گهٽ). نئون نظام: $3 ($4 گهٽ). $5 نظام ۾ ٽيڪس گهٽ آهي."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "پراڻو نظام: $1 (قرض کان سواءِ کان $2 گهٽ). نئون نظام: $3، جنهن ۾ رهائش واري گهر تي ڪجهه نٿو ملي. $4 نظام ۾ ٽيڪس $5 گهٽ آهي."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "پراڻو نظام: $1 (قرض کان سواءِ کان $2 گهٽ). نئون نظام: $3، جنهن ۾ رهائش واري گهر تي ڪجهه نٿو ملي. $4 نظام ۾ ٽيڪس گهٽ آهي."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 جي وياج تي ڪا ڪٽوتي نٿي ملي."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "رهائش واري گهر لاءِ سال ۾ $1 جي حد آهي$2$3. گهر ڪرائي تي ڏنل هجي ها ته سڄو وياج ڪرائي سامهون ڳڻجي ها."),
    (r"^" + A + r" of the loss carries forward\.$", "$1 جو نقصان اڳتي وڃي ٿو."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "گهر جي ملڪيت جي نقصان جا رڳو ₹2 لک هن سال توهان جي ٻي آمدني مان گهٽجن ٿا؛ باقي ايندڙ 8 سالن ۾ گهر جي ملڪيت جي آمدني مان ڪٽجي سگهي ٿو. "
     "نئين نظام ۾ $1 جو سڄو نقصان بيڪار وڃي ٿو."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "گهر مان توهان جو $1 جو نقصان نئين نظام ۾ توهان جي پگهار يا ٻي آمدني نٿو گهٽائي سگهي، ۽ اڳتي به نٿو کڻي سگهجي. پراڻي نظام ۾ اهو سڄو هن ئي سال گهٽجي ٿو."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "نئين نظام ۾ رهائش واري گهر مان ڪجهه نٿو ملي، ته به قرض سان به پراڻي نظام ۾ $1 وڌيڪ ٽيڪس لڳي ٿو. "
     "وياج ۽ اصل رقم تڏهن ئي مدد ڪن ٿا جڏهن پراڻي نظام جون توهان جون ڪٽوتيون ان کان وڌيڪ هجن."),
    (r"^Pre-construction interest, part (\d) of 5$", "تعمير کان اڳ جو وياج، 5 مان حصو $1"),
    (r"^(80EEA?) on interest above the limit$", "حد کان مٿي وياج تي $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "وياج $2 ۽ اصل رقم $3 جو $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "رهائش واري گهر لاءِ $1 تائين محدود، رڳو پراڻو نظام"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5، 5 مان حصو $2$3"),
    (r"^Up to " + _RS + r" a year$", "سال ۾ $1 تائين"),
    (r"^Interest above the limit, up to " + A + r"$", "حد کان مٿي وياج، $1 تائين"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 گهٽ EPF $2 ۽ ٻيو 80C $3"),
    (r"^" + A + r" paid$", "$1 ڀريو"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "هر گڏيل مالڪ جيڪو قرضدار به آهي ۽ پنهنجي پئسن سان ڀري ٿو، پنهنجي ريٽرن ۾ پنهنجو حصو گهري ٿو، پنهنجي $1 ۽ $2 جي حدن سان."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "منهنجو گهر جو قرض هن سال منهنجو $1 ٽيڪس بچائي ٿو."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA، EPF، 80C؛ ٻي آمدني ۽ عمر به",
    "Joint loan, or a loan for repairs":
        "گڏيل قرض، يا مرمت لاءِ قرض",
    "Can lower what you can claim":
        "توهان جيترو گهٽائي سگهو ٿا، اهو ان سان گهٽجي سگهي ٿو",
})
