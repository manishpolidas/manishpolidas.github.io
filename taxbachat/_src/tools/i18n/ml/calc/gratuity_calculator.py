"""Malayalam page ml/gratuity-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, with its taxbox() fields), static/t/leave-gratuity.js with t/leave-lib.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, U as _U, EM as _EM, EM2 as _EM2

Y = C.TAX_YEAR
_CO = "നിങ്ങളുടെ തൊഴിലുടമ TDS മറ്റൊരു രീതിയിൽ പിടിച്ചേക്കാം."

PAGE = dict(
    name="ഗ്രാറ്റുവിറ്റി കാൽക്കുലേറ്റർ",
    title=f"ഗ്രാറ്റുവിറ്റി കാൽക്കുലേറ്റർ മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="ജോലിയിൽ ചേർന്ന തീയതി, അവസാന പ്രവൃത്തി ദിവസം, ശമ്പളം എന്നിവ നൽകുക: നിങ്ങളുടെ ഗ്രാറ്റുവിറ്റി എത്ര, അതിൽ എത്ര നികുതിയില്ലാത്തതാണ്, ബാക്കിക്ക് എത്ര നികുതി വരും.",
    blurb="ജോലി വിടുമ്പോൾ ലഭിക്കുന്ന ഗ്രാറ്റുവിറ്റി, അതിന്റെ നികുതിയില്ലാത്ത ഭാഗം, ബാക്കിക്കുള്ള നികുതി.",
    h1="ഗ്രാറ്റുവിറ്റി കാൽക്കുലേറ്റർ",
    lede="ജോലിയിൽ ചേർന്ന തീയതി, അവസാന പ്രവൃത്തി ദിവസം, ശമ്പളം എന്നിവ നൽകി, നിങ്ങളുടെ ഗ്രാറ്റുവിറ്റി എത്രയായിരിക്കണം, നിങ്ങൾ അതിന് അർഹരായോ, അതിൽ എത്ര നികുതിയില്ലാത്തതാണ്, ബാക്കിക്ക് എത്ര നികുതി വരും എന്നിവ കാണുക.",
    small=f"നികുതി {Y}-ലേതാണ്; ഗ്രാറ്റുവിറ്റിയുടെ നികുതി ബാധകമായ ഭാഗം നിങ്ങൾ നൽകിയ ശമ്പളത്തിന് മുകളിൽ ശമ്പളമായി ചേർത്തിരിക്കുന്നു. നികുതിയില്ലാത്ത പരിധി അടിസ്ഥാന ശമ്പളത്തിൽ നിന്നും " "ക്ഷാമബത്തയിൽ (DA) നിന്നുമാണ് കണക്കാക്കുന്നത്. നിയമപരമായ തുക തൊഴിൽ കോഡുകളിലെ (labour codes) വേതനത്തിൽ നിന്നാണ്, അത് കൂടുതലാകാം. " + SHORT,
    secs=[("ഗ്രാറ്റുവിറ്റി എങ്ങനെ കണക്കാക്കുന്നു", [
        "ജോലിയിൽ ചേർന്ന തീയതി മുതൽ അവസാന പ്രവൃത്തി ദിവസം വരെയുള്ള സേവനം എണ്ണുക. ആറ് മാസത്തിൽ കൂടുതലുള്ള ഭാഗിക വർഷം മുഴുവൻ വർഷമായി കണക്കാക്കും; ആറ് മാസമോ അതിൽ കുറവോ ഒഴിവാക്കും.",
        "അവസാന മാസത്തെ വേതനം: അടിസ്ഥാന ശമ്പളവും ക്ഷാമബത്തയും (DA). തൊഴിൽ കോഡുകൾ പ്രകാരം, മറ്റ് അലവൻസുകൾ (HRA, സ്പെഷ്യൽ അലവൻസ് തുടങ്ങിയവ) ആകെ ശമ്പളത്തിന്റെ പകുതിയിൽ കൂടുതലാണെങ്കിൽ, അധികഭാഗം വേതനത്തിലേക്ക് തിരികെ ചേർക്കും, അങ്ങനെ വേതനം ആകെ ശമ്പളത്തിന്റെ 50%-ൽ കുറയില്ല.",
        "സൂത്രവാക്യം: ഓരോ വർഷത്തിനും 15 ദിവസത്തെ വേതനം, അതായത് മാസ വേതനം × 15 ÷ 26 × സേവന വർഷങ്ങൾ. 26 എന്നത് ഒരു മാസത്തെ പ്രവൃത്തി ദിവസങ്ങളാണ്.",
        "നിയമപരമായ പരമാവധി ₹20 ലക്ഷമാണ്. തൊഴിലുടമയ്ക്ക് സ്വമേധയാ കൂടുതൽ നൽകാം, പക്ഷേ കരിയറിൽ മൊത്തം ₹20 ലക്ഷത്തിന് മുകളിൽ നികുതി ഇളവില്ല."]),
          ("ആർക്കാണ് അർഹത", [
        "മിക്കവർക്കും തുടർച്ചയായ അഞ്ച് വർഷത്തെ സേവനം, നിങ്ങൾ രാജിവയ്ക്കുമ്പോഴോ വിരമിക്കുമ്പോഴോ പിരിച്ചുവിടപ്പെടുമ്പോഴോ.",
        "നിശ്ചിത കാലാവധി (fixed-term) ജീവനക്കാർക്ക് ഒരു വർഷത്തിന് ശേഷം അർഹതയുണ്ട്: സാമൂഹിക സുരക്ഷാ കോഡ്, 2020 (21 നവംബർ 2025 മുതൽ പ്രാബല്യത്തിൽ) ചെയ്ത സേവനത്തിന്റെ അനുപാതത്തിൽ ഗ്രാറ്റുവിറ്റി നൽകുന്നു.",
        "മരണത്തിനോ അംഗവൈകല്യത്തിനോ കുറഞ്ഞ സേവന കാലം ആവശ്യമില്ല: ഗ്രാറ്റുവിറ്റി നിങ്ങൾക്കോ നിങ്ങളുടെ നോമിനിക്കോ (nominee) ലഭിക്കും.",
        "ഗുരുതരമായ ദുർനടപ്പിന് പിരിച്ചുവിട്ടാൽ ഗ്രാറ്റുവിറ്റി കുറയ്ക്കുകയോ തടഞ്ഞുവയ്ക്കുകയോ ചെയ്യാം. ഇതൊരു നിയമപ്രശ്നമാണ്; ഒരു അഭിഭാഷകനോട് ചോദിക്കുക."]),
          ("നികുതി എങ്ങനെ ബാധകമാകുന്നു", [
        "സർക്കാർ ജീവനക്കാർ: ഗ്രാറ്റുവിറ്റി മുഴുവൻ നികുതിയില്ലാത്തത്.",
        "ഗ്രാറ്റുവിറ്റി നിയമത്തിന്റെ പരിധിയിലുള്ള സ്വകാര്യ തൊഴിലുടമ: ഈ മൂന്നിൽ ഏറ്റവും കുറഞ്ഞത് നികുതിയില്ലാത്തതാണ്: ₹20 ലക്ഷം (കരിയറിൽ മൊത്തം), 15 ÷ 26 × അവസാന മാസത്തെ അടിസ്ഥാന ശമ്പളവും DA-യും × വർഷങ്ങൾ, നിങ്ങൾക്ക് ലഭിച്ച തുക.",
        "പരിധിക്ക് പുറത്തുള്ള സ്വകാര്യ തൊഴിലുടമ: ₹20 ലക്ഷം, കഴിഞ്ഞ 10 മാസത്തെ ശരാശരി അടിസ്ഥാന ശമ്പളത്തിന്റെയും DA-യുടെയും പകുതി × പൂർത്തിയാക്കിയ വർഷങ്ങൾ, ലഭിച്ച തുക എന്നിവയിൽ ഏറ്റവും കുറഞ്ഞത്.",
        "നികുതിയില്ലാത്ത ഭാഗം ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 19 (പഴയ സെക്ഷൻ 10(10)) പ്രകാരം രണ്ട് രീതിയിലും ശമ്പളത്തിൽ നിന്ന് കുറയ്ക്കും. ബാക്കി നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ ശമ്പളം പോലെ നികുതി ബാധകം. ജോലിയിലിരിക്കെ ലഭിക്കുന്ന ഗ്രാറ്റുവിറ്റിക്ക് മുഴുവനും നികുതി ബാധകം."])])

W = {}

E = {
    # gratuity-calculator: the form (tools/leaving.py, with its taxbox() fields)
    "Your job": "നിങ്ങളുടെ ജോലി",
    "Who is your employer": "നിങ്ങളുടെ തൊഴിലുടമ ആര്",
    "Shops, factories, mines, plantations, ports, railways and most establishments with 10 or more staff are covered. If unsure, choose the first.":
        "കടകൾ, ഫാക്ടറികൾ, ഖനികൾ, തോട്ടങ്ങൾ, തുറമുഖങ്ങൾ, റെയിൽവേ, 10-ഓ അതിൽ കൂടുതലോ ജീവനക്കാരുള്ള മിക്ക സ്ഥാപനങ്ങളും പരിധിയിൽ വരും. ഉറപ്പില്ലെങ്കിൽ ആദ്യത്തേത് തിരഞ്ഞെടുക്കുക.",
    "A private employer covered by the gratuity law": "ഗ്രാറ്റുവിറ്റി നിയമത്തിന്റെ പരിധിയിലുള്ള സ്വകാര്യ തൊഴിലുടമ",
    "A private employer not covered by it": "അതിന്റെ പരിധിയിൽ ഇല്ലാത്ത സ്വകാര്യ തൊഴിലുടമ",
    "Government (central, state or local body)": "സർക്കാർ (കേന്ദ്രം, സംസ്ഥാനം അല്ലെങ്കിൽ തദ്ദേശ സ്ഥാപനം)",
    "How your service ends": "നിങ്ങളുടെ സേവനം അവസാനിക്കുന്നത് എങ്ങനെ",
    "If you are still working, only the gratuity paid is needed, under What you actually received.":
        "നിങ്ങൾ ഇപ്പോഴും ജോലി ചെയ്യുന്നുവെങ്കിൽ, ‘ലഭിച്ച തുകയും മുൻ ഗ്രാറ്റുവിറ്റിയും’ എന്ന ഭാഗത്ത് അടച്ച ഗ്രാറ്റുവിറ്റി മാത്രം മതി.",
    "Resignation, retirement or termination": "രാജി, വിരമിക്കൽ അല്ലെങ്കിൽ പിരിച്ചുവിടൽ",
    "A fixed-term contract ends": "നിശ്ചിത കാലാവധി കരാർ അവസാനിക്കുന്നു",
    "Death or disablement": "മരണം അല്ലെങ്കിൽ അംഗവൈകല്യം",
    "Still working (paid during the job)": "ഇപ്പോഴും ജോലിയിൽ (ജോലിയിലിരിക്കെ ലഭിച്ചത്)",
    "Date you joined": "ജോലിയിൽ ചേർന്ന തീയതി",
    "Your last working day": "നിങ്ങളുടെ അവസാന പ്രവൃത്തി ദിവസം",
    "The gratuity runs to the end of this day": "ഗ്രാറ്റുവിറ്റി ഈ ദിവസത്തിന്റെ അവസാനം വരെ കണക്കാക്കും",
    "Your pay each month": "നിങ്ങളുടെ മാസ ശമ്പളം",
    "Per month, in the last month you were paid": "മാസത്തിൽ, ശമ്പളം ലഭിച്ച അവസാന മാസത്തിൽ",
    "Dearness allowance": "ക്ഷാമബത്ത",
    "Per month, if your pay has it": "മാസത്തിൽ, നിങ്ങളുടെ ശമ്പളത്തിൽ ഉണ്ടെങ്കിൽ",
    "Total monthly pay, all allowances included": "ആകെ മാസ ശമ്പളം, എല്ലാ അലവൻസുകളും ഉൾപ്പെടെ",
    "Basic, DA, HRA, special allowance, employer PF and the rest, before any deductions. Used for the 50% rule below.":
        "അടിസ്ഥാന ശമ്പളം, DA, HRA, സ്പെഷ്യൽ അലവൻസ്, തൊഴിലുടമയുടെ PF തുടങ്ങിയവ, ഒരു കിഴിവിനും മുമ്പ്. താഴെയുള്ള 50% നിയമത്തിന് ഉപയോഗിക്കും.",
    "Apply the 50% rule of the labour codes": "തൊഴിൽ കോഡുകളിലെ 50% നിയമം ബാധകമാക്കുക",
    "Under the codes, basic and DA must make up at least half of your total pay when working out gratuity. Untick to use basic and DA alone.":
        "കോഡുകൾ പ്രകാരം ഗ്രാറ്റുവിറ്റി കണക്കാക്കുമ്പോൾ അടിസ്ഥാന ശമ്പളവും DA-യും ആകെ ശമ്പളത്തിന്റെ പകുതിയെങ്കിലും ആയിരിക്കണം. അടിസ്ഥാന ശമ്പളവും DA-യും മാത്രം ഉപയോഗിക്കാൻ ടിക്ക് മാറ്റുക.",
    "Average monthly basic and DA of the last 10 months": "കഴിഞ്ഞ 10 മാസത്തെ ശരാശരി മാസ അടിസ്ഥാന ശമ്പളവും DA-യും",
    "Only for employers not covered by the law. Leave blank to use this month’s basic and DA.":
        "നിയമത്തിന്റെ പരിധിയിൽ ഇല്ലാത്ത തൊഴിലുടമകൾക്ക് മാത്രം. ഈ മാസത്തെ അടിസ്ഥാന ശമ്പളവും DA-യും ഉപയോഗിക്കാൻ ശൂന്യമായി വിടുക.",
    "What you actually received, and earlier gratuity": "ലഭിച്ച തുകയും മുൻ ഗ്രാറ്റുവിറ്റിയും",
    "Gratuity your employer paid or offered": "തൊഴിലുടമ നൽകിയതോ വാഗ്ദാനം ചെയ്തതോ ആയ ഗ്രാറ്റുവിറ്റി",
    "Leave blank to use the amount worked out here. Government staff must enter it.":
        "ഇവിടെ കണക്കാക്കിയ തുക ഉപയോഗിക്കാൻ ശൂന്യമായി വിടുക. സർക്കാർ ജീവനക്കാർ ഇത് നൽകണം.",
    "Gratuity already treated as tax-free earlier in your career": "കരിയറിൽ മുമ്പ് നികുതിയില്ലാത്തതായി കണക്കാക്കിയ ഗ്രാറ്റുവിറ്റി",
    "From earlier employers. The ₹20 lakh limit is for your whole career.": "മുൻ തൊഴിലുടമകളിൽ നിന്ന്. ₹20 ലക്ഷം പരിധി നിങ്ങളുടെ മുഴുവൻ കരിയറിനുമാണ്.",
    "Your tax this year": "ഈ വർഷത്തെ നിങ്ങളുടെ നികുതി",
    "Your other salary this year": "ഈ വർഷത്തെ നിങ്ങളുടെ മറ്റ് ശമ്പളം",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the gratuity. Include pay for the months you already worked.":
        "ഈ നികുതി വർഷം എല്ലാ തൊഴിലുടമകളിൽ നിന്നുമുള്ള മൊത്ത ശമ്പളം, സ്റ്റാൻഡേർഡ് ഡിഡക്ഷന് മുമ്പ്, ഗ്രാറ്റുവിറ്റി ഒഴികെ. ഇതിനകം ജോലി ചെയ്ത മാസങ്ങളിലെ ശമ്പളവും ഉൾപ്പെടുത്തുക.",
    "Over 60 or 80 changes the old regime only": "60-ഓ 80-ഓ കടന്നാൽ പഴയ രീതി മാത്രം മാറും",
    "Other income and deductions": "മറ്റ് വരുമാനവും കിഴിവുകളും",
    "Interest, rent after 30%, and so on": "പലിശ, 30% കഴിഞ്ഞുള്ള വാടക തുടങ്ങിയവ",
    "Deductions in the old regime": "പഴയ രീതിയിലെ കിഴിവുകൾ",
    "80C, 80D and the rest; ignored in the new regime": "80C, 80D തുടങ്ങിയവ; പുതിയ രീതിയിൽ കണക്കാക്കില്ല",
    "80C, 80D and the rest (now sections 123 to 154); ignored in the new regime": "80C, 80D തുടങ്ങിയവ (ഇപ്പോൾ സെക്ഷൻ 123 മുതൽ 154 വരെ); പുതിയ രീതിയിൽ കണക്കാക്കില്ല",  # R62 section numbers: add-only
    "Work out your full and final settlement": "നിങ്ങളുടെ ഫുൾ ആൻഡ് ഫൈനൽ സെറ്റിൽമെന്റ് കണക്കാക്കുക",
    "Leave encashment calculator": "ലീവ് എൻകാഷ്മെന്റ് കാൽക്കുലേറ്റർ",
    # gratuity-calculator: what static/t/leave-gratuity.js writes
    "Enter your joining date and last day to see your gratuity.": "ഗ്രാറ്റുവിറ്റി കാണാൻ ജോലിയിൽ ചേർന്ന തീയതിയും അവസാന ദിവസവും നൽകുക.",
    "Enter the date you joined and your last working day.": "ജോലിയിൽ ചേർന്ന തീയതിയും അവസാന പ്രവൃത്തി ദിവസവും നൽകുക.",
    "Now enter your last working day to see your gratuity.": "ഇനി ഗ്രാറ്റുവിറ്റി കാണാൻ അവസാന പ്രവൃത്തി ദിവസം നൽകുക.",
    "Your last working day must be on or after the day you joined.": "അവസാന പ്രവൃത്തി ദിവസം ജോലിയിൽ ചേർന്ന ദിവസമോ അതിന് ശേഷമോ ആയിരിക്കണം.",
    "Enter your monthly basic pay.": "നിങ്ങളുടെ മാസ അടിസ്ഥാന ശമ്പളം നൽകുക.",
    "Enter the gratuity you were paid while still in the job, under What you actually received.":
        "ജോലിയിലിരിക്കെ ലഭിച്ച ഗ്രാറ്റുവിറ്റി ‘ലഭിച്ച തുകയും മുൻ ഗ്രാറ്റുവിറ്റിയും’ എന്ന ഭാഗത്ത് നൽകുക.",
    "Enter the gratuity you were paid. Government gratuity follows your service rules, so this page can’t work it out.":
        "നിങ്ങൾക്ക് ലഭിച്ച ഗ്രാറ്റുവിറ്റി നൽകുക. സർക്കാർ ഗ്രാറ്റുവിറ്റി നിങ്ങളുടെ സേവന ചട്ടങ്ങൾ അനുസരിച്ചാണ്, അതിനാൽ ഈ പേജിന് അത് കണക്കാക്കാനാവില്ല.",
    "Gratuity paid": "നൽകിയ ഗ്രാറ്റുവിറ്റി", "Gratuity received": "ലഭിച്ച ഗ്രാറ്റുവിറ്റി",
    "Tax-free": "നികുതിയില്ലാത്തത്", "Taxable": "നികുതി ബാധകം", "Extra tax this year": "ഈ വർഷത്തെ അധിക നികുതി", "You keep": "നിങ്ങൾക്ക് ലഭിക്കുന്നത്",
    "Your service": "നിങ്ങളുടെ സേവനം", "Years counted": "കണക്കാക്കിയ വർഷങ്ങൾ",
    "A part year over six months counts as a full year": "ആറ് മാസത്തിൽ കൂടുതലുള്ള ഭാഗിക വർഷം മുഴുവൻ വർഷമായി കണക്കാക്കും",
    "Completed years only": "പൂർത്തിയാക്കിയ വർഷങ്ങൾ മാത്രം",
    "Monthly wages": "മാസ വേതനം", "Average monthly salary": "ശരാശരി മാസ ശമ്പളം",
    "Last 10 months’ basic and DA": "കഴിഞ്ഞ 10 മാസത്തെ അടിസ്ഥാന ശമ്പളവും DA-യും",
    "Gratuity by the formula": "സൂത്രവാക്യ പ്രകാരമുള്ള ഗ്രാറ്റുവിറ്റി",
    "Ceiling": "പരമാവധി", "The legal ceiling is ₹20 lakh": "നിയമപരമായ പരമാവധി ₹20 ലക്ഷമാണ്",
    "You have not qualified yet": "നിങ്ങൾ ഇതുവരെ അർഹത നേടിയിട്ടില്ല",
    "As above": "മുകളിലേതുപോലെ", "The amount you entered": "നിങ്ങൾ നൽകിയ തുക", "As you entered it": "നിങ്ങൾ നൽകിയതുപോലെ",
    "Limit for tax-free": "നികുതിയില്ലാത്തതിന്റെ പരിധി", "₹20 lakh over your career": "കരിയറിൽ മൊത്തം ₹20 ലക്ഷം",
    "Tax-free formula amount": "നികുതിയില്ലാത്ത സൂത്രവാക്യ തുക",
    "15 ÷ 26 × basic and DA × years": "15 ÷ 26 × അടിസ്ഥാന ശമ്പളവും DA-യും × വർഷങ്ങൾ",
    "15 ÷ 30 × average salary × completed years": "15 ÷ 30 × ശരാശരി ശമ്പളം × പൂർത്തിയാക്കിയ വർഷങ്ങൾ",
    "Tax-free part": "നികുതിയില്ലാത്ത ഭാഗം",
    "The least of the limit, the formula amount and the amount paid": "പരിധി, സൂത്രവാക്യ തുക, നൽകിയ തുക എന്നിവയിൽ ഏറ്റവും കുറഞ്ഞത്",
    "Taxable part": "നികുതി ബാധകമായ ഭാഗം", "Added to your salary": "നിങ്ങളുടെ ശമ്പളത്തിൽ ചേർത്തു",
    "Extra tax": "അധിക നികുതി",
    "Tax with the gratuity less tax without it, cess included": "ഗ്രാറ്റുവിറ്റിയോടെയുള്ള നികുതിയിൽ നിന്ന് അതില്ലാത്ത നികുതി കുറച്ചത്, സെസ് ഉൾപ്പെടെ",
    "Your gratuity": "നിങ്ങളുടെ ഗ്രാറ്റുവിറ്റി", "Tax-free part plus taxable part": "നികുതിയില്ലാത്ത ഭാഗവും നികുതി ബാധകമായ ഭാഗവും ചേർന്നത്",
    "No gratuity is due yet": "ഇതുവരെ ഗ്രാറ്റുവിറ്റി ലഭിക്കാനില്ല",
    "Government employees pay no tax on gratuity, under both regimes.": "സർക്കാർ ജീവനക്കാർ രണ്ട് രീതിയിലും ഗ്രാറ്റുവിറ്റിക്ക് നികുതി അടയ്ക്കേണ്ടതില്ല.",
    "Tax on it": "അതിനുള്ള നികുതി", "All of it for government staff": "സർക്കാർ ജീവനക്കാർക്ക് മുഴുവനും",
    "None while you are still in the job": "ജോലിയിലിരിക്കുമ്പോൾ ഒന്നുമില്ല", "All of it, added to your salary": "മുഴുവനും, നിങ്ങളുടെ ശമ്പളത്തിൽ ചേർത്ത്",
    "“Gratuity paid while you are still in the job is taxed.” So the whole amount is taxed as salary.":
        "“ജോലിയിലിരിക്കെ ലഭിക്കുന്ന ഗ്രാറ്റുവിറ്റിക്ക് നികുതി ബാധകം.” അതിനാൽ മുഴുവൻ തുകയ്ക്കും ശമ്പളമായി നികുതി ബാധകം.",
    "<b>Still in the job.</b> The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "<b>ഇപ്പോഴും ജോലിയിൽ.</b> അഞ്ച് വർഷത്തെ യോഗ്യതാ സേവനം, 15 ദിവസത്തെ സൂത്രവാക്യം, ₹20 ലക്ഷം പരിധി എന്നിവ ജോലി വിടുമ്പോഴുള്ള ഗ്രാറ്റുവിറ്റിക്കാണ് ബാധകം, അതിനാൽ ഇവിടെ ഉപയോഗിക്കുന്നില്ല.",
    "Still in the job.": "ഇപ്പോഴും ജോലിയിൽ.",
    "The five-year qualifying service, the 15-day formula and the ₹20 lakh limit apply to gratuity on leaving, so they are not used here.":
        "അഞ്ച് വർഷത്തെ യോഗ്യതാ സേവനം, 15 ദിവസത്തെ സൂത്രവാക്യം, ₹20 ലക്ഷം പരിധി എന്നിവ ജോലി വിടുമ്പോഴുള്ള ഗ്രാറ്റുവിറ്റിക്കാണ് ബാധകം, അതിനാൽ ഇവിടെ ഉപയോഗിക്കുന്നില്ല.",
    "<b>Fixed-term contract.</b> Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "<b>നിശ്ചിത കാലാവധി കരാർ.</b> സാമൂഹിക സുരക്ഷാ കോഡ് പ്രകാരം ഒരു വർഷത്തിന് ശേഷം, നിങ്ങളുടെ സേവനത്തിന്റെ അനുപാതത്തിൽ ഗ്രാറ്റുവിറ്റി ലഭിക്കും.",
    "Fixed-term contract.": "നിശ്ചിത കാലാവധി കരാർ.",
    "Under the Code on Social Security gratuity is due after one year, in proportion to your service.":
        "സാമൂഹിക സുരക്ഷാ കോഡ് പ്രകാരം ഒരു വർഷത്തിന് ശേഷം, നിങ്ങളുടെ സേവനത്തിന്റെ അനുപാതത്തിൽ ഗ്രാറ്റുവിറ്റി ലഭിക്കും.",
    "The 50% rule.": "50% നിയമം.", "Ceiling.": "പരമാവധി.",
    "less than a day": "ഒരു ദിവസത്തിൽ താഴെ",
}

P = [
    # gratuity-calculator: service as words (TB.leave.words) and the working
    (r"^" + _U + r", " + _U + r", " + _U + r"$", "$1, $2, $3"),
    (r"^" + _U + r", " + _U + r"$", "$1, $2"),
    (r"^(\d+) years?$", "$1 വർഷം"),
    (r"^(\d+) days?$", "$1 ദിവസം"),
    (r"^From (\d{4}-\d{2}-\d{2}) to (\d{4}-\d{2}-\d{2}), counting the last day$", "$1 മുതൽ $2 വരെ, അവസാന ദിവസം ഉൾപ്പെടെ"),
    (r"^monthly wages × 15 ÷ 26 × (\d+) years$", "മാസ വേതനം × 15 ÷ 26 × $1 വർഷം"),
    (r"^average monthly salary × 15 ÷ 30 × (\d+) completed years$", "ശരാശരി മാസ ശമ്പളം × 15 ÷ 30 × പൂർത്തിയാക്കിയ $1 വർഷം"),
    (r"^Basic and DA " + A + r" is under half of your total pay, so wages are 50% of " + A + r"$",
     "അടിസ്ഥാന ശമ്പളവും DA-യും ($1) ആകെ ശമ്പളത്തിന്റെ പകുതിയിൽ താഴെയാണ്, അതിനാൽ വേതനം $2-ന്റെ 50% ആണ്"),
    (r"^You need (\d+) years of service for this kind of exit$", "ഇത്തരം പിരിയലിന് $1 വർഷത്തെ സേവനം വേണം"),
    (r"^₹20 lakh over your career, less " + A + r" used earlier$", "കരിയറിൽ മൊത്തം ₹20 ലക്ഷം, മുമ്പ് ഉപയോഗിച്ച $1 കുറച്ച്"),
    (r"^Your gratuity: " + _EM + A + _EM2 + r"$", "നിങ്ങളുടെ ഗ്രാറ്റുവിറ്റി: $1$2$3"),
    (r"^All " + _EM + A + _EM2 + r" of this gratuity is taxable$", "ഈ ഗ്രാറ്റുവിറ്റിയുടെ മുഴുവൻ $1$2$3-നും നികുതി ബാധകം"),
    (r"^Your gratuity of " + _EM + A + _EM2 + r" is fully tax-free$", "നിങ്ങളുടെ $1$2$3 ഗ്രാറ്റുവിറ്റി മുഴുവനും നികുതിയില്ലാത്തതാണ്"),
    (r"^Gratuity paid while you are still in the job gets no tax-free part\. It is added to your salary, costing about " + A + r" in tax\.$",
     "ജോലിയിലിരിക്കെ ലഭിക്കുന്ന ഗ്രാറ്റുവിറ്റിക്ക് നികുതിയില്ലാത്ത ഭാഗമില്ല. ഇത് നിങ്ങളുടെ ശമ്പളത്തിൽ ചേർക്കും, ഏകദേശം $1 നികുതി വരും."),
    (r"^" + A + r" is tax-free and " + A + r" is taxed, costing about " + A + r" in tax\. Service counted: (.+)\.$",
     "$1 നികുതിയില്ലാത്തതും $2 നികുതി ബാധകവുമാണ്, ഏകദേശം $3 നികുതി വരും. കണക്കാക്കിയ സേവനം: $4."),
    (r"^All of it is tax-free\. Service counted: (.+)\.$", "മുഴുവനും നികുതിയില്ലാത്തതാണ്. കണക്കാക്കിയ സേവനം: $1."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A
     + r"\. You are close; ask HR whether they count your service as five years\.$",
     "നിങ്ങൾക്ക് $1 സേവനമുണ്ട്, ഇത്തരം പിരിയലിന് $2 വർഷം വേണം. അവസാന ദിവസം വരെ സൂത്രവാക്യം $3 നൽകുമായിരുന്നു. നിങ്ങൾ അടുത്താണ്; നിങ്ങളുടെ സേവനം അഞ്ച് വർഷമായി കണക്കാക്കുമോ എന്ന് HR-നോട് ചോദിക്കുക."),
    (r"^You have (.+?) of service and need (\d+) years for this kind of exit\. At your last day the formula would give " + A + r"\.$",
     "നിങ്ങൾക്ക് $1 സേവനമുണ്ട്, ഇത്തരം പിരിയലിന് $2 വർഷം വേണം. അവസാന ദിവസം വരെ സൂത്രവാക്യം $3 നൽകുമായിരുന്നു."),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without the taxable part, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "നികുതി ബാധകമായ ഭാഗത്തോടെയും അതില്ലാതെയും $1-ലെ നിങ്ങളുടെ നികുതിയുടെ വ്യത്യാസമാണ് ഈ നികുതി, $2 രീതിയിലെ നിരക്കുകളിൽ. " + _CO),
    (r"^The tax is the difference in your (\d{4}-\d{2}) tax with and without it, at (new|old) regime rates\. Your employer may deduct TDS differently\.$",
     "ഇതോടെയും ഇതില്ലാതെയും $1-ലെ നിങ്ങളുടെ നികുതിയുടെ വ്യത്യാസമാണ് ഈ നികുതി, $2 രീതിയിലെ നിരക്കുകളിൽ. " + _CO),
    (r"^<b>The 50% rule\.</b> Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "<b>50% നിയമം.</b> നിങ്ങളുടെ അടിസ്ഥാന ശമ്പളവും DA-യും ആകെ ശമ്പളത്തിന്റെ പകുതിയിൽ താഴെയാണ്, അതിനാൽ തൊഴിൽ കോഡുകൾ നിങ്ങളുടെ വേതനം $1 ആയി ഉയർത്തുന്നു. നികുതിയില്ലാത്ത ഭാഗം ഇപ്പോഴും അടിസ്ഥാന ശമ്പളവും DA-യും ($2) മാത്രമേ കണക്കാക്കൂ, അതിനാൽ ഗ്രാറ്റുവിറ്റിയുടെ $3 നികുതി ബാധകമാണ്."),
    (r"^Your basic and DA are under half your total pay, so the labour codes lift your wages to " + A
     + r"\. The tax-free part still counts basic and DA only \(" + A + r"\), so " + A + r" of the gratuity is taxable\.$",
     "നിങ്ങളുടെ അടിസ്ഥാന ശമ്പളവും DA-യും ആകെ ശമ്പളത്തിന്റെ പകുതിയിൽ താഴെയാണ്, അതിനാൽ തൊഴിൽ കോഡുകൾ നിങ്ങളുടെ വേതനം $1 ആയി ഉയർത്തുന്നു. നികുതിയില്ലാത്ത ഭാഗം ഇപ്പോഴും അടിസ്ഥാന ശമ്പളവും DA-യും ($2) മാത്രമേ കണക്കാക്കൂ, അതിനാൽ ഗ്രാറ്റുവിറ്റിയുടെ $3 നികുതി ബാധകമാണ്."),
    (r"^<b>Ceiling\.</b> The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "<b>പരമാവധി.</b> സൂത്രവാക്യം $1 നൽകുന്നു, പക്ഷേ നിയമപ്രകാരമുള്ള ഗ്രാറ്റുവിറ്റി ₹20 ലക്ഷമായി പരിമിതപ്പെടുത്തിയിരിക്കുന്നു. തൊഴിലുടമ അതിന് മുകളിൽ നൽകുന്നത് സ്വമേധയാ ആണ്, അതിന് നികുതി ബാധകം."),
    (r"^The formula gives " + A + r", but gratuity under the law is limited to ₹20 lakh\. Anything your employer pays above that is by choice, and taxed\.$",
     "സൂത്രവാക്യം $1 നൽകുന്നു, പക്ഷേ നിയമപ്രകാരമുള്ള ഗ്രാറ്റുവിറ്റി ₹20 ലക്ഷമായി പരിമിതപ്പെടുത്തിയിരിക്കുന്നു. തൊഴിലുടമ അതിന് മുകളിൽ നൽകുന്നത് സ്വമേധയാ ആണ്, അതിന് നികുതി ബാധകം."),
    (r"^My gratuity works out at " + A + r", of which " + A + r" is tax-free\.$", "എന്റെ ഗ്രാറ്റുവിറ്റി $1 ആണ്, അതിൽ $2 നികുതിയില്ലാത്തതാണ്."),
    (r"^My gratuity paid while still in the job is " + A + r", all of it taxable\.$", "ജോലിയിലിരിക്കെ ലഭിച്ച എന്റെ ഗ്രാറ്റുവിറ്റി $1 ആണ്, മുഴുവനും നികുതി ബാധകം."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "<b>Less than one year is not settled.</b> Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "<b>ഒരു വർഷത്തിൽ താഴെയുള്ളത് തീർപ്പായിട്ടില്ല.</b> നിശ്ചിത കാലാവധി തീരുമ്പോൾ വകുപ്പ് 53 അഞ്ച് വർഷത്തെ നിബന്ധന ഒഴിവാക്കുന്നു, ഒരു വർഷത്തെ കുറഞ്ഞ കാലാവധി പറയുന്നുമില്ല. എന്നാൽ ഗ്രാറ്റുവിറ്റി “ഒരു വർഷത്തെ തുടർച്ചയായ സേവനത്തിന് ശേഷം” തുടങ്ങുമെന്ന് സർക്കാർ പത്രക്കുറിപ്പുകൾ പറയുന്നു. തൊഴിലുടമ നിരസിച്ചേക്കാം; കാരണം എഴുതി ചോദിക്കുക.",
    "This is for a written contract that ran to its end date. If you resigned early, the five-year wait may still apply.":
        "അവസാന തീയതി വരെ നീണ്ട എഴുതപ്പെട്ട കരാറിനാണ് ഇത്. നിങ്ങൾ നേരത്തേ രാജിവച്ചെങ്കിൽ, അഞ്ച് വർഷത്തെ നിബന്ധന തുടർന്നും ബാധകമായേക്കാം.",
    "The Code does not spell out how to count part of a year, so treat this as an estimate. The tax shown on this page is on the main result, not on this figure.":
        "വർഷത്തിന്റെ ഭാഗം എങ്ങനെ എണ്ണണമെന്ന് കോഡ് വ്യക്തമായി പറയുന്നില്ല, അതിനാൽ ഇത് ഏകദേശ കണക്കായി കാണുക. ഈ പേജിൽ കാണിക്കുന്ന നികുതി പ്രധാന ഫലത്തിന്മേലാണ്, ഈ തുകയ്ക്കല്ല.",
    "Contract ended, death, still working, government job":
        "കരാർ അവസാനിച്ചു, മരണം, ഇപ്പോഴും ജോലിയിൽ, സർക്കാർ ജോലി",
    "DA and total pay. Can raise your gratuity":
        "DA-യും ആകെ ശമ്പളവും. ഇത് ഗ്രാറ്റുവിറ്റി കൂട്ടിയേക്കാം",
    "Salary, regime and age":
        "ശമ്പളം, രീതി, പ്രായം",
    "Less than one year is not settled. Section 53 drops the five-year wait when a fixed term runs out and names no one-year minimum. But government press notes say gratuity starts “after one year of continuous service”. Your employer may refuse; ask for its reason in writing.":
        "ഒരു വർഷത്തിൽ താഴെയുള്ളത് തീർപ്പായിട്ടില്ല. നിശ്ചിത കാലാവധി തീരുമ്പോൾ വകുപ്പ് 53 അഞ്ച് വർഷത്തെ നിബന്ധന ഒഴിവാക്കുന്നു, ഒരു വർഷത്തെ കുറഞ്ഞ കാലാവധി പറയുന്നുമില്ല. എന്നാൽ ഗ്രാറ്റുവിറ്റി “ഒരു വർഷത്തെ തുടർച്ചയായ സേവനത്തിന് ശേഷം” തുടങ്ങുമെന്ന് സർക്കാർ പത്രക്കുറിപ്പുകൾ പറയുന്നു. തൊഴിലുടമ നിരസിച്ചേക്കാം; കാരണം എഴുതി ചോദിക്കുക.",
})
P += [
    (r"^By exact time served: about (−?₹[\d,.]+)$",
     "സേവനത്തിന്റെ കൃത്യമായ സമയം അനുസരിച്ച്: ഏകദേശം $1"),
    (r"^The Code on Social Security, 2020 says gratuity for a fixed-term contract is paid “on pro rata basis”: in step with the time you worked\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "നിശ്ചിത കാലാവധി കരാറിന്റെ ഗ്രാറ്റുവിറ്റി “ആനുപാതിക അടിസ്ഥാനത്തിൽ” നൽകണമെന്ന് സാമൂഹിക സുരക്ഷാ കോഡ്, 2020 പറയുന്നു: നിങ്ങൾ ജോലി ചെയ്ത സമയത്തിന് അനുസരിച്ച്. കൃത്യം $1 കണക്കാക്കിയാൽ: $2 × 15 ÷ 26 × $3 വർഷം = $4$5."),
    (r"^If the employee died, the Code on Social Security, 2020 says gratuity is paid “on pro rata basis”: in step with the time worked\. For disablement it does not say this\. Counting (.+?) exactly: (−?₹[\d,.]+) × 15 ÷ 26 × ([\d.]+) years = (−?₹[\d,.]+)((?:, held to the ₹[\d,.]+ ceiling)?)\.$",
     "ജീവനക്കാരൻ മരിച്ചാൽ, ഗ്രാറ്റുവിറ്റി “ആനുപാതിക അടിസ്ഥാനത്തിൽ” നൽകണമെന്ന് സാമൂഹിക സുരക്ഷാ കോഡ്, 2020 പറയുന്നു: ജോലി ചെയ്ത സമയത്തിന് അനുസരിച്ച്. വൈകല്യത്തിന്റെ കാര്യത്തിൽ അത് ഇങ്ങനെ പറയുന്നില്ല. കൃത്യം $1 കണക്കാക്കിയാൽ: $2 × 15 ÷ 26 × $3 വർഷം = $4$5."),
    (r"^, held to the (−?₹[\d,.]+) ceiling$",
     ", $1 എന്ന പരമാവധി പരിധിയിൽ ഒതുക്കിയത്"),
    (r"^The main result on this page shows (−?₹[\d,.]+), because it counts whole years only\.$",
     "ഈ പേജിലെ പ്രധാന ഫലം $1 കാണിക്കുന്നു, കാരണം അത് പൂർണ വർഷങ്ങൾ മാത്രം എണ്ണുന്നു."),
]
