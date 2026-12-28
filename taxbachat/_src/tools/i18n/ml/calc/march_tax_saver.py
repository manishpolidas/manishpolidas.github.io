"""Malayalam page ml/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ml.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 മാർച്ചിന് മുമ്പ് നികുതി ലാഭം",
    title=f"31 മാർച്ചിന് മുമ്പ് 80C-യും നികുതി ലാഭവും, മലയാളത്തിൽ | {C.SITE_NAME}",
    desc="80C, 80D, NPS എന്നിവയിൽ ഇനി എത്ര ഇടം ബാക്കിയുണ്ട്, നികത്തിയില്ലെങ്കിൽ എത്ര നികുതി നഷ്ടമാകും, നികത്തുന്നത് പഴയ രീതിയിൽ ലാഭകരമാണോ എന്നിവ കാണുക.",
    blurb="80C, 80D, NPS എന്നിവയിൽ ബാക്കിയുള്ള ഇടം, നികത്തിയില്ലെങ്കിലുള്ള നികുതി നഷ്ടം.",
    h1="31 മാർച്ചിന് മുമ്പുള്ള നികുതി ലാഭം (80C ഉൾപ്പെടെ)",
    lede=f"നികുതി വർഷം {Y}-ലേക്ക് ഇതിനകം നിക്ഷേപിച്ചത് നൽകുക. ഓരോ പരിധിയിലും ബാക്കിയുള്ള ഇടം, ഓരോ വിടവിലും ഉള്ള നികുതി നഷ്ടം, ഇവ നികത്തിയാൽ പഴയ രീതി ശരിക്കും ലാഭകരമാകുമോ എന്നിവ ഈ പേജ് കാണിക്കുന്നു.",
    small=f"ശമ്പള വരുമാനമുള്ള റസിഡന്റ് വ്യക്തിക്ക്, നികുതി വർഷം {Y}. ദിവസങ്ങൾ നിങ്ങളുടെ ഉപകരണത്തിലെ തീയതി അനുസരിച്ചാണ് എണ്ണുന്നത്. " + SHORT,
    secs=[("ശ്രദ്ധിക്കുക", [
        "80C-യുടെ പരിധി ₹1.5 ലക്ഷമാണ്; EPF, PPF, ELSS, ലൈഫ് ഇൻഷുറൻസ്, കുട്ടികളുടെ ട്യൂഷൻ ഫീസ്, ഭവന വായ്പയുടെ മുതൽ എന്നിവ അതിൽ കണക്കാക്കും. 80D, NPS എന്നിവയുടെ ഇടം വേറെയാണ്.",
        "ഈ കിഴിവുകളെല്ലാം പഴയ രീതിയിൽ മാത്രമേ ലഭിക്കൂ. പുതിയ രീതിയാണ് ചെലവ് കുറഞ്ഞതെങ്കിൽ നികുതി ലാഭിക്കാൻ മാത്രമായി നിക്ഷേപിക്കുന്നതിൽ ഗുണമില്ല.",
        "താങ്ങാനാവാത്ത ലോക്ക്-ഇൻ ഉള്ള നിക്ഷേപം നികുതിക്കുവേണ്ടി മാത്രം ചെയ്യരുത്."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, ഭവന വായ്പ, ആരോഗ്യ പ്രീമിയം, NPS, പ്രായം. ഇവയിൽ ഏതും ഉത്തരം മാറ്റിയേക്കാം",
})
