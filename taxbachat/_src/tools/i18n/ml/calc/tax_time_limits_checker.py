"""ml page ml/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='നികുതി നോട്ടീസ് സമയപരിധി പരിശോധന',
    title='ആദായനികുതി നോട്ടീസ് സമയത്ത് വന്നോ? 2025 നിയമത്തിലെ സമയപരിധികൾ' + " | " + C.SITE_NAME,
    desc='അറിയിപ്പ്, സൂക്ഷ്മപരിശോധന (scrutiny) നോട്ടീസ്, പുനർനിർണയ നോട്ടീസ് അല്ലെങ്കിൽ തിരുത്തൽ സമയത്ത് വന്നോ എന്ന് നോക്കുക: ആദായനികുതി നിയമം, 2025 വകുപ്പുകൾ 270, 282, 287.',
    blurb='നോട്ടീസ് സമയപരിധിക്കുള്ളിലാണോ? അറിയിപ്പ്, സൂക്ഷ്മപരിശോധന നോട്ടീസ്, പുനർനിർണയ നോട്ടീസ്, തിരുത്തൽ എന്നിവയുടെ അവസാന തീയതി.',
    h1='നികുതി നോട്ടീസ് സമയപരിധി പരിശോധന',
    lede='അറിയിപ്പ് (intimation), സൂക്ഷ്മപരിശോധന (scrutiny) നോട്ടീസ്, വിട്ടുപോയ വരുമാനത്തിന്റെ (escaped income) നോട്ടീസ് അല്ലെങ്കിൽ തിരുത്തൽ ഉത്തരവ് ലഭിച്ചോ? നികുതി വർഷം, റിട്ടേൺ ഫയൽ ചെയ്ത തീയതി, നോട്ടീസിലെ തീയതി എന്നിവ നൽകുക. ഓരോ ഘട്ടത്തിനും നിയമം നൽകുന്ന അവസാന തീയതിയും, നിങ്ങളുടെ നോട്ടീസ് അതിനുള്ളിൽ വന്നോ എന്നും കാണാം.',
    small='നികുതി വർഷം 2026-27 മുതൽ ആദായനികുതി നിയമം, 2025-ലെ സമയപരിധികൾ കണക്കാക്കുന്നു. ഒരു വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷം 31 മാർച്ചിനും, നാലു വർഷവും മൂന്നു മാസവും 30 ജൂണിനും അവസാനിക്കുന്നതായി എടുത്തിരിക്കുന്നു. ഇത് നിയമത്തെക്കുറിച്ചുള്ള ഞങ്ങളുടെ വായനയാണ്, നിങ്ങളുടെ കേസിലെ വിധിയല്ല. ' + SHORT,
    secs=[
        ('സമയപരിധികൾ', [
            'പ്രോസസ്സിങ്ങിനു ശേഷമുള്ള അറിയിപ്പ്: റിട്ടേൺ ഫയൽ ചെയ്ത സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ ഒൻപതു മാസം (വകുപ്പ് 270(4); പഴയ 143(1)). സൂക്ഷ്മപരിശോധന (scrutiny) നോട്ടീസ്: അതേ സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ മൂന്നു മാസം (വകുപ്പ് 270(9); പഴയ 143(2)).',
            'കാരണം കാണിക്കൽ നോട്ടീസ്: നികുതി വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷം; വിട്ടുപോയ വരുമാനം ₹50 ലക്ഷമോ അതിൽ കൂടുതലോ ആണെങ്കിൽ ആറു വർഷം (വകുപ്പ് 282(2); പഴയ 148A). വിട്ടുപോയ വരുമാനത്തിന്റെ നോട്ടീസ്: നാലു വർഷവും മൂന്നു മാസവും, അല്ലെങ്കിൽ ₹50 ലക്ഷമോ കൂടുതലോ ആണെങ്കിൽ ആറു വർഷവും മൂന്നു മാസവും (വകുപ്പ് 282(1); പഴയ 148). നികുതി വർഷത്തിന്റെ അവസാനം മുതൽ ഒരു വർഷത്തിനുള്ളിൽ ഇവയിൽ ഒരു നോട്ടീസും ഇല്ല (വകുപ്പ് 282(3)).',
            'തിരുത്തൽ (rectification): ഉത്തരവോ അറിയിപ്പോ പാസാക്കിയ സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷം (വകുപ്പ് 287(8); പഴയ 154).',
        ]),
        ('ആശ്രയിക്കുന്നതിനു മുമ്പ്', [
            'ഈ പേജ് നികുതി വർഷം 2026-27 മുതലുള്ളവയ്ക്കാണ്. മുൻ വർഷങ്ങൾക്ക് ആദായനികുതി നിയമം, 1961-ഉം 2025 നിയമത്തിലെ മാറ്റച്ചട്ടങ്ങളും (വകുപ്പ് 536) തീരുമാനിക്കുന്നു: ചാർട്ടേഡ് അക്കൗണ്ടന്റിനെക്കൊണ്ട് പരിശോധിപ്പിക്കുക.',
            'അപ്പീലിലെയോ കോടതിയുടെയോ ഉത്തരവ്, അല്ലെങ്കിൽ അംഗീകാര പാനലിന്റെ (Approving Panel) നിർദേശം നടപ്പാക്കാൻ നോട്ടീസ് എപ്പോൾ വേണമെങ്കിലും വരാം (വകുപ്പ് 283, ധനകാര്യ നിയമം, 2026 മാറ്റിയത്).',
            'അവസാന ദിവസം എങ്ങനെ എണ്ണണം, നോട്ടീസിലെ ഏതു തീയതി കണക്കിലെടുക്കണം, വൈകി വന്ന നോട്ടീസ് അസാധുവാണോ എന്നത് കോടതികൾ തീരുമാനിക്കുന്നു. തീയതി അടുത്താണെങ്കിൽ ചാർട്ടേഡ് അക്കൗണ്ടന്റിനെ കാണുക, മറുപടി എന്നാലും സമയത്ത് നൽകുക.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'നികുതി വർഷവും നിങ്ങളുടെ റിട്ടേണും',
    'Before 2026-27':
        '2026-27-നു മുമ്പ്',
    'The year the income was earned':
        'വരുമാനം നേടിയ വർഷം',
    'Date you filed the return':
        'റിട്ടേൺ ഫയൽ ചെയ്ത തീയതി',
    'Blank if you have not filed':
        'ഫയൽ ചെയ്തിട്ടില്ലെങ്കിൽ ഒഴിച്ചിടുക',
    'The notice or order':
        'നോട്ടീസ് അല്ലെങ്കിൽ ഉത്തരവ്',
    'What did you get?':
        'നിങ്ങൾക്ക് എന്താണ് ലഭിച്ചത്?',
    'Nothing yet: show the dates':
        'ഇതുവരെ ഒന്നുമില്ല: തീയതികൾ കാണിക്കുക',
    'Intimation after processing (section 270(1))':
        'പ്രോസസ്സിങ്ങിനു ശേഷമുള്ള അറിയിപ്പ് (വകുപ്പ് 270(1))',
    'Scrutiny notice (section 270(8))':
        'സൂക്ഷ്മപരിശോധന (scrutiny) നോട്ടീസ് (വകുപ്പ് 270(8))',
    'Notice to show cause (section 281)':
        'കാരണം കാണിക്കൽ നോട്ടീസ് (വകുപ്പ് 281)',
    'Notice about escaped income (section 280)':
        'വിട്ടുപോയ വരുമാനത്തിന്റെ നോട്ടീസ് (വകുപ്പ് 280)',
    'Rectification order (section 287)':
        'തിരുത്തൽ (rectification) ഉത്തരവ് (വകുപ്പ് 287)',
    'Date on the notice or order':
        'നോട്ടീസിലെയോ ഉത്തരവിലെയോ തീയതി',
    'For a scrutiny notice, the date it was served on you':
        'സൂക്ഷ്മപരിശോധന നോട്ടീസിന്, അത് നിങ്ങൾക്ക് ലഭിച്ച തീയതി',
    'Escaped income named in the notice':
        'നോട്ടീസിൽ പറയുന്ന വിട്ടുപോയ വരുമാനം',
    'Blank if the notice does not say':
        'നോട്ടീസിൽ ഇല്ലെങ്കിൽ ഒഴിച്ചിടുക',
    'Rectification':
        'തിരുത്തൽ (rectification)',
    'Date of the order or intimation being corrected':
        'തിരുത്തുന്ന ഉത്തരവിന്റെയോ അറിയിപ്പിന്റെയോ തീയതി',
    'Only for a rectification order':
        'തിരുത്തൽ ഉത്തരവിന് മാത്രം',
    'Time limits':
        'സമയപരിധികൾ',
    'Pick the tax year to see the time limits.':
        'സമയപരിധികൾ കാണാൻ നികുതി വർഷം തിരഞ്ഞെടുക്കുക.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ഈ പേജ് നികുതി വർഷം 2026-27 മുതൽ ആദായനികുതി നിയമം, 2025-ലെ സമയപരിധികൾ കണക്കാക്കുന്നു. മുൻ വർഷത്തിന് പഴയ നിയമത്തിലെ സമയപരിധികളും 2025 നിയമത്തിലെ മാറ്റച്ചട്ടങ്ങളും (വകുപ്പ് 536) തീരുമാനിക്കുന്നു: ചാർട്ടേഡ് അക്കൗണ്ടന്റിനെക്കൊണ്ട് പരിശോധിപ്പിക്കുക.',
    'Pick the tax year.':
        'നികുതി വർഷം തിരഞ്ഞെടുക്കുക.',
    'Check the dates.':
        'തീയതികൾ പരിശോധിക്കുക.',
    'Amounts can’t be below zero.':
        'തുകകൾ പൂജ്യത്തിൽ താഴെയാകരുത്.',
    'Check the filing date: a return is filed after its tax year ends.':
        'റിട്ടേൺ ഫയൽ ചെയ്ത തീയതി പരിശോധിക്കുക: നികുതി വർഷം കഴിഞ്ഞശേഷമാണ് റിട്ടേൺ ഫയൽ ചെയ്യുന്നത്.',
    'Enter the date on the notice or order.':
        'നോട്ടീസിലെയോ ഉത്തരവിലെയോ തീയതി നൽകുക.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'റിട്ടേൺ ഫയൽ ചെയ്ത തീയതി നൽകുക: അറിയിപ്പിന്റെയും സൂക്ഷ്മപരിശോധന നോട്ടീസിന്റെയും സമയപരിധി അവിടെ നിന്നാണ് എണ്ണുന്നത്.',
    'Enter the date of the order or intimation being corrected.':
        'തിരുത്തുന്ന ഉത്തരവിന്റെയോ അറിയിപ്പിന്റെയോ തീയതി നൽകുക.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'തീയതികൾ പരിശോധിക്കുക: നോട്ടീസ് റിട്ടേണിനു ശേഷം വരുന്നു, തിരുത്തൽ അത് തിരുത്തുന്ന ഉത്തരവിനു ശേഷവും.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'വകുപ്പ് 270(4): റിട്ടേൺ ഫയൽ ചെയ്ത സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ ഒൻപതു മാസത്തിനു ശേഷം ഒരു അറിയിപ്പും ഇല്ല.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'വകുപ്പ് 270(9): റിട്ടേൺ ഫയൽ ചെയ്ത സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ മൂന്നു മാസത്തിനു ശേഷം ഒരു സൂക്ഷ്മപരിശോധന നോട്ടീസും ഇല്ല.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'വകുപ്പ് 287(8): തിരുത്തുന്ന ഉത്തരവിന്റെയോ അറിയിപ്പിന്റെയോ സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷത്തിനു ശേഷം ഒരു തിരുത്തലും ഇല്ല.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ഓരോ ഘട്ടത്തിന്റെയും അവസാന തീയതി, ആദായനികുതി നിയമം, 2025 നിശ്ചയിച്ചതുപോലെ.',
    'Days to spare':
        'ബാക്കി ദിവസം',
    'Days after the last date':
        'അവസാന തീയതിക്കു ശേഷമുള്ള ദിവസം',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'നിങ്ങളുടെ റിട്ടേണിന് നോട്ടീസിന് നൽകാവുന്ന ഏറ്റവും നേരത്തെയുള്ള തീയതി (വകുപ്പ് 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'നിങ്ങളുടെ റിട്ടേണിന് നോട്ടീസിന് നൽകാവുന്ന ഏറ്റവും വൈകിയ തീയതി (വകുപ്പ് 280(1)(c))',
    'Needs the filing date':
        'റിട്ടേൺ ഫയൽ ചെയ്ത തീയതി വേണം',
    'Intimation after processing, last date (section 270(4))':
        'പ്രോസസ്സിങ്ങിനു ശേഷമുള്ള അറിയിപ്പ്, അവസാന തീയതി (വകുപ്പ് 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'സൂക്ഷ്മപരിശോധന നോട്ടീസ്, അവസാന തീയതി (വകുപ്പ് 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'കാരണം കാണിക്കൽ അല്ലെങ്കിൽ വിട്ടുപോയ വരുമാനത്തിന്റെ നോട്ടീസ്, ഇതിനു മുമ്പ് ഇല്ല (വകുപ്പ് 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'കാരണം കാണിക്കൽ നോട്ടീസ്, അവസാന തീയതി (വകുപ്പ് 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'കാരണം കാണിക്കൽ നോട്ടീസ്, വലിയ വിട്ടുപോയ വരുമാനം (വകുപ്പ് 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'വിട്ടുപോയ വരുമാനത്തിന്റെ നോട്ടീസ്, അവസാന തീയതി (വകുപ്പ് 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'വിട്ടുപോയ വരുമാനത്തിന്റെ നോട്ടീസ്, വലിയ വിട്ടുപോയ വരുമാനം (വകുപ്പ് 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'തിരുത്തൽ, അവസാന തീയതി (വകുപ്പ് 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'റിട്ടേൺ ഫയൽ ചെയ്ത തീയതി ഇല്ലാതെ അറിയിപ്പിന്റെയും സൂക്ഷ്മപരിശോധന നോട്ടീസിന്റെയും സമയപരിധി കണക്കാക്കാനാവില്ല.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'അപ്പീലിലെയോ കോടതിയുടെയോ ഉത്തരവ്, അല്ലെങ്കിൽ അംഗീകാര പാനലിന്റെ (Approving Panel) നിർദേശം നടപ്പാക്കാൻ നോട്ടീസ് പിന്നീടും വരാം (വകുപ്പ് 283, ധനകാര്യ നിയമം, 2026 മാറ്റിയത്).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'നോട്ടീസോ ഉത്തരവോ സമയപരിധിക്കു പുറത്താണ് വന്നതെങ്കിൽ, മറുപടിയിൽ അത് എഴുതുക, ചാർട്ടേഡ് അക്കൗണ്ടന്റിനെ കാണിക്കുക: ഈ പേജ് നിയമത്തിന്റെ വായനയാണ്, നിങ്ങളുടെ കേസിലെ വിധിയല്ല.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'നിയമത്തെക്കുറിച്ചുള്ള ഞങ്ങളുടെ വായനപ്രകാരം എണ്ണിയത്: നികുതി വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷം 31 മാർച്ചിനും, നാലു വർഷവും മൂന്നു മാസവും 30 ജൂണിനും അവസാനിക്കുന്നു. സൂക്ഷ്മപരിശോധന നോട്ടീസിന് നിയമം അത് നിങ്ങൾക്ക് ലഭിച്ച ദിവസം എണ്ണുന്നു; മറ്റുള്ളവയ്ക്ക് അത് പുറപ്പെടുവിച്ച ദിവസം.',
    'Value':
        'മൂല്യം',
    'Notice explainer':
        'നോട്ടീസ് വിശദീകരണം',
    'Appeal deadline and fee calculator':
        'അപ്പീൽ അവസാന തീയതിയും ഫീസും',
    'Intimation checker':
        'അറിയിപ്പ് (intimation) പരിശോധന',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'നികുതി വർഷം $1$2$3-ലെ സമയപരിധികൾ'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'സമയപരിധിക്കുള്ളിൽ, അത് $1$2$3 വരെ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'സമയപരിധിക്കു ശേഷം, അത് $1$2$3-ന് അവസാനിച്ചു'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'വിട്ടുപോയ വരുമാനം $1$2$3 അല്ലെങ്കിൽ കൂടുതലാണെങ്കിൽ മാത്രം സമയത്ത്'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'നിയമം അനുവദിക്കുന്നതിനു മുമ്പ്: $1$2$3-നു മുമ്പ് ഇല്ല'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'വകുപ്പ് 282(2): നികുതി വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷം, അല്ലെങ്കിൽ വിട്ടുപോയ വരുമാനം $1 അല്ലെങ്കിൽ കൂടുതലാണെങ്കിൽ ആറു വർഷം.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'വകുപ്പ് 282(1): നികുതി വർഷത്തിന്റെ അവസാനം മുതൽ നാലു വർഷവും മൂന്നു മാസവും, അല്ലെങ്കിൽ വിട്ടുപോയ വരുമാനം $1 അല്ലെങ്കിൽ കൂടുതലാണെങ്കിൽ ആറു വർഷവും മൂന്നു മാസവും.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'വലിയ വിട്ടുപോയ വരുമാനം എന്നാൽ $1 അല്ലെങ്കിൽ കൂടുതൽ (വകുപ്പ് 282(1)(b), (2)(b)). വകുപ്പ് 280 നോട്ടീസിന് ഉദ്യോഗസ്ഥന്റെ കൈവശം അത് കാണിക്കുന്ന കണക്കുപുസ്തകങ്ങളോ രേഖകളോ തെളിവുകളോ ഉണ്ടാകണം.'),
    ('^(\\d+) days?$',
     '$1 ദിവസം'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
