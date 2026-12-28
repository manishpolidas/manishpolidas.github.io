"""Kashmiri page ks/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " کینٛہہ دُہ برونٛہہ بَرِو: 31 مارٕچ پتہٕ کٔرمُت جمع چھُ یِنہٕ وٲلِس ٹیکس ؤرِیس منٛز گٔنٛزرنہٕ یِوان۔"

PAGE = dict(
    name="PPF تہٕ سُکنیا کھاتہٕ تھٲوِو چالوٗ",
    title=f"PPF تہٕ سُکنیا سمردھی: 31 مارٕچ برونٛہہ کم از کم جمع، کٲشرِس منٛز | {C.SITE_NAME}",
    desc="PPF یا سُکنیا سمردھی کھاتہٕ بنٛد نہٕ گژھہِ، امہِ خٲطرٕ 31 مارٕچ تام کم از کم کوٗتاہ جمع کرُن چھُ، تہٕ رُکمُت کھاتہٕ دوبارٕ چالوٗ کرنس کوٗتاہ لگہِ۔",
    blurb="31 مارٕچ تام PPF تہٕ سُکنیا منٛز کم از کم جمع، تہٕ رُکمُت کھاتہٕ دوبارٕ چالوٗ کرنُک خرچ۔",
    h1="31 مارٕچ برونٛہہ پنُن PPF تہٕ سُکنیا سمردھی کھاتہٕ تھٲوِو چالوٗ",
    lede=f"PPF کھاتس منٛز گژھہِ پرٛتھ ٹیکس ؤری کم از کم {_inr(_KP['min'])} تہٕ سُکنیا سمردھی کھاتس منٛز کم از کم {_inr(_KS['min'])} جمع گژھُن، نتہٕ چھُ کھاتہٕ رُکان۔ پنٕنۍ کھاتہٕ ژٲرِو تہٕ ژھُٹمٕتۍ ؤری درج کٔرِو: توٚہۍ ؤچھِو یِمہِ ؤرِیُک کم از کم جمع، کھاتہٕ دوبارٕ چالوٗ کرنُک خرچ، تہٕ 31 مارٕچُک کیلنڈر یاد دِہانی۔",
    small="پوٗرٕ ٹیکس ؤری (اپریل پؠٹھٕ مارٕچ تام) چھِ گٔنٛزرنہٕ آمٕتۍ یِمن منٛز کم از کم کھوتہٕ کم جمع گوٚو۔ عدد چھِ سکیمن ہٕنٛدٮ۪ن شایع قاعدن پؠٹھٕ؛ صحیح رقم چھُ تُہُنٛد ڈاک خانہٕ یا بینک درخواست دِنہٕ وِزِ کڈان۔ 31 مارٕچ تام دُہ چھِ ہِندوستانٕچ اَزٕچ تٲریخ پؠٹھٕ گٔنٛزرنہٕ یِوان۔ " + SHORT,
    secs=[("یَتھ صفحُک قاعدٕ", [
        f"کم از کم جمع، پرٛتھ ٹیکس ؤری: PPF {_inr(_KP['min'])}، سُکنیا سمردھی {_inr(_KS['min'])}۔ اَکِس ٹیکس ؤرِیس منٛز زیادٕ کھوتہٕ زیادٕ: PPF {_inr(_KP['max'])}، سُکنیا {_inr(_KS['max'])}۔",
        "کم از کم رُکِتھ چھُ PPF کھاتہٕ “بنٛد” (discontinued) گژھان: دوبارٕ چالوٗ گژھنس تام نہٕ قرضہٕ، نہٕ جُزوی نِکاسی۔ سُکنیا کھاتہٕ چھُ “ڈیفالٹس منٛز” (under default) گژھان۔",
        f"PPF کٔرِو میچورٹی برونٛہہ دوبارٕ چالوٗ: پرٛتھ ژھُٹمتِس ؤرِیُک {_inr(_KP['min'])}، تہٕ {_inr(_KP['fee'])} فیس۔",
        f"سُکنیا کٔرِو کھاتہٕ کھلنہٕ پتہٕ {_KS['payYears']} ؤرِیَن اَندر باقاعدٕ (regularise): پرٛتھ ژھُٹمتِس ؤرِیُک {_inr(_KS['min'])} تہٕ پرٛتھ ژھُٹمتِس ؤرِیُک {_inr(_KS['penalty'])} جُرمانہٕ۔",
        f"یُتھے ترٛٲوِو تہِ چھُ جمع رقمہِ پؠٹھ سوٗد مِلان۔ مگر PPF میچور گٔژِتھ بنٛد گژھنس تام ہیٚکِو نہٕ توٚہۍ دوٚیِم PPF کھاتہٕ کھولِتھ، تہٕ سُکنیا ہیٚکہِ نہٕ {_KS['payYears']} ؤرِیَن پتہٕ باقاعدٕ گٔژِتھ۔"]),
          ("PPF ہُنٛد ₹50 فیس اَکہِ لٹہِ کِنہٕ پرٛتھ ؤری؟", [
        "PPF سکیم، 2019 چھےٚ وَنان زِ بنٛد کھاتہٕ ہیٚکہِ میچورٹی مُدتس منٛز پنٛژاہن روپین ہٕنٛزِ فیس تہٕ پرٛتھ ڈیفالٹ ؤرِیُک پانٛژن ہتن روپین ہٕنٛدِس کم از کم جمعکِس بقایاہس سٟتۍ دوبارٕ چالوٗ گٔژِتھ۔",
        f"پرٛتھ ژھُٹمتِس ؤرِیُک {_inr(_KP['min'])} چھُ صاف۔ لفظن منٛز چھُنہٕ صاف زِ {_inr(_KP['fee'])} فیس چھا اَکہِ لٹہِ کِنہٕ پرٛتھ ؤری، امہِ کِنۍ چھُ یہِ صفحہٕ ژھُٹمٕتۍ جمع ہاوان مگر PPF ہُنٛد کُل نہٕ: فیس پرٛژھِو پنٕنِس ڈاک خانس یا بینکس۔",
        "سُکنیا سمردھی ہُنٛد متن چھُ صاف: پرٛتھ ڈیفالٹ ؤرِیُک پنٛژاہ روپیہ جُرمانہٕ، امہِ کِنۍ چھُ امیُک کُل ہاونہٕ یِوان۔",
        "پونٛسہٕ بَرِو تَتھی ڈاک خانس یا بینکس منٛز یتیٚن کھاتہٕ چھُ، تحریری درخواستہِ سٟتۍ۔ بَرنہٕ برونٛہہ کٔرِو تِمن سٟتۍ رقم پکٕ۔"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "دوبارٕ چالوٗ کرنہٕ خٲطرٕ کیہہ نہٕ۔ "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "میٲنۍ چھُ PPF کھاتہٕ",
    "PPF: tax years with no deposit": "PPF: جمع بغٲر ٹیکس ؤری",
    "Sukanya Samriddhi": "سُکنیا سمردھی",
    "I have a Sukanya Samriddhi account": "میٲنۍ چھُ سُکنیا سمردھی کھاتہٕ",
    "Sukanya: tax years with no deposit": "سُکنیا: جمع بغٲر ٹیکس ؤری",
    "Full years since the account was opened": "کھاتہٕ کھلنہٕ پتہٕ پوٗرٕ ؤری",
    "From the passbook. Needed if you missed a year": "پاس بُکہِ پؠٹھٕ۔ اگر کانٛہہ ؤری ژھُٹیوٚو تیٚلہِ ضروری",
    "What to pay by 31 March": "31 مارٕچ تام کیاہ بَرُن",
    "PPF calculator": "PPF کیلکولیٹر", "Sukanya Samriddhi calculator": "سُکنیا سمردھی کیلکولیٹر",
    "Track when each account matures": "پرٛتھ کھاتہٕ کر میچور گژھان چھُ، تمیُک حساب تھٲوِو",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "شروٗع کرنہٕ خٲطرٕ ژٲرِو PPF یا سُکنیا سمردھی۔",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "سُکنیا: ژھُٹمٕتۍ ؤری ہیٚکن نہٕ کھاتہٕ کھلنہٕ پتہٕ کِس پوٚرٕ ؤرِیَن کھوتہٕ زیادٕ آسِتھ۔",
    "PPF: revival fee": "PPF: دوبارٕ چالوٗ کرنٕچ فیس", "PPF: total to revive": "PPF: دوبارٕ چالوٗ کرنہٕ خٲطرٕ کُل",
    "Ask your post office or bank": "پنٕنِس ڈاک خانس یا بینکس پرٛژھِو",
    "Sukanya: to regularise": "سُکنیا: باقاعدٕ کرنہٕ خٲطرٕ",
    "Sukanya: deposits": "سُکنیا: جمع", "Sukanya: missed years": "سُکنیا: ژھُٹمٕتۍ ؤری",
    "Can’t be regularised now": "وۄنۍ ہیٚکہِ نہٕ باقاعدٕ گٔژِتھ",
    "PPF missed deposits": "PPF ژھُٹمٕتۍ جمع", "Sukanya missed deposits": "سُکنیا ژھُٹمٕتۍ جمع", "Sukanya penalty": "سُکنیا جُرمانہٕ",
    "To regularise": "باقاعدٕ کرنہٕ خٲطرٕ", "Missed deposits + penalty": "ژھُٹمٕتۍ جمع + جُرمانہٕ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "تُہُنٛد ڈاک خانہٕ یا بینک چھُ درخواست دِنہٕ وِزِ صحیح رقم کڈان؛ بَرنہٕ برونٛہہ پرٛژھِو تِمن۔",
    "Add a 31 March reminder to my calendar": "میٲنِس کیلنڈرس منٛز 31 مارٕچُک یاد دِہانی ژٕھنِو",
    "Nothing to revive.": "دوبارٕ چالوٗ کرنہٕ خٲطرٕ کیہہ نہٕ۔",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "گُزرمٕتۍ ؤری (اپریل پؠٹھٕ مارٕچ تام) یِمن منٛز $1 کھوتہٕ کم جمع گوٚو۔ کانٛہہ نہٕ آسہِ تیٚلہِ 0۔ یہِ ؤری مَہ گٔنٛزرِو"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "گُزرمٕتۍ ؤری یِمن منٛز $1 کھوتہٕ کم جمع گوٚو۔ کانٛہہ نہٕ آسہِ تیٚلہِ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 تام: $2؛ $3۔"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 تام: $2؛ $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 تام: $2۔"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 تام: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: کم از کم $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: یِمہِ ؤرِیہِ خٲطرٕ $1$2$3، تہٕ $4 ژھُٹمٕتۍ جمع تہٕ دوبارٕ چالوٗ کرنٕچ فیس"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "سُکنیا: کم از کم $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "سُکنیا: $1$2$3، یُس $4 ژھُٹمٕتۍ باقاعدٕ کران چھُ"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "سُکنیا: ژھُٹمٕتۍ $1 $2ہیٚکن نہٕ باقاعدٕ گٔژِتھ$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "سُکنیا: $1کیہہ واجِب نہٕ$2، جمعُک وقت گوٚو ختم"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1یہِ تٲریخ چھےٚ $2 دُہ دوٗر۔" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1یہِ تٲریخ چھےٚ پگاہ۔" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1یہِ تٲریخ چھےٚ از۔" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 خٲطرٕ کم از کم"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "سُکنیا: $1 خٲطرٕ کم از کم"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: ژھُٹمٕتۍ جمع، $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "سُکنیا: ژھُٹمٕتۍ جمع، $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "سُکنیا: جُرمانہٕ، $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "سُکنیا: $1 تام کُل"),
    (r"^Total by " + D + r"$", "$1 تام کُل"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "باقاعدٕ کرنہٕ خٲطرٕ + $2 خٲطرٕ $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1، اَکہِ لٹہِ یا پرٛتھ ژھُٹمتِس ؤرِیس خٲطرٕ: پنٕنِس ڈاک خانس یا بینکس پرٛژھِو"),
    (r"^None: deposits stop (\d+) years after opening$", "کانٛہہ نہٕ: کھاتہٕ کھلنہٕ پتہٕ $1 ؤری چھُ جمع رُکان"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: سکیم چھےٚ وَنان زِ دوبارٕ چالوٗ کرنس لگہِ “پنٛژاہن روپین فیس تہٕ پرٛتھ ڈیفالٹ ؤرِیُک پانٛژن ہتن روپین ہُنٛد کم از کم جمعُک بقایا”۔ یہِ چھےٚ نہٕ صاف وَنان زِ $1 چھا اَکہِ لٹہِ کِنہٕ پرٛتھ ؤری، امہِ کِنۍ چھُنہٕ یتیٚن PPF ہُنٛد کُل ہاونہٕ یِوان۔ پنٕنِس ڈاک خانس یا بینکس پرٛژھِو، تہٕ کھاتہٕ میچور گژھنہٕ برونٛہہ کٔرِو دوبارٕ چالوٗ۔"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "سُکنیا جمع چھِ کھاتہٕ کھلنہٕ پؠٹھٕ $1 ؤری ہیٚنہٕ یِوان؛ ژھُٹمُت ؤری ہیٚکہِ صرف تِمن $2 ؤرِیَن اَندر باقاعدٕ گٔژِتھ۔"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ڈیفالٹس منٛز سُکنیا کھاتہٕ یُس کھلنہٕ پتہٕ $1 ؤرِیَن اَندر باقاعدٕ نہٕ گژھہِ، ہیٚکہِ نہٕ پتہٕ باقاعدٕ گٔژِتھ۔ سورُے بیلنس، ڈیفالٹ برونٛہہ ہٕنٛدۍ جمع شٲمِل، چھُ بنٛد گژھنس تام سکیمٕچ شرحہِ پؠٹھ سوٗد مِلان۔"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "پرٛتھ ٹیکس ؤرِیُک کُل، ژھُٹمتٮ۪ن ؤرِیَن ہٕنٛدۍ جمع شٲمِل، روزِ پرٛتھ سکیمس خٲطرٕ $1 اَندر۔"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: ژھُٹمٕتۍ ٹیکس ؤری 0 پؠٹھٕ $1 تام پوٗرٕ عدد بٔنِتھ درج کٔرِو۔"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "سُکنیا: ژھُٹمٕتۍ ٹیکس ؤری 0 پؠٹھٕ $1 تام پوٗرٕ عدد بٔنِتھ درج کٔرِو۔"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "سُکنیا: کھاتہٕ کھلنہٕ پتہٕ پوٗرٕ ؤری درج کٔرِو، 0 پؠٹھٕ $1 تام۔"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "سُکنیا: کھاتہٕ کھلنہٕ پتہٕ پوٗرٕ ؤری درج کٔرِو۔ ژھُٹمُت ؤری ہیٚکہِ صرف کھاتہٕ کھلنہٕ پتہٕ $1 ؤرِیَن اَندر ٹھیک گٔژِتھ۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: وُنیُک تام جمع",
    "PPF: still due":
        "PPF: وُنہِ جمع کرُن باقی",
    "Sukanya: paid in so far":
        "سُکنیا: وُنیُک تام جمع",
    "Sukanya: still due":
        "سُکنیا: وُنہِ جمع کرُن باقی",
})
