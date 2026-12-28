"""Malayalam page ml/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " കുറച്ച് ദിവസം മുമ്പേ അടയ്ക്കുക: 31 മാർച്ചിന് ശേഷമുള്ള നിക്ഷേപം അടുത്ത നികുതി വർഷത്തിലേക്കാണ് കണക്കാക്കുക."

PAGE = dict(
    name="PPF, സുകന്യ അക്കൗണ്ടുകൾ സജീവമായി നിലനിർത്തുക",
    title=f"PPF, സുകന്യ സമൃദ്ധി: 31 മാർച്ചിന് മുമ്പുള്ള കുറഞ്ഞ നിക്ഷേപം, മലയാളത്തിൽ | {C.SITE_NAME}",
    desc="PPF അല്ലെങ്കിൽ സുകന്യ സമൃദ്ധി അക്കൗണ്ട് നിർജ്ജീവമാകാതിരിക്കാൻ 31 മാർച്ചിനകം കുറഞ്ഞത് എത്ര നിക്ഷേപിക്കണം, നിലച്ച അക്കൗണ്ട് വീണ്ടും സജീവമാക്കാൻ എത്ര ചെലവാകും.",
    blurb="31 മാർച്ചിനകം PPF-ലും സുകന്യയിലും കുറഞ്ഞ നിക്ഷേപം, നിലച്ച അക്കൗണ്ട് വീണ്ടും സജീവമാക്കാനുള്ള ചെലവ്.",
    h1="31 മാർച്ചിന് മുമ്പ് നിങ്ങളുടെ PPF, സുകന്യ സമൃദ്ധി അക്കൗണ്ടുകൾ സജീവമായി നിലനിർത്തുക",
    lede=f"PPF അക്കൗണ്ടിൽ ഓരോ നികുതി വർഷവും കുറഞ്ഞത് {_inr(_KP['min'])}, സുകന്യ സമൃദ്ധി അക്കൗണ്ടിൽ കുറഞ്ഞത് {_inr(_KS['min'])} നിക്ഷേപിക്കണം, " "ഇല്ലെങ്കിൽ അക്കൗണ്ട് നിലയ്ക്കും. നിങ്ങളുടെ അക്കൗണ്ടുകൾ തിരഞ്ഞെടുത്ത് മുടങ്ങിയ വർഷങ്ങൾ നൽകുക: ഈ വർഷത്തെ കുറഞ്ഞ നിക്ഷേപം, അക്കൗണ്ട് വീണ്ടും സജീവമാക്കാനുള്ള ചെലവ്, " "31 മാർച്ചിനുള്ള കലണ്ടർ ഓർമ്മപ്പെടുത്തൽ എന്നിവ കാണാം.",
    small="കുറഞ്ഞ തുകയിൽ കുറവ് നിക്ഷേപിച്ച മുഴുവൻ നികുതി വർഷങ്ങളും (ഏപ്രിൽ മുതൽ മാർച്ച് വരെ) കണക്കാക്കിയിരിക്കുന്നു. കണക്കുകൾ പദ്ധതികളുടെ പ്രസിദ്ധീകരിച്ച ചട്ടങ്ങളിൽ നിന്നാണ്; കൃത്യമായ തുക അപേക്ഷിക്കുമ്പോൾ നിങ്ങളുടെ പോസ്റ്റ് ഓഫീസോ ബാങ്കോ കണക്കാക്കും. 31 മാർച്ച് വരെയുള്ള ദിവസങ്ങൾ ഇന്ത്യയിലെ ഇന്നത്തെ തീയതിയിൽ നിന്നാണ് എണ്ണുന്നത്. " + SHORT,
    secs=[("ഈ പേജിലെ നിയമങ്ങൾ", [
        f"കുറഞ്ഞ നിക്ഷേപം, ഓരോ നികുതി വർഷവും: PPF {_inr(_KP['min'])}, സുകന്യ സമൃദ്ധി {_inr(_KS['min'])}. ഒരു നികുതി വർഷത്തിൽ പരമാവധി: PPF {_inr(_KP['max'])}, സുകന്യ {_inr(_KS['max'])}.",
        "കുറഞ്ഞ തുക മുടങ്ങിയാൽ PPF അക്കൗണ്ട് “നിർത്തലാക്കിയത്” (discontinued) ആകും: വീണ്ടും സജീവമാക്കുന്നതുവരെ വായ്പയോ ഭാഗിക പിൻവലിക്കലോ ഇല്ല. സുകന്യ അക്കൗണ്ട് “മുടക്കത്തിൽ” (under default) ആകും.",
        f"PPF കാലാവധി പൂർത്തിയാകുന്നതിന് മുമ്പ് വീണ്ടും സജീവമാക്കുക: മുടങ്ങിയ ഓരോ വർഷത്തിനും {_inr(_KP['min'])}, കൂടാതെ {_inr(_KP['fee'])} ഫീസ്.",
        f"സുകന്യ അക്കൗണ്ട് തുറന്ന് {_KS['payYears']} വർഷത്തിനുള്ളിൽ ക്രമപ്പെടുത്തുക (regularise): മുടങ്ങിയ ഓരോ വർഷത്തിനും {_inr(_KS['min'])}, ഓരോ മുടങ്ങിയ വർഷത്തിനും " f"{_inr(_KS['penalty'])} പിഴ.",
        f"അങ്ങനെ തന്നെ വിട്ടാലും നിക്ഷേപിച്ച തുകയ്ക്ക് പലിശ ലഭിച്ചുകൊണ്ടിരിക്കും. പക്ഷേ PPF കാലാവധി പൂർത്തിയായി അടയ്ക്കുന്നതുവരെ മറ്റൊരു PPF അക്കൗണ്ട് തുറക്കാനാവില്ല, സുകന്യ " f"{_KS['payYears']} വർഷത്തിന് ശേഷം ക്രമപ്പെടുത്താനുമാവില്ല."]),
          ("PPF-ന്റെ ₹50 ഫീസ് ഒരിക്കലോ, ഓരോ വർഷവുമോ?", [
        "നിർത്തലാക്കിയ അക്കൗണ്ട് കാലാവധിക്കുള്ളിൽ അമ്പത് രൂപ ഫീസും മുടങ്ങിയ ഓരോ വർഷത്തിനും അഞ്ഞൂറ് രൂപയുടെ കുറഞ്ഞ നിക്ഷേപ കുടിശ്ശികയും അടച്ച് വീണ്ടും സജീവമാക്കാമെന്ന് PPF പദ്ധതി, 2019 പറയുന്നു.",
        f"മുടങ്ങിയ ഓരോ വർഷത്തിനും {_inr(_KP['min'])} എന്നത് വ്യക്തമാണ്. {_inr(_KP['fee'])} ഫീസ് ഒരിക്കലാണോ ഓരോ വർഷവുമാണോ എന്ന് വാക്കുകളിൽ നിന്ന് വ്യക്തമല്ല, അതിനാൽ ഈ പേജ് മുടങ്ങിയ നിക്ഷേപങ്ങൾ കാണിക്കുന്നു " "പക്ഷേ PPF-ന്റെ ആകെത്തുക കാണിക്കുന്നില്ല: ഫീസ് നിങ്ങളുടെ പോസ്റ്റ് ഓഫീസിനോടോ ബാങ്കിനോടോ ചോദിക്കുക.",
        "സുകന്യ സമൃദ്ധിയുടെ വാചകം വ്യക്തമാണ്: മുടങ്ങിയ ഓരോ വർഷത്തിനും അമ്പത് രൂപ പിഴ, അതിനാൽ അതിന്റെ ആകെത്തുക കാണിക്കുന്നു.",
        "അക്കൗണ്ടുള്ള അതേ പോസ്റ്റ് ഓഫീസിലോ ബാങ്കിലോ, രേഖാമൂലമുള്ള അപേക്ഷയോടെ പണം അടയ്ക്കുക. അടയ്ക്കുന്നതിന് മുമ്പ് അവരോട് തുക ഉറപ്പാക്കുക."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "വീണ്ടും സജീവമാക്കാൻ ഒന്നുമില്ല. "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "എനിക്ക് PPF അക്കൗണ്ടുണ്ട്",
    "PPF: tax years with no deposit": "PPF: നിക്ഷേപമില്ലാത്ത നികുതി വർഷങ്ങൾ",
    "Sukanya Samriddhi": "സുകന്യ സമൃദ്ധി",
    "I have a Sukanya Samriddhi account": "എനിക്ക് സുകന്യ സമൃദ്ധി അക്കൗണ്ടുണ്ട്",
    "Sukanya: tax years with no deposit": "സുകന്യ: നിക്ഷേപമില്ലാത്ത നികുതി വർഷങ്ങൾ",
    "Full years since the account was opened": "അക്കൗണ്ട് തുറന്നിട്ട് പൂർത്തിയായ വർഷങ്ങൾ",
    "From the passbook. Needed if you missed a year": "പാസ്ബുക്കിൽ നിന്ന്. ഒരു വർഷം മുടങ്ങിയിട്ടുണ്ടെങ്കിൽ ആവശ്യമാണ്",
    "What to pay by 31 March": "31 മാർച്ചിനകം അടയ്ക്കേണ്ടത്",
    "PPF calculator": "PPF കാൽക്കുലേറ്റർ", "Sukanya Samriddhi calculator": "സുകന്യ സമൃദ്ധി കാൽക്കുലേറ്റർ",
    "Track when each account matures": "ഓരോ അക്കൗണ്ടും എപ്പോൾ കാലാവധി പൂർത്തിയാകുമെന്ന് ട്രാക്ക് ചെയ്യുക",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "തുടങ്ങാൻ PPF അല്ലെങ്കിൽ സുകന്യ സമൃദ്ധി തിരഞ്ഞെടുക്കുക.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "സുകന്യ: മുടങ്ങിയ വർഷങ്ങൾ അക്കൗണ്ട് തുറന്നിട്ട് പൂർത്തിയായ വർഷങ്ങളേക്കാൾ കൂടുതലാകാനാവില്ല.",
    "PPF: revival fee": "PPF: പുനരുജ്ജീവന ഫീസ്", "PPF: total to revive": "PPF: വീണ്ടും സജീവമാക്കാനുള്ള ആകെ തുക",
    "Ask your post office or bank": "നിങ്ങളുടെ പോസ്റ്റ് ഓഫീസിനോടോ ബാങ്കിനോടോ ചോദിക്കുക",
    "Sukanya: to regularise": "സുകന്യ: ക്രമപ്പെടുത്താൻ",
    "Sukanya: deposits": "സുകന്യ: നിക്ഷേപങ്ങൾ", "Sukanya: missed years": "സുകന്യ: മുടങ്ങിയ വർഷങ്ങൾ",
    "Can’t be regularised now": "ഇനി ക്രമപ്പെടുത്താനാവില്ല",
    "PPF missed deposits": "PPF മുടങ്ങിയ നിക്ഷേപങ്ങൾ", "Sukanya missed deposits": "സുകന്യ മുടങ്ങിയ നിക്ഷേപങ്ങൾ", "Sukanya penalty": "സുകന്യ പിഴ",
    "To regularise": "ക്രമപ്പെടുത്താൻ", "Missed deposits + penalty": "മുടങ്ങിയ നിക്ഷേപങ്ങൾ + പിഴ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "അപേക്ഷിക്കുമ്പോൾ നിങ്ങളുടെ പോസ്റ്റ് ഓഫീസോ ബാങ്കോ കൃത്യമായ തുക കണക്കാക്കും; അടയ്ക്കുന്നതിന് മുമ്പ് അവരോട് ചോദിക്കുക.",
    "Add a 31 March reminder to my calendar": "31 മാർച്ച് ഓർമ്മപ്പെടുത്തൽ എന്റെ കലണ്ടറിൽ ചേർക്കുക",
    "Nothing to revive.": "വീണ്ടും സജീവമാക്കാൻ ഒന്നുമില്ല.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "$1-ൽ കുറവ് നിക്ഷേപിച്ച കഴിഞ്ഞ വർഷങ്ങൾ (ഏപ്രിൽ മുതൽ മാർച്ച് വരെ). ഇല്ലെങ്കിൽ 0. ഈ വർഷം കണക്കാക്കരുത്"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "$1-ൽ കുറവ് നിക്ഷേപിച്ച കഴിഞ്ഞ വർഷങ്ങൾ. ഇല്ലെങ്കിൽ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1-നകം: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1-നകം: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1-നകം: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1-നകം: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: കുറഞ്ഞത് $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ഈ വർഷത്തേക്ക് $1$2$3, കൂടാതെ മുടങ്ങിയ നിക്ഷേപങ്ങളുടെ $4-ഉം വീണ്ടും സജീവമാക്കാനുള്ള ഫീസും"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "സുകന്യ: കുറഞ്ഞത് $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "സുകന്യ: $1$2$3, ഇത് മുടങ്ങിയ $4 ക്രമപ്പെടുത്തും"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "സുകന്യ: മുടങ്ങിയ $1 $2ക്രമപ്പെടുത്താനാവില്ല$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "സുകന്യ: $1അടയ്ക്കാൻ ഒന്നുമില്ല$2, നിക്ഷേപ കാലം അവസാനിച്ചു"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ഈ തീയതിക്ക് ഇനി $2 ദിവസം." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ഈ തീയതി നാളെയാണ്." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ഈ തീയതി ഇന്നാണ്." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1-ലേക്കുള്ള കുറഞ്ഞ തുക"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "സുകന്യ: $1-ലേക്കുള്ള കുറഞ്ഞ തുക"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: മുടങ്ങിയ നിക്ഷേപങ്ങൾ, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "സുകന്യ: മുടങ്ങിയ നിക്ഷേപങ്ങൾ, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "സുകന്യ: പിഴ, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "സുകന്യ: $1-നകം ആകെ"),
    (r"^Total by " + D + r"$", "$1-നകം ആകെ"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "ക്രമപ്പെടുത്താൻ + $2-ലേക്ക് $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, ഒരിക്കലോ മുടങ്ങിയ ഓരോ വർഷത്തിനുമോ: നിങ്ങളുടെ പോസ്റ്റ് ഓഫീസിനോടോ ബാങ്കിനോടോ ചോദിക്കുക"),
    (r"^None: deposits stop (\d+) years after opening$", "ഇല്ല: അക്കൗണ്ട് തുറന്ന് $1 വർഷത്തിന് ശേഷം നിക്ഷേപം നിലയ്ക്കും"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: “നിർത്തലാക്കിയ ഓരോ വർഷത്തിനും അഞ്ഞൂറ് രൂപയുടെ കുറഞ്ഞ നിക്ഷേപ കുടിശ്ശികയോടൊപ്പം അമ്പത് രൂപ ഫീസ്” അടച്ച് വീണ്ടും സജീവമാക്കാമെന്ന് പദ്ധതി പറയുന്നു. $1 ഒരിക്കലാണോ ഓരോ വർഷവുമാണോ എന്ന് വ്യക്തമായി പറയുന്നില്ല, അതിനാൽ PPF-ന്റെ ആകെത്തുക ഇവിടെ കാണിക്കുന്നില്ല. നിങ്ങളുടെ പോസ്റ്റ് ഓഫീസിനോടോ ബാങ്കിനോടോ ചോദിക്കുക, അക്കൗണ്ടിന്റെ കാലാവധി പൂർത്തിയാകുന്നതിന് മുമ്പ് വീണ്ടും സജീവമാക്കുക."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "അക്കൗണ്ട് തുറന്ന് $1 വർഷത്തേക്കാണ് സുകന്യ നിക്ഷേപം സ്വീകരിക്കുന്നത്; മുടങ്ങിയ വർഷം ആ $2 വർഷത്തിനുള്ളിൽ മാത്രമേ ക്രമപ്പെടുത്താനാകൂ."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "മുടക്കത്തിലുള്ള സുകന്യ അക്കൗണ്ട് തുറന്ന് $1 വർഷത്തിനുള്ളിൽ ക്രമപ്പെടുത്തിയില്ലെങ്കിൽ പിന്നീട് ക്രമപ്പെടുത്താനാവില്ല. മുടക്കത്തിന് മുമ്പുള്ള നിക്ഷേപങ്ങൾ ഉൾപ്പെടെ മുഴുവൻ ബാലൻസിനും അക്കൗണ്ട് അടയ്ക്കുന്നതുവരെ പദ്ധതി നിരക്കിൽ പലിശ ലഭിക്കും."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "മുടങ്ങിയ വർഷങ്ങളുടെ നിക്ഷേപങ്ങൾ ഉൾപ്പെടെ ഓരോ നികുതി വർഷത്തെയും ആകെത്തുക ഓരോ പദ്ധതിക്കും $1-നുള്ളിൽ നിൽക്കും."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: മുടങ്ങിയ നികുതി വർഷങ്ങൾ 0 മുതൽ $1 വരെയുള്ള പൂർണ്ണസംഖ്യയായി നൽകുക."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "സുകന്യ: മുടങ്ങിയ നികുതി വർഷങ്ങൾ 0 മുതൽ $1 വരെയുള്ള പൂർണ്ണസംഖ്യയായി നൽകുക."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "സുകന്യ: അക്കൗണ്ട് തുറന്നിട്ട് പൂർത്തിയായ വർഷങ്ങൾ 0 മുതൽ $1 വരെ നൽകുക."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "സുകന്യ: അക്കൗണ്ട് തുറന്നിട്ട് പൂർത്തിയായ വർഷങ്ങൾ നൽകുക. മുടങ്ങിയ വർഷം അക്കൗണ്ട് തുറന്ന് $1 വർഷത്തിനുള്ളിൽ മാത്രമേ ശരിയാക്കാനാകൂ."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: ഇതുവരെ നിക്ഷേപിച്ചത്",
    "PPF: still due":
        "PPF: ഇനി നിക്ഷേപിക്കാനുള്ളത്",
    "Sukanya: paid in so far":
        "സുകന്യ: ഇതുവരെ നിക്ഷേപിച്ചത്",
    "Sukanya: still due":
        "സുകന്യ: ഇനി നിക്ഷേപിക്കാനുള്ളത്",
})
