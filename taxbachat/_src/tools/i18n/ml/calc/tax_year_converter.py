"""Malayalam page ml/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="ഏത് വർഷം? നികുതി വർഷവും അസസ്മെന്റ് വർഷവും",
    title=f"ഏത് വർഷം? നികുതി വർഷം, സാമ്പത്തിക വർഷം, അസസ്മെന്റ് വർഷം (AY), മലയാളത്തിൽ | {C.SITE_NAME}",
    desc="ഒരു തീയതിയോ സാമ്പത്തിക വർഷമോ നൽകുക: ആ വരുമാനം ഏത് വർഷത്തേതാണ്, അതിന്റെ പഴയ അസസ്മെന്റ് വർഷം (AY) ഏതാണ്, ഏത് ആദായനികുതി നിയമമാണ് ബാധകം.",
    blurb="തീയതിയിൽ നിന്ന് സാമ്പത്തിക വർഷം, പഴയ അസസ്മെന്റ് വർഷം (AY), ബാധകമായ നിയമം.",
    h1="ഏത് വർഷം? നികുതി വർഷവും അസസ്മെന്റ് വർഷവും",
    lede="വരുമാനം ലഭിച്ച തീയതിയോ ഒരു സാമ്പത്തിക വർഷമോ നൽകുക. വരുമാനം ഏത് വർഷത്തേതാണ്, ഉണ്ടെങ്കിൽ അതിന്റെ പഴയ അസസ്മെന്റ് വർഷം (assessment year), ഏത് നിയമം ബാധകം എന്നിവ കാണാം. 1 ഏപ്രിൽ 2026 മുതൽ ആദായനികുതി നിയമം, 2025 നികുതി വർഷം (tax year) എന്ന് മാത്രമേ പറയുന്നുള്ളൂ: അതിൽ അസസ്മെന്റ് വർഷമില്ല.",
    small=f"സാമ്പത്തിക വർഷം 1 ഏപ്രിൽ മുതൽ 31 മാർച്ച് വരെയാണ്. ഈ പേജ് 2000-01 മുതൽ {Y} വരെയുള്ള വർഷങ്ങൾ കാണിക്കുന്നു. വർഷത്തിനിടയിൽ തുടങ്ങിയ ബിസിനസ്സിന്റെ ആദ്യ " "നികുതി വർഷം ചെറുതായിരിക്കും, പക്ഷേ പേര് അതുതന്നെ. " + SHORT,
    secs=[("നിയമങ്ങൾ", [
        "1 ഏപ്രിൽ 2025 മുതൽ 31 മാർച്ച് 2026 വരെയുള്ള വരുമാനം: സാമ്പത്തിക വർഷം 2025-26 (മുൻ വർഷം, previous year), അസസ്മെന്റ് വർഷം 2026-27, ആദായനികുതി നിയമം, 1961.",
        "1 ഏപ്രിൽ 2026 മുതൽ 31 മാർച്ച് 2027 വരെയുള്ള വരുമാനം: നികുതി വർഷം 2026-27, അസസ്മെന്റ് വർഷം ഇല്ല, ആദായനികുതി നിയമം, 2025.",
        "1961-ലെ നിയമത്തിൽ ഒരു സാമ്പത്തിക വർഷത്തെ (മുൻ വർഷം) വരുമാനത്തിന് അടുത്ത വർഷം, അതായത് അസസ്മെന്റ് വർഷത്തിൽ, നികുതി ചുമത്തിയിരുന്നു: 2025-26-ലെ വരുമാനത്തിന്റെ അസസ്മെന്റ് വർഷം 2026-27 ആണ്.",
        "2025-ലെ നിയമം ഈ രണ്ട് വാക്കുകൾക്കും പകരം നികുതി വർഷം എന്ന് ഉപയോഗിക്കുന്നു: വരുമാനം ലഭിച്ച അതേ സാമ്പത്തിക വർഷം. ആദായനികുതി വകുപ്പിന്റെ FAQ പ്രകാരം 1 ഏപ്രിൽ 2026-ന് മുമ്പ് തുടങ്ങിയ എല്ലാ നികുതി വർഷങ്ങൾക്കും 1961-ലെ നിയമത്തിലെ വ്യവസ്ഥകൾ ബാധകമായി തുടരും."]),
          ("ശ്രദ്ധിക്കുക", [
        "2026-ൽ 2025-26-ലെ വരുമാനത്തിന്റെ റിട്ടേൺ ഫയൽ ചെയ്യുകയാണെങ്കിൽ 1961-ലെ നിയമമാണ് ബാധകം: സാമ്പത്തിക വർഷം 2025-26, അസസ്മെന്റ് വർഷം 2026-27.",
        "“നികുതി വർഷം 2026-27”, “AY 2026-27” എന്നിവ ഒന്നല്ല. AY 2026-27 എന്നത് സാമ്പത്തിക വർഷം 2025-26-ലെ വരുമാനത്തിന്റെ പഴയ പേരാണ്; നികുതി വർഷം 2026-27 എന്നത് 1 ഏപ്രിൽ 2026 മുതൽ 31 മാർച്ച് 2027 വരെയുള്ള വരുമാനമാണ്.",
        "ഓരോ വർഷത്തെ റിട്ടേണിനും സമയപരിധിയുണ്ട്: ആദ്യം വൈകിയ (belated), പുതുക്കിയ (revised) റിട്ടേണുകൾ, പിന്നെ അപ്ഡേറ്റഡ് റിട്ടേൺ (ITR-U). അവ കഴിഞ്ഞാൽ ആ വർഷം നോട്ടീസ് വഴിയോ കാലതാമസം ക്ഷമിക്കൽ (condonation) വഴിയോ മാത്രമേ തുറക്കൂ."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "വരുമാനം ലഭിച്ചത് എപ്പോൾ?",
    "Look up by": "തിരയേണ്ടത്", "A date": "ഒരു തീയതി", "A financial year": "ഒരു സാമ്പത്തിക വർഷം",
    "Date the income was earned": "വരുമാനം ലഭിച്ച തീയതി",
    "A salary month, a sale date, the day interest was credited": "ശമ്പള മാസം, വിൽപ്പന തീയതി, പലിശ ക്രെഡിറ്റ് ആയ ദിവസം",
    "Or a financial year": "അല്ലെങ്കിൽ ഒരു സാമ്പത്തിക വർഷം",
    "Like 2021-22; used when you pick “A financial year”": "2021-22 പോലെ; “ഒരു സാമ്പത്തിക വർഷം” തിരഞ്ഞെടുക്കുമ്പോൾ ഉപയോഗിക്കും",
    "Your year": "നിങ്ങളുടെ വർഷം",
    "Enter a date or a financial year.": "ഒരു തീയതിയോ സാമ്പത്തിക വർഷമോ നൽകുക.",
    "Enter a financial year, like 2021-22.": "2021-22 പോലെ ഒരു സാമ്പത്തിക വർഷം നൽകുക.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "അത് ഒരു സാമ്പത്തിക വർഷമല്ല. 2021-22 പോലെ തുടർച്ചയായ രണ്ട് വർഷങ്ങൾ നൽകുക.",
    "Enter the date the income was earned.": "വരുമാനം ലഭിച്ച തീയതി നൽകുക.",
    "That isn’t a real date. Pick it from the calendar.": "അത് ശരിയായ തീയതിയല്ല. കലണ്ടറിൽ നിന്ന് തിരഞ്ഞെടുക്കുക.",
    "Date or year": "തീയതി അല്ലെങ്കിൽ വർഷം", "Year": "വർഷം", "Law": "നിയമം", "Assessment year": "അസസ്മെന്റ് വർഷം",
    "Financial year (previous year)": "സാമ്പത്തിക വർഷം (മുൻ വർഷം)",
    "Income-tax Act, 2025": "ആദായനികുതി നിയമം, 2025", "Income-tax Act, 1961": "ആദായനികുതി നിയമം, 1961",
    "None: the 2025 Act dropped the term": "ഇല്ല: 2025-ലെ നിയമം ഈ വാക്ക് ഒഴിവാക്കി",
    "The belated and revised windows have closed; an updated return may still be open.":
        "വൈകിയ, പുതുക്കിയ റിട്ടേണുകളുടെ സമയം കഴിഞ്ഞു; അപ്ഡേറ്റഡ് റിട്ടേൺ ഇപ്പോഴും സാധ്യമായേക്കാം.",
}

P = [
    # The lines "Copy result" and WhatsApp send (tags stripped; rows as "label: value"), found by tests/i18n_parity.js.
    (r"^Financial year (\d{4}-\d{2}): assessment year (\d{4}-\d{2}), under the Income-tax Act, 1961$",
     "സാമ്പത്തിക വർഷം $1: അസസ്മെന്റ് വർഷം $2, ആദായനികുതി നിയമം, 1961 പ്രകാരം"),
    (r"^Financial year (\d{4}-\d{2}): older than this page covers((?: \S+)?)$", "സാമ്പത്തിക വർഷം $1: ഈ പേജിന്റെ പരിധിക്ക് മുമ്പുള്ളത്$2"),
    (r"^(Date or year|Year|Assessment year|Law|Financial year \(previous year\)): (.+)$", "$1: $2"),
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "സാമ്പത്തിക വർഷം $1"),
    (r"^Earned on " + D + r"$", "ലഭിച്ചത് $1-ന്"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "നികുതി വർഷം $1: <em>ഇതുവരെ ചേർത്തിട്ടില്ല</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "ഈ സൈറ്റ് നികുതി വർഷം $1 വരെയുള്ള ($2 വരെ) വരുമാനം ഉൾക്കൊള്ളുന്നു. $3-ലെ നിരക്കുകളും തീയതികളും പ്രഖ്യാപിച്ചാലുടൻ ചേർക്കും."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "സാമ്പത്തിക വർഷം $1: <em>ഈ പേജിന്റെ പരിധിക്ക് മുമ്പുള്ളത്</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "ഈ പേജ് $1 വരെ പിന്നോട്ട് പോകുന്നു. 1961-ലെ നിയമപ്രകാരം അസസ്മെന്റ് വർഷം അടുത്ത വർഷമാണ്: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "നികുതി വർഷം <em>$1</em>, ആദായനികുതി നിയമം, 2025 പ്രകാരം"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025-ലെ നിയമത്തിൽ അസസ്മെന്റ് വർഷമില്ല: $1 മുതൽ $2 വരെ ലഭിച്ച വരുമാനം നികുതി വർഷം $3 ആണ്, അതിന്റെ റിട്ടേണിലെ പേരും അതുതന്നെ."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 – $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2 – $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "മിക്കവർക്കും $1-ലെ റിട്ടേണിന്റെ അവസാന തീയതി $2 ആണ്."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "നികുതി കണക്കാക്കുക: $1ആദായനികുതി കാൽക്കുലേറ്റർ$2, $3പഴയതോ പുതിയതോ രീതി$4, $5മുൻകൂർ നികുതി കാൽക്കുലേറ്റർ$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "സാമ്പത്തിക വർഷം $1: <em>അസസ്മെന്റ് വർഷം $2</em>, ആദായനികുതി നിയമം, 1961 പ്രകാരം"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27-ന് മുമ്പുള്ള സാമ്പത്തിക വർഷത്തിലെ വരുമാനത്തിന് 1961-ലെ നിയമപ്രകാരം അടുത്ത വർഷം, അതായത് അസസ്മെന്റ് വർഷത്തിൽ നികുതി ചുമത്തും. 1 ഏപ്രിൽ 2026-ന് ശേഷം ഫയൽ ചെയ്താലും അയച്ചാലും അതിന്റെ റിട്ടേണുകളിലും നോട്ടീസുകളിലും AY $1 എന്നായിരിക്കും."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26-ലെ വൈകിയ റിട്ടേൺ $1 വരെ ഫയൽ ചെയ്യാം; ഫയൽ ചെയ്തത് $2 വരെ പുതുക്കാം."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "വൈകിയ റിട്ടേണിന്റെ സമയം $1-ന് അവസാനിച്ചു; ഫയൽ ചെയ്ത റിട്ടേൺ $2 വരെ പുതുക്കാം."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "$1ഇന്ന് നിങ്ങൾക്കുള്ള 2025-26 സാധ്യതകൾ$2 കാണുക."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1-ലെ വൈകിയ, പുതുക്കിയ റിട്ടേണുകളുടെ സമയം കഴിഞ്ഞു. അധിക നികുതിയോടെ അപ്ഡേറ്റഡ് റിട്ടേൺ (ITR-U) $2 വരെ ഫയൽ ചെയ്യാം."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1-ലെ റിട്ടേൺ ഫയൽ ചെയ്യാനോ മാറ്റാനോ ഉള്ള സമയങ്ങൾ എല്ലാം കഴിഞ്ഞു: വൈകിയ, പുതുക്കിയ, അപ്ഡേറ്റഡ് (ITR-U, $2 വരെ ഉണ്ടായിരുന്നത്)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1-ലെ റിട്ടേൺ ഫയൽ ചെയ്യാനോ മാറ്റാനോ ഉള്ള സമയങ്ങൾ എല്ലാം കഴിഞ്ഞു: വൈകിയ, പുതുക്കിയ, അപ്ഡേറ്റഡ് റിട്ടേണുകൾ."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "$1പുതുക്കിയ റിട്ടേൺ ചെക്കർ$2, $3അപ്ഡേറ്റഡ് റിട്ടേൺ കാൽക്കുലേറ്റർ$4 എന്നിവ കാണുക."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "ഈ വർഷത്തെക്കുറിച്ചുള്ള നോട്ടീസിന്, $1നോട്ടീസ് വിശദീകരണം$2 കാണുക."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1-ലെ നില അനുസരിച്ച് പരിശോധിച്ചത്. വിവരം മാത്രം, ഉപദേശമല്ല."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "സാമ്പത്തിക വർഷം $1 എന്നാൽ അസസ്മെന്റ് വർഷം $2 (ആദായനികുതി നിയമം, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1 മുതലുള്ള വരുമാനം നികുതി വർഷം $2 ആണ് (ആദായനികുതി നിയമം, 2025, അസസ്മെന്റ് വർഷമില്ല)."),
]
