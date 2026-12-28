"""Malayalam page ml/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ml.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA കാൽക്കുലേറ്റർ",
    title=f"HRA കാൽക്കുലേറ്റർ മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="വീട്ടുവാടക അലവൻസിന്റെ (HRA) നികുതിയില്ലാത്ത ഭാഗം കണക്കാക്കുക: മൂന്ന് പരിധികളിൽ ഏറ്റവും കുറഞ്ഞത്, പഴയ-പുതിയ രീതികളിൽ അതിന്റെ ഫലം.",
    blurb="വീട്ടുവാടക അലവൻസിന്റെ (HRA) നികുതിയില്ലാത്ത ഭാഗം, അതുവഴി ലാഭിക്കുന്ന നികുതി.",
    h1="HRA കാൽക്കുലേറ്റർ",
    lede="അടിസ്ഥാന ശമ്പളം, HRA, വാടക എന്നിവ നൽകി, നിങ്ങളുടെ വീട്ടുവാടക അലവൻസിൽ എത്ര ഭാഗം നികുതിയില്ലാത്തതാണെന്നും പഴയ രീതിയിൽ അതുവഴി എത്ര നികുതി ലാഭിക്കാമെന്നും കാണുക.",
    small="ശമ്പളം, HRA, വാടക എന്നിവ നിങ്ങൾ നൽകിയ മാസങ്ങളിൽ തുല്യമായി വിഭജിച്ചിരിക്കുന്നുവെന്നും നിങ്ങൾ റസിഡന്റ് ആണെന്നും കണക്കാക്കുന്നു. " + SHORT,
    secs=[("മൂന്ന് പരിധികൾ", [
        "നികുതിയില്ലാത്ത HRA ഈ മൂന്നിൽ ഏറ്റവും കുറഞ്ഞതാണ്: നിങ്ങൾക്ക് ലഭിച്ച HRA; വാടകയിൽ നിന്ന് അടിസ്ഥാന ശമ്പളത്തിന്റെയും DA-യുടെയും 10% കുറച്ചത്; അടിസ്ഥാന ശമ്പളത്തിന്റെയും DA-യുടെയും 50% (മുംബൈ, ഡൽഹി, കൊൽക്കത്ത, ചെന്നൈ, ബെംഗളൂരു, ഹൈദരാബാദ്, പൂനെ, അഹമ്മദാബാദ് എന്നിവിടങ്ങളിൽ) അല്ലെങ്കിൽ 40% (മറ്റിടങ്ങളിൽ).",
        "ഈ HRA ഇളവ് പഴയ രീതിയിൽ മാത്രമേ ലഭിക്കൂ.",
        "വർഷം ₹1 ലക്ഷത്തിന് മുകളിൽ വാടകയുണ്ടെങ്കിൽ വീട്ടുടമയുടെ PAN തൊഴിലുടമയ്ക്ക് നൽകണം.",
        "വാടക കരാറും (rent agreement) വാടക രസീതുകളോ ബാങ്ക് രേഖകളോ സൂക്ഷിച്ചുവയ്ക്കുക."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "പഴയതും പുതിയതുമായ രീതി താരതമ്യം ചെയ്യുക",
    "Needs your gross salary":
        "നിങ്ങളുടെ മൊത്ത ശമ്പളം വേണം",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, മാറിയതോ വർഷത്തിന്റെ ഒരു ഭാഗത്തേക്കുള്ളതോ ആയ വാടക, വീട്ടുടമ ആര് എന്നത്, തെളിവുകളുടെ പട്ടികയ്ക്ക്",
})
