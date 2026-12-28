"""Urdu page hi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " کچھ دن پہلے جمع کریں: 31 مارچ کے بعد کیا گیا جمع اگلے ٹیکس سال میں گنا جاتا ہے۔"

PAGE = dict(
    name="PPF اور سکنیا اکاؤنٹ چالو رکھیں",
    title=f"PPF اور سکنیا سمریدھی: 31 مارچ سے پہلے کم از کم جمع، اردو میں | {C.SITE_NAME}",
    desc="PPF یا سکنیا سمریدھی اکاؤنٹ بند نہ ہو، اس کے لیے 31 مارچ تک کم از کم کتنا جمع کرنا ہے، اور رکے ہوئے اکاؤنٹ کو پھر چالو کرنے میں کتنا لگے گا۔",
    blurb="31 مارچ تک PPF اور سکنیا میں کم از کم جمع، اور رکے اکاؤنٹ کو پھر چالو کرنے کا خرچ۔",
    h1="31 مارچ سے پہلے اپنا PPF اور سکنیا سمریدھی اکاؤنٹ چالو رکھیں",
    lede=f"PPF اکاؤنٹ میں ہر ٹیکس سال کم از کم {_inr(_KP['min'])} اور سکنیا سمریدھی اکاؤنٹ میں کم از کم {_inr(_KS['min'])} جمع ہونا چاہیے، "
         "ورنہ اکاؤنٹ رک جاتا ہے۔ اپنے اکاؤنٹ چنیں اور چھوٹے ہوئے سال درج کریں: آپ کو اس سال کا کم از کم جمع، اکاؤنٹ پھر چالو کرنے کا خرچ، "
         "اور 31 مارچ کی کیلنڈر یاد دہانی دکھے گی۔",
    small="پورے ٹیکس سال (اپریل سے مارچ) گنے گئے ہیں جن میں کم از کم سے کم جمع ہوا۔ اعداد و شمار اسکیموں کے شائع شدہ قواعد سے ہیں؛ صحیح رقم "
          "آپ کا ڈاک خانہ یا بینک درخواست دیتے وقت نکالتا ہے۔ 31 مارچ تک کے دن بھارت کی آج کی تاریخ سے گنے جاتے ہیں۔ " + SHORT,
    secs=[("اس صفحے کے قواعد", [
        f"کم از کم جمع، ہر ٹیکس سال: PPF {_inr(_KP['min'])}، سکنیا سمریدھی {_inr(_KS['min'])}۔ ایک ٹیکس سال میں زیادہ سے زیادہ: PPF {_inr(_KP['max'])}، سکنیا {_inr(_KS['max'])}۔",
        "کم از کم جمع چھوٹ جائے تو PPF اکاؤنٹ “بند” (discontinued) ہو جاتا ہے: پھر سے چالو ہونے تک نہ قرض، نہ جزوی نکاسی۔ سکنیا اکاؤنٹ “ڈیفالٹ میں” (under default) چلا جاتا ہے۔",
        f"PPF کو میچورٹی سے پہلے پھر چالو کریں: ہر چھوٹے سال کے {_inr(_KP['min'])}، اور {_inr(_KP['fee'])} کی فیس۔",
        f"سکنیا کو اکاؤنٹ کھلنے کے {_KS['payYears']} سال کے اندر باقاعدہ (regularise) کریں: ہر چھوٹے سال کے {_inr(_KS['min'])} اور ہر چھوٹے سال کا "
        f"{_inr(_KS['penalty'])} جرمانہ۔",
        f"یوں ہی چھوڑ دیں تب بھی جمع رقم پر سود ملتا رہتا ہے۔ لیکن PPF میچور ہو کر بند ہونے تک آپ دوسرا PPF اکاؤنٹ نہیں کھول سکتے، اور سکنیا "
        f"{_KS['payYears']} سال بعد باقاعدہ نہیں ہو سکتا۔"]),
          ("PPF کی ₹50 فیس ایک بار یا ہر سال؟", [
        "PPF اسکیم، 2019 کہتی ہے کہ بند اکاؤنٹ میچورٹی کی مدت میں پچاس روپے کی فیس اور ہر ڈیفالٹ والے سال کے پانچ سو روپے کے کم از کم جمع کے بقایا کے ساتھ پھر چالو ہو سکتا ہے۔",
        f"ہر چھوٹے سال کے {_inr(_KP['min'])} واضح ہیں۔ الفاظ سے واضح نہیں کہ {_inr(_KP['fee'])} کی فیس ایک بار ہے یا ہر سال، اس لیے یہ صفحہ چھوٹے ہوئے جمع دکھاتا ہے "
        "لیکن PPF کا کل نہیں: فیس اپنے ڈاک خانے یا بینک سے پوچھیں۔",
        "سکنیا سمریدھی کا متن واضح ہے: ہر ڈیفالٹ والے سال کا پچاس روپے جرمانہ، اس لیے اس کا کل دکھایا جاتا ہے۔",
        "پیسے اسی ڈاک خانے یا بینک میں جمع کریں جہاں اکاؤنٹ ہے، تحریری درخواست کے ساتھ۔ جمع کرنے سے پہلے ان سے رقم پکی کر لیں۔"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "پھر چالو کرنے کو کچھ نہیں۔ "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "میرا PPF اکاؤنٹ ہے",
    "PPF: tax years with no deposit": "PPF: بغیر جمع والے ٹیکس سال",
    "Sukanya Samriddhi": "سکنیا سمریدھی",
    "I have a Sukanya Samriddhi account": "میرا سکنیا سمریدھی اکاؤنٹ ہے",
    "Sukanya: tax years with no deposit": "سکنیا: بغیر جمع والے ٹیکس سال",
    "Full years since the account was opened": "اکاؤنٹ کھلنے کے بعد سے پورے سال",
    "From the passbook. Needed if you missed a year": "پاس بک سے دیکھیں۔ کوئی سال چھوٹا ہو تو ضروری",
    "What to pay by 31 March": "31 مارچ تک کیا جمع کرنا ہے",
    "PPF calculator": "PPF کیلکولیٹر", "Sukanya Samriddhi calculator": "سکنیا سمریدھی کیلکولیٹر",
    "Track when each account matures": "دیکھیں کہ ہر اکاؤنٹ کب میچور ہوتا ہے",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "شروع کرنے کے لیے PPF یا سکنیا سمریدھی چنیں۔",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "سکنیا: چھوٹے ہوئے سال اکاؤنٹ کھلنے کے بعد کے پورے سالوں سے زیادہ نہیں ہو سکتے۔",
    "PPF: revival fee": "PPF: پھر چالو کرنے کی فیس", "PPF: total to revive": "PPF: پھر چالو کرنے کا کل",
    "Ask your post office or bank": "اپنے ڈاک خانے یا بینک سے پوچھیں",
    "Sukanya: to regularise": "سکنیا: باقاعدہ (regularise) کرنے کے لیے",
    "Sukanya: deposits": "سکنیا: جمع", "Sukanya: missed years": "سکنیا: چھوٹے ہوئے سال",
    "Can’t be regularised now": "اب باقاعدہ نہیں ہو سکتے",
    "PPF missed deposits": "PPF کے چھوٹے ہوئے جمع", "Sukanya missed deposits": "سکنیا کے چھوٹے ہوئے جمع", "Sukanya penalty": "سکنیا جرمانہ",
    "To regularise": "باقاعدہ کرنے کے لیے", "Missed deposits + penalty": "چھوٹے ہوئے جمع + جرمانہ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "صحیح رقم آپ کا ڈاک خانہ یا بینک درخواست کے وقت نکالتا ہے؛ جمع کرنے سے پہلے ان سے پوچھ لیں۔",
    "Add a 31 March reminder to my calendar": "31 مارچ کی یاد دہانی میرے کیلنڈر میں شامل کریں",
    "Nothing to revive.": "پھر چالو کرنے کو کچھ نہیں۔",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "پچھلے سال (اپریل سے مارچ) جن میں $1 سے کم جمع ہوا۔ کوئی نہیں تو 0۔ اس سال کو نہ گنیں"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "پچھلے سال جن میں $1 سے کم جمع ہوا۔ کوئی نہیں تو 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 تک: $2؛ $3۔"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 تک: $2؛ $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 تک: $2۔"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 تک: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: کم از کم $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: اس سال کے $1$2$3، اور اکاؤنٹ پھر چالو کرنے کے لیے $4 کے چھوٹے ہوئے جمع اور فیس"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "سکنیا: کم از کم $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "سکنیا: $1$2$3، جس سے چھوٹے ہوئے $4 باقاعدہ ہو جاتے ہیں"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "سکنیا: چھوٹے ہوئے $1 $2اب باقاعدہ نہیں ہو سکتے$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "سکنیا: $1کچھ واجب نہیں$2، جمع کا وقت ختم ہو چکا ہے"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1یہ تاریخ $2 دن دور ہے۔" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1یہ تاریخ کل ہے۔" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1یہ تاریخ آج ہے۔" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 کا کم از کم جمع"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "سکنیا: $1 کا کم از کم جمع"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: چھوٹے ہوئے جمع، $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "سکنیا: چھوٹے ہوئے جمع، $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "سکنیا: جرمانہ، $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "سکنیا: $1 تک کل"),
    (r"^Total by " + D + r"$", "$1 تک کل"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "باقاعدہ کرنے کی رقم + $2 کے لیے $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1، ایک بار یا ہر چھوٹے سال کے لیے: اپنے ڈاک خانے یا بینک سے پوچھیں"),
    (r"^None: deposits stop (\d+) years after opening$", "کوئی نہیں: اکاؤنٹ کھلنے کے $1 سال بعد جمع بند ہو جاتے ہیں"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: اسکیم کہتی ہے کہ اکاؤنٹ پھر چالو کرنے کے لیے “پچاس روپے کی فیس، اور ہر ڈیفالٹ والے سال کے پانچ سو روپے کے کم از کم جمع کا بقایا” لگتا ہے۔ "
     "اس میں واضح نہیں کہا گیا کہ $1 ایک بار ہے یا ہر سال، اس لیے یہاں PPF کا کل نہیں دکھایا گیا۔ اپنے ڈاک خانے یا بینک سے پوچھیں، اور اکاؤنٹ میچور ہونے سے پہلے اسے پھر چالو کریں۔"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "سکنیا میں اکاؤنٹ کھلنے سے $1 سال تک جمع لیے جاتے ہیں؛ چھوٹا ہوا سال انہی $2 سال کے اندر باقاعدہ ہو سکتا ہے۔"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ڈیفالٹ میں پڑا سکنیا اکاؤنٹ اگر کھلنے کے $1 سال کے اندر باقاعدہ نہ ہو، تو بعد میں باقاعدہ نہیں ہو سکتا۔ پوری جمع رقم پر، ڈیفالٹ سے پہلے کے جمع سمیت، اکاؤنٹ بند ہونے تک اسکیم کی شرح سے سود ملتا رہتا ہے۔"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "ہر ٹیکس سال کا کل جمع، چھوٹے ہوئے سالوں کے جمع سمیت، ہر اسکیم میں $1 کے اندر رہتا ہے۔"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: چھوٹے ہوئے ٹیکس سال 0 سے $1 تک کے پورے عدد میں درج کریں۔"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "سکنیا: چھوٹے ہوئے ٹیکس سال 0 سے $1 تک کے پورے عدد میں درج کریں۔"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "سکنیا: اکاؤنٹ کھلنے کے بعد کے پورے سال درج کریں، 0 سے $1 تک۔"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "سکنیا: اکاؤنٹ کھلنے کے بعد کے پورے سال درج کریں۔ چھوٹا ہوا سال اکاؤنٹ کھلنے کے $1 سال کے اندر ہی ٹھیک ہو سکتا ہے۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: اب تک جمع",
    "PPF: still due":
        "PPF: ابھی جمع کرنا باقی",
    "Sukanya: paid in so far":
        "سکنیا: اب تک جمع",
    "Sukanya: still due":
        "سکنیا: ابھی جمع کرنا باقی",
})
