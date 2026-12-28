"""Malayalam page ml/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="മുതിർന്ന പൗരന്മാർക്കുള്ള നികുതി കാൽക്കുലേറ്റർ",
    title=f"മുതിർന്ന പൗരന്മാർക്കുള്ള നികുതി കാൽക്കുലേറ്റർ മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="60 വയസ്സോ അതിൽ കൂടുതലോ ഉള്ളവർക്ക്: പെൻഷൻ, പലിശ, SCSS, വാടക എന്നിവയ്ക്ക് രണ്ട് രീതികളിലുമുള്ള നികുതി, 80TTB, TDS, മുൻകൂർ നികുതി, 75 വയസ്സിൽ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടാത്ത നിയമം.",
    blurb="60 വയസ്സും അതിന് മുകളിലും: പെൻഷൻ, പലിശ, വാടക എന്നിവയ്ക്ക് രണ്ട് രീതികളിലുമുള്ള നികുതി, 80TTB ഉൾപ്പെടെ.",
    h1="മുതിർന്ന പൗരന്മാർക്കുള്ള നികുതി കാൽക്കുലേറ്റർ",
    lede="നിങ്ങളുടെ പെൻഷൻ, പലിശ, SCSS, വാടക എന്നിവ നൽകുക. രണ്ട് രീതികളിലും നിങ്ങളുടെ നികുതി, പഴയതിൽ 80TTB വഴി എന്ത് ലാഭിക്കാം, TDS എപ്പോൾ പിടിക്കും, 75 വയസ്സിൽ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ടോ എന്നിവ കാണുക.",
    small=f"{Y}-ൽ ഏതെങ്കിലും സമയത്ത് നിങ്ങൾക്ക് 60 വയസ്സോ അതിൽ കൂടുതലോ ഉണ്ടെന്ന് കണക്കാക്കുന്നു. വാടക 30% കിഴിവിന് ശേഷം, മുനിസിപ്പൽ നികുതി ഇല്ലാതെയാണ് കാണിച്ചിരിക്കുന്നത്. " "SCSS പലിശയ്ക്ക് നികുതി ബാധകമാണ്; 80TTB-യിൽ നിങ്ങളുടെ മറ്റ് നിക്ഷേപ പലിശയോടൊപ്പം അതേ ₹50,000 എന്ന ഒറ്റ പരിധിയിൽ കണക്കാക്കും. " + SHORT,
    secs=[("ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു", [
        "മുൻ തൊഴിലുടമയിൽ നിന്നുള്ള പെൻഷൻ ശമ്പളം പോലെ നികുതി ബാധകമാണ്, അതിനാൽ അതിന് സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ ലഭിക്കും: പുതിയ രീതിയിൽ ₹75,000, പഴയതിൽ ₹50,000, പെൻഷനേക്കാൾ കൂടാതെ. ആന്വിറ്റിയും (annuity) ഫാമിലി പെൻഷനും ശമ്പളമല്ല.",
        "നിക്ഷേപ പലിശ, SCSS പലിശ, വാടക (30% കുറച്ച്) എന്നിവ സ്ലാബ് നിരക്കിൽ ചേർക്കും.",
        "പുതിയ രീതി: ഏത് പ്രായത്തിലും ₹4 ലക്ഷം വരെ പൂജ്യം, റിബേറ്റ് (rebate) ₹12 ലക്ഷം വരെയുള്ള വരുമാനം നികുതിയില്ലാത്തതാക്കും. പഴയ രീതി: റസിഡന്റുകൾക്ക് 60 മുതൽ ₹3 ലക്ഷം വരെയും 80 മുതൽ ₹5 ലക്ഷം വരെയും പൂജ്യം, നിക്ഷേപ പലിശയുടെ ₹50,000 വരെ 80TTB, നിങ്ങളുടെ മറ്റ് കിഴിവുകൾ.",
        "ബിസിനസ് വരുമാനമില്ലെങ്കിൽ ഓരോ വർഷവും റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ രീതി തിരഞ്ഞെടുക്കാം."]),
          ("TDS, മുൻകൂർ നികുതി, റിട്ടേൺ", [
        "ബാങ്ക്, സഹകരണ ബാങ്ക് അല്ലെങ്കിൽ പോസ്റ്റ് ഓഫീസ് മുതിർന്ന പൗരന്റെ പലിശയിൽ TDS പിടിക്കുന്നത് ആ സ്ഥാപനത്തിലെ പലിശ വർഷം ₹1 ലക്ഷം കടന്നാൽ മാത്രമാണ്. വർഷത്തെ നികുതി പൂജ്യമാണെങ്കിൽ ഓരോ ബാങ്കിനും Form 121 നൽകുക (Form 15G, 15H എന്നിവയ്ക്ക് പകരം വന്നത്).",
        "ബിസിനസ്സിൽ നിന്നോ പ്രൊഫഷനിൽ നിന്നോ വരുമാനമില്ലാത്ത 60 വയസ്സോ അതിൽ കൂടുതലോ ഉള്ള റസിഡന്റുകൾ മുൻകൂർ നികുതി അടയ്ക്കേണ്ട. ബാക്കി നികുതി റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് സ്വയം നിർണയ നികുതിയായി (self-assessment tax) അടയ്ക്കുക.",
        "പെൻഷനും പെൻഷൻ നൽകുന്ന അതേ ബാങ്കിലെ പലിശയും മാത്രം വരുമാനമുള്ള 75 വയസ്സോ അതിൽ കൂടുതലോ ഉള്ള റസിഡന്റുകൾ ആ ബാങ്കിന് Form 125 (പഴയ Form 12BBA) നൽകുന്നു, ബാങ്ക് നികുതി പിടിക്കുന്നു. അപ്പോൾ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതില്ല; റീഫണ്ടിനോ മറ്റ് വരുമാനമുണ്ടെങ്കിലോ ഫയൽ ചെയ്യുക."])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS പലിശ ഉൾപ്പെടെ", "60 to 79": "60 മുതൽ 79 വരെ", "80 or older": "80-ഓ അതിൽ കൂടുതലോ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "നിങ്ങളെക്കുറിച്ച്", "60 to 79, or 80 and over": "60 മുതൽ 79 വരെ, അല്ലെങ്കിൽ 80-ഉം അതിനു മുകളിലും",
    "Only residents get the higher old-regime limit and 80TTB": "ഉയർന്ന പഴയ-രീതി പരിധിയും 80TTB-യും റസിഡന്റുകൾക്ക് മാത്രം",
    "Your income for the year": "വർഷത്തെ നിങ്ങളുടെ വരുമാനം",
    "Pension from a former employer": "മുൻ തൊഴിലുടമയിൽ നിന്നുള്ള പെൻഷൻ",
    "Taxed as salary; the standard deduction comes off": "ശമ്പളമായി നികുതി ബാധകം; സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ കുറയ്ക്കും",
    "Interest on bank, co-operative bank and post office deposits": "ബാങ്ക്, സഹകരണ ബാങ്ക്, പോസ്റ്റ് ഓഫീസ് നിക്ഷേപങ്ങളുടെ പലിശ",
    "Savings, fixed and recurring deposits": "സേവിംഗ്സ്, സ്ഥിര, ആവർത്തന നിക്ഷേപങ്ങൾ",
    "Senior Citizens Savings Scheme interest": "സീനിയർ സിറ്റിസൺസ് സേവിംഗ്സ് സ്കീം പലിശ",
    "Taxable; counts for 80TTB with your deposit interest": "നികുതി ബാധകം; നിക്ഷേപ പലിശയോടൊപ്പം 80TTB-യിൽ കണക്കാക്കും",
    "Annuity and other income": "ആന്വിറ്റിയും മറ്റ് വരുമാനവും",
    "Annuity from an insurer, dividends and the like": "ഇൻഷുറൻസ് കമ്പനിയിൽ നിന്നുള്ള ആന്വിറ്റി, ലാഭവിഹിതം തുടങ്ങിയവ",
    "Rent received a year": "വർഷം ലഭിക്കുന്ന വാടക", "30% comes off automatically": "30% സ്വയമേവ കുറയ്ക്കും",
    "Deductions and other facts": "കിഴിവുകളും മറ്റ് വിവരങ്ങളും", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB തുടങ്ങിയവ",
    "I have business or professional income": "എനിക്ക് ബിസിനസ് അല്ലെങ്കിൽ പ്രൊഫഷണൽ വരുമാനമുണ്ട്",
    "No advance tax exemption then": "അപ്പോൾ മുൻകൂർ നികുതി ഇളവില്ല",
    "My pension and interest are all with the one bank that pays my pension": "എന്റെ പെൻഷനും പലിശയും എല്ലാം പെൻഷൻ നൽകുന്ന ഒരേ ബാങ്കിലാണ്",
    "For the 75-and-over no-return rule": "75-ഉം അതിനു മുകളിലുമുള്ളവർക്കുള്ള റിട്ടേൺ വേണ്ടാത്ത നിയമത്തിന്",
    "Can you file Form 15H?": "നിങ്ങൾക്ക് Form 15H നൽകാമോ?",
    "Senior Citizens Savings Scheme": "സീനിയർ സിറ്റിസൺസ് സേവിംഗ്സ് സ്കീം",
    "Health insurance deduction (80D)": "ആരോഗ്യ ഇൻഷുറൻസ് കിഴിവ് (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "വർഷത്തെ നിങ്ങളുടെ പെൻഷൻ, പലിശ അല്ലെങ്കിൽ വാടക നൽകുക.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 മാർച്ച് 2027-ന് നിങ്ങളുടെ പ്രായം നൽകുക. പഴയ രീതിയിലെ ഉയർന്ന നികുതിയില്ലാത്ത പരിധി 60-ലും വീണ്ടും 80-ലും തുടങ്ങും.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "വർഷത്തിൽ ഏതെങ്കിലും സമയത്ത് 60 വയസ്സോ അതിൽ കൂടുതലോ ഉള്ളവർക്കാണ് ഈ കാൽക്കുലേറ്റർ. പ്രായം കുറഞ്ഞവർ ആദായനികുതി കാൽക്കുലേറ്റർ ഉപയോഗിക്കുക.",
    "Check the age: it should be your age in years.": "പ്രായം പരിശോധിക്കുക: അത് വർഷങ്ങളിലുള്ള നിങ്ങളുടെ പ്രായമായിരിക്കണം.",
    "Both regimes give the same tax.": "രണ്ട് രീതിയിലും നികുതി ഒന്നുതന്നെ.",
    "Non-resident.": "നോൺ-റസിഡന്റ്.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "നോൺ-റസിഡന്റിന് ഉയർന്ന നികുതിയില്ലാത്ത പരിധിയോ 80TTB-യോ റിബേറ്റോ ഇല്ല, അതിനാൽ പഴയ രീതി ₹2.5 ലക്ഷത്തിൽ തുടങ്ങും.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "വർഷത്തെ നിങ്ങളുടെ നികുതി പൂജ്യമാണ്, അതിനാൽ പലിശയിലെ TDS ഒഴിവാക്കാൻ ഓരോ ബാങ്കിനും Form 121 ഡിക്ലറേഷൻ (പഴയ Form 15H) നൽകാം.",
    "No advance tax.": "മുൻകൂർ നികുതിയില്ല.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "നിങ്ങൾ ബിസിനസ് വരുമാനമില്ലാത്ത 60 വയസ്സോ അതിൽ കൂടുതലോ ഉള്ള റസിഡന്റാണ്, അതിനാൽ ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് അടയ്ക്കേണ്ടത് ഒറ്റത്തവണയായി അടയ്ക്കാം.",
    "Advance tax applies.": "മുൻകൂർ നികുതി ബാധകം.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ബിസിനസ് അല്ലെങ്കിൽ പ്രൊഫഷണൽ വരുമാനമുണ്ടെങ്കിൽ മുതിർന്ന പൗരന്റെ ഇളവ് നഷ്ടമാകും, അതിനാൽ TDS കഴിഞ്ഞ് ബാക്കിയുള്ള നികുതി ₹10,000-ഓ അതിൽ കൂടുതലോ ആണെങ്കിൽ ഗഡുക്കളായി അടയ്ക്കുക.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "നോൺ-റസിഡന്റ് എന്ന നിലയിൽ, TDS കഴിഞ്ഞ് ബാക്കിയുള്ള നികുതി ₹10,000-ഓ അതിൽ കൂടുതലോ ആണെങ്കിൽ ഗഡുക്കളായി അടയ്ക്കുക.",
    "You may not need to file a return.": "നിങ്ങൾ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടി വരില്ല.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 വയസ്സോ അതിൽ കൂടുതലോ ആണെങ്കിൽ, പെൻഷനും പലിശയും മാത്രമാണ് വരുമാനമെങ്കിൽ, എല്ലാം പെൻഷൻ നൽകുന്ന ഒരേ ബാങ്കിലാണെങ്കിൽ, ആ ബാങ്കിന് Form 125 (Form 12BBA-ക്ക് പകരം വന്നത്) നൽകാം, ബാങ്ക് നിങ്ങളുടെ നികുതി പിടിക്കും. അധിക നികുതിയുടെ റീഫണ്ട് വേണമെങ്കിലോ മറ്റ് വരുമാനമുണ്ടെങ്കിലോ ഫയൽ ചെയ്യണം.",
    "The no-return rule for age 75 and over does not apply yet.": "75-ഉം അതിനു മുകളിലുമുള്ളവർക്കുള്ള റിട്ടേൺ വേണ്ടാത്ത നിയമം ഇതുവരെ ബാധകമല്ല.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ഇതിന് പെൻഷനും പലിശയും മാത്രമേ ഉണ്ടാകാവൂ, പലിശ പെൻഷൻ നൽകുന്ന അതേ ബാങ്കിൽ നിന്ന്, വാടക, SCSS, ആന്വിറ്റി പോലുള്ള മറ്റ് വരുമാനം ഇല്ലാതെ.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ഇതിന് പെൻഷനും പലിശയും മാത്രമേ ഉണ്ടാകാവൂ, പലിശ പെൻഷൻ നൽകുന്ന അതേ ബാങ്കിൽ നിന്ന്, വാടക, SCSS, ആന്വിറ്റി പോലുള്ള മറ്റ് വരുമാനം ഇല്ലാതെ. നിങ്ങളുടെ പെൻഷനും പലിശയും ഒരു ബാങ്കിലാണെങ്കിൽ ബോക്സിൽ ടിക്ക് ചെയ്യുക.",
    "Taxed as salary": "ശമ്പളമായി നികുതി ബാധകം", "Standard deduction on it": "അതിന്മേലുള്ള സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ",
    "Bank, co-operative and post office deposit interest": "ബാങ്ക്, സഹകരണ ബാങ്ക്, പോസ്റ്റ് ഓഫീസ് നിക്ഷേപ പലിശ",
    "SCSS interest": "SCSS പലിശ", "No standard deduction": "സ്റ്റാൻഡേർഡ് ഡിഡക്ഷൻ ഇല്ല",
    "Rent after the 30% deduction": "30% കിഴിവിന് ശേഷമുള്ള വാടക",
    "New regime: income taxed at slab rates": "പുതിയ രീതി: സ്ലാബ് നിരക്കിൽ നികുതി ചുമത്തുന്ന വരുമാനം",
    "New regime: tax with cess": "പുതിയ രീതി: സെസ് ഉൾപ്പെടെ നികുതി",
    "Old regime: income before deductions": "പഴയ രീതി: കിഴിവുകൾക്ക് മുമ്പുള്ള വരുമാനം",
    "Less 80TTB": "കുറയ്ക്കുക: 80TTB", "Less other old-regime deductions": "കുറയ്ക്കുക: പഴയ രീതിയിലെ മറ്റ് കിഴിവുകൾ",
    "80C, 80D and the like": "80C, 80D തുടങ്ങിയവ",
    "Old regime: income taxed at slab rates": "പഴയ രീതി: സ്ലാബ് നിരക്കിൽ നികുതി ചുമത്തുന്ന വരുമാനം",
    "Old regime: tax with cess": "പഴയ രീതി: സെസ് ഉൾപ്പെടെ നികുതി", "The cheaper regime": "ചെലവ് കുറഞ്ഞ രീതി",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS പിടിച്ചാലും ഇല്ലെങ്കിലും പലിശയ്ക്ക് നികുതി ബാധകമാണ്; നിങ്ങളുടെ Form 26AS, AIS എന്നിവ പരിശോധിക്കുക. വാടക 30% കിഴിവിന് ശേഷം, മുനിസിപ്പൽ നികുതി ഇല്ലാതെയാണ് കാണിച്ചിരിക്കുന്നത്; ഭവന വായ്പ പലിശയ്ക്കുള്ള കിഴിവ് പഴയ രീതിയിലെ കിഴിവുകളിൽ ചേർക്കുക.",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "നിങ്ങളുടെ നികുതി: $2 രീതിയിൽ <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "നിങ്ങളുടെ നികുതി: $2 രീതിയിൽ $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "നികുതിയില്ല: $1 രീതിയിൽ <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "നികുതിയില്ല: $1 രീതിയിൽ ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 രീതി $2 കുറവാണ്."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "നിങ്ങളുടെ ബാങ്ക്, സഹകരണ ബാങ്ക്, പോസ്റ്റ് ഓഫീസ് നിക്ഷേപ പലിശയിൽ $1$2 പഴയ രീതിയിൽ കിഴിവായി ലഭിക്കും. ആന്വിറ്റിയും മറ്റ് വരുമാനവും കണക്കാക്കില്ല."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "നിങ്ങളുടെ $1 നിക്ഷേപ പലിശ മുഴുവനും ഒരു ബാങ്കിലാണെങ്കിൽ, അത് ₹1 ലക്ഷത്തിന് മുകളിലായതിനാൽ Form 121 നൽകിയില്ലെങ്കിൽ ആ ബാങ്ക് 10% TDS ($2) പിടിക്കും. പല ബാങ്കുകളിലെ പലിശ ബാങ്ക് തിരിച്ചാണ് കണക്കാക്കുന്നത്."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "ഓരോ ബാങ്കിലും പോസ്റ്റ് ഓഫീസിലും സഹകരണ ബാങ്കിലും വർഷം ₹1 ലക്ഷമോ അതിൽ കുറവോ ആയിരിക്കുന്നിടത്തോളം നിങ്ങളുടെ $1 നിക്ഷേപ പലിശയ്ക്ക് TDS ഇല്ല."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "പുതിയ രീതിയിൽ $1, പഴയതിൽ $2, പരമാവധി പെൻഷൻ തുക"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 വരെ പൂജ്യം; റിബേറ്റ് $2 വരെയുള്ള വരുമാനം നികുതിയില്ലാത്തതാക്കും"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "നിക്ഷേപ പലിശയുടെയും SCSS പലിശയുടെയും $1 വരെ"),
    (r"^Nil up to " + A + r" for your age$", "നിങ്ങളുടെ പ്രായത്തിന് $1 വരെ പൂജ്യം"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 വയസ്സ് നിങ്ങളെ $2 വിഭാഗത്തിലാക്കുന്നു: പഴയ രീതിയിൽ വരുമാനത്തിന്റെ ആദ്യ $3 നികുതിയില്ലാത്തതാണ്."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 വയസ്സ് നിങ്ങളെ $2 വിഭാഗത്തിലാക്കുന്നു: പഴയ രീതിയിൽ വരുമാനത്തിന്റെ ആദ്യ $3 റസിഡന്റുകൾക്ക് മാത്രം നികുതിയില്ലാത്തതാണ്, അതിനാൽ നോൺ-റസിഡന്റുകൾക്ക് ₹2.5 ലക്ഷത്തിൽ തുടങ്ങും."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "$1-ൽ മുതിർന്ന പൗരൻ എന്ന നിലയിൽ എന്റെ നികുതി: $3 രീതിയിൽ $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ആന്വിറ്റി അല്ലെങ്കിൽ വാടക",
    "Open if you have any other income":
        "മറ്റ് വരുമാനം ഉണ്ടെങ്കിൽ തുറക്കുക",
})
