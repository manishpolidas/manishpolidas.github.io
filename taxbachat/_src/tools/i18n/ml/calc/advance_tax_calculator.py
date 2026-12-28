"""Malayalam page ml/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ml.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="മുൻകൂർ നികുതി കാൽക്കുലേറ്റർ",
    title=f"മുൻകൂർ നികുതി (advance tax) കാൽക്കുലേറ്റർ മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="വർഷത്തെ നികുതി നൽകി, മുൻകൂർ നികുതിയുടെ (advance tax) ഓരോ ഗഡുവും എപ്പോൾ എത്ര അടയ്ക്കണം, വൈകിയാൽ 234C പലിശ എത്രയാകും എന്നിവ കാണുക.",
    blurb="മുൻകൂർ നികുതിയുടെ ഓരോ ഗഡുവും, അതിന്റെ തീയതിയും, വൈകിയാലുള്ള പലിശയും.",
    h1="മുൻകൂർ നികുതി കാൽക്കുലേറ്റർ",
    lede="വർഷത്തെ നിങ്ങളുടെ നികുതി നൽകുക, അല്ലെങ്കിൽ വരുമാനത്തിൽ നിന്ന് കണക്കാക്കുക; മുൻകൂർ നികുതിയുടെ ഓരോ ഗഡുവും എപ്പോൾ എത്ര അടയ്ക്കണം, ഇതുവരെ എത്ര അടച്ചു, വൈകിയാൽ പലിശ എത്രയാകും എന്നിവ കാണുക.",
    small="വർഷത്തെ നികുതിയെക്കുറിച്ചുള്ള നിങ്ങളുടെ കണക്ക് ശരിയാണെന്ന് കരുതുന്നു; വരുമാനം മാറിയാൽ വീണ്ടും കണക്കാക്കി അടുത്ത ഗഡു മാറ്റുക. " + SHORT,
    secs=[("ഗഡുക്കളും തീയതികളും", [
        "TDS, TCS എന്നിവ കഴിഞ്ഞ് വർഷത്തെ നികുതി ₹10,000-ഓ അതിൽ കൂടുതലോ ഉള്ളവർ മുൻകൂർ നികുതി അടയ്ക്കണം.",
        "ഗഡുക്കൾ: 15 ജൂൺ (15%), 15 സെപ്റ്റംബർ (45%), 15 ഡിസംബർ (75%), 15 മാർച്ച് (100%) എന്നീ തീയതികൾക്കകം.",
        "ബിസിനസ് വരുമാനമില്ലാത്ത 60 വയസ്സോ അതിൽ കൂടുതലോ ഉള്ള റസിഡന്റുകൾ മുൻകൂർ നികുതി അടയ്ക്കേണ്ടതില്ല.",
        "അനുമാനിത (presumptive) വരുമാനമുള്ളവർക്ക് മുൻകൂർ നികുതി മുഴുവനും 15 മാർച്ചിനകം ഒറ്റത്തവണയായി അടയ്ക്കാം."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "ആദായനികുതി ഇ-ഫയലിംഗ് പോർട്ടലിൽ e-Pay Tax തുറക്കുക.",
    "Pay, then keep the challan: you enter it in your return.":
        "അടയ്ക്കുക, എന്നിട്ട് ചലാൻ സൂക്ഷിക്കുക: അത് റിട്ടേണിൽ ചേർക്കണം.",
    "300, self-assessment tax":
        "300, സ്വയം നിർണയ നികുതി (self-assessment tax)",
    "100, advance tax":
        "100, മുൻകൂർ നികുതി (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 എങ്ങനെ അടയ്ക്കാം"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ചലാൻ ITNS 280N, നികുതി വർഷം $1, മൈനർ ഹെഡ് (minor head) $2 എന്നിവ തിരഞ്ഞെടുക്കുക."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ചലാൻ ITNS 280N, നികുതി വർഷം $1, മൈനർ ഹെഡ് (minor head) $2 എന്നിവ തിരഞ്ഞെടുക്കുക. പലിശ $3 ചേർക്കുക: ആകെ $4."),
]
