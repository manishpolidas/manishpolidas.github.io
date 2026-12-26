"""Malayalam page ml/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='ബോണ്ട്, ഡിബഞ്ചർ നികുതി കാൽക്കുലേറ്റർ',
    title='ബോണ്ട്, ഡിബഞ്ചർ നികുതി കാൽക്കുലേറ്റർ: ലിസ്റ്റഡ്, ലിസ്റ്റ് ചെയ്യാത്ത, മാർക്കറ്റ്-ലിങ്ക്ഡ്, മലയാളത്തിൽ' + " | " + C.SITE_NAME,
    desc='ബോണ്ട്, ഡിബഞ്ചർ, മാർക്കറ്റ്-ലിങ്ക്ഡ് ഡിബഞ്ചർ അല്ലെങ്കിൽ സീറോ-കൂപ്പൺ ബോണ്ട് വിറ്റോ, റിഡീം ചെയ്തോ? നേട്ടം ഹ്രസ്വകാലമോ ദീർഘകാലമോ, അതിനും പലിശയ്ക്കും നികുതി കാണുക.',
    blurb='ലിസ്റ്റഡ്, ലിസ്റ്റ് ചെയ്യാത്ത, മാർക്കറ്റ്-ലിങ്ക്ഡ് അല്ലെങ്കിൽ സീറോ-കൂപ്പൺ: ഹ്രസ്വകാലമോ ദീർഘകാലമോ, നേട്ടത്തിനും പലിശയ്ക്കും നികുതി, TDS.',
    h1='ബോണ്ട്, ഡിബഞ്ചർ നികുതി കാൽക്കുലേറ്റർ',
    lede='നിങ്ങളുടെ കൈവശം എന്തായിരുന്നു എന്ന് തിരഞ്ഞെടുക്കുക, എത്ര നൽകി, എത്ര കിട്ടി, തീയതികൾ, വർഷത്തെ പലിശ നൽകുക. നേട്ടം ഹ്രസ്വകാലമോ ദീർഘകാലമോ, ഓരോ രീതിയിലും അതിനും പലിശയ്ക്കും നികുതി, പലിശയിലെ TDS കാണുക.',
    small='നിക്ഷേപമായി ബോണ്ട് കൈവശം വച്ച താമസക്കാരനായ വ്യക്തിക്ക്, {CD} ജൂലൈ {CY} മുതൽ നികുതി വർഷം {TY} അവസാനം വരെയുള്ള വിൽപ്പനയ്ക്ക്. നികുതി എന്നാൽ നേട്ടം ചേർത്തും ചേർക്കാതെയും, പിന്നെ പലിശയും ചേർത്ത്, ആ വർഷത്തെ നിങ്ങളുടെ നികുതിയിലെ വ്യത്യാസം, റിബേറ്റ്, സർചാർജ്, സെസ് ഉൾപ്പെടെ.'.format(**_F) + " " + SHORT,
    secs=[
        ('കണക്ക് എങ്ങനെ', [
            'നേട്ടം = കിട്ടിയ തുകയിൽ നിന്ന് നൽകിയ വിലയും വിൽപ്പനച്ചെലവും കുറച്ചത്, ഇൻഡക്സേഷൻ ഇല്ലാതെ (സെക്ഷൻ 72). ലിസ്റ്റഡ് ബോണ്ട് അല്ലെങ്കിൽ ഡിബഞ്ചർ, അല്ലെങ്കിൽ സീറോ-കൂപ്പൺ ബോണ്ട്, {M} മാസത്തിലേറെ കൈവശം വച്ചാൽ ദീർഘകാലം (സെക്ഷൻ 2(101)), അതിന് {R} നികുതി (സെക്ഷൻ 197).'.format(**_F),
            'മാർക്കറ്റ്-ലിങ്ക്ഡ് ഡിബഞ്ചർ, {CD} ജൂലൈ {CY} മുതൽ വിറ്റ, റിഡീം ചെയ്ത അല്ലെങ്കിൽ കാലാവധി തീർന്ന ലിസ്റ്റ് ചെയ്യാത്ത ബോണ്ട് അല്ലെങ്കിൽ ഡിബഞ്ചർ, എപ്പോഴും ഹ്രസ്വകാലം (സെക്ഷൻ 76). ഹ്രസ്വകാല നേട്ടം നിങ്ങളുടെ വരുമാനത്തിൽ ചേർന്ന് സ്ലാബ് നിരക്കിൽ നികുതി.'.format(**_F),
            'പലിശയ്ക്ക് അത് കിട്ടിയ വർഷം തന്നെ സ്ലാബ് നിരക്കിൽ നികുതി. വർഷത്തിൽ {X} കവിഞ്ഞാൽ നൽകുന്നയാൾ {T} TDS പിടിക്കും (സെക്ഷൻ 393(1)), PAN ഇല്ലെങ്കിൽ {N}; ഇത് നിങ്ങളുടെ നികുതിയിൽ തന്നെ കണക്കാക്കും.'.format(**_F),
        ]),
        ('ശ്രദ്ധിക്കുക', [
            'ഇവിടെ സീറോ-കൂപ്പൺ ബോണ്ട് എന്നാൽ കേന്ദ്ര സർക്കാർ വിജ്ഞാപനം ചെയ്തത് (സെക്ഷൻ 2(112)). ഈ പേജ് സെക്ഷൻ 76 ലിസ്റ്റ് ചെയ്യാത്ത സീറോ-കൂപ്പൺ ബോണ്ടിനും ബാധകമെന്ന് വായിക്കുന്നു; നികുതി വിദഗ്ധനോട് ചോദിക്കുക.',
            'നികുതിരഹിത ബോണ്ടുകളുടെ പലിശയ്ക്ക് ഇളവുണ്ട്: പലിശ ശൂന്യമാക്കി വിടുക. രണ്ട് കൂപ്പൺ തീയതികൾക്കിടയിൽ വിറ്റ ലിസ്റ്റഡ് ബോണ്ടിന്റെ വില കോൺട്രാക്ട് നോട്ടിലുള്ളതുപോലെ നൽകുക; വിലയിലെ പലിശയുടെ നികുതി ഇവിടെ കണക്കാക്കുന്നില്ല.',
            'നഷ്ടം മൂലധന നേട്ടങ്ങളിൽ നിന്ന് കുറയ്ക്കാം (ദീർഘകാല നഷ്ടം ദീർഘകാല നേട്ടങ്ങളിൽ നിന്ന് മാത്രം), {Y} നികുതി വർഷം വരെ മുന്നോട്ട് കൊണ്ടുപോകാം. നികുതി വർഷം {TY}-ന് മുമ്പുള്ള വിൽപ്പനയ്ക്ക് ഇതേ നിയമങ്ങൾ ആദായനികുതി നിയമം, 1961-ൽ ആയിരുന്നു.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ബോണ്ട് അല്ലെങ്കിൽ ഡിബഞ്ചർ',
    'What you held':
        'നിങ്ങളുടെ കൈവശം എന്തായിരുന്നു',
    'Listed bond or debenture':
        'ലിസ്റ്റഡ് ബോണ്ട് അല്ലെങ്കിൽ ഡിബഞ്ചർ',
    'Unlisted bond or debenture':
        'ലിസ്റ്റ് ചെയ്യാത്ത ബോണ്ട് അല്ലെങ്കിൽ ഡിബഞ്ചർ',
    'Market-linked debenture':
        'മാർക്കറ്റ്-ലിങ്ക്ഡ് ഡിബഞ്ചർ',
    'Zero-coupon bond, listed':
        'സീറോ-കൂപ്പൺ ബോണ്ട്, ലിസ്റ്റഡ്',
    'Zero-coupon bond, not listed':
        'സീറോ-കൂപ്പൺ ബോണ്ട്, ലിസ്റ്റ് ചെയ്യാത്തത്',
    'Date you bought it':
        'വാങ്ങിയ തീയതി',
    'The day it was allotted to you, or the day you bought it':
        'നിങ്ങൾക്ക് അലോട്ട് ചെയ്ത ദിവസം, അല്ലെങ്കിൽ നിങ്ങൾ വാങ്ങിയ ദിവസം',
    'What you paid':
        'നിങ്ങൾ നൽകിയത്',
    'The price, plus brokerage when you bought':
        'വില, വാങ്ങുമ്പോഴുള്ള ബ്രോക്കറേജ് ചേർത്ത്',
    'Date you sold it, or it was redeemed or matured':
        'വിറ്റ, റിഡീം ചെയ്ത അല്ലെങ്കിൽ കാലാവധി തീർന്ന തീയതി',
    'What you got':
        'നിങ്ങൾക്ക് കിട്ടിയത്',
    'The sale price or the redemption amount, without the interest':
        'വിൽപ്പന വില അല്ലെങ്കിൽ റിഡംപ്ഷൻ തുക, പലിശ ഇല്ലാതെ',
    'Costs of selling':
        'വിൽപ്പനച്ചെലവുകൾ',
    'Brokerage and charges':
        'ബ്രോക്കറേജ്, ചാർജുകൾ',
    'Interest you got in that tax year':
        'ആ നികുതി വർഷം കിട്ടിയ പലിശ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'വർഷത്തിൽ ഈ ബോണ്ടിനോ ഡിബഞ്ചറിനോ കിട്ടിയ കൂപ്പണുകൾ; ഇല്ലെങ്കിൽ ശൂന്യമാക്കി വിടുക',
    'Tax on your bond':
        'നിങ്ങളുടെ ബോണ്ടിന്മേലുള്ള നികുതി',
    'Pick what you held and enter the dates and the amounts.':
        'നിങ്ങളുടെ കൈവശം എന്തായിരുന്നു എന്ന് തിരഞ്ഞെടുത്ത് തീയതികളും തുകകളും നൽകുക.',
    'TDS rates on interest and more':
        'പലിശയ്ക്കും മറ്റ് പേയ്\u200cമെന്റുകൾക്കുമുള്ള TDS നിരക്കുകൾ',
    'Short or long-term, any asset':
        'ഹ്രസ്വകാലമോ ദീർഘകാലമോ, ഏത് ആസ്തിക്കും',
    'Enter both dates, what you paid and what you got.':
        'രണ്ട് തീയതികളും, നിങ്ങൾ നൽകിയതും കിട്ടിയതും നൽകുക.',
    'The sale date is before the purchase date. Check both dates.':
        'വിറ്റ തീയതി വാങ്ങിയ തീയതിക്ക് മുമ്പാണ്. രണ്ട് തീയതികളും പരിശോധിക്കുക.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'മാർക്കറ്റ്-ലിങ്ക്ഡ് ഡിബഞ്ചറിന്റെ നേട്ടം എപ്പോഴും ഹ്രസ്വകാലമാണ് (സെക്ഷൻ 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'ഹ്രസ്വകാല നേട്ടം നിങ്ങളുടെ വരുമാനത്തിൽ ചേർന്ന് നിങ്ങളുടെ സ്ലാബ് നിരക്കിൽ നികുതി ചുമത്തപ്പെടും.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'സീറോ-കൂപ്പൺ ബോണ്ടിന് പലിശയില്ല: കാലാവധിയിൽ കിട്ടുന്ന മുഴുവൻ വ്യത്യാസവും മൂലധന നേട്ടമാണ്. കേന്ദ്ര സർക്കാർ വിജ്ഞാപനം ചെയ്ത ബോണ്ട് മാത്രമേ കണക്കാക്കൂ (സെക്ഷൻ 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ഈ പേജ് സെക്ഷൻ 76 ലിസ്റ്റ് ചെയ്യാത്ത സീറോ-കൂപ്പൺ ബോണ്ടിനും ബാധകമെന്ന് വായിക്കുന്നു. നികുതി വിദഗ്ധനോട് ചോദിക്കുക.',
    'No gain and no loss':
        'നേട്ടവുമില്ല, നഷ്ടവുമില്ല',
    'Long-term loss':
        'ദീർഘകാല നഷ്ടം',
    'Short-term loss':
        'ഹ്രസ്വകാല നഷ്ടം',
    'Gain':
        'നേട്ടം',
    'Loss':
        'നഷ്ടം',
    'Tax on the gain, new regime':
        'നേട്ടത്തിന്മേൽ നികുതി, പുതിയ രീതി',
    'Tax on the gain, old regime':
        'നേട്ടത്തിന്മേൽ നികുതി, പഴയ രീതി',
    'Tax on the interest, new regime':
        'പലിശയിന്മേൽ നികുതി, പുതിയ രീതി',
    'Tax on the interest, old regime':
        'പലിശയിന്മേൽ നികുതി, പഴയ രീതി',
    'TDS on the interest':
        'പലിശയിലെ TDS',
    'On the gain':
        'നേട്ടത്തിന്മേൽ',
    'On the interest':
        'പലിശയിന്മേൽ',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ഈ കാൽക്കുലേറ്റർ $1 മുതലുള്ള വിൽപ്പനയ്ക്കാണ്, അന്നാണ് ഇപ്പോഴത്തെ നിയമങ്ങൾ തുടങ്ങിയത്.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ഈ കാൽക്കുലേറ്റർ നികുതി വർഷം $1 അവസാനം വരെയുള്ള വിൽപ്പനയ്ക്കാണ്.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 മുതൽ വിറ്റ അല്ലെങ്കിൽ റിഡീം ചെയ്ത ലിസ്റ്റ് ചെയ്യാത്ത ബോണ്ട് അല്ലെങ്കിൽ ഡിബഞ്ചർ എപ്പോഴും ഹ്രസ്വകാലമാണ് (സെക്ഷൻ 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 മാസത്തിലേറെ കൈവശം വച്ചു, അതിനാൽ ദീർഘകാലം (സെക്ഷൻ 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 മാസമോ അതിൽ കുറവോ കൈവശം വച്ചു, അതിനാൽ ഹ്രസ്വകാലം (സെക്ഷൻ 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'ബോണ്ടിന്റെയോ ഡിബഞ്ചറിന്റെയോ ദീർഘകാല നേട്ടത്തിന് ഇൻഡക്സേഷൻ ഇല്ല; അതിന് $1 നികുതി (സെക്ഷൻ 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'ഹ്രസ്വകാല നഷ്ടം ഏത് മൂലധന നേട്ടത്തിൽ നിന്നും കുറയ്ക്കാം, ദീർഘകാല നഷ്ടം ദീർഘകാല നേട്ടങ്ങളിൽ നിന്ന് മാത്രം. ബാക്കി $1 നികുതി വർഷം വരെ മുന്നോട്ട് കൊണ്ടുപോകാം (സെക്ഷൻ 108, 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ഒരേ പണം നൽകുന്നയാളിൽ നിന്ന് വർഷത്തിൽ പലിശ $2 കവിഞ്ഞാൽ $1 TDS പിടിക്കും (സെക്ഷൻ 393(1)), PAN ഇല്ലാതെ $3. ഇത് നിങ്ങളുടെ നികുതിയുടെ ഭാഗമാണ്, അധികമല്ല: റിട്ടേണിൽ ക്ലെയിം ചെയ്യുക.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'ദീർഘകാല നേട്ടം: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'ദീർഘകാല നഷ്ടം: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'ഹ്രസ്വകാല നേട്ടം: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'ഹ്രസ്വകാല നഷ്ടം: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1-ന് മുമ്പുള്ള നികുതി വർഷങ്ങൾക്ക് ഇതേ നിയമങ്ങൾ ആദായനികുതി നിയമം, $2-ൽ ആയിരുന്നു.'),
]
