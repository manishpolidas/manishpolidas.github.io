"""Malayalam page ml/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "സാധാരണ ഇങ്ങനെയാണ്; നിങ്ങളുടെ തൊഴിലുടമയുടെ പേറോൾ വ്യത്യസ്തമാകാം."

PAGE = dict(
    name="ബാക്കി വർഷത്തെ TDS",
    title=f"ബാക്കി വർഷത്തെ TDS: ജനുവരി മുതൽ മാർച്ച് വരെയുള്ള ശമ്പള സ്ലിപ്പ്, മലയാളത്തിൽ | {C.SITE_NAME}",
    desc="വർഷത്തെ നികുതിയും ഇതുവരെ പിടിച്ച TDS-ഉം നൽകുക: മാർച്ച് വരെ ബാക്കിയുള്ള മാസങ്ങളിൽ ഓരോ മാസവും ശമ്പളത്തിൽ നിന്ന് എത്ര TDS പിടിക്കും, നിങ്ങൾ ഇതിനകം കൂടുതൽ അടച്ചോ എന്നിവ കാണുക.",
    blurb="മാർച്ച് വരെ ബാക്കിയുള്ള മാസങ്ങളിൽ ഓരോ മാസവും ശമ്പള സ്ലിപ്പിൽ നിന്ന് എത്ര TDS പിടിക്കും.",
    h1="ബാക്കി വർഷത്തെ TDS",
    lede="വർഷത്തെ നിങ്ങളുടെ നികുതിയും തൊഴിലുടമ ഇതുവരെ പിടിച്ച TDS-ഉം നൽകുക. ശമ്പളത്തിൽ നിന്ന് ഇനി എത്ര നികുതി പിടിക്കാനുണ്ട്, മാർച്ച് വരെ ഓരോ മാസവും അത് എത്ര, നിങ്ങൾ ഇതിനകം ആവശ്യത്തിലധികം അടച്ചോ എന്നിവ കാണുക.",
    small=f"ഒരു തൊഴിലുടമയിൽ നിന്ന് ശമ്പളം വാങ്ങുന്ന റസിഡന്റിന്, നികുതി വർഷം {Y}. ബാക്കിയുള്ള നികുതി ബാക്കി മാസങ്ങളിൽ തുല്യമായി, അടുത്ത രൂപയിലേക്ക് റൗണ്ട് ചെയ്ത് വിഭജിച്ചിരിക്കുന്നു, " "ബാക്കിവരുന്ന ഒന്നോ രണ്ടോ രൂപ അവസാന മാസത്തിലേക്ക് പോകും. സാധാരണ ഇങ്ങനെയാണ്; ബോണസ്, വൈകി നൽകിയ ഡിക്ലറേഷൻ, അംഗീകരിക്കാത്ത തെളിവുകൾ എന്നിവയ്ക്ക് ശേഷം " "നിങ്ങളുടെ തൊഴിലുടമയുടെ പേറോൾ വ്യത്യസ്തമാകാം. " + SHORT,
    secs=[("ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു", [
        "ശമ്പളം നൽകുമ്പോൾ തൊഴിലുടമ TDS പിടിക്കുന്നു (ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 392(1)), വർഷത്തെ കണക്കാക്കിയ വരുമാനം, കിഴിവുകൾ, നികുതി രീതി എന്നിവ അനുസരിച്ച്.",
        "ഓരോ മാസവും പേറോൾ വർഷം മുഴുവനുമുള്ള നികുതി കണക്കാക്കി, ഇതുവരെ പിടിച്ച TDS കുറച്ച്, ബാക്കി ശേഷിക്കുന്ന മാസങ്ങൾ കൊണ്ട് ഹരിക്കുന്നു. ഈ പേജ് നിങ്ങളുടെ കണക്കുകൾ ഉപയോഗിച്ച് അതുതന്നെ ചെയ്യുന്നു.",
        "ഈ മാസവും കണക്കിലുണ്ട്: ജനുവരിയിൽ 3 മാസം ബാക്കി (ജനുവരി, ഫെബ്രുവരി, മാർച്ച്), ഫെബ്രുവരിയിൽ 2, മാർച്ചിൽ 1. ഏപ്രിൽ മുതൽ ഡിസംബർ വരെ, ഈ മാസം ഉൾപ്പെടെ മാർച്ച് വരെയുള്ള മാസങ്ങൾ: ഏപ്രിലിൽ 12, ഡിസംബറിൽ 4. തീയതി ഇന്ത്യയിലേതാണ് എടുക്കുന്നത്.",
        "ഇതുവരെയുള്ള TDS വർഷത്തെ നികുതിയേക്കാൾ കൂടുതലാണെങ്കിൽ പേറോൾ സാധാരണ ഇനി ഒന്നും പിടിക്കില്ല. അധികം പിടിച്ച തുക റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ റീഫണ്ടായി തിരികെ ലഭിക്കും.",
        "ഒരു മാസവും ബാക്കിയില്ലെങ്കിൽ ബാക്കി നികുതി ഈ വർഷത്തെ ശമ്പളത്തിൽ നിന്ന് പിടിക്കാനാവില്ല: റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് അത് സ്വയം അടയ്ക്കുക."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "ഈ കണക്കുകൾ ഒരു ലിങ്കിൽ നിന്ന് വന്നതാണ്, അതിനാൽ ഇവ സേവ് ചെയ്യുന്നില്ല; നിങ്ങൾ സേവ് ചെയ്ത കണക്കുകൾക്ക് മാറ്റമില്ല.",
    "Keep these": "ഇവ നിലനിർത്തുക",
    "March": "മാർച്ച്", "Information, not advice.": "വിവരം മാത്രം, ഉപദേശമല്ല.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "നിങ്ങളുടെ നികുതിയും TDS-ഉം",
    "Tax for the year, estimated": "വർഷത്തെ നികുതി, കണക്കാക്കിയത്",
    "TDS deducted so far": "ഇതുവരെ പിടിച്ച TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "ഏപ്രിൽ മുതലുള്ള ശമ്പള സ്ലിപ്പുകളിലെ TDS കൂട്ടുക, അല്ലെങ്കിൽ അവസാന ശമ്പള സ്ലിപ്പിൽ നിന്ന് എടുക്കുക",
    "Months left, this month included": "ബാക്കിയുള്ള മാസങ്ങൾ, ഈ മാസം ഉൾപ്പെടെ",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ശൂന്യമെങ്കിൽ ഇന്ത്യയിലെ ഇന്നത്തെ തീയതിയിൽ നിന്ന് എണ്ണും: ജനുവരി 3, ഫെബ്രുവരി 2, മാർച്ച് 1; ഏപ്രിൽ മുതൽ ഡിസംബർ വരെ, ഈ മാസം ഉൾപ്പെടെ മാർച്ച് വരെയുള്ള മാസങ്ങൾ",
    "Your TDS to March": "മാർച്ച് വരെയുള്ള നിങ്ങളുടെ TDS",
    "Enter your tax for the year to see the months left.": "ബാക്കിയുള്ള മാസങ്ങൾ കാണാൻ വർഷത്തെ നികുതി നൽകുക.",
    "Check your figures": "നിങ്ങളുടെ കണക്കുകൾ പരിശോധിക്കുക",
    "The tax for the year and the TDS so far can’t be below zero.": "വർഷത്തെ നികുതിയും ഇതുവരെയുള്ള TDS-ഉം പൂജ്യത്തിൽ താഴെയാകാനാവില്ല.",
    "Check the months left": "ബാക്കിയുള്ള മാസങ്ങൾ പരിശോധിക്കുക",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "ബാക്കിയുള്ള മാസങ്ങൾ 0 മുതൽ 12 വരെയുള്ള ഒരു പൂർണ്ണസംഖ്യയാണ്. ഇന്ത്യയിലെ ഇന്നത്തെ തീയതിയിൽ നിന്ന് എണ്ണാൻ ശൂന്യമായി വിടുക.",
    "No months are left in this tax year": "ഈ നികുതി വർഷത്തിൽ മാസങ്ങളൊന്നും ബാക്കിയില്ല",
    "The TDS so far matches the tax for the year.": "ഇതുവരെയുള്ള TDS വർഷത്തെ നികുതിക്ക് തുല്യമാണ്.",
    "No more TDS is needed": "ഇനി TDS ആവശ്യമില്ല", "Nothing to deduct": "പിടിക്കാൻ ഒന്നുമില്ല",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "വർഷത്തേക്കുള്ള തൊഴിലുടമയുടെ സ്വന്തം കണക്ക് കൂടുതലാണെങ്കിൽ അവർ ഇനിയും പിടിച്ചേക്കാം. അത് കൂടുതലാണെന്ന് തോന്നിയാൽ പേറോളിനോട് അവരുടെ കണക്ക് ചോദിക്കുക.",
    "Tax for the year": "വർഷത്തെ നികുതി", "Paid over the tax for the year": "വർഷത്തെ നികുതിയേക്കാൾ അധികം അടച്ചത്",
    "Tax left": "ബാക്കി നികുതി", "Months left": "ബാക്കിയുള്ള മാസങ്ങൾ", "TDS each month from now": "ഇനി മുതൽ ഓരോ മാസവും TDS",
    "In March, with the rupees left over": "മാർച്ചിൽ, ബാക്കിവരുന്ന രൂപയോടെ", "Average a month so far": "ഇതുവരെയുള്ള മാസ ശരാശരി",
    "Refund when you file, on these figures": "ഈ കണക്കുകൾ പ്രകാരം ഫയൽ ചെയ്യുമ്പോൾ റീഫണ്ട്",
    "As you entered": "നിങ്ങൾ നൽകിയതുപോലെ", "Less TDS so far": "കുറയ്ക്കുക: ഇതുവരെയുള്ള TDS", "Paid over": "അധികം അടച്ചത്",
    "TDS so far minus the tax for the year": "ഇതുവരെയുള്ള TDS-ൽ നിന്ന് വർഷത്തെ നികുതി കുറച്ചത്",
    "Tax for the year minus TDS so far": "വർഷത്തെ നികുതിയിൽ നിന്ന് ഇതുവരെയുള്ള TDS കുറച്ചത്",
    "Each month": "ഓരോ മാസവും", "Average so far": "ഇതുവരെയുള്ള ശരാശരി", "Each month from now": "ഇനി മുതൽ ഓരോ മാസവും",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "വിവരം മാത്രം, ഉപദേശമല്ല. തുല്യമായി വിഭജിക്കുന്നതാണ് സാധാരണ പേറോൾ രീതി; അന്തിമ TDS തൊഴിലുടമ സ്വന്തം രേഖകൾ, അംഗീകരിച്ച തെളിവുകൾ, ബോണസ് എന്നിവ അനുസരിച്ച് കണക്കാക്കും.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "ബാക്കിയുള്ള മാസങ്ങൾ, ഈ മാസം ഉൾപ്പെടെ: ജനുവരി 3, ഫെബ്രുവരി 2, മാർച്ച് 1; ഏപ്രിൽ മുതൽ ഡിസംബർ വരെ, മാർച്ച് വരെയുള്ള മാസങ്ങൾ. അടുത്ത രൂപയിലേക്ക് റൗണ്ട് ചെയ്തത്; ബാക്കിവരുന്നത് അവസാന മാസം എടുക്കും.",
    "I worked out my TDS for the rest of the year.": "ബാക്കി വർഷത്തെ എന്റെ TDS ഞാൻ കണക്കാക്കി.",
    "Cut the tax before 31 March": "31 മാർച്ചിന് മുമ്പ് നികുതി കുറയ്ക്കുക",
    "Check your declaration and proofs": "നിങ്ങളുടെ ഡിക്ലറേഷനും തെളിവുകളും പരിശോധിക്കുക",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1 മുതൽ മാർച്ച് വരെ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "നികുതി വർഷം $1-ലെ നിങ്ങളുടെ മുഴുവൻ നികുതി, സെസ് ഉൾപ്പെടെ"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "വർഷത്തെ നികുതി അറിയില്ലേ? $1ആദായനികുതി കാൽക്കുലേറ്ററിൽ$2 കണക്കാക്കി തിരികെ വരിക."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 നികുതി ഇനിയും അടയ്ക്കാനുണ്ട്. ഇത് ഇനി ഈ വർഷത്തെ ശമ്പളത്തിൽ നിന്ന് പിടിക്കാനാവില്ല: റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് സ്വയം അടയ്ക്കുക."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "നിങ്ങൾ വർഷത്തെ നികുതിയേക്കാൾ $1 കൂടുതൽ അടച്ചു. റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ ഇത് റീഫണ്ടായി തിരികെ ലഭിക്കും."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "ഇനി TDS ഇല്ല: നിങ്ങൾ <em>$1</em> അധികം അടച്ചു"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "ഇതുവരെയുള്ള TDS വർഷത്തെ നികുതിയേക്കാൾ കൂടുതലാണ്, അതിനാൽ പേറോൾ സാധാരണ $1 കാലയളവിൽ ഇനി ഒന്നും പിടിക്കില്ല. അധികമുള്ള $2 റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ റീഫണ്ടായി തിരികെ ലഭിക്കും. " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "ഇതുവരെയുള്ള TDS വർഷത്തെ നികുതി ഇതിനകം ഉൾക്കൊള്ളുന്നു, അതിനാൽ പേറോൾ സാധാരണ $1 കാലയളവിൽ ഒന്നും പിടിക്കില്ല. " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "വർഷത്തേക്ക് നികുതിയില്ലാത്തതിനാൽ $1 കാലയളവിൽ പിടിക്കാൻ TDS ഇല്ല."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2 ഓരോ മാസവും ഏകദേശം <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "മാർച്ചിൽ ഏകദേശം <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "ബാക്കി നികുതി $1, $2 കൊണ്ട് തുല്യമായി വിഭജിച്ചു, മാർച്ചിൽ $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "ബാക്കി നികുതി $1, $2 കൊണ്ട് തുല്യമായി വിഭജിച്ചു. " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>മുമ്പത്തേക്കാൾ കൂടുതൽ:</b> ഇതുവരെയുള്ള ശരാശരിയായ $2-നേക്കാൾ ($4 കൊണ്ട് $3) മാസം $1 കൂടുതൽ."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>മുമ്പത്തേക്കാൾ കുറവ്:</b> ഇതുവരെയുള്ള ശരാശരിയായ $2-നേക്കാൾ ($4 കൊണ്ട് $3) മാസം $1 കുറവ്."),
    (r"^The same as your average so far of " + A + r" a month\.$", "ഇതുവരെയുള്ള മാസ ശരാശരിയായ $1-ന് തുല്യം."),
    (r"^" + _N + r" as you entered$", "$1, നിങ്ങൾ നൽകിയതുപോലെ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "$1, ഇന്ത്യയിലെ ഇന്നത്തെ തീയതി ($2) അനുസരിച്ച്"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, അടുത്ത രൂപയിലേക്ക് റൗണ്ട് ചെയ്തത്"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 കാലയളവിലെ എന്റെ TDS: മാസം ഏകദേശം $2."),
]
