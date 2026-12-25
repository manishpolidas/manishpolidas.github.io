"""Malayalam page ml/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ബിസിനസ് പരിധി മീറ്റർ',
    title=f'ബിസിനസ് പരിധി മീറ്റർ: ഓഡിറ്റ്, കണക്കുപുസ്തകങ്ങൾ, GST, അനുമാനിത നികുതി, മലയാളത്തിൽ, {Y}' + f" | {C.SITE_NAME}",
    desc='ഇതുവരെയുള്ളതും പ്രതീക്ഷിക്കുന്നതുമായ വരവ് നൽകുക: അനുമാനിത നികുതി പദ്ധതി, ടാക്സ് ഓഡിറ്റ്, കണക്കുപുസ്തകങ്ങൾ, GST രജിസ്ട്രേഷൻ പരിധികൾക്ക് മുൻപ് എത്ര ഇടം ബാക്കി.',
    blurb='ഈ വർഷം നിങ്ങളുടെ ബിസിനസ് ഏതെല്ലാം പരിധികൾ കടന്നു, എത്ര ഇടം ബാക്കിയുണ്ട്.',
    h1='ബിസിനസ് പരിധി മീറ്റർ',
    lede='ഈ വർഷം ഇതുവരെയുള്ള വരവും വർഷത്തിന്റെ ബാക്കിയിൽ പ്രതീക്ഷിക്കുന്ന വരവും നൽകുക. അനുമാനിത നികുതി പദ്ധതി, ടാക്സ് ഓഡിറ്റ്, കണക്കുപുസ്തകങ്ങൾ, GST രജിസ്ട്രേഷൻ പരിധികൾക്ക് മുൻപ് എത്ര ഇടം ബാക്കിയുണ്ടെന്നും ഏതെല്ലാം പരിധികൾ ഇതിനകം കടന്നെന്നും കാണുക.',
    small=f'താമസക്കാരനായ വ്യക്തിക്കോ HUF-നോ, നികുതി വർഷം {Y}, പുതിയ രീതിയുടെ അടിസ്ഥാന ഇളവോടെ. കണക്കുകൾ ബിസിനസിന്റേതോ പ്രൊഫഷന്റേതോ മാത്രം.' + " " + SHORT,
    secs=[('പരിധികൾ', [
        'അനുമാനിത നികുതി പദ്ധതി (സെക്ഷൻ 58): വിറ്റുവരവ് ₹2 കോടി വരെ, അല്ലെങ്കിൽ പണം വരവിന്റെ 5% അല്ലെങ്കിൽ കുറവാണെങ്കിൽ ₹3 കോടി; സെക്ഷൻ 62(4) പട്ടികയിലെ പ്രൊഫഷന് ₹50 ലക്ഷം അല്ലെങ്കിൽ ₹75 ലക്ഷം.',
        'ടാക്സ് ഓഡിറ്റ് (സെക്ഷൻ 63): വിറ്റുവരവ് ₹1 കോടിക്ക് മുകളിൽ, അല്ലെങ്കിൽ പണമായുള്ള വരവും പേയ്\u200cമെന്റും ഓരോന്നും 5% അല്ലെങ്കിൽ കുറവാണെങ്കിൽ ₹10 കോടി; പ്രൊഫഷനിൽ ₹50 ലക്ഷത്തിന് മുകളിൽ. പദ്ധതിയുടെ പരിധിക്കുള്ളിൽ അനുമാനിത ലാഭം പ്രഖ്യാപിച്ചാൽ ഓഡിറ്റ് ഇല്ല.',
        'കണക്കുപുസ്തകങ്ങൾ (സെക്ഷൻ 62): മുൻപത്തെ മൂന്ന് വർഷങ്ങളിൽ ഏതെങ്കിലും ഒന്നിൽ വരുമാനം ₹2,50,000-ഓ വിറ്റുവരവ് ₹25 ലക്ഷമോ കടന്നാൽ; സെക്ഷൻ 62(4) പട്ടികയിലെ പ്രൊഫഷന് എപ്പോഴും.',
        'GST രജിസ്ട്രേഷൻ: സാധനങ്ങൾക്ക് ₹40 ലക്ഷം, സേവനങ്ങൾക്ക് ₹20 ലക്ഷം കടന്ന വിറ്റുവരവ്, ചില സംസ്ഥാനങ്ങളിൽ കുറവ്. കടന്ന് 30 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ ചെയ്യുക.',
    ]), ('മീറ്റർ എങ്ങനെ പ്രവർത്തിക്കുന്നു', [
        'വർഷത്തെ നിങ്ങളുടെ കണക്ക് = ഇതുവരെ ലഭിച്ചതും 31 മാർച്ച് 2027 വരെ പ്രതീക്ഷിക്കുന്നതും; ബാക്കിയുള്ള ഇടം ഓരോ പരിധി വരെയുമുള്ള അകലം.',
        'അടിസ്ഥാന ഇളവിന് മുകളിൽ വരുമാനത്തോടെ അനുമാനിത ലാഭത്തേക്കാൾ കുറച്ച് പ്രഖ്യാപിച്ചാൽ ഈ വർഷം തന്നെ കണക്കുപുസ്തകങ്ങളും ഓഡിറ്റും വേണം (സെക്ഷൻ 58(3), 62(2)(c)).',
        'ഇത് വിവരമാണ്, ഉപദേശമല്ല. നിയമങ്ങൾ ടാക്സ് ഓഡിറ്റ്, കണക്കുപുസ്തകങ്ങൾ, GST രജിസ്ട്രേഷൻ ചെക്കറുകളിലുള്ളവ തന്നെ.',
    ])])

W = {}

E = {
    'Your business':
        'നിങ്ങളുടെ ബിസിനസ്',
    'Your work':
        'നിങ്ങളുടെ ജോലി',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'സെക്ഷൻ 62(4) പട്ടിക: നിയമം, വൈദ്യം, എൻജിനീയറിങ്, ആർക്കിടെക്ചർ, അക്കൗണ്ടൻസി, സാങ്കേതിക ഉപദേശം, ഇന്റീരിയർ ഡെക്കറേഷൻ, ഇൻഫർമേഷൻ ടെക്നോളജി (IT), കമ്പനി സെക്രട്ടറി',
    'A business selling goods':
        'സാധനങ്ങൾ വിൽക്കുന്ന ബിസിനസ്',
    'A business selling services':
        'സേവനങ്ങൾ നൽകുന്ന ബിസിനസ്',
    'A business selling goods and services':
        'സാധനങ്ങളും സേവനങ്ങളും ഉള്ള ബിസിനസ്',
    'A profession on the section 62(4) list':
        'സെക്ഷൻ 62(4) പട്ടികയിലെ പ്രൊഫഷൻ',
    'Another profession or freelancing':
        'മറ്റ് പ്രൊഫഷൻ അല്ലെങ്കിൽ ഫ്രീലാൻസിങ്',
    'Pick your state':
        'നിങ്ങളുടെ സംസ്ഥാനം തിരഞ്ഞെടുക്കുക',
    'Your state or union territory':
        'നിങ്ങളുടെ സംസ്ഥാനം അല്ലെങ്കിൽ കേന്ദ്രഭരണ പ്രദേശം',
    'For the GST limit, which is lower in some states':
        'GST പരിധിക്കായി; ചില സംസ്ഥാനങ്ങളിൽ ഇത് കുറവാണ്',
    'Receipts for 2026-27':
        '2026-27-ലെ വരവ്',
    'Receipts so far':
        'ഇതുവരെയുള്ള വരവ്',
    'Sales or fees since 1 April 2026':
        '1 ഏപ്രിൽ 2026 മുതലുള്ള വിൽപ്പന അല്ലെങ്കിൽ ഫീസ്',
    'Expected for the rest of the year':
        'വർഷത്തിന്റെ ബാക്കിയിൽ പ്രതീക്ഷിക്കുന്നത്',
    'Up to 31 March 2027':
        '31 മാർച്ച് 2027 വരെ',
    'Share received in cash (%)':
        'പണമായി ലഭിച്ച ഭാഗം (%)',
    'Cash, and cheques or drafts that are not account payee':
        'പണം, അക്കൗണ്ട് പേയീ അല്ലാത്ത ചെക്കുകളോ ഡ്രാഫ്റ്റുകളോ',
    'More than 5% of my payments are in cash':
        'എന്റെ പേയ്\u200cമെന്റുകളിൽ 5%-ൽ കൂടുതൽ പണമായാണ്',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'അപ്പോൾ ഓഡിറ്റ് പരിധി ₹10 കോടിയല്ല, ₹1 കോടി',
    'Profit and other income':
        'ലാഭവും മറ്റ് വരുമാനവും',
    'Profit you will declare for the year':
        'വർഷത്തേക്ക് നിങ്ങൾ പ്രഖ്യാപിക്കുന്ന ലാഭം',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ശൂന്യം: അനുമാനിത ലാഭം (6% അല്ലെങ്കിൽ 8%, അല്ലെങ്കിൽ 50%)',
    'Other income':
        'മറ്റ് വരുമാനം',
    'Salary after the standard deduction, interest, rent and the rest':
        'സ്റ്റാൻഡേർഡ് ഡിഡക്ഷന് ശേഷമുള്ള ശമ്പളം, പലിശ, വാടക തുടങ്ങിയവ',
    'I used the presumptive scheme in any of the last five years':
        'കഴിഞ്ഞ അഞ്ച് വർഷങ്ങളിൽ ഏതെങ്കിലും വർഷം ഞാൻ അനുമാനിത നികുതി പദ്ധതി ഉപയോഗിച്ചു',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'ഇപ്പോൾ കുറച്ച് പ്രഖ്യാപിച്ചാൽ കണക്കുപുസ്തകങ്ങളും ഓഡിറ്റും വേണം (സെക്ഷൻ 58(7), (8))',
    'Do you need a tax audit?':
        'നിങ്ങൾക്ക് ടാക്സ് ഓഡിറ്റ് ആവശ്യമുണ്ടോ?',
    'Do you need books of account?':
        'നിങ്ങൾ കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കണോ?',
    'Do you need GST registration?':
        'നിങ്ങൾക്ക് GST രജിസ്ട്രേഷൻ ആവശ്യമുണ്ടോ?',
    'Presumptive tax':
        'അനുമാനിത നികുതി',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'നിങ്ങൾ താമസക്കാരനായ വ്യക്തിയോ HUF-ഓ ആണെന്നും, കണക്കുകൾ ബിസിനസിന്റേതോ പ്രൊഫഷന്റേതോ മാത്രമാണെന്നും, അടിസ്ഥാന ഇളവ് പുതിയ രീതിയുടേതാണെന്നും കണക്കാക്കുന്നു.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ഈ വർഷം ഇതുവരെയുള്ള വരവും വർഷത്തിന്റെ ബാക്കിയിൽ പ്രതീക്ഷിക്കുന്ന വരവും നൽകുക.',
    'Within':
        'പരിധിക്കുള്ളിൽ',
    'Close: within 10%':
        'അടുത്ത്: 10%-നുള്ളിൽ',
    'Crossed already: out of the scheme':
        'ഇതിനകം കടന്നു: പദ്ധതിക്ക് പുറത്ത്',
    'Expected to cross: out of the scheme':
        'കടക്കാൻ സാധ്യത: പദ്ധതിക്ക് പുറത്ത്',
    'Audit needed':
        'ഓഡിറ്റ് വേണം',
    'Audit probably needed':
        'ഓഡിറ്റ് മിക്കവാറും വേണം',
    'Over, but excused while you declare the presumptive profit':
        'കടന്നു, പക്ഷേ അനുമാനിത ലാഭം പ്രഖ്യാപിക്കുന്നിടത്തോളം ഇളവ്',
    'Always needed for a profession on the section 62(4) list':
        'സെക്ഷൻ 62(4) പട്ടികയിലെ പ്രൊഫഷന് എപ്പോഴും വേണം',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'മിക്കവാറും വേണം: നിയമം അനുമാനിത നികുതി പദ്ധതിക്ക് വ്യക്തമായ ഇളവ് നൽകുന്നില്ല',
    'Crossed: books from 2027-28':
        'കടന്നു: 2027-28 മുതൽ കണക്കുപുസ്തകങ്ങൾ',
    'Crossed: books probably needed from 2027-28':
        'കടന്നു: 2027-28 മുതൽ കണക്കുപുസ്തകങ്ങൾ മിക്കവാറും വേണം',
    'Enter your profit to check':
        'പരിശോധിക്കാൻ നിങ്ങളുടെ ലാഭം നൽകുക',
    'Needed: you declare less than the presumptive profit':
        'വേണം: നിങ്ങൾ അനുമാനിത ലാഭത്തേക്കാൾ കുറച്ച് പ്രഖ്യാപിക്കുന്നു',
    'Crossed already: register within 30 days':
        'ഇതിനകം കടന്നു: 30 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ ചെയ്യുക',
    'Expected to cross: register within 30 days of crossing':
        'കടക്കാൻ സാധ്യത: കടന്ന് 30 ദിവസത്തിനുള്ളിൽ രജിസ്റ്റർ ചെയ്യുക',
    'Not open to this work':
        'ഈ ജോലിക്ക് ലഭ്യമല്ല',
    'Presumptive scheme (section 58)':
        'അനുമാനിത നികുതി പദ്ധതി (സെക്ഷൻ 58)',
    'Tax audit (section 63)':
        'ടാക്സ് ഓഡിറ്റ് (സെക്ഷൻ 63)',
    'Books of account (section 62)':
        'കണക്കുപുസ്തകങ്ങൾ (സെക്ഷൻ 62)',
    'Books: turnover (section 62)':
        'കണക്കുപുസ്തകങ്ങൾ: വിറ്റുവരവ് (സെക്ഷൻ 62)',
    'Books: income (section 62)':
        'കണക്കുപുസ്തകങ്ങൾ: വരുമാനം (സെക്ഷൻ 62)',
    'Books this year (section 62(2)(c))':
        'ഈ വർഷം കണക്കുപുസ്തകങ്ങൾ (സെക്ഷൻ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST രജിസ്ട്രേഷൻ (CGST നിയമം സെക്ഷൻ 22)',
    '<em>No</em> limit crossed':
        '<em>ഒരു</em> പരിധിയും കടന്നിട്ടില്ല',
    'Receipts for the year':
        'വർഷത്തെ വരവ്',
    'Next limit':
        'അടുത്ത പരിധി',
    'Room left before it':
        'അതിന് മുൻപ് ബാക്കിയുള്ള ഇടം',
    'Limit':
        'പരിധി',
    'Limit amount':
        'പരിധി തുക',
    'Room left':
        'ബാക്കിയുള്ള ഇടം',
    'Your figure':
        'നിങ്ങളുടെ കണക്ക്',
    'Status':
        'നില',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>രണ്ട് രീതിയിൽ വായിക്കപ്പെടുന്നു.</b> അടിസ്ഥാന ഇളവിന് മുകളിൽ വരുമാനത്തോടെ അനുമാനിത ലാഭത്തേക്കാൾ കുറച്ച് പ്രഖ്യാപിച്ചാൽ, നേരിട്ട് വായിച്ചാൽ സെക്ഷൻ 58(3) പ്രകാരം കണക്കുപുസ്തകങ്ങളും ഓഡിറ്റും വേണം; കഴിഞ്ഞ അഞ്ച് വർഷങ്ങളിൽ പദ്ധതി ഉപയോഗിച്ചവർക്ക് മാത്രമാണിതെന്ന് ചിലർ വായിക്കുന്നു. ഒരു CA-യോട് ചോദിക്കുക.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>നിങ്ങളുടെ സംസ്ഥാനത്ത് GST പരിധി കുറവാണ്.</b> ഇവിടെ കുറഞ്ഞ തുക എടുത്തിരിക്കുന്നു; നിങ്ങളുടെ സംസ്ഥാന GST ഓഫീസിൽ ഉറപ്പാക്കുക.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>നിങ്ങളുടെ സംസ്ഥാനം തിരഞ്ഞെടുക്കുക.</b> ചില സംസ്ഥാനങ്ങളിൽ GST പരിധി കുറവാണ്; അതുവരെ പൊതു പരിധി എടുത്തിരിക്കുന്നു.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'ബാക്കിയുള്ള ഇടം = പരിധി മൈനസ് ഈ വർഷത്തെ കണക്ക് (ഇതുവരെയുള്ളതും പ്രതീക്ഷിക്കുന്നതുമായ വരവ്); മൈനസ് കണക്ക് എന്നാൽ നിങ്ങൾ പരിധി കടന്നു.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'ഈ വർഷം കണക്കുപുസ്തകങ്ങളുടെ ഏതെങ്കിലും പരിധി കടന്നാൽ അടുത്ത മൂന്ന് വർഷം പുസ്തകങ്ങൾ സൂക്ഷിക്കണം (സെക്ഷൻ 62(2)(a)); അനുമാനിത ലാഭത്തേക്കാൾ കുറച്ച് പ്രഖ്യാപിച്ചാൽ ഈ വർഷം തന്നെ (സെക്ഷൻ 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST വിറ്റുവരവിൽ നിങ്ങളുടെ PAN-ന് കീഴിൽ ഇന്ത്യയിലെങ്ങുമുള്ള എല്ലാ സപ്ലൈയും കണക്കാക്കും, ഇളവുള്ളവയും കയറ്റുമതിയും ഉൾപ്പെടെ; ചില സാഹചര്യങ്ങളിൽ ആദ്യ രൂപ മുതൽ രജിസ്ട്രേഷൻ വേണം, ഉദാ. മറ്റൊരു സംസ്ഥാനത്തേക്ക് സാധനങ്ങൾ വിൽക്കുന്നത്.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'അക്കൗണ്ട് പേയീ അല്ലാത്ത ചെക്കോ ഡ്രാഫ്റ്റോ പണമായി കണക്കാക്കും (സെക്ഷൻ 58(9), 63(5)(b)).',
    'So far plus expected':
        'ഇതുവരെയുള്ളതും പ്രതീക്ഷിക്കുന്നതും',
    'Received in cash':
        'പണമായി ലഭിച്ചത്',
    'Presumptive profit':
        'അനുമാനിത ലാഭം',
    '6% of receipts by bank or UPI, 8% of cash':
        'ബാങ്ക് അല്ലെങ്കിൽ UPI വഴി ലഭിച്ച വരവിന്റെ 6%, പണത്തിന്റെ 8%',
    'Profit for the year':
        'വർഷത്തെ ലാഭം',
    'As you entered':
        'നിങ്ങൾ നൽകിയതുപോലെ',
    'Taken as the presumptive profit':
        'അനുമാനിത ലാഭം എടുത്തു',
    'Total income':
        'മൊത്തം വരുമാനം',
    'Profit plus other income':
        'ലാഭവും മറ്റ് വരുമാനവും',
    'Basic exemption':
        'അടിസ്ഥാന ഇളവ്',
    'New regime':
        'പുതിയ രീതി',
    'Result':
        'ഫലം',
    'No limit crossed':
        'ഒരു പരിധിയും കടന്നിട്ടില്ല',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3-ൽ $1$2$4 പരിധികൾ കടന്നു'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27-ലെ വരവ്: $1 (ഇതുവരെ $2, പ്രതീക്ഷിക്കുന്നത് $3), $4 പണമായി.'),
    (r"^" + RATE + r" of receipts$",
     'വരവിന്റെ $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27-ൽ ബിസിനസ് പരിധികൾ: $2-ൽ $1 കടന്നു.'),
]
