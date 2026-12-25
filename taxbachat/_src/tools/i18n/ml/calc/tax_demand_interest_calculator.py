"""Malayalam page ml/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="നികുതി ഡിമാൻഡിന്മേലുള്ള പലിശ",
    title="നികുതി ഡിമാൻഡ് പലിശ കാൽക്കുലേറ്റർ (സെക്ഷൻ 411), മലയാളത്തിൽ" + " | " + C.SITE_NAME,
    desc=f"ഡിമാൻഡ് നോട്ടീസ് കിട്ടിയോ? അടയ്ക്കാനുള്ള {_N} ദിവസത്തെ അവസാന തീയതി, പിന്നീട് മാസം {_R} പലിശ, തവണകളോ പലിശ ഇളവോ എപ്പോൾ ചോദിക്കണം എന്ന് കാണുക.",
    blurb=f"ഡിമാൻഡ് നോട്ടീസിന്റെ അവസാന തീയതി, പിന്നീട് മാസം {_R} പലിശ, തവണകളുടെയും ഇളവിന്റെയും വഴികൾ.",
    h1="നികുതി ഡിമാൻഡ് പലിശ കാൽക്കുലേറ്റർ",
    lede="ആദായ നികുതി വകുപ്പിൽ നിന്ന് ഡിമാൻഡ് നോട്ടീസ് (notice of demand) കിട്ടിയെങ്കിൽ. തുക, നോട്ടീസ് കിട്ടിയ തീയതി, നിങ്ങൾ അടച്ചത് എന്നിവ ചേർക്കുക. അടയ്ക്കാനുള്ള അവസാന തീയതി, പിന്നീട് ഓരോ മാസത്തെയും പലിശ, തവണകൾ, കൂടുതൽ സമയം അല്ലെങ്കിൽ പലിശ ഇളവ് എപ്പോൾ ചോദിക്കാം എന്ന് കാണുക.",
    small="1 ഏപ്രിൽ 2026 മുതൽ കിട്ടിയ ഡിമാൻഡ് നോട്ടീസുകൾക്ക്, ആദായ നികുതി നിയമം, 2025 പ്രകാരം. ഓരോ അടവും നോട്ടീസ് തുകയിൽ നിന്ന് കുറയ്ക്കുന്നു, ആദ്യത്തേത് ആദ്യം. ഇതൊരു വർക്ക്ഷീറ്റ് (worksheet) ആണ്: അടയ്ക്കേണ്ടത് ഇ-ഫയലിംഗ് പോർട്ടലിൽ കാണുന്ന ഡിമാൻഡ് ആണ്." + " " + SHORT,
    secs=[("നിയമം എന്ത് പറയുന്നു", [
        f"നോട്ടീസ് കിട്ടിയ ദിവസം മുതൽ {_N} ദിവസത്തിനകം അടയ്ക്കുക, അല്ലെങ്കിൽ നോട്ടീസിൽ എഴുതിയ കുറഞ്ഞ കാലയളവിനകം (സെക്ഷൻ 411(1), പഴയ 220(1)).",
        f"പിന്നീട് അവസാന തീയതിയുടെ പിറ്റേന്ന് മുതൽ അടയ്ക്കുന്ന ദിവസം വരെ, ഓരോ മാസത്തിനും മാസത്തിന്റെ ഭാഗത്തിനും {_R} സാധാരണ പലിശ (സെക്ഷൻ 411(3), പഴയ 220(2)). മാസത്തിന്റെ ഭാഗം മുഴുവൻ മാസമായി കണക്കാക്കും (റൂൾ 269(b)), തുക {_RS}-ന്റെ ഗുണിതത്തിലേക്ക് താഴ്ത്തും (റൂൾ 269(c)).",
        "ഏത് മാസം എന്ന് നിയമത്തിന്റെ വാചകം തീരുമാനിക്കുന്നില്ല: ഈ പേജ് കാലയളവിന്റെ തുടക്കം മുതൽ മാസങ്ങൾ എണ്ണുന്നു, നിങ്ങൾ കലണ്ടർ മാസങ്ങൾ തിരഞ്ഞെടുക്കുന്നില്ലെങ്കിൽ, മറ്റേ രീതിയുടെ ഫലവും കാണിക്കുന്നു. ഓരോ അടവും നോട്ടീസ് തുകയിൽ നിന്ന് കുറയ്ക്കുന്നു, ആദ്യത്തേത് ആദ്യം; വകുപ്പ് അടവ് നികുതിക്കും പലിശയ്ക്കും എങ്ങനെ വീതിക്കുന്നു എന്ന് ഇവിടെ ഉറപ്പില്ല.",
    ]), ("തവണകൾ, ഇളവ്, അപ്പീൽ", [
        "കൂടുതൽ സമയം അല്ലെങ്കിൽ തവണകൾ: അവസാന തീയതിക്ക് മുമ്പ് അസസ്സിംഗ് ഓഫീസർക്ക് (Assessing Officer) അപേക്ഷ നൽകുക (സെക്ഷൻ 411(5)). പിന്നീട് ഒരു തവണ മുടങ്ങിയാൽ, ബാക്കി മുഴുവൻ തുകയും അന്ന് മുതൽ മുടക്കത്തിലാകും (സെക്ഷൻ 411(11)).",
        "പലിശ ഇളവ്: മൂന്ന് വ്യവസ്ഥകളും ഉണ്ടെങ്കിൽ അപേക്ഷയിൽ പലിശ കുറയ്ക്കുകയോ ഒഴിവാക്കുകയോ ചെയ്യാം: അടയ്ക്കുന്നത് യഥാർത്ഥ ബുദ്ധിമുട്ട്, വൈകൽ നിങ്ങളുടെ നിയന്ത്രണത്തിന് പുറത്ത്, നിങ്ങൾ അസസ്മെന്റിലും പിരിവിലും സഹകരിച്ചു (സെക്ഷൻ 411(7)). അപേക്ഷ കിട്ടിയ മാസാവസാനം മുതൽ 12 മാസത്തിനകം ഉത്തരവ് (സെക്ഷൻ 411(8)).",
        "അപ്പീൽ നൽകിയെങ്കിൽ: അപ്പീൽ തീർപ്പാകാതിരിക്കുമ്പോൾ തർക്കത്തിലുള്ള തുകയ്ക്ക് അസസ്സിംഗ് ഓഫീസർ നിങ്ങളെ മുടക്കക്കാരനായി കണക്കാക്കാതിരിക്കാം (സെക്ഷൻ 411(12)); ഇത് പിരിവ് നിർത്തും, പലിശ അല്ല. അപ്പീലിൽ ഡിമാൻഡ് കുറഞ്ഞാൽ പലിശയും കുറയും, അധികം അടച്ചത് തിരികെ കിട്ടും (സെക്ഷൻ 411(6)). സെക്ഷൻ 439 പിഴയുടെ ഡിമാൻഡിന് അപ്പീൽ ഉത്തരവിന്റെ തീയതി വരെ പലിശയില്ല (സെക്ഷൻ 411(3)(b), ധനകാര്യ നിയമം, 2026).",
        "1 ഏപ്രിൽ 2026-ന് മുമ്പ് കിട്ടിയ നോട്ടീസ് 1961 നിയമത്തിന്റെ (സെക്ഷൻ 220) കീഴിൽ വരും; അതിന്റെ കണക്ക് ഇവിടെയില്ല.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "തൊട്ട കലണ്ടർ മാസങ്ങൾ",
    "months from the start date": "തുടക്ക തീയതി മുതലുള്ള മാസങ്ങൾ",
    "calendar months": "കലണ്ടർ മാസങ്ങൾ",
    "months counted from the start date": "തുടക്ക തീയതി മുതൽ എണ്ണിയ മാസങ്ങൾ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "മാസത്തിന്റെ ഭാഗം എണ്ണേണ്ടത്",
    "Each calendar month touched":
        "തൊട്ട ഓരോ കലണ്ടർ മാസവും",
    "Months from the start date":
        "തുടക്ക തീയതി മുതലുള്ള മാസങ്ങൾ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "നിയമം “every month or part of a month” എന്ന് പറയുന്നു, പക്ഷേ ഏതുതരം മാസം എന്ന് പറയുന്നില്ല. കലണ്ടർ മാസങ്ങൾ തുല്യമോ കൂടുതലോ നൽകും.",
    "The notice of demand":
        "ഡിമാൻഡ് നോട്ടീസ്",
    "Amount in the notice":
        "നോട്ടീസിലെ തുക",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ഡിമാൻഡ് നോട്ടീസ് ആവശ്യപ്പെടുന്ന നികുതി, പലിശ അല്ലെങ്കിൽ പിഴ",
    "Date the notice was served on you":
        "നോട്ടീസ് നിങ്ങൾക്ക് കിട്ടിയ തീയതി",
    "The day you received it, not the date printed on it":
        "നിങ്ങൾക്ക് കിട്ടിയ ദിവസം, അതിൽ അച്ചടിച്ച തീയതിയല്ല",
    "Days allowed to pay":
        "അടയ്ക്കാൻ അനുവദിച്ച ദിവസങ്ങൾ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ശൂന്യമെങ്കിൽ {_N}. നോട്ടീസിൽ കുറഞ്ഞ കാലയളവ് ഉണ്ടെങ്കിൽ മാത്രം ചേർക്കുക",
    "What you have paid":
        "നിങ്ങൾ അടച്ചത്",
    "Paid on":
        "അടച്ച തീയതി",
    "Blank if nothing is paid yet":
        "ഇതുവരെ ഒന്നും അടച്ചില്ലെങ്കിൽ ശൂന്യമായി വിടുക",
    "Blank if nothing more was paid":
        "കൂടുതൽ ഒന്നും അടച്ചില്ലെങ്കിൽ ശൂന്യമായി വിടുക",
    "Work out interest up to":
        "ഈ തീയതി വരെ പലിശ കണക്കാക്കുക",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "ഇനിയും അടയ്ക്കാത്ത തുകയ്ക്ക്: അടയ്ക്കാൻ ഉദ്ദേശിക്കുന്ന ദിവസം. ശൂന്യമെങ്കിൽ ഇന്ന്",
    "Appeal, and counting months":
        "അപ്പീൽ, മാസങ്ങൾ എണ്ണുന്ന രീതി",
    "Have you filed an appeal against this demand?":
        "ഈ ഡിമാൻഡിനെതിരെ നിങ്ങൾ അപ്പീൽ നൽകിയിട്ടുണ്ടോ?",
    "Interest on this demand":
        "ഈ ഡിമാൻഡിന്മേലുള്ള പലിശ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "പലിശ കാണാൻ നോട്ടീസിലെ തുകയും അത് കിട്ടിയ തീയതിയും ചേർക്കുക.",
    "Understand the notice":
        "നോട്ടീസ് മനസ്സിലാക്കുക",
    "Check a 143(1) intimation":
        "143(1) ഇന്റിമേഷൻ പരിശോധിക്കുക",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "നിരക്കുകൾ ലോഡ് ആയില്ല. പേജ് റീലോഡ് ചെയ്യുക.",
    "Enter the amount in the notice and the date it was served on you.":
        "നോട്ടീസിലെ തുകയും അത് നിങ്ങൾക്ക് കിട്ടിയ തീയതിയും ചേർക്കുക.",
    "The amount can’t be below zero.":
        "തുക പൂജ്യത്തിൽ താഴെയാകാനാവില്ല.",
    "A payment can’t be below zero.":
        "അടവ് പൂജ്യത്തിൽ താഴെയാകാനാവില്ല.",
    "Each payment needs both an amount and the date it was paid.":
        "ഓരോ അടവിനും തുകയും അടച്ച തീയതിയും രണ്ടും വേണം.",
    "A payment can’t be dated before the notice was served.":
        "അടവിന്റെ തീയതി നോട്ടീസ് കിട്ടുന്നതിന് മുമ്പാകാനാവില്ല.",
    "The payments add up to more than the amount in the notice.":
        "അടവുകളുടെ ആകെത്തുക നോട്ടീസിലെ തുകയേക്കാൾ കൂടുതലാണ്.",
    "The date to work out interest up to can’t be before the notice was served.":
        "പലിശ കണക്കാക്കുന്ന തീയതി നോട്ടീസ് കിട്ടുന്നതിന് മുമ്പാകാനാവില്ല.",
    "As you entered":
        "നിങ്ങൾ ചേർത്തതുപോലെ",
    "Last date to pay, section 411(1)":
        "അടയ്ക്കാനുള്ള അവസാന തീയതി, സെക്ഷൻ 411(1)",
    "Paid by the last date: no interest":
        "അവസാന തീയതിക്കകം അടച്ചു: പലിശയില്ല",
    "Interest in all, section 411(3)":
        "ആകെ പലിശ, സെക്ഷൻ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>അപ്പീൽ നൽകി.</b> അപ്പീൽ തീർപ്പാകാതിരിക്കുമ്പോൾ തർക്കത്തിലുള്ള തുകയ്ക്ക് അസസ്സിംഗ് ഓഫീസർ നിങ്ങളെ മുടക്കക്കാരനായി കണക്കാക്കാതിരിക്കാം (സെക്ഷൻ 411(12)). ഇത് പിരിവ് നിർത്തും, പക്ഷേ പലിശ നിർത്തില്ല. അപ്പീലിൽ ഡിമാൻഡ് കുറഞ്ഞാൽ പലിശയും കുറയും, അധികം അടച്ചത് തിരികെ നൽകും (സെക്ഷൻ 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "ഈ ഡിമാൻഡ് സെക്ഷൻ 439 പിഴയുടേതാണെങ്കിൽ, അപ്പീൽ ഉത്തരവിന്റെ തീയതി വരെ പലിശ ചുമത്തില്ല (സെക്ഷൻ 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>ഇളവ്.</b> ഈ പലിശ അടയ്ക്കുന്നത് യഥാർത്ഥ ബുദ്ധിമുട്ടാണെങ്കിൽ, വൈകൽ നിങ്ങളുടെ നിയന്ത്രണത്തിന് പുറത്തായിരുന്നെങ്കിൽ, നിങ്ങൾ അസസ്മെന്റിലും പിരിവിലും സഹകരിച്ചെങ്കിൽ, അത് കുറയ്ക്കാനോ ഒഴിവാക്കാനോ അപേക്ഷിക്കാം (സെക്ഷൻ 411(7)).",
    "No interest on these dates.":
        "ഈ തീയതികളിൽ പലിശയില്ല.",
    "No interest <em>on these dates</em>":
        "<em>ഈ തീയതികളിൽ</em> പലിശയില്ല",
    "No interest on these dates": "ഈ തീയതികളിൽ പലിശയില്ല",
    "Last date to pay":
        "അടയ്ക്കാനുള്ള അവസാന തീയതി",
    "Interest starts":
        "പലിശ തുടങ്ങുന്നത്",
    "Paid":
        "അടച്ചത്",
    "Still unpaid":
        "ഇനിയും ബാക്കി",
    "Interest":
        "പലിശ",
    "Total with the unpaid amount":
        "ബാക്കി തുക ഉൾപ്പെടെ ആകെ",
    "Step":
        "ഘട്ടം",
    "How":
        "എങ്ങനെ",
    "Amount":
        "തുക",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "അടവ് $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "പലിശ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "അടയ്ക്കാനുള്ള അവസാന തീയതി: $1. മാസങ്ങൾ $2 ആയി എണ്ണി."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "ഇത് ആദായ നികുതി നിയമം, 2025 പ്രകാരം $1 മുതൽ കിട്ടിയ നോട്ടീസുകൾക്കാണ്. മുമ്പത്തെ നോട്ടീസിന് ആ തീയതിക്ക് മുമ്പുള്ള കാലത്തേക്ക് 1961 നിയമം (സെക്ഷൻ 220) ബാധകമാണ്."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "അടയ്ക്കാൻ അനുവദിച്ച ദിവസങ്ങൾ $1-ൽ കൂടാനാവില്ല (സെക്ഷൻ 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 മുതൽ $1 ദിവസം, നോട്ടീസ് കിട്ടിയ ദിവസം"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2-ന് $1 അടച്ചു"),
    (r"^Still unpaid: " + A + r"$",
     "ഇനിയും ബാക്കി: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1-ന് അവസാന തീയതി കഴിഞ്ഞിട്ടില്ല: പലിശയില്ല"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 മുതൽ $2 വരെ: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>എണ്ണുന്ന മറ്റേ രീതി.</b> $1 പ്രകാരം പലിശ $3-ന് പകരം $2 ആകും. ഏത് മാസമെന്ന് നിയമം പറയുന്നില്ല."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "പലിശ കണക്കാക്കുന്നതിന് മുമ്പ് ഓരോ തുകയും $1-ന്റെ ഗുണിതത്തിലേക്ക് താഴ്ത്തി (റൂൾ 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>കൂടുതൽ സമയമോ തവണകളോ വേണോ?</b> $1-ന് മുമ്പ് അസസ്സിംഗ് ഓഫീസർക്ക് (Assessing Officer) അപേക്ഷ നൽകുക (സെക്ഷൻ 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>അവസാന തീയതി കഴിഞ്ഞു.</b> ബാക്കി തുകയ്ക്ക് മാസം $1 പലിശ കയറുന്നു, നിങ്ങളെ മുടക്കക്കാരനായി (in default) കണക്കാക്കും (സെക്ഷൻ 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "നികുതി ഡിമാൻഡിന്മേലുള്ള പലിശ: $2 നോട്ടീസിന് $1, അടയ്ക്കാനുള്ള അവസാന തീയതി $3. TaxBachat-ൽ കണക്കാക്കിയത്; ഉപദേശമല്ല."),
]
