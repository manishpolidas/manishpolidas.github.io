"""Sindhi page hi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "لک")   # ₹1.25 لک
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ٽيڪس ڪيلڪيوليٽر",
    title=f"SWP ٽيڪس ڪيلڪيوليٽر: فنڊ مان هر مهيني ڪڍڻ تي ٽيڪس | {C.SITE_NAME}",
    desc="ميوچوئل فنڊ مان هر مهيني ڪڍڻ (SWP) ۾ رڳو نفعي تي ٽيڪس لڳي ٿو. هر سال جو نفعو، ٽيڪس ۽ هٿ ۾ بچيل پئسو "
         "ڏسو، FD سان ڀيٽ سميت.",
    blurb="SWP جي هر ڪڍڻ ۾ نفعو، ٿوري مدي جو يا ڊگهي مدي جو، ٽيڪس ۽ هر سال هٿ ۾ بچيل پئسو، FD سان ڀيٽ سميت.",
    h1="SWP ٽيڪس ڪيلڪيوليٽر",
    lede="سسٽميٽڪ ودڊرال پلان (SWP) ۾ سڄي ڪڍيل رقم تي نه، رڳو ان اندر جي نفعي تي ٽيڪس لڳي ٿو. لڳايل رقم، هر مهيني جي "
         "ڪڍڻ ۽ هڪ اندازي وارو منافعو وجهو، ۽ سال به سال نفعو، ٽيڪس ۽ هٿ ۾ آيل پئسو ڏسو، پلان ختم ٿيڻ يا پئسو ختم "
         "ٿيڻ تائين.",
    small=f"منافعو توهان جو اندازو آهي. اصل فنڊ جو NAV هر ڏينهن بدلجي ٿو، تنهنڪري هر ڪڍڻ جو نفعو ۽ ٽيڪس مختلف ٿيندو. {Y} کان پوءِ جا سال "
          f"{Y} جي شرحن تي ڳڻيا ويا آهن، ۽ توهان جي ٻي آمدني هر سال ساڳي مڃي وئي آهي. ايگزٽ لوڊ ۽ STT شامل ناهن. " + SHORT,
    secs=[("SWP تي ٽيڪس ڪيئن لڳي ٿو", [
        "هر ڪڍڻ هڪ وڪرو (redemption) آهي: توهان کي پئسو ڏيڻ لاءِ فنڊ ان ڏينهن جي NAV تي ضروري يونٽ وڪڻي ٿو. يونٽ × NAV "
        "= توهان کي مليل رقم.",
        "سڀ کان پراڻا يونٽ پهريان وڪرو ٿين ٿا، يعني جيڪي پهريان خريد ڪيا، اهي پهريان وڪيا ويا (انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 67(7)(c)). SIP ۾ هر "
        "قسط هڪ الڳ کيپ آهي.",
        "هر ڪڍڻ ۾ وڪرو ٿيل يونٽن جي لاڳت توهان جو پنهنجو پئسو آهي جيڪو موٽي رهيو آهي؛ ان تي ٽيڪس ناهي. رڳو باقي حصو سرمائي جو نفعو "
        "(capital gain) آهي.",
        "ايڪوٽي وارا فنڊ: 12 مهينن کان وڌيڪ رکيل يونٽ ڊگهي مدي جا. ٻيا هائبرڊ فنڊ: 24 مهينن کان وڌيڪ. 1 اپريل 2023 "
        "کان خريد ڪيل ڊيٽ فنڊ يونٽ: ڪيترو به وقت رکو، ٿوري مدي جا (سيڪشن 76).",
        f"سال جا سڀ نفعا گڏ ڪري توهان جي ٻي آمدني مٿان ٽيڪس لڳي ٿو: ايڪوٽي فنڊ تي ٿوري مدي جو نفعو {_ST}، ڊگهي مدي جو نفعو سال ۾ "
        f"{_EX} کان مٿي {_LT}؛ ٻين هائبرڊ فنڊن تي توهان جي سليب جي شرح يا {_LT}؛ ڊيٽ فنڊن تي توهان جي سليب جي شرح."]),
          ("SWP تي ٽيڪس گهٽ ڇو ٿي سگهي ٿو", [
        "شروعاتي ڪڍڻ ۾ گهڻو ڪري توهان جو پنهنجو پئسو هوندو آهي: يونٽ گهٽ وڌيا هجن ته هر ڪڍڻ جو وڏو حصو وڪرو ٿيل يونٽن جي "
        "لاڳت آهي، جنهن تي ٽيڪس ناهي.",
        f"{_EX} جي حد سڄي سال جي آهي: ايڪوٽي فنڊن ۽ لسٽ ٿيل شيئرن تي ڊگهي مدي جا نفعا، گڏ ڪري، سال ۾ {_EX} تائين ٽيڪس کان آزاد آهن. "
        "12 ڪڍڻن ۾ ورهائجي هڪ ننڍو SWP ان اندر رهي سگهي ٿو.",
        "FD جو سڄو وياج هر سال توهان جي سليب جي شرح تي ٽيڪس لائق آهي، توهان ڪڍو يا نه. SWP ۾ رڳو ڪڍيل رقم جي نفعي تي ٽيڪس لڳي ٿو.",
        f"ايڪوٽي فنڊ جا پهريان 12 مهينا مهانگا آهن: 12 مهينا يا گهٽ رکيل يونٽن جي نفعي تي {_ST} ٽيڪس. سيڙپ کان 12 مهينا پوءِ SWP شروع ڪرڻ "
        "سان اهو بچي ٿو."]),
          ("ان ۾ ڇا شامل ناهي", [
        "اصل NAV هر ڏينهن بدلجي ٿو؛ هتي منافعو توهان جو اندازو آهي ۽ هر سال ساڳيو.",
        f"{Y} کان پوءِ جا ٽيڪس ضابطا اڃا معلوم ناهن؛ پوءِ جا سال {Y} جي سليب ۽ شرحن تي ڳڻيا ويا آهن.",
        "ايگزٽ لوڊ، STT ۽ اسٽامپ ڊيوٽي، ۽ اڳين سالن کان اڳتي آندل نقصان.",
        "1 فيبروري 2018 کان اڳ خريد ڪيل يونٽ (31 جنوري 2018 جي قيمت جو ضابطو)، ۽ 1 اپريل 2023 کان اڳ خريد ڪيل، ڊگهي مدي لاءِ رکيل "
        "ڊيٽ يونٽ: انهن لاءِ انگريزي صفحي جو ميوچوئل فنڊ ٽيڪس ڪيلڪيوليٽر ڏسو.",
        "TDS: رهاڪو جي وڪري تي فنڊ هائوس ٽيڪس نٿو ڪٽي؛ غير رهاڪو (non-resident) جي وڪري تي ذريعي تي ٽيڪس ڪٽجي ٿو."])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: وياج هر مهيني توهان جي وڌل شرح تي جڙي ٿو ۽ هر سال توهان جي سليب جي شرح تي ٽيڪس لائق آهي؛ TDS شامل ناهي.",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "توهان جي سيڙپ", "Amount you invested": "توهان جي لڳايل رقم",
    "The total you put in, in rupees": "ڪل رقم جيڪا توهان لڳائي، رپين ۾",
    "How you put it in": "توهان ڪيئن لڳائي", "All at once": "هڪ ئي ڀيري", "Monthly SIP": "مهيني وار SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP رقم کي مهيني جي برابر قسطن ۾ ورهائي ٿي",
    "Invested on": "سيڙپ جي تاريخ", "For a SIP, the date of the first instalment": "SIP لاءِ، پهرين قسط جي تاريخ",
    "SIP instalments": "SIP جون قسطون", "Only for a SIP: how many months it ran (1 to 120)": "رڳو SIP لاءِ: اها ڪيترا مهينا هلي (1 کان 120)",
    "Type of fund": "فنڊ جو قسم",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "فنڊ جي فيڪٽ شيٽ ڏسو: قانون ان جي اثاثن موجب هلي ٿو، نالي موجب نه",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ايڪوٽي وارو فنڊ: 65% يا وڌيڪ ڀارتي شيئرن ۾ (ايڪوٽي، انڊيڪس، اگريسو هائبرڊ)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ڊيٽ فنڊ: 65% کان وڌيڪ ڊيٽ ۽ مني مارڪيٽ ۾ (specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "ٻيو هائبرڊ: ڀارتي شيئرن ۾ 65% کان گهٽ ۽ ڊيٽ ۾ 65% کان وڌيڪ نه",
    "The withdrawals": "ڪڍڻ", "First withdrawal on": "پهرين ڪڍڻ جي تاريخ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "پوءِ هر مهيني ساڳئي ڏينهن ڪڍڻ ٿيندي. خالي: ايندڙ مهيني جي پهرين تاريخ.",
    "Monthly withdrawal": "مهيني جي ڪڍڻ", "₹ taken out each month": "هر مهيني ڪڍيل ₹",
    "For how many years": "ڪيترن سالن لاءِ", "Up to 40": "40 تائين",
    "Assumed return a year, %": "سال جو اندازي وارو منافعو، %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "هڪ اندازو، اڳڪٿي نه: فنڊ جي قيمت وڌي ۽ گهٽجي ٿي. 0 جي اجازت آهي؛ 50 کان مٿي محدود ڪيو ويندو.",
    "Compare with a fixed deposit": "فڪسڊ ڊپازٽ سان ڀيٽ ڪريو", "FD interest rate, % a year": "FD جي وياج جي شرح، سال جو %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "پهرين ڪڍڻ واري تاريخ تي فنڊ جي قيمت FD ۾، ساڳي مهيني جي ڪڍڻ سان",
    "Your SWP, year by year": "توهان جو SWP، سال به سال",
    "Tax on a one-off redemption": "هڪ ڀيري جي وڪري تي ٽيڪس",
    "FD, debt fund or arbitrage fund after tax": "ٽيڪس کان پوءِ FD، ڊيٽ فنڊ يا آربٽريج فنڊ",
    "Advance tax on the gains": "نفعي تي اڳواٽ ٽيڪس",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "توهان جي لڳايل رقم وجهو.",
    "Add the date you invested (for a SIP, the first instalment).": "سيڙپ جي تاريخ وجهو (SIP لاءِ، پهرين قسط جي).",
    "Enter the monthly withdrawal.": "مهيني جي ڪڍڻ وجهو.",
    "Enter for how many years you will withdraw.": "وجهو ته ڪيترن سالن تائين ڪڍندا.",
    "Enter how many monthly SIP instalments you made.": "وجهو ته مهيني جون ڪيتريون SIP قسطون ڀريون.",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 فيبروري 2018 کان اڳ جي خريد هتي شامل ناهي: انهن تي 31 جنوري 2018 جي قيمت جو ضابطو لڳي ٿو. انهن يونٽن لاءِ ميوچوئل فنڊ "
        "ٽيڪس ڪيلڪيوليٽر استعمال ڪريو.",
    "The first withdrawal must come after the date you invested.": "پهرين ڪڍڻ سيڙپ جي تاريخ کان پوءِ هئڻ گهرجي.",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "پهرين ڪڍڻ 23 جولاءِ 2024 کان اڳ آهي، جڏهن اڄ جون سرمائي نفعي جون شرحون شروع ٿيون. هي ڪيلڪيوليٽر ان تاريخ کان ڪڍڻ لاءِ آهي.",
    "<em>No tax</em> on these withdrawals": "انهن ڪڍڻن تي <em>ٽيڪس ناهي</em>",
    "No tax on these withdrawals": "انهن ڪڍڻن تي ٽيڪس ناهي",
    "SWP from the fund: tax": "فنڊ مان SWP: ٽيڪس", "Taken out": "ڪڍيل", "Left at the end": "آخر ۾ بچيل",
    "Tax on interest": "وياج تي ٽيڪس",
    "Withdrawals made": "ڪيل ڪڍڻ", "Total withdrawn": "ڪل ڪڍيل", "Of which your money back": "جنهن مان توهان جو پئسو واپس",
    "Of which gain": "جنهن مان نفعو", "Short-term gains, all years": "ٿوري مدي جا نفعا، سڀ سال", "Long-term gains, all years": "ڊگهي مدي جا نفعا، سڀ سال",
    "Tax, all years": "ٽيڪس، سڀ سال", "In hand after tax": "ٽيڪس کان پوءِ هٿ ۾", "Left in the fund at the end": "آخر ۾ فنڊ ۾ بچيل",
    "Withdrawn": "ڪڍيل", "Your money back": "توهان جو پئسو واپس", "Short-term gain": "ٿوري مدي جو نفعو", "Long-term gain": "ڊگهي مدي جو نفعو",
    "FD: tax on interest": "FD: وياج تي ٽيڪس",
    "NAV path": "NAV جو رستو", "Units bought": "خريد ڪيل يونٽ", "Value on the first withdrawal date": "پهرين ڪڍڻ واري تاريخ تي قيمت",
    "Withdrawals": "ڪڍڻ", "Less your money back": "گهٽايو: توهان جو پئسو واپس", "What the units sold cost": "وڪرو ٿيل يونٽن جي لاڳت",
    "Gains": "نفعا",
    "Extra tax on these gains on top of your other income, cess included": "توهان جي ٻي آمدني مٿان انهن نفعن تي اضافي ٽيڪس، سيس سميت",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% منافعي سان ڪو نفعو ناهي: هر ڪڍڻ توهان جو پنهنجو پئسو واپس آهي، تنهنڪري ٽيڪس ناهي.",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 اپريل 2023 کان خريد ڪيل ڊيٽ فنڊ يونٽن</b> تي توهان جي سليب جي شرح تي ٽيڪس لڳي ٿو، ڪيترو به وقت رکو (انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 76).",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat کان: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "توهان جي ڪڍڻ تي ٽيڪس: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "توهان $2 ڀيرا ڪل $1 ڪڍو ٿا؛ ان ۾ $3 توهان جو پنهنجو پئسو واپس آهي ۽ $4 نفعو آهي."),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ٽيڪس توهان جي ڪڍيل رقم جو $1 آهي."),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 جي ڪڍڻ سان پئسو ختم ٿي وڃي ٿو."),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 جي آخري ڪڍڻ کان پوءِ فنڊ ۾ لڳ ڀڳ $2 بچي ٿو."),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 مهينو)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 مهينا)"),
    (r"^FD at " + RATE + r": tax$", "$1 تي FD: ٽيڪس"),
    (r"^(\d+) \(money runs out\)$", "$1 (پئسو ختم)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 ڀيرا ڪڍڻ ۾ 12 مهينا يا گهٽ رکيل يونٽ وڪرو ٿين ٿا</b>، جن تي $2 ٽيڪس لڳي ٿو. 12 مهينن کان وڌيڪ رکيل يونٽ ڊگهي مدي جا آهن."),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 ڀيرا ڪڍڻ ۾ 24 مهينا يا گهٽ رکيل يونٽ وڪرو ٿين ٿا</b>، جن تي توهان جي سليب جي شرح سان ٽيڪس لڳي ٿو. وڌيڪ وقت رکو ته نفعي تي $2 ٽيڪس."),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ايڪوٽي فنڊن ۽ لسٽ ٿيل شيئرن تي ڊگهي مدي جا نفعا، گڏ ڪري، سال ۾ $1 تائين ٽيڪس کان آزاد آهن. ساڳئي سال وڪرو ڪيل شيئرن يا ٻين فنڊن جا نفعا به ان ئي حد ۾ ڳڻجن ٿا."),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>هتي FD تي ٽيڪس گهٽ آهي.</b> FD جو وياج سليب جي شرحن تي ٽيڪس لائق آهي، جتي بنيادي ڇوٽ ۽ ڇوٽ (rebate؛ سيڪشن 156، اڳ ۾ 87A) ان کي ختم ڪري سگهن ٿيون؛ "
     "نئين نظام ۾ ڇوٽ رڳو سليب جي شرحن واري ٽيڪس تائين آهي (سيڪشن 156(3))، تنهنڪري اها $1 ۽ $2 واري نفعي جي ٽيڪس تي نٿي لڳي."),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "ڪڍڻ $1 سالن تائين ڳڻي وئي آهي، جيترو هي ڪيلڪيوليٽر ڳڻي ٿو."),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "سال ۾ $1% کان وڌيڪ منافعو حقيقي ناهي؛ $2% ورتو ويو آهي."),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 قسطن تائين جي SIP ڳڻي وڃي ٿي؛ $2 ورتيون ويون آهن."),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "پهرين ڪڍڻ جي تاريخ نه ڏني: $1 ورتي وئي آهي."),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "پهرين ڪڍڻ SIP جي آخري قسط ($1) کان پوءِ هئڻ گهرجي."),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 تي في يونٽ $1 سان شروع، هر ڏينهن جي حساب سان سال ۾ $3 وڌي ٿو"),
    (r"^All on " + _SD + r"$", "سڀ $1 تي"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 جون $1 قسطون، $3 کان هر مهيني هڪ"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 ڪڍڻ، هر هڪ $2 تائين، سڀ کان پراڻا يونٽ پهريان وڪيا ويا"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "ٿوري مدي جو $1، ڊگهي مدي جو $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 جو ٽيڪس"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 جي سليب ۽ شرحن سان. توهان جي ٻي آمدني مٿان انهن نفعن تي اضافي ٽيڪس، سيس (cess) سميت"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "منافعو توهان جو اندازو آهي: اصل فنڊ جو NAV هر ڏينهن بدلجي ٿو، تنهنڪري نفعو ۽ ٽيڪس مختلف ٿيندا. $1 کان پوءِ جا سال $2 جي سليب ۽ شرحن تي ڳڻيا ويا آهن، "
     "۽ توهان جي ٻي آمدني هر سال ساڳي مڃي وئي آهي.$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "منهنجو SWP: $1 ڪڍيو، 1 ٽيڪس سال ۾ $2 ٽيڪس."),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "منهنجو SWP: $1 ڪڍيو، $3 ٽيڪس سالن ۾ $2 ٽيڪس."),
]
