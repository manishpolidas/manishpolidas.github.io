"""Malayalam page ml/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS വൈകിയതിനുള്ള പലിശയും ലേറ്റ് ഫീസും",
    title=f"TDS വൈകിയതിനുള്ള പലിശയും ലേറ്റ് ഫീസും കാൽക്കുലേറ്റർ, മലയാളത്തിൽ | {C.SITE_NAME}",
    desc=f"TDS വൈകി പിടിച്ചോ, പിടിച്ചതേയില്ലേ, അതോ വൈകി അടച്ചോ? മാസം {_R1}, {_R15} പലിശയും വൈകി ഫയൽ ചെയ്ത സ്റ്റേറ്റ്മെന്റിനുള്ള " f"ദിവസം {_FEE} ഫീസും, ഓരോ ഘട്ടത്തോടെയും കാണുക.",
    blurb=f"TDS വൈകി പിടിക്കുകയോ അടയ്ക്കുകയോ ചെയ്താൽ മാസം {_R1}, {_R15} പലിശ, വൈകി ഫയൽ ചെയ്ത സ്റ്റേറ്റ്മെന്റിന് ദിവസം {_FEE} ഫീസ്.",
    h1="TDS വൈകിയതിനുള്ള പലിശയും ലേറ്റ് ഫീസും കാൽക്കുലേറ്റർ",
    lede="തൊഴിലുടമകൾ, ബിസിനസുകൾ, വാടകയിൽ TDS പിടിക്കുന്ന വാടകക്കാർ, വസ്തു വാങ്ങുന്നവർ എന്നിവർക്ക്. TDS തുക, അത് പിടിക്കേണ്ടിയിരുന്ന തീയതി, നിങ്ങൾ എപ്പോൾ പിടിച്ചു, എപ്പോൾ അടച്ചു, സ്റ്റേറ്റ്മെന്റ് എപ്പോൾ ഫയൽ ചെയ്തു എന്നിവ നൽകുക. വൈകിയ ഓരോ മാസത്തെയും പലിശയും ലേറ്റ് ഫീസും കണക്കിന്റെ ഓരോ ഘട്ടത്തോടെയും കാണുക.",
    small="1 ഏപ്രിൽ 2026 മുതൽ ബാധകമായ TDS-ന്, ആദായനികുതി നിയമം, 2025 പ്രകാരം, സർക്കാർ ഓഫീസ് അല്ലാത്ത പണം നൽകുന്നയാൾക്ക്. ഒരു TDS തുക, ഒറ്റത്തവണയായി അടച്ചത്. നൽകിയ TDS തുകയിൽ പലിശ, അടുത്ത രൂപയിലേക്ക്. ഇതൊരു വർക്ക്ഷീറ്റാണ് (worksheet): ആവശ്യപ്പെടുന്ന തുക TRACES-ലെ TDS പ്രോസസ്സിംഗ് ആണ് നിശ്ചയിക്കുന്നത്. " + SHORT,
    secs=[("എന്ത് ബാധകമാകും, എപ്പോൾ മുതൽ", [
        f"TDS പിടിച്ചില്ല, അല്ലെങ്കിൽ വൈകി പിടിച്ചു: പിടിക്കേണ്ടിയിരുന്ന തീയതി മുതൽ പിടിച്ച തീയതി വരെ, ഓരോ മാസത്തിനും മാസത്തിന്റെ ഭാഗത്തിനും {_R1} പലിശ " "(സെക്ഷൻ 398(3)(a)(i), പഴയ 201(1A)(i)).",
        f"പിടിച്ചു, പക്ഷേ വൈകി അടച്ചു: പിടിച്ച തീയതി മുതൽ (അടയ്ക്കേണ്ട അവസാന തീയതി മുതലല്ല) അടച്ച തീയതി വരെ, ഓരോ മാസത്തിനും മാസത്തിന്റെ " f"ഭാഗത്തിനും {_R15} പലിശ (സെക്ഷൻ 398(3)(a)(ii), പഴയ 201(1A)(ii)).",
        f"സ്റ്റേറ്റ്മെന്റ് വൈകി ഫയൽ ചെയ്തു: അവസാന തീയതിയുടെ പിറ്റേന്ന് മുതൽ ഫയൽ ചെയ്ത ദിവസം വരെ ദിവസം {_FEE}, സ്റ്റേറ്റ്മെന്റിലെ TDS-ൽ കവിയാതെ (സെക്ഷൻ 427, പഴയ 234E).",
        "പലിശ സാധാരണ പലിശയാണ്. ഒരേ TDS-ന് രണ്ട് ഭാഗവും ബാധകമാകാം. സ്റ്റേറ്റ്മെന്റ് ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് പലിശ അടയ്ക്കണം (സെക്ഷൻ 398(3)(b)), ഫീസും (സെക്ഷൻ 427(2)(b))."]),
          ("ഉപയോഗിച്ച അവസാന തീയതികൾ", [
        "അടവ്, Form 138, 140, 144: അടുത്ത മാസം 7-ാം തീയതിക്കകം; മാർച്ചിൽ പിടിച്ച TDS 30 ഏപ്രിലിനകം (ആദായനികുതി ചട്ടങ്ങൾ, 2026-ലെ ചട്ടം 218(2)).",
        "അടവും സ്റ്റേറ്റ്മെന്റും, Form 141: പിടിച്ച മാസം അവസാനിച്ച് 30 ദിവസത്തിനുള്ളിൽ (ചട്ടം 218(3), 219(5)).",
        "ത്രൈമാസ സ്റ്റേറ്റ്മെന്റ്, Form 138, 140, 144: 31 ജൂലൈ (ഏപ്രിൽ മുതൽ ജൂൺ), 31 ഒക്ടോബർ (ജൂലൈ മുതൽ സെപ്റ്റംബർ), 31 ജനുവരി (ഒക്ടോബർ മുതൽ ഡിസംബർ), 31 മേയ് (ജനുവരി മുതൽ മാർച്ച്) (ചട്ടം 219(4)).",
        "വൈകി പിടിച്ചതാണെങ്കിൽ അടവിന്റെയും സ്റ്റേറ്റ്മെന്റിന്റെയും തീയതികൾ നിങ്ങൾ യഥാർത്ഥത്തിൽ പിടിച്ച മാസം അനുസരിച്ചാണ്; ഒരിക്കലും പിടിച്ചില്ലെങ്കിൽ TDS ബാധകമായ മാസം അനുസരിച്ച്. നിങ്ങളുടെ സ്റ്റേറ്റ്മെന്റിന്റെ അവസാന തീയതി വ്യത്യസ്തമായിരുന്നെങ്കിൽ, ഉദാഹരണത്തിന് നീട്ടിയിരുന്നെങ്കിൽ, അത് നൽകുക."]),
          ("മാസങ്ങൾ എങ്ങനെ എണ്ണുന്നു", [
        "മാസത്തിന്റെ ഭാഗം മുഴുവൻ മാസമാണ്: സെക്ഷൻ 398(3)(a)-ൽ “every month or part of a month” എന്നും ചട്ടം 269(b)-ൽ “any fraction of a month shall be deemed to be a full month” എന്നും പറയുന്നു.",
        "ഏത് മാസം എന്ന് വാചകം വ്യക്തമാക്കുന്നില്ല. ഒരു വ്യാഖ്യാനത്തിൽ കാലയളവ് തൊടുന്ന എല്ലാ കലണ്ടർ മാസങ്ങളും എണ്ണും: 31 മേയ്-ന് പിടിക്കേണ്ടത് 1 ജൂണിന് പിടിച്ചാൽ 2 മാസം. മറ്റൊന്നിൽ തുടക്ക തീയതി മുതൽ മാസങ്ങൾ എണ്ണും: 31 മേയ് മുതൽ 1 ജൂൺ വരെ 1 മാസം. നിങ്ങൾ മറ്റൊന്ന് തിരഞ്ഞെടുക്കാത്തിടത്തോളം ഈ പേജ് കലണ്ടർ മാസങ്ങൾ എടുക്കുന്നു, മറ്റേ വ്യാഖ്യാനത്തിന്റെ ഫലവും കാണിക്കുന്നു. നിങ്ങളുടെ അക്കൗണ്ടന്റുമായോ TRACES-ലെ ഡിഫോൾട്ട് സംഗ്രഹവുമായോ ഒത്തുനോക്കുക.",
        "റൗണ്ടിംഗ്: ചട്ടം 269(c) “payable by the assessee” പലിശയ്ക്കായി തുക ₹100-ന്റെ ഗുണിതത്തിലേക്ക് താഴ്ത്തുന്നു. TDS പ്രോസസ്സിംഗ് ഇത് പണം നൽകുന്നയാൾക്ക് ബാധകമാക്കുമോ എന്ന് ഉറപ്പില്ല, അതിനാൽ പേജ് മുഴുവൻ തുകയിൽ കണക്കാക്കുകയും വ്യത്യാസമുണ്ടെങ്കിൽ റൗണ്ട് ചെയ്ത തുക കുറിപ്പിൽ കാണിക്കുകയും ചെയ്യുന്നു.",
        "സ്റ്റേറ്റ്മെന്റ് വൈകി ഫയൽ ചെയ്താൽ അസസ്സിംഗ് ഓഫീസർ (Assessing Officer) ₹10,000 മുതൽ ₹1,00,000 വരെ പിഴയും ചുമത്തിയേക്കാം (സെക്ഷൻ 461, പഴയ 271H); TDS, ഫീസ്, പലിശ എന്നിവ അടച്ച് അവസാന തീയതി കഴിഞ്ഞ് ഒരു മാസത്തിനുള്ളിൽ സ്റ്റേറ്റ്മെന്റ് ഫയൽ ചെയ്താൽ കാലതാമസത്തിന് പിഴയില്ല.",
        "1 ഏപ്രിൽ 2026-ന് മുമ്പ് ബാധകമായ TDS-ന് (പേയ്മെന്റോ ക്രെഡിറ്റോ, ഏതാണോ ആദ്യം, 31 മാർച്ച് 2026-നോ അതിന് മുമ്പോ) 1961-ലെ നിയമം ബാധകമാണ് (സെക്ഷൻ 201(1A), 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "തൊട്ട കലണ്ടർ മാസങ്ങൾ", "months from the start date": "തുടക്ക തീയതി മുതലുള്ള മാസങ്ങൾ",
    "calendar months": "കലണ്ടർ മാസങ്ങൾ", "months counted from the start date": "തുടക്ക തീയതി മുതൽ എണ്ണിയ മാസങ്ങൾ",
    "for deducting late": "വൈകി പിടിച്ചതിന്", "for not deducting": "പിടിക്കാത്തതിന്", "for depositing late": "വൈകി അടച്ചതിന്",
    "late fee": "ലേറ്റ് ഫീസ്",
    ", the date you deducted it": ", നിങ്ങൾ പിടിച്ച തീയതി", ", the date you deposited it": ", നിങ്ങൾ അടച്ച തീയതി",
    ", the date of the payee’s return (398(3)(c))": ", പണം ലഭിച്ചയാളുടെ റിട്ടേൺ തീയതി (398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS തുക",
    "The tax that should have been deducted on this payment": "ഈ പേയ്മെന്റിൽ പിടിക്കേണ്ടിയിരുന്ന നികുതി",
    "Date it should have been deducted": "പിടിക്കേണ്ടിയിരുന്ന തീയതി",
    "The date you paid or credited the amount, whichever came first": "നിങ്ങൾ തുക നൽകിയതോ ക്രെഡിറ്റ് ചെയ്തതോ ആയ തീയതി, ഏതാണോ ആദ്യം",
    "Did you deduct it?": "നിങ്ങൾ അത് പിടിച്ചോ?", "Yes, late": "ഉവ്വ്, വൈകി", "Yes, on time": "ഉവ്വ്, സമയത്ത്", "No, not deducted": "ഇല്ല, പിടിച്ചില്ല",
    "Date you actually deducted it": "നിങ്ങൾ യഥാർത്ഥത്തിൽ പിടിച്ച തീയതി", "Only if you deducted it late": "വൈകി പിടിച്ചെങ്കിൽ മാത്രം",
    "Date you deposited it": "നിങ്ങൾ അടച്ച തീയതി", "Or the day you plan to deposit it": "അല്ലെങ്കിൽ അടയ്ക്കാൻ ഉദ്ദേശിക്കുന്ന ദിവസം",
    "The statement": "സ്റ്റേറ്റ്മെന്റ്", "Statement or return": "സ്റ്റേറ്റ്മെന്റ് അല്ലെങ്കിൽ റിട്ടേൺ",
    "This also sets the deposit due date": "ഇത് അടവിന്റെ അവസാന തീയതിയും നിശ്ചയിക്കുന്നു",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ത്രൈമാസ സ്റ്റേറ്റ്മെന്റ്, റസിഡന്റുകൾക്കുള്ള പേയ്മെന്റുകൾ (പഴയ 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ത്രൈമാസ സ്റ്റേറ്റ്മെന്റ്, ശമ്പളം (പഴയ 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ത്രൈമാസ സ്റ്റേറ്റ്മെന്റ്, നോൺ-റസിഡന്റുകൾക്കുള്ള പേയ്മെന്റുകൾ (പഴയ 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: ചലാൻ-കം-സ്റ്റേറ്റ്മെന്റ്, വ്യക്തി നൽകുന്ന വാടക അല്ലെങ്കിൽ വാങ്ങുന്ന വസ്തു, 194M പേയ്മെന്റുകൾ, ക്രിപ്റ്റോ",
    "Due date of the statement": "സ്റ്റേറ്റ്മെന്റിന്റെ അവസാന തീയതി",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ശൂന്യമെങ്കിൽ: പിടിച്ച ത്രൈമാസത്തിനോ മാസത്തിനോ ചട്ടങ്ങൾ പ്രകാരം കണക്കാക്കും",
    "Date you filed it": "നിങ്ങൾ ഫയൽ ചെയ്ത തീയതി",
    "Or the day you plan to file it. Blank: no late fee is worked out": "അല്ലെങ്കിൽ ഫയൽ ചെയ്യാൻ ഉദ്ദേശിക്കുന്ന ദിവസം. ശൂന്യമെങ്കിൽ: ലേറ്റ് ഫീസ് കണക്കാക്കില്ല",
    "TDS in the whole statement": "മുഴുവൻ സ്റ്റേറ്റ്മെന്റിലെയും TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ഫീസ് ഇതിൽ കൂടില്ല. ശൂന്യമെങ്കിൽ: മുകളിലെ TDS തുക",
    "Counting months, and the payee’s own return": "മാസങ്ങൾ എണ്ണൽ, പണം ലഭിച്ചയാളുടെ സ്വന്തം റിട്ടേൺ",
    "Count part of a month as": "മാസത്തിന്റെ ഭാഗം എണ്ണേണ്ടത്",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "നിയമം “every month or part of a month” എന്ന് പറയുന്നു, പക്ഷേ ഏതുതരം മാസം എന്ന് പറയുന്നില്ല. കലണ്ടർ മാസങ്ങൾ തുല്യമോ കൂടുതലോ നൽകും.",
    "Each calendar month touched": "തൊട്ട ഓരോ കലണ്ടർ മാസവും", "Months from the start date": "തുടക്ക തീയതി മുതലുള്ള മാസങ്ങൾ",
    "Payee filed their return on": "പണം ലഭിച്ചയാൾ റിട്ടേൺ ഫയൽ ചെയ്തത്",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "നിങ്ങൾ പിടിക്കാതിരിക്കുകയും, പണം ലഭിച്ചയാൾ ഫയൽ ചെയ്ത് ഈ വരുമാനം കണക്കിലെടുത്ത് നികുതി അടയ്ക്കുകയും, ഒരു അക്കൗണ്ടന്റ് Form 149-ൽ സാക്ഷ്യപ്പെടുത്തുകയും ചെയ്താൽ മാത്രം",
    "Interest and fee on this TDS": "ഈ TDS-നുള്ള പലിശയും ഫീസും",
    "Keep a TDS ledger for the year": "വർഷത്തേക്ക് ഒരു TDS ലെഡ്ജർ സൂക്ഷിക്കുക", "Check the TDS rate and limit": "TDS നിരക്കും പരിധിയും പരിശോധിക്കുക",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "നിരക്കുകൾ ലോഡ് ആയില്ല. പേജ് റീലോഡ് ചെയ്യുക.",
    "Enter the TDS amount and the date it should have been deducted.": "TDS തുകയും പിടിക്കേണ്ടിയിരുന്ന തീയതിയും നൽകുക.",
    "The TDS amount can’t be below zero.": "TDS തുക പൂജ്യത്തിൽ താഴെയാകാനാവില്ല.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS പിടിക്കേണ്ടിയിരുന്ന തീയതി നൽകുക: നിങ്ങൾ തുക നൽകിയതോ ക്രെഡിറ്റ് ചെയ്തതോ ആയ തീയതി, ഏതാണോ ആദ്യം.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "നിങ്ങൾ യഥാർത്ഥത്തിൽ TDS പിടിച്ച തീയതി നൽകുക, അല്ലെങ്കിൽ “ഉവ്വ്, സമയത്ത്” അല്ലെങ്കിൽ “ഇല്ല, പിടിച്ചില്ല” തിരഞ്ഞെടുക്കുക.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "പിടിച്ച തീയതി പിടിക്കേണ്ടിയിരുന്ന തീയതിക്ക് മുമ്പാകാനാവില്ല. നേരത്തെ പിടിച്ചെങ്കിൽ “ഉവ്വ്, സമയത്ത്” തിരഞ്ഞെടുക്കുക.",
    "Enter the date you deposited the TDS, or the day you plan to.": "നിങ്ങൾ TDS അടച്ച തീയതിയോ അടയ്ക്കാൻ ഉദ്ദേശിക്കുന്ന ദിവസമോ നൽകുക.",
    "The deposit date can’t be before the date you deducted the TDS.": "അടച്ച തീയതി TDS പിടിച്ച തീയതിക്ക് മുമ്പാകാനാവില്ല.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "അടച്ച തീയതി TDS പിടിക്കേണ്ടിയിരുന്ന തീയതിക്ക് മുമ്പാകാനാവില്ല.",
    "No interest or fee <em>on these dates</em>": "<em>ഈ തീയതികളിൽ</em> പലിശയോ ഫീസോ ഇല്ല",
    "No interest or fee on these dates": "ഈ തീയതികളിൽ പലിശയോ ഫീസോ ഇല്ല",
    "No interest or fee on these dates.": "ഈ തീയതികളിൽ പലിശയോ ഫീസോ ഇല്ല.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS സമയത്ത് പിടിച്ച് അടച്ചു, സ്റ്റേറ്റ്മെന്റ് അവസാന തീയതിക്കകം ഫയൽ ചെയ്തു.",
    "TDS deducted and deposited on time.": "TDS സമയത്ത് പിടിച്ച് അടച്ചു.",
    "Late statement fee": "വൈകിയ സ്റ്റേറ്റ്മെന്റിനുള്ള ഫീസ്", "Days late": "വൈകിയ ദിവസങ്ങൾ", "Not entered": "നൽകിയിട്ടില്ല",
    "Deposit was due by": "അടയ്ക്കേണ്ടിയിരുന്നത്", "Statement was due by": "സ്റ്റേറ്റ്മെന്റ് ഫയൽ ചെയ്യേണ്ടിയിരുന്നത്",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "സ്റ്റേറ്റ്മെന്റ് ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് പലിശ അടയ്ക്കുക (സെക്ഷൻ 398(3)(b)). ലേറ്റ് ഫീസ് കാണാൻ ഫയൽ ചെയ്ത തീയതി ചേർക്കുക.",
    "Should have been deducted on": "പിടിക്കേണ്ടിയിരുന്നത്", "The date of payment or credit, whichever came first": "പേയ്മെന്റിന്റെയോ ക്രെഡിറ്റിന്റെയോ തീയതി, ഏതാണോ ആദ്യം",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "വൈകി പിടിച്ചതിനുള്ള പലിശ, 398(3)(a)(i), പഴയ 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "പിടിക്കാത്തതിനുള്ള പലിശ, 398(3)(a)(i), പഴയ 201(1A)",
    "Deducted on time, so nothing is charged": "സമയത്ത് പിടിച്ചു, അതിനാൽ ഒന്നും ഈടാക്കില്ല",
    "Deposit due date": "അടവിന്റെ അവസാന തീയതി",
    "The 7th of the next month after you deducted it (rule 218)": "നിങ്ങൾ പിടിച്ചതിന്റെ അടുത്ത മാസം 7-ാം തീയതി (ചട്ടം 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS ബാധകമായതിന്റെ അടുത്ത മാസം 7-ാം തീയതി (ചട്ടം 218)",
    "30 April, for March after you deducted it (rule 218)": "30 ഏപ്രിൽ, നിങ്ങൾ മാർച്ചിൽ പിടിച്ചതിന് (ചട്ടം 218)",
    "30 April, for March after the TDS fell due (rule 218)": "30 ഏപ്രിൽ, TDS മാർച്ചിൽ ബാധകമായതിന് (ചട്ടം 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "നിങ്ങൾ പിടിച്ച മാസം അവസാനിച്ച് 30 ദിവസം (ചട്ടം 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS ബാധകമായ മാസം അവസാനിച്ച് 30 ദിവസം (ചട്ടം 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "വൈകി അടച്ചതിനുള്ള പലിശ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "വൈകി അടച്ചതിനുള്ള പലിശ, 398(3)(a)(ii), പഴയ 201(1A)",
    "Nothing was deducted, so this part does not apply": "ഒന്നും പിടിച്ചില്ല, അതിനാൽ ഈ ഭാഗം ബാധകമല്ല",
    "Statement due date": "സ്റ്റേറ്റ്മെന്റിന്റെ അവസാന തീയതി",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: മാസം അവസാനിച്ച് 30 ദിവസം (ചട്ടം 219(5))",
    "Late fee, section 427, old 234E": "ലേറ്റ് ഫീസ്, സെക്ഷൻ 427, പഴയ 234E",
    "Enter the date you filed or plan to file to work it out": "കണക്കാക്കാൻ ഫയൽ ചെയ്ത തീയതിയോ ഫയൽ ചെയ്യാൻ ഉദ്ദേശിക്കുന്ന തീയതിയോ നൽകുക",
    "Interest and fee in all": "ആകെ പലിശയും ഫീസും",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "നിങ്ങളെ മുടക്കക്കാരനായി കണക്കാക്കാത്തപ്പോൾ മാത്രമേ 1% പണം ലഭിച്ചയാളുടെ റിട്ടേൺ വരെ കണക്കാക്കൂ: പണം ലഭിച്ചയാൾ വരുമാനം ഉൾപ്പെടുത്തി, നികുതി അടച്ചു, ഒരു അക്കൗണ്ടന്റ് Form 149-ൽ സാക്ഷ്യപ്പെടുത്തി (സെക്ഷൻ 398(2)).",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "നിയമം 1% നികുതി “പിടിക്കുന്ന” തീയതി വരെ കണക്കാക്കുന്നു. ഒരിക്കലും പിടിക്കാത്തിടത്ത് നിങ്ങൾ അടയ്ക്കുന്ന തീയതി വരെ ഞങ്ങൾ എണ്ണുന്നു. ഈ വ്യാഖ്യാനം സ്ഥിരീകരിച്ചിട്ടില്ല; പണം ലഭിച്ചയാൾ ഫയൽ ചെയ്ത് അടച്ചിട്ടുണ്ടെങ്കിൽ, അവരുടെ റിട്ടേണിനുള്ള ഐച്ഛിക കള്ളി കാണുക.",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "സ്റ്റേറ്റ്മെന്റിന്റെ തീയതി TDS ബാധകമായ മാസം അനുസരിച്ചാണ്. അതിനുള്ള നിങ്ങളുടെ സ്റ്റേറ്റ്മെന്റിന് മറ്റൊരു തീയതിയായിരുന്നെങ്കിൽ അത് നൽകുക.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "പലിശയും ഫീസും: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. മാസങ്ങൾ $2 ആയി എണ്ണി."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "വൈകി പിടിച്ചത്, മാസം $1"),
    (r"^Depositing late, " + RATE + r" a month$", "വൈകി അടച്ചത്, മാസം $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>പിഴ സാധ്യത.</b> $1 കഴിഞ്ഞ് ഒരു മാസത്തിലേറെ കഴിഞ്ഞാണ് ഫയൽ ചെയ്തത്, അതിനാൽ അസസ്സിംഗ് ഓഫീസർ $2 മുതൽ $3 വരെ പിഴയും ചുമത്തിയേക്കാം (സെക്ഷൻ 461, പഴയ 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് TDS, ഫീസ്, പലിശ എന്നിവ അടച്ച് $1-നകം ഫയൽ ചെയ്താൽ <b>കാലതാമസത്തിന് പിഴയില്ല</b> (സെക്ഷൻ 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 മുതൽ $2 വരെ$3: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1-ന് അടച്ചു, അവസാന തീയതിക്കകം, അതിനാൽ ഒന്നും ഈടാക്കില്ല"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1-ന് അടച്ചു, അവസാന തീയതിക്ക് ശേഷം, അതിനാൽ പിടിച്ച തീയതിയായ $2 മുതൽ പലിശ: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ത്രൈമാസത്തിന്റെ അവസാന തീയതി (ചട്ടം 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1-ന് ഫയൽ ചെയ്തു, അവസാന തീയതിക്കകം, അതിനാൽ ഫീസില്ല"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 മുതൽ $2 വരെ: $3 × $4 = $5, പിടിക്കേണ്ട നികുതിയായ $6-ൽ പരിമിതപ്പെടുത്തി"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 മുതൽ $2 വരെ: $3 × $4 = $5, $6 എന്ന പരിധിക്ക് താഴെ"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>എണ്ണുന്നതിന്റെ മറ്റേ രീതി.</b> $1 ഉപയോഗിച്ചാൽ പലിശ $3-ന് പകരം $2 ($4), ആകെ $5. നിയമം ഏത് മാസമാണ് ഉദ്ദേശിക്കുന്നതെന്ന് പറയുന്നില്ല."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 നിരക്കിൽ $1, $4 നിരക്കിൽ $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 നിരക്കിൽ $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS ആദ്യം $1-ലേക്ക് താഴ്ത്തി റൗണ്ട് ചെയ്താൽ (ചട്ടം 269(c), TDS പലിശയ്ക്ക് സ്ഥിരീകരിച്ചിട്ടില്ല), പലിശ $2 ആണ്."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "അടവിന്റെയും സ്റ്റേറ്റ്മെന്റിന്റെയും തീയതികൾ നിങ്ങൾ പിടിച്ച മാസമായ $1 അനുസരിച്ചാണ്. ആ പേയ്മെന്റിനുള്ള നിങ്ങളുടെ സ്റ്റേറ്റ്മെന്റിന് മറ്റൊരു തീയതിയായിരുന്നെങ്കിൽ അത് നൽകുക."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "മുഴുവൻ സ്റ്റേറ്റ്മെന്റിലെയും TDS ഈ TDS-നേക്കാൾ കുറവാകാനാവില്ല, അതിനാൽ പരിധി $1 ആണ്."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ഇത് ആദായനികുതി നിയമം, 2025 പ്രകാരം, $1 മുതൽ ബാധകമായ TDS-നാണ്. പേയ്മെന്റോ ക്രെഡിറ്റോ 31 മാർച്ച് 2026-നോ അതിന് മുമ്പോ ആയിരുന്നെങ്കിൽ 1961-ലെ നിയമം ബാധകമാണ് (സെക്ഷൻ 201(1A), 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS വൈകിയതിനുള്ള പലിശയും ഫീസും: $1 (വൈകി പിടിച്ചതിന് $2, വൈകി അടച്ചതിന് $3, ലേറ്റ് ഫീസ് $4). TaxBachat-ൽ കണക്കാക്കിയത്; ഉപദേശമല്ല."),
]
