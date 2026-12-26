"""ml page ml/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ബദൽ മിനിമം നികുതി (AMT) കാൽക്കുലേറ്റർ',
    title='ബദൽ മിനിമം നികുതി (AMT) കാൽക്കുലേറ്റർ: ഫേം, LLP, മറ്റുള്ളവർക്ക്' + " | " + C.SITE_NAME,
    desc='സെക്ഷൻ 206(2) പ്രകാരം 2026-27ലെ ബദൽ മിനിമം നികുതി: ക്രമീകരിച്ച മൊത്ത വരുമാനം, സാധാരണ നികുതിയുമായി താരതമ്യം, മുന്നോട്ട് പോകുന്ന ക്രെഡിറ്റ്.',
    blurb='ലാഭത്തിൽ കിഴിവ് എടുക്കുന്ന ഫേം, LLP, സഹകരണ സംഘം അല്ലെങ്കിൽ വ്യക്തിക്ക്: ബദൽ മിനിമം നികുതി, അത് സാധാരണ നികുതിയേക്കാൾ കൂടുതലാണോ, മുന്നോട്ട് പോകുന്ന ക്രെഡിറ്റ്.',
    h1='ബദൽ മിനിമം നികുതി (AMT) കാൽക്കുലേറ്റർ',
    lede='ലാഭത്തിൽ കിഴിവ് എടുക്കുന്ന ഫേം, LLP, സഹകരണ സംഘം അല്ലെങ്കിൽ വ്യക്തി ക്രമീകരിച്ച മൊത്ത വരുമാനത്തിന്റെ കുറഞ്ഞത് {rate} നികുതി അടയ്ക്കണം. വർഷത്തെ കണക്കുകൾ നൽകി, AMT നിങ്ങളുടെ സാധാരണ നികുതിയേക്കാൾ കൂടുതലാണോ, എത്ര ക്രെഡിറ്റ് ബാക്കിയാകും എന്ന് കാണുക.'.format(**R),
    small='നികുതി വർഷം 2026-27, താമസക്കാരൻ, എല്ലാ വരുമാനവും സാധാരണ നിരക്കിൽ (പ്രത്യേക നിരക്കുള്ള മൂലധന നേട്ടം ഇല്ല), വിദേശ നികുതി ക്രെഡിറ്റ് ഇല്ല. സാധാരണ നികുതിയിലും AMT-യിലും സർചാർജും (മാർജിനൽ റിലീഫോടെ) സെസ്സും ചേർത്തിട്ടുണ്ട്, റിട്ടേൺ ഫോമുകളിലെ പോലെ; ചാർട്ടേഡ് അക്കൗണ്ടന്റുമായി ഉറപ്പാക്കുക.' + ' ' + SHORT,
    secs=[
        ('ഇത് എങ്ങനെ പ്രവർത്തിക്കുന്നു', [
            'ക്രമീകരിച്ച മൊത്ത വരുമാനം: മൊത്ത വരുമാനം, അതിനൊപ്പം സെക്ഷൻ 138 മുതൽ 152 വരെയുള്ള (149 അല്ല) കിഴിവുകൾ, സെക്ഷൻ 46 കിഴിവിൽ നിന്ന് ആ ആസ്തികൾക്ക് ലഭിക്കുമായിരുന്ന തേയ്മാനം കുറച്ചത് (സെക്ഷൻ 206(2)(b)(i)).',
            'AMT: ക്രമീകരിച്ച മൊത്ത വരുമാനത്തിന്റെ {rate}; സഹകരണ സംഘത്തിന് {coop}, മാറ്റാവുന്ന വിദേശ നാണ്യത്തിൽ മാത്രം വരുമാനമുള്ള IFSC യൂണിറ്റിന് {ifsc}. സാധാരണ നികുതിയിലെ പോലെ സർചാർജും സെസ്സും ചേരും.'.format(**R),
            'ഏതാണ് അടയ്ക്കുക: സാധാരണ നികുതി AMT-യേക്കാൾ കുറവാണെങ്കിൽ നിങ്ങൾ AMT അടയ്ക്കും (സെക്ഷൻ 206(2)(a)).',
            'ക്രെഡിറ്റ്: സാധാരണ നികുതിയേക്കാൾ കൂടുതൽ അടച്ച AMT ക്രെഡിറ്റാകും. പിന്നീടുള്ള ഒരു വർഷം സാധാരണ നികുതി AMT-യേക്കാൾ കൂടുമ്പോൾ, ആ വ്യത്യാസം വരെ ഇത് തട്ടിക്കിഴിക്കാം, പരമാവധി {yrs} നികുതി വർഷം. ഇതിന് പലിശ ലഭിക്കില്ല.'.format(**R),
        ]),
        ('ഇത് ആർക്ക് ബാധകമല്ല', [
            'സെക്ഷൻ 138 മുതൽ 152 വരെ (149 ഒഴികെ) അല്ലെങ്കിൽ സെക്ഷൻ 46 പ്രകാരം ഒരു കിഴിവും എടുക്കാത്തവർ.',
            'പുതിയ നികുതി സമ്പ്രദായം (സെക്ഷൻ 202), സെക്ഷൻ 203 അല്ലെങ്കിൽ 204 നിരക്ക് തിരഞ്ഞെടുത്ത സഹകരണ സംഘം (ഈ കാൽക്കുലേറ്റർ സംഘത്തെ സാധാരണ നിരക്കിൽ എടുക്കുന്നു).',
            'ക്രമീകരിച്ച മൊത്ത വരുമാനം {free} വരെയുള്ള വ്യക്തി അല്ലെങ്കിൽ HUF.'.format(**R),
            'കമ്പനികൾ: അവയ്ക്ക് പകരം ബുക്ക് പ്രോഫിറ്റിൽ മിനിമം ആൾട്ടർനേറ്റ് ടാക്സ് (MAT) ഉണ്ട് (സെക്ഷൻ 206(1)).',
        ]),
        ('ചോദ്യങ്ങൾ', [
            'LLP എന്തിന് AMT അടയ്ക്കണം? സ്റ്റാർട്ടപ്പ് കിഴിവ് (സെക്ഷൻ 140) എടുക്കുന്ന LLP-യുടെ സാധാരണ നികുതി AMT-യേക്കാൾ വളരെ താഴെ പോകാം. അപ്പോൾ അത് AMT അടയ്ക്കും, അധികം അടച്ചത് പിന്നീട് ക്രെഡിറ്റായി തിരികെ ഉപകരിക്കും.',
            'റിപ്പോർട്ട് വേണോ? വേണം: അവസാന തീയതിക്ക് മുമ്പ് Form No. 67 (റൂൾ 138)-ൽ അക്കൗണ്ടന്റിന്റെ റിപ്പോർട്ട് (സെക്ഷൻ 206(2)(j)).',
            'AMT ബാധകമല്ലാത്ത വർഷം പഴയ ക്രെഡിറ്റ് ഉപയോഗിക്കാമോ? ഉപയോഗിക്കാം, സാധാരണ നികുതിയിൽ നിന്ന് AMT കുറച്ചത് വരെ (സെക്ഷൻ 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ആരാണ് അടയ്ക്കുന്നത്',
    'You are':
        'നിങ്ങൾ',
    'An individual':
        'വ്യക്തി',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ഫേം അല്ലെങ്കിൽ LLP',
    'A co-operative society':
        'സഹകരണ സംഘം',
    'Tax regime':
        'നികുതി സമ്പ്രദായം',
    'Old regime':
        'പഴയ സമ്പ്രദായം',
    'New regime':
        'പുതിയ സമ്പ്രദായം',
    'Individuals and HUFs only':
        'വ്യക്തികൾക്കും HUF-നും മാത്രം',
    'Age on 31 March 2027':
        '31 മാർച്ച് 2027-ന് പ്രായം',
    'Individuals only':
        'വ്യക്തികൾക്ക് മാത്രം',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'നിങ്ങൾ മാറ്റാവുന്ന വിദേശ നാണ്യത്തിൽ മാത്രം വരുമാനമുള്ള IFSC യൂണിറ്റാണോ?',
    'Tax year 2026-27':
        'നികുതി വർഷം 2026-27',
    'Total income':
        'മൊത്ത വരുമാനം',
    'After all deductions':
        'എല്ലാ കിഴിവുകൾക്കും ശേഷം',
    'Deductions under sections 138 to 152':
        'സെക്ഷൻ 138 മുതൽ 152 വരെയുള്ള കിഴിവുകൾ',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'സ്റ്റാർട്ടപ്പ്, അടിസ്ഥാന സൗകര്യം, ലാഭത്തിലെ മറ്റ് കിഴിവുകൾ (പഴയ 80-IA മുതൽ 80RRB വരെ), സെക്ഷൻ 149 അല്ല',
    'Section 46 deduction':
        'സെക്ഷൻ 46 കിഴിവ്',
    'Capital spending of a specified business (old 35AD)':
        'നിർദിഷ്ട ബിസിനസിന്റെ മൂലധനച്ചെലവ് (പഴയ 35AD)',
    'Depreciation those assets would have got':
        'ആ ആസ്തികൾക്ക് ലഭിക്കുമായിരുന്ന തേയ്മാനം',
    'Under section 33':
        'സെക്ഷൻ 33 പ്രകാരം',
    'AMT credit from earlier years':
        'മുൻ വർഷങ്ങളിലെ AMT ക്രെഡിറ്റ്',
    'AMT credit brought forward':
        'മുന്നോട്ട് കൊണ്ടുവന്ന AMT ക്രെഡിറ്റ്',
    'Your alternate minimum tax':
        'നിങ്ങളുടെ ബദൽ മിനിമം നികുതി',
    'Enter your total income and the deductions you claimed.':
        'നിങ്ങളുടെ മൊത്ത വരുമാനവും എടുത്ത കിഴിവുകളും നൽകുക.',
    'Firm, company or sole proprietor: tax compared':
        'ഫേം, കമ്പനി അല്ലെങ്കിൽ ഏക ഉടമ: നികുതി താരതമ്യം',
    'Tax saved by the section 46 write-off':
        'സെക്ഷൻ 46 മുഴുവൻ കിഴിവിലൂടെ നികുതി ലാഭം',
    'Work out your advance tax':
        'നിങ്ങളുടെ മുൻകൂർ നികുതി കണക്കാക്കുക',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'സെക്ഷൻ 138 മുതൽ 152 വരെ (149 ഒഴികെ) അല്ലെങ്കിൽ സെക്ഷൻ 46 പ്രകാരം കിഴിവ് എടുത്താൽ മാത്രമേ AMT ബാധകമാകൂ (സെക്ഷൻ 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'പുതിയ നികുതി സമ്പ്രദായത്തിൽ AMT ബാധകമല്ല (സെക്ഷൻ 206(2)(d)(ii)).',
    'Adjusted total income':
        'ക്രമീകരിച്ച മൊത്ത വരുമാനം',
    'Regular tax':
        'സാധാരണ നികുതി',
    'Tax payable':
        'അടയ്ക്കേണ്ട നികുതി',
    'AMT credit made this year':
        'ഈ വർഷം ഉണ്ടായ AMT ക്രെഡിറ്റ്',
    'AMT credit set off this year':
        'ഈ വർഷം തട്ടിക്കിഴിച്ച AMT ക്രെഡിറ്റ്',
    'AMT credit carried forward':
        'മുന്നോട്ട് കൊണ്ടുപോകുന്ന AMT ക്രെഡിറ്റ്',
    'As you entered':
        'നിങ്ങൾ നൽകിയതുപോലെ',
    'Add: deductions under sections 138 to 152':
        'കൂട്ടുക: സെക്ഷൻ 138 മുതൽ 152 വരെയുള്ള കിഴിവുകൾ',
    'Section 206(2)(b)(i)(I)':
        'സെക്ഷൻ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'കൂട്ടുക: സെക്ഷൻ 46 കിഴിവ്, തേയ്മാനം കുറച്ച്',
    'Section 206(2)(b)(i)':
        'സെക്ഷൻ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'സാധാരണ നികുതി, സർചാർജും സെസ്സും ചേർത്ത്',
    'On total income':
        'മൊത്ത വരുമാനത്തിൽ',
    'AMT, with surcharge and cess':
        'AMT, സർചാർജും സെസ്സും ചേർത്ത്',
    'Less: AMT credit set off':
        'കുറയ്ക്കുക: തട്ടിക്കിഴിച്ച AMT ക്രെഡിറ്റ്',
    'Up to regular tax less AMT, section 206(2)(g)':
        'സാധാരണ നികുതിയിൽ നിന്ന് AMT കുറച്ചത് വരെ, സെക്ഷൻ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, സെക്ഷൻ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'അവസാന തീയതിക്ക് മുമ്പ് Form No. 67 (റൂൾ 138)-ൽ അക്കൗണ്ടന്റിന്റെ റിപ്പോർട്ട് വേണം (സെക്ഷൻ 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ഈ വർഷം ഒരു ക്രെഡിറ്റും തട്ടിക്കിഴിക്കാനാവില്ല: സാധാരണ നികുതി AMT-യേക്കാൾ കൂടുതലല്ല.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'സാധാരണ നികുതി പഴയ സമ്പ്രദായത്തിൽ, സ്ലാബ് നിരക്കിൽ കണക്കാക്കി.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT ക്രെഡിറ്റിന് പലിശ ലഭിക്കില്ല (സെക്ഷൻ 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'നിങ്ങൾ ബദൽ മിനിമം നികുതി അടയ്ക്കും: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'നിങ്ങൾ സാധാരണ നികുതി അടയ്ക്കും: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ഇത് നിങ്ങളുടെ $2 സാധാരണ നികുതിയേക്കാൾ $1 കൂടുതലാണ്. ഈ $3 പിന്നീടുള്ള വർഷങ്ങൾക്കുള്ള ക്രെഡിറ്റാണ്, സാധാരണ നികുതി AMT-യേക്കാൾ കൂടുമ്പോൾ, പരമാവധി $4 നികുതി വർഷം.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT ബാധകമല്ല: നിങ്ങളുടെ ക്രമീകരിച്ച മൊത്ത വരുമാനം $1-ൽ കൂടുതലല്ല (സെക്ഷൻ 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 സാധാരണ നികുതി $2 AMT-യേക്കാൾ കുറവല്ല, അതിനാൽ AMT അടയ്ക്കേണ്ടതില്ല.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 നിരക്കിൽ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ക്രമീകരിച്ച മൊത്ത വരുമാനത്തിന്റെ $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
