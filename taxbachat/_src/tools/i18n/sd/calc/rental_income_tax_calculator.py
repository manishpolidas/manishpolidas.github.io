"""Sindhi page hi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ڪرائي جي آمدني تي ٽيڪس ڪيلڪيوليٽر",
    title=f"ڪرائي جي آمدني تي ٽيڪس ڪيلڪيوليٽر: 30% ڪٽوتي، وياج، TDS، سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="ڪرائي تي ڏنل گهر جو ڪرايو ۽ خرچ وجهو: گهر مان آمدني يا نقصان، 30% ڪٽوتي، ملڪيت ٽيڪس، قرض جو وياج، ڪرائيدار جو TDS ۽ ٻنهي نظامن ۾ ٽيڪس.",
    blurb="ڪرائي تي ڏنل گهر جو ٽيڪس: 30% ڪٽوتي، ملڪيت ٽيڪس، قرض جو وياج، نقصان، گڏيل مالڪ ۽ TDS، ٻنهي نظامن ۾.",
    h1="ڪرائي جي آمدني تي ٽيڪس ڪيلڪيوليٽر",
    lede="ڪرائي تي ڏنل گهر جو ڪرايو ۽ ان تي توهان جا خرچ وجهو. توهان کي گهر جي ملڪيت مان آمدني يا نقصان ملندو، نقصان جو ڪيترو حصو هاڻي ڪم اچي ٿو، "
         "توهان جو ڪرائيدار ڪيترو TDS ڪٽي سگهي ٿو، ۽ پراڻي ۽ نئين نظام ۾ توهان جو ٽيڪس.",
    small="ڪرايو گهر جي ملڪيت جي آمدني مڃيو ويو آهي. فرض ڪيو ويو آهي ته گهر رهائشي آهي، سڄو ٽيڪس سال ڪرائي تي رهيو جيستائين توهان گهٽ مهينا نه وجهو، گهر توهان جو آهي، "
          "۽ 2% يا 10% TDS ڪرائيدار جي قسم تي ٻڌل آهي. پرڏيهه ۾ ڀريل وياج، گهر جو ڪاروباري استعمال ۽ شين جي صورت ۾ ڪرايو شامل ناهن. " + SHORT,
    secs=[("هي ڪيئن ڪم ڪري ٿو", [
        "سالياني قيمت (annual value): گهر جيترو ڪرايو آڻي سگهي ٿو ۽ جيڪو ڪرايو توهان کي ملي ٿو، انهن مان جيڪو وڌيڪ هجي. جيڪڏهن سال جي ڪجهه حصي ۾ گهر خالي رهيو "
        "۽ ڪرايو ان کان گهٽ رهيو جيترو ملي سگهي ها، ته جيڪو ڪرايو مليو اهو ئي.",
        "ملڪيت ٽيڪس گهٽايو: سال ۾ توهان جو ڀريل ميونسپل ٽيڪس گهٽجي ٿو. ڪرائيدار جو ڀريل ٽيڪس نه.",
        "30% گهٽايو: بچيل حصي جو 30%، مرمت ۽ سارسنڀال لاءِ. ڪو بل نٿو گهرجي.",
        "وياج گهٽايو: گهر جي قرض جو سڄو وياج، ڪا حد ناهي. گهر پورو ٿيڻ کان اڳ جو وياج پنجن حصن ۾ اچي ٿو.",
        "بچيل تي ٽيڪس: نفعو توهان جي ٻي آمدني ۾ شامل ٿئي ٿو. نقصان پراڻي نظام ۾ ₹2 لک تائين گهٽجي ٿو، نئين ۾ بلڪل نه."]),
          ("ڌيان ۾ رکو", [
        "30% ۾ ئي مرمت، ڪرائي جي وصولي ۽ سارسنڀال جو سڄو خرچ شامل آهي؛ مرمت الڳ نه گهٽايو.",
        "TDS ڪٽيل هجي تڏهن به سڄو ڪرايو ڏيکاريو، پوءِ Form 26AS مان TDS جو ڪريڊٽ وٺو.",
        "فرد يا HUF ڪرائيدار، ڪرايو مهيني ۾ ₹50,000 کان وڌيڪ هجي ته 2% ڪٽي ٿو؛ ڪمپني يا فرم عمارت لاءِ 10% (سيڪشن 393).",
        "نئين نظام ۾ ڪرائي واري گهر جو نقصان توهان جي پگهار جو ٽيڪس نٿو گهٽائي ۽ هميشه لاءِ ختم ٿي وڃي ٿو. نقصان وڏو هجي ته ٻنهي نظامن جي ڀيٽ ڪريو.",
        "گڏيل مالڪ پنهنجو پنهنجو حصو ڏيکارين ٿا، جيڪڏهن ڊيڊ ۾ حصا لکيل هجن ۽ هر هڪ پنهنجي پئسن سان ڀريو هجي."])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ڪرايو", "Rent you get each month": "هر مهيني ملندڙ ڪرايو", "From your tenant, before any TDS they cut": "ڪرائيدار کان، انهن جي ڪٽيل ڪنهن به TDS کان اڳ",
    "Months the home was let out": "جيترا مهينا گهر ڪرائي تي رهيو",
    "Blank means all 12. Fewer means it stood empty for part of the year": "خالي جو مطلب سڄا 12. گهٽ جو مطلب سال جي ڪجهه حصي ۾ خالي رهيو",
    "Rent it could fetch each month": "هر مهيني اهو ڪيترو ڪرايو آڻي سگهي ٿو",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "رڳو جيڪڏهن ملندڙ ڪرائي کان وڌيڪ هجي، مثال طور مارڪيٽ کان گهٽ ڪرايو. خالي: ملندڙ ڪرايو",
    "Rent you could not recover this year": "هن سال جيڪو ڪرايو وصول نه ٿي سگهيو",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ڪرايو جيڪو ڪرائيدار ڪڏهن نه ڏنو، ۽ توهان وصول ڪرڻ جي ڪوشش ڪئي. هيٺ ضابطا ڏسو",
    "Your share of the home, %": "گهر ۾ توهان جو حصو، %",
    "Co-owners each report their own share. Blank means you own all of it": "گڏيل مالڪ هر هڪ پنهنجو حصو ڏيکاري ٿو. خالي جو مطلب سڄو توهان جو",
    "What you pay": "توهان ڇا ڀريو ٿا", "Property tax you paid this year": "هن سال ڀريل ملڪيت ٽيڪس",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "ميونسپلٽي کي ٽيڪس، هن ٽيڪس سال ۾ توهان جو ڀريل، ڀلي ڪنهن به سال لاءِ هجي",
    "Home-loan interest for the year": "سال جو گهر جي قرض جو وياج",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "سڄي گهر لاءِ؛ توهان جو حصو پاڻ ڳڻيو ويندو. ڪرائي تي ڏنل گهر تي ڪا حد ناهي",
    "Interest paid before the home was finished": "گهر پورو ٿيڻ کان اڳ ڀريل وياج",
    "Home finished this year: part 1 of 5": "گهر هن سال پورو ٿيو: 5 مان حصو 1", "Finished last year: part 2 of 5": "گذريل سال پورو ٿيو: 5 مان حصو 2",
    "Finished 2 years ago: part 3 of 5": "2 سال اڳ پورو ٿيو: 5 مان حصو 3", "Finished 3 years ago: part 4 of 5": "3 سال اڳ پورو ٿيو: 5 مان حصو 4",
    "Finished 4 years ago: part 5 of 5": "4 سال اڳ پورو ٿيو: 5 مان حصو 5",
    "It is claimed in five equal parts from the year the home is finished": "اهو گهر پورو ٿيڻ واري سال کان پنجن برابر حصن ۾ گهريو وڃي ٿو",
    "Total interest paid before it was finished": "پورو ٿيڻ کان اڳ ڀريل ڪل وياج", "All of it, from your lender’s certificates": "سڄو، قرض ڏيندڙ جي سرٽيفڪيٽن مان",
    "House property loss brought forward": "اڳيان کنيل گهر جي ملڪيت جو نقصان",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "اڳين ٽيڪس سالن مان، 8 سال پوئتي تائين؛ پهريان هن سال جي ڪرائي مان ڪٽجي ٿو",
    "Your tenant": "توهان جو ڪرائيدار", "Who pays you rent": "توهان کي ڪرايو ڪير ڏئي ٿو", "An individual or HUF": "فرد يا HUF",
    "A company, firm or audited business": "ڪمپني، فرم يا آڊٽ ٿيل ڪاروبار", "Decides the TDS rate, if any": "TDS جي شرح طئي ڪري ٿو، جيڪڏهن هجي",
    "Your other income, to work out the tax": "ٽيڪس ڳڻڻ لاءِ توهان جي ٻي آمدني", "Other income a year": "سال جي ٻي آمدني",
    "Old-regime deductions": "پراڻي نظام جون ڪٽوتيون",
    "80C, 80D, NPS and the rest, for the old regime only": "80C، 80D، NPS ۽ باقي، رڳو پراڻي نظام لاءِ",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C، 80D، NPS ۽ باقي (هاڻي سيڪشن 123 کان 154)، رڳو پراڻي نظام لاءِ",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "هر مهيني ملندڙ ڪرايو وجهو.",
    "Your share should be more than 0% and at most 100%.": "توهان جو حصو 0% کان وڌيڪ ۽ وڌ ۾ وڌ 100% هئڻ گهرجي.",
    "Months let out should be between 0 and 12.": "ڪرائي تي ڏنل مهينا 0 کان 12 جي وچ ۾ هئڻ گهرجن.",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "گهر مان پنهنجي آمدني ڏسڻ لاءِ مهيني جو ملندڙ ڪرايو، يا ڀريل وياج ۽ ملڪيت ٽيڪس وجهو.",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "جيڪو ڪرايو وصول نه ٿيو اهو ڪرائي وارن مهينن جي ڪرائي کان وڌيڪ آهي. ٻئي انگ جانچيو.",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "نئين نظام ۾ نقصان توهان جي ٻي آمدني نٿو گهٽائي سگهي، تنهنڪري اتي توهان جو ٽيڪس نٿو بدلجي.",
    "Vacancy relief.": "خالي رهڻ جي رليف.", "The annual value is the higher figure.": "سالياني قيمت وڏو انگ آهي.",
    "Your tenant should cut tax.": "توهان جي ڪرائيدار کي ٽيڪس ڪٽڻ گهرجي.",
    "Annual value": "سالياني قيمت", "Annual value, your share": "سالياني قيمت، توهان جو حصو",
    "Less property tax you paid": "گهٽايو: ڀريل ملڪيت ٽيڪس", "Less 30% standard deduction": "گهٽايو: 30% معياري ڪٽوتي",
    "Less home-loan interest": "گهٽايو: گهر جي قرض جو وياج", "Less loss brought forward": "گهٽايو: اڳيان کنيل نقصان",
    "Loss from house property": "گهر جي ملڪيت مان نقصان", "Income or loss from house property": "گهر جي ملڪيت مان آمدني يا نقصان",
    "Carried forward, old regime": "اڳتي کنيل، پراڻو نظام",
    "Earlier loss still to carry forward": "اڳيون نقصان جيڪو اڃا اڳتي کڻڻو آهي", "New regime tax": "نئين نظام جو ٽيڪس",
    "TDS your tenant may cut": "TDS جيڪو توهان جو ڪرائيدار ڪٽي سگهي ٿو",
    "Rent for the year": "سال جو ڪرايو", "Less rent you couldn’t recover": "گهٽايو: جيڪو ڪرايو وصول نه ٿيو",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ڇڏيو ويندو جيڪڏهن ڪرائيدار نه ڏنو ۽ توهان ضابطن موجب قدم کنيا",
    "Rent it could fetch": "جيترو ڪرايو اهو آڻي سگهي ٿو",
    "Empty part of the year and the rent is lower, so the rent received": "سال جو ڪجهه حصو خالي ۽ ڪرايو گهٽ، تنهنڪري مليل ڪرايو",
    "The higher of the rent it could fetch and the rent received": "آڻي سگهندڙ ڪرائي ۽ مليل ڪرائي مان وڌيڪ",
    "Your share": "توهان جو حصو", "Less property tax paid": "گهٽايو: ڀريل ملڪيت ٽيڪس",
    "Tax you paid to the local body in the year": "سال ۾ مقامي اداري کي توهان جو ڀريل ٽيڪس",
    "Tax you paid to the local body in the year, your share": "سال ۾ مقامي اداري کي توهان جو ڀريل ٽيڪس، توهان جو حصو",
    "Net annual value": "خالص سالياني قيمت", "Less 30%": "گهٽايو: 30%", "A flat allowance for repairs; no bills needed": "مرمت لاءِ مقرر ڪٽوتي؛ ڪو بل نٿو گهرجي",
    "Less interest": "گهٽايو: وياج", "In full for a let-out home": "ڪرائي تي ڏنل گهر لاءِ سڄو", "In full for a let-out home, your share": "ڪرائي تي ڏنل گهر لاءِ سڄو، توهان جو حصو",
    "Less pre-construction interest": "گهٽايو: تعمير کان اڳ جو وياج",
    "Set off against house property income only": "رڳو گهر جي ملڪيت جي آمدني مان ڪٽجي ٿو", "A minus sign is a loss": "منفي يعني نقصان",
    "Set off this year, old regime": "هن سال ڪٽيل، پراڻو نظام", "Up to ₹2 lakh against other income (section 109)": "ٻي آمدني مان ₹2 لک تائين (سيڪشن 109)",
    "Carried forward": "اڳتي کنيل", "Up to 8 years, against house property income (section 110)": "8 سالن تائين، گهر جي ملڪيت جي آمدني مان (سيڪشن 110)",
    "Old regime tax without the house": "گهر کان سواءِ پراڻي نظام جو ٽيڪس", "New regime tax without the house": "گهر کان سواءِ نئين نظام جو ٽيڪس",
    "A loss can’t reduce other income": "نقصان ٻي آمدني نٿو گهٽائي سگهي",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "توهان جي ملڪيت واري دڪان يا آفيس جو ڪرايو به گهر جي ملڪيت جي آمدني آهي، جيستائين توهان پاڻ ان مان ڪاروبار نه هلايو.",
    "To use the old regime a salaried person must file by the due date.":
        "پراڻو نظام وٺڻ لاءِ پگهاردار کي آخري تاريخ تائين ريٽرن ڀرڻو پوندو.",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "گڏيل مالڪ هر هڪ پنهنجو حصو ڏيکاري ٿو، جيڪڏهن ڊيڊ ۾ حصا لکيل هجن ۽ هر هڪ پنهنجي پئسن سان ڀريو هجي.",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS اڳواٽ ڀريل ٽيڪس آهي: اهو توهان جي ٽيڪس ۾ ڪريڊٽ ٿئي ٿو ۽ Form 26AS ۽ توهان جي AIS ۾ ڏيکاريو وڃي ٿو. اهو سڄي ڪرائي تي ڪٽجي ٿو، تنهنڪري گڏيل مالڪن ۾ ورهائجي ٿو.",
    "Old regime": "پراڻو نظام", "New regime": "نئون نظام", "House saves": "گهر سان بچت", "House adds": "گهر سان اضافو",
    "Loss set off": "ڪٽيل نقصان", "Loss used": "استعمال ٿيل نقصان",
    "Item": "مد", "Amount": "رقم", "Property tax": "ملڪيت ٽيڪس", "30% deduction": "30% ڪٽوتي", "Annual value (your share)": "سالياني قيمت (توهان جو حصو)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "هن گهر مان توهان جي آمدني: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "هن گهر مان توهان جو نقصان: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "هن گهر تي ڪجهه به ٽيڪس لائق ناهي: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "اهو ڪيترو ٽيڪس وڌائي ٿو، اهو ڏسڻ لاءِ پنهنجي پگهار يا ٻي آمدني وجهو. 30% ڪٽوتي ۽ وياج کان پوءِ گهر مان $1 آهي."),
    (r"^a loss of " + A + r"$", "$1 جو نقصان"),
    (r"^income of " + A + r"$", "$1 جي آمدني"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "پراڻي نظام ۾ اهو توهان جو ٽيڪس $1 گهٽائي ٿو، ڇو ته نقصان جا ₹2 لک تائين توهان جي ٻي آمدني مان گهٽجن ٿا."),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "پراڻي نظام ۾ اهو توهان جو ٽيڪس نٿو گهٽائي، جيڪو نقصان سان يا ان کان سواءِ $1 آهي."),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "اهو پراڻي نظام ۾ توهان جي ٽيڪس ۾ $1 ۽ نئين ۾ $2 وڌائي ٿو."),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 نظام ۾ توهان ڪل $1 ڀريو ٿا$3."),
    (r"^, " + A + r" less than in the other$", "، ٻئي کان $1 گهٽ"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 جو نقصان.</b> پراڻو نظام: هن سال $2 توهان جي ٻي آمدني مان گهٽجي ٿو$3. نئون نظام: ان جو ڪجهه به توهان جي ٻي آمدني نٿو گهٽائي سگهي، ۽ ايڪٽ ان کي ختم ٿيل مڃي ٿو، "
     "تنهنڪري ڪجهه به اڳتي نه مڃي هلو."),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " ۽ $1 8 سال اڳتي وڃي ٿو، رڳو گهر جي ملڪيت جي آمدني مان گهٽجڻ لاءِ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " ۽ $1 8 سال اڳتي وڃي ٿو، رڳو گهر جي ملڪيت جي آمدني مان گهٽجڻ لاءِ"),
    (r"^A loss of " + A + r"\.$", "$1 جو نقصان."),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>خالي رهڻ جي رليف.</b> گهر $1 مهينا خالي رهيو ۽ ڪرايو ان کان گهٽ رهيو جيترو ملي سگهي ها، تنهنڪري سالياني قيمت توهان کي مليل $2 آهي، نه ته $3 جيڪو اهو ڪمائي سگهي ها."),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>سالياني قيمت وڏو انگ آهي.</b> گهر $1 آڻي سگهي ها، توهان کي مليل $2 کان وڌيڪ، ۽ خالي رهڻ جي رليف تڏهن ئي ملي ٿي جڏهن گهر سال جي ڪجهه حصي ۾ خالي رهيو هجي."),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>توهان جي ڪرائيدار کي ٽيڪس ڪٽڻ گهرجي.</b> مهيني ۾ ₹50,000 کان وڌيڪ ڪرايو: $2 تي لڳ ڀڳ $1، جنهن جو ڪريڊٽ توهان پنهنجي ريٽرن ۾ وٺو ٿا."),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "مهيني ۾ ₹50,000 کان وڌيڪ ڪرايو: $2 تي لڳ ڀڳ $1، جنهن جو ڪريڊٽ توهان پنهنجي ريٽرن ۾ وٺو ٿا."),
    (r"^Less pre-construction interest, part (\d) of 5$", "گهٽايو: تعمير کان اڳ جو وياج، 5 مان حصو $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 مهينا"),
    (r"^([\d.]+%) of the annual value$", "سالياني قيمت جو $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2؛ ڪرايو مهيني ۾ ₹50,000 کان وڌيڪ آهي"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% ڪٽوتي ۽ وياج کان پوءِ هن سال ڪرائي واري گهر مان منهنجي آمدني $1 آهي."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "رڳو دير سان ريٽرن ڀرڻ سان گهر جو نقصان رد نٿو ٿئي (دفعه 121 ۾ ان جو ذڪر ناهي). پر دير سان ڀرڻ واري پگهاردار تي نئين نظام ۾ ٽيڪس لڳي ٿو، جتي هي صفحو نقصان کي اڳتي ويندڙ نٿو مڃي.",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>ڏسو ته اڳوڻو نقصان ڪٿان آيو.</b> جنهن گهر ۾ توهان پاڻ رهو ٿا، ان جي قرض جي وياج مان ٿيل نقصان نئين نظام ۾ نٿو گهٽجي (دفعه 202(2)(b)). توهان جو نقصان اهڙو هجي، ته نئين نظام جو ٽيڪس هتي ڏيکاريل کان وڌيڪ هوندو.",
    "Empty months, co-owners or unpaid rent":
        "خالي مهينا، گڏيل مالڪ يا نه مليل ڪرايو",
    "Also a rent below the market":
        "بازار کان گهٽ ڪرايو به",
    "Earlier interest or loss":
        "اڳوڻو وياج يا نقصان",
    "Before it was finished":
        "گهر پورو ٿيڻ کان اڳ جو",
    "Matters above ₹50,000 a month":
        "مهيني ۾ ₹50,000 کان مٿي هجي ته اهم آهي",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "ڏسو ته اڳوڻو نقصان ڪٿان آيو. جنهن گهر ۾ توهان پاڻ رهو ٿا، ان جي قرض جي وياج مان ٿيل نقصان نئين نظام ۾ نٿو گهٽجي (دفعه 202(2)(b)). توهان جو نقصان اهڙو هجي، ته نئين نظام جو ٽيڪس هتي ڏيکاريل کان وڌيڪ هوندو.",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>هڪ ٻي تشريح.</b> دفعه 21(2) هي رليف تڏهن ڏئي ٿو جڏهن ڪرايو “اهڙي خالي رهڻ سبب” گهٽ هجي. خالي مهينن کان سواءِ به توهان جو ڪرايو $1 کان گهٽ رهي ها، تنهنڪري آفيسر چئي سگهي ٿو ته خالي رهڻ سبب ناهي، ۽ $2 کي سالياني قيمت مڃي سگهي ٿو. هي صفحو توهان کي مليل ڪرايو وٺي ٿو؛ $3خالي گهر ۽ نه مليل ڪرائي جي جانچ</a> ٻئي ڏيکاري ٿي."),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "هڪ ٻي تشريح. دفعه 21(2) هي رليف تڏهن ڏئي ٿو جڏهن ڪرايو “اهڙي خالي رهڻ سبب” گهٽ هجي. خالي مهينن کان سواءِ به توهان جو ڪرايو $1 کان گهٽ رهي ها، تنهنڪري آفيسر چئي سگهي ٿو ته خالي رهڻ سبب ناهي، ۽ $2 کي سالياني قيمت مڃي سگهي ٿو. هي صفحو توهان کي مليل ڪرايو وٺي ٿو؛ خالي گهر ۽ نه مليل ڪرائي جي جانچ ٻئي ڏيکاري ٿي."),
]
