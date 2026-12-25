"""Malayalam W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Malayalam page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_ML = ["ജനുവരി", "ഫെബ്രുവരി", "മാർച്ച്", "ഏപ്രിൽ", "മേയ്", "ജൂൺ", "ജൂലൈ", "ഓഗസ്റ്റ്", "സെപ്റ്റംബർ", "ഒക്ടോബർ", "നവംബർ", "ഡിസംബർ"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "പുതിയ", "old": "പഴയ", " and surcharge": ", സർചാർജ് (surcharge)", "": "",
    "basic": "അടിസ്ഥാന ശമ്പളം", "the wage ceiling": "വേതന പരിധി",
    "month": "മാസം", "months": "മാസം", "Period": "കാലയളവ്", "Row": "വരി",
}

STATES = {
    "Andaman and Nicobar Islands": "ആൻഡമാൻ നിക്കോബാർ ദ്വീപുകൾ", "Andhra Pradesh": "ആന്ധ്രാപ്രദേശ്",
    "Arunachal Pradesh": "അരുണാചൽ പ്രദേശ്", "Assam": "അസം", "Bihar": "ബിഹാർ", "Chandigarh": "ചണ്ഡീഗഢ്",
    "Chhattisgarh": "ഛത്തീസ്ഗഢ്", "Dadra and Nagar Haveli and Daman and Diu": "ദാദ്ര നഗർ ഹവേലി, ദാമൻ ദിയു",
    "Delhi": "ഡൽഹി", "Goa": "ഗോവ", "Gujarat": "ഗുജറാത്ത്", "Haryana": "ഹരിയാന", "Himachal Pradesh": "ഹിമാചൽ പ്രദേശ്",
    "Jammu and Kashmir": "ജമ്മു കശ്മീർ", "Jharkhand": "ഝാർഖണ്ഡ്", "Karnataka": "കർണാടക", "Kerala": "കേരളം",
    "Ladakh": "ലഡാക്ക്", "Lakshadweep": "ലക്ഷദ്വീപ്", "Madhya Pradesh": "മധ്യപ്രദേശ്", "Maharashtra": "മഹാരാഷ്ട്ര",
    "Manipur": "മണിപ്പൂർ", "Meghalaya": "മേഘാലയ", "Mizoram": "മിസോറം", "Nagaland": "നാഗാലാൻഡ്", "Odisha": "ഒഡീഷ",
    "Puducherry": "പുതുച്ചേരി", "Punjab": "പഞ്ചാബ്", "Rajasthan": "രാജസ്ഥാൻ", "Sikkim": "സിക്കിം",
    "Tamil Nadu": "തമിഴ്നാട്", "Telangana": "തെലങ്കാന", "Tripura": "ത്രിപുര", "Uttar Pradesh": "ഉത്തർപ്രദേശ്",
    "Uttarakhand": "ഉത്തരാഖണ്ഡ്", "West Bengal": "പശ്ചിമ ബംഗാൾ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_ML)))
W.update({
    "Interest": "പലിശ", "Other income": "മറ്റ് വരുമാനം", "Business or profession": "ബിസിനസ് അല്ലെങ്കിൽ പ്രൊഫഷൻ", "Dividends": "ലാഭവിഹിതം (dividend)",
    "employer NPS": "തൊഴിലുടമയുടെ NPS", "new regime": "പുതിയ നികുതി രീതി", "old regime": "പഴയ നികുതി രീതി", "advance and self-assessment tax": "മുൻകൂർ നികുതിയും സ്വയം നിർണയ നികുതിയും",
})

# Fragments of the copy/WhatsApp lines (runtime.py, end).
W.update({"Sukanya": "സുകന്യ", "interest": "പലിശ", "principal": "മുതൽ"})
