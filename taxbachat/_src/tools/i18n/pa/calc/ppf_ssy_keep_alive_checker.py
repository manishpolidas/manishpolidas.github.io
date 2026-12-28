"""Punjabi page pa/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.pa.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " ਕੁਝ ਦਿਨ ਪਹਿਲਾਂ ਭਰੋ: 31 ਮਾਰਚ ਤੋਂ ਬਾਅਦ ਕੀਤਾ ਜਮ੍ਹਾਂ ਅਗਲੇ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਗਿਣਿਆ ਜਾਂਦਾ ਹੈ।"

PAGE = dict(
    name="PPF ਅਤੇ ਸੁਕੰਨਿਆ ਖਾਤਾ ਚਾਲੂ ਰੱਖੋ",
    title=f"PPF ਅਤੇ ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ: 31 ਮਾਰਚ ਤੋਂ ਪਹਿਲਾਂ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ, ਪੰਜਾਬੀ ਵਿੱਚ | {C.SITE_NAME}",
    desc="PPF ਜਾਂ ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਖਾਤਾ ਬੰਦ ਨਾ ਹੋਵੇ, ਇਸ ਲਈ 31 ਮਾਰਚ ਤੱਕ ਘੱਟੋ-ਘੱਟ ਕਿੰਨਾ ਜਮ੍ਹਾਂ ਕਰਨਾ ਹੈ, ਅਤੇ ਰੁਕੇ ਹੋਏ ਖਾਤੇ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰਨ ਵਿੱਚ ਕਿੰਨਾ ਲੱਗੇਗਾ।",
    blurb="31 ਮਾਰਚ ਤੱਕ PPF ਅਤੇ ਸੁਕੰਨਿਆ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ, ਅਤੇ ਰੁਕੇ ਖਾਤੇ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰਨ ਦਾ ਖ਼ਰਚ।",
    h1="31 ਮਾਰਚ ਤੋਂ ਪਹਿਲਾਂ ਆਪਣਾ PPF ਅਤੇ ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਖਾਤਾ ਚਾਲੂ ਰੱਖੋ",
    lede=f"PPF ਖਾਤੇ ਵਿੱਚ ਹਰ ਟੈਕਸ ਸਾਲ ਘੱਟੋ-ਘੱਟ {_inr(_KP['min'])} ਅਤੇ ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਖਾਤੇ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ {_inr(_KS['min'])} ਜਮ੍ਹਾਂ ਹੋਣਾ ਚਾਹੀਦਾ ਹੈ, "
         "ਨਹੀਂ ਤਾਂ ਖਾਤਾ ਰੁਕ ਜਾਂਦਾ ਹੈ। ਆਪਣੇ ਖਾਤੇ ਚੁਣੋ ਅਤੇ ਛੁੱਟੇ ਹੋਏ ਸਾਲ ਭਰੋ: ਤੁਹਾਨੂੰ ਇਸ ਸਾਲ ਦਾ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ, ਖਾਤਾ ਮੁੜ ਚਾਲੂ ਕਰਨ ਦਾ ਖ਼ਰਚ, "
         "ਅਤੇ 31 ਮਾਰਚ ਦਾ ਕੈਲੰਡਰ ਰਿਮਾਈਂਡਰ ਦਿਸੇਗਾ।",
    small="ਪੂਰੇ ਟੈਕਸ ਸਾਲ (ਅਪ੍ਰੈਲ ਤੋਂ ਮਾਰਚ) ਗਿਣੇ ਗਏ ਹਨ ਜਿਨ੍ਹਾਂ ਵਿੱਚ ਘੱਟੋ-ਘੱਟ ਤੋਂ ਘੱਟ ਜਮ੍ਹਾਂ ਹੋਇਆ। ਅੰਕੜੇ ਸਕੀਮਾਂ ਦੇ ਛਪੇ ਨਿਯਮਾਂ ਤੋਂ ਹਨ; ਸਹੀ ਰਕਮ "
          "ਤੁਹਾਡਾ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਅਰਜ਼ੀ ਦੇਣ ਵੇਲੇ ਕੱਢਦਾ ਹੈ। 31 ਮਾਰਚ ਤੱਕ ਦੇ ਦਿਨ ਭਾਰਤ ਦੀ ਅੱਜ ਦੀ ਤਾਰੀਖ਼ ਤੋਂ ਗਿਣੇ ਜਾਂਦੇ ਹਨ। " + SHORT,
    secs=[("ਇਸ ਪੰਨੇ ਦੇ ਨਿਯਮ", [
        f"ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ, ਹਰ ਟੈਕਸ ਸਾਲ: PPF {_inr(_KP['min'])}, ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ {_inr(_KS['min'])}। ਇੱਕ ਟੈਕਸ ਸਾਲ ਵਿੱਚ ਵੱਧ ਤੋਂ ਵੱਧ: PPF {_inr(_KP['max'])}, ਸੁਕੰਨਿਆ {_inr(_KS['max'])}।",
        "ਘੱਟੋ-ਘੱਟ ਰਹਿ ਜਾਵੇ ਤਾਂ PPF ਖਾਤਾ “ਬੰਦ” (discontinued) ਹੋ ਜਾਂਦਾ ਹੈ: ਮੁੜ ਚਾਲੂ ਹੋਣ ਤੱਕ ਨਾ ਕਰਜ਼ਾ, ਨਾ ਅੰਸ਼ਕ ਕਢਵਾਈ। ਸੁਕੰਨਿਆ ਖਾਤਾ “ਡਿਫ਼ਾਲਟ ਵਿੱਚ” (under default) ਚਲਾ ਜਾਂਦਾ ਹੈ।",
        f"PPF ਨੂੰ ਮਿਆਦ ਪੂਰੀ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਮੁੜ ਚਾਲੂ ਕਰੋ: ਹਰ ਛੁੱਟੇ ਸਾਲ ਦੇ {_inr(_KP['min'])}, ਅਤੇ {_inr(_KP['fee'])} ਦੀ ਫ਼ੀਸ।",
        f"ਸੁਕੰਨਿਆ ਨੂੰ ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਦੇ {_KS['payYears']} ਸਾਲ ਦੇ ਅੰਦਰ ਨਿਯਮਿਤ (regularise) ਕਰੋ: ਹਰ ਛੁੱਟੇ ਸਾਲ ਦੇ {_inr(_KS['min'])} ਅਤੇ ਹਰ ਛੁੱਟੇ ਸਾਲ ਦਾ "
        f"{_inr(_KS['penalty'])} ਜੁਰਮਾਨਾ।",
        f"ਉਂਝ ਹੀ ਛੱਡ ਦਿਓ ਤਾਂ ਵੀ ਜਮ੍ਹਾਂ ਰਕਮ 'ਤੇ ਵਿਆਜ ਮਿਲਦਾ ਰਹਿੰਦਾ ਹੈ। ਪਰ PPF ਦੀ ਮਿਆਦ ਪੂਰੀ ਹੋ ਕੇ ਬੰਦ ਹੋਣ ਤੱਕ ਤੁਸੀਂ ਦੂਜਾ PPF ਖਾਤਾ ਨਹੀਂ ਖੋਲ੍ਹ ਸਕਦੇ, ਅਤੇ ਸੁਕੰਨਿਆ "
        f"{_KS['payYears']} ਸਾਲ ਬਾਅਦ ਨਿਯਮਿਤ ਨਹੀਂ ਹੋ ਸਕਦਾ।"]),
          ("PPF ਦੀ ₹50 ਫ਼ੀਸ ਇੱਕ ਵਾਰ ਜਾਂ ਹਰ ਸਾਲ?", [
        "PPF ਸਕੀਮ, 2019 ਕਹਿੰਦੀ ਹੈ ਕਿ ਬੰਦ ਖਾਤਾ ਮਿਆਦ ਦੌਰਾਨ ਪੰਜਾਹ ਰੁਪਏ ਦੀ ਫ਼ੀਸ ਅਤੇ ਹਰ ਡਿਫ਼ਾਲਟ ਵਾਲੇ ਸਾਲ ਦੇ ਪੰਜ ਸੌ ਰੁਪਏ ਦੇ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ ਦੇ ਬਕਾਏ ਨਾਲ ਮੁੜ ਚਾਲੂ ਹੋ ਸਕਦਾ ਹੈ।",
        f"ਹਰ ਛੁੱਟੇ ਸਾਲ ਦੇ {_inr(_KP['min'])} ਸਾਫ਼ ਹਨ। ਸ਼ਬਦਾਂ ਤੋਂ ਸਾਫ਼ ਨਹੀਂ ਕਿ {_inr(_KP['fee'])} ਦੀ ਫ਼ੀਸ ਇੱਕ ਵਾਰ ਹੈ ਜਾਂ ਹਰ ਸਾਲ, ਇਸ ਲਈ ਇਹ ਪੰਨਾ ਛੁੱਟੇ ਜਮ੍ਹਾਂ ਵਿਖਾਉਂਦਾ ਹੈ "
        "ਪਰ PPF ਦਾ ਕੁੱਲ ਨਹੀਂ: ਫ਼ੀਸ ਆਪਣੇ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਤੋਂ ਪੁੱਛੋ।",
        "ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਦਾ ਪਾਠ ਸਾਫ਼ ਹੈ: ਹਰ ਡਿਫ਼ਾਲਟ ਵਾਲੇ ਸਾਲ ਦਾ ਪੰਜਾਹ ਰੁਪਏ ਜੁਰਮਾਨਾ, ਇਸ ਲਈ ਉਸ ਦਾ ਕੁੱਲ ਵਿਖਾਇਆ ਜਾਂਦਾ ਹੈ।",
        "ਪੈਸੇ ਉਸੇ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਵਿੱਚ ਭਰੋ ਜਿੱਥੇ ਖਾਤਾ ਹੈ, ਲਿਖਤੀ ਅਰਜ਼ੀ ਨਾਲ। ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਤੋਂ ਰਕਮ ਪੱਕੀ ਕਰ ਲਓ।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "ਮੁੜ ਚਾਲੂ ਕਰਨ ਲਈ ਕੁਝ ਨਹੀਂ। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "ਮੇਰਾ PPF ਖਾਤਾ ਹੈ",
    "PPF: tax years with no deposit": "PPF: ਬਿਨਾਂ ਜਮ੍ਹਾਂ ਵਾਲੇ ਟੈਕਸ ਸਾਲ",
    "Sukanya Samriddhi": "ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ",
    "I have a Sukanya Samriddhi account": "ਮੇਰਾ ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਖਾਤਾ ਹੈ",
    "Sukanya: tax years with no deposit": "ਸੁਕੰਨਿਆ: ਬਿਨਾਂ ਜਮ੍ਹਾਂ ਵਾਲੇ ਟੈਕਸ ਸਾਲ",
    "Full years since the account was opened": "ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਾਅਦ ਪੂਰੇ ਸਾਲ",
    "From the passbook. Needed if you missed a year": "ਪਾਸਬੁੱਕ ਤੋਂ ਵੇਖੋ। ਕੋਈ ਸਾਲ ਛੁੱਟਿਆ ਹੋਵੇ ਤਾਂ ਜ਼ਰੂਰੀ",
    "What to pay by 31 March": "31 ਮਾਰਚ ਤੱਕ ਕੀ ਭਰਨਾ ਹੈ",
    "PPF calculator": "PPF ਕੈਲਕੁਲੇਟਰ", "Sukanya Samriddhi calculator": "ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਕੈਲਕੁਲੇਟਰ",
    "Track when each account matures": "ਵੇਖੋ ਕਿ ਹਰ ਖਾਤੇ ਦੀ ਮਿਆਦ ਕਦੋਂ ਪੂਰੀ ਹੁੰਦੀ ਹੈ",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "ਸ਼ੁਰੂ ਕਰਨ ਲਈ PPF ਜਾਂ ਸੁਕੰਨਿਆ ਸਮ੍ਰਿੱਧੀ ਚੁਣੋ।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "ਸੁਕੰਨਿਆ: ਛੁੱਟੇ ਸਾਲ ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਾਅਦ ਦੇ ਪੂਰੇ ਸਾਲਾਂ ਤੋਂ ਵੱਧ ਨਹੀਂ ਹੋ ਸਕਦੇ।",
    "PPF: revival fee": "PPF: ਮੁੜ ਚਾਲੂ ਕਰਨ ਦੀ ਫ਼ੀਸ", "PPF: total to revive": "PPF: ਮੁੜ ਚਾਲੂ ਕਰਨ ਦਾ ਕੁੱਲ",
    "Ask your post office or bank": "ਆਪਣੇ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਤੋਂ ਪੁੱਛੋ",
    "Sukanya: to regularise": "ਸੁਕੰਨਿਆ: ਨਿਯਮਿਤ (regularise) ਕਰਨ ਲਈ",
    "Sukanya: deposits": "ਸੁਕੰਨਿਆ: ਜਮ੍ਹਾਂ", "Sukanya: missed years": "ਸੁਕੰਨਿਆ: ਛੁੱਟੇ ਸਾਲ",
    "Can’t be regularised now": "ਹੁਣ ਨਿਯਮਿਤ ਨਹੀਂ ਹੋ ਸਕਦੇ",
    "PPF missed deposits": "PPF ਦੇ ਛੁੱਟੇ ਜਮ੍ਹਾਂ", "Sukanya missed deposits": "ਸੁਕੰਨਿਆ ਦੇ ਛੁੱਟੇ ਜਮ੍ਹਾਂ", "Sukanya penalty": "ਸੁਕੰਨਿਆ ਜੁਰਮਾਨਾ",
    "To regularise": "ਨਿਯਮਿਤ ਕਰਨ ਲਈ", "Missed deposits + penalty": "ਛੁੱਟੇ ਜਮ੍ਹਾਂ + ਜੁਰਮਾਨਾ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "ਸਹੀ ਰਕਮ ਤੁਹਾਡਾ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਅਰਜ਼ੀ ਵੇਲੇ ਕੱਢਦਾ ਹੈ; ਭਰਨ ਤੋਂ ਪਹਿਲਾਂ ਉਨ੍ਹਾਂ ਤੋਂ ਪੁੱਛ ਲਓ।",
    "Add a 31 March reminder to my calendar": "31 ਮਾਰਚ ਦਾ ਰਿਮਾਈਂਡਰ ਮੇਰੇ ਕੈਲੰਡਰ ਵਿੱਚ ਜੋੜੋ",
    "Nothing to revive.": "ਮੁੜ ਚਾਲੂ ਕਰਨ ਲਈ ਕੁਝ ਨਹੀਂ।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "ਪਿਛਲੇ ਸਾਲ (ਅਪ੍ਰੈਲ ਤੋਂ ਮਾਰਚ) ਜਿਨ੍ਹਾਂ ਵਿੱਚ $1 ਤੋਂ ਘੱਟ ਜਮ੍ਹਾਂ ਹੋਇਆ। ਕੋਈ ਨਹੀਂ ਤਾਂ 0। ਇਸ ਸਾਲ ਨੂੰ ਨਾ ਗਿਣੋ"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "ਪਿਛਲੇ ਸਾਲ ਜਿਨ੍ਹਾਂ ਵਿੱਚ $1 ਤੋਂ ਘੱਟ ਜਮ੍ਹਾਂ ਹੋਇਆ। ਕੋਈ ਨਹੀਂ ਤਾਂ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 ਤੱਕ: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 ਤੱਕ: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 ਤੱਕ: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 ਤੱਕ: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: ਘੱਟੋ-ਘੱਟ $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ਇਸ ਸਾਲ ਦੇ $1$2$3, ਅਤੇ ਖਾਤਾ ਮੁੜ ਚਾਲੂ ਕਰਨ ਲਈ $4 ਦੇ ਛੁੱਟੇ ਜਮ੍ਹਾਂ ਅਤੇ ਫ਼ੀਸ"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "ਸੁਕੰਨਿਆ: ਘੱਟੋ-ਘੱਟ $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "ਸੁਕੰਨਿਆ: $1$2$3, ਜਿਸ ਨਾਲ ਛੁੱਟੇ $4 ਨਿਯਮਿਤ ਹੋ ਜਾਂਦੇ ਹਨ"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "ਸੁਕੰਨਿਆ: ਛੁੱਟੇ $1 $2ਹੁਣ ਨਿਯਮਿਤ ਨਹੀਂ ਹੋ ਸਕਦੇ$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "ਸੁਕੰਨਿਆ: $1ਕੁਝ ਬਣਦਾ ਨਹੀਂ$2, ਜਮ੍ਹਾਂ ਦਾ ਸਮਾਂ ਖ਼ਤਮ ਹੋ ਚੁੱਕਾ ਹੈ"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ਇਹ ਤਾਰੀਖ਼ $2 ਦਿਨ ਦੂਰ ਹੈ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ਇਹ ਤਾਰੀਖ਼ ਕੱਲ੍ਹ ਹੈ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ਇਹ ਤਾਰੀਖ਼ ਅੱਜ ਹੈ।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 ਦਾ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "ਸੁਕੰਨਿਆ: $1 ਦਾ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: ਛੁੱਟੇ ਜਮ੍ਹਾਂ, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "ਸੁਕੰਨਿਆ: ਛੁੱਟੇ ਜਮ੍ਹਾਂ, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "ਸੁਕੰਨਿਆ: ਜੁਰਮਾਨਾ, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "ਸੁਕੰਨਿਆ: $1 ਤੱਕ ਕੁੱਲ"),
    (r"^Total by " + D + r"$", "$1 ਤੱਕ ਕੁੱਲ"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "ਨਿਯਮਿਤ ਕਰਨ ਦੀ ਰਕਮ + $2 ਲਈ $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, ਇੱਕ ਵਾਰ ਜਾਂ ਹਰ ਛੁੱਟੇ ਸਾਲ ਲਈ: ਆਪਣੇ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਤੋਂ ਪੁੱਛੋ"),
    (r"^None: deposits stop (\d+) years after opening$", "ਕੋਈ ਨਹੀਂ: ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਤੋਂ $1 ਸਾਲ ਬਾਅਦ ਜਮ੍ਹਾਂ ਬੰਦ ਹੋ ਜਾਂਦੇ ਹਨ"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: ਸਕੀਮ ਕਹਿੰਦੀ ਹੈ ਕਿ ਖਾਤਾ ਮੁੜ ਚਾਲੂ ਕਰਨ ਲਈ “ਪੰਜਾਹ ਰੁਪਏ ਦੀ ਫ਼ੀਸ, ਅਤੇ ਹਰ ਡਿਫ਼ਾਲਟ ਵਾਲੇ ਸਾਲ ਦੇ ਪੰਜ ਸੌ ਰੁਪਏ ਦੇ ਘੱਟੋ-ਘੱਟ ਜਮ੍ਹਾਂ ਦਾ ਬਕਾਇਆ” ਲੱਗਦਾ ਹੈ। "
     "ਇਸ ਵਿੱਚ ਸਾਫ਼ ਨਹੀਂ ਕਿਹਾ ਗਿਆ ਕਿ $1 ਇੱਕ ਵਾਰ ਹੈ ਜਾਂ ਹਰ ਸਾਲ, ਇਸ ਲਈ ਇੱਥੇ PPF ਦਾ ਕੁੱਲ ਨਹੀਂ ਵਿਖਾਇਆ ਗਿਆ। ਆਪਣੇ ਡਾਕਘਰ ਜਾਂ ਬੈਂਕ ਤੋਂ ਪੁੱਛੋ, ਅਤੇ ਖਾਤੇ ਦੀ ਮਿਆਦ ਪੂਰੀ ਹੋਣ ਤੋਂ ਪਹਿਲਾਂ ਉਸ ਨੂੰ ਮੁੜ ਚਾਲੂ ਕਰੋ।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "ਸੁਕੰਨਿਆ ਵਿੱਚ ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਤੋਂ $1 ਸਾਲ ਤੱਕ ਜਮ੍ਹਾਂ ਲਏ ਜਾਂਦੇ ਹਨ; ਛੁੱਟਿਆ ਸਾਲ ਇਨ੍ਹਾਂ ਹੀ $2 ਸਾਲਾਂ ਦੇ ਅੰਦਰ ਨਿਯਮਿਤ ਹੋ ਸਕਦਾ ਹੈ।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ਡਿਫ਼ਾਲਟ ਵਿੱਚ ਪਿਆ ਸੁਕੰਨਿਆ ਖਾਤਾ ਜੇ ਖੁੱਲ੍ਹਣ ਦੇ $1 ਸਾਲਾਂ ਦੇ ਅੰਦਰ ਨਿਯਮਿਤ ਨਾ ਹੋਵੇ, ਤਾਂ ਬਾਅਦ ਵਿੱਚ ਨਿਯਮਿਤ ਨਹੀਂ ਹੋ ਸਕਦਾ। ਪੂਰੀ ਜਮ੍ਹਾਂ ਰਕਮ 'ਤੇ, ਡਿਫ਼ਾਲਟ ਤੋਂ ਪਹਿਲਾਂ ਦੇ ਜਮ੍ਹਾਂ ਸਮੇਤ, ਖਾਤਾ ਬੰਦ ਹੋਣ ਤੱਕ ਸਕੀਮ ਦੀ ਦਰ ਨਾਲ ਵਿਆਜ ਮਿਲਦਾ ਰਹਿੰਦਾ ਹੈ।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "ਹਰ ਟੈਕਸ ਸਾਲ ਦਾ ਕੁੱਲ ਜਮ੍ਹਾਂ, ਛੁੱਟੇ ਸਾਲਾਂ ਦੇ ਜਮ੍ਹਾਂ ਸਮੇਤ, ਹਰ ਸਕੀਮ ਵਿੱਚ $1 ਦੇ ਅੰਦਰ ਰਹਿੰਦਾ ਹੈ।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: ਛੁੱਟੇ ਟੈਕਸ ਸਾਲ 0 ਤੋਂ $1 ਤੱਕ ਦੀ ਪੂਰੀ ਗਿਣਤੀ ਵਿੱਚ ਭਰੋ।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "ਸੁਕੰਨਿਆ: ਛੁੱਟੇ ਟੈਕਸ ਸਾਲ 0 ਤੋਂ $1 ਤੱਕ ਦੀ ਪੂਰੀ ਗਿਣਤੀ ਵਿੱਚ ਭਰੋ।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "ਸੁਕੰਨਿਆ: ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਾਅਦ ਦੇ ਪੂਰੇ ਸਾਲ ਭਰੋ, 0 ਤੋਂ $1 ਤੱਕ।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "ਸੁਕੰਨਿਆ: ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਤੋਂ ਬਾਅਦ ਦੇ ਪੂਰੇ ਸਾਲ ਭਰੋ। ਛੁੱਟਿਆ ਸਾਲ ਖਾਤਾ ਖੁੱਲ੍ਹਣ ਦੇ $1 ਸਾਲਾਂ ਦੇ ਅੰਦਰ ਹੀ ਠੀਕ ਹੋ ਸਕਦਾ ਹੈ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: ਹੁਣ ਤੱਕ ਜਮ੍ਹਾਂ",
    "PPF: still due":
        "PPF: ਹਾਲੇ ਜਮ੍ਹਾਂ ਕਰਨਾ ਬਾਕੀ",
    "Sukanya: paid in so far":
        "ਸੁਕੰਨਿਆ: ਹੁਣ ਤੱਕ ਜਮ੍ਹਾਂ",
    "Sukanya: still due":
        "ਸੁਕੰਨਿਆ: ਹਾਲੇ ਜਮ੍ਹਾਂ ਕਰਨਾ ਬਾਕੀ",
})
