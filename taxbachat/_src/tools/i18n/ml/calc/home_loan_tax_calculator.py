"""Malayalam page ml/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "പഴയ രീതിയിൽ "

PAGE = dict(
    name="ഭവന വായ്പ (home loan) നികുതി കാൽക്കുലേറ്റർ",
    title=f"ഭവന വായ്പ നികുതി കാൽക്കുലേറ്റർ: പലിശ, മുതൽ, 80EE, 80EEA, മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="വായ്പ നൽകിയവരുടെ സർട്ടിഫിക്കറ്റിൽ നിന്ന് പലിശയും മുതലും നൽകുക: ഭവന വായ്പ രണ്ട് രീതികളിലും എത്ര നികുതി ലാഭിക്കുന്നു, സ്വന്തം വീടിനോ വാടക വീടിനോ, ഒറ്റയ്ക്കോ സഹ ഉടമയോടൊപ്പമോ.",
    blurb="ഭവന വായ്പ രണ്ട് രീതികളിലും എത്ര നികുതി ലാഭിക്കുന്നു: പലിശ, മുതൽ, വാടക വീട്, സംയുക്ത വായ്പ.",
    h1="ഭവന വായ്പ (home loan) നികുതി കാൽക്കുലേറ്റർ",
    lede="വായ്പ നൽകിയവരുടെ സർട്ടിഫിക്കറ്റിൽ നിന്ന് ഈ വർഷത്തെ പലിശയും മുതലും നൽകി, നിങ്ങളുടെ ഭവന വായ്പ ഓരോ രീതിയിലും എത്ര നികുതി ലാഭിക്കുന്നുവെന്ന് കാണുക: താമസിക്കുന്ന വീടിനോ വാടകയ്ക്ക് കൊടുത്ത വീടിനോ, ഒറ്റയ്ക്കോ ഒരു സഹ ഉടമയോടൊപ്പമോ.",
    small="ഒരു വീടും ഒരു വായ്പയും ഉണ്ടെന്നും, പ്രായം നൽകാത്തിടത്തോളം നിങ്ങൾ 60 വയസ്സിൽ താഴെയുള്ള റസിഡന്റ് ആണെന്നും, വീട്ടിൽ നിന്ന് മറ്റ് വരുമാനമില്ലെന്നും കണക്കാക്കുന്നു. " + SHORT,
    secs=[("ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു", [
        "താമസിക്കുന്ന വീട്: പഴയ രീതിയിൽ വർഷം ₹2 ലക്ഷം വരെയുള്ള പലിശ വീട്ടുവസ്തു നഷ്ടമായി വരുമാനത്തിൽ നിന്ന് കുറയ്ക്കും. വായ്പ അറ്റകുറ്റപ്പണിക്കാണെങ്കിലോ, വായ്പയെടുത്ത വർഷാവസാനം മുതൽ അഞ്ച് വർഷത്തിന് ശേഷമാണ് വീട് പൂർത്തിയായതെങ്കിലോ പരിധി ₹30,000 ആണ്. പുതിയ രീതിയിൽ ഒന്നും ലഭിക്കില്ല.",
        "വാടകയ്ക്ക് കൊടുത്ത വീട്: വാടകയിൽ നിന്ന് വസ്തു നികുതി, 30%, മുഴുവൻ പലിശ എന്നിവ കുറയ്ക്കും. രണ്ട് രീതിയിലും പലിശ വാടകയിൽ നിന്ന് മുഴുവനായി കുറയ്ക്കും. നഷ്ടം ബാക്കിയുണ്ടെങ്കിൽ പഴയ രീതി അതിൽ ₹2 ലക്ഷം വരെ ശമ്പളത്തിൽ നിന്ന് കുറയ്ക്കും, ബാക്കി 8 വർഷം മുന്നോട്ട് കൊണ്ടുപോകും; പുതിയ രീതി അത് കണക്കാക്കില്ല.",
        "മുതലും സ്റ്റാമ്പ് ഡ്യൂട്ടിയും: പഴയ രീതിയിൽ 80C-യിൽ, നിങ്ങളുടെ EPF, PPF, ഇൻഷുറൻസ് എന്നിവയോടൊപ്പം അതേ ₹1.5 ലക്ഷത്തിനുള്ളിൽ. ഈ കാൽക്കുലേറ്റർ വീട് പൂർത്തിയായ വർഷം മുതലാണ് മുതൽ കണക്കാക്കുന്നത്.",
        "കൈവശം ലഭിക്കുന്നതിന് മുമ്പുള്ള പലിശ: വീട് പൂർത്തിയാകുന്ന വർഷം മുതൽ അഞ്ച് തുല്യ ഭാഗങ്ങളായി കുറയ്ക്കും. താമസിക്കുന്ന വീടിന് ഇത് അതേ ₹2 ലക്ഷം പരിധിക്കുള്ളിലാണ്.",
        "സംയുക്ത വായ്പ: സഹ വായ്പക്കാരൻ കൂടിയായ ഓരോ സഹ ഉടമയും പലിശയുടെയും മുതലിന്റെയും സ്വന്തം വിഹിതം ക്ലെയിം ചെയ്യുന്നു, സ്വന്തം ₹2 ലക്ഷം, ₹1.5 ലക്ഷം പരിധികളോടെ."]),
          ("നിയമം ഇപ്പോൾ എവിടെ", [
        "പലിശ: 1961-ലെ നിയമത്തിലെ സെക്ഷൻ 24(b) ഇപ്പോൾ ആദായനികുതി നിയമം, 2025-ലെ സെക്ഷൻ 22 ആണ്. നഷ്ടം തട്ടിക്കിഴിക്കലും മുന്നോട്ട് കൊണ്ടുപോകലും: സെക്ഷൻ 109, 110.",
        "പുതിയ രീതി: സെക്ഷൻ 202 (പഴയ 115BAC) താമസിക്കുന്ന വീടിന്റെ പലിശയും വീട്ടുവസ്തു നഷ്ടവും കണക്കാക്കില്ല.",
        "മുതലും സ്റ്റാമ്പ് ഡ്യൂട്ടിയും: 80C ഇപ്പോൾ സെക്ഷൻ 123 ആണ്. 80EE, 80EEA എന്നിവ ഇപ്പോൾ സെക്ഷൻ 130, 131 ആണ്, മുമ്പത്തെ തീയതികളും പരിധികളും തന്നെ."])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        " (വായ്പ അറ്റകുറ്റപ്പണിക്കായതിനാലോ, വായ്പയെടുത്ത വർഷം കഴിഞ്ഞ് അഞ്ച് വർഷത്തിന് ശേഷം വീട് പൂർത്തിയായതിനാലോ)",
    ", after 80EE or 80EEA": ", 80EE അല്ലെങ്കിൽ 80EEA കഴിഞ്ഞ്", ", inside the same cap": ", അതേ പരിധിക്കുള്ളിൽ",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "നിങ്ങളുടെ ഭവന വായ്പ", "The home": "വീട്",
    "I live in it, or it’s empty": "ഞാൻ അവിടെ താമസിക്കുന്നു, അല്ലെങ്കിൽ അത് ഒഴിഞ്ഞുകിടക്കുന്നു", "It’s let out": "അത് വാടകയ്ക്ക് കൊടുത്തിരിക്കുന്നു",
    "Interest this year": "ഈ വർഷത്തെ പലിശ",
    "From your lender’s certificate, for the whole loan": "വായ്പ നൽകിയവരുടെ സർട്ടിഫിക്കറ്റിൽ നിന്ന്, മുഴുവൻ വായ്പയ്ക്കും",
    "Principal repaid this year": "ഈ വർഷം തിരിച്ചടച്ച മുതൽ",
    "Your share of the loan and home, %": "വായ്പയിലും വീട്ടിലും നിങ്ങളുടെ വിഹിതം, %",
    "For a joint loan with a co-owner; blank for 100%": "സഹ ഉടമയുമായുള്ള സംയുക്ത വായ്പയ്ക്ക്; 100%-ന് ശൂന്യമായി വിടുക",
    "Rent you receive a year": "വർഷം ലഭിക്കുന്ന വാടക", "Your whole home’s rent": "മുഴുവൻ വീടിന്റെയും വാടക",
    "Property tax you pay a year": "വർഷം നിങ്ങൾ അടയ്ക്കുന്ന വസ്തു നികുതി",
    "The loan was to": "വായ്പ എടുത്തത്", "Buy or build": "വാങ്ങാനോ നിർമ്മിക്കാനോ", "Repair or renovate": "അറ്റകുറ്റപ്പണിക്കോ പുതുക്കിപ്പണിയാനോ",
    "Bought under construction, first-home deductions, stamp duty": "നിർമ്മാണത്തിലുള്ള വീട്, ആദ്യ വീട്, സ്റ്റാമ്പ് ഡ്യൂട്ടി",
    "When you got possession": "കൈവശം ലഭിച്ചത് എപ്പോൾ", "Or when building was completed": "അല്ലെങ്കിൽ നിർമ്മാണം പൂർത്തിയായത് എപ്പോൾ",
    "Before April 2022, or none": "ഏപ്രിൽ 2022-ന് മുമ്പ്, അല്ലെങ്കിൽ ഇല്ല", "2026-27, this year": "2026-27, ഈ വർഷം",
    "Not finished yet": "ഇതുവരെ പൂർത്തിയായിട്ടില്ല",
    "Interest paid before that year, in total": "ആ വർഷത്തിന് മുമ്പ് അടച്ച പലിശ, ആകെ",
    "Before possession; it comes off in five parts": "കൈവശം ലഭിക്കുന്നതിന് മുമ്പുള്ളത്; അഞ്ച് ഭാഗങ്ങളായി കുറയ്ക്കും",
    "Finished more than five years after the year you borrowed": "വായ്പയെടുത്ത വർഷം കഴിഞ്ഞ് അഞ്ച് വർഷത്തിന് ശേഷം പൂർത്തിയായി",
    "The limit for a home you live in drops to ₹30,000": "താമസിക്കുന്ന വീടിനുള്ള പരിധി ₹30,000 ആയി കുറയും",
    "Extra deduction for a first home": "ആദ്യ വീടിനുള്ള അധിക കിഴിവ്",
    "Only if the loan and home meet its conditions": "വായ്പയും വീടും അതിന്റെ വ്യവസ്ഥകൾ പാലിക്കുന്നുണ്ടെങ്കിൽ മാത്രം",
    "No, or not sure": "ഇല്ല, അല്ലെങ്കിൽ ഉറപ്പില്ല",
    "80EE: loan sanctioned in 2016-17": "80EE: 2016-17-ൽ അനുവദിച്ച വായ്പ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ഏപ്രിൽ 2019 മുതൽ മാർച്ച് 2022 വരെ അനുവദിച്ച വായ്പ",
    "Stamp duty and registration paid this year": "ഈ വർഷം അടച്ച സ്റ്റാമ്പ് ഡ്യൂട്ടിയും രജിസ്ട്രേഷനും",
    "For 80C, in the year you bought": "80C-ക്ക്, വാങ്ങിയ വർഷത്തിൽ",
    "Tax-free HRA you claim": "നിങ്ങൾ ക്ലെയിം ചെയ്യുന്ന നികുതിയില്ലാത്ത HRA",
    "Old regime only; work it out with the HRA calculator": "പഴയ രീതിയിൽ മാത്രം; HRA കാൽക്കുലേറ്റർ ഉപയോഗിച്ച് കണക്കാക്കുക",
    "Interest and the like": "പലിശ തുടങ്ങിയവ", "Your other old-regime deductions": "നിങ്ങളുടെ പഴയ രീതിയിലെ മറ്റ് കിഴിവുകൾ",
    "Your own EPF a year": "വർഷം നിങ്ങളുടെ സ്വന്തം EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ഇത് ₹1.5 ലക്ഷത്തിന്റെ 80C പരിധി മുതലുമായി പങ്കിടുന്നു",
    "Other 80C: PPF, ELSS, insurance, school fees": "മറ്റ് 80C: PPF, ELSS, ഇൻഷുറൻസ്, സ്കൂൾ ഫീസ്",
    "Other deductions: 80D, NPS and the like": "മറ്റ് കിഴിവുകൾ: 80D, NPS തുടങ്ങിയവ",
    "Prepay the loan or not?": "വായ്പ മുൻകൂട്ടി അടയ്ക്കണോ വേണ്ടയോ?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "നിങ്ങളുടെ വിഹിതം 0%-ൽ കൂടുതലും പരമാവധി 100%-ഉം ആയിരിക്കണം.",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "വായ്പ നൽകിയവരുടെ സർട്ടിഫിക്കറ്റിൽ നിന്ന് ഈ വർഷം നിങ്ങൾ അടയ്ക്കുന്ന പലിശയും മുതലും നൽകുക.",
    "The property tax is more than the rent. Check the two figures.": "വസ്തു നികുതി വാടകയേക്കാൾ കൂടുതലാണ്. രണ്ട് കണക്കുകളും പരിശോധിക്കുക.",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "വീട് പൂർത്തിയാകുന്നതുവരെ കുറയ്ക്കാൻ ഒന്നുമില്ല: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "വീട് പൂർത്തിയാകുന്നതുവരെ കുറയ്ക്കാൻ ഒന്നുമില്ല: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "കൈവശം ലഭിക്കുന്നതിന് മുമ്പ് അടയ്ക്കുന്ന പലിശ വീട് പൂർത്തിയാകുന്ന വർഷം മുതൽ അഞ്ച് തുല്യ ഭാഗങ്ങളായി കുറയ്ക്കും; ഈ കാൽക്കുലേറ്റർ 80C-ക്ക് മുതൽ അന്നുമുതൽ മാത്രമേ കണക്കാക്കൂ.",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ഇത് എത്ര നികുതി ലാഭിക്കുന്നുവെന്നും ഏത് രീതിയാണ് ചെലവ് കുറഞ്ഞതെന്നും കാണാൻ നിങ്ങളുടെ ശമ്പളമോ മറ്റ് വരുമാനമോ ചേർക്കുക.",
    "Keep every interest certificate.": "എല്ലാ പലിശ സർട്ടിഫിക്കറ്റുകളും സൂക്ഷിക്കുക.",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "പൂർത്തിയായ വർഷത്തിന് മുമ്പുള്ള 31 മാർച്ച് വരെ അടച്ച പലിശ കൂട്ടുക; അന്നുമുതൽ അഞ്ച് വർഷം ഓരോ വർഷവും അതിന്റെ അഞ്ചിലൊന്ന് കുറയ്ക്കും.",
    "The new regime can’t use the loss.": "പുതിയ രീതിക്ക് ഈ നഷ്ടം ഉപയോഗിക്കാനാവില്ല.",
    "The new regime is still cheaper.": "പുതിയ രീതി ഇപ്പോഴും ചെലവ് കുറഞ്ഞതാണ്.",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "നിങ്ങൾ HRA-യും ക്ലെയിം ചെയ്യുന്നു: നിങ്ങൾ വാടക വീട്ടിൽ താമസിക്കുന്നുണ്ടെങ്കിൽ മാത്രമേ അത് ശരിയാകൂ, ഉദാഹരണത്തിന് സ്വന്തം വീട് മറ്റൊരു നഗരത്തിലോ ഇപ്പോഴും നിർമ്മാണത്തിലോ ആണെങ്കിൽ.",
    "Your share of the interest": "പലിശയിൽ നിങ്ങളുടെ വിഹിതം", "Rent after property tax": "വസ്തു നികുതി കഴിഞ്ഞുള്ള വാടക",
    "Less 30% for repairs": "കുറയ്ക്കുക: അറ്റകുറ്റപ്പണിക്ക് 30%", "Interest deducted, old regime": "കുറച്ച പലിശ, പഴയ രീതി",
    "Interest above the limit": "പരിധിക്ക് മുകളിലുള്ള പലിശ", "Principal and stamp duty in 80C": "80C-യിൽ മുതലും സ്റ്റാമ്പ് ഡ്യൂട്ടിയും",
    "Income or loss from the house": "വീട്ടിൽ നിന്നുള്ള വരുമാനം അല്ലെങ്കിൽ നഷ്ടം", "Loss carried forward, old regime": "മുന്നോട്ട് കൊണ്ടുപോകുന്ന നഷ്ടം, പഴയ രീതി",
    "Loss lost in the new regime": "പുതിയ രീതിയിൽ നഷ്ടമാകുന്ന നഷ്ടം", "Old regime tax": "പഴയ രീതിയിലെ നികുതി",
    "Your co-owner’s share: interest": "സഹ ഉടമയുടെ വിഹിതം: പലിശ", "Your co-owner’s share: principal": "സഹ ഉടമയുടെ വിഹിതം: മുതൽ",
    "Your share": "നിങ്ങളുടെ വിഹിതം", "Rent less property tax": "വസ്തു നികുതി കഴിഞ്ഞുള്ള വാടക",
    "Less 30% standard deduction": "കുറയ്ക്കുക: 30% സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ", "Whatever you spend on repairs": "അറ്റകുറ്റപ്പണിക്ക് നിങ്ങൾ എത്ര ചെലവാക്കിയാലും",
    "Less interest": "കുറയ്ക്കുക: പലിശ", "In full, in both regimes": "മുഴുവനായി, രണ്ട് രീതിയിലും", "Interest": "പലിശ",
    "Pre-construction interest": "നിർമ്മാണ കാലത്തെ പലിശ", "Income from the house": "വീട്ടിൽ നിന്നുള്ള വരുമാനം",
    "Loss from the house, old regime": "വീട്ടിൽ നിന്നുള്ള നഷ്ടം, പഴയ രീതി", "Negative is a loss": "നെഗറ്റീവ് എന്നാൽ നഷ്ടം",
    "Set off against other income, old regime": "മറ്റ് വരുമാനത്തിൽ നിന്ന് തട്ടിക്കിഴിച്ചത്, പഴയ രീതി",
    "Carried forward, old regime": "മുന്നോട്ട് കൊണ്ടുപോയത്, പഴയ രീതി",
    "Against house income for up to 8 years": "8 വർഷം വരെ വീട്ടുവരുമാനത്തിൽ നിന്ന്",
    "80C room left": "80C-യിൽ ബാക്കിയുള്ള ഇടം", "Principal and stamp duty used": "ഉപയോഗിച്ച മുതലും സ്റ്റാമ്പ് ഡ്യൂട്ടിയും",
    "Old regime tax without the loan": "വായ്പയില്ലാതെ പഴയ രീതിയിലെ നികുതി",
    "New regime tax without the loan": "വായ്പയില്ലാതെ പുതിയ രീതിയിലെ നികുതി", "New regime tax with it": "വായ്പയോടെ പുതിയ രീതിയിലെ നികുതി",
    "Interest comes off the rent; a loss isn’t set off": "പലിശ വാടകയിൽ നിന്ന് കുറയ്ക്കും; നഷ്ടം തട്ടിക്കിഴിക്കില്ല",
    "Nothing for a home you live in": "താമസിക്കുന്ന വീടിന് ഒന്നുമില്ല", "Saved": "ലാഭിച്ചത്",
    "Cheaper regime without the loan minus cheaper regime with it": "വായ്പയില്ലാതെ ചെലവ് കുറഞ്ഞ രീതിയിൽ നിന്ന് വായ്പയോടെ ചെലവ് കുറഞ്ഞ രീതി കുറച്ചത്",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "പഴയ രീതി താമസിക്കുന്ന വീടിന്റെ പലിശ, മുതൽ, സ്റ്റാമ്പ് ഡ്യൂട്ടി, 80EE അല്ലെങ്കിൽ 80EEA എന്നിവ കണക്കാക്കും; പുതിയ രീതി വാടകയ്ക്ക് കൊടുത്ത വീടിന്റെ പലിശ മാത്രം, അതിന്റെ വാടകയിൽ നിന്ന്, കണക്കാക്കും.",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "പഴയ രീതി ഉപയോഗിക്കാൻ അവസാന തീയതിക്കകം റിട്ടേൺ ഫയൽ ചെയ്യണം, മിക്ക ശമ്പളക്കാർക്കും 31 ജൂലൈ.",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE-ക്ക് 1 ഏപ്രിൽ 2016 മുതൽ 31 മാർച്ച് 2017 വരെ അനുവദിച്ച, ₹35 ലക്ഷം വരെയുള്ള വായ്പ, ₹50 ലക്ഷം വരെ മൂല്യമുള്ള വീട്, അന്ന് മറ്റൊരു വീടും സ്വന്തമായി ഇല്ലാതിരിക്കൽ എന്നിവ വേണം.",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA-ക്ക് 1 ഏപ്രിൽ 2019 മുതൽ 31 മാർച്ച് 2022 വരെ അനുവദിച്ച വായ്പ, ₹45 ലക്ഷം വരെ സ്റ്റാമ്പ് ഡ്യൂട്ടി മൂല്യമുള്ള വീട്, അന്ന് മറ്റൊരു വീടും സ്വന്തമായി ഇല്ലാതിരിക്കൽ, 80EE പ്രകാരം ക്ലെയിം ഇല്ലാതിരിക്കൽ എന്നിവ വേണം.",
    "Interest deducted": "കുറച്ച പലിശ", "Principal in 80C": "80C-യിൽ മുതൽ", "80EE or 80EEA": "80EE അല്ലെങ്കിൽ 80EEA",
    "Saved by the loan": "വായ്പ വഴി ലാഭിച്ചത്", "Loss not used": "ഉപയോഗിക്കാത്ത നഷ്ടം", "Principal": "മുതൽ",
    "Tax without the loan": "വായ്പയില്ലാതെ നികുതി", "Tax with the loan": "വായ്പയോടെ നികുതി",
    "My home isn’t finished yet, so nothing is deductible this year.": "എന്റെ വീട് ഇതുവരെ പൂർത്തിയായിട്ടില്ല, അതിനാൽ ഈ വർഷം ഒന്നും കുറയ്ക്കാനാവില്ല.",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "നിങ്ങൾക്ക് <em>$1</em> കുറയ്ക്കാം"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "നിങ്ങൾക്ക് $1 കുറയ്ക്കാം"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "നിങ്ങളുടെ ഭവന വായ്പ ഈ വർഷം <em>$1</em> നികുതി ലാഭിക്കുന്നു"),
    (r"^Your home loan saves " + A + r" in tax this year$", "നിങ്ങളുടെ ഭവന വായ്പ ഈ വർഷം $1 നികുതി ലാഭിക്കുന്നു"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "പഴയ രീതി: $1 (വായ്പയില്ലാത്തതിനേക്കാൾ $2 കുറവ്). പുതിയ രീതി: $3 ($4 കുറവ്). $5 രീതി $6 കുറവാണ്."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "പഴയ രീതി: $1 (വായ്പയില്ലാത്തതിനേക്കാൾ $2 കുറവ്). പുതിയ രീതി: $3 ($4 കുറവ്). $5 രീതിയാണ് ചെലവ് കുറഞ്ഞത്."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "പഴയ രീതി: $1 (വായ്പയില്ലാത്തതിനേക്കാൾ $2 കുറവ്). പുതിയ രീതി: $3, അതിൽ താമസിക്കുന്ന വീടിന് ഒന്നും ലഭിക്കില്ല. $4 രീതി $5 കുറവാണ്."),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "പഴയ രീതി: $1 (വായ്പയില്ലാത്തതിനേക്കാൾ $2 കുറവ്). പുതിയ രീതി: $3, അതിൽ താമസിക്കുന്ന വീടിന് ഒന്നും ലഭിക്കില്ല. $4 രീതിയാണ് ചെലവ് കുറഞ്ഞത്."),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 പലിശയ്ക്ക് കിഴിവ് ലഭിക്കില്ല."),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "താമസിക്കുന്ന വീടിന് വർഷം $1 എന്ന പരിധിയുണ്ട്$2$3. വീട് വാടകയ്ക്ക് കൊടുത്തിരുന്നെങ്കിൽ മുഴുവൻ പലിശയും വാടകയിൽ നിന്ന് കണക്കാക്കുമായിരുന്നു."),
    (r"^" + A + r" of the loss carries forward\.$", "$1 നഷ്ടം മുന്നോട്ട് കൊണ്ടുപോകും."),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "വീട്ടുവസ്തു നഷ്ടത്തിൽ ₹2 ലക്ഷം മാത്രമേ ഈ വർഷം മറ്റ് വരുമാനത്തിൽ നിന്ന് കുറയ്ക്കൂ; ബാക്കി അടുത്ത 8 വർഷം വീട്ടുവസ്തു വരുമാനത്തിൽ നിന്ന് തട്ടിക്കിഴിക്കാം. പുതിയ രീതിയിൽ $1 നഷ്ടം മുഴുവനും പാഴാകും."),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "വീട്ടിൽ നിന്നുള്ള നിങ്ങളുടെ $1 നഷ്ടം പുതിയ രീതിയിൽ ശമ്പളമോ മറ്റ് വരുമാനമോ കുറയ്ക്കില്ല, മുന്നോട്ട് കൊണ്ടുപോകാനുമാവില്ല. പഴയ രീതിയിൽ ഇത് മുഴുവനും ഈ വർഷം കുറയ്ക്കും."),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "താമസിക്കുന്ന വീടിന് പുതിയ രീതിയിൽ ഒന്നും ലഭിക്കില്ല, എങ്കിലും വായ്പയോടെ പോലും പഴയ രീതിക്ക് $1 കൂടുതൽ ചെലവാകും. പഴയ രീതിയിലെ നിങ്ങളുടെ കിഴിവുകൾ ഇതിലും കൂടുതലാണെങ്കിൽ മാത്രമേ പലിശയും മുതലും സഹായിക്കൂ."),
    (r"^Pre-construction interest, part (\d) of 5$", "നിർമ്മാണ കാലത്തെ പലിശ, 5-ൽ $1-ാം ഭാഗം"),
    (r"^(80EEA?) on interest above the limit$", "പരിധിക്ക് മുകളിലുള്ള പലിശയിൽ $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "പലിശ $2, മുതൽ $3 എന്നിവയുടെ $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "താമസിക്കുന്ന വീടിന് $1 പരിധി, പഴയ രീതിയിൽ മാത്രം"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5-ൽ $2-ാം ഭാഗം$3"),
    (r"^Up to " + _RS + r" a year$", "വർഷം $1 വരെ"),
    (r"^Interest above the limit, up to " + A + r"$", "പരിധിക്ക് മുകളിലുള്ള പലിശ, $1 വരെ"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1, കുറയ്ക്കുക EPF $2, മറ്റ് 80C $3"),
    (r"^" + A + r" paid$", "$1 അടച്ചു"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "സ്വന്തം പണത്തിൽ നിന്ന് അടയ്ക്കുന്ന, വായ്പക്കാരൻ കൂടിയായ ഓരോ സഹ ഉടമയും സ്വന്തം വിഹിതം സ്വന്തം റിട്ടേണിൽ, സ്വന്തം $1, $2 പരിധികളോടെ ക്ലെയിം ചെയ്യുന്നു."),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "എന്റെ ഭവന വായ്പ ഈ വർഷം എനിക്ക് $1 നികുതി ലാഭിക്കുന്നു."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; മറ്റ് വരുമാനവും പ്രായവും",
    "Joint loan, or a loan for repairs":
        "സംയുക്ത വായ്പ, അല്ലെങ്കിൽ അറ്റകുറ്റപ്പണിക്കുള്ള വായ്പ",
    "Can lower what you can claim":
        "നിങ്ങൾക്ക് അവകാശപ്പെടാവുന്നത് ഇത് കുറച്ചേക്കാം",
})
