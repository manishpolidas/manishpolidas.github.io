"""ml page ml/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='കംപ്ലയൻസ് പിഴ കണ്ടെത്തൽ',
    title='വിട്ടുപോയ ഫയലിംഗിന് ആദായനികുതി ഫീസും പിഴയും: തുകയും പരമാവധി പരിധിയും' + " | " + C.SITE_NAME,
    desc='റിട്ടേൺ, TDS സ്റ്റേറ്റ്മെന്റ്, ടാക്സ് ഓഡിറ്റ്, SFT അല്ലെങ്കിൽ നോട്ടീസ് വിട്ടുപോയോ? ആദായനികുതി നിയമം, 2025 പ്രകാരം ഫീസ് അല്ലെങ്കിൽ പിഴ, പരിധി, വകുപ്പ്.',
    blurb='റിട്ടേൺ, TDS സ്റ്റേറ്റ്മെന്റ്, ടാക്സ് ഓഡിറ്റ് അല്ലെങ്കിൽ നോട്ടീസ് വിട്ടുപോയോ? ഫീസ് അല്ലെങ്കിൽ പിഴ, അത് പരമാവധി എത്ര.',
    h1='കംപ്ലയൻസ് പിഴ കണ്ടെത്തൽ',
    lede='എന്താണ് വിട്ടുപോയതെന്നും എത്ര വൈകിയെന്നും തിരഞ്ഞെടുക്കുക. അത് ഫീസാണോ പിഴയാണോ, തുക, പരമാവധി പരിധി, വകുപ്പ് എന്നിവ കാണാം. പൂർണ്ണ കണക്ക് മറ്റൊരു കാൽക്കുലേറ്റർ ചെയ്യുന്നിടത്ത് അതിന്റെ ലിങ്ക് കിട്ടും.',
    small='ടാക്സ് ഓഡിറ്റ്, വകുപ്പ് 172 റിപ്പോർട്ട് ഫീസുകളിൽ 30 ദിവസം വരെയുള്ള താമസം “ഒരു മാസം വരെ” എന്ന് എടുക്കുന്നു. ഇത് നിയമത്തിലെ തുകകൾ കാണിക്കുന്നു; ചില പിഴകളിൽ ഉദ്യോഗസ്ഥൻ കുറച്ച് ചുമത്താം, അല്ലെങ്കിൽ ന്യായമായ കാരണമുണ്ടെങ്കിൽ ഒന്നും ചുമത്താതിരിക്കാം. ' + SHORT,
    secs=[
        ('ഫീസും പിഴയും ഒറ്റനോട്ടത്തിൽ', [
            'വൈകിയ റിട്ടേൺ: ആകെ വരുമാനം ₹5,00,000 വരെയെങ്കിൽ ഫീസ് ₹1,000, അല്ലെങ്കിൽ ₹5,000 (വകുപ്പ് 428(a), പഴയ 234F); ഒമ്പത് മാസത്തിന് ശേഷമുള്ള പുതുക്കിയ റിട്ടേണിനും ഇതേ ഫീസ് (വകുപ്പ് 428(b)). വൈകിയ TDS അല്ലെങ്കിൽ TCS സ്റ്റേറ്റ്മെന്റ്: ദിവസം ₹200, സ്റ്റേറ്റ്മെന്റിലെ TDS വരെ (വകുപ്പ് 427(1), പഴയ 234E); ഒരു മാസത്തിലേറെ വൈകിയാൽ ₹10,000 മുതൽ ₹1,00,000 വരെ പിഴയും (വകുപ്പ് 461).',
            'ടാക്സ് ഓഡിറ്റ് റിപ്പോർട്ട്: ഒരു മാസം വരെ വൈകിയാൽ ₹75,000, പിന്നീട് ₹1,50,000 (വകുപ്പ് 428(c), പഴയ 271B). വകുപ്പ് 172 റിപ്പോർട്ട്: ₹50,000, ₹1,00,000 (വകുപ്പ് 428(d)). SFT: ദിവസം ₹200, പരമാവധി ₹1,00,000 (വകുപ്പ് 427(3)); നോട്ടീസിന് ശേഷവും ഫയൽ ചെയ്തില്ലെങ്കിൽ ദിവസം ₹1,000, പരമാവധി ₹1,00,000 (വകുപ്പ് 454).',
            'ആധാർ-PAN വൈകി ബന്ധിപ്പിക്കൽ: ₹1,000 (വകുപ്പ് 430, ചട്ടം 158(10)). കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിക്കാതിരിക്കൽ: ₹25,000 (വകുപ്പ് 441). വകുപ്പ് 268(1) നോട്ടീസിന് മറുപടി നൽകാതിരിക്കൽ: ഓരോ വീഴ്ചയ്ക്കും ₹10,000 (വകുപ്പ് 465(1)(d)). TDS പിടിക്കാതിരിക്കൽ: ആ നികുതിക്ക് തുല്യം (വകുപ്പ് 448). പരിധി കവിഞ്ഞ പണമിടപാട്: ആ തുകയ്ക്ക് തുല്യം (വകുപ്പ് 450, 451, 453). കുറഞ്ഞ വരുമാനം കാണിക്കൽ: അതിന്റെ നികുതിയുടെ 50%, തെറ്റായ വിവരത്തിന് 200% (വകുപ്പ് 439).',
        ]),
        ('ഫീസോ പിഴയോ?', [
            'ഫീസ് (വകുപ്പ് 427 മുതൽ 430) വൈകിയാലുടൻ നിയമപ്രകാരം വരുന്നു, ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് അടയ്ക്കണം. വകുപ്പ് 470-ന്റെ ന്യായമായ കാരണ ഇളവ് പിഴകൾക്കാണ്, ഫീസുകൾക്കല്ല എന്നാണ് നിയമം വായിച്ച് ഞങ്ങൾ മനസ്സിലാക്കുന്നത്. പിഴ വാദം കേട്ട ശേഷം ഉത്തരവിലൂടെ ചുമത്തുന്നു (വകുപ്പ് 471). ധനകാര്യ നിയമം, 2026 ടാക്സ് ഓഡിറ്റ്, വകുപ്പ് 172 റിപ്പോർട്ട്, വൈകിയ SFT എന്നിവയുടെ പഴയ പിഴകളെ നികുതി വർഷം 2026-27 മുതൽ നിശ്ചിത ഫീസുകളാക്കി.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'എന്താണ് സംഭവിച്ചത്',
    'What did you miss?':
        'എന്താണ് വിട്ടുപോയത്?',
    'Income tax return filed after the due date':
        'അവസാന തീയതിക്ക് ശേഷം ആദായനികുതി റിട്ടേൺ ഫയൽ ചെയ്തു',
    'Revised return filed more than nine months after the tax year':
        'നികുതി വർഷത്തിന് ശേഷം ഒമ്പത് മാസം കഴിഞ്ഞ് പുതുക്കിയ റിട്ടേൺ',
    'TDS or TCS statement filed late':
        'TDS അല്ലെങ്കിൽ TCS സ്റ്റേറ്റ്മെന്റ് വൈകി ഫയൽ ചെയ്തു',
    'TDS not deducted or not paid':
        'TDS പിടിച്ചില്ല അല്ലെങ്കിൽ അടച്ചില്ല',
    'Tax audit report late or not filed':
        'ടാക്സ് ഓഡിറ്റ് റിപ്പോർട്ട് വൈകി അല്ലെങ്കിൽ ഫയൽ ചെയ്തില്ല',
    'Section 172 accountant’s report late (transfer pricing)':
        'വകുപ്പ് 172 അക്കൗണ്ടന്റ് റിപ്പോർട്ട് വൈകി (ട്രാൻസ്ഫർ പ്രൈസിംഗ്)',
    'Statement of financial transactions (SFT) filed late':
        'സാമ്പത്തിക ഇടപാട് സ്റ്റേറ്റ്മെന്റ് (SFT) വൈകി ഫയൽ ചെയ്തു',
    'SFT still not filed after a notice':
        'നോട്ടീസിന് ശേഷവും SFT ഫയൽ ചെയ്തില്ല',
    'Aadhaar not linked to PAN in time':
        'ആധാർ സമയത്ത് PAN-മായി ബന്ധിപ്പിച്ചില്ല',
    'Books of account not kept':
        'കണക്കുപുസ്തകങ്ങൾ സൂക്ഷിച്ചില്ല',
    'Notice under section 268(1) not answered':
        'വകുപ്പ് 268(1) നോട്ടീസിന് മറുപടി നൽകിയില്ല',
    'Cash loan, receipt or repayment over the limit':
        'പരിധി കവിഞ്ഞ പണമായുള്ള വായ്പ, വരവ് അല്ലെങ്കിൽ തിരിച്ചടവ്',
    'Income under-reported in the return':
        'റിട്ടേണിൽ കുറഞ്ഞ വരുമാനം കാണിച്ചു',
    'Days late':
        'വൈകിയ ദിവസം',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ടാക്സ് ഓഡിറ്റ് റിപ്പോർട്ട്, വകുപ്പ് 172 റിപ്പോർട്ട്, SFT എന്നിവയ്ക്ക്: അവസാന തീയതി മുതൽ (അല്ലെങ്കിൽ നോട്ടീസിലെ സമയം തീർന്നത് മുതൽ) ഫയൽ ചെയ്യുന്ന ദിവസം വരെയുള്ള ദിവസങ്ങൾ',
    'Amount involved':
        'ബന്ധപ്പെട്ട തുക',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'വൈകിയ പുതുക്കിയ റിട്ടേണിന് ആകെ വരുമാനം; TDS-ന് പിടിക്കാത്ത അല്ലെങ്കിൽ അടയ്ക്കാത്ത നികുതി; പണമായുള്ള വായ്പ, വരവ് അല്ലെങ്കിൽ തിരിച്ചടവിന് പണത്തുക',
    'Fee or penalty':
        'ഫീസ് അല്ലെങ്കിൽ പിഴ',
    'Pick what you missed.':
        'എന്താണ് വിട്ടുപോയതെന്ന് തിരഞ്ഞെടുക്കുക.',
    'Days and amounts can’t be below zero.':
        'ദിവസങ്ങളും തുകകളും പൂജ്യത്തിൽ താഴെയാകരുത്.',
    'Enter the number of days late.':
        'വൈകിയ ദിവസങ്ങളുടെ എണ്ണം നൽകുക.',
    'Enter your total income for the year.':
        'വർഷത്തെ ആകെ വരുമാനം നൽകുക.',
    'Enter the tax not deducted or not paid.':
        'പിടിക്കാത്ത അല്ലെങ്കിൽ അടയ്ക്കാത്ത നികുതി നൽകുക.',
    'Enter the cash amount.':
        'പണത്തുക നൽകുക.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ഏകദേശം ഒരു മാസം: ഈ പേജ് 30 ദിവസം വരെ ഒരു മാസമായി എടുക്കുന്നു. 28 മുതൽ 31 ദിവസം വരെയുള്ള താമസം മാസമനുസരിച്ച് ഏത് വശത്തും വരാം.',
    'Fixed amount':
        'നിശ്ചിത തുക',
    'The TDS or TCS in the statement':
        'സ്റ്റേറ്റ്മെന്റിലെ TDS അല്ലെങ്കിൽ TCS',
    'The tax not deducted or not paid':
        'പിടിക്കാത്ത അല്ലെങ്കിൽ അടയ്ക്കാത്ത നികുതി',
    'Fixed amount for each default':
        'ഓരോ വീഴ്ചയ്ക്കും നിശ്ചിത തുക',
    'The amount in cash':
        'പണത്തുക',
    'Set by the tax on the under-reported income':
        'കുറച്ചു കാണിച്ച വരുമാനത്തിന്റെ നികുതി അനുസരിച്ച്',
    'Equal to the tax not deducted or not paid':
        'പിടിക്കാത്ത അല്ലെങ്കിൽ അടയ്ക്കാത്ത നികുതിക്ക് തുല്യം',
    'Equal to the amount taken, received or repaid in cash':
        'പണമായി വാങ്ങിയ, കിട്ടിയ അല്ലെങ്കിൽ തിരിച്ചുനൽകിയ തുകയ്ക്ക് തുല്യം',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'നിങ്ങൾ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടത് നിർബന്ധമല്ലെങ്കിൽ ഫീസില്ല. അടയ്ക്കാത്ത നികുതിക്ക് മാസം 1% പലിശ വേറെ (വകുപ്പ് 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'നികുതി വർഷം അവസാനിച്ച് ഒമ്പത് മാസത്തിലേറെ കഴിഞ്ഞ് ഫയൽ ചെയ്യുന്ന പുതുക്കിയ റിട്ടേണിന് ബാധകം. വകുപ്പ് 263(5) പന്ത്രണ്ട് മാസം വരെ പുതുക്കിയ റിട്ടേൺ അനുവദിക്കുന്നു.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'പിടിക്കാത്ത അല്ലെങ്കിൽ വൈകി അടച്ച TDS-ന് പലിശയും വരും (വകുപ്പ് 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'ധനകാര്യ നിയമം, 2026 ഈ പിഴയെ നികുതി വർഷം 2026-27 മുതൽ നിശ്ചിത ഫീസാക്കി.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'വകുപ്പ് 508(7) നോട്ടീസിന് ശേഷവും ഫയൽ ചെയ്തില്ലെങ്കിൽ വകുപ്പ് 454 പിഴയും വരാം: അത് കാണാൻ ആ ഓപ്ഷൻ തിരഞ്ഞെടുക്കുക.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ആദായനികുതി ചട്ടങ്ങൾ, 2026-ലെ ചട്ടം 158(10) ഈ ഫീസ് നിശ്ചയിക്കുന്നു. ഫീസ് അടച്ച് ആധാർ ബന്ധിപ്പിക്കുന്നതുവരെ നിങ്ങളുടെ PAN പ്രവർത്തനരഹിതമായിരിക്കും (ചട്ടം 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'വൈകിയാലും നോട്ടീസിന് മറുപടി നൽകുക, മറുപടിയുടെ തെളിവ് സൂക്ഷിക്കുക.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'പണപരിധി ബാധകമാണോ എന്നത് തുക, വ്യക്തി, പണത്തിന്റെ തരം എന്നിവയെ ആശ്രയിക്കുന്നു: മുന്നോട്ട് പോകും മുമ്പ് പരിശോധിക്കുക.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'നികുതി, പലിശ, അധിക ആദായനികുതി എന്നിവ അടച്ച് അപ്പീൽ നൽകിയില്ലെങ്കിൽ ഇളവിന്റെ വഴി തുറന്നിരിക്കും (വകുപ്പ് 440).',
    'Fee':
        'ഫീസ്',
    'Penalty':
        'പിഴ',
    'Penalty that can be imposed':
        'ചുമത്താവുന്ന പിഴ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'താഴെ ലിങ്ക് ചെയ്ത കാൽക്കുലേറ്റർ പൂർണ്ണ കണക്ക് ചെയ്യുന്നു, ബാധകമായിടത്ത് പലിശ സഹിതം.',
    'A fee is due by law once you are late, and is paid before you file.':
        'വൈകിയാലുടൻ ഫീസ് നിയമപ്രകാരം വരുന്നു, ഫയൽ ചെയ്യുന്നതിന് മുമ്പ് അടയ്ക്കണം.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'പിഴ വാദം കേട്ട ശേഷം ഉത്തരവിലൂടെ ചുമത്തുന്നു (വകുപ്പ് 471). ന്യായമായ കാരണം കാണിച്ചാൽ ചുമത്തില്ല (വകുപ്പ് 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'പിഴ വാദം കേട്ട ശേഷം ഉത്തരവിലൂടെ ചുമത്തുന്നു (വകുപ്പ് 471). വകുപ്പ് 470-ന്റെ ന്യായമായ കാരണ ഇളവ് ഇതിന് ബാധകമല്ല.',
    'Section (Income-tax Act, 2025)':
        'വകുപ്പ് (ആദായനികുതി നിയമം, 2025)',
    'Old section (1961 Act)':
        'പഴയ വകുപ്പ് (1961 നിയമം)',
    'Rule':
        'നിയമം',
    'Most it can be':
        'പരമാവധി',
    'Total income':
        'ആകെ വരുമാനം',
    'Amount':
        'തുക',
    'Worked out on another calculator':
        'കണക്ക് മറ്റൊരു കാൽക്കുലേറ്ററിൽ',
    'Work out the full sum:':
        'പൂർണ്ണ കണക്ക് ചെയ്യുക:',
    'Late filing fee and interest calculator':
        'വൈകിയ റിട്ടേൺ ഫീസ്, പലിശ കാൽക്കുലേറ്റർ',
    'Revised return checker':
        'പുതുക്കിയ റിട്ടേൺ പരിശോധന',
    'TDS late interest and fee calculator':
        'TDS താമസ പലിശ, ഫീസ് കാൽക്കുലേറ്റർ',
    'Tax audit checker':
        'ടാക്സ് ഓഡിറ്റ് പരിശോധന',
    'Books of account checker':
        'കണക്കുപുസ്തക പരിശോധന',
    'Cash rules checker':
        'പണ നിയമ പരിശോധന',
    'Penalty and waiver calculator':
        'പിഴയും ഇളവും കാൽക്കുലേറ്റർ',
    'Item':
        'ഇനം',
    'Value':
        'മൂല്യം',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ആകെ വരുമാനം $2 വരെയെങ്കിൽ $1, അല്ലെങ്കിൽ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'സ്റ്റേറ്റ്മെന്റ് വൈകുന്ന ഓരോ ദിവസത്തിനും $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ഒരു മാസത്തിലേറെ വൈകിയാലോ ഫയൽ ചെയ്തില്ലെങ്കിലോ $1 മുതൽ $2 വരെ പിഴയും വരാം (വകുപ്പ് 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ഒരു മാസം വരെ വൈകിയാൽ $1, പിന്നീട് $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'നോട്ടീസിലെ സമയം തീർന്ന ശേഷം ദിവസം $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'നിശ്ചിത $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ഓരോ വീഴ്ചയ്ക്കും $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'കുറച്ചു കാണിച്ച വരുമാനത്തിന്റെ നികുതിയുടെ $1, തെറ്റായ വിവരമെങ്കിൽ $2'),
    ('^(\\d+) days?$',
     '$1 ദിവസം'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
