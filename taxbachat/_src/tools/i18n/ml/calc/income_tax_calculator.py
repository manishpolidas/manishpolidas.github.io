"""Malayalam page ml/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ml.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ആദായനികുതി കാൽക്കുലേറ്റർ",
    title=f"ആദായനികുതി കാൽക്കുലേറ്റർ മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="ശമ്പളവും മറ്റ് വരുമാനവും നൽകുക: പഴയതും പുതിയതുമായ രണ്ട് രീതികളിലും നിങ്ങളുടെ നികുതി, ഏതാണ് ചെലവ് കുറഞ്ഞത്, TDS കഴിഞ്ഞ് ഇനി എത്ര അടയ്ക്കാനുണ്ട്.",
    blurb="എല്ലാത്തരം വരുമാനത്തിൽ നിന്നും രണ്ട് രീതികളിലുമുള്ള നിങ്ങളുടെ നികുതി, ഇനി എത്ര അടയ്ക്കാനുണ്ട്.",
    h1="ആദായനികുതി കാൽക്കുലേറ്റർ",
    lede="നിങ്ങളുടെ ശമ്പളവും മറ്റ് വരുമാനവും നൽകി, വർഷത്തെ നികുതി പുതിയ-പഴയ രീതികളിൽ അടുത്തടുത്ത് കാണുക: ഏതാണ് ചെലവ് കുറഞ്ഞത്, എന്തുകൊണ്ട്, TDS കഴിഞ്ഞ് ഇനി എത്ര അടയ്ക്കാനുണ്ട്. 2023-24 മുതൽ 2026-27 വരെ.",
    small="ഒരു വ്യക്തിക്ക്, വർഷം മുഴുവനുമുള്ള കണക്കുകളോടെ. മൂലധന നേട്ടം ഈ വർഷത്തെ നഷ്ടങ്ങൾ കഴിച്ചുള്ളതാണ്. വൈകി അടയ്ക്കുന്നതിനുള്ള പലിശ, മുന്നോട്ട് കൊണ്ടുപോയ നഷ്ടങ്ങൾ, കാർഷിക വരുമാനം എന്നിവ ഉൾപ്പെടുത്തിയിട്ടില്ല. " + SHORT,
    secs=[("ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു", [
        "നിങ്ങൾ നൽകിയ കണക്കുകളിൽ നിന്ന് രണ്ട് രീതികളിലും നികുതി വെവ്വേറെ കണക്കാക്കുന്നു; കുറവുള്ളത് ഏറ്റവും മുകളിൽ കാണിക്കും.",
        "പുതിയ രീതിയിൽ ₹75,000 സ്റ്റാൻഡേർഡ് ഡിഡക്ഷനും ₹12 ലക്ഷം വരെയുള്ള നികുതി ബാധകമായ വരുമാനത്തിന് റിബേറ്റും (rebate) ലഭിക്കും; HRA, 80C പോലുള്ള മിക്ക കിഴിവുകളും ലഭിക്കില്ല.",
        "പഴയ രീതിയിൽ HRA, 80C, 80D, ഭവന വായ്പ പലിശ തുടങ്ങിയ കിഴിവുകൾ ലഭിക്കും.",
        "താഴെയുള്ള കണക്കിൽ ഓരോ ഘട്ടവും കാണാം, നിങ്ങളുടെ Form 16-മായി ഒത്തുനോക്കാൻ."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "തൊഴിലുടമ 12 മാസമായി വീതിച്ചാൽ, മാസം ഏകദേശം ഇത്ര TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "തൊഴിലുടമ 12 മാസമായി വീതിച്ചാൽ, മാസം ഏകദേശം ഇത്ര TDS (പഴയ രീതി വേണമെന്ന് നിങ്ങൾ അവരെ അറിയിച്ചിട്ടുമുണ്ട്)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "നിങ്ങൾക്ക് 60 വയസ്സോ കൂടുതലോ ആണെങ്കിൽ, നിങ്ങൾ നോൺ-റസിഡന്റ് ആണെങ്കിൽ, അല്ലെങ്കിൽ മറ്റൊരു വർഷം വേണമെങ്കിൽ തുറക്കുക",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "നിങ്ങളുടെ ഓഹരി വിൽപ്പനകളിൽ നിന്ന് കണക്കാക്കുക",
    "Use this in the income tax calculator":
        "ഇത് ആദായനികുതി കാൽക്കുലേറ്ററിൽ ഉപയോഗിക്കുക",
    "Filled in from the other calculator.":
        "മറ്റേ കാൽക്കുലേറ്ററിൽ നിന്ന് പൂരിപ്പിച്ചു.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "ഈ കള്ളിയിൽ നേരത്തേ ഒരു തുക ഉണ്ടായിരുന്നു, അതിനാൽ അത് അങ്ങനെ തന്നെ വിട്ടു. ഈ നേട്ടം നിങ്ങൾ തന്നെ കൂട്ടിച്ചേർക്കുക:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 തിരികെ ലഭിക്കാൻ $1-നകം റിട്ടേൺ ഫയൽ ചെയ്യുക."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "ഇനി ഒന്നും അടയ്ക്കാനില്ല. $1-നകം റിട്ടേൺ ഫയൽ ചെയ്യുക."),
]
