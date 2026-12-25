"""Malayalam page ml/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'പിഴയും അതിന്റെ ഇളവും',
    title=f'വരുമാനം കുറച്ചോ തെറ്റായോ കാണിച്ചതിനുള്ള പിഴയും ഇളവും, രണ്ട് നിയമങ്ങളിലും' + ' | ' + C.SITE_NAME,
    desc=f'അസസ്മെന്റ് ഉത്തരവിൽ വരുമാനം കൂടിയോ? കുറച്ചോ തെറ്റായോ കാണിച്ചതിനുള്ള പിഴ എത്ര, ഇളവിന്റെ വഴി തുറന്നിട്ടുണ്ടോ, അതിന്റെ ചെലവ്, അപേക്ഷയുടെ അവസാന തീയതി എന്നിവ കാണുക.',
    blurb=f'വരുമാനം കുറച്ചോ തെറ്റായോ കാണിച്ചതിനുള്ള പിഴ, അപ്പീലിന് പകരം നികുതി അടച്ച് അതിന്റെ ഇളവ്, രണ്ട് നിയമങ്ങളിലും.',
    h1=f'പിഴയും അതിന്റെ ഇളവും',
    lede=f'അസസ്മെന്റ് ഉത്തരവ് നിങ്ങളുടെ വരുമാനം കൂട്ടി, പിഴ നോട്ടീസ് വന്നേക്കാം. നിങ്ങളുടെ റിട്ടേണിലെയും ഉത്തരവിലെയും തുകകൾ നൽകുക: കുറച്ചോ തെറ്റായോ കാണിച്ചതിനുള്ള പിഴ, ഇളവിന്റെ വഴി തുറന്നിട്ടുണ്ടോ, അതിന് എത്ര വേണം, അപേക്ഷയുടെ അവസാന തീയതി.',
    small=f'മുതിർന്ന പൗരനല്ലാത്ത താമസക്കാരനായ വ്യക്തിക്ക്, സ്ലാബ് നിരക്കിലുള്ള വരുമാനത്തിന് (സെക്ഷൻ 195 വരുമാനം അതിന്റെ സ്വന്തം നിരക്കിൽ). പിഴ മുഴുവൻ വ്യത്യാസത്തിലും കണക്കാക്കി; എത്ര വരുമാനം കുറച്ച് കാണിച്ചു എന്ന് ഉത്തരവാണ് തീരുമാനിക്കുന്നത്. പലിശ കണക്കാക്കിയിട്ടില്ല.' + ' ' + SHORT,
    secs=[
        (f'ഇത് എങ്ങനെ കണക്കാക്കുന്നു', [
            f'അസസ്മെന്റിൽ റിട്ടേണിനേക്കാൾ കൂടുതൽ വരുമാനം കണ്ടെത്തിയാൽ ആ വ്യത്യാസമാണ് കുറച്ച് കാണിച്ച വരുമാനം. പിഴ അതിന്മേലുള്ള നികുതിയുടെ {p50}, തെറ്റായ വിവരമാണെങ്കിൽ (misreporting) {p200}: വസ്തുതകൾ മറച്ചുവെക്കൽ, നിക്ഷേപമോ വരവോ രേഖപ്പെടുത്താതിരിക്കൽ, വ്യാജ എൻട്രികൾ, തെളിവില്ലാത്ത ചെലവ്, നികുതി വർഷം 2026-27 മുതൽ റിട്ടേണിൽ ഇല്ലാത്ത സെക്ഷൻ 195 വരുമാനം (ആദായനികുതി നിയമം, 2025 സെക്ഷൻ 439; മുമ്പ് 1961 നിയമത്തിലെ സെക്ഷൻ 270A).',
            f'പിഴയ്ക്ക് പകരം നിങ്ങൾക്ക് അസസ്സിങ് ഓഫീസർക്ക് അപേക്ഷ നൽകാം, ഉത്തരവിലെ നികുതിയും പലിശയും ഡിമാൻഡ് നോട്ടീസിലെ തീയതിക്കകം അടയ്ക്കുകയും അപ്പീൽ നൽകാതിരിക്കുകയും ചെയ്താൽ. തെറ്റായ വിവരത്തിന്റെ കേസിൽ പിഴയ്ക്ക് പകരം കുറച്ച് കാണിച്ച വരുമാനത്തിന്റെ നികുതിയുടെ {p100} അധിക ആദായനികുതിയും അടയ്ക്കണം (സെക്ഷൻ 195 വരുമാനത്തിന് {p120}). ധനകാര്യ നിയമം, 2026 ഈ വഴി തെറ്റായ വിവരത്തിന്റെ കേസുകൾക്കും തുറന്നു: 2025 നിയമത്തിലെ സെക്ഷൻ 440, 1961 നിയമത്തിലെ സെക്ഷൻ 270AA.',
            f'ഉത്തരവ് കിട്ടിയ മാസം അവസാനിച്ച് ഒരു മാസത്തിനകം അപേക്ഷ നൽകണം. അപേക്ഷ കിട്ടിയ മാസം അവസാനിച്ച് മൂന്ന് മാസത്തിനകം ഓഫീസർ തീരുമാനിക്കും.',
        ]),
        (f'തീരുമാനിക്കുന്നതിന് മുമ്പ്', [
            f'ഇളവിന്റെ വഴി എന്നാൽ അപ്പീൽ ഉപേക്ഷിക്കൽ. വസ്തുതകൾ പ്രകാരമോ നിയമപ്രകാരമോ വരുമാനം തെറ്റായി ചേർത്തതാണെങ്കിൽ, ലാഭിക്കുന്ന പിഴയേക്കാൾ അപ്പീൽ കൂടുതൽ ഗുണം ചെയ്തേക്കാം. ഒരു ചാർട്ടേഡ് അക്കൗണ്ടന്റിനോടോ നികുതി അഭിഭാഷകനോടോ ഒപ്പം ഉത്തരവ് വായിക്കുക.',
            f'അധ്യായം XXII പ്രകാരം പ്രോസിക്യൂഷൻ നടപടി തുടങ്ങിയാൽ ഇളവ് ലഭിക്കില്ല (സെക്ഷൻ 440(4); 1961 നിയമത്തിൽ സെക്ഷൻ 270AA(3A)).',
            f'അപേക്ഷ തള്ളിയാൽ, അതിനെടുത്ത സമയം അപ്പീലിന്റെ സമയപരിധിയിൽ കണക്കാക്കില്ല (സെക്ഷൻ 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ഉത്തരവ്',
    'Tax year of the order':
        'ഉത്തരവിന്റെ നികുതി വർഷം',
    'What the order says':
        'ഉത്തരവിൽ എന്താണ് പറയുന്നത്',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'തെറ്റായ വിവരം (misreporting) സെക്ഷൻ 439(11)-ലെ കേസുകളിൽ ഒന്നാണ്, ഉദാഹരണത്തിന് വസ്തുതകൾ മറച്ചുവെക്കൽ അല്ലെങ്കിൽ കണക്കുപുസ്തകത്തിലെ വ്യാജ എൻട്രികൾ.',
    'Under-reporting':
        'കുറച്ച് കാണിക്കൽ',
    'Misreporting':
        'തെറ്റായ വിവരം നൽകൽ',
    'Unexplained income (section 195)':
        'ഉറവിടമില്ലാത്ത വരുമാനം (സെക്ഷൻ 195)',
    'Date you received the order':
        'ഉത്തരവ് കിട്ടിയ തീയതി',
    'The assessment or reassessment order with its demand notice':
        'അസസ്മെന്റ് അല്ലെങ്കിൽ റീഅസസ്മെന്റ് ഉത്തരവ്, ഡിമാൻഡ് നോട്ടീസിനൊപ്പം',
    'Tax and interest in the order':
        'ഉത്തരവിലെ നികുതിയും പലിശയും',
    'Paid in time, or still in time':
        'സമയത്ത് അടച്ചു, അല്ലെങ്കിൽ ഇനിയും സമയമുണ്ട്',
    'Not paid in time':
        'സമയത്ത് അടച്ചില്ല',
    'Appeal against the order':
        'ഉത്തരവിനെതിരെ അപ്പീൽ',
    'No appeal':
        'അപ്പീൽ ഇല്ല',
    'Appeal filed':
        'അപ്പീൽ നൽകി',
    'Income':
        'വരുമാനം',
    'Did you file a return?':
        'നിങ്ങൾ റിട്ടേൺ ഫയൽ ചെയ്തിരുന്നോ?',
    'Answer No also if you filed only after a reassessment notice.':
        'റീഅസസ്മെന്റ് നോട്ടീസിന് ശേഷം മാത്രമാണ് ഫയൽ ചെയ്തതെങ്കിലും ഇല്ല തിരഞ്ഞെടുക്കുക.',
    'Income in your return':
        'നിങ്ങളുടെ റിട്ടേണിലെ വരുമാനം',
    'Total income as processed, in the intimation':
        'ഇന്റിമേഷനിൽ പ്രോസസ്സ് ചെയ്ത മൊത്തം വരുമാനം',
    'Income in the order':
        'ഉത്തരവിലെ വരുമാനം',
    'Total income assessed or reassessed':
        'അസസ് ചെയ്തതോ റീഅസസ് ചെയ്തതോ ആയ മൊത്തം വരുമാനം',
    'Tax regime':
        'നികുതി സമ്പ്രദായം',
    'Penalty and waiver':
        'പിഴയും ഇളവും',
    'Enter the income in the order to see the penalty.':
        'പിഴ കാണാൻ ഉത്തരവിലെ വരുമാനം നൽകുക.',
    'No under-reported income on these figures':
        'ഈ തുകകളിൽ കുറച്ച് കാണിച്ച വരുമാനം ഇല്ല',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ഉത്തരവിലെ വരുമാനം നിങ്ങളുടെ റിട്ടേണിലെ വരുമാനത്തേക്കാൾ കൂടുതലല്ല (റിട്ടേൺ ഇല്ലെങ്കിൽ അടിസ്ഥാന ഇളവ് പരിധിയേക്കാൾ).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ഇത് വിവരം മാത്രം, ഉപദേശമല്ല. നികുതി അടച്ച് അപേക്ഷിക്കണോ അപ്പീൽ നൽകണോ എന്നത് ഉത്തരവിന്റെ ഗുണദോഷങ്ങളെ ആശ്രയിച്ചിരിക്കുന്നു: ഒരു ചാർട്ടേഡ് അക്കൗണ്ടന്റിനോ നികുതി അഭിഭാഷകനോ നിങ്ങളോടൊപ്പം അത് വായിക്കാം.',
    'An appeal has been filed; the waiver needs no appeal.':
        'അപ്പീൽ നൽകിക്കഴിഞ്ഞു; ഇളവിന് അപ്പീൽ ഉണ്ടാകരുത്.',
    'The tax and interest were not paid in time.':
        'നികുതിയും പലിശയും സമയത്ത് അടച്ചിട്ടില്ല.',
    'Enter the date you received the order to see the last day to apply.':
        'അപേക്ഷയുടെ അവസാന തീയതി കാണാൻ ഉത്തരവ് കിട്ടിയ തീയതി നൽകുക.',
    'Under-reported income':
        'കുറച്ച് കാണിച്ച വരുമാനം',
    'Tax on under-reported income':
        'കുറച്ച് കാണിച്ച വരുമാനത്തിന്റെ നികുതി',
    'Additional income-tax in lieu':
        'പിഴയ്ക്ക് പകരം അധിക ആദായനികുതി',
    'Saved by the waiver route':
        'ഇളവിന്റെ വഴിയിലൂടെ ലാഭം',
    'Last day to apply':
        'അപേക്ഷയുടെ അവസാന തീയതി',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ഈ തുകകൾ ഏകദേശ കണക്കാണ്; യഥാർത്ഥ തുകകൾ പിഴ ഉത്തരവും ഡിമാൻഡ് നോട്ടീസും തീരുമാനിക്കും.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'സെക്ഷൻ 440, ധനകാര്യ നിയമം, 2026 മാറ്റിയ പ്രകാരം: നികുതിയും പലിശയും ഡിമാൻഡ് നോട്ടീസിലെ തീയതിക്കകം അടയ്ക്കുക, പിഴയ്ക്ക് പകരമുള്ള അധിക ആദായനികുതി ഉണ്ടെങ്കിൽ അതും അതേ കാലയളവിൽ അടയ്ക്കുക, അപ്പീൽ നൽകരുത്, ഉത്തരവ് കിട്ടിയ മാസം അവസാനിച്ച് ഒരു മാസത്തിനകം അപേക്ഷിക്കുക.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ഇത് സെക്ഷൻ 270(10) അസസ്മെന്റിനോ സെക്ഷൻ 279 റീഅസസ്മെന്റിനോ ബാധകമാണ്. സെക്ഷൻ 271 ബെസ്റ്റ് ജഡ്ജ്മെന്റ് (best judgment) അസസ്മെന്റ് ഇതിൽ പേരെടുത്ത് പറയുന്നില്ല.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ഇത് സെക്ഷൻ 143(3) അസസ്മെന്റിനോ സെക്ഷൻ 147 റീഅസസ്മെന്റിനോ ബാധകമാണ്. സെക്ഷൻ 144 ബെസ്റ്റ് ജഡ്ജ്മെന്റ് (best judgment) അസസ്മെന്റ് ഇതിൽ പേരെടുത്ത് പറയുന്നില്ല.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ക്ലോസ് (g) 2025 നിയമത്തിൽ മാത്രമേ ഉള്ളൂ, അതിനാൽ 1961 നിയമ വർഷത്തിന് ഇത് തെറ്റായ വിവരത്തിന്റെ കേസായി കണക്കാക്കി.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'അധ്യായം XXII പ്രകാരം പ്രോസിക്യൂഷൻ നടപടി തുടങ്ങിയാൽ ഇളവ് ലഭിക്കില്ല (സെക്ഷൻ 440(4); 1961 നിയമത്തിൽ സെക്ഷൻ 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'കുറച്ച് കാണിച്ച വരുമാനത്തിന്റെ നികുതി സെക്ഷൻ 439(12) പ്രകാരം: റിട്ടേണിലെ വരുമാനവും കുറച്ച് കാണിച്ച വരുമാനവും ചേർത്തുള്ള നികുതി, കുറവ് റിട്ടേണിലെ വരുമാനത്തിന്റെ നികുതി; റിട്ടേൺ ഇല്ലെങ്കിൽ റിട്ടേൺ വരുമാനത്തിന് പകരം അടിസ്ഥാന ഇളവ് പരിധി. ആ വർഷത്തെ സ്ലാബ് നിരക്കുകളും സെസും ചേർത്ത്, മുതിർന്ന പൗരനല്ലാത്ത താമസക്കാരനായ വ്യക്തിക്ക്.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'ഓഫീസർ സദുദ്ദേശ്യത്തോടെ വിശദീകരിച്ചതായി അംഗീകരിക്കുന്ന തുകകൾ, ചില എസ്റ്റിമേറ്റുകൾ, ചില ട്രാൻസ്ഫർ പ്രൈസിങ് കൂട്ടിച്ചേർക്കലുകൾ ഇതിൽ പെടില്ല (സെക്ഷൻ 439(8)). ഈ പേജ് മുഴുവൻ വ്യത്യാസവും എടുക്കുന്നു; യഥാർത്ഥ തുക ഉത്തരവ് തീരുമാനിക്കും.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ആദായനികുതി നിയമം, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'നികുതി വർഷം $1 മുതൽ ആദായനികുതി നിയമം, 2025 ബാധകം; അതിന് മുമ്പുള്ള വർഷങ്ങൾ ആദായനികുതി നിയമം, 1961-ന് കീഴിൽ തന്നെ തുടരും.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'പിഴ: $1$2$3. ഇളവിന്റെ വഴി: അതിന് പകരം $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'പിഴ: $1$2$3. ഇളവിന്റെ വഴി: അധിക നികുതി ഇല്ല'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'പിഴ: $1$2$3. ഇളവിന്റെ വഴി അടഞ്ഞു'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1-നകം അസസ്സിങ് ഓഫീസർക്ക് അപേക്ഷ നൽകുക (ആദായനികുതി നിയമം, $3 സെക്ഷൻ $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'അപേക്ഷയുടെ അവസാന തീയതി $1 ആയിരുന്നു.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'പിഴ, ആ നികുതിയുടെ $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'പിഴയ്ക്ക് പകരം അധിക ആദായനികുതി, ആ നികുതിയുടെ $1'),
    (r"^Last day to apply: " + D + r"$",
     'അപേക്ഷയുടെ അവസാന തീയതി: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'ആദായനികുതി നിയമം, 2025 സെക്ഷൻ 439: പിഴ കുറച്ച് കാണിച്ച വരുമാനത്തിന് അടയ്ക്കേണ്ട നികുതിയുടെ $1 (ഉപവകുപ്പ് (9)), തെറ്റായ വിവരമാണെങ്കിൽ $2 (ഉപവകുപ്പുകൾ (10), (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'സെക്ഷൻ 195(1)(b) വരുമാനം സെക്ഷൻ 439(11)(g) പ്രകാരം തെറ്റായ വിവരമാണ്, ഇത് ധനകാര്യ നിയമം, 2026 ചേർത്തതാണ്: അധിക ആദായനികുതി $1. ഇവിടെ അതിന്റെ നികുതി സെക്ഷൻ 195 നിരക്കിൽ, അതിന്റെ സർചാർജും സെസും ചേർത്ത്.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'ആദായനികുതി നിയമം, 1961 സെക്ഷൻ 270A-യിലും ഇതേ $1, $2 നിരക്കുകൾ. ഈ പേജിന് ആ പാഠം പരിശോധിക്കാനായില്ല; നിങ്ങളുടെ പിഴ നോട്ടീസുമായി നിരക്ക് ഒത്തുനോക്കുക.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'സെക്ഷൻ 270AA, ധനകാര്യ നിയമം, 2026 $1 മുതൽ മാറ്റിയ പ്രകാരം: അതേ വ്യവസ്ഥകൾ, സെക്ഷൻ 270A(9) തെറ്റായ വിവരത്തിന് $2 അധിക ആദായനികുതി.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'പുതിയ സെക്ഷൻ 270AA $1 മുതൽ ബാധകമാണ്. അതിന് മുമ്പ് കിട്ടിയ ഉത്തരവിന് ഏത് പാഠം ബാധകമാകുമെന്ന് ഒരു നികുതി വിദഗ്ധനോട് ചോദിക്കുക.'),
]
