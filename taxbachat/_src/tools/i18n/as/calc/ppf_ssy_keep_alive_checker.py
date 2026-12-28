"""Assamese page as/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from ..ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " কেইদিনমান আগতে দিয়ক: 31 মাৰ্চৰ পিছত কৰা জমা পিছৰ কৰ বৰ্ষত গণনা হয়।"

PAGE = dict(
    name="PPF আৰু সুকন্যা একাউণ্ট সক্ৰিয় ৰাখক",
    title=f"PPF আৰু সুকন্যা সমৃদ্ধি: 31 মাৰ্চৰ আগতে নিম্নতম জমা, অসমীয়াত | {C.SITE_NAME}",
    desc="PPF বা সুকন্যা সমৃদ্ধি একাউণ্ট বন্ধ নহ’বলৈ 31 মাৰ্চৰ ভিতৰত অন্ততঃ কিমান জমা কৰিব লাগে, আৰু ৰৈ যোৱা একাউণ্ট পুনৰ সক্ৰিয় কৰিবলৈ কিমান লাগিব।",
    blurb="31 মাৰ্চৰ ভিতৰত PPF আৰু সুকন্যাত নিম্নতম জমা, আৰু ৰৈ যোৱা একাউণ্ট পুনৰ সক্ৰিয় কৰাৰ খৰচ।",
    h1="31 মাৰ্চৰ আগতে আপোনাৰ PPF আৰু সুকন্যা সমৃদ্ধি একাউণ্ট সক্ৰিয় ৰাখক",
    lede=f"PPF একাউণ্টত প্ৰতি কৰ বৰ্ষত অন্ততঃ {_inr(_KP['min'])} আৰু সুকন্যা সমৃদ্ধি একাউণ্টত অন্ততঃ {_inr(_KS['min'])} জমা হ’ব লাগে, নহ’লে একাউণ্ট ৰৈ যায়। আপোনাৰ একাউণ্ট বাছক আৰু বাদ পৰা বছৰবোৰ দিয়ক: আপুনি এই বছৰৰ নিম্নতম জমা, একাউণ্ট পুনৰ সক্ৰিয় কৰাৰ খৰচ, আৰু 31 মাৰ্চৰ কেলেণ্ডাৰ সোঁৱৰণী দেখিব।",
    small="নিম্নতমতকৈ কম জমা হোৱা সম্পূৰ্ণ কৰ বৰ্ষ (এপ্ৰিলৰ পৰা মাৰ্চ) গণনা কৰা হৈছে। সংখ্যাবোৰ আঁচনিৰ প্ৰকাশিত নিয়মৰ পৰা; সঠিক পৰিমাণ আপোনাৰ ডাকঘৰ বা বেংকে আবেদনৰ সময়ত উলিয়ায়। 31 মাৰ্চলৈকে দিন ভাৰতৰ আজিৰ তাৰিখৰ পৰা গণনা কৰা হয়। " + SHORT,
    secs=[("এই পৃষ্ঠাৰ নিয়ম", [
        f"নিম্নতম জমা, প্ৰতি কৰ বৰ্ষত: PPF {_inr(_KP['min'])}, সুকন্যা সমৃদ্ধি {_inr(_KS['min'])}। এটা কৰ বৰ্ষত সৰ্বোচ্চ: PPF {_inr(_KP['max'])}, সুকন্যা {_inr(_KS['max'])}।",
        "নিম্নতম জমা বাদ পৰিলে PPF একাউণ্ট “বন্ধ” (discontinued) হৈ যায়: পুনৰ সক্ৰিয় নোহোৱালৈকে ঋণ বা আংশিক ধন উলিওৱা নাযায়। সুকন্যা একাউণ্ট “খেলাপ” (under default) অৱস্থালৈ যায়।",
        f"ম্যাদ পূৰ্ণ হোৱাৰ আগতে PPF পুনৰ সক্ৰিয় কৰক: বাদ পৰা প্ৰতি বছৰৰ {_inr(_KP['min'])}, আৰু {_inr(_KP['fee'])} মাচুল।",
        f"একাউণ্ট খোলাৰ {_KS['payYears']} বছৰৰ ভিতৰত সুকন্যা নিয়মীয়া (regularise) কৰক: বাদ পৰা প্ৰতি বছৰৰ {_inr(_KS['min'])} আৰু বাদ পৰা প্ৰতি বছৰৰ {_inr(_KS['penalty'])} জৰিমনা।",
        f"এনেয়ে এৰি দিলেও জমা ধনত সুত পাই থাকে। কিন্তু PPF ম্যাদ পূৰ্ণ হৈ বন্ধ নোহোৱালৈকে আপুনি আন এটা PPF একাউণ্ট খুলিব নোৱাৰে, আৰু সুকন্যা {_KS['payYears']} বছৰৰ পিছত নিয়মীয়া কৰিব নোৱাৰি।"]),
          ("PPF ৰ ₹50 মাচুল এবাৰ নে প্ৰতি বছৰে?", [
        "PPF আঁচনি, 2019 এ কয় যে বন্ধ একাউণ্ট ম্যাদৰ ভিতৰত পঞ্চাশ টকা মাচুল আৰু খেলাপ হোৱা প্ৰতি বছৰৰ পাঁচশ টকাৰ নিম্নতম জমাৰ বকেয়াৰ সৈতে পুনৰ সক্ৰিয় কৰিব পাৰি।",
        f"বাদ পৰা প্ৰতি বছৰৰ {_inr(_KP['min'])} স্পষ্ট। শব্দবোৰৰ পৰা স্পষ্ট নহয় যে {_inr(_KP['fee'])} মাচুল এবাৰ নে প্ৰতি বছৰে, সেয়েহে এই পৃষ্ঠাই বাদ পৰা জমা দেখুৱায় কিন্তু PPF ৰ মুঠ নেদেখুৱায়: মাচুলৰ কথা আপোনাৰ ডাকঘৰ বা বেংকক সোধক।",
        "সুকন্যা সমৃদ্ধিৰ পাঠ স্পষ্ট: খেলাপ হোৱা প্ৰতি বছৰৰ পঞ্চাশ টকা জৰিমনা, সেয়েহে তাৰ মুঠ দেখুওৱা হয়।",
        "একাউণ্ট থকা একেটা ডাকঘৰ বা বেংকতে লিখিত আবেদনৰ সৈতে ধন দিয়ক। দিয়াৰ আগতে তেওঁলোকৰ পৰা পৰিমাণ নিশ্চিত কৰি লওক।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "পুনৰ সক্ৰিয় কৰিবলৈ একো নাই। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "মোৰ PPF একাউণ্ট আছে",
    "PPF: tax years with no deposit": "PPF: জমা নোহোৱা কৰ বৰ্ষ",
    "Sukanya Samriddhi": "সুকন্যা সমৃদ্ধি",
    "I have a Sukanya Samriddhi account": "মোৰ সুকন্যা সমৃদ্ধি একাউণ্ট আছে",
    "Sukanya: tax years with no deposit": "সুকন্যা: জমা নোহোৱা কৰ বৰ্ষ",
    "Full years since the account was opened": "একাউণ্ট খোলাৰ পিছৰ সম্পূৰ্ণ বছৰ",
    "From the passbook. Needed if you missed a year": "পাছবুকৰ পৰা চাওক। কোনো বছৰ বাদ পৰিলে প্ৰয়োজনীয়",
    "What to pay by 31 March": "31 মাৰ্চৰ ভিতৰত কি দিব লাগে",
    "PPF calculator": "PPF কেলকুলেটৰ", "Sukanya Samriddhi calculator": "সুকন্যা সমৃদ্ধি কেলকুলেটৰ",
    "Track when each account matures": "প্ৰতিটো একাউণ্টৰ ম্যাদ কেতিয়া পূৰ্ণ হয় চাওক",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "আৰম্ভ কৰিবলৈ PPF বা সুকন্যা সমৃদ্ধি বাছক।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "সুকন্যা: বাদ পৰা বছৰ একাউণ্ট খোলাৰ পিছৰ সম্পূৰ্ণ বছৰতকৈ বেছি হ’ব নোৱাৰে।",
    "PPF: revival fee": "PPF: পুনৰ সক্ৰিয় কৰাৰ মাচুল", "PPF: total to revive": "PPF: পুনৰ সক্ৰিয় কৰাৰ মুঠ",
    "Ask your post office or bank": "আপোনাৰ ডাকঘৰ বা বেংকক সোধক",
    "Sukanya: to regularise": "সুকন্যা: নিয়মীয়া (regularise) কৰিবলৈ",
    "Sukanya: deposits": "সুকন্যা: জমা", "Sukanya: missed years": "সুকন্যা: বাদ পৰা বছৰ",
    "Can’t be regularised now": "এতিয়া নিয়মীয়া কৰিব নোৱাৰি",
    "PPF missed deposits": "PPF ৰ বাদ পৰা জমা", "Sukanya missed deposits": "সুকন্যাৰ বাদ পৰা জমা", "Sukanya penalty": "সুকন্যা জৰিমনা",
    "To regularise": "নিয়মীয়া কৰিবলৈ", "Missed deposits + penalty": "বাদ পৰা জমা + জৰিমনা",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "সঠিক পৰিমাণ আপোনাৰ ডাকঘৰ বা বেংকে আবেদনৰ সময়ত উলিয়ায়; দিয়াৰ আগতে তেওঁলোকক সোধক।",
    "Add a 31 March reminder to my calendar": "31 মাৰ্চৰ সোঁৱৰণী মোৰ কেলেণ্ডাৰত যোগ কৰক",
    "Nothing to revive.": "পুনৰ সক্ৰিয় কৰিবলৈ একো নাই।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "যোৱা বছৰবোৰ (এপ্ৰিলৰ পৰা মাৰ্চ) য’ত $1 তকৈ কম জমা হৈছিল। নাথাকিলে 0। এই বছৰ গণনা নকৰিব"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "যোৱা বছৰবোৰ য’ত $1 তকৈ কম জমা হৈছিল। নাথাকিলে 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 ৰ ভিতৰত: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 ৰ ভিতৰত: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 ৰ ভিতৰত: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 ৰ ভিতৰত: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: অন্ততঃ $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: এই বছৰৰ $1$2$3, আৰু একাউণ্ট পুনৰ সক্ৰিয় কৰিবলৈ $4 বাদ পৰা জমা আৰু মাচুল"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "সুকন্যা: অন্ততঃ $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "সুকন্যা: $1$2$3, যাৰ ফলত বাদ পৰা $4 নিয়মীয়া হয়"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "সুকন্যা: বাদ পৰা $1 $2এতিয়া নিয়মীয়া কৰিব নোৱাৰি$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "সুকন্যা: $1একো দিবলগীয়া নাই$2, জমাৰ সময় শেষ হৈছে"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1এই তাৰিখলৈ $2 দিন বাকী।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1এই তাৰিখ কাইলৈ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1এই তাৰিখ আজি।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 ৰ নিম্নতম জমা"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "সুকন্যা: $1 ৰ নিম্নতম জমা"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: বাদ পৰা জমা, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "সুকন্যা: বাদ পৰা জমা, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "সুকন্যা: জৰিমনা, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "সুকন্যা: $1 লৈকে মুঠ"),
    (r"^Total by " + D + r"$", "$1 লৈকে মুঠ"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "নিয়মীয়া কৰাৰ পৰিমাণ + $2 ৰ বাবে $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, এবাৰ বা বাদ পৰা প্ৰতি বছৰৰ বাবে: আপোনাৰ ডাকঘৰ বা বেংকক সোধক"),
    (r"^None: deposits stop (\d+) years after opening$", "নাই: একাউণ্ট খোলাৰ $1 বছৰৰ পিছত জমা বন্ধ হয়"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: আঁচনিয়ে কয় যে পুনৰ সক্ৰিয় কৰিবলৈ “পঞ্চাশ টকা মাচুল, আৰু খেলাপ হোৱা প্ৰতি বছৰৰ পাঁচশ টকাৰ নিম্নতম জমাৰ বকেয়া” লাগে। $1 এবাৰ নে প্ৰতি বছৰে সেয়া স্পষ্টকৈ কোৱা হোৱা নাই, সেয়েহে ইয়াত PPF ৰ মুঠ দেখুওৱা হোৱা নাই। আপোনাৰ ডাকঘৰ বা বেংকক সোধক, আৰু একাউণ্টৰ ম্যাদ পূৰ্ণ হোৱাৰ আগতে পুনৰ সক্ৰিয় কৰক।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "সুকন্যাত একাউণ্ট খোলাৰ পৰা $1 বছৰলৈকে জমা লোৱা হয়; বাদ পৰা বছৰ এই $2 বছৰৰ ভিতৰতহে নিয়মীয়া কৰিব পাৰি।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "খেলাপ হোৱা সুকন্যা একাউণ্ট খোলাৰ $1 বছৰৰ ভিতৰত নিয়মীয়া নহ’লে পিছত নিয়মীয়া কৰিব নোৱাৰি। সম্পূৰ্ণ জমা ধনত, খেলাপৰ আগৰ জমাসহ, একাউণ্ট বন্ধ নোহোৱালৈকে আঁচনিৰ হাৰত সুত পাই থাকে।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "প্ৰতি কৰ বৰ্ষৰ মুঠ জমা, বাদ পৰা বছৰৰ জমাসহ, প্ৰতিটো আঁচনিত $1 ৰ ভিতৰত থাকে।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: বাদ পৰা কৰ বৰ্ষ 0 ৰ পৰা $1 লৈকে গোটা সংখ্যাত দিয়ক।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "সুকন্যা: বাদ পৰা কৰ বৰ্ষ 0 ৰ পৰা $1 লৈকে গোটা সংখ্যাত দিয়ক।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "সুকন্যা: একাউণ্ট খোলাৰ পিছৰ সম্পূৰ্ণ বছৰ দিয়ক, 0 ৰ পৰা $1 লৈকে।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "সুকন্যা: একাউণ্ট খোলাৰ পিছৰ সম্পূৰ্ণ বছৰ দিয়ক। বাদ পৰা বছৰ একাউণ্ট খোলাৰ $1 বছৰৰ ভিতৰতহে ঠিক কৰিব পাৰি।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: এতিয়ালৈ জমা",
    "PPF: still due":
        "PPF: এতিয়াও জমা কৰিবলৈ বাকী",
    "Sukanya: paid in so far":
        "সুকন্যা: এতিয়ালৈ জমা",
    "Sukanya: still due":
        "সুকন্যা: এতিয়াও জমা কৰিবলৈ বাকী",
})
