"""Malayalam page ml/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from tools.i18n.ml.ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="അനുമാനിത നികുതി (presumptive tax) കാൽക്കുലേറ്റർ",
    title=f"അനുമാനിത നികുതി കാൽക്കുലേറ്റർ: 44AD, 44ADA, 44AE, മലയാളത്തിൽ, {Y} | {C.SITE_NAME}",
    desc="ചെറുകിട ബിസിനസ്, പ്രൊഫഷൻ അല്ലെങ്കിൽ ചരക്ക് വാഹനങ്ങളുടെ വരവ് നൽകുക: 44AD, 44ADA അല്ലെങ്കിൽ 44AE പ്രകാരം കണക്കാക്കുന്ന ലാഭം, രണ്ട് രീതികളിലുമുള്ള നികുതി, യഥാർത്ഥ ലാഭവുമായുള്ള താരതമ്യം.",
    blurb="44AD, 44ADA അല്ലെങ്കിൽ 44AE പ്രകാരം കണക്കാക്കുന്ന ലാഭവും രണ്ട് രീതികളിലുമുള്ള നികുതിയും.",
    h1="അനുമാനിത നികുതി (presumptive tax) കാൽക്കുലേറ്റർ",
    lede="ചെറുകിട ബിസിനസുകാർ, നിർദ്ദിഷ്ട പ്രൊഫഷണലുകൾ, 10 വരെ ചരക്ക് വാഹനങ്ങളുടെ ഉടമകൾ എന്നിവർക്ക് കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കുന്നതിന് പകരം വരവിന്റെ ഒരു നിശ്ചിത ഭാഗത്തിന് നികുതി അടയ്ക്കാം. നിങ്ങളുടെ വരവ് നൽകി, നിയമം എത്ര ലാഭം കണക്കാക്കുന്നു, രണ്ട് രീതികളിലും നിങ്ങളുടെ നികുതി എത്ര, യഥാർത്ഥ ലാഭം പ്രഖ്യാപിച്ചാൽ നികുതി കുറയുമോ എന്നിവ കാണുക.",
    small=f"ഒരു വ്യക്തിക്ക് (individual), നികുതി വർഷം {Y}-ലെ വരവോടെ. ബിസിനസ് നഷ്ടം ശമ്പളത്തിൽ നിന്ന് കുറച്ചിട്ടില്ല. " + SHORT,
    secs=[("അനുമാനിത നികുതി എങ്ങനെ പ്രവർത്തിക്കുന്നു", [
        "കണക്കുപുസ്തകങ്ങളിൽ നിന്ന് ലാഭം കണക്കാക്കുന്നതിന് പകരം വരവിന്റെ ഒരു നിശ്ചിത ഭാഗം ലാഭമായി പ്രഖ്യാപിക്കുന്നു: ബിസിനസ്സിൽ 6% അല്ലെങ്കിൽ 8%, പ്രൊഫഷനിൽ 50%, അല്ലെങ്കിൽ ഓരോ ചരക്ക് വാഹനത്തിനും മാസം ഒരു നിശ്ചിത തുക. ചെലവുകളും മൂല്യത്തകർച്ചയും (depreciation) ഇതിനകം കണക്കിലെടുത്തിരിക്കുന്നു.",
        "ബിസിനസ്: ബാങ്ക്, UPI അല്ലെങ്കിൽ കാർഡ് വഴി ലഭിച്ചതിന്റെ 6%, ബാക്കി (പണം) 8%. പരിധി ₹2 കോടി, പണം 5% അല്ലെങ്കിൽ അതിൽ കുറവാണെങ്കിൽ ₹3 കോടി.",
        "പ്രൊഫഷൻ (ഡോക്ടർ, അഭിഭാഷകൻ, എഞ്ചിനീയർ, ആർക്കിടെക്റ്റ്, അക്കൗണ്ടന്റ് തുടങ്ങിയവർ): വരവിന്റെ 50%. പരിധി ₹50 ലക്ഷം, പണം 5% അല്ലെങ്കിൽ അതിൽ കുറവാണെങ്കിൽ ₹75 ലക്ഷം.",
        "ചരക്ക് വാഹനങ്ങൾ: 12,000 കിലോയിൽ കൂടുതലുള്ള വാഹനത്തിന് ഓരോ ടണ്ണിനും മാസം ₹1,000, മറ്റ് ഓരോ വാഹനത്തിനും മാസം ₹7,500. വർഷത്തിൽ ഒരിക്കലും 10-ൽ കൂടുതൽ ആകരുത്.",
        "ഈ ലാഭം നിങ്ങളുടെ ശമ്പളത്തോടും മറ്റ് വരുമാനത്തോടും ചേർത്ത് സ്ലാബ് നിരക്കിൽ നികുതി ബാധകം. ആദായനികുതി നിയമം, 2025-ൽ മൂന്ന് പദ്ധതികളും ഇപ്പോൾ സെക്ഷൻ 58-ലാണ്."]),
          ("ശ്രദ്ധിക്കുക", [
        "ബിസിനസ്സിലോ പ്രൊഫഷനിലോ അനുമാനിത നികുതിയുള്ളവർക്ക് മുൻകൂർ നികുതി മുഴുവനും 15 മാർച്ച് 2027-നകം ഒറ്റത്തവണയായി അടയ്ക്കാം; ചരക്ക് വാഹനങ്ങളുള്ളവർ നാല് ഗഡുക്കളായി അടയ്ക്കണം.",
        "കണക്കാക്കിയ ലാഭത്തേക്കാൾ കുറവ് പ്രഖ്യാപിക്കുകയും ആകെ വരുമാനം അടിസ്ഥാന ഇളവ് പരിധിക്ക് മുകളിലാവുകയും ചെയ്താൽ കണക്കുപുസ്തകങ്ങളും ടാക്സ് ഓഡിറ്റും (tax audit) നിർബന്ധം (സെക്ഷൻ 58(3)).",
        "ബിസിനസ് വരുമാനമുണ്ടെങ്കിൽ, സമയത്ത് ഫയൽ ചെയ്യുന്ന റിട്ടേണിൽ പഴയ രീതി തിരഞ്ഞെടുക്കാത്തിടത്തോളം നിങ്ങൾ പുതിയ രീതിയിലാണ്; പുതിയതിലേക്ക് തിരികെ വരുന്നത് ഒരിക്കൽ മാത്രം.",
        "നോൺ-റസിഡന്റുകൾക്ക് (non-resident) ബിസിനസ്, പ്രൊഫഷൻ പദ്ധതികൾ എടുക്കാനാവില്ല; LLP-കൾക്കും കമ്പനികൾക്കും കഴിയില്ല."])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "അനുമാനിത ലാഭം", "your actual profit": "നിങ്ങളുടെ യഥാർത്ഥ ലാഭം",
    "not change your tax": "നിങ്ങളുടെ നികുതി മാറില്ല", "5% or less": "5% അല്ലെങ്കിൽ അതിൽ കുറവ്", "more than 5%": "5%-ൽ കൂടുതൽ",
    "business": "ബിസിനസ്", "profession": "പ്രൊഫഷൻ", "goods vehicles": "ചരക്ക് വാഹനങ്ങൾ", ", salary": ", ശമ്പളം", ", other income": ", മറ്റ് വരുമാനം",
}

E = {
    # shared by the three pages
    "Tax with cess": "സെസ് ഉൾപ്പെടെ നികുതി", "new regime": "പുതിയ രീതി", "old regime": "പഴയ രീതി",
    "Step": "ഘട്ടം", "How": "എങ്ങനെ", "Share": "വിഹിതം", "All of it": "മുഴുവനും", "Advance tax": "മുൻകൂർ നികുതി",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "നിങ്ങളുടെ ജോലി", "What you do": "നിങ്ങൾ ചെയ്യുന്നത്",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "പ്രൊഫഷൻ: ഡോക്ടർമാർ, അഭിഭാഷകർ, എഞ്ചിനീയർമാർ, ആർക്കിടെക്റ്റുകൾ, അക്കൗണ്ടന്റുമാർ, ടെക്നിക്കൽ കൺസൾട്ടന്റുമാർ, ഇന്റീരിയർ ഡെക്കറേറ്റർമാർ, IT പ്രൊഫഷണലുകൾ, സിനിമാ കലാകാരന്മാർ, കമ്പനി സെക്രട്ടറിമാർ",
    "Business": "ബിസിനസ്", "Profession": "പ്രൊഫഷൻ", "Vehicles": "വാഹനങ്ങൾ",
    "Receipts for tax year 2026-27": "നികുതി വർഷം 2026-27-ലെ വരവ്",
    "Received by bank, UPI or card": "ബാങ്ക്, UPI അല്ലെങ്കിൽ കാർഡ് വഴി ലഭിച്ചത്",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "ബാങ്ക് ട്രാൻസ്ഫർ, UPI, കാർഡ്, അക്കൗണ്ട് പേയീ ചെക്ക് എന്നിവ, വർഷത്തിൽ അല്ലെങ്കിൽ റിട്ടേണിന്റെ അവസാന തീയതിക്കകം ലഭിച്ചത്",
    "Received in cash": "പണമായി ലഭിച്ചത്",
    "Cash, and cheques or drafts that aren’t account payee": "പണം, അക്കൗണ്ട് പേയീ അല്ലാത്ത ചെക്കുകളോ ഡ്രാഫ്റ്റുകളോ",
    "Your goods vehicles": "നിങ്ങളുടെ ചരക്ക് വാഹനങ്ങൾ",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "നിങ്ങൾ സ്വന്തമാക്കിയതോ വാടകയ്ക്ക് നൽകുന്നതോ ലീസിന് നൽകുന്നതോ ആയ ട്രക്കുകൾ, ടെമ്പോകൾ, മറ്റ് ചരക്ക് വാഹനങ്ങൾ. ടാക്സികളോ ബസുകളോ അല്ല.",
    "Vehicle": "വാഹനം", "Type": "തരം", "Weight": "ഭാരം", "Profit taken": "കണക്കാക്കിയ ലാഭം",
    "Gross vehicle weight on the registration certificate": "രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റിലെ മൊത്ത വാഹന ഭാരം",
    "Over 12,000 kg": "12,000 കിലോയിൽ കൂടുതൽ", "12,000 kg or less": "12,000 കിലോയോ അതിൽ കുറവോ",
    "Gross vehicle weight in tonnes": "മൊത്ത വാഹന ഭാരം ടണ്ണിൽ",
    "Heavy vehicles only, for example 16.2": "ഭാരമേറിയ വാഹനങ്ങൾക്ക് മാത്രം, ഉദാഹരണത്തിന് 16.2",
    "Months you owned it in 2026-27": "2026-27-ൽ നിങ്ങൾ സ്വന്തമാക്കിയിരുന്ന മാസങ്ങൾ",
    "A part of a month counts as a whole month": "ഒരു മാസത്തിന്റെ ഭാഗവും മുഴുവൻ മാസമായി കണക്കാക്കും",
    "Add a vehicle": "ഒരു വാഹനം ചേർക്കുക",
    "Your actual profit": "നിങ്ങളുടെ യഥാർത്ഥ ലാഭം",
    "Profit from your books, if you keep them": "കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കുന്നുണ്ടെങ്കിൽ അവയിലെ ലാഭം",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "വരവിൽ നിന്ന് യഥാർത്ഥ ബിസിനസ് ചെലവുകൾ കുറച്ചത്. നഷ്ടം നെഗറ്റീവ് സംഖ്യയായി നൽകുക. അറിയില്ലെങ്കിൽ ശൂന്യമായി വിടുക",
    "Your other income, deductions and tax paid": "നിങ്ങളുടെ മറ്റ് വരുമാനം, കിഴിവുകൾ, അടച്ച നികുതി",
    "Salary for the year": "വർഷത്തെ ശമ്പളം",
    "Gross salary, before the standard deduction": "മൊത്ത ശമ്പളം, സ്റ്റാൻഡേർഡ് ഡിഡക്ഷന് മുമ്പ്",
    "Interest, rent after its 30% deduction, and the rest": "പലിശ, 30% കിഴിവിന് ശേഷമുള്ള വാടക തുടങ്ങിയവ",
    "Deductions, old regime only": "കിഴിവുകൾ, പഴയ രീതിയിൽ മാത്രം",
    "80C, 80D and the rest": "80C, 80D തുടങ്ങിയവ",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D തുടങ്ങിയവ (ഇപ്പോൾ സെക്ഷൻ 123 മുതൽ 154 വരെ)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ഇതിനകം അടച്ച TDS, മുൻകൂർ നികുതി",
    "From your AIS or Form 26AS": "നിങ്ങളുടെ AIS-ൽ നിന്നോ Form 26AS-ൽ നിന്നോ",
    "Do you need a tax audit?": "നിങ്ങൾക്ക് ടാക്സ് ഓഡിറ്റ് ആവശ്യമുണ്ടോ?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ഓരോ ചരക്ക് വാഹനവും ചേർക്കുക: അതിന്റെ തരം, ഭാരം, 2026-27-ൽ നിങ്ങൾ സ്വന്തമാക്കിയിരുന്ന മാസങ്ങൾ.",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27-ലെ നിങ്ങളുടെ വിറ്റുവരവ് നൽകുക: ബാങ്ക്, UPI അല്ലെങ്കിൽ കാർഡ് വഴിയും പണമായും ലഭിച്ചത്.",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27-ലെ നിങ്ങളുടെ ഫീസ് നൽകുക: ബാങ്ക്, UPI അല്ലെങ്കിൽ കാർഡ് വഴിയും പണമായും ലഭിച്ചത്.",
    "Limit for presumptive tax": "അനുമാനിത നികുതി: പരിധി", "Presumptive profit": "അനുമാനിത ലാഭം", "No turnover limit for goods vehicles": "ചരക്ക് വാഹനങ്ങൾക്ക് വിറ്റുവരവ് പരിധിയില്ല",
    "Up to 12 tonnes": "12 ടൺ വരെ", "Up to 10 vehicles at any time.": "ഏത് സമയത്തും 10 വാഹനങ്ങൾ വരെ.",
    "Not a heavy vehicle.": "ഭാരമേറിയ വാഹനമല്ല.",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ടണ്ണോ അതിൽ കുറവോ മൊത്ത ഭാരമുള്ള വാഹനം മാസം ₹7,500 ആയി കണക്കാക്കും, അതാണ് ഉപയോഗിക്കുന്നത്.",
    "A year has 12 months, so months above 12 are left out.": "ഒരു വർഷത്തിൽ 12 മാസമാണ്, അതിനാൽ 12-ന് മുകളിലുള്ള മാസങ്ങൾ ഒഴിവാക്കി.",
    "Turnover": "വിറ്റുവരവ്", "Gross receipts": "മൊത്ത വരവ്",
    "6% of what came in by bank, UPI or card": "ബാങ്ക്, UPI അല്ലെങ്കിൽ കാർഡ് വഴി ലഭിച്ചതിന്റെ 6%",
    "8% of what came in cash": "പണമായി ലഭിച്ചതിന്റെ 8%", "The two added together": "രണ്ടും ചേർത്ത്",
    "Presumptive tax isn’t open to you": "അനുമാനിത നികുതി നിങ്ങൾക്ക് ലഭ്യമല്ല",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ബിസിനസ്, പ്രൊഫഷൻ പദ്ധതികൾ റസിഡന്റുകൾക്ക് മാത്രമാണ്; നോൺ-റസിഡന്റുകൾ കണക്കുപുസ്തകങ്ങളിലെ യഥാർത്ഥ ലാഭത്തിന് നികുതി അടയ്ക്കണം.",
    "Keep books instead.": "പകരം കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കുക.",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "നിങ്ങളുടെ കണക്കുകൾ കാണിക്കുന്നതാണ് നിങ്ങളുടെ ലാഭം. ടാക്സ് ഓഡിറ്റും ആവശ്യമുണ്ടോ എന്ന് ഒരു CA-യോട് പരിശോധിക്കുക.",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "നിങ്ങളുടെ കണക്കുകൾ കാണിക്കുന്നതാണ് നിങ്ങളുടെ ലാഭം. വിറ്റുവരവ് ₹1 കോടിക്ക് മുകളിലാണെങ്കിൽ, അല്ലെങ്കിൽ പണമായുള്ള വരവും ചെലവും ഓരോന്നും 5% അല്ലെങ്കിൽ കുറവാണെങ്കിൽ ₹10 കോടിക്ക് മുകളിലാണെങ്കിൽ, ടാക്സ് ഓഡിറ്റ് ആവശ്യമാണ്: ടാക്സ് ഓഡിറ്റ് ചെക്കറിൽ പരിശോധിക്കുക.",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "നിങ്ങളുടെ കണക്കുകൾ കാണിക്കുന്നതാണ് നിങ്ങളുടെ ലാഭം, ₹50 ലക്ഷത്തിന് മുകളിൽ വരവുള്ളതിനാൽ ടാക്സ് ഓഡിറ്റ് ആവശ്യമാണ്.",
    "Enter your actual profit to see the tax on it.": "അതിന്റെ നികുതി കാണാൻ നിങ്ങളുടെ യഥാർത്ഥ ലാഭം നൽകുക.",
    "TDS and advance tax paid": "അടച്ച TDS, മുൻകൂർ നികുതി", "Advance tax still to pay": "ഇനി അടയ്ക്കാനുള്ള മുൻകൂർ നികുതി",
    "Tax still to pay, no advance tax needed": "ഇനി അടയ്ക്കാനുള്ള നികുതി, മുൻകൂർ നികുതി ആവശ്യമില്ല",
    "Less TDS and advance tax paid": "കുറയ്ക്കുക: അടച്ച TDS, മുൻകൂർ നികുതി",
    "Advance tax to pay": "അടയ്ക്കേണ്ട മുൻകൂർ നികുതി", "Left to pay with your return": "റിട്ടേണിനൊപ്പം അടയ്ക്കാൻ ബാക്കി",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "അനുമാനിത നികുതിയിൽ ഇത് 15 മാർച്ച് 2027-നകം അടയ്ക്കേണ്ടതായിരുന്നു; കുറവിന് പലിശ വരാം",
    "All by 15 March 2027 on presumptive tax": "അനുമാനിത നികുതിയിൽ മുഴുവനും 15 മാർച്ച് 2027-നകം",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 ജൂൺ, സെപ്റ്റംബർ, ഡിസംബർ, മാർച്ച് എന്നിവയ്ക്കകം 15%, 45%, 75%, 100%",
    "Under ₹10,000, so no advance tax": "₹10,000-ൽ താഴെ, അതിനാൽ മുൻകൂർ നികുതിയില്ല",
    "TDS is more than the tax": "TDS നികുതിയേക്കാൾ കൂടുതലാണ്",
    "The old regime costs less.": "പഴയ രീതിയാണ് ചെലവ് കുറഞ്ഞത്.",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ബിസിനസ് വരുമാനമുണ്ടെങ്കിൽ, അവസാന തീയതിക്കകം ഫയൽ ചെയ്യുന്ന റിട്ടേണിൽ പഴയ രീതി തിരഞ്ഞെടുക്കാത്തിടത്തോളം നിങ്ങൾ പുതിയ രീതിയിലാണ് (പഴയ ചട്ടപ്രകാരം Form 10-IEA; ഇപ്പോൾ റിട്ടേണിൽ തന്നെ തിരഞ്ഞെടുക്കാം); പുതിയ രീതിയിലേക്ക് തിരികെ വരാൻ ഒരിക്കൽ മാത്രമേ കഴിയൂ.",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "മുൻകൂർ നികുതി വൈകി അടച്ചാൽ 1% പലിശ; 31 മാർച്ചിന് ശേഷം അടയ്ക്കുന്നതുവരെ മാസം 1%.",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "വാഹനം $1"),
    (r"^Vehicle (\d+), heavy$", "വാഹനം $1, ഭാരമേറിയത്"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "വാഹനം $1, ഭാരമേറിയത്, $2 ടൺ"),
    (r"^Vehicle (\d+), not heavy$", "വാഹനം $1, ഭാരമേറിയതല്ല"),
    (r"^([\d.]+) tonnes$", "$1 ടൺ"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ടൺ × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "$2-ൽ വാഹനം $1 നിങ്ങൾ സ്വന്തമാക്കിയിരുന്ന മാസങ്ങൾ നൽകുക."),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "വാഹനം $1-ന്റെ മൊത്ത ഭാരം ടണ്ണിൽ നൽകുക."),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "വർഷത്തിലെ എല്ലാ സമയത്തും 10-ഓ അതിൽ കുറവോ വാഹനങ്ങൾ ഉള്ളവർക്ക് മാത്രമാണ് ഈ പദ്ധതി. ഒരേസമയം 10-ൽ കൂടുതൽ ഇല്ലായിരുന്നെങ്കിൽ ഈ $1 വാഹനങ്ങൾ പ്രശ്നമല്ല."),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "നിങ്ങൾ $1 ചരക്ക് വാഹനങ്ങൾ നൽകി. വർഷത്തിൽ ഏത് സമയത്തും 10-ഓ അതിൽ കുറവോ ഉള്ളവർക്ക് മാത്രമാണ് ഈ പദ്ധതി, അതിനാൽ ഒരേസമയം 10-ൽ കൂടുതൽ ഉണ്ടായിരുന്നെങ്കിൽ ഇത് ലഭ്യമല്ല."),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "അതിൽ പണം $1 ആണ്, $2, അതിനാൽ പരിധി $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1-ന്റെ 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "നിങ്ങളുടെ വിറ്റുവരവായ $1, $2 എന്ന പരിധിക്ക് മുകളിലാണ്."),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "നിങ്ങളുടെ വിറ്റുവരവായ $1, $2 എന്ന പരിധിക്ക് മുകളിലാണ്; 5%-ൽ കൂടുതൽ പണമായി ലഭിച്ചതിനാലാണ് ഈ പരിധി ബാധകമാകുന്നത്."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "നിങ്ങളുടെ വരവായ $1, $2 എന്ന പരിധിക്ക് മുകളിലാണ്."),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "നിങ്ങളുടെ വരവായ $1, $2 എന്ന പരിധിക്ക് മുകളിലാണ്; 5%-ൽ കൂടുതൽ പണമായി ലഭിച്ചതിനാലാണ് ഈ പരിധി ബാധകമാകുന്നത്."),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1-ൽ അനുമാനിത നികുതി എനിക്ക് ലഭ്യമല്ല."),
    (r"^Your tax: <em>" + A + r"</em>$", "നിങ്ങളുടെ നികുതി: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "നിങ്ങളുടെ നികുതി: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$2 എന്ന $1 അനുസരിച്ച്, $3 രീതിയിൽ; ഇത് $5 രീതിയേക്കാൾ $4 കുറവാണ്."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$2 എന്ന $1 അനുസരിച്ച്, രണ്ട് രീതിയിലും ഒന്നുതന്നെ."),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$2 എന്ന $1 അനുസരിച്ച്. ഒരു രീതിയിലും നികുതിയില്ല."),
    (r"^Tax, (new|old) regime$", "നികുതി, $1 രീതി"),
    (r"^Tax in the (new|old) regime$", "$1 രീതിയിലെ നികുതി"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "സ്ലാബ് നിരക്കിൽ നിങ്ങളുടെ $1 ലാഭം$2$3"),
    (r"^Your books show less: " + A + r"\.$", "നിങ്ങളുടെ കണക്കുപുസ്തകങ്ങൾ കുറവ് കാണിക്കുന്നു: $1."),
    (r"^cut your tax by " + A + r"$", "നിങ്ങളുടെ നികുതി $1 കുറയും"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "നിങ്ങളുടെ ആകെ വരുമാനമായ $1, $2 എന്ന അടിസ്ഥാന ഇളവിന് മുകളിലായതിനാൽ കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കുകയും ടാക്സ് ഓഡിറ്റ് നടത്തുകയും വേണം (സെക്ഷൻ 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കണം; ആകെ വരുമാനം $1 എന്ന അടിസ്ഥാന ഇളവിനുള്ളിലായതിനാൽ ഓഡിറ്റ് വേണ്ട"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1-ന് പകരം അത് പ്രഖ്യാപിച്ചാൽ $2, പക്ഷേ $3. കഴിഞ്ഞ അഞ്ച് വർഷങ്ങളിൽ ഏതെങ്കിലുമൊന്നിൽ പദ്ധതി ഉപയോഗിച്ചിരുന്നെങ്കിൽ, അടുത്ത അഞ്ച് വർഷത്തേക്ക് അത് ഉപയോഗിക്കാനുമാവില്ല."),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1-ന് പകരം അത് പ്രഖ്യാപിച്ചാൽ $2, പക്ഷേ $3."),
    (r"^Your books show more: " + A + r"\.$", "നിങ്ങളുടെ കണക്കുപുസ്തകങ്ങൾ കൂടുതൽ കാണിക്കുന്നു: $1."),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "നിങ്ങൾ യഥാർത്ഥത്തിൽ എത്ര സമ്പാദിച്ചാലും പദ്ധതി $1 ആണ് ലാഭമായി എടുക്കുന്നത്; വേണമെങ്കിൽ കൂടുതൽ പ്രഖ്യാപിക്കാം."),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1-നകം: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1-നകം"),
    (r"^(\d+%) in all$", "ആകെ $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1-നകം"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "വൈകി: അവസാന തീയതി കഴിഞ്ഞു; ₹1,000 ഫീസോടെ (വരുമാനം ₹5 ലക്ഷത്തിന് മുകളിലാണെങ്കിൽ ₹5,000) $1 വരെ വൈകിയ റിട്ടേൺ ഫയൽ ചെയ്യാം"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "കുറഞ്ഞത് $1 പ്രഖ്യാപിക്കുന്നിടത്തോളം കണക്കുപുസ്തകങ്ങളോ ഓഡിറ്റോ ആവശ്യമില്ല. $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "കണക്കുപുസ്തകങ്ങളോ ഓഡിറ്റോ ആവശ്യമില്ല. $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "നിങ്ങളുടെ ആകെ വരുമാനം $1 വരെയാണെങ്കിൽ, ഹ്രസ്വകാല മൂലധന നേട്ടമില്ലെങ്കിൽ, രണ്ടിൽ കൂടുതൽ വീടുകളില്ലെങ്കിൽ, $2-ൽ കൂടുതൽ കാർഷിക വരുമാനമില്ലെങ്കിൽ ITR-4 (Sugam) ഫയൽ ചെയ്യുക (മറ്റ് നിബന്ധനകൾ $3ITR ഫോം ഫൈൻഡർ$4 പരിശോധിക്കും); അല്ലെങ്കിൽ ITR-3, $5."),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "വിറ്റുവരവ് ₹20 ലക്ഷത്തിന് മുകളിൽ: GST രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ എന്ന് $1GST രജിസ്ട്രേഷൻ ചെക്കറിൽ$2 പരിശോധിക്കുക."),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "വിറ്റുവരവ് ₹10 ലക്ഷത്തിന് മുകളിൽ: മണിപ്പൂർ, മിസോറം, നാഗാലാൻഡ്, ത്രിപുര എന്നിവിടങ്ങളിൽ സേവനങ്ങൾ നൽകുന്ന ബിസിനസിന് ₹10 ലക്ഷം മുതൽ GST രജിസ്ട്രേഷൻ വേണം; $1GST രജിസ്ട്രേഷൻ ചെക്കറിൽ$2 പരിശോധിക്കുക."),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1-ലെ എന്റെ അനുമാനിത ലാഭം $2 ആണ്. എന്റെ ആദായനികുതി: $4 രീതിയിൽ $3."),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "എന്റെ ആദായനികുതി: $2 രീതിയിൽ $1."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "കട, കച്ചവടം, വർക്ക്ഷോപ്പ്, ഭക്ഷണക്കട അല്ലെങ്കിൽ കരാർ പണി: ബിസിനസ് തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ സ്വന്തം ട്രക്കോ ടെമ്പോയോ: വാഹനങ്ങൾ തിരഞ്ഞെടുക്കുക.",
})
