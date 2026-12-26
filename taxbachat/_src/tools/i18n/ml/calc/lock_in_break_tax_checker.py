"""Malayalam page ml/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='ലോക്ക്-ഇൻ പൊട്ടിച്ചാൽ നികുതി',
    title='നേരത്തേ വിറ്റോ നിർത്തിയോ? ലോക്ക്-ഇൻ പൊട്ടിച്ചാൽ നികുതി (Schedule XV), മലയാളത്തിൽ' + " | " + C.SITE_NAME,
    desc='വീട് {H} വർഷത്തിനകം വിറ്റോ, പോളിസി നിർത്തിയോ, SCSS അല്ലെങ്കിൽ പോസ്റ്റ് ഓഫീസ് നിക്ഷേപം നേരത്തേ പിൻവലിച്ചോ? വീണ്ടും ചേരുന്ന കിഴിവ്, അധിക നികുതി, സുരക്ഷിത തീയതി.'.format(**_F),
    blurb='വീട്, പോളിസി അല്ലെങ്കിൽ നിക്ഷേപം നേരത്തേ പൊട്ടിച്ചോ? എത്ര വീണ്ടും നികുതിയിൽ വരും, അധിക നികുതി, സുരക്ഷിത തീയതി കാണുക.',
    h1='നേരത്തേ വിറ്റോ നിർത്തിയോ? എന്താണ് വീണ്ടും നികുതിയിൽ വരുന്നത്',
    lede='പഴയ രീതിയിലെ ചില നികുതി ലാഭങ്ങൾ നിബന്ധനകളോടെയാണ്: വീട് വളരെ നേരത്തേ വിറ്റാൽ, പോളിസി നിർത്തിയാൽ, നിക്ഷേപം പൊട്ടിച്ചാൽ, എടുത്ത കിഴിവ് വരുമാനമായി തിരിച്ചുവരും. നിങ്ങൾ ചെയ്തത് തിരഞ്ഞെടുക്കുക, തീയതികളും തുകകളും നൽകുക, എത്ര വീണ്ടും ചേരുന്നു, ഓരോ രീതിയിലും അധിക നികുതി, ഏത് തീയതി മുതൽ ഇത് സുരക്ഷിതമാകുമായിരുന്നു എന്ന് കാണുക.',
    small='കിഴിവോ ഇളവോ, നിങ്ങൾ വിറ്റ, നിർത്തിയ അല്ലെങ്കിൽ പണം പിൻവലിച്ച നികുതി വർഷത്തിലെ വരുമാനമായി തിരിച്ചുവരും (Schedule XV, ഖണ്ഡിക 4, 5; സെക്ഷൻ 82, 86). അധിക നികുതി എന്നാൽ ആ വർഷം ഈ തുക ചേർത്തും ചേർക്കാതെയും നിങ്ങളുടെ നികുതിയിലെ വ്യത്യാസം, റിബേറ്റ്, സർചാർജ്, സെസ് ഉൾപ്പെടെ.' + " " + SHORT,
    secs=[
        ('കണക്ക് എങ്ങനെ', [
            'തിരിച്ചുവരുന്നത്, നിങ്ങൾ വിറ്റ, നിർത്തിയ അല്ലെങ്കിൽ പണം പിൻവലിച്ച നികുതി വർഷത്തിലെ വരുമാനമാണ് (ആദായനികുതി നിയമം, 2025 Schedule XV, ഖണ്ഡിക 4, 5). കൈവശം കിട്ടിയ നികുതി വർഷത്തിന്റെ അവസാനം മുതൽ {H} വർഷം തികയും മുമ്പ് വീട് വിറ്റാൽ, അതിൽ എടുത്ത സെക്ഷൻ 123 (പഴയ 80C) കിഴിവ് മുഴുവൻ തിരിച്ചുവരും.'.format(**_F),
            'ലൈഫ് ഇൻഷുറൻസ് പോളിസി: തുടങ്ങി {L} വർഷത്തിനകം നിർത്തിയാൽ (ഒറ്റ പ്രീമിയം) അല്ലെങ്കിൽ {L} വർഷത്തെ പ്രീമിയം അടയ്ക്കും മുമ്പ്. UTI അല്ലെങ്കിൽ LIC Mutual Fund ULIP: {U} വർഷത്തെ വിഹിതത്തിന് മുമ്പ്. അംഗീകൃത eligible issue ഓഹരികൾ: {S} വർഷത്തിനകം വിറ്റാൽ. SCSS അല്ലെങ്കിൽ അഞ്ചുവർഷ പോസ്റ്റ് ഓഫീസ് നിക്ഷേപം: {D} വർഷത്തിന് മുമ്പ് പിൻവലിച്ച തുകയ്ക്ക് നികുതി, മുമ്പ് നികുതി ചുമത്തിയ പലിശ കുറച്ച്. ഇൻഷുറൻസ് കമ്പനിയുടെ പെൻഷൻ പദ്ധതി (പഴയ 80CCC): കിട്ടുന്നതെല്ലാം നികുതിയിൽ.'.format(**_F),
            'സെക്ഷൻ 82 അല്ലെങ്കിൽ 86 ഇളവോടെ വാങ്ങിയ പുതിയ വീട് {G} വർഷത്തിനകം വിറ്റാൽ: ഇളവ് മൂലധന നേട്ടമായി തിരിച്ചുവരും. അധിക നികുതി എന്നാൽ ഓരോ രീതിയിലും ഈ തുക ചേർത്തും ചേർക്കാതെയും നിങ്ങളുടെ നികുതിയിലെ വ്യത്യാസം.'.format(**_F),
        ]),
        ('ശ്രദ്ധിക്കുക', [
            'ഈ കിഴിവുകൾ പഴയ രീതിയിൽ മാത്രമാണ് (സെക്ഷൻ 202(2)). നിങ്ങൾ ഒരിക്കലും കിഴിവ് എടുത്തിട്ടില്ലെങ്കിൽ ഒന്നും തിരിച്ചുവരില്ല. പുതിയ രീതിയിൽ ഈ തുക ഒഴിവാക്കുമെന്ന് നിയമം പറയുന്നില്ല, അതിനാൽ രണ്ട് രീതികളും കാണിക്കുന്നു.',
            'ഇൻഷുറൻസ് കമ്പനിയുടെ ULIP, Schedule XV-ൽ ലൈഫ് ഇൻഷുറൻസ് പോളിസിയാണ്, അതിനാൽ പാഠം {L} വർഷ നിയമത്തിലേക്കാണ് ചൂണ്ടുന്നത്; നിങ്ങളുടെ ഇൻഷുറൻസ് കമ്പനിയോടോ നികുതി വിദഗ്ധനോടോ ചോദിക്കുക.'.format(**_F),
            'വീട് വിറ്റാൽ ഭവനവായ്പ പലിശ തിരിച്ചെടുക്കില്ല. 2026-27-ന് മുമ്പുള്ള നികുതി വർഷങ്ങൾക്ക് ഇതേ നിയമങ്ങൾ ആദായനികുതി നിയമം, 1961-ൽ ആയിരുന്നു.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'നിങ്ങൾ എന്ത് വിറ്റു, നിർത്തി അല്ലെങ്കിൽ പിൻവലിച്ചു',
    'What was it?':
        'അത് എന്തായിരുന്നു?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'ഭവനവായ്പയിൽ വാങ്ങിയ വീട് (മുതൽ അല്ലെങ്കിൽ സ്റ്റാമ്പ് ഡ്യൂട്ടി കിഴിവ് എടുത്തത്)',
    'Life insurance policy, regular premiums':
        'ലൈഫ് ഇൻഷുറൻസ് പോളിസി, പതിവ് പ്രീമിയം',
    'Life insurance policy, single premium':
        'ലൈഫ് ഇൻഷുറൻസ് പോളിസി, ഒറ്റ പ്രീമിയം',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 പദ്ധതി) അല്ലെങ്കിൽ LIC Mutual Fund ULIP',
    'Shares or debentures of an approved eligible issue':
        'അംഗീകൃത eligible issue ഓഹരികൾ അല്ലെങ്കിൽ ഡിബഞ്ചറുകൾ',
    'Senior Citizens’ Savings Scheme deposit':
        'സീനിയർ സിറ്റിസൺസ് സേവിംഗ്സ് സ്കീം (SCSS) നിക്ഷേപം',
    'Five-year post office time deposit':
        'അഞ്ചുവർഷ പോസ്റ്റ് ഓഫീസ് ടൈം ഡെപ്പോസിറ്റ്',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC അല്ലെങ്കിൽ മറ്റ് ഇൻഷുറൻസ് കമ്പനിയുടെ പെൻഷൻ പദ്ധതി (പഴയ 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'വീട് വിറ്റ നികുതി ലാഭിക്കാൻ വാങ്ങിയ പുതിയ വീട് (സെക്ഷൻ 82)',
    'New house bought to save tax on another sale (section 86)':
        'മറ്റൊരു വിൽപ്പനയുടെ നികുതി ലാഭിക്കാൻ വാങ്ങിയ പുതിയ വീട് (സെക്ഷൻ 86)',
    'Start date':
        'തുടങ്ങിയ തീയതി',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'വീട്: കൈവശം കിട്ടിയ ദിവസം. പോളിസി, പദ്ധതി അല്ലെങ്കിൽ നിക്ഷേപം: തുടങ്ങിയ ദിവസം. ഓഹരി: രജിസ്റ്ററിൽ നിങ്ങളുടെ പേര് ചേർത്ത ദിവസം. പുതിയ വീട്: വാങ്ങിയ അല്ലെങ്കിൽ പണി തീർന്ന ദിവസം.',
    'Date you sold, stopped or withdrew':
        'വിറ്റ, നിർത്തിയ അല്ലെങ്കിൽ പിൻവലിച്ച തീയതി',
    'Leave it blank to see what happens if you do it today.':
        'ഒഴിച്ചിട്ടാൽ ഇന്ന് ചെയ്താൽ എന്താകും എന്ന് കാണിക്കും.',
    'Years of premiums paid':
        'എത്ര വർഷത്തെ പ്രീമിയം അടച്ചു',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'പതിവ് പ്രീമിയമുള്ള ലൈഫ് ഇൻഷുറൻസ് പോളിസി അല്ലെങ്കിൽ ULIP: നിങ്ങൾ എത്ര വർഷത്തെ പ്രീമിയം അടച്ചു',
    'The money':
        'തുകകൾ',
    'Deduction or exemption you claimed on it':
        'ഇതിൽ എടുത്ത കിഴിവ് അല്ലെങ്കിൽ ഇളവ്',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'വീട്, പോളിസി, ULIP അല്ലെങ്കിൽ ഓഹരി: വർഷങ്ങളായി സെക്ഷൻ 123 (പഴയ 80C) പ്രകാരം എടുത്ത മൊത്തം കിഴിവ്. പുതിയ വീട്: നികുതി അടയ്ക്കാത്ത മൂലധന നേട്ടം.',
    'Amount you received or withdrew':
        'കിട്ടിയ അല്ലെങ്കിൽ പിൻവലിച്ച തുക',
    'Deposit or pension plan: what you got, interest included':
        'നിക്ഷേപം അല്ലെങ്കിൽ പെൻഷൻ പദ്ധതി: കിട്ടിയത്, പലിശ ഉൾപ്പെടെ',
    'Interest already taxed in earlier years':
        'മുൻ വർഷങ്ങളിൽ നികുതി ചുമത്തിയ പലിശ',
    'Deposit: interest you showed in earlier returns':
        'നിക്ഷേപം: മുൻ റിട്ടേണുകളിൽ കാണിച്ച പലിശ',
    'Did you claim the deduction on what you put in?':
        'അടച്ച തുകയ്ക്ക് കിഴിവ് എടുത്തിരുന്നോ?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'നിക്ഷേപം അല്ലെങ്കിൽ പെൻഷൻ പദ്ധതി: പഴയ രീതിയിൽ സെക്ഷൻ 123 (പഴയ 80C അല്ലെങ്കിൽ 80CCC) കിഴിവ്',
    'Your other income that year':
        'ആ വർഷം നിങ്ങളുടെ മറ്റ് വരുമാനം',
    'What is taxed back':
        'എന്താണ് വീണ്ടും നികുതിയിൽ വരുന്നത്',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'നിങ്ങൾ എന്ത് വിറ്റു, നിർത്തി അല്ലെങ്കിൽ പിൻവലിച്ചു എന്ന് തിരഞ്ഞെടുത്ത്, അതിന്റെ തുടങ്ങിയ തീയതി നൽകുക.',
    'When each tax saver unlocks':
        'ഓരോ നികുതി ലാഭവും എപ്പോൾ തുറക്കും',
    'SCSS interest and tax':
        'SCSS പലിശയും നികുതിയും',
    'The rules did not load. Reload the page.':
        'നിയമങ്ങൾ ലോഡ് ആയില്ല. പേജ് വീണ്ടും തുറക്കുക.',
    'Enter the start date.':
        'തുടങ്ങിയ തീയതി നൽകുക.',
    'The date you sold, stopped or withdrew is before the start date.':
        'വിറ്റ, നിർത്തിയ അല്ലെങ്കിൽ പിൻവലിച്ച തീയതി തുടങ്ങിയ തീയതിക്ക് മുമ്പാണ്.',
    'Enter the deduction or exemption you claimed on it.':
        'ഇതിൽ എടുത്ത കിഴിവ് അല്ലെങ്കിൽ ഇളവ് നൽകുക.',
    'Enter the amount you received or withdrew.':
        'കിട്ടിയ അല്ലെങ്കിൽ പിൻവലിച്ച തുക നൽകുക.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'വിൽപ്പനയുടെയോ പിൻവലിക്കലിന്റെയോ തീയതി നൽകിയില്ല, അതിനാൽ ഇന്നത്തെ തീയതി എടുത്തു.',
    'Amount you received':
        'കിട്ടിയ തുക',
    'Less interest already taxed':
        'കുറയ്ക്കുക: മുമ്പ് നികുതി ചുമത്തിയ പലിശ',
    'Deduction or exemption you claimed':
        'എടുത്ത കിഴിവ് അല്ലെങ്കിൽ ഇളവ്',
    'Safe date':
        'സുരക്ഷിത തീയതി',
    'Safe after':
        'സുരക്ഷിതം, ഇതിന് ശേഷം',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ഈ പദ്ധതിക്ക് സുരക്ഷിത തീയതി ഇല്ല: ഇതിൽനിന്ന് കിട്ടുന്നത്, സറണ്ടറിലോ പെൻഷനായോ, കിട്ടുന്ന വർഷം തന്നെ നികുതിയിൽ വരും.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'ഒന്നും വീണ്ടും നികുതിയിൽ വരുന്നില്ല: അടച്ച തുകയ്ക്ക് നിങ്ങൾ കിഴിവ് എടുത്തില്ല.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ഒന്നും വീണ്ടും നികുതിയിൽ വരുന്നില്ല: മുമ്പ് നികുതി ചുമത്തിയ പലിശ ഈ തുകയ്ക്ക് തുല്യമോ കൂടുതലോ ആണ്.',
    'Nothing is taxed back: you are past the safe date.':
        'ഒന്നും വീണ്ടും നികുതിയിൽ വരുന്നില്ല: നിങ്ങൾ സുരക്ഷിത തീയതി കടന്നു.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'പലിശയ്ക്ക് പതിവുപോലെ ഓരോ വർഷവും നികുതി; കാലാവധിക്ക് മുമ്പുള്ള പിൻവലിക്കലിന് മാത്രമാണ് ഇങ്ങനെ നികുതി.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'നിങ്ങൾ സെക്ഷൻ 123 (പഴയ 80C) പ്രകാരം കിഴിവ് എടുത്ത മുതലും സ്റ്റാമ്പ് ഡ്യൂട്ടിയും രജിസ്ട്രേഷനും മാത്രമാണ് തിരിച്ചുവരുന്നത്. ഭവനവായ്പ പലിശ വരില്ല.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ഈ നിയമം UTI, LIC Mutual Fund പദ്ധതികൾക്കായി എഴുതിയതാണ്. ഇൻഷുറൻസ് കമ്പനിയുടെ ULIP നിയമത്തിൽ ലൈഫ് ഇൻഷുറൻസ് പോളിസിയാണ്: നിങ്ങളുടെ പദ്ധതിക്ക് ഏത് നിയമം ബാധകം എന്ന് നോക്കുക.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'മൂന്ന് വർഷം, അംഗങ്ങളുടെ അല്ലെങ്കിൽ ഡിബഞ്ചർ ഉടമകളുടെ രജിസ്റ്ററിൽ നിങ്ങളുടെ പേര് ചേർത്ത ദിവസം മുതൽ കണക്കാക്കും.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'നിക്ഷേപകൻ മരിച്ചാൽ നോമിനിക്കോ നിയമപരമായ അവകാശിക്കോ കിട്ടുന്ന തുകയ്ക്ക് ഇങ്ങനെ നികുതിയില്ല, മുമ്പ് നികുതി ചുമത്താത്ത പലിശ ഒഴികെ.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'സെക്ഷൻ 82 ഇളവ് തുക പുതിയ വീടിന്റെ ചെലവിൽനിന്ന് കുറയ്ക്കുന്നു, അതിനാൽ അതിലെ നിങ്ങളുടെ നേട്ടം അത്രയും കൂടും. നഷ്ടത്തിൽ വിറ്റാൽ നഷ്ടം അത്രയും കുറയും.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'നിങ്ങൾ വിറ്റ, നിർത്തിയ അല്ലെങ്കിൽ പിൻവലിച്ച വർഷത്തെ വരുമാനമായാണ് നിയമം ഇതിനെ കാണുന്നത്. പുതിയ രീതിയിൽ ഇത് ഒഴിവാക്കുമെന്ന് അത് പറയുന്നില്ല, അതിനാൽ രണ്ട് രീതികളും കാണിക്കുന്നു.',
    'Added to your capital gains':
        'നിങ്ങളുടെ മൂലധന നേട്ടത്തിൽ ചേർത്തത്',
    'Added back to your income':
        'നിങ്ങളുടെ വരുമാനത്തിൽ വീണ്ടും ചേർത്തത്',
    'Without it':
        'ഇതില്ലാതെ',
    'With it':
        'ഇതോടൊപ്പം',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 വർഷത്തെ പ്രീമിയം'),
    (r"^Safe from " + D + r"\.$",
     '$1 മുതൽ സുരക്ഷിതം.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 വർഷത്തെ പ്രീമിയം അടച്ചാൽ സുരക്ഷിതം. ഇതുവരെ അടച്ച വർഷങ്ങൾ: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'നിങ്ങളുടെ മൂലധന നേട്ടത്തിൽ ചേർത്തത്: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'നിങ്ങളുടെ വരുമാനത്തിൽ വീണ്ടും ചേർത്തത്: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'നികുതി വർഷം $1. അധിക നികുതി: പുതിയ രീതിയിൽ $2, പഴയ രീതിയിൽ $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'നിങ്ങൾ പുതിയ വീട് $1 മാസമോ അതിൽ കുറവോ കൈവശം വച്ചു, അതിനാൽ നേട്ടം ഹ്രസ്വകാലം, സ്ലാബ് നിരക്കിൽ നികുതി.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'നിങ്ങൾ പുതിയ വീട് $1 മാസത്തിലധികം കൈവശം വച്ചു, അതിനാൽ നേട്ടം ദീർഘകാലം, $2 നിരക്കിൽ നികുതി.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'സെക്ഷൻ 86(7) ഇളവ് തുകയ്ക്ക്, പുതിയ വീട് വിറ്റ വർഷത്തെ ദീർഘകാല മൂലധന നേട്ടമായി $1 നിരക്കിൽ നികുതി ചുമത്തുന്നു.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'നികുതി $1 നിരക്കിൽ കണക്കാക്കി; നികുതി വർഷം $2 നിരക്കുകൾ ഈ സൈറ്റിൽ ഇല്ല.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1-ന് മുമ്പുള്ള നികുതി വർഷങ്ങൾക്ക് ഇതേ നിയമങ്ങൾ ആദായനികുതി നിയമം, $2-ൽ ആയിരുന്നു.'),
    (r"^Safe date: " + D + r"$",
     'സുരക്ഷിത തീയതി: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'സുരക്ഷിതം, ഇതിന് ശേഷം: $1 വർഷത്തെ പ്രീമിയം'),
]
