"""Malayalam page ml/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="വാടക കുടിശ്ശികയ്ക്ക് നികുതി".format(P=_P, K=_K),
    title="വാടക കുടിശ്ശിക നികുതി കാൽക്കുലേറ്റർ (സെക്ഷൻ 23, പഴയ 25A), മലയാളത്തിൽ".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="പഴയ വാടക കുടിശ്ശികയോ കിട്ടാതിരുന്ന വാടകയോ കിട്ടിയോ? {P} കിഴിവിന് ശേഷം നികുതി വരുന്ന {K} ഭാഗവും ഇരു രീതികളിലെ അധിക നികുതിയും കാണുക.".format(P=_P, K=_K),
    blurb="പഴയ വാടക കുടിശ്ശികയോ കിട്ടാതിരുന്ന വാടകയോ കിട്ടിയോ? {P} കുറച്ച് നികുതി വരുന്ന ഭാഗവും ഓരോ രീതിയിലെ അധിക നികുതിയും കാണുക.".format(P=_P, K=_K),
    h1="വാടക കുടിശ്ശിക നികുതി കാൽക്കുലേറ്റർ".format(P=_P, K=_K),
    lede="പഴയ വാടക വൈകി കിട്ടുന്ന വീട്ടുടമകൾക്ക്: വാടക വർധനയ്ക്കോ തർക്കത്തിനോ ശേഷമുള്ള കുടിശ്ശിക, അല്ലെങ്കിൽ കിട്ടില്ലെന്ന് കരുതി ഒഴിവാക്കി പിന്നീട് പിരിഞ്ഞുകിട്ടിയ വാടക. തുകയും നിങ്ങളുടെ മറ്റ് വരുമാനവും നൽകി, എത്രയ്ക്ക് നികുതി വരുമെന്നും ഓരോ രീതിയിലും എത്ര അധിക നികുതി വരുമെന്നും കാണുക.".format(P=_P, K=_K),
    small="പണം കിട്ടിയ നികുതി വർഷത്തിൽ തന്നെ ഈ തുകയ്ക്ക് നികുതി, വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനമായി, നേരിട്ടുള്ള {P} കിഴിവിന് ശേഷം (സെക്ഷൻ 23). അധിക നികുതി എന്നാൽ ഈ തുകയോടെയും ഇല്ലാതെയും നിങ്ങളുടെ നികുതിയിലെ വ്യത്യാസം, റിബേറ്റ്, സർചാർജ്, സെസ് ഉൾപ്പെടെ.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("കണക്ക് എങ്ങനെ", [
            "വാടക കുടിശ്ശിക, അല്ലെങ്കിൽ പിന്നീട് പിരിഞ്ഞുകിട്ടിയ കിട്ടാതിരുന്ന വാടക, പണം കിട്ടിയ നികുതി വർഷത്തെ വരുമാനമാണ്, വാടക ഏത് വർഷത്തേതോ ആ വർഷത്തേതല്ല (ആദായനികുതി നിയമം, 2025, സെക്ഷൻ 23(1), പഴയ 25A).".format(P=_P, K=_K),
            "ബില്ലൊന്നും ഇല്ലാതെ {P} കുറയ്ക്കും (സെക്ഷൻ 23(3)); മറ്റൊന്നും കുറയില്ല, വായ്പാ പലിശയോ മുനിസിപ്പൽ നികുതിയോ ഇല്ല. ബാക്കി {K}-ന് നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി.".format(P=_P, K=_K),
            "വസ്തു ഇപ്പോൾ നിങ്ങളുടേതല്ലെങ്കിലും നികുതി നിങ്ങളുടെ മേൽ തന്നെ (സെക്ഷൻ 23(2)). {P} കിഴിവ് പുതിയ രീതിയിലും കിട്ടും: സെക്ഷൻ 202(2) അത് ഒഴിവാക്കുന്നില്ല.".format(P=_P, K=_K),
        ]),
        ("ശ്രദ്ധിക്കുക", [
            "കിട്ടാത്ത വാടക ആ വർഷത്തെ വരുമാനത്തിൽ നിന്ന് ഒഴിവാകുന്നത് ആദായനികുതി ചട്ടങ്ങൾ, 2026-ലെ റൂൾ 21-ലെ വ്യവസ്ഥകൾ പാലിച്ചാൽ മാത്രം: യഥാർഥ വാടകക്കരാർ, വാടകക്കാരൻ ഒഴിഞ്ഞുപോയി അല്ലെങ്കിൽ ഒഴിപ്പിക്കാൻ നടപടി എടുത്തു, പിരിച്ചെടുക്കാൻ നിയമനടപടി എടുത്തു അല്ലെങ്കിൽ അത് വ്യർഥം. അന്നേ നികുതി ചുമത്തിയ വാടക വീണ്ടും കണക്കാക്കരുത്.".format(P=_P, K=_K),
            "ഈ തുക റിട്ടേണിലെ Schedule HP-ൽ കാണിക്കുക, വാടകക്കാരന്റെ പണമടവ് രേഖകളും കോടതി അല്ലെങ്കിൽ ഒത്തുതീർപ്പ് രേഖകളും സൂക്ഷിക്കുക.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "വൈകി കിട്ടിയ വാടക",
    "Arrears of rent received":
        "കിട്ടിയ വാടക കുടിശ്ശിക",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "വാടകക്കാരൻ വൈകി തന്ന മുൻകാല വാടക, ഉദാഹരണത്തിന് വാടക വർധനയ്ക്ക് ശേഷമുള്ള കുടിശ്ശിക",
    "Unpaid rent recovered":
        "പിരിഞ്ഞുകിട്ടിയ കിട്ടാതിരുന്ന വാടക",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "മുൻ വർഷത്തെ വരുമാനത്തിൽ നിന്ന് കിട്ടില്ലെന്ന് കരുതി ഒഴിവാക്കി, ഇപ്പോൾ തിരികെ കിട്ടിയ വാടക",
    "Do you still own the property?":
        "വസ്തു ഇപ്പോഴും നിങ്ങളുടേതാണോ?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "വിറ്റോ സമ്മാനമായി നൽകിയോ? എന്നാലും ഈ തുകയ്ക്ക് നികുതി നിങ്ങളുടെ മേൽ തന്നെ.",
    "Tax on rent received late":
        "വൈകി കിട്ടിയ വാടകയ്ക്ക് നികുതി",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "നികുതി കാണാൻ കിട്ടിയ വാടക കുടിശ്ശികയോ കിട്ടാതിരുന്ന വാടകയോ നൽകുക.",
    "Tax on this year’s rent":
        "ഈ വർഷത്തെ വാടകയ്ക്ക് നികുതി",
    "With this rent, your tax for the year is the same in both regimes.":
        "ഈ വാടകയോടെ, വർഷത്തെ നിങ്ങളുടെ നികുതി ഇരു രീതികളിലും തുല്യം.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "വസ്തു ഇപ്പോൾ നിങ്ങളുടേതല്ല, എന്നിട്ടും ഈ തുക നിങ്ങളുടെ വരുമാനം തന്നെ (സെക്ഷൻ 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "ഈ തുകയിൽ നിന്ന് മറ്റൊന്നും കുറയില്ല: വായ്പാ പലിശയോ മുനിസിപ്പൽ നികുതിയോ ഇല്ല.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "കിട്ടാതിരുന്ന വാടക ഇവിടെ കണക്കാക്കുക, അത് റൂൾ 21 പ്രകാരം മുൻ വർഷത്തെ വരുമാനത്തിൽ നിന്ന് ഒഴിവാക്കിയിരുന്നെങ്കിൽ മാത്രം. അന്ന് അതിന് നികുതി ചുമത്തിയിരുന്നെങ്കിൽ വീണ്ടും കണക്കാക്കരുത്.",
    "Received":
        "കിട്ടിയത്",
    "Arrears and unpaid rent recovered":
        "കുടിശ്ശികയും പിരിഞ്ഞുകിട്ടിയ കിട്ടാതിരുന്ന വാടകയും",
    "Section 23(3), no bills needed":
        "സെക്ഷൻ 23(3), ബിൽ വേണ്ട",
    "Taxed as income from house property":
        "വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനമായി നികുതി വരുന്നത്",
    "Extra tax, new regime":
        "അധിക നികുതി, പുതിയ രീതി",
    "Extra tax, old regime":
        "അധിക നികുതി, പഴയ രീതി",
    "Without this rent":
        "ഈ വാടക ഇല്ലാതെ",
    "With this rent":
        "ഈ വാടകയോടെ",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 കുറയ്ക്കുക"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനമായി നികുതി വരുന്നത്: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "നികുതി വർഷം $2-ൽ $1 കിട്ടി, $3 കുറച്ച് (സെക്ഷൻ 23(3)). അധിക നികുതി: പുതിയ രീതിയിൽ $4, പഴയ രീതിയിൽ $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "ഈ വാടകയോടെ, വർഷത്തെ നിങ്ങളുടെ നികുതി പുതിയ രീതിയിൽ $1 കുറവ്."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "ഈ വാടകയോടെ, വർഷത്തെ നിങ്ങളുടെ നികുതി പഴയ രീതിയിൽ $1 കുറവ്."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "ആദായനികുതി നിയമം, 2025, സെക്ഷൻ 23 ഈ തുകയ്ക്ക് അത് കിട്ടിയ നികുതി വർഷത്തിൽ നികുതി ചുമത്തുന്നു, വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനമായി, നേരിട്ടുള്ള $1 കിഴിവിന് ശേഷം."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "ആദായനികുതി നിയമം, 2025, സെക്ഷൻ 23 ഈ തുകയ്ക്ക് അത് കിട്ടിയ നികുതി വർഷത്തിൽ നികുതി ചുമത്തുന്നു, വീട്ടുവസ്തുവിൽ നിന്നുള്ള വരുമാനമായി, നേരിട്ടുള്ള $1 കിഴിവിന് ശേഷം. 2026-27-ന് മുമ്പുള്ള നികുതി വർഷത്തിന് ഇതേ നിയമം ആദായനികുതി നിയമം, 1961, സെക്ഷൻ 25A-ൽ ആണ്."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "നികുതി വർഷം $1-ലെ നിങ്ങളുടെ വരുമാനത്തിൽ ചേർത്തു"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "ഇതോടെ നികുതി $1, ഇല്ലാതെ $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "വൈകി കിട്ടിയ വാടക $1, നികുതി വർഷം $2: $4 കുറച്ച് $3-ന് നികുതി. അധിക നികുതി $5 (പുതിയ രീതി), $6 (പഴയ രീതി)."),
]
