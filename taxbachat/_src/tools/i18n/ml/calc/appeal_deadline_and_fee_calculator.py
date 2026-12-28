"""ml page ml/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='അപ്പീൽ അവസാന തീയതിയും ഫീസും',
    title='ആദായനികുതി അപ്പീൽ അവസാന തീയതിയും ഫീസും: കമ്മീഷണർ (അപ്പീൽസ്), ട്രൈബ്യൂണൽ' + " | " + C.SITE_NAME,
    desc='ആദായനികുതി ഉത്തരവിനെതിരായ അപ്പീലിന്റെ അവസാന തീയതി, ഫീസ്, ഫോം (Form 35 / 99 അല്ലെങ്കിൽ Form 36 / 115), മുമ്പേ അടയ്ക്കേണ്ട നികുതി, വകുപ്പുകൾ 358, 362 പ്രകാരം.',
    blurb='ആദായനികുതി ഉത്തരവിനെതിരായ അപ്പീലിന്റെ അവസാന തീയതി, ഫീസ്, ഫോം, മുമ്പേ അടയ്ക്കേണ്ട നികുതി.',
    h1='അപ്പീൽ അവസാന തീയതിയും ഫീസും',
    lede='നികുതി നിർണയമോ പിഴയോ മറ്റൊരു ഉത്തരവോ തെറ്റാണെന്ന് തോന്നുന്നുണ്ടോ? അത് കിട്ടിയ തീയതി നൽകുക. അപ്പീലിന്റെ അവസാന തീയതി, ഫീസ്, ഫോം, ആദ്യ അപ്പീലിന് മുമ്പ് അടയ്ക്കേണ്ട നികുതി, തിരുത്തൽ (rectification) എളുപ്പമാണോ എന്നിവ കാണാം.',
    small='മുപ്പത് ദിവസം ഉത്തരവ് കിട്ടിയതിന്റെ പിറ്റേന്ന് മുതൽ എണ്ണുന്നു, സാധാരണ ചെയ്യുന്നതുപോലെ; അവധി ദിവസം വരുന്ന അവസാന ദിവസം മാറ്റുന്നില്ല. ഇത് സമയപരിധികളുടെ വഴികാട്ടിയാണ്, നിങ്ങളുടെ കേസിലെ വിധിയല്ല. ' + SHORT,
    secs=[
        ('സമയപരിധി, ഫീസ്, ഫോം', [
            'ആദ്യ അപ്പീൽ: കമ്മീഷണർ (അപ്പീൽസ്) അല്ലെങ്കിൽ ജോയിന്റ് കമ്മീഷണർ (അപ്പീൽസ്) മുമ്പാകെ Form 35 / 99 (ചട്ടം 167), ഇ-ഫയലിങ് പോർട്ടലിൽ, ഡിമാൻഡ് നോട്ടീസോ ഉത്തരവോ കിട്ടി 30 ദിവസത്തിനകം (ആദായനികുതി നിയമം, 2025 വകുപ്പ് 358(3); പഴയ 249). ഫീസ് (വകുപ്പ് 358(2)): ആകെ വരുമാനം ₹1,00,000 വരെ ₹250, ₹2,00,000 വരെ ₹500, അതിനു മുകളിൽ ₹1,000; ആകെ വരുമാനത്തെക്കുറിച്ചല്ലെങ്കിൽ ₹250.',
            'അപ്പലേറ്റ് ട്രൈബ്യൂണൽ: Form 36 / 115 (ചട്ടം 193), ഉത്തരവ് കിട്ടിയ മാസത്തിന്റെ അവസാനം മുതൽ രണ്ട് മാസത്തിനകം (വകുപ്പ് 362(3); പഴയ 253). ഫീസ് (വകുപ്പ് 362(6)): ₹500, ₹1,500, അല്ലെങ്കിൽ നിർണയിച്ച വരുമാനത്തിന്റെ 1%, പരമാവധി ₹10,000; മറ്റുള്ളവയിൽ ₹500. വൈകിയ അപ്പീൽ മതിയായ കാരണത്തോടെ മാത്രം (വകുപ്പ് 358(5), 362(5)).',
        ]),
        ('ആദ്യം നികുതി അടയ്ക്കുക, ഇളവ് അപേക്ഷ', [
            'സ്വന്തം റിട്ടേണിലെ വരുമാനത്തിനുള്ള നികുതി അടച്ചാലേ ആദ്യ അപ്പീൽ സ്വീകരിക്കൂ (വകുപ്പ് 358(6)(a)); റിട്ടേൺ ഇല്ലെങ്കിൽ ബാക്കിയുള്ള മുൻകൂർ നികുതിക്ക് തുല്യമായ തുക, ഇതിന് കമ്മീഷണർ (അപ്പീൽസ്) ഇളവ് നൽകാം (വകുപ്പ് 358(7)).',
            'വകുപ്പ് 440 പ്രകാരം അപ്പീലിന് പകരം പിഴ ഇളവ് ചോദിക്കാം (ധനകാര്യ നിയമം, 2026 വകുപ്പ് 440 മാറ്റി). നിരസിച്ചാൽ അപേക്ഷ മുതൽ നിരസിക്കൽ വരെയുള്ള ദിവസങ്ങൾ മുപ്പത് ദിവസത്തിൽ എണ്ണില്ല (വകുപ്പ് 358(4)); അനുവദിച്ചാൽ അപ്പീൽ പറ്റില്ല. ഈ തീരുമാനം ചാർട്ടേഡ് അക്കൗണ്ടന്റിനൊപ്പം എടുക്കുക.',
        ]),
        ('തിരുത്തലോ അപ്പീലോ?', [
            'തിരുത്തൽ (rectification) (വകുപ്പ് 287, പഴയ 154) രേഖയിലെ വ്യക്തമായ പിഴവ് ശരിയാക്കുന്നു, ഉദാ. വിട്ടുപോയ TDS ക്രെഡിറ്റ്. ഫീസില്ല; ഉത്തരവിന്റെ സാമ്പത്തിക വർഷാവസാനം മുതൽ നാല് വർഷം വരെ ചോദിക്കാം (വകുപ്പ് 287(8)).',
            'അപ്പീൽ അഭിപ്രായ വ്യത്യാസത്തിനാണ്. ഞങ്ങളുടെ വായനയിൽ തിരുത്തൽ ചോദിച്ചാൽ അപ്പീൽ സമയം നിൽക്കില്ല, അതിനാൽ ആവശ്യമെങ്കിൽ സമയത്ത് അപ്പീലും നൽകുക.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ഉത്തരവ്',
    'Where does the appeal go?':
        'അപ്പീൽ എവിടേക്കാണ്?',
    'Commissioner (Appeals)':
        'കമ്മീഷണർ (അപ്പീൽസ്)',
    'Appellate Tribunal':
        'അപ്പലേറ്റ് ട്രൈബ്യൂണൽ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'അസസ്സിങ് ഓഫീസറുടെ ഉത്തരവിനെതിരായ ആദ്യ അപ്പീൽ കമ്മീഷണർ (അപ്പീൽസ്) അല്ലെങ്കിൽ ജോയിന്റ് കമ്മീഷണർ (അപ്പീൽസ്) മുമ്പാകെയാണ്. അവരുടെ ഉത്തരവിനെതിരായ അപ്പീൽ അപ്പലേറ്റ് ട്രൈബ്യൂണലിലേക്ക്.',
    'What is the order?':
        'ഉത്തരവ് ഏതു തരം?',
    'Assessment or reassessment':
        'നികുതി നിർണയം അല്ലെങ്കിൽ പുനർനിർണയം',
    'Penalty order':
        'പിഴ ഉത്തരവ്',
    'Intimation that changed your return':
        'നിങ്ങളുടെ റിട്ടേൺ മാറ്റിയ അറിയിപ്പ്',
    'Rectification order':
        'തിരുത്തൽ (rectification) ഉത്തരവ്',
    'TDS or TCS order':
        'TDS അല്ലെങ്കിൽ TCS ഉത്തരവ്',
    'Other order':
        'മറ്റ് ഉത്തരവ്',
    'Used for an appeal to the Commissioner (Appeals)':
        'കമ്മീഷണർ (അപ്പീൽസ്) മുമ്പാകെയുള്ള അപ്പീലിന് ഉപയോഗിക്കുന്നു',
    'Date you received it':
        'നിങ്ങൾക്ക് കിട്ടിയ തീയതി',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'നിർണയത്തിനോ പിഴയ്ക്കോ, ഡിമാൻഡ് നോട്ടീസ് (notice of demand) കിട്ടിയ തീയതി; മറ്റ് ഉത്തരവിന്, ഉത്തരവ് കിട്ടിയ തീയതി',
    'Check as on':
        'ഈ തീയതിയിൽ നോക്കുക',
    'Blank is today':
        'ഒഴിച്ചിട്ടാൽ ഇന്ന്',
    'Fee':
        'ഫീസ്',
    'Total income in the order':
        'ഉത്തരവിലെ ആകെ വരുമാനം',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'അസസ്സിങ് ഓഫീസർ കണക്കാക്കിയതുപോലെ. അപ്പീൽ ആകെ വരുമാനത്തെക്കുറിച്ചല്ലെങ്കിൽ ഒഴിച്ചിടുക',
    'Tax to pay before a first appeal':
        'ആദ്യ അപ്പീലിന് മുമ്പ് അടയ്ക്കേണ്ട നികുതി',
    'Did you file a return for that year?':
        'ആ വർഷത്തെ റിട്ടേൺ ഫയൽ ചെയ്തിരുന്നോ?',
    'Tax due on the income in your return':
        'നിങ്ങളുടെ റിട്ടേണിലെ വരുമാനത്തിനുള്ള നികുതി',
    'Tax on the income you returned, before TDS and other payments':
        'നിങ്ങൾ കാണിച്ച വരുമാനത്തിനുള്ള നികുതി, TDS-നും മറ്റ് അടവുകൾക്കും മുമ്പ്',
    'Tax already paid for that year':
        'ആ വർഷത്തേക്ക് ഇതിനകം അടച്ച നികുതി',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, മുൻകൂർ നികുതി, സ്വയം നിർണയ നികുതി',
    'Waiver application (section 440)':
        'ഇളവ് അപേക്ഷ (വകുപ്പ് 440)',
    'Date you applied for the waiver':
        'ഇളവിന് അപേക്ഷിച്ച തീയതി',
    'Date the rejection reached you':
        'നിരസിക്കൽ കിട്ടിയ തീയതി',
    'Blank if there is no decision yet':
        'ഇതുവരെ തീരുമാനമില്ലെങ്കിൽ ഒഴിച്ചിടുക',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'അസസ്സിങ് ഓഫീസറോട് പിഴ ഇളവ് ചോദിച്ചിട്ടുണ്ടെങ്കിൽ മാത്രം',
    'Your appeal':
        'നിങ്ങളുടെ അപ്പീൽ',
    'Enter the date you received the order.':
        'ഉത്തരവ് കിട്ടിയ തീയതി നൽകുക.',
    'Check the dates.':
        'തീയതികൾ പരിശോധിക്കുക.',
    'Enter the date you applied for the waiver as well.':
        'ഇളവ് അപേക്ഷയുടെ തീയതിയും നൽകുക.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'തീയതികൾ പരിശോധിക്കുക: ഇളവ് അപേക്ഷ ഉത്തരവിന് ശേഷവും, നിരസിക്കൽ അപേക്ഷയ്ക്ക് ശേഷവുമാണ്.',
    'Amounts can’t be below zero.':
        'തുകകൾ പൂജ്യത്തിൽ താഴെയാകരുത്.',
    'Appeal not about total income':
        'അപ്പീൽ ആകെ വരുമാനത്തെക്കുറിച്ചല്ല',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'നിങ്ങളുടെ ഇളവ് അപേക്ഷ മുപ്പത് ദിവസം കഴിഞ്ഞാണ് നൽകിയത്, അതിനാൽ ഒരു സമയവും ഒഴിവാക്കുന്നില്ല.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'വകുപ്പ് 440 ഇളവ് അപേക്ഷ നിർണയ ഉത്തരവിനോ പിഴ ഉത്തരവിനോ മാത്രമേ സമയം നിർത്തൂ, അതിനാൽ അതിന്റെ തീയതികൾ ഇവിടെ എടുത്തിട്ടില്ല.',
    'Time paused while your waiver application is pending':
        'ഇളവ് അപേക്ഷ തീർപ്പാകുംവരെ സമയം നിർത്തിയിരിക്കുന്നു',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'അപേക്ഷ നിരസിച്ചാൽ, നിരസിക്കൽ കിട്ടിയതിന്റെ പിറ്റേന്ന് മുതൽ ബാക്കി ദിവസങ്ങൾ വീണ്ടും എണ്ണും (വകുപ്പ് 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ഇ-ഫയലിങ് പോർട്ടലിൽ കമ്മീഷണർ (അപ്പീൽസ്) മുമ്പാകെ Form 35 / 99 ഫയൽ ചെയ്യുക.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'അപ്പലേറ്റ് ട്രൈബ്യൂണലിൽ Form 36 / 115 ഫയൽ ചെയ്യുക.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'താമസം ക്ഷമിക്കാനുള്ള അപേക്ഷയോടെ ഇപ്പോഴും അപ്പീൽ നൽകാം. മതിയായ കാരണമുണ്ടെങ്കിൽ മാത്രമേ സ്വീകരിക്കൂ (വകുപ്പ് 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'താമസം ക്ഷമിക്കാനുള്ള അപേക്ഷയോടെ ഇപ്പോഴും അപ്പീൽ നൽകാം. മതിയായ കാരണമുണ്ടെങ്കിൽ മാത്രമേ സ്വീകരിക്കൂ (വകുപ്പ് 362(5)).',
    'Appeal to':
        'അപ്പീൽ ആർക്ക്',
    'Form':
        'ഫോം',
    'Time limit':
        'സമയപരിധി',
    '30 days, section 358(3)':
        '30 ദിവസം, വകുപ്പ് 358(3)',
    'Two months, section 362(3)':
        'രണ്ട് മാസം, വകുപ്പ് 362(3)',
    'Days left once the rejection reaches you':
        'നിരസിക്കൽ കിട്ടിയ ശേഷം ബാക്കി ദിവസം',
    'Last date':
        'അവസാന തീയതി',
    'Days left':
        'ബാക്കി ദിവസം',
    'Days late':
        'വൈകിയ ദിവസം',
    'Waiver application days left out (section 358(4))':
        'ഇളവ് അപേക്ഷ കാരണം ഒഴിവാക്കിയ ദിവസം (വകുപ്പ് 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ഇളവ് അപേക്ഷയുടെ അവസാന തീയതി (വകുപ്പ് 440(2))',
    'Appeal fee':
        'അപ്പീൽ ഫീസ്',
    'Pay before filing (section 358(6))':
        'അപ്പീലിന് മുമ്പ് അടയ്ക്കുക (വകുപ്പ് 358(6))',
    'Advance tax due':
        'ബാക്കിയുള്ള മുൻകൂർ നികുതി',
    'Rectification open until (section 287(8))':
        'തിരുത്തൽ ഈ തീയതി വരെ (വകുപ്പ് 287(8))',
    'Form 35 / 99':
        'ഫോം 35 / 99',
    'Form 36 / 115':
        'ഫോം 36 / 115',
    'As you entered':
        'നിങ്ങൾ നൽകിയതുപോലെ',
    'Less tax already paid':
        'കുറവ്: ഇതിനകം അടച്ച നികുതി',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, മുൻകൂർ, സ്വയം നിർണയ നികുതി',
    'Pay before filing':
        'അപ്പീലിന് മുമ്പ് അടയ്ക്കുക',
    'Not less than zero':
        'പൂജ്യത്തിൽ താഴെയല്ല',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'നിങ്ങൾ റിട്ടേൺ ഫയൽ ചെയ്തിട്ടില്ല, അതിനാൽ അപ്പീലിന് മുമ്പ് ആ വർഷത്തെ ബാക്കിയുള്ള മുൻകൂർ നികുതിക്ക് തുല്യമായ തുക അടയ്ക്കുക, അല്ലെങ്കിൽ കമ്മീഷണർ (അപ്പീൽസ്) മുമ്പാകെ ഇളവ് ചോദിക്കുക (വകുപ്പ് 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'തിരുത്തൽ രേഖയിൽ വ്യക്തമായി കാണുന്ന പിഴവിനാണ്; നാല് വർഷം ഉത്തരവ് പാസാക്കിയ സാമ്പത്തിക വർഷത്തിന്റെ അവസാനം മുതൽ എണ്ണുന്നു: മുകളിലെ തീയതി അത് ഉത്തരവ് കിട്ടിയ വർഷമായി എടുക്കുന്നു.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'മുപ്പത് ദിവസമോ രണ്ട് മാസമോ ഉത്തരവ് കിട്ടിയതിന്റെ പിറ്റേന്ന് മുതൽ എണ്ണിയതാണ്. അവസാന ദിവസം ഞായറോ അവധിയോ ആണെങ്കിൽ, അതിന് മുമ്പേ ഫയൽ ചെയ്യുക.',
    'Before you file':
        'ഫയൽ ചെയ്യുന്നതിന് മുമ്പ്',
    'Keep the order, the notice of demand and the date each reached you.':
        'ഉത്തരവ്, ഡിമാൻഡ് നോട്ടീസ്, ഓരോന്നും കിട്ടിയ തീയതി എന്നിവ സൂക്ഷിക്കുക.',
    'Pay the tax on your own return first, and keep the challan.':
        'ആദ്യം സ്വന്തം റിട്ടേണിന്റെ നികുതി അടച്ച്, ചലാൻ സൂക്ഷിക്കുക.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'കമ്മീഷണർ (അപ്പീൽസ്) ഉത്തരവും നിങ്ങളുടെ Form 35 / 99 അപ്പീലും സൂക്ഷിക്കുക.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'അപ്പീൽ കാരണങ്ങൾ (grounds of appeal) എഴുതുക: നിങ്ങൾ വിയോജിക്കുന്ന ഓരോ കാര്യവും വെവ്വേറെ വരിയിൽ.',
    'Value':
        'മൂല്യം',
    'Notice explainer':
        'നോട്ടീസ് വിശദീകരണം',
    'Revised return checker':
        'പുതുക്കിയ റിട്ടേൺ പരിശോധന',
    'Intimation checker':
        'അറിയിപ്പ് (intimation) പരിശോധന',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'അപ്പീലിനുള്ള അവസാന തീയതി: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'അപ്പീൽ സമയം $1$2$3-ന് അവസാനിച്ചു'),
    ('^(\\d+) days?$',
     '$1 ദിവസം'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ആകെ വരുമാനം $1 വരെ'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ആകെ വരുമാനം $1-ന് മുകളിൽ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ആകെ വരുമാനത്തിന്റെ $1, പരമാവധി $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ആകെ വരുമാനത്തിന്റെ $1, അടുത്ത മുഴുവൻ രൂപയിലേക്ക്'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ട്രൈബ്യൂണലിനോട് ഡിമാൻഡ് സ്റ്റേ (stay of demand) ചോദിക്കാൻ $1 കൂടി (വകുപ്പ് 362(8)). വകുപ്പ് 358(6) പ്രകാരം അപ്പീലിന് മുമ്പ് സ്വന്തം റിട്ടേണിന്റെ നികുതി അടയ്ക്കണം: അത് ആദ്യ അപ്പീലിൽ തന്നെ കഴിഞ്ഞു.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ഫീസ് അടച്ച്, ഇ-ഫയലിങ് പോർട്ടലിൽ Form 35 / 99 ഫയൽ ചെയ്യുക.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ഫീസ് അടച്ച്, ട്രൈബ്യൂണലിൽ Form 36 / 115 ഫയൽ ചെയ്യുക.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'നോട്ടീസ് സമയത്ത് വന്നോ?'})
# ---- END round-64 tax-time-limits-checker
