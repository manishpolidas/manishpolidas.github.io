"""Bengali page bn/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.bn.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " কয়েক দিন আগে জমা দিন: 31 মার্চের পরে করা জমা পরের কর বছরে ধরা হয়।"

PAGE = dict(
    name="PPF আর সুকন্যা অ্যাকাউন্ট চালু রাখুন",
    title=f"PPF আর সুকন্যা সমৃদ্ধি: 31 মার্চের আগে ন্যূনতম জমা, বাংলায় | {C.SITE_NAME}",
    desc="PPF বা সুকন্যা সমৃদ্ধি অ্যাকাউন্ট যাতে বন্ধ না হয়, তার জন্য 31 মার্চের মধ্যে অন্তত কত জমা দিতে হবে, আর থেমে যাওয়া অ্যাকাউন্ট আবার চালু করতে কত লাগবে।",
    blurb="31 মার্চের মধ্যে PPF আর সুকন্যায় ন্যূনতম জমা, আর থেমে যাওয়া অ্যাকাউন্ট আবার চালুর খরচ।",
    h1="31 মার্চের আগে আপনার PPF আর সুকন্যা সমৃদ্ধি অ্যাকাউন্ট চালু রাখুন",
    lede=f"PPF অ্যাকাউন্টে প্রতি কর বছরে অন্তত {_inr(_KP['min'])} আর সুকন্যা সমৃদ্ধি অ্যাকাউন্টে অন্তত {_inr(_KS['min'])} জমা হতে হবে, "
         "নইলে অ্যাকাউন্ট থেমে যায়। আপনার অ্যাকাউন্ট বেছে নিন আর বাদ পড়া বছর লিখুন: আপনি দেখবেন এ বছরের ন্যূনতম জমা, অ্যাকাউন্ট আবার চালুর খরচ, "
         "আর 31 মার্চের ক্যালেন্ডার রিমাইন্ডার।",
    small="যে পুরো কর বছরগুলিতে (এপ্রিল থেকে মার্চ) ন্যূনতমের চেয়ে কম জমা হয়েছে সেগুলি গোনা হয়েছে। অঙ্কগুলি প্রকল্পের প্রকাশিত নিয়ম থেকে; সঠিক অঙ্ক "
          "আপনার ডাকঘর বা ব্যাংক আবেদনের সময় হিসাব করে। 31 মার্চ পর্যন্ত দিন ভারতের আজকের তারিখ থেকে গোনা হয়। " + SHORT,
    secs=[("এই পাতার নিয়ম", [
        f"ন্যূনতম জমা, প্রতি কর বছরে: PPF {_inr(_KP['min'])}, সুকন্যা সমৃদ্ধি {_inr(_KS['min'])}। এক কর বছরে সর্বোচ্চ: PPF {_inr(_KP['max'])}, সুকন্যা {_inr(_KS['max'])}।",
        "ন্যূনতম বাদ পড়লে PPF অ্যাকাউন্ট “বন্ধ” (discontinued) হয়ে যায়: আবার চালু না হওয়া পর্যন্ত ঋণ বা আংশিক তোলা যায় না। সুকন্যা অ্যাকাউন্ট “খেলাপি” (under default) হয়ে যায়।",
        f"মেয়াদ শেষের আগে PPF আবার চালু করুন: প্রতিটি বাদ পড়া বছরের {_inr(_KP['min'])}, আর {_inr(_KP['fee'])} ফি।",
        f"সুকন্যা অ্যাকাউন্ট খোলার {_KS['payYears']} বছরের মধ্যে নিয়মিত (regularise) করুন: প্রতিটি বাদ পড়া বছরের {_inr(_KS['min'])} আর প্রতিটি বাদ পড়া বছরের "
        f"{_inr(_KS['penalty'])} জরিমানা।",
        f"এমনি ফেলে রাখলেও জমা টাকায় সুদ পেতে থাকবেন। কিন্তু PPF মেয়াদ শেষে বন্ধ না হওয়া পর্যন্ত আপনি আর একটা PPF অ্যাকাউন্ট খুলতে পারবেন না, আর সুকন্যা "
        f"{_KS['payYears']} বছর পরে নিয়মিত করা যায় না।"]),
          ("PPF-এর ₹50 ফি একবার না প্রতি বছর?", [
        "PPF প্রকল্প, 2019 বলে বন্ধ অ্যাকাউন্ট মেয়াদের মধ্যে পঞ্চাশ টাকা ফি আর প্রতিটি খেলাপি বছরের পাঁচশো টাকা ন্যূনতম জমার বকেয়াসহ আবার চালু করা যায়।",
        f"প্রতিটি বাদ পড়া বছরের {_inr(_KP['min'])} স্পষ্ট। কথাগুলি থেকে স্পষ্ট নয় যে {_inr(_KP['fee'])} ফি একবার না প্রতি বছর, তাই এই পাতা বাদ পড়া জমা দেখায় "
        "কিন্তু PPF-এর মোট নয়: ফি নিজের ডাকঘর বা ব্যাংকে জিজ্ঞেস করুন।",
        "সুকন্যা সমৃদ্ধির কথা স্পষ্ট: প্রতিটি খেলাপি বছরের পঞ্চাশ টাকা জরিমানা, তাই তার মোট দেখানো হয়।",
        "টাকা সেই ডাকঘর বা ব্যাংকেই জমা দিন যেখানে অ্যাকাউন্ট আছে, লিখিত আবেদনসহ। জমার আগে তাঁদের কাছে অঙ্কটা নিশ্চিত করে নিন।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "আবার চালু করার কিছু নেই। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "আমার PPF অ্যাকাউন্ট আছে",
    "PPF: tax years with no deposit": "PPF: জমা ছাড়া কর বছর",
    "Sukanya Samriddhi": "সুকন্যা সমৃদ্ধি",
    "I have a Sukanya Samriddhi account": "আমার সুকন্যা সমৃদ্ধি অ্যাকাউন্ট আছে",
    "Sukanya: tax years with no deposit": "সুকন্যা: জমা ছাড়া কর বছর",
    "Full years since the account was opened": "অ্যাকাউন্ট খোলার পর থেকে পুরো বছর",
    "From the passbook. Needed if you missed a year": "পাসবই থেকে দেখুন। কোনো বছর বাদ পড়লে জরুরি",
    "What to pay by 31 March": "31 মার্চের মধ্যে কী জমা দিতে হবে",
    "PPF calculator": "PPF ক্যালকুলেটর", "Sukanya Samriddhi calculator": "সুকন্যা সমৃদ্ধি ক্যালকুলেটর",
    "Track when each account matures": "দেখুন প্রতিটি অ্যাকাউন্টের মেয়াদ কবে শেষ হয়",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "শুরু করতে PPF বা সুকন্যা সমৃদ্ধি বেছে নিন।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "সুকন্যা: বাদ পড়া বছর অ্যাকাউন্ট খোলার পরের পুরো বছরের চেয়ে বেশি হতে পারে না।",
    "PPF: revival fee": "PPF: আবার চালুর ফি", "PPF: total to revive": "PPF: আবার চালুর মোট",
    "Ask your post office or bank": "আপনার ডাকঘর বা ব্যাংকে জিজ্ঞেস করুন",
    "Sukanya: to regularise": "সুকন্যা: নিয়মিত (regularise) করতে",
    "Sukanya: deposits": "সুকন্যা: জমা", "Sukanya: missed years": "সুকন্যা: বাদ পড়া বছর",
    "Can’t be regularised now": "এখন আর নিয়মিত করা যায় না",
    "PPF missed deposits": "PPF-এর বাদ পড়া জমা", "Sukanya missed deposits": "সুকন্যার বাদ পড়া জমা", "Sukanya penalty": "সুকন্যা জরিমানা",
    "To regularise": "নিয়মিত করতে", "Missed deposits + penalty": "বাদ পড়া জমা + জরিমানা",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "সঠিক অঙ্ক আপনার ডাকঘর বা ব্যাংক আবেদনের সময় হিসাব করে; জমার আগে তাঁদের জিজ্ঞেস করে নিন।",
    "Add a 31 March reminder to my calendar": "31 মার্চের রিমাইন্ডার আমার ক্যালেন্ডারে যোগ করুন",
    "Nothing to revive.": "আবার চালু করার কিছু নেই।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "আগের বছরগুলি (এপ্রিল থেকে মার্চ) যাতে $1-এর কম জমা হয়েছে। না থাকলে 0। এ বছর গুনবেন না"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "আগের বছরগুলি যাতে $1-এর কম জমা হয়েছে। না থাকলে 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1-এর মধ্যে: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1-এর মধ্যে: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1-এর মধ্যে: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1-এর মধ্যে: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: অন্তত $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: এ বছরের $1$2$3, আর অ্যাকাউন্ট আবার চালু করতে $4 বাদ পড়া জমা আর ফি"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "সুকন্যা: অন্তত $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "সুকন্যা: $1$2$3, যাতে বাদ পড়া $4 নিয়মিত হয়ে যায়"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "সুকন্যা: বাদ পড়া $1 $2এখন আর নিয়মিত করা যায় না$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "সুকন্যা: $1কিছু প্রাপ্য নয়$2, জমার সময় শেষ হয়ে গেছে"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1এই তারিখ আর $2 দিন বাকি।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1এই তারিখ কাল।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1এই তারিখ আজ।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1-এর ন্যূনতম জমা"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "সুকন্যা: $1-এর ন্যূনতম জমা"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: বাদ পড়া জমা, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "সুকন্যা: বাদ পড়া জমা, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "সুকন্যা: জরিমানা, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "সুকন্যা: $1-এর মধ্যে মোট"),
    (r"^Total by " + D + r"$", "$1-এর মধ্যে মোট"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "নিয়মিত করার অঙ্ক + $2-এর জন্য $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, একবার বা প্রতিটি বাদ পড়া বছরের জন্য: আপনার ডাকঘর বা ব্যাংকে জিজ্ঞেস করুন"),
    (r"^None: deposits stop (\d+) years after opening$", "কিছু নয়: অ্যাকাউন্ট খোলার $1 বছর পরে জমা বন্ধ হয়ে যায়"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: প্রকল্প বলে অ্যাকাউন্ট আবার চালু করতে “পঞ্চাশ টাকা ফি, আর প্রতিটি খেলাপি বছরের পাঁচশো টাকা ন্যূনতম জমার বকেয়া” লাগে। "
     "এতে স্পষ্ট বলা নেই যে $1 একবার না প্রতি বছর, তাই এখানে PPF-এর মোট দেখানো হয়নি। আপনার ডাকঘর বা ব্যাংকে জিজ্ঞেস করুন, আর মেয়াদ শেষের আগে অ্যাকাউন্ট আবার চালু করুন।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "সুকন্যায় অ্যাকাউন্ট খোলার পর $1 বছর পর্যন্ত জমা নেওয়া হয়; বাদ পড়া বছর এই $2 বছরের মধ্যেই নিয়মিত করা যায়।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "খেলাপি সুকন্যা অ্যাকাউন্ট খোলার $1 বছরের মধ্যে নিয়মিত না হলে, পরে আর নিয়মিত করা যায় না। পুরো জমা টাকায়, খেলাপির আগের জমাসহ, অ্যাকাউন্ট বন্ধ না হওয়া পর্যন্ত প্রকল্পের হারে সুদ মিলতে থাকে।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "প্রতি কর বছরের মোট জমা, বাদ পড়া বছরের জমাসহ, প্রতিটি প্রকল্পে $1-এর মধ্যে থাকে।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: বাদ পড়া কর বছর 0 থেকে $1 পর্যন্ত পূর্ণ সংখ্যায় লিখুন।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "সুকন্যা: বাদ পড়া কর বছর 0 থেকে $1 পর্যন্ত পূর্ণ সংখ্যায় লিখুন।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "সুকন্যা: অ্যাকাউন্ট খোলার পরের পুরো বছর লিখুন, 0 থেকে $1 পর্যন্ত।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "সুকন্যা: অ্যাকাউন্ট খোলার পরের পুরো বছর লিখুন। বাদ পড়া বছর অ্যাকাউন্ট খোলার $1 বছরের মধ্যেই ঠিক করা যায়।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: এখনও পর্যন্ত জমা",
    "PPF: still due":
        "PPF: এখনও জমা দেওয়া বাকি",
    "Sukanya: paid in so far":
        "সুকন্যা: এখনও পর্যন্ত জমা",
    "Sukanya: still due":
        "সুকন্যা: এখনও জমা দেওয়া বাকি",
})
