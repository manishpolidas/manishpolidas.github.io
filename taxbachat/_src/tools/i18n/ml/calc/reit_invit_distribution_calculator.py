"""Malayalam page ml/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT, InvIT പേഔട്ടിന് നികുതി',
    title='REIT, InvIT പേഔട്ട് നികുതി കാൽക്കുലേറ്റർ: നികുതി ബാധകം, ഇളവ്, പുതിയ ചെലവ്, മലയാളത്തിൽ' + " | " + C.SITE_NAME,
    desc='REIT അല്ലെങ്കിൽ InvIT പേഔട്ട് പലിശ, ലാഭവിഹിതം, വാടക, തിരിച്ചടവ് എന്നിങ്ങനെ വിഭജിക്കുക: നികുതി, ഇളവ്, TDS, ഓരോ യൂണിറ്റിന്റെ പുതിയ ചെലവ്.',
    blurb='REIT അല്ലെങ്കിൽ InvIT പേഔട്ട് വിഭജിക്കുക: നികുതി ബാധകമായ ഭാഗം, ഇളവുള്ള ഭാഗം, TDS, ഒരു യൂണിറ്റിന്റെ പുതിയ ചെലവ്.',
    h1='REIT, InvIT പേഔട്ട്: എന്തിന് നികുതിയുണ്ട്, എന്തിന് ഇല്ല',
    lede='REIT അല്ലെങ്കിൽ InvIT നിങ്ങൾക്ക് ഭാഗങ്ങളായി പണം നൽകുന്നു: പലിശ, ലാഭവിഹിതം, വാടക, കടത്തിന്റെ തിരിച്ചടവ്. ഓരോ ഭാഗവും ട്രസ്റ്റിൽ ഉണ്ടായിരുന്ന സ്വഭാവം തന്നെ നിലനിർത്തുന്നു, അതിനാൽ ചിലതിന് നികുതിയുണ്ട്, ചിലതിന് ഇല്ല. ട്രസ്റ്റിന്റെ സ്റ്റേറ്റ്മെന്റിൽ നിന്ന് ഭാഗങ്ങൾ നൽകി നികുതി ബാധകമായതും ഇളവുള്ളതുമായ തുകകൾ, TDS, അധിക നികുതി, ഒരു യൂണിറ്റിന്റെ പുതിയ ചെലവ് എന്നിവ കാണുക.',
    small='ഓരോ ഭാഗവും ട്രസ്റ്റിൽ ഉണ്ടായിരുന്ന സ്വഭാവം തന്നെ നിലനിർത്തുന്നു (ആദായനികുതി നിയമം, 2025, സെക്ഷൻ 223(1)). നികുതി ബാധകമായ ഭാഗങ്ങൾ മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള വരുമാനമാണ്, നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ; അധിക നികുതി എന്നത് അവയോടെയും അവയില്ലാതെയും വർഷത്തെ നികുതിയിലെ വ്യത്യാസം, സെസ് ഉൾപ്പെടെ. റസിഡന്റിന്, 2026-27 നിരക്കുകളിൽ.' + " " + SHORT,
    secs=[
        ('കണക്ക് എങ്ങനെ', [
            'പേഔട്ടിന്റെ ഓരോ ഭാഗവും ട്രസ്റ്റിൽ ഉണ്ടായിരുന്ന സ്വഭാവം തന്നെ നിലനിർത്തുന്നു (ആദായനികുതി നിയമം, 2025, സെക്ഷൻ 223(1)). ട്രസ്റ്റിന് അതിന്റെ പ്രോജക്റ്റ് കമ്പനികളിൽ നിന്ന് കിട്ടിയ പലിശ, REIT-ന് നേരിട്ട് സ്വന്തമായ വസ്തുവിൽ നിന്നുള്ള വാടക, സെക്ഷൻ 200-ലെ കുറഞ്ഞ നിരക്ക് തിരഞ്ഞെടുത്ത കമ്പനിയുടെ ലാഭവിഹിതം എന്നിവ നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി ബാധകമാണ്. ബാക്കിക്ക് ഇളവുണ്ട് (Schedule V, Sl. 5).',
            'കടത്തിന്റെയോ മൂലധനത്തിന്റെയോ തിരിച്ചടവ് ആദ്യം വരുമാനമല്ല: അത് ഒരു യൂണിറ്റിനുള്ള നിങ്ങളുടെ ചെലവിൽ നിന്ന് കുറയുന്നു (സെക്ഷൻ 72(4)). പുറത്തിറങ്ങിയത് മുതൽ ഒരു യൂണിറ്റിനുള്ള തിരിച്ചടവുകൾ അതിന്റെ ഇഷ്യൂ വില കടന്നാൽ, മുകളിലുള്ള ഭാഗത്തിന് നികുതി: സെക്ഷൻ 92(2)(k)-ലെ നിശ്ചിത തുക A − B − C.',
            'ട്രസ്റ്റ് റസിഡന്റിന്റെ പലിശ, വാടക, നികുതി ബാധകമായ ലാഭവിഹിതം എന്നിവയിൽ {T}% TDS പിടിക്കുന്നു (സെക്ഷൻ 393(1), Table Sl. 4(ii)). അധിക നികുതി എന്നത് നികുതി ബാധകമായ ഭാഗങ്ങളോടെയും അവയില്ലാതെയും വർഷത്തെ നിങ്ങളുടെ നികുതിയിലെ വ്യത്യാസം.'.format(**_F),
        ]),
        ('ശ്രദ്ധിക്കേണ്ടവ', [
            'ട്രസ്റ്റിന്റെ സ്റ്റേറ്റ്മെന്റിലെ (Form 77) അല്ലെങ്കിൽ നിങ്ങളുടെ AIS-ലെ വിഭജനം ഉപയോഗിക്കുക; ഈ പേജ് അതിൽ നിയമങ്ങൾ മാത്രം പ്രയോഗിക്കുന്നു. പുറത്തിറങ്ങിയത് മുതൽ ഒരു യൂണിറ്റിനുള്ള തിരിച്ചടവുകൾ അറിയില്ലെങ്കിൽ ട്രസ്റ്റിനോട് ചോദിക്കുക.',
            'നികുതി ചുമത്താത്ത തിരിച്ചടവ് നിങ്ങളുടെ ചെലവിനേക്കാൾ കൂടുതലാണെങ്കിൽ ഈ പേജ് പൂജ്യം കാണിക്കും; ബാക്കി എങ്ങനെയെന്ന് ഇവിടെ തീരുമാനിച്ചിട്ടില്ല. ഈ പേജ് റസിഡന്റുകൾക്കാണ്; നോൺ-റസിഡന്റിന് മറ്റ് നിരക്കുകൾ.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ഈ വർഷത്തെ പേഔട്ടുകൾ, നിങ്ങളുടെ എല്ലാ യൂണിറ്റുകൾക്കും',
    'Interest':
        'പലിശ',
    'From the trust’s statement (Form 77) or your AIS':
        'ട്രസ്റ്റിന്റെ സ്റ്റേറ്റ്മെന്റിൽ (Form 77) നിന്നോ നിങ്ങളുടെ AIS-ൽ നിന്നോ',
    'Dividend':
        'ലാഭവിഹിതം (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ലാഭവിഹിതം നൽകുന്ന കമ്പനി സെക്ഷൻ 200-ലെ കുറഞ്ഞ നികുതി നിരക്ക് തിരഞ്ഞെടുത്തിട്ടുണ്ടോ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ലാഭവിഹിതത്തിന് നികുതി ബാധകമാണോ ഇളവാണോ എന്ന് ട്രസ്റ്റിന്റെ സ്റ്റേറ്റ്മെന്റിൽ ഉണ്ടാകും',
    'Rent':
        'വാടക',
    'REIT only: rent from property the trust owns directly':
        'REIT മാത്രം: ട്രസ്റ്റ് നേരിട്ട് സ്വന്തമാക്കിയ വസ്തുവിന്റെ വാടക',
    'Other income, exempt':
        'മറ്റ് വരുമാനം, ഇളവുള്ളത്',
    'Income the trust has already paid tax on':
        'ട്രസ്റ്റ് ഇതിനകം നികുതി അടച്ച വരുമാനം',
    'Repayment of debt or capital':
        'കടത്തിന്റെയോ മൂലധനത്തിന്റെയോ തിരിച്ചടവ്',
    'Also called return of capital or capital reduction':
        'മൂലധനം തിരികെ നൽകൽ (return of capital) അല്ലെങ്കിൽ മൂലധനം കുറയ്ക്കൽ എന്നും പറയും',
    'Your units':
        'നിങ്ങളുടെ യൂണിറ്റുകൾ',
    'Number of units':
        'യൂണിറ്റുകളുടെ എണ്ണം',
    'Issue price per unit':
        'ഒരു യൂണിറ്റിന്റെ ഇഷ്യൂ വില',
    'The price at which the trust first issued the unit (in the offer document)':
        'ട്രസ്റ്റ് യൂണിറ്റ് ആദ്യം പുറത്തിറക്കിയ വില (ഓഫർ രേഖയിൽ)',
    'Repaid per unit in earlier years':
        'മുൻ വർഷങ്ങളിൽ ഒരു യൂണിറ്റിന് തിരിച്ചടച്ചത്',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'യൂണിറ്റ് പുറത്തിറങ്ങിയത് മുതൽ ഓരോ യൂണിറ്റിനും കടത്തിന്റെയോ മൂലധനത്തിന്റെയോ തിരിച്ചടവ്, നിങ്ങൾക്കോ മുൻ ഉടമകൾക്കോ',
    'Taxed per unit in earlier years':
        'മുൻ വർഷങ്ങളിൽ ഒരു യൂണിറ്റിന് നികുതി ചുമത്തിയത്',
    'Specified sum on each unit already taxed in an earlier year':
        'ഓരോ യൂണിറ്റിന്റെയും നിശ്ചിത തുക (specified sum) മുൻ വർഷം ഇതിനകം നികുതി ചുമത്തിയത്',
    'Your cost per unit now':
        'ഇപ്പോൾ ഒരു യൂണിറ്റിന് നിങ്ങളുടെ ചെലവ്',
    'What you paid, less repayments already taken off it':
        'നിങ്ങൾ നൽകിയത്, ഇതിനകം കുറച്ച തിരിച്ചടവുകൾ ഒഴികെ',
    'Your other income':
        'നിങ്ങളുടെ മറ്റ് വരുമാനം',
    'Other income for the year, after deductions':
        'വർഷത്തെ മറ്റ് വരുമാനം, കിഴിവുകൾക്ക് ശേഷം',
    'Salary after the standard deduction, interest and the rest':
        'സ്റ്റാൻഡേർഡ് ഡിഡക്ഷന് ശേഷമുള്ള ശമ്പളം, പലിശ, മറ്റുള്ളവ',
    'Your payout, part by part':
        'നിങ്ങളുടെ പേഔട്ട്, ഭാഗം ഭാഗമായി',
    'Enter the parts of your payout from the trust’s statement.':
        'ട്രസ്റ്റിന്റെ സ്റ്റേറ്റ്മെന്റിൽ നിന്ന് നിങ്ങളുടെ പേഔട്ടിന്റെ ഭാഗങ്ങൾ നൽകുക.',
    'Tax on dividends from companies':
        'കമ്പനികളുടെ ലാഭവിഹിതത്തിന് നികുതി',
    'Short-term or long-term gain when you sell':
        'വിൽക്കുമ്പോൾ ലാഭം ഹ്രസ്വകാലമോ ദീർഘകാലമോ',
    'The rules did not load. Reload the page.':
        'നിയമങ്ങൾ ലോഡ് ആയില്ല. പേജ് വീണ്ടും തുറക്കുക.',
    'The amount can’t be below zero.':
        'തുക പൂജ്യത്തിൽ താഴെയാകാൻ പാടില്ല.',
    'Enter the number of units you hold.':
        'നിങ്ങളുടെ കൈയിൽ എത്ര യൂണിറ്റുകൾ ഉണ്ടെന്ന് നൽകുക.',
    'Enter the issue price per unit.':
        'ഒരു യൂണിറ്റിന്റെ ഇഷ്യൂ വില നൽകുക.',
    'Dividend, taxable':
        'ലാഭവിഹിതം, നികുതി ബാധകം',
    'Dividend, exempt':
        'ലാഭവിഹിതം, ഇളവുള്ളത്',
    'Repayment taxed as specified sum':
        'നിശ്ചിത തുകയായി (specified sum) നികുതി ബാധകമായ തിരിച്ചടവ്',
    'Repayment that cuts your cost':
        'നിങ്ങളുടെ ചെലവ് കുറയ്ക്കുന്ന തിരിച്ചടവ്',
    'Taxable in your hands':
        'നിങ്ങളുടെ കൈയിൽ നികുതി ബാധകം',
    'Exempt':
        'ഇളവുള്ളത്',
    'TDS by the trust':
        'ട്രസ്റ്റ് പിടിച്ച TDS',
    'Extra tax, new regime':
        'അധിക നികുതി, പുതിയ രീതി',
    'Extra tax, old regime':
        'അധിക നികുതി, പഴയ രീതി',
    'Repaid per unit, earlier years and this year (A)':
        'ഒരു യൂണിറ്റിന് തിരിച്ചടവ്, മുൻ വർഷങ്ങളും ഈ വർഷവും (A)',
    'Issue price per unit (B)':
        'ഒരു യൂണിറ്റിന്റെ ഇഷ്യൂ വില (B)',
    'Taxed per unit in earlier years (C)':
        'മുൻ വർഷങ്ങളിൽ ഒരു യൂണിറ്റിന് നികുതി ചുമത്തിയത് (C)',
    'Specified sum per unit (A − B − C)':
        'ഒരു യൂണിറ്റിന്റെ നിശ്ചിത തുക (A − B − C)',
    'Cost per unit, before':
        'ഒരു യൂണിറ്റിന്റെ ചെലവ്, മുമ്പ്',
    'Cost per unit, after':
        'ഒരു യൂണിറ്റിന്റെ ചെലവ്, ശേഷം',
    'Tax for the year':
        'വർഷത്തെ നികുതി',
    'Without the payout':
        'പേഔട്ട് ഇല്ലാതെ',
    'With the payout':
        'പേഔട്ടോടെ',
    'Extra tax':
        'അധിക നികുതി',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'നികുതി ചുമത്താത്ത തിരിച്ചടവ് നിങ്ങളുടെ ചെലവിനേക്കാൾ കൂടുതലാണ്, അതിനാൽ പുതിയ ചെലവ് പൂജ്യമായി കാണിക്കുന്നു. ബാക്കി എങ്ങനെ കണക്കാക്കും എന്ന് ഈ സൈറ്റിൽ തീരുമാനിച്ചിട്ടില്ല.',
    'Enter your cost per unit to see the new cost.':
        'പുതിയ ചെലവ് കാണാൻ ഒരു യൂണിറ്റിന് നിങ്ങളുടെ ചെലവ് നൽകുക.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'കമ്പനി സെക്ഷൻ 200 തിരഞ്ഞെടുക്കാത്തതിനാൽ ലാഭവിഹിതത്തിന് ഇളവുണ്ട്. അതിൽ TDS പിടിക്കില്ല.',
    'The dividend is taxed because the company chose section 200.':
        'കമ്പനി സെക്ഷൻ 200 തിരഞ്ഞെടുത്തതിനാൽ ലാഭവിഹിതത്തിന് നികുതിയുണ്ട്.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ഓരോ യൂണിറ്റിനുമുള്ള തിരിച്ചടവ് ഇപ്പോഴും അതിന്റെ ഇഷ്യൂ വിലയ്ക്കുള്ളിലാണ്, അതിനാൽ ഈ വർഷത്തെ തിരിച്ചടവിന് നികുതിയില്ല. പകരം അത് നിങ്ങളുടെ ചെലവിൽ നിന്ന് കുറയുന്നു.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ഓരോ യൂണിറ്റിനുമുള്ള തിരിച്ചടവ് അതിന്റെ ഇഷ്യൂ വില കടന്നു. അതിന് മുകളിലുള്ള ഭാഗം മറ്റ് സ്രോതസ്സുകളിൽ നിന്നുള്ള വരുമാനമായി നികുതി ബാധകമാണ് (സെക്ഷൻ 92(2)(k)); നിയമത്തിലെ TDS പട്ടികയിൽ ഇതിന് വരിയില്ല.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'നിങ്ങളുടെ കൈയിൽ നികുതി ബാധകം: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ഇളവുള്ളത്: $1. നിങ്ങളുടെ ചെലവ് കുറയുന്നത്: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'ഇളവുള്ളത്: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'പലിശ, വാടക, നികുതി ബാധകമായ ലാഭവിഹിതം എന്നിവയിൽ $1 TDS (സെക്ഷൻ 393(1), Table Sl. 4(ii)), റസിഡന്റിന്. നിങ്ങളുടെ റിട്ടേണിൽ അത് ക്ലെയിം ചെയ്യുക.'),
]
