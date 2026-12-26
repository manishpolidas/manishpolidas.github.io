"""ml page ml/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='പിഴവുള്ള റിട്ടേൺ (defective return) പരിശോധന',
    title='പിഴവുള്ള റിട്ടേൺ പരിശോധന: വകുപ്പ് 263(7), ചട്ടം 166, എങ്ങനെ തിരുത്താം' + " | " + C.SITE_NAME,
    desc='ചട്ടം 166-ലെ നാല് പിഴവുകളിൽ ഏതാണ് നിങ്ങളുടെ റിട്ടേണിന് ബാധകം, എങ്ങനെ തിരുത്താം, നോട്ടീസിന് മറുപടി നൽകാനുള്ള 15 ദിവസം, അസാധുവായ റിട്ടേണിന്റെ അർഥം.',
    blurb='പിഴവുള്ള റിട്ടേൺ നോട്ടീസ് കിട്ടിയോ? നാല് വ്യവസ്ഥകളിൽ ഏതാണ് ബാധകം, എങ്ങനെ തിരുത്താം, ഏത് തീയതിക്കകം എന്ന് കാണുക.',
    h1='പിഴവുള്ള റിട്ടേൺ (defective return) പരിശോധന',
    lede='നിങ്ങളുടെ ആദായനികുതി റിട്ടേണിൽ പിഴവുണ്ടെന്ന് നോട്ടീസ് വന്നോ, അല്ലെങ്കിൽ അത് ഒഴിവാക്കണോ? കുറച്ച് ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുക. ചട്ടം 166-ലെ ഏത് വ്യവസ്ഥ ബാധകമാണ്, എങ്ങനെ തിരുത്താം, നോട്ടീസിന് മറുപടി നൽകാനുള്ള അവസാന തീയതി, തിരുത്തിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും എന്നിവ കാണാം.',
    small='പതിനഞ്ച് ദിവസം നോട്ടീസ് തീയതിയുടെ പിറ്റേന്ന് മുതൽ എണ്ണുന്നു; അവധി ദിവസം വരുന്ന അവസാന ദിവസം നീട്ടുന്നില്ല. നിങ്ങളുടെ തീയതി നോട്ടീസ് തന്നെ നിശ്ചയിക്കുന്നു. ഇതൊരു വഴികാട്ടിയാണ്, നിങ്ങളുടെ റിട്ടേണിനെക്കുറിച്ചുള്ള വിധിയല്ല. ' + SHORT,
    secs=[
        ('ചട്ടം 166-ലെ നാല് വ്യവസ്ഥകൾ', [
            'ആദായനികുതി ചട്ടങ്ങൾ, 2026-ലെ ചട്ടം 166(1) പ്രകാരം റിട്ടേണിൽ പിഴവുള്ളത്: (a) നിങ്ങൾക്ക് ബാധകമായ ഏതെങ്കിലും ഭാഗം, ഷെഡ്യൂൾ അല്ലെങ്കിൽ കോളം പൂരിപ്പിക്കാതിരിക്കുമ്പോൾ, ഓരോ തലക്കെട്ടിലെ വരുമാനം, ആകെ മൊത്ത വരുമാനം, ആകെ വരുമാനം ഉൾപ്പെടെ; (b) കണക്കുകൾക്ക് ടാക്സ് ഓഡിറ്റ് വേണ്ടിയിരിക്കെ (വകുപ്പ് 63, പഴയ 44AB) ഓഡിറ്റ് റിപ്പോർട്ട് റിട്ടേണിന് മുമ്പ് ഫയൽ ചെയ്യാതിരിക്കുമ്പോൾ; (c) അപ്ഡേറ്റഡ് റിട്ടേണിൽ (വകുപ്പ് 263(6)) വകുപ്പ് 267 പ്രകാരം അടച്ച നികുതിയുടെ വിവരങ്ങൾ ഇല്ലാതിരിക്കുമ്പോൾ; (d) മുന്നോട്ട് കൊണ്ടുവന്ന MAT അല്ലെങ്കിൽ AMT ക്രെഡിറ്റ് നിങ്ങളുടെ ഏറ്റവും പുതിയ റിട്ടേണിൽ മുന്നോട്ട് കൊണ്ടുപോയ, അനുവദിച്ച ക്രെഡിറ്റുമായി ഒത്തുപോകാതിരിക്കുമ്പോൾ.',
            'കേന്ദ്ര പ്രത്യക്ഷ നികുതി ബോർഡിന് ചിലർക്ക് ഒരു വ്യവസ്ഥ ഒഴിവാക്കുകയോ മാറ്റുകയോ ചെയ്യാം (ചട്ടം 166(2)). ഈ പേജ് അത്തരം വിജ്ഞാപനങ്ങൾ പരിശോധിക്കുന്നില്ല.',
        ]),
        ('വകുപ്പ് 263(7) എന്ത് പറയുന്നു', [
            'അസസ്സിങ് ഓഫീസർക്ക് പിഴവ് അറിയിച്ച്, തിരുത്താൻ നോട്ടീസ് തീയതി മുതൽ പതിനഞ്ച് ദിവസം നൽകാം, അപേക്ഷിച്ചാൽ കൂടുതൽ സമയവും (വകുപ്പ് 263(7)(a), പഴയ 139(9)). സമയത്ത് തിരുത്തിയില്ലെങ്കിൽ റിട്ടേൺ അസാധുവായി, ഫയൽ ചെയ്യാത്തതുപോലെ കണക്കാക്കും (വകുപ്പ് 263(7)(b)). ഞങ്ങളുടെ വായനയിൽ അപ്പോൾ വൈകിയതോ ഫയൽ ചെയ്യാത്തതോ ആയ റിട്ടേണിനുള്ള പലിശ (വകുപ്പ് 423, പഴയ 234A) വരാം, ആ റിട്ടേണിലെ നഷ്ടം മുന്നോട്ട് കൊണ്ടുപോകാനാവില്ല (വകുപ്പ് 121, പഴയ 80).',
            'വൈകിയെങ്കിലും അസസ്മെന്റിന് മുമ്പ് തിരുത്തിയാൽ, ഓഫീസർക്ക് താമസം ക്ഷമിച്ച് റിട്ടേൺ സാധുവായി കണക്കാക്കാം (വകുപ്പ് 263(7)(c)). പോർട്ടലിന്റെ e-Proceedings FAQ നോട്ടീസ് കിട്ടിയത് മുതൽ 15 ദിവസം എന്ന് പറയുന്നു; നോട്ടീസിലെ തീയതി പാലിച്ച് നേരത്തെ മറുപടി നൽകുക.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'നിങ്ങളുടെ റിട്ടേൺ',
    'Which return is it?':
        'ഇത് ഏത് റിട്ടേണാണ്?',
    'Original, late or revised':
        'യഥാർഥം, വൈകി ഫയൽ ചെയ്തത് അല്ലെങ്കിൽ പുതുക്കിയത്',
    'Updated return':
        'അപ്ഡേറ്റഡ് റിട്ടേൺ',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'അധിക നികുതിയോടെ വകുപ്പ് 263(6) (പഴയ 139(8A)) പ്രകാരം ഫയൽ ചെയ്യുന്നതാണ് അപ്ഡേറ്റഡ് റിട്ടേൺ',
    'Is any part of the return that applies to you left blank?':
        'നിങ്ങൾക്ക് ബാധകമായ റിട്ടേണിലെ ഏതെങ്കിലും ഭാഗം പൂരിപ്പിക്കാതെ വിട്ടോ?',
    'Not sure':
        'ഉറപ്പില്ല',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ഏതെങ്കിലും ഷെഡ്യൂൾ, ഭാഗം, സ്റ്റേറ്റ്മെന്റ് അല്ലെങ്കിൽ കോളം, ഓരോ തലക്കെട്ടിലെ വരുമാനം, ആകെ മൊത്ത വരുമാനം, ആകെ വരുമാനം ഉൾപ്പെടെ',
    'Audit, tax paid and MAT credit':
        'ഓഡിറ്റ്, അടച്ച നികുതി, MAT ക്രെഡിറ്റ്',
    'Do your accounts need a tax audit under section 63?':
        'നിങ്ങളുടെ കണക്കുകൾക്ക് വകുപ്പ് 63 പ്രകാരം ടാക്സ് ഓഡിറ്റ് വേണോ?',
    'Old section 44AB':
        'പഴയ വകുപ്പ് 44AB',
    'Was the audit report filed before the return?':
        'ഓഡിറ്റ് റിപ്പോർട്ട് റിട്ടേണിന് മുമ്പ് ഫയൽ ചെയ്തിരുന്നോ?',
    'Only if your accounts are audited':
        'നിങ്ങളുടെ കണക്കുകൾ ഓഡിറ്റ് ചെയ്യുന്നുണ്ടെങ്കിൽ മാത്രം',
    'Are the details of the tax you paid filled in?':
        'നിങ്ങൾ അടച്ച നികുതിയുടെ വിവരങ്ങൾ റിട്ടേണിൽ പൂരിപ്പിച്ചിട്ടുണ്ടോ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'അപ്ഡേറ്റഡ് റിട്ടേണിന് മാത്രം: വകുപ്പ് 267 (പഴയ 140B) പ്രകാരം അടച്ച നികുതി, പലിശ, ഫീസ്, അധിക നികുതി',
    'Do you claim MAT or AMT credit brought forward?':
        'മുൻ വർഷങ്ങളിലെ MAT അല്ലെങ്കിൽ AMT ക്രെഡിറ്റ് ക്ലെയിം ചെയ്യുന്നുണ്ടോ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'മുൻ വർഷങ്ങളിൽ അടച്ച മിനിമം ആൾട്ടർനേറ്റ് ടാക്സ് (MAT) അല്ലെങ്കിൽ ആൾട്ടർനേറ്റ് മിനിമം ടാക്സ് (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'അത് നിങ്ങളുടെ ഏറ്റവും പുതിയ റിട്ടേണിൽ മുന്നോട്ട് കൊണ്ടുപോയ, അനുവദിച്ച ക്രെഡിറ്റുമായി ഒത്തുപോകുന്നുണ്ടോ?',
    'Only if you claim MAT or AMT credit':
        'MAT അല്ലെങ്കിൽ AMT ക്രെഡിറ്റ് ക്ലെയിം ചെയ്യുന്നെങ്കിൽ മാത്രം',
    'The defect notice':
        'പിഴവ് നോട്ടീസ്',
    'Date of the defect notice':
        'പിഴവ് നോട്ടീസിന്റെ തീയതി',
    'Blank if you have not had one':
        'നോട്ടീസ് കിട്ടിയിട്ടില്ലെങ്കിൽ ഒഴിച്ചിടുക',
    'Check as on':
        'ഈ തീയതിയിൽ നോക്കുക',
    'Blank is today':
        'ഒഴിച്ചിട്ടാൽ ഇന്ന്',
    'Answer the questions to see the result.':
        'ഫലം കാണാൻ ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകുക.',
    'Check the dates.':
        'തീയതികൾ പരിശോധിക്കുക.',
    'Parts left blank (rule 166(1)(a))':
        'പൂരിപ്പിക്കാത്ത ഭാഗങ്ങൾ (ചട്ടം 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'റിട്ടേണിന് ശേഷം ഓഡിറ്റ് റിപ്പോർട്ട് (ചട്ടം 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'അടച്ച നികുതി വിവരങ്ങളില്ലാത്ത അപ്ഡേറ്റഡ് റിട്ടേൺ (ചട്ടം 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT അല്ലെങ്കിൽ AMT ക്രെഡിറ്റ് ഒത്തുപോകുന്നില്ല (ചട്ടം 166(1)(d))',
    'Parts of the return left blank':
        'റിട്ടേണിൽ പൂരിപ്പിക്കാതെ വിട്ട ഭാഗങ്ങൾ',
    'Audit report not filed before the return':
        'ഓഡിറ്റ് റിപ്പോർട്ട് റിട്ടേണിന് മുമ്പ് ഫയൽ ചെയ്തില്ല',
    'Tax paid details missing in the updated return':
        'അപ്ഡേറ്റഡ് റിട്ടേണിൽ അടച്ച നികുതി വിവരങ്ങളില്ല',
    'MAT or AMT credit does not match':
        'MAT അല്ലെങ്കിൽ AMT ക്രെഡിറ്റ് ഒത്തുപോകുന്നില്ല',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ഫോമിൽ നിങ്ങളുടെ വരുമാനത്തിന് കാണിക്കുന്ന ഓരോ ഷെഡ്യൂളും ഭാഗവും കോളവും പൂരിപ്പിക്കുക, ഓരോ തലക്കെട്ടിലെ വരുമാനം, ആകെ മൊത്ത വരുമാനം, ആകെ വരുമാനം ഉൾപ്പെടെ. പിന്നെ തിരുത്തിയ റിട്ടേൺ അപ്\u200cലോഡ് ചെയ്യുക.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'ആദ്യം നിങ്ങളുടെ ചാർട്ടേഡ് അക്കൗണ്ടന്റിനെക്കൊണ്ട് പോർട്ടലിൽ ടാക്സ് ഓഡിറ്റ് റിപ്പോർട്ട് ഫയൽ ചെയ്യിക്കുക. പിന്നെ തിരുത്തിയ റിട്ടേൺ അപ്\u200cലോഡ് ചെയ്യുക, അത് റിപ്പോർട്ടിന് ശേഷം വരുന്ന വിധം.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'അപ്ഡേറ്റഡ് റിട്ടേണിൽ നികുതി, പലിശ, ഫീസ്, അധിക നികുതി എന്നിവയുടെ ഓരോ ചെലാനും ചേർക്കുക. ഇവ അപ്ഡേറ്റഡ് റിട്ടേൺ ഫയൽ ചെയ്യുന്നതിന് മുമ്പേ അടയ്ക്കണം (വകുപ്പ് 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'നിങ്ങളുടെ ഏറ്റവും പുതിയ റിട്ടേണിൽ മുന്നോട്ട് കൊണ്ടുപോയി, വകുപ്പ് വരുത്തിയ ഏത് മാറ്റത്തിനും ശേഷം അനുവദിച്ച ക്രെഡിറ്റ് മാത്രം ക്ലെയിം ചെയ്ത്, തുക തിരുത്തുക.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ഉറപ്പില്ല: ഫോമിൽ നിങ്ങളുടെ വരുമാനത്തിന് കാണിക്കുന്ന ഓരോ ഷെഡ്യൂളും നോക്കി, ആകെ മൊത്ത വരുമാനവും ആകെ വരുമാനവും പൂരിപ്പിച്ചിട്ടുണ്ടോ എന്ന് പരിശോധിക്കുക.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ഉറപ്പില്ല: നിങ്ങൾ ക്ലെയിം ചെയ്യുന്ന ക്രെഡിറ്റ് ഏറ്റവും പുതിയ റിട്ടേണിൽ മുന്നോട്ട് കൊണ്ടുപോയ ക്രെഡിറ്റുമായി ഒത്തുനോക്കുക, വകുപ്പ് വരുത്തിയ ഏത് മാറ്റത്തിനും ശേഷം.',
    'Applies':
        'ബാധകം',
    'Does not apply':
        'ബാധകമല്ല',
    'Not relevant':
        'ബന്ധമില്ല',
    'Last date to fix (15 days, section 263(7)(a))':
        'തിരുത്താനുള്ള അവസാന തീയതി (15 ദിവസം, വകുപ്പ് 263(7)(a))',
    'Days left':
        'ബാക്കി ദിവസം',
    'Days late':
        'വൈകിയ ദിവസം',
    'If not fixed in time':
        'സമയത്ത് തിരുത്തിയില്ലെങ്കിൽ',
    'Invalid return':
        'അസാധു റിട്ടേൺ',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'പുതുക്കിയ റിട്ടേണിനുള്ള സമയം ഇനിയും ഉണ്ടെങ്കിൽ ഇപ്പോൾ തന്നെ അതുവഴി തിരുത്തുക, അല്ലെങ്കിൽ പിഴവ് നോട്ടീസ് കിട്ടി പതിനഞ്ച് ദിവസത്തിനകം (വകുപ്പ് 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ചട്ടം 166(1)-ലെ നാല് വ്യവസ്ഥകൾ കൊണ്ട് മാത്രമാണ് റിട്ടേണിൽ പിഴവുണ്ടാകുന്നത്. താഴെ അടയാളപ്പെടുത്തിയവ പരിശോധിക്കുക.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'എന്നിട്ടും നോട്ടീസ് വന്നാൽ, അതിലെ പിഴവ് വായിച്ച് റിട്ടേണിലെ ആ ഭാഗം പരിശോധിക്കുക: ചട്ടം 166(1)-ൽ ഈ നാല് വ്യവസ്ഥകൾ മാത്രമേ ഉള്ളൂ.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'സമയത്ത് പിഴവ് തിരുത്തിയില്ലെങ്കിൽ റിട്ടേൺ അസാധുവായി, നിങ്ങൾ ഫയൽ ചെയ്യാത്തതുപോലെ കണക്കാക്കും (വകുപ്പ് 263(7)(b)). ഞങ്ങളുടെ വായനയിൽ അപ്പോൾ വൈകിയതോ ഫയൽ ചെയ്യാത്തതോ ആയ റിട്ടേണിനുള്ള പലിശ വരാം (വകുപ്പ് 423), ആ റിട്ടേണിലെ നഷ്ടം മുന്നോട്ട് കൊണ്ടുപോകാനാവില്ല (വകുപ്പ് 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'പതിനഞ്ച് ദിവസത്തിന് ശേഷം എന്നാൽ അസസ്മെന്റിന് മുമ്പ് തിരുത്തിയാൽ, അസസ്സിങ് ഓഫീസർക്ക് താമസം ക്ഷമിക്കാം (വകുപ്പ് 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'പതിനഞ്ച് ദിവസം നോട്ടീസ് തീയതിയുടെ പിറ്റേന്ന് മുതലാണ് എണ്ണിയത്. പോർട്ടലിന്റെ FAQ അത് നോട്ടീസ് കിട്ടിയ ദിവസം മുതൽ എണ്ണുന്നു: നിങ്ങളുടെ നോട്ടീസിലെ തീയതി പാലിക്കുക, ആവശ്യമെങ്കിൽ സമയം തീരും മുമ്പ് കൂടുതൽ സമയം ചോദിക്കുക.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'ബോർഡിന് ചിലർക്ക് ഒരു വ്യവസ്ഥ ഒഴിവാക്കുകയോ മാറ്റുകയോ ചെയ്യാം (ചട്ടം 166(2)). ഈ പേജ് അത്തരം വിജ്ഞാപനങ്ങൾ പരിശോധിക്കുന്നില്ല.',
    'How to answer the notice':
        'നോട്ടീസിന് എങ്ങനെ മറുപടി നൽകാം',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ഇ-ഫയലിങ് പോർട്ടലിൽ: Pending Actions, പിന്നെ e-Proceedings, പിന്നെ View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree തിരഞ്ഞെടുത്ത് തിരുത്തിയ റിട്ടേൺ അപ്\u200cലോഡ് ചെയ്യുക, അല്ലെങ്കിൽ Disagree തിരഞ്ഞെടുത്ത് റിട്ടേണിൽ പിഴവില്ലാത്തത് എന്തുകൊണ്ടെന്ന് എഴുതുക.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID സൂക്ഷിക്കുക, തിരുത്തിയ റിട്ടേൺ ഇ-വെരിഫൈ ചെയ്യുക.',
    'Value':
        'മൂല്യം',
    'Notice explainer':
        'നോട്ടീസ് വിശദീകരണം',
    'Revised return checker':
        'പുതുക്കിയ റിട്ടേൺ പരിശോധന',
    'Tax audit checker':
        'ടാക്സ് ഓഡിറ്റ് പരിശോധന',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'നിങ്ങളുടെ റിട്ടേണിൽ $1പിഴവുള്ളതായി$2 കാണുന്നു'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'നിങ്ങളുടെ റിട്ടേണിൽ $3 കാര്യങ്ങളിൽ $1പിഴവുള്ളതായി$2 കാണുന്നു'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     '$1ഉറപ്പില്ലാത്ത$2 ഭാഗങ്ങൾ പരിശോധിക്കുക'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'നാല് വ്യവസ്ഥകളിൽ ഒന്നും $1ബാധകമല്ല$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1-നകം തിരുത്തുക: ഇ-ഫയലിങ് പോർട്ടലിൽ തിരുത്തിയ റിട്ടേണോടെ നോട്ടീസിന് മറുപടി നൽകുക.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'പതിനഞ്ച് ദിവസം $1-ന് അവസാനിച്ചു. എന്നാലും തിരുത്തുക: അസസ്മെന്റിന് മുമ്പ്, അസസ്സിങ് ഓഫീസർക്ക് റിട്ടേൺ സാധുവായി കണക്കാക്കാം (വകുപ്പ് 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 ദിവസം'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
