"""ml page ml/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 റിട്ടേൺ: വഴികൾ, ഫീസ്, പലിശ',
    title='2026-27 റിട്ടേൺ വിട്ടുപോയോ തെറ്റിയോ? വഴികൾ, ഫീസ്, പലിശ' + " | " + C.SITE_NAME,
    desc='2026-27 റിട്ടേൺ വിട്ടുപോയോ തെറ്റിയോ? ഒരു തീയതിയിൽ കാണുക: അവസാന തീയതി, വൈകിയ, പുതുക്കിയ, അപ്ഡേറ്റഡ് റിട്ടേണിന്റെ സമയം, വൈകിയ ഫീസ്, പലിശ.',
    blurb='2026-27 റിട്ടേൺ ഫയൽ ചെയ്തില്ലേ, അതോ തെറ്റ് കണ്ടോ? ഏപ്രിൽ 2027 മുതൽ ഒരു തീയതിയിൽ തുറന്ന വഴികൾ: വൈകിയ, പുതുക്കിയ അല്ലെങ്കിൽ അപ്ഡേറ്റഡ് റിട്ടേൺ, ഫീസ്, പലിശ.',
    h1='2026-27 റിട്ടേൺ വിട്ടുപോയോ തെറ്റിയോ? നിങ്ങളുടെ വഴികൾ, ഫീസ്, പലിശ',
    lede='നികുതി വർഷം 2026-27 ആദായനികുതി നിയമം, 2025 പ്രകാരമുള്ള ആദ്യ വർഷമാണ്; അതിന്റെ റിട്ടേൺ ഏപ്രിൽ 2027 മുതൽ ഫയൽ ചെയ്യാം. നിങ്ങളുടെ വരുമാനം ഏതു തരം, റിട്ടേൺ ഫയൽ ചെയ്തോ, അതിൽ മാറ്റം വേണോ എന്നു പറയുക. ആ തീയതിയിൽ തുറന്ന വഴി, അതിന്റെ അവസാന ദിവസം, ഫീസ്, അടയ്ക്കാത്ത നികുതിയുടെ പലിശ എന്നിവ കാണാം.',
    small='നികുതി വർഷം 2026-27, സാധാരണ കേസുകൾ മാത്രം: അസസ്മെന്റ് (assessment), റെയ്ഡ് അല്ലെങ്കിൽ സർവേ നടക്കുന്ന വർഷമല്ല, ട്രാൻസ്ഫർ പ്രൈസിംഗ് റിപ്പോർട്ടുള്ള കേസുമല്ല. ' + SHORT,
    secs=[
        ('2026-27-ലെ വഴികളും തീയതികളും', [
            'യഥാർത്ഥ റിട്ടേൺ (വകുപ്പ് 263(1)): 31 ജൂലൈ 2027 വരെ; ഓഡിറ്റില്ലാത്ത ബിസിനസ് വരുമാനമുണ്ടെങ്കിൽ 31 ഓഗസ്റ്റ് 2027, ഓഡിറ്റുണ്ടെങ്കിൽ 31 ഒക്ടോബർ 2027. ഫീസില്ല.',
            'വൈകിയ റിട്ടേൺ (വകുപ്പ് 263(4)): 31 ഡിസംബർ 2027 വരെ, അതായത് നികുതി വർഷം കഴിഞ്ഞ് ഒൻപതു മാസത്തിനുള്ളിൽ. വൈകിയ ഫീസ്: ആകെ വരുമാനം ₹5 ലക്ഷം വരെയെങ്കിൽ ₹1,000, അതിൽ കൂടുതലെങ്കിൽ ₹5,000 (വകുപ്പ് 428(a)), ഒപ്പം അടയ്ക്കാത്ത നികുതിക്ക് മാസം 1% പലിശ (വകുപ്പ് 423).',
            'പുതുക്കിയ റിട്ടേൺ (വകുപ്പ് 263(5), ധനകാര്യ നിയമം, 2026 മാറ്റിയത്): 31 മാർച്ച് 2028 വരെ, അതായത് നികുതി വർഷം കഴിഞ്ഞ് പന്ത്രണ്ടു മാസത്തിനുള്ളിൽ. 31 ഡിസംബർ 2027 കഴിഞ്ഞാൽ അതേ ഫീസ് (വകുപ്പ് 428(b)).',
            'അപ്ഡേറ്റഡ് റിട്ടേൺ (വകുപ്പ് 263(6)): 31 മാർച്ച് 2032 വരെ, അടുത്ത സാമ്പത്തിക വർഷാവസാനം മുതൽ 48 മാസം, നികുതിയുടെയും പലിശയുടെയും 25% മുതൽ 70% വരെ അധിക നികുതിയോടെ.',
        ]),
        ('എങ്ങനെ ഉപയോഗിക്കാം', [
            'നിങ്ങളുടെ വരുമാന തരം തിരഞ്ഞെടുക്കുക, റിട്ടേൺ ഫയൽ ചെയ്തോ, അതിൽ മാറ്റം വേണോ എന്നു പറയുക.',
            'വേണമെങ്കിൽ ആകെ വരുമാനവും അടയ്ക്കാത്ത നികുതിയും നൽകുക: വരുമാനം ഫീസും ബാക്കി നികുതി പലിശയും നിശ്ചയിക്കുന്നു.',
            'തീയതി ഒഴിച്ചിട്ടാൽ ഇന്ത്യയിലെ ഇന്നത്തെ തീയതി; 31 മാർച്ച് 2027 കഴിഞ്ഞുള്ള തീയതി തിരഞ്ഞെടുത്ത് അപ്പോൾ എന്തു തുറന്നിരിക്കും എന്നു നോക്കുക.',
        ]),
        ('ഓർക്കുക', [
            '2026-27 റിട്ടേൺ നികുതി വർഷം കഴിഞ്ഞ (31 മാർച്ച് 2027) ശേഷമേ ഫയൽ ചെയ്യാനാകൂ. 25 ഡിസംബർ 2026 വരെ പോർട്ടലിൽ 2026-27 ഫോമുകൾ വന്നിരുന്നില്ല: ഫയൽ ചെയ്യും മുമ്പ് തീയതികളും ഫീസും അവിടെ ഉറപ്പാക്കുക.',
            'ഈ തീയതികളും തുകകളും നിയമം ഞങ്ങൾ മനസ്സിലാക്കിയ പ്രകാരം വായിച്ചു നൽകിയവയാണ്. ഏതു റിട്ടേണും 30 ദിവസത്തിനകം ഇ-വെരിഫൈ ചെയ്താലേ കണക്കിലെടുക്കൂ.',
            'ഈ പേജ് ഒന്നും ഫയൽ ചെയ്യുന്നില്ല, കാലതാമസ ഇളവിനെക്കുറിച്ച് തീരുമാനിക്കുന്നില്ല, നവംബർ 30-ലെ ട്രാൻസ്ഫർ പ്രൈസിംഗ് കേസുകൾ നോക്കുന്നില്ല.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'നിങ്ങളുടെ 2026-27 റിട്ടേൺ',
    'Your income':
        'നിങ്ങളുടെ വരുമാനം',
    'Salary, pension or other income':
        'ശമ്പളം, പെൻഷൻ അല്ലെങ്കിൽ മറ്റു വരുമാനം',
    'Business, no audit':
        'ബിസിനസ്, ഓഡിറ്റില്ല',
    'Accounts audited':
        'കണക്കുകൾക്ക് ഓഡിറ്റുണ്ട്',
    'Filed your 2026-27 return?':
        '2026-27 റിട്ടേൺ ഫയൽ ചെയ്തോ?',
    'Not yet':
        'ഇതുവരെ ഇല്ല',
    'If filed: need to change something?':
        'ഫയൽ ചെയ്തെങ്കിൽ: എന്തെങ്കിലും മാറ്റണോ?',
    'Correct a mistake or add income':
        'തെറ്റ് തിരുത്തണം അല്ലെങ്കിൽ വരുമാനം ചേർക്കണം',
    'Fee and interest':
        'ഫീസും പലിശയും',
    'Total income for 2026-27':
        '2026-27-ലെ ആകെ വരുമാനം',
    'Tax unpaid at the due date':
        'അവസാന തീയതിയിൽ അടയ്ക്കാത്ത നികുതി',
    'Your tax less TDS and advance tax':
        'നിങ്ങളുടെ നികുതിയിൽ നിന്ന് TDS-ഉം മുൻകൂർ നികുതിയും കുറച്ച്',
    'Check another date':
        'മറ്റൊരു തീയതി നോക്കുക',
    'Blank is today; pick a date to plan ahead':
        'ഒഴിച്ചിട്ടാൽ ഇന്ന്; മുൻകൂട്ടി ആസൂത്രണം ചെയ്യാൻ തീയതി തിരഞ്ഞെടുക്കുക',
    'Your routes':
        'നിങ്ങളുടെ വഴികൾ',
    'Choose whether you filed your 2026-27 return.':
        '2026-27 റിട്ടേൺ ഫയൽ ചെയ്തോ എന്നു തിരഞ്ഞെടുക്കുക.',
    'Work out the late fee and interest':
        'വൈകിയ ഫീസും പലിശയും കണക്കാക്കുക',
    'Work out the tax on an updated return':
        'അപ്ഡേറ്റഡ് റിട്ടേണിലെ നികുതി കണക്കാക്കുക',
    '1 day left':
        '1 ദിവസം ബാക്കി',
    'today is the last day':
        'ഇന്നാണ് അവസാന ദിവസം',
    'Every window for 2026-27 has closed.':
        '2026-27-ലെ എല്ലാ വഴികളും അടഞ്ഞു.',
    'Enter the tax unpaid at the due date to see the interest.':
        'പലിശ കാണാൻ അവസാന തീയതിയിൽ അടയ്ക്കാത്ത നികുതി നൽകുക.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'അപ്ഡേറ്റഡ് റിട്ടേണിന് വരുമാനമോ നികുതിയോ ചേർക്കാൻ മാത്രമേ കഴിയൂ. നിങ്ങളുടെ നികുതി കുറയ്ക്കുന്ന തെറ്റ് ഇങ്ങനെ തിരുത്താനാവില്ല.',
    'Route':
        'വഴി',
    'On this date':
        'ഈ തീയതിയിൽ',
    'Cost':
        'ചെലവ്',
    'Original return':
        'യഥാർത്ഥ റിട്ടേൺ',
    'Belated return (not filed)':
        'വൈകിയ റിട്ടേൺ (ഫയൽ ചെയ്തിട്ടില്ല)',
    'Revised return (filed)':
        'പുതുക്കിയ റിട്ടേൺ (ഫയൽ ചെയ്തത്)',
    'Updated return':
        'അപ്ഡേറ്റഡ് റിട്ടേൺ',
    'No fee':
        'ഫീസില്ല',
    'Fee by income':
        'വരുമാനം അനുസരിച്ച് ഫീസ്',
    'Fee by income, plus interest':
        'വരുമാനം അനുസരിച്ച് ഫീസ്, ഒപ്പം പലിശ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ഫീസ് $1 ആണോ $2 ആണോ എന്ന് ഇതു നിശ്ചയിക്കുന്നു'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 വരെയുള്ള വരുമാനത്തിന് $1, അതിൽ കൂടുതലെങ്കിൽ $3 (റിട്ടേൺ നിർബന്ധമല്ലെങ്കിൽ ഫീസില്ല)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 വരെയുള്ള വരുമാനത്തിന് $1, അതിൽ കൂടുതലെങ്കിൽ $3'),
    ('^(\\d+) days left$',
     '$1 ദിവസം ബാക്കി'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'ഫയൽ ചെയ്യാൻ ഒന്നുമില്ല: $1നിങ്ങളുടെ റിട്ടേൺ അതേപടി നിലനിൽക്കും$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27-ലെ എല്ലാ വഴികളും അടഞ്ഞു: $1ചാർട്ടേഡ് അക്കൗണ്ടന്റുമായി സംസാരിക്കുക$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'നികുതി വർഷം 2026-27 $1-ന് അവസാനിക്കും: $2നിങ്ങളുടെ റിട്ടേൺ $3-നകം ഫയൽ ചെയ്യണം$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'നിങ്ങളുടെ റിട്ടേൺ $1-നകം ഫയൽ ചെയ്യണം: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'വൈകിയ റിട്ടേൺ $1 വരെ തുറന്നിരിക്കും: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'വൈകിയ റിട്ടേണിന്റെ സമയം $1-ന് അവസാനിച്ചു: $2അപ്ഡേറ്റഡ് റിട്ടേൺ അല്ലെങ്കിൽ കാലതാമസ ഇളവ്$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'നിങ്ങളുടെ റിട്ടേൺ പുതുക്കുക: $1$2 വരെ തുറന്നിരിക്കും$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'പുതുക്കാനുള്ള സമയം $1-ന് അവസാനിച്ചു: $2അപ്ഡേറ്റഡ് റിട്ടേൺ$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 റിട്ടേൺ നികുതി വർഷം കഴിഞ്ഞ്, ഇ-ഫയലിംഗ് പോർട്ടലിൽ അതിന്റെ ഫോമുകൾ വന്ന ശേഷമേ ഫയൽ ചെയ്യാനാകൂ. $1-നകം ഫയൽ ചെയ്താൽ വൈകിയ ഫീസുമില്ല, വൈകിയതിന്റെ പലിശയുമില്ല.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1-നകം ഫയൽ ചെയ്താൽ വൈകിയ ഫീസുമില്ല, വൈകിയതിന്റെ പലിശയുമില്ല.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'അവസാന തീയതി $1 ആയിരുന്നു. ഇപ്പോൾ ഫയൽ ചെയ്യുന്ന റിട്ടേണിന് $2 വൈകിയ ഫീസ് (വകുപ്പ് 428(a)), അവസാന തീയതിയിൽ അടയ്ക്കാത്ത നികുതിക്ക് ഓരോ മാസത്തിനും മാസഭാഗത്തിനും $3 പലിശ (വകുപ്പ് 423). $4വൈകിയ ഫയലിംഗ് ഫീസ് കാൽക്കുലേറ്റർ$5 കാണുക.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 അപ്ഡേറ്റഡ് റിട്ടേൺ (വകുപ്പ് 263(6)) $1 വരെ തുറന്നിരിക്കും. അതിൽ നികുതി കൂടണം: നിങ്ങളുടെ നികുതി കുറയ്ക്കാനോ റീഫണ്ട് കൂട്ടാനോ കഴിയില്ല, വർഷത്തിൽ ഒന്നു മാത്രം. $2-നകം ഫയൽ ചെയ്താൽ നികുതിയുടെയും പലിശയുടെയും $3 അധിക നികുതി (വകുപ്പ് 267(5)). $4അപ്ഡേറ്റഡ് റിട്ടേൺ കാൽക്കുലേറ്റർ$5 കാണുക.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'കാലതാമസ ഇളവിനു ശേഷം റിട്ടേൺ: റീഫണ്ട് കിട്ടാനോ നഷ്ടം മുന്നോട്ടു കൊണ്ടുപോകാനോ ഉണ്ടെങ്കിൽ, യഥാർത്ഥ ബുദ്ധിമുട്ടുണ്ടെങ്കിൽ, കാലതാമസ ഇളവ് (condonation) ചോദിക്കാം, അംഗീകാരം കിട്ടിയ ശേഷമേ ഫയൽ ചെയ്യാവൂ. റിട്ടേൺ ഫയലിംഗ് ഗൈഡിൽ $1കാലതാമസ ഇളവിനു ശേഷം ഫയലിംഗ്$2 കാണുക.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1-നകം പുതുക്കിയാൽ ഫീസില്ല; ഇത് നികുതി വർഷം കഴിഞ്ഞ് ഒൻപതു മാസത്തെ തീയതിയാണ്. അതിനു ശേഷം ഫീസ് $2 (വകുപ്പ് 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 കഴിഞ്ഞ്, അതായത് നികുതി വർഷം കഴിഞ്ഞ് ഒൻപതു മാസത്തിനു ശേഷം, പുതുക്കിയ റിട്ടേണിന് $2 ഫീസുണ്ട് (വകുപ്പ് 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'പുതുക്കിയ റിട്ടേൺ നിങ്ങൾ ഫയൽ ചെയ്തതിനു പകരമാകും: വരുമാനം, കിഴിവുകൾ, TDS ക്രെഡിറ്റ് അല്ലെങ്കിൽ വിവരങ്ങൾ. $1പുതുക്കിയ റിട്ടേൺ പരിശോധന$2 കാണുക.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'എന്തെങ്കിലും തെറ്റ് കണ്ടാൽ പുതുക്കിയ റിട്ടേൺ $1 വരെ തുറന്നിരിക്കും. $2പുതുക്കിയ റിട്ടേൺ പരിശോധന$3 കാണുക.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'പുതുക്കാനുള്ള സമയം $1-ന് അവസാനിച്ചു. വിട്ടുപോയ വരുമാനം കണ്ടാൽ അപ്ഡേറ്റഡ് റിട്ടേൺ $2 വരെ തുറന്നിരിക്കും.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'അപ്ഡേറ്റഡ് റിട്ടേണിന്റെ സമയം $1 വരെയായിരുന്നു. അതിനു ശേഷവും വകുപ്പിന് വീണ്ടും അസസ്മെന്റ് നടത്താം.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'തീയതി കഴിഞ്ഞാൽ വൈകിയ റിട്ടേൺ $1 വരെ തുറന്നിരിക്കും, $2 വൈകിയ ഫീസും (വകുപ്പ് 428(a)) അടയ്ക്കാത്ത നികുതിക്ക് മാസം $3 പലിശയും (വകുപ്പ് 423) സഹിതം.'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 കുടിശ്ശിക നികുതിക്ക് പലിശ: $4 വരെ $3 മാസത്തേക്ക് $2, $6-ന് ഫയൽ ചെയ്താൽ $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 വരെ തുറന്നിരിക്കും (ഫയൽ ചെയ്ത റിട്ടേണിനു ശേഷം ഒരുപക്ഷേ $2-ന്റെ പിറ്റേന്നു മുതൽ മാത്രം: പോർട്ടലിൽ നോക്കുക)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 വരെ തുറന്നിരിക്കും'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 മുതൽ അടഞ്ഞു'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1-ന്റെ പിറ്റേന്നു മുതൽ'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ഫീസ്, ഒപ്പം പലിശ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ഫീസ്'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 വരെ ഫീസില്ല'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 മുതൽ $2 വരെ അധിക നികുതി'),
    ('^(\\d+%) more tax$',
     '$1 അധിക നികുതി'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 പ്രകാരം നോക്കിയത്. ഏതു റിട്ടേണും $2 ദിവസത്തിനകം ഇ-വെരിഫൈ ചെയ്യുക, അല്ലെങ്കിൽ ഫയൽ ചെയ്യാത്തതായി കണക്കാക്കും. ഇത് വിവരമാണ്, ഉപദേശമല്ല: അസസ്മെന്റ് നടക്കുന്ന വർഷത്തിന് ചാർട്ടേഡ് അക്കൗണ്ടന്റിനോട് ചോദിക്കുക.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 റിട്ടേണിനുള്ള എന്റെ വഴികൾ: $1'),
]
