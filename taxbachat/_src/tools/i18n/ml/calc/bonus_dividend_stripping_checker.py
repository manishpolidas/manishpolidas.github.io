"""Malayalam page ml/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='ബോണസ്, ലാഭവിഹിത സ്ട്രിപ്പിംഗ് പരിശോധന',
    title='ബോണസ്, ലാഭവിഹിത സ്ട്രിപ്പിംഗ്: നിങ്ങളുടെ നഷ്ടം കണക്കിൽ വരില്ലേ? (സെക്ഷൻ 175), മലയാളത്തിൽ' + " | " + C.SITE_NAME,
    desc='റെക്കോർഡ് തീയതിക്ക് തൊട്ടുമുമ്പ് ഓഹരിയോ യൂണിറ്റോ വാങ്ങി നഷ്ടത്തിൽ വിറ്റോ? സെക്ഷൻ 175 നഷ്ടം ഒഴിവാക്കുമോ, ബോണസ് യൂണിറ്റിന് എത്ര ചെലവ് എന്ന് കാണുക.',
    blurb='റെക്കോർഡ് തീയതിക്ക് മുമ്പ് വാങ്ങി നഷ്ടത്തിൽ വിറ്റോ? നഷ്ടം കണക്കിൽ വരുമോ, ബോണസ് യൂണിറ്റിന്റെ ചെലവ് കാണുക.',
    h1='ബോണസ്, ലാഭവിഹിത സ്ട്രിപ്പിംഗ് പരിശോധന',
    lede='വർഷം തീരും മുമ്പ് നഷ്ടം ബുക്ക് ചെയ്യുകയാണോ? റെക്കോർഡ് തീയതിക്ക് തൊട്ടുമുമ്പ് വാങ്ങി, അതിനുശേഷം വേഗം വിറ്റ ഓഹരികളുടെയോ യൂണിറ്റുകളുടെയോ നഷ്ടം കണക്കിൽ വരാതിരിക്കാം. തീയതികളും തുകകളും നൽകി, സെക്ഷൻ 175 ബാധകമാണോ, നഷ്ടത്തിൽ എത്ര ഒഴിവാക്കുന്നു, എത്ര കണക്കിൽ വരുന്നു, ബോണസ് ഓഹരികൾക്കോ യൂണിറ്റുകൾക്കോ എത്ര ചെലവ് കിട്ടുന്നു എന്ന് കാണുക.',
    small='ആദായനികുതി നിയമം, 2025 സെക്ഷൻ 175(8) മുതൽ (10) വരെ അനുസരിച്ച്, നികുതി വർഷം 2026-27 അല്ലെങ്കിൽ പിന്നീടുള്ള വിൽപ്പനയ്ക്ക്. ലാഭവിഹിതമോ വരുമാനമോ നിങ്ങൾക്ക് നികുതിയിളവുള്ളതായിരുന്നോ എന്നത് നിങ്ങളുടെ ഉത്തരമാണ്; ഈ പേജ് അത് പരിശോധിക്കുന്നില്ല.' + " " + SHORT,
    secs=[
        ('കണക്ക് എങ്ങനെ', [
            'വാങ്ങൽ കാലയളവ്: റെക്കോർഡ് തീയതിക്ക് {P} മാസം മുമ്പ് മുതൽ റെക്കോർഡ് തീയതി വരെ. വിൽപ്പന കാലയളവ്: റെക്കോർഡ് തീയതി മുതൽ, ലാഭവിഹിതത്തിലോ വരുമാനത്തിലോ ഓഹരികൾക്കും മറ്റ് സെക്യൂരിറ്റികൾക്കും {S} മാസം, യൂണിറ്റുകൾക്ക് {U} മാസം, ബോണസിൽ {B} മാസം വരെ. ഏതെങ്കിലും കാലയളവിന് പുറത്താണെങ്കിൽ നിയമം ബാധകമല്ല, നിങ്ങളുടെ നഷ്ടം കണക്കിൽ വരും.'.format(**_F),
            'ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം: ആദായനികുതി നിയമം, 2025 സെക്ഷൻ 175(8) ആ ലാഭവിഹിതമോ വരുമാനമോ നിങ്ങൾക്ക് നികുതിയില്ലാത്തതായിരുന്നെങ്കിൽ മാത്രം, ആ തുക വരെ മാത്രം നഷ്ടം ഒഴിവാക്കുന്നു. ബാക്കി നഷ്ടം കണക്കിൽ വരും.',
            'ബോണസ്: വിറ്റ ദിവസം നിങ്ങളുടെ കൈയിൽ കുറച്ച് ബോണസ് ഓഹരികളോ യൂണിറ്റുകളോ ഉണ്ടെങ്കിൽ സെക്ഷൻ 175(9) മുഴുവൻ നഷ്ടവും ഒഴിവാക്കുന്നു. സെക്ഷൻ 175(10) ഈ നഷ്ടം ആ ബോണസ് ഓഹരികളുടെയോ യൂണിറ്റുകളുടെയോ ചെലവാക്കുന്നു; അവ വിൽക്കുമ്പോൾ ഇത് തിരികെ വരും.',
        ]),
        ('ശ്രദ്ധിക്കുക', [
            'റെക്കോർഡ് തീയതിയിലോ ഒരു കാലയളവിന്റെ അവസാന ദിവസമോ ഉള്ള വാങ്ങലും വിൽപ്പനയും ഇവിടെ കാലയളവിനുള്ളിൽ എണ്ണുന്നു; ദിവസങ്ങൾ എങ്ങനെ എണ്ണണമെന്ന് നിയമം പറയുന്നില്ല, അതിനാൽ ഒരു ദിവസത്തെ ഇടവേള സംശയം നീക്കും. ചെലവ് എല്ലാ ബോണസ് ഓഹരികൾക്കും യൂണിറ്റുകൾക്കും തുല്യമായി വീതിക്കുന്നു.',
            'ലാഭവിഹിതത്തിനും മ്യൂച്വൽ ഫണ്ട് വരുമാനത്തിനും സാധാരണയായി നിങ്ങളുടെ കൈയിൽ നികുതി വരും; അപ്പോൾ സെക്ഷൻ 175(8) ബാധകമല്ല. 1 ഏപ്രിൽ 2026-ന് മുമ്പുള്ള വിൽപ്പനയ്ക്ക് ആദായനികുതി നിയമം, 1961 സെക്ഷൻ 94(7), (8) എന്നിവയിൽ സമാനമായ നിയമങ്ങൾ ഉണ്ടായിരുന്നു.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'നിങ്ങൾ വാങ്ങിയതും വിറ്റതും',
    'What came on the record date?':
        'റെക്കോർഡ് തീയതിയിൽ എന്ത് കിട്ടി?',
    'A dividend or income':
        'ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം',
    'Bonus shares or units':
        'ബോണസ് ഓഹരികൾ അല്ലെങ്കിൽ യൂണിറ്റുകൾ',
    'What did you buy?':
        'നിങ്ങൾ എന്താണ് വാങ്ങിയത്?',
    'Shares or other securities':
        'ഓഹരികൾ അല്ലെങ്കിൽ മറ്റ് സെക്യൂരിറ്റികൾ',
    'Units':
        'യൂണിറ്റുകൾ',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'യൂണിറ്റുകൾ: മ്യൂച്വൽ ഫണ്ട്, REIT അല്ലെങ്കിൽ InvIT, അല്ലെങ്കിൽ AIF-ന്റേത്',
    'Date you bought':
        'വാങ്ങിയ തീയതി',
    'Record date':
        'റെക്കോർഡ് തീയതി',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ലാഭവിഹിതത്തിനോ വരുമാനത്തിനോ ബോണസിനോ വേണ്ടി കമ്പനിയോ ഫണ്ടോ നിശ്ചയിച്ച തീയതി',
    'Date you sold':
        'വിറ്റ തീയതി',
    'Leave it blank to see what happens if you sell today.':
        'ശൂന്യമാക്കിയാൽ ഇന്ന് വിറ്റാൽ എന്ത് സംഭവിക്കുമെന്ന് കാണാം.',
    'The amounts':
        'തുകകൾ',
    'Loss on the sale':
        'വിൽപ്പനയിലെ നഷ്ടം',
    'What you paid for the shares or units you sold, minus what you got for them':
        'വിറ്റ ഓഹരികൾക്കോ യൂണിറ്റുകൾക്കോ നിങ്ങൾ നൽകിയതിൽ നിന്ന് വിൽപ്പനയിൽ കിട്ടിയത് കുറച്ച്',
    'Dividend or income received on them':
        'അവയ്ക്ക് കിട്ടിയ ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം',
    'Dividend: what was paid on the shares or units you sold':
        'ലാഭവിഹിതം: വിറ്റ ഓഹരികൾക്കോ യൂണിറ്റുകൾക്കോ നൽകിയത്',
    'Was that dividend or income exempt from tax for you?':
        'ആ ലാഭവിഹിതമോ വരുമാനമോ നിങ്ങൾക്ക് നികുതിയില്ലാത്തതായിരുന്നോ?',
    'No, it is taxed':
        'ഇല്ല, അതിന് നികുതിയുണ്ട്',
    'Yes, it is exempt':
        'അതെ, നികുതിയില്ല',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'ലാഭവിഹിതവും മ്യൂച്വൽ ഫണ്ട് വരുമാനവും സാധാരണയായി നിങ്ങളുടെ വരുമാനത്തിൽ ചേർത്ത് നികുതി ചുമത്തുന്നു',
    'Bonus shares or units you still hold on the sale day':
        'വിറ്റ ദിവസം നിങ്ങളുടെ കൈയിൽ ബാക്കിയുള്ള ബോണസ് ഓഹരികൾ അല്ലെങ്കിൽ യൂണിറ്റുകൾ',
    'Bonus: how many of the free ones you kept':
        'ബോണസ്: സൗജന്യമായി കിട്ടിയവയിൽ എത്രയെണ്ണം നിങ്ങൾ സൂക്ഷിച്ചു',
    'Enter the date you bought, the record date and the date you sold.':
        'വാങ്ങിയ തീയതി, റെക്കോർഡ് തീയതി, വിറ്റ തീയതി എന്നിവ നൽകുക.',
    'Is the loss ignored?':
        'നഷ്ടം കണക്കിൽ വരില്ലേ?',
    'Plan your tax-loss harvesting':
        'ടാക്സ്-ലോസ് ഹാർവെസ്റ്റിംഗ് ആസൂത്രണം ചെയ്യുക',
    'Tax on your dividends':
        'നിങ്ങളുടെ ലാഭവിഹിതത്തിന്മേലുള്ള നികുതി',
    'The rules did not load. Reload the page.':
        'നിയമങ്ങൾ ലോഡ് ആയില്ല. പേജ് വീണ്ടും തുറക്കുക.',
    'The sale date is before the date you bought.':
        'വിറ്റ തീയതി വാങ്ങിയ തീയതിക്ക് മുമ്പാണ്.',
    'The amount can’t be below zero.':
        'തുക പൂജ്യത്തിൽ താഴെയാകാൻ പാടില്ല.',
    'Enter your loss on the sale.':
        'വിൽപ്പനയിലെ നിങ്ങളുടെ നഷ്ടം നൽകുക.',
    'No sale date entered, so today’s date is used.':
        'വിറ്റ തീയതി നൽകിയിട്ടില്ല, അതിനാൽ ഇന്നത്തെ തീയതി എടുത്തു.',
    'You bought after the record date, so this record date does not touch the sale.':
        'നിങ്ങൾ റെക്കോർഡ് തീയതിക്ക് ശേഷമാണ് വാങ്ങിയത്, അതിനാൽ ഈ റെക്കോർഡ് തീയതി ഈ വിൽപ്പനയെ ബാധിക്കുന്നില്ല.',
    'You sold before the record date.':
        'നിങ്ങൾ റെക്കോർഡ് തീയതിക്ക് മുമ്പേ വിറ്റു.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'ലാഭവിഹിതത്തിനോ വരുമാനത്തിനോ നിങ്ങളുടെ കൈയിൽ നികുതിയുണ്ട്, അതിനാൽ സെക്ഷൻ 175(8) ബാധകമല്ല.',
    'No dividend or income was received on these, so nothing is ignored.':
        'ഇവയ്ക്ക് ലാഭവിഹിതമോ വരുമാനമോ കിട്ടിയില്ല, അതിനാൽ ഒന്നും ഒഴിവാക്കുന്നില്ല.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'നിങ്ങളുടെ കൈയിൽ ഇനി ബോണസ് ഓഹരികളോ യൂണിറ്റുകളോ ഇല്ല, അതിനാൽ സെക്ഷൻ 175(9) ബാധകമല്ല.',
    'Exempt dividend or income':
        'നികുതിയില്ലാത്ത ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം',
    'Dividend or income (taxed)':
        'ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം (നികുതിയുള്ളത്)',
    'Loss ignored':
        'കണക്കിൽ വരാത്ത നഷ്ടം',
    'Loss you can still set off':
        'നിങ്ങൾക്ക് ഇനിയും തട്ടിക്കിഴിക്കാവുന്ന (set off) നഷ്ടം',
    'Cost of the bonus shares or units you hold':
        'നിങ്ങളുടെ കൈയിലുള്ള ബോണസ് ഓഹരികളുടെയോ യൂണിറ്റുകളുടെയോ ചെലവ്',
    'Cost per bonus share or unit':
        'ഓരോ ബോണസ് ഓഹരിയുടെയോ യൂണിറ്റിന്റെയോ ചെലവ്',
    'Buying window':
        'വാങ്ങൽ കാലയളവ്',
    'Selling window':
        'വിൽപ്പന കാലയളവ്',
    'Safe to sell from':
        'ഈ തീയതി മുതൽ വിൽക്കുന്നത് സുരക്ഷിതം',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'സെക്ഷൻ 175(9) ബാധകമാണ്: മുഴുവൻ നഷ്ടവും കണക്കിൽ വരില്ല, അത് നിങ്ങളുടെ ബോണസ് ഓഹരികളുടെയോ യൂണിറ്റുകളുടെയോ ചെലവാകുന്നു.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'സെക്ഷൻ 175(8) ബാധകമാണ്: നികുതിയില്ലാത്ത ലാഭവിഹിതത്തിന്റെയോ വരുമാനത്തിന്റെയോ തുക വരെ നഷ്ടം കണക്കിൽ വരില്ല.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'നികുതിയില്ലാത്ത ലാഭവിഹിതം അല്ലെങ്കിൽ വരുമാനം വരെയുള്ള നഷ്ടഭാഗം മാത്രമേ കണക്കിൽ വരാതിരിക്കൂ; ബാക്കി മൂലധന നഷ്ടമായി കണക്കിൽ വരും.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'ബോണസ് ഓഹരികളോ യൂണിറ്റുകളോ വിൽക്കുമ്പോൾ ഈ ചെലവ് വിൽപ്പന വിലയിൽ നിന്ന് കുറയ്ക്കും; അതിനാൽ ഒഴിവാക്കിയ നഷ്ടം അപ്പോൾ തിരികെ വരും.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ചെലവ് ബോണസ് ഓഹരികൾക്കോ യൂണിറ്റുകൾക്കോ എങ്ങനെ വീതിക്കണമെന്ന് നിയമം പറയുന്നില്ല; ഇവിടെ തുല്യമായി വീതിക്കുന്നു.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'റെക്കോർഡ് തീയതിയിലോ, ഒരു കാലയളവിന്റെ അവസാന ദിവസമോ ഉള്ള വാങ്ങലും വിൽപ്പനയും ഇവിടെ കാലയളവിനുള്ളിൽ എണ്ണുന്നു; ദിവസങ്ങൾ എങ്ങനെ എണ്ണണമെന്ന് നിയമം പറയുന്നില്ല.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1-ന് വാങ്ങി, $2-ന് തുടങ്ങുന്ന വാങ്ങൽ കാലയളവിന് മുമ്പ്.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1-ന് വിറ്റു, $2-ന് അവസാനിക്കുന്ന വിൽപ്പന കാലയളവിന് ശേഷം.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'നിങ്ങളുടെ നഷ്ടം കണക്കിൽ വരും: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'കണക്കിൽ വരാത്ത നഷ്ടം: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'നികുതി വർഷം $1-ൽ ഈ നഷ്ടം ബുക്ക് ചെയ്താൽ ഫലമില്ല: അത് കണക്കിൽ വരില്ല. $2 മുതലുള്ള വിൽപ്പന നിയമത്തിന് പുറത്താണ്, നികുതി വർഷം $3-ൽ.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 മുതലുള്ള വിൽപ്പന നിയമത്തിന് പുറത്താണ്, എന്നിട്ടും നികുതി വർഷം $2-ൽ തന്നെ വരും.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1-ന് മുമ്പുള്ള വിൽപ്പനയ്ക്ക് ആദായനികുതി നിയമം, $2 സെക്ഷൻ 94(7), (8) എന്നിവയിൽ സമാനമായ നിയമങ്ങൾ ഉണ്ടായിരുന്നു.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 മുതൽ $2 വരെ'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'വാങ്ങൽ കാലയളവ്: $1 മുതൽ $2 വരെ'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'വിൽപ്പന കാലയളവ്: $1 മുതൽ $2 വരെ'),
    (r"^Safe to sell from: " + D + r"$",
     'ഈ തീയതി മുതൽ വിൽക്കുന്നത് സുരക്ഷിതം: $1'),
]
