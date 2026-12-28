"""Sindhi page hi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " ڪجهه ڏينهن اڳ ڀريو: 31 مارچ کان پوءِ ڪيل جمع ايندڙ ٽيڪس سال ۾ ڳڻجي ٿي."

PAGE = dict(
    name="PPF ۽ سڪنيا کاتو چالو رکو",
    title=f"PPF ۽ سڪنيا سمردي: 31 مارچ کان اڳ گهٽ ۾ گهٽ جمع، سنڌي ۾ | {C.SITE_NAME}",
    desc="PPF يا سڪنيا سمردي کاتو بند نه ٿئي، ان لاءِ 31 مارچ تائين گهٽ ۾ گهٽ ڪيترو جمع ڪرڻو آهي، ۽ رڪيل کاتي کي وري چالو ڪرڻ ۾ ڪيترو لڳندو.",
    blurb="31 مارچ تائين PPF ۽ سڪنيا ۾ گهٽ ۾ گهٽ جمع، ۽ رڪيل کاتي کي وري چالو ڪرڻ جو خرچ.",
    h1="31 مارچ کان اڳ پنهنجو PPF ۽ سڪنيا سمردي کاتو چالو رکو",
    lede=f"PPF کاتي ۾ هر ٽيڪس سال گهٽ ۾ گهٽ {_inr(_KP['min'])} ۽ سڪنيا سمردي کاتي ۾ گهٽ ۾ گهٽ {_inr(_KS['min'])} جمع ٿيڻ گهرجي، "
         "نه ته کاتو رڪجي وڃي ٿو. پنهنجا کاتا چونڊيو ۽ رهجي ويل سال وجهو: توهان کي هن سال جي گهٽ ۾ گهٽ جمع، کاتو وري چالو ڪرڻ جو خرچ، "
         "۽ 31 مارچ جو ڪئلينڊر رمائنڊر ڏيکاريو ويندو.",
    small="پورا ٽيڪس سال (اپريل کان مارچ) ڳڻيا ويا آهن جن ۾ گهٽ ۾ گهٽ کان گهٽ جمع ٿيو. انگ اسڪيمن جي ڇپيل ضابطن مان آهن؛ صحيح رقم "
          "توهان جي پوسٽ آفيس يا بئنڪ درخواست وقت ڳڻي ٿي. 31 مارچ تائين جا ڏينهن ڀارت جي اڄ جي تاريخ کان ڳڻيا وڃن ٿا. " + SHORT,
    secs=[("هن صفحي جا ضابطا", [
        f"گهٽ ۾ گهٽ جمع، هر ٽيڪس سال: PPF {_inr(_KP['min'])}، سڪنيا سمردي {_inr(_KS['min'])}. هڪ ٽيڪس سال ۾ وڌ ۾ وڌ: PPF {_inr(_KP['max'])}، سڪنيا {_inr(_KS['max'])}.",
        "گهٽ ۾ گهٽ رهجي وڃي ته PPF کاتو “بند” (discontinued) ٿي وڃي ٿو: وري چالو ٿيڻ تائين نه قرض، نه جزوي ڪڍڻ. سڪنيا کاتو “ڊيفالٽ ۾” (under default) هليو وڃي ٿو.",
        f"PPF کي ميچورٽي کان اڳ وري چالو ڪريو: هر رهجي ويل سال جا {_inr(_KP['min'])}، ۽ {_inr(_KP['fee'])} جي في.",
        f"سڪنيا کي کاتو کلڻ جي {_KS['payYears']} سالن اندر باقاعدي (regularise) ڪريو: هر رهجي ويل سال جا {_inr(_KS['min'])} ۽ هر رهجي ويل سال جو "
        f"{_inr(_KS['penalty'])} ڏنڊ.",
        f"ائين ئي ڇڏي ڏيو ته به جمع رقم تي وياج ملندو رهي ٿو. پر PPF ميچور ٿي بند ٿيڻ تائين توهان ٻيو PPF کاتو کولي نٿا سگهو، ۽ سڪنيا "
        f"{_KS['payYears']} سالن کان پوءِ باقاعدي نٿو ٿي سگهي."]),
          ("PPF جي ₹50 في هڪ ڀيرو يا هر سال؟", [
        "PPF اسڪيم 2019 چوي ٿي ته بند کاتو ميچورٽي جي مدي ۾ پنجاهه رپين جي في ۽ هر ڊيفالٽ واري سال جي پنج سؤ رپين جي گهٽ ۾ گهٽ جمع جي بقايا سان وري چالو ٿي سگهي ٿو.",
        f"هر رهجي ويل سال جا {_inr(_KP['min'])} صاف آهن. لفظن مان صاف ناهي ته {_inr(_KP['fee'])} جي في هڪ ڀيرو آهي يا هر سال، تنهنڪري هي صفحو رهجي ويل جمع ڏيکاري ٿو "
        "پر PPF جو ڪل نه: في پنهنجي پوسٽ آفيس يا بئنڪ کان پڇو.",
        "سڪنيا سمردي جو متن صاف آهي: هر ڊيفالٽ واري سال جو پنجاهه رپيا ڏنڊ، تنهنڪري ان جو ڪل ڏيکاريو وڃي ٿو.",
        "پئسا ان ئي پوسٽ آفيس يا بئنڪ ۾ ڀريو جتي کاتو آهي، لکت واري درخواست سان. ڀرڻ کان اڳ انهن کان رقم پڪي ڪريو."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "وري چالو ڪرڻ لاءِ ڪجهه ناهي. "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "مون وٽ PPF کاتو آهي",
    "PPF: tax years with no deposit": "PPF: ٽيڪس سال جن ۾ ڪا جمع نه ٿي",
    "Sukanya Samriddhi": "سڪنيا سمردي",
    "I have a Sukanya Samriddhi account": "مون وٽ سڪنيا سمردي کاتو آهي",
    "Sukanya: tax years with no deposit": "سڪنيا: ٽيڪس سال جن ۾ ڪا جمع نه ٿي",
    "Full years since the account was opened": "کاتو کلڻ کان وٺي پورا سال",
    "From the passbook. Needed if you missed a year": "پاس بڪ مان. جيڪڏهن ڪو سال رهجي ويو هجي ته گهرجي",
    "What to pay by 31 March": "31 مارچ تائين ڇا ڀرڻو آهي",
    "PPF calculator": "PPF ڪيلڪيوليٽر", "Sukanya Samriddhi calculator": "سڪنيا سمردي ڪيلڪيوليٽر",
    "Track when each account matures": "هر کاتو ڪڏهن ميچور ٿئي ٿو، ان جو رڪارڊ رکو",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "شروع ڪرڻ لاءِ PPF يا سڪنيا سمردي چونڊيو.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "سڪنيا: رهجي ويل سال کاتو کلڻ کان پوءِ جي پورن سالن کان وڌيڪ نٿا ٿي سگهن.",
    "PPF: revival fee": "PPF: وري چالو ڪرڻ جي في", "PPF: total to revive": "PPF: وري چالو ڪرڻ لاءِ ڪل",
    "Ask your post office or bank": "پنهنجي پوسٽ آفيس يا بئنڪ کان پڇو",
    "Sukanya: to regularise": "سڪنيا: باقاعدي ڪرڻ لاءِ",
    "Sukanya: deposits": "سڪنيا: جمع", "Sukanya: missed years": "سڪنيا: رهجي ويل سال",
    "Can’t be regularised now": "هاڻي باقاعدي نٿو ٿي سگهي",
    "PPF missed deposits": "PPF جون رهجي ويل جمعون", "Sukanya missed deposits": "سڪنيا جون رهجي ويل جمعون", "Sukanya penalty": "سڪنيا ڏنڊ",
    "To regularise": "باقاعدي ڪرڻ لاءِ", "Missed deposits + penalty": "رهجي ويل جمعون + ڏنڊ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "توهان جي پوسٽ آفيس يا بئنڪ درخواست وقت صحيح رقم ڳڻي ٿي؛ ڀرڻ کان اڳ انهن کان پڇو.",
    "Add a 31 March reminder to my calendar": "منهنجي ڪئلينڊر ۾ 31 مارچ جو رمائنڊر شامل ڪريو",
    "Nothing to revive.": "وري چالو ڪرڻ لاءِ ڪجهه ناهي.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "پويان سال (اپريل کان مارچ) جن ۾ $1 کان گهٽ جمع ٿيو. ڪو نه هجي ته 0. هن سال کي نه ڳڻيو"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "پويان سال جن ۾ $1 کان گهٽ جمع ٿيو. ڪو نه هجي ته 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 تائين: $2؛ $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 تائين: $2؛ $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 تائين: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 تائين: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: گهٽ ۾ گهٽ $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: هن سال جا $1$2$3، ۽ کاتو وري چالو ڪرڻ لاءِ $4 جون رهجي ويل جمعون ۽ في"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "سڪنيا: گهٽ ۾ گهٽ $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "سڪنيا: $1$2$3، جنهن سان رهجي ويل $4 باقاعدي ٿي وڃن ٿيون"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "سڪنيا: رهجي ويل $1 $2هاڻي باقاعدي نٿيون ٿي سگهن$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "سڪنيا: $1ڪجهه ڏيڻو ناهي$2، جمع جو وقت ختم ٿي چڪو آهي"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1هي تاريخ $2 ڏينهن پري آهي." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1هي تاريخ سڀاڻي آهي." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1هي تاريخ اڄ آهي." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 جي گهٽ ۾ گهٽ جمع"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "سڪنيا: $1 جي گهٽ ۾ گهٽ جمع"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: رهجي ويل جمعون، $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "سڪنيا: رهجي ويل جمعون، $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "سڪنيا: ڏنڊ، $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "سڪنيا: $1 تائين ڪل"),
    (r"^Total by " + D + r"$", "$1 تائين ڪل"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "باقاعدي ڪرڻ جي رقم + $2 لاءِ $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1، هڪ ڀيرو يا هر رهجي ويل سال لاءِ: پنهنجي پوسٽ آفيس يا بئنڪ کان پڇو"),
    (r"^None: deposits stop (\d+) years after opening$", "ڪجهه نه: کاتو کلڻ کان $1 سالن پوءِ جمع بند ٿي وڃن ٿيون"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: اسڪيم چوي ٿي ته کاتو وري چالو ڪرڻ لاءِ “پنجاهه رپين جي في، ۽ هر ڊيفالٽ واري سال جي پنج سؤ رپين جي گهٽ ۾ گهٽ جمع جي بقايا” لڳي ٿي. "
     "ان ۾ صاف نه چيو ويو آهي ته $1 هڪ ڀيرو آهي يا هر سال، تنهنڪري هتي PPF جو ڪل نه ڏيکاريو ويو آهي. پنهنجي پوسٽ آفيس يا بئنڪ کان پڇو، ۽ کاتو ميچور ٿيڻ کان اڳ ان کي وري چالو ڪريو."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "سڪنيا ۾ کاتو کلڻ کان $1 سالن تائين جمع ورتي وڃي ٿي؛ رهجي ويل سال انهن ئي $2 سالن اندر باقاعدي ٿي سگهي ٿو."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ڊيفالٽ ۾ پيل سڪنيا کاتو جيڪڏهن کلڻ جي $1 سالن اندر باقاعدي نه ٿئي، ته پوءِ باقاعدي نٿو ٿي سگهي. سڄي جمع رقم تي، ڊيفالٽ کان اڳ جي جمع سميت، کاتو بند ٿيڻ تائين اسڪيم جي شرح سان وياج ملندو رهي ٿو."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "هر ٽيڪس سال جي ڪل جمع، رهجي ويل سالن جي جمع سميت، هر اسڪيم ۾ $1 اندر رهي ٿي."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: رهجي ويل ٽيڪس سال 0 کان $1 تائين پوري انگ ۾ وجهو."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "سڪنيا: رهجي ويل ٽيڪس سال 0 کان $1 تائين پوري انگ ۾ وجهو."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "سڪنيا: کاتو کلڻ کان پوءِ جا پورا سال وجهو، 0 کان $1 تائين."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "سڪنيا: کاتو کلڻ کان پوءِ جا پورا سال وجهو. رهجي ويل سال کلڻ جي $1 سالن اندر ئي ٺيڪ ٿي سگهي ٿو."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: هاڻي تائين جمع",
    "PPF: still due":
        "PPF: اڃا جمع ڪرڻ باقي",
    "Sukanya: paid in so far":
        "سڪنيا: هاڻي تائين جمع",
    "Sukanya: still due":
        "سڪنيا: اڃا جمع ڪرڻ باقي",
})
