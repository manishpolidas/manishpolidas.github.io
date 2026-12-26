"""ml page ml/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' ലക്ഷം')

PAGE = dict(
    name='ഓഹരികൾക്കും മ്യൂച്വൽ ഫണ്ടുകൾക്കും NRI നികുതി',
    title='ഇന്ത്യൻ ഓഹരികൾക്കും മ്യൂച്വൽ ഫണ്ടുകൾക്കും NRI നികുതി: നികുതി, TDS, റീഫണ്ട്' + " | " + C.SITE_NAME,
    desc='NRI ആയി ഇന്ത്യൻ ഓഹരികളോ മ്യൂച്വൽ ഫണ്ടുകളോ വിറ്റോ? പ്രവാസിയെന്ന നിലയിൽ നികുതി, അടിസ്ഥാന ഇളവും റിബേറ്റും ഇല്ലാത്തതിന്റെ കാരണം, TDS റീഫണ്ടോ ബാക്കി നികുതിയോ കാണുക.',
    blurb='ഇന്ത്യൻ ഓഹരികളുടെയും മ്യൂച്വൽ ഫണ്ടുകളുടെയും നേട്ടത്തിന് പ്രവാസിയുടെ നികുതി, നേട്ടത്തിൽ അടിസ്ഥാന ഇളവും റിബേറ്റും ഇല്ലാതെ, TDS-മായി ഒത്തുനോക്കി: നിങ്ങളുടെ റീഫണ്ടോ ബാക്കി നികുതിയോ.',
    h1='ഇന്ത്യൻ ഓഹരികൾക്കും മ്യൂച്വൽ ഫണ്ടുകൾക്കും NRI നികുതി: നികുതി, TDS, റീഫണ്ട്',
    lede='വർഷം മുഴുവൻ നിങ്ങൾ പ്രവാസി (non-resident) ആയിരിക്കെ ഇന്ത്യൻ ഓഹരികളോ മ്യൂച്വൽ ഫണ്ട് യൂണിറ്റുകളോ വിറ്റെങ്കിൽ, തരം തിരിച്ച് നിങ്ങളുടെ നേട്ടം, മറ്റ് ഇന്ത്യൻ വരുമാനം, TDS എന്നിവ നൽകുക. പ്രവാസിയെന്ന നിലയിലെ നികുതി, അതേ വരുമാനമുള്ള താമസക്കാരന്റെ നികുതി, റീഫണ്ട് കിട്ടുമോ നികുതി ബാക്കിയുണ്ടോ എന്നിവ കാണാം.',
    small=('നികുതി വർഷം {ty}, വർഷം മുഴുവൻ പ്രവാസിയായ വ്യക്തി, നേട്ടം നേരത്തേ രൂപയിൽ കണക്കാക്കിയത്, നികുതി ഉടമ്പടി (treaty) ഇളവ് ഇല്ല. സർചാർജ് (surcharge), 4% സെസ് (cess) എന്നിവ ഉൾപ്പെടുന്നു. താമസക്കാരന്റെ സംഖ്യ 60 വയസ്സിൽ താഴെയുള്ളയാളുടേതാണ്.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('പ്രവാസിക്ക് നികുതി കണക്കാക്കുന്നത് എങ്ങനെ', [
            ('നിരക്കുകൾ താമസക്കാരന്റേത് തന്നെ: ലിസ്റ്റഡ് ഓഹരികളുടെയും ഇക്വിറ്റി ഫണ്ടുകളുടെയും ഹ്രസ്വകാല നേട്ടം {st} (വകുപ്പ് 196); ദീർഘകാല നേട്ടത്തിൽ വർഷം {ex}-ന് മുകളിലുള്ള ഭാഗത്തിന് {lt} (വകുപ്പ് 198); മറ്റ് ദീർഘകാല നേട്ടങ്ങൾ {lt} (വകുപ്പ് 197); ബാക്കി ഹ്രസ്വകാല നേട്ടം സ്ലാബ് നിരക്കിൽ.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'നേട്ടത്തിൽ അടിസ്ഥാന ഇളവ് ഇല്ല: വകുപ്പുകൾ 196(2), 197(2), 198(3) ഉപയോഗിക്കാത്ത അടിസ്ഥാന ഇളവ് പരിധി കൊണ്ട് ഈ നേട്ടം കുറയ്ക്കാനുള്ള സൗകര്യം “താമസക്കാരനായ വ്യക്തിക്കോ ഹിന്ദു അവിഭക്ത കുടുംബത്തിനോ” മാത്രമേ നൽകുന്നുള്ളൂ.',
            'റിബേറ്റ് ഇല്ല: വകുപ്പ് 156 “ഇന്ത്യയിൽ താമസക്കാരനായ വ്യക്തിക്ക്” ഉള്ളതാണ്, അതിനാൽ പ്രവാസിക്ക് ഒരു രീതിയിലും ഇത് കിട്ടില്ല.',
            'വലിയ വരുമാനത്തിന് സർചാർജ് (surcharge), ഈ നേട്ടങ്ങളിൽ ഒരിക്കലും 15%-ൽ കൂടില്ല, പിന്നെ 4% ആരോഗ്യ, വിദ്യാഭ്യാസ സെസ് (cess).',
            'TDS നികുതിയിൽ നിന്ന് കുറയ്ക്കും. നിങ്ങളുടെ നികുതിയേക്കാൾ കൂടുതൽ TDS പിടിച്ചാൽ, അധിക തുക റിട്ടേൺ (ITR-2) ഫയൽ ചെയ്താൽ മാത്രമേ തിരികെ കിട്ടൂ.',
        ]),
        ('പ്രവാസിക്ക് TDS', [
            ('ധനകാര്യ നിയമം, 2026, ഒന്നാം പട്ടിക, ഭാഗം II: വകുപ്പ് 196 ഹ്രസ്വകാല നേട്ടത്തിന് {st}, ദീർഘകാല നേട്ടത്തിന് {lt} (വകുപ്പ് 198 നേട്ടത്തിന് {ex}-ന് മുകളിൽ മാത്രം), NRO പലിശ പോലുള്ള മറ്റ് വരുമാനത്തിന് {top}, ഒപ്പം സർചാർജും സെസും.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ഓരോ പണം നൽകുന്നയാളും സ്വന്തം പേയ്മെന്റിൽ മാത്രം TDS കണക്കാക്കും, അതിനാൽ Form 168 (പഴയ Form 26AS)-ലെ ആകെ തുക നിങ്ങളുടെ വർഷത്തെ നികുതിയിൽ നിന്ന് വ്യത്യസ്തമാകാം.',
        ]),
        ('ഈ പേജ് ചെയ്യാത്തത്', [
            'ഇത് ഓരോ നേട്ടവും വെവ്വേറെ കണക്കാക്കില്ല: ഓഹരി അല്ലെങ്കിൽ മ്യൂച്വൽ ഫണ്ട് കാൽക്കുലേറ്റർ, അല്ലെങ്കിൽ ബ്രോക്കറുടെ സ്റ്റേറ്റ്മെന്റ് ഉപയോഗിച്ച്, ഇവിടെ ആകെ തുകകൾ നൽകുക.',
            'ഇത് നേട്ടം വിദേശ കറൻസിയിലേക്ക് മാറ്റില്ല. പ്രവാസിക്ക് ഇന്ത്യൻ കമ്പനി ഓഹരികളിലെ നേട്ടം, ലിസ്റ്റഡ് ഇക്വിറ്റി ഓഹരികൾ ഒഴികെ, വാങ്ങാൻ ഉപയോഗിച്ച വിദേശ കറൻസിയിൽ തന്നെ കണക്കാക്കും (വകുപ്പ് 72(6)). അതിനായി ഒരു കാൽക്കുലേറ്റർ വരുന്നുണ്ട്.',
            'ഇത് നികുതി ഉടമ്പടി (treaty) ബാധകമാക്കില്ല; നിങ്ങളുടെ രാജ്യവുമായുള്ള ഉടമ്പടി ചില നേട്ടങ്ങളുടെ നികുതി കുറച്ചേക്കാം.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ഈ വർഷത്തേക്കുള്ള നിങ്ങളുടെ നികുതി രീതി',
    'Non-residents can choose either. The new regime is the default':
        'പ്രവാസികൾക്ക് ഏതും തിരഞ്ഞെടുക്കാം. പുതിയ രീതിയാണ് ഡിഫോൾട്ട്',
    'Your gains in the year, after costs':
        'വർഷത്തിലെ നിങ്ങളുടെ നേട്ടം, ചെലവ് കുറച്ച്',
    'Short-term gains: listed shares and equity funds':
        'ഹ്രസ്വകാല നേട്ടം: ലിസ്റ്റഡ് ഓഹരികളും ഇക്വിറ്റി ഫണ്ടുകളും',
    'Long-term gains: listed shares and equity funds':
        'ദീർഘകാല നേട്ടം: ലിസ്റ്റഡ് ഓഹരികളും ഇക്വിറ്റി ഫണ്ടുകളും',
    'Short-term gains taxed at slab rates':
        'സ്ലാബ് നിരക്കിൽ നികുതി ചുമത്തുന്ന ഹ്രസ്വകാല നേട്ടം',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'നഷ്ടം മൈനസ് ചിഹ്നത്തോടെ നൽകുക. നേട്ടം നിങ്ങളുടെ ബ്രോക്കറുടെയോ ഫണ്ട് ഹൗസിന്റെയോ മൂലധന നേട്ട സ്റ്റേറ്റ്മെന്റിൽ നിന്ന് എടുക്കുക.',
    'Your other Indian income and TDS':
        'നിങ്ങളുടെ മറ്റ് ഇന്ത്യൻ വരുമാനവും TDS-ഉം',
    'Other Indian income':
        'മറ്റ് ഇന്ത്യൻ വരുമാനം',
    'TDS deducted in the year':
        'വർഷത്തിൽ പിടിച്ച TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'മുഴുവനും, Form 168 (പഴയ Form 26AS) അല്ലെങ്കിൽ നിങ്ങളുടെ AIS-ൽ നിന്ന്',
    'Advance or self-assessment tax paid':
        'അടച്ച മുൻകൂർ നികുതി അല്ലെങ്കിൽ സ്വയം വിലയിരുത്തൽ നികുതി',
    'Losses from earlier years':
        'മുൻ വർഷങ്ങളിലെ നഷ്ടങ്ങൾ',
    'Short-term loss brought forward':
        'മുന്നോട്ട് കൊണ്ടുവന്ന ഹ്രസ്വകാല നഷ്ടം',
    'Long-term loss brought forward':
        'മുന്നോട്ട് കൊണ്ടുവന്ന ദീർഘകാല നഷ്ടം',
    'Enter your gains to see the tax and the refund.':
        'നികുതിയും റീഫണ്ടും കാണാൻ നിങ്ങളുടെ നേട്ടം നൽകുക.',
    'Your tax and TDS':
        'നിങ്ങളുടെ നികുതിയും TDS-ഉം',
    'Work out the gain on each share sale':
        'ഓരോ ഓഹരി വിൽപ്പനയുടെയും നേട്ടം കണക്കാക്കുക',
    'Work out the gain on each fund redemption':
        'ഓരോ ഫണ്ട് റിഡംപ്ഷന്റെയും നേട്ടം കണക്കാക്കുക',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'റീഫണ്ടോ ബാക്കി നികുതിയോ കാണാൻ Form 168 (പഴയ Form 26AS) അല്ലെങ്കിൽ AIS-ൽ നിന്ന് TDS നൽകുക.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>നിങ്ങളുടെ TDS നിങ്ങളുടെ നികുതിക്ക് കൃത്യമായി തുല്യം</em>',
    'Your TDS covers your tax exactly':
        'നിങ്ങളുടെ TDS നിങ്ങളുടെ നികുതിക്ക് കൃത്യമായി തുല്യം',
    'Short-term gains, listed shares and equity funds':
        'ഹ്രസ്വകാല നേട്ടം, ലിസ്റ്റഡ് ഓഹരികളും ഇക്വിറ്റി ഫണ്ടുകളും',
    'Short-term gains at slab rates':
        'സ്ലാബ് നിരക്കിലുള്ള ഹ്രസ്വകാല നേട്ടം',
    'Long-term gains, listed shares and equity funds':
        'ദീർഘകാല നേട്ടം, ലിസ്റ്റഡ് ഓഹരികളും ഇക്വിറ്റി ഫണ്ടുകളും',
    'Of which tax-free':
        'അതിൽ നികുതിയില്ലാത്തത്',
    'Tax as a non-resident':
        'പ്രവാസിയെന്ന നിലയിൽ നികുതി',
    'TDS and tax paid':
        'TDS-ഉം അടച്ച നികുതിയും',
    'Balance to pay':
        'അടയ്ക്കാൻ ബാക്കി',
    'A resident with the same income would pay':
        'അതേ വരുമാനമുള്ള താമസക്കാരൻ അടയ്ക്കുന്ന നികുതി',
    'TDS on these gains at the Part II rates (estimate)':
        'ഭാഗം II നിരക്കിൽ ഈ നേട്ടങ്ങൾക്ക് TDS (ഏകദേശം)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'റീഫണ്ട് റിട്ടേണിലൂടെ മാത്രമേ കിട്ടൂ: ആ വർഷത്തെ ITR-2 ഫയൽ ചെയ്ത്, എല്ലാ TDS-ഉം Form 168 (പഴയ Form 26AS)-ൽ കാണുന്നുണ്ടോ എന്ന് പരിശോധിക്കുക.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'ബാക്കി നികുതി റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് സ്വയം വിലയിരുത്തൽ നികുതിയായോ, വർഷത്തിനിടെ മുൻകൂർ നികുതിയായോ അടയ്ക്കുക: വൈകി അടയ്ക്കുന്ന നികുതിക്ക് പലിശ വരാം.',
    'Losses set off':
        'നഷ്ടം തട്ടിക്കിഴിക്കൽ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'ഹ്രസ്വകാല നഷ്ടം ഏത് നേട്ടത്തിൽ നിന്നും കുറയും, ദീർഘകാല നഷ്ടം ദീർഘകാല നേട്ടത്തിൽ നിന്ന് മാത്രം',
    'Other Indian income and short-term gains at slab rates':
        'മറ്റ് ഇന്ത്യൻ വരുമാനവും സ്ലാബ് നിരക്കിലുള്ള ഹ്രസ്വകാല നേട്ടവും',
    'No rebate for a non-resident':
        'പ്രവാസിക്ക് റിബേറ്റ് ഇല്ല',
    'Tax-free long-term gains':
        'നികുതിയില്ലാത്ത ദീർഘകാല നേട്ടം',
    'Tax at special rates':
        'പ്രത്യേക നിരക്കിലുള്ള നികുതി',
    'On a larger income, capped on these gains':
        'വലിയ വരുമാനത്തിന്, ഈ നേട്ടങ്ങളിൽ പരിധിയോടെ',
    'Health and education cess':
        'ആരോഗ്യ, വിദ്യാഭ്യാസ സെസ് (cess)',
    'On the tax and surcharge':
        'നികുതിക്കും സർചാർജിനും മേൽ',
    'Less TDS and tax paid':
        'കുറയ്ക്കുക: TDS-ഉം അടച്ച നികുതിയും',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'നേട്ടം നിങ്ങൾ നൽകുന്നതുപോലെ രൂപയിൽ എടുക്കുന്നു. ഇന്ത്യൻ കമ്പനി ഓഹരികളിലെ പ്രവാസിയുടെ നേട്ടം, ലിസ്റ്റഡ് ഇക്വിറ്റി ഓഹരികൾ ഒഴികെ, ആദ്യം വാങ്ങാൻ ഉപയോഗിച്ച വിദേശ കറൻസിയിൽ കണക്കാക്കുന്നു (വകുപ്പ് 72(6)); അതിനായി ഒരു കാൽക്കുലേറ്റർ വരുന്നുണ്ട്.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 മാസമോ അതിൽ കുറവോ കൈവശം വച്ചത്, വിൽപ്പനയിൽ STT അടച്ചത്. നികുതി $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 മാസത്തിൽ കൂടുതൽ കൈവശം വച്ചത്, STT അടച്ചത്. $3-ന് മുകളിലുള്ള ഭാഗത്തിന് $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'ലിസ്റ്റ് ചെയ്യാത്ത ഓഹരികളും ഇക്വിറ്റി ഫണ്ട് അല്ലാത്ത മറ്റ് ഫണ്ടുകളും, $1 മാസത്തിൽ കൂടുതൽ കൈവശം വച്ചത്. നികുതി $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 മാസമോ കുറവോ കൈവശം വച്ച ലിസ്റ്റ് ചെയ്യാത്ത ഓഹരികളും, $2 മുതൽ വാങ്ങിയ ഡെറ്റ് ഫണ്ടുകളും'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO പലിശ, $1 കിഴിവിന് ശേഷമുള്ള വാടക, ലാഭവിഹിതം'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'പ്രവാസിയെന്ന നിലയിൽ നിങ്ങളുടെ നികുതി: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ലഭിക്കാനുള്ള TDS റീഫണ്ട്: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ഇനി അടയ്ക്കാനുള്ള നികുതി: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'പ്രവാസിയെന്ന നിലയിൽ നികുതി: $1. TDS-ഉം അടച്ച നികുതിയും: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'നേട്ടത്തിൽ അടിസ്ഥാന ഇളവ് ഇല്ല: അതേ വരുമാനമുള്ള താമസക്കാരന് ഈ നേട്ടത്തിൽ നിന്ന് $1 ഉപയോഗിക്കാത്ത അടിസ്ഥാന ഇളവ് കുറയുമായിരുന്നു (വകുപ്പുകൾ 196(2), 197(2), 198(3) “താമസക്കാരനായ വ്യക്തിക്കോ ഹിന്ദു അവിഭക്ത കുടുംബത്തിനോ” മാത്രം).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'റിബേറ്റ് ഇല്ല: താമസക്കാരന് വകുപ്പ് 156 പ്രകാരം $1 കുറയുമായിരുന്നു, ഇത് “ഇന്ത്യയിൽ താമസക്കാരനായ വ്യക്തിക്ക്” മാത്രം.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'ഭാഗം II നിരക്കിൽ ബ്രോക്കറോ ഫണ്ട് ഹൗസോ ഈ നേട്ടങ്ങൾക്ക് സാധാരണയായി ഏകദേശം $1 TDS പിടിക്കും. യഥാർത്ഥത്തിൽ എത്ര പിടിച്ചു എന്ന് Form 168 (പഴയ Form 26AS)-ൽ കാണാം.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'ബാക്കി നഷ്ടം: $1, നിശ്ചിത തീയതിക്കകം റിട്ടേൺ ഫയൽ ചെയ്താൽ മുന്നോട്ട് കൊണ്ടുപോകാം.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'ലിസ്റ്റഡ് ഓഹരികളുടെയും ഇക്വിറ്റി ഫണ്ടുകളുടെയും ദീർഘകാല നേട്ടത്തിലെ ആദ്യ $1 (വകുപ്പ് 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'ഹ്രസ്വകാല നേട്ടം $1, ദീർഘകാലം $2, അവയിൽ അടിസ്ഥാന ഇളവ് കുറയ്ക്കാതെ'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1-ലെ ഇന്ത്യൻ ഓഹരികൾക്കും ഫണ്ടുകൾക്കും പ്രവാസിയെന്ന നിലയിൽ എന്റെ നികുതി: $2. TDS-ഉം അടച്ച നികുതിയും: $3.'),
]
