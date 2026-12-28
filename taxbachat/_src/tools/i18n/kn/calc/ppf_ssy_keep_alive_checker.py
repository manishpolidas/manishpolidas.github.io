"""Kannada page hi/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.kn.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " ಕೆಲವು ದಿನ ಮುಂಚೆಯೇ ಕಟ್ಟಿ: 31 ಮಾರ್ಚ್ ನಂತರ ಮಾಡಿದ ಜಮೆ ಮುಂದಿನ ತೆರಿಗೆ ವರ್ಷಕ್ಕೆ ಎಣಿಕೆಯಾಗುತ್ತದೆ."

PAGE = dict(
    name="PPF ಮತ್ತು ಸುಕನ್ಯಾ ಖಾತೆಯನ್ನು ಚಾಲ್ತಿಯಲ್ಲಿಡಿ",
    title=f"PPF ಮತ್ತು ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ: 31 ಮಾರ್ಚ್‌ಗೆ ಮೊದಲು ಕನಿಷ್ಠ ಜಮೆ, ಕನ್ನಡದಲ್ಲಿ | {C.SITE_NAME}",
    desc="PPF ಅಥವಾ ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಖಾತೆ ನಿಲ್ಲದಂತೆ 31 ಮಾರ್ಚ್ ಒಳಗೆ ಕನಿಷ್ಠ ಎಷ್ಟು ಜಮೆ ಮಾಡಬೇಕು, ಮತ್ತು ನಿಂತ ಖಾತೆಯನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಲು ಎಷ್ಟು ಖರ್ಚಾಗುತ್ತದೆ.",
    blurb="31 ಮಾರ್ಚ್ ಒಳಗೆ PPF ಮತ್ತು ಸುಕನ್ಯಾದಲ್ಲಿ ಕನಿಷ್ಠ ಜಮೆ, ಮತ್ತು ನಿಂತ ಖಾತೆಯನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರುವ ಖರ್ಚು.",
    h1="31 ಮಾರ್ಚ್‌ಗೆ ಮೊದಲು ನಿಮ್ಮ PPF ಮತ್ತು ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಖಾತೆಯನ್ನು ಚಾಲ್ತಿಯಲ್ಲಿಡಿ",
    lede=f"PPF ಖಾತೆಯಲ್ಲಿ ಪ್ರತಿ ತೆರಿಗೆ ವರ್ಷ ಕನಿಷ್ಠ {_inr(_KP['min'])} ಮತ್ತು ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಖಾತೆಯಲ್ಲಿ ಕನಿಷ್ಠ {_inr(_KS['min'])} ಜಮೆ ಆಗಬೇಕು, ಇಲ್ಲದಿದ್ದರೆ ಖಾತೆ ನಿಲ್ಲುತ್ತದೆ. ನಿಮ್ಮ ಖಾತೆಗಳನ್ನು ಆರಿಸಿ ತಪ್ಪಿದ ವರ್ಷಗಳನ್ನು ನಮೂದಿಸಿ: ಈ ವರ್ಷದ ಕನಿಷ್ಠ ಜಮೆ, ಖಾತೆಯನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರುವ ಖರ್ಚು, ಮತ್ತು 31 ಮಾರ್ಚ್‌ನ ಕ್ಯಾಲೆಂಡರ್ ಜ್ಞಾಪನೆ ಕಾಣುತ್ತದೆ.",
    small="ಕನಿಷ್ಠಕ್ಕಿಂತ ಕಡಿಮೆ ಜಮೆ ಆದ ಪೂರ್ತಿ ತೆರಿಗೆ ವರ್ಷಗಳನ್ನು (ಏಪ್ರಿಲ್‌ನಿಂದ ಮಾರ್ಚ್) ಎಣಿಸಲಾಗಿದೆ. ಅಂಕಿಗಳು ಯೋಜನೆಗಳ ಪ್ರಕಟಿತ ನಿಯಮಗಳಿಂದ; ಸರಿಯಾದ ಮೊತ್ತವನ್ನು ನೀವು ಅರ್ಜಿ ಹಾಕುವಾಗ ನಿಮ್ಮ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್ ಲೆಕ್ಕ ಹಾಕುತ್ತದೆ. 31 ಮಾರ್ಚ್‌ವರೆಗಿನ ದಿನಗಳನ್ನು ಭಾರತದ ಇಂದಿನ ದಿನಾಂಕದಿಂದ ಎಣಿಸಲಾಗುತ್ತದೆ. " + SHORT,
    secs=[("ಈ ಪುಟದ ನಿಯಮಗಳು", [
        f"ಕನಿಷ್ಠ ಜಮೆ, ಪ್ರತಿ ತೆರಿಗೆ ವರ್ಷ: PPF {_inr(_KP['min'])}, ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ {_inr(_KS['min'])}. ಒಂದು ತೆರಿಗೆ ವರ್ಷದಲ್ಲಿ ಗರಿಷ್ಠ: PPF {_inr(_KP['max'])}, ಸುಕನ್ಯಾ {_inr(_KS['max'])}.",
        "ಕನಿಷ್ಠ ಜಮೆ ತಪ್ಪಿದರೆ PPF ಖಾತೆ “ನಿಂತ” (discontinued) ಖಾತೆ ಆಗುತ್ತದೆ: ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ಬರುವವರೆಗೆ ಸಾಲವೂ ಇಲ್ಲ, ಭಾಗಶಃ ಹಿಂಪಡೆಯುವಿಕೆಯೂ ಇಲ್ಲ. ಸುಕನ್ಯಾ ಖಾತೆ “ಡೀಫಾಲ್ಟ್” (under default) ಸ್ಥಿತಿಗೆ ಹೋಗುತ್ತದೆ.",
        f"ಮುಕ್ತಾಯಕ್ಕೆ ಮೊದಲು PPF ಅನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತನ್ನಿ: ಪ್ರತಿ ತಪ್ಪಿದ ವರ್ಷಕ್ಕೆ {_inr(_KP['min'])}, ಮತ್ತು {_inr(_KP['fee'])} ಶುಲ್ಕ.",
        f"ಸುಕನ್ಯಾವನ್ನು ಖಾತೆ ತೆರೆದ {_KS['payYears']} ವರ್ಷಗಳ ಒಳಗೆ ಕ್ರಮಬದ್ಧಗೊಳಿಸಿ (regularise): ಪ್ರತಿ ತಪ್ಪಿದ ವರ್ಷಕ್ಕೆ {_inr(_KS['min'])} ಮತ್ತು ಪ್ರತಿ ತಪ್ಪಿದ ವರ್ಷಕ್ಕೆ {_inr(_KS['penalty'])} ದಂಡ.",
        f"ಹಾಗೆಯೇ ಬಿಟ್ಟರೂ ಜಮೆ ಮೊತ್ತಕ್ಕೆ ಬಡ್ಡಿ ಸಿಗುತ್ತಲೇ ಇರುತ್ತದೆ. ಆದರೆ PPF ಮುಕ್ತಾಯವಾಗಿ ಮುಚ್ಚುವವರೆಗೆ ನೀವು ಬೇರೆ PPF ಖಾತೆ ತೆರೆಯಲಾಗದು, ಮತ್ತು ಸುಕನ್ಯಾವನ್ನು {_KS['payYears']} ವರ್ಷಗಳ ನಂತರ ಕ್ರಮಬದ್ಧಗೊಳಿಸಲಾಗದು."]),
          ("PPFನ ₹50 ಶುಲ್ಕ ಒಮ್ಮೆಯೇ ಅಥವಾ ಪ್ರತಿ ವರ್ಷವೇ?", [
        "ನಿಂತ ಖಾತೆಯನ್ನು ಮುಕ್ತಾಯ ಅವಧಿಯೊಳಗೆ ಐವತ್ತು ರೂಪಾಯಿ ಶುಲ್ಕ ಮತ್ತು ಪ್ರತಿ ಡೀಫಾಲ್ಟ್ ವರ್ಷದ ಐನೂರು ರೂಪಾಯಿ ಕನಿಷ್ಠ ಜಮೆಯ ಬಾಕಿಯೊಂದಿಗೆ ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಬಹುದು ಎಂದು PPF ಯೋಜನೆ, 2019 ಹೇಳುತ್ತದೆ.",
        f"ಪ್ರತಿ ತಪ್ಪಿದ ವರ್ಷದ {_inr(_KP['min'])} ಸ್ಪಷ್ಟ. {_inr(_KP['fee'])} ಶುಲ್ಕ ಒಮ್ಮೆಯೇ ಅಥವಾ ಪ್ರತಿ ವರ್ಷವೇ ಎಂಬುದು ಪದಗಳಿಂದ ಸ್ಪಷ್ಟವಿಲ್ಲ, ಆದ್ದರಿಂದ ಈ ಪುಟ ತಪ್ಪಿದ ಜಮೆಗಳನ್ನು ತೋರಿಸುತ್ತದೆ ಆದರೆ PPFನ ಒಟ್ಟು ಮೊತ್ತವನ್ನಲ್ಲ: ಶುಲ್ಕವನ್ನು ನಿಮ್ಮ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಕೇಳಿ.",
        "ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿಯ ಪಠ್ಯ ಸ್ಪಷ್ಟ: ಪ್ರತಿ ಡೀಫಾಲ್ಟ್ ವರ್ಷಕ್ಕೆ ಐವತ್ತು ರೂಪಾಯಿ ದಂಡ, ಆದ್ದರಿಂದ ಅದರ ಒಟ್ಟು ಮೊತ್ತ ತೋರಿಸಲಾಗುತ್ತದೆ.",
        "ಖಾತೆ ಇರುವ ಅದೇ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ, ಲಿಖಿತ ಅರ್ಜಿಯೊಂದಿಗೆ ಹಣ ಕಟ್ಟಿ. ಕಟ್ಟುವ ಮೊದಲು ಅವರೊಂದಿಗೆ ಮೊತ್ತ ಖಚಿತಪಡಿಸಿಕೊಳ್ಳಿ."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಲು ಏನೂ ಇಲ್ಲ. "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "ನನಗೆ PPF ಖಾತೆ ಇದೆ",
    "PPF: tax years with no deposit": "PPF: ಜಮೆ ಇಲ್ಲದ ತೆರಿಗೆ ವರ್ಷಗಳು",
    "Sukanya Samriddhi": "ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ",
    "I have a Sukanya Samriddhi account": "ನನಗೆ ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಖಾತೆ ಇದೆ",
    "Sukanya: tax years with no deposit": "ಸುಕನ್ಯಾ: ಜಮೆ ಇಲ್ಲದ ತೆರಿಗೆ ವರ್ಷಗಳು",
    "Full years since the account was opened": "ಖಾತೆ ತೆರೆದಾಗಿನಿಂದ ಪೂರ್ತಿ ವರ್ಷಗಳು",
    "From the passbook. Needed if you missed a year": "ಪಾಸ್‌ಬುಕ್‌ನಿಂದ. ನೀವು ಒಂದು ವರ್ಷ ತಪ್ಪಿಸಿದ್ದರೆ ಬೇಕು",
    "What to pay by 31 March": "31 ಮಾರ್ಚ್ ಒಳಗೆ ಏನು ಕಟ್ಟಬೇಕು",
    "PPF calculator": "PPF ಕ್ಯಾಲ್ಕುಲೇಟರ್", "Sukanya Samriddhi calculator": "ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಕ್ಯಾಲ್ಕುಲೇಟರ್",
    "Track when each account matures": "ಪ್ರತಿ ಖಾತೆ ಯಾವಾಗ ಮುಕ್ತಾಯವಾಗುತ್ತದೆ ಎಂದು ಗಮನಿಸಿ",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "ಶುರು ಮಾಡಲು PPF ಅಥವಾ ಸುಕನ್ಯಾ ಸಮೃದ್ಧಿ ಆರಿಸಿ.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "ಸುಕನ್ಯಾ: ತಪ್ಪಿದ ವರ್ಷಗಳು ಖಾತೆ ತೆರೆದಾಗಿನಿಂದಿನ ಪೂರ್ತಿ ವರ್ಷಗಳಿಗಿಂತ ಹೆಚ್ಚಿರಲು ಸಾಧ್ಯವಿಲ್ಲ.",
    "PPF: revival fee": "PPF: ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರುವ ಶುಲ್ಕ", "PPF: total to revive": "PPF: ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಲು ಒಟ್ಟು",
    "Ask your post office or bank": "ನಿಮ್ಮ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಕೇಳಿ",
    "Sukanya: to regularise": "ಸುಕನ್ಯಾ: ಕ್ರಮಬದ್ಧಗೊಳಿಸಲು",
    "Sukanya: deposits": "ಸುಕನ್ಯಾ: ಜಮೆಗಳು", "Sukanya: missed years": "ಸುಕನ್ಯಾ: ತಪ್ಪಿದ ವರ್ಷಗಳು",
    "Can’t be regularised now": "ಈಗ ಕ್ರಮಬದ್ಧಗೊಳಿಸಲಾಗದು",
    "PPF missed deposits": "PPF ತಪ್ಪಿದ ಜಮೆಗಳು", "Sukanya missed deposits": "ಸುಕನ್ಯಾ ತಪ್ಪಿದ ಜಮೆಗಳು", "Sukanya penalty": "ಸುಕನ್ಯಾ ದಂಡ",
    "To regularise": "ಕ್ರಮಬದ್ಧಗೊಳಿಸಲು", "Missed deposits + penalty": "ತಪ್ಪಿದ ಜಮೆಗಳು + ದಂಡ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "ನೀವು ಅರ್ಜಿ ಹಾಕುವಾಗ ನಿಮ್ಮ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್ ಸರಿಯಾದ ಮೊತ್ತವನ್ನು ಲೆಕ್ಕ ಹಾಕುತ್ತದೆ; ಕಟ್ಟುವ ಮೊದಲು ಅವರನ್ನು ಕೇಳಿ.",
    "Add a 31 March reminder to my calendar": "ನನ್ನ ಕ್ಯಾಲೆಂಡರ್‌ಗೆ 31 ಮಾರ್ಚ್ ಜ್ಞಾಪನೆ ಸೇರಿಸಿ",
    "Nothing to revive.": "ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಲು ಏನೂ ಇಲ್ಲ.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "$1ಕ್ಕಿಂತ ಕಡಿಮೆ ಜಮೆ ಆದ ಹಿಂದಿನ ವರ್ಷಗಳು (ಏಪ್ರಿಲ್‌ನಿಂದ ಮಾರ್ಚ್). ಇಲ್ಲದಿದ್ದರೆ 0. ಈ ವರ್ಷವನ್ನು ಎಣಿಸಬೇಡಿ"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "$1ಕ್ಕಿಂತ ಕಡಿಮೆ ಜಮೆ ಆದ ಹಿಂದಿನ ವರ್ಷಗಳು. ಇಲ್ಲದಿದ್ದರೆ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 ಒಳಗೆ: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 ಒಳಗೆ: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 ಒಳಗೆ: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 ಒಳಗೆ: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: ಕನಿಷ್ಠ $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ಈ ವರ್ಷಕ್ಕೆ $1$2$3, ಜೊತೆಗೆ ಖಾತೆಯನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಲು $4 ತಪ್ಪಿದ ಜಮೆಗಳು ಮತ್ತು ಶುಲ್ಕ"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "ಸುಕನ್ಯಾ: ಕನಿಷ್ಠ $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "ಸುಕನ್ಯಾ: $1$2$3, ಇದರಿಂದ ತಪ್ಪಿದ $4 ಕ್ರಮಬದ್ಧವಾಗುತ್ತದೆ"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "ಸುಕನ್ಯಾ: ತಪ್ಪಿದ $1 $2ಈಗ ಕ್ರಮಬದ್ಧಗೊಳಿಸಲಾಗದು$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "ಸುಕನ್ಯಾ: $1ಕಟ್ಟಬೇಕಾದ್ದು ಏನೂ ಇಲ್ಲ$2, ಜಮೆಯ ಅವಧಿ ಮುಗಿದಿದೆ"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ಆ ದಿನಕ್ಕೆ ಇನ್ನೂ $2 ದಿನ ಇದೆ." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ಆ ದಿನ ನಾಳೆ." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ಆ ದಿನ ಇಂದು." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1ರ ಕನಿಷ್ಠ ಜಮೆ"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "ಸುಕನ್ಯಾ: $1ರ ಕನಿಷ್ಠ ಜಮೆ"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: ತಪ್ಪಿದ ಜಮೆಗಳು, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "ಸುಕನ್ಯಾ: ತಪ್ಪಿದ ಜಮೆಗಳು, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "ಸುಕನ್ಯಾ: ದಂಡ, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "ಸುಕನ್ಯಾ: $1 ಒಳಗೆ ಒಟ್ಟು"),
    (r"^Total by " + D + r"$", "$1 ಒಳಗೆ ಒಟ್ಟು"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "ಕ್ರಮಬದ್ಧಗೊಳಿಸುವ ಮೊತ್ತ + $2ಕ್ಕೆ $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, ಒಮ್ಮೆ ಅಥವಾ ಪ್ರತಿ ತಪ್ಪಿದ ವರ್ಷಕ್ಕೆ: ನಿಮ್ಮ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಕೇಳಿ"),
    (r"^None: deposits stop (\d+) years after opening$", "ಏನೂ ಇಲ್ಲ: ಖಾತೆ ತೆರೆದ $1 ವರ್ಷಗಳ ನಂತರ ಜಮೆ ನಿಲ್ಲುತ್ತದೆ"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: ಖಾತೆಯನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತರಲು “ಐವತ್ತು ರೂಪಾಯಿ ಶುಲ್ಕ, ಮತ್ತು ಪ್ರತಿ ಡೀಫಾಲ್ಟ್ ವರ್ಷದ ಐನೂರು ರೂಪಾಯಿ ಕನಿಷ್ಠ ಜಮೆಯ ಬಾಕಿ” ಬೇಕು ಎಂದು ಯೋಜನೆ ಹೇಳುತ್ತದೆ. $1 ಒಮ್ಮೆಯೇ ಅಥವಾ ಪ್ರತಿ ವರ್ಷವೇ ಎಂದು ಸ್ಪಷ್ಟವಾಗಿ ಹೇಳಿಲ್ಲ, ಆದ್ದರಿಂದ ಇಲ್ಲಿ PPFನ ಒಟ್ಟು ತೋರಿಸಿಲ್ಲ. ನಿಮ್ಮ ಅಂಚೆ ಕಚೇರಿ ಅಥವಾ ಬ್ಯಾಂಕ್‌ನಲ್ಲಿ ಕೇಳಿ, ಮತ್ತು ಖಾತೆ ಮುಕ್ತಾಯವಾಗುವ ಮೊದಲು ಅದನ್ನು ಮತ್ತೆ ಚಾಲ್ತಿಗೆ ತನ್ನಿ."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "ಸುಕನ್ಯಾದಲ್ಲಿ ಖಾತೆ ತೆರೆದಾಗಿನಿಂದ $1 ವರ್ಷಗಳವರೆಗೆ ಜಮೆ ಸ್ವೀಕರಿಸಲಾಗುತ್ತದೆ; ತಪ್ಪಿದ ವರ್ಷವನ್ನು ಆ $2 ವರ್ಷಗಳೊಳಗೆ ಮಾತ್ರ ಕ್ರಮಬದ್ಧಗೊಳಿಸಬಹುದು."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ಡೀಫಾಲ್ಟ್ ಆದ ಸುಕನ್ಯಾ ಖಾತೆಯನ್ನು ತೆರೆದ $1 ವರ್ಷಗಳೊಳಗೆ ಕ್ರಮಬದ್ಧಗೊಳಿಸದಿದ್ದರೆ, ನಂತರ ಕ್ರಮಬದ್ಧಗೊಳಿಸಲಾಗದು. ಡೀಫಾಲ್ಟ್‌ಗೆ ಮೊದಲಿನ ಜಮೆಗಳು ಸೇರಿ ಪೂರ್ತಿ ಮೊತ್ತಕ್ಕೆ ಖಾತೆ ಮುಚ್ಚುವವರೆಗೆ ಯೋಜನೆಯ ದರದಲ್ಲಿ ಬಡ್ಡಿ ಸಿಗುತ್ತಲೇ ಇರುತ್ತದೆ."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "ಪ್ರತಿ ತೆರಿಗೆ ವರ್ಷದ ಒಟ್ಟು ಜಮೆ, ತಪ್ಪಿದ ವರ್ಷಗಳ ಜಮೆಗಳು ಸೇರಿ, ಪ್ರತಿ ಯೋಜನೆಯಲ್ಲಿ $1ರೊಳಗೆ ಇರುತ್ತದೆ."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: ತಪ್ಪಿದ ತೆರಿಗೆ ವರ್ಷಗಳನ್ನು 0ರಿಂದ $1ರವರೆಗಿನ ಪೂರ್ಣ ಸಂಖ್ಯೆಯಲ್ಲಿ ನಮೂದಿಸಿ."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "ಸುಕನ್ಯಾ: ತಪ್ಪಿದ ತೆರಿಗೆ ವರ್ಷಗಳನ್ನು 0ರಿಂದ $1ರವರೆಗಿನ ಪೂರ್ಣ ಸಂಖ್ಯೆಯಲ್ಲಿ ನಮೂದಿಸಿ."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "ಸುಕನ್ಯಾ: ಖಾತೆ ತೆರೆದಾಗಿನಿಂದ ಪೂರ್ತಿ ವರ್ಷಗಳನ್ನು 0ರಿಂದ $1ರವರೆಗೆ ನಮೂದಿಸಿ."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "ಸುಕನ್ಯಾ: ಖಾತೆ ತೆರೆದಾಗಿನಿಂದ ಪೂರ್ತಿ ವರ್ಷಗಳನ್ನು ನಮೂದಿಸಿ. ತಪ್ಪಿದ ವರ್ಷವನ್ನು ಖಾತೆ ತೆರೆದ $1 ವರ್ಷಗಳೊಳಗೆ ಮಾತ್ರ ಸರಿಪಡಿಸಬಹುದು."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: ಇಲ್ಲಿಯವರೆಗೆ ಜಮೆ",
    "PPF: still due":
        "PPF: ಇನ್ನೂ ಜಮೆ ಮಾಡಬೇಕಾದದ್ದು",
    "Sukanya: paid in so far":
        "ಸುಕನ್ಯಾ: ಇಲ್ಲಿಯವರೆಗೆ ಜಮೆ",
    "Sukanya: still due":
        "ಸುಕನ್ಯಾ: ಇನ್ನೂ ಜಮೆ ಮಾಡಬೇಕಾದದ್ದು",
})
