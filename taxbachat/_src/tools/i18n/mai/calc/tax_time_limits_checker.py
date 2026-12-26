"""mai page mai/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='कर नोटिसक समय सीमा जाँच',
    title='की आयकर नोटिस समय पर आएल? 2025क अधिनियमक समय सीमा' + " | " + C.SITE_NAME,
    desc='जाँचू जे सूचना, जाँच (scrutiny) क नोटिस, पुनर्निर्धारणक नोटिस वा सुधार समय पर आएल की नहि: आयकर अधिनियम, 2025क धारा 270, 282 आ 287।',
    blurb='की नोटिस समय पर अछि? सूचना, जाँचक नोटिस, पुनर्निर्धारणक नोटिस आ सुधारक अंतिम तारीख।',
    h1='कर नोटिसक समय सीमा जाँच',
    lede='सूचना (intimation), जाँच (scrutiny) क नोटिस, छूटल आय (escaped income) क नोटिस वा सुधारक आदेश भेटल अछि? कर वर्ष, रिटर्न भरबाक तारीख आ नोटिसक तारीख दिअ। सभ डेगक लेल अधिनियमक देल अंतिम तारीख देखाएत, आ ई जे अहाँक नोटिस ओकर भीतर आएल की नहि।',
    small='कर वर्ष 2026-27 सँ आगाँ लेल आयकर अधिनियम, 2025क समय सीमा निकालैत अछि। कोनो सालक अंत सँ चारि साल 31 मार्च कें, आ चारि साल तीन मास 30 जून कें खतम मानल गेल अछि। ई अधिनियमक हमर बुझाइ अछि, अहाँक मामलाक फैसला नहि। ' + SHORT,
    secs=[
        ('समय सीमा', [
            'प्रोसेसिंगक बाद सूचना: जाहि वित्त वर्ष मे रिटर्न भरलहुँ, ओकर अंत सँ नओ मास (धारा 270(4); पुरान 143(1))। जाँच (scrutiny) क नोटिस: ओही वित्त वर्षक अंत सँ तीन मास (धारा 270(9); पुरान 143(2))।',
            'कारण बताउ नोटिस: कर वर्षक अंत सँ चारि साल; छूटल आय ₹50 लाख वा बेसी होअए तँ छह साल (धारा 282(2); पुरान 148A)। छूटल आयक नोटिस: चारि साल तीन मास, वा ₹50 लाख वा बेसी पर छह साल तीन मास (धारा 282(1); पुरान 148)। कर वर्षक अंत सँ एक सालक भीतर एहि मे सँ कोनो नोटिस नहि (धारा 282(3))।',
            'सुधार (rectification): जाहि वित्त वर्ष मे आदेश वा सूचना पारित भेल, ओकर अंत सँ चारि साल (धारा 287(8); पुरान 154)।',
        ]),
        ('भरोसा करबा सँ पहिने', [
            'ई पन्ना कर वर्ष 2026-27 सँ आगाँ लेल अछि। पहिलुका साल लेल आयकर अधिनियम, 1961 आ 2025क अधिनियमक बदलावक नियम (धारा 536) तय करैत अछि: चार्टर्ड अकाउंटेंट सँ जाँच कराउ।',
            'अपील वा अदालतक आदेश, वा अनुमोदन पैनल (Approving Panel) क निर्देश पर अमल लेल नोटिस कखनो आबि सकैत अछि (धारा 283, वित्त अधिनियम, 2026 सँ बदलल)।',
            'अंतिम दिन कोना गनल जाए, नोटिसक कोन तारीख मानल जाए, आ देरी सँ आएल नोटिस अमान्य अछि की नहि, ई अदालत तय करैत अछि। तारीख लग होअए तँ चार्टर्ड अकाउंटेंट सँ भेंट करू, आ जवाब तैयो समय पर दिअ।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'कर वर्ष आ अहाँक रिटर्न',
    'Before 2026-27':
        '2026-27 सँ पहिने',
    'The year the income was earned':
        'ओ साल जाहि मे आय भेल',
    'Date you filed the return':
        'रिटर्न भरबाक तारीख',
    'Blank if you have not filed':
        'नहि भरने होइ तँ खाली छोड़ू',
    'The notice or order':
        'नोटिस वा आदेश',
    'What did you get?':
        'अहाँ कें की भेटल?',
    'Nothing yet: show the dates':
        'एखन किछु नहि: तारीख सभ देखाउ',
    'Intimation after processing (section 270(1))':
        'प्रोसेसिंगक बाद सूचना (धारा 270(1))',
    'Scrutiny notice (section 270(8))':
        'जाँच (scrutiny) क नोटिस (धारा 270(8))',
    'Notice to show cause (section 281)':
        'कारण बताउ नोटिस (धारा 281)',
    'Notice about escaped income (section 280)':
        'छूटल आयक नोटिस (धारा 280)',
    'Rectification order (section 287)':
        'सुधार (rectification) क आदेश (धारा 287)',
    'Date on the notice or order':
        'नोटिस वा आदेशक तारीख',
    'For a scrutiny notice, the date it was served on you':
        'जाँचक नोटिस लेल, ओ तारीख जहिया ई अहाँ कें भेटल',
    'Escaped income named in the notice':
        'नोटिस मे बताओल छूटल आय',
    'Blank if the notice does not say':
        'नोटिस मे नहि लिखल होइ तँ खाली छोड़ू',
    'Rectification':
        'सुधार (rectification)',
    'Date of the order or intimation being corrected':
        'जाहि आदेश वा सूचनाक सुधार भ रहल अछि, ओकर तारीख',
    'Only for a rectification order':
        'केवल सुधारक आदेश लेल',
    'Time limits':
        'समय सीमा',
    'Pick the tax year to see the time limits.':
        'समय सीमा देखबाक लेल कर वर्ष चुनू।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ई पन्ना कर वर्ष 2026-27 सँ आगाँ लेल आयकर अधिनियम, 2025क समय सीमा निकालैत अछि। पहिलुका साल लेल पुरान अधिनियमक सीमा आ 2025क अधिनियमक बदलावक नियम (धारा 536) तय करैत अछि: चार्टर्ड अकाउंटेंट सँ जाँच कराउ।',
    'Pick the tax year.':
        'कर वर्ष चुनू।',
    'Check the dates.':
        'तारीख सभ जाँचू।',
    'Amounts can’t be below zero.':
        'रकम शून्यसँ कम नहि भ सकैत अछि।',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न भरबाक तारीख जाँचू: रिटर्न कर वर्ष खतम भेलाक बाद भरल जाइत अछि।',
    'Enter the date on the notice or order.':
        'नोटिस वा आदेशक तारीख दिअ।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न भरबाक तारीख दिअ: सूचना आ जाँचक नोटिसक समय सीमा ओतहि सँ गनल जाइत अछि।',
    'Enter the date of the order or intimation being corrected.':
        'जाहि आदेश वा सूचनाक सुधार भ रहल अछि, ओकर तारीख दिअ।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तारीख सभ जाँचू: नोटिस रिटर्नक बाद अबैत अछि, आ सुधार ओहि आदेशक बाद जकरा ओ सुधारैत अछि।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'धारा 270(4): जाहि वित्त वर्ष मे रिटर्न भरल गेल, ओकर अंत सँ नओ मासक बाद कोनो सूचना नहि।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'धारा 270(9): जाहि वित्त वर्ष मे रिटर्न भरल गेल, ओकर अंत सँ तीन मासक बाद जाँचक कोनो नोटिस नहि।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'धारा 287(8): सुधारल जाइत आदेश वा सूचनाक वित्त वर्षक अंत सँ चारि सालक बाद कोनो सुधार नहि।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'सभ डेगक अंतिम तारीख, जेना आयकर अधिनियम, 2025 तय करैत अछि।',
    'Days to spare':
        'बाँचल दिन',
    'Days after the last date':
        'अंतिम तारीखक बादक दिन',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'नोटिस अहाँक रिटर्न लेल सभ सँ पहिलुका जे तारीख द सकैत अछि (धारा 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'नोटिस अहाँक रिटर्न लेल सभ सँ अंतिम जे तारीख द सकैत अछि (धारा 280(1)(c))',
    'Needs the filing date':
        'रिटर्न भरबाक तारीख चाही',
    'Intimation after processing, last date (section 270(4))':
        'प्रोसेसिंगक बाद सूचना, अंतिम तारीख (धारा 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'जाँचक नोटिस, अंतिम तारीख (धारा 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारण बताउ वा छूटल आयक नोटिस, एहि सँ पहिने नहि (धारा 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारण बताउ नोटिस, अंतिम तारीख (धारा 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारण बताउ नोटिस, पैघ छूटल आय (धारा 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'छूटल आयक नोटिस, अंतिम तारीख (धारा 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'छूटल आयक नोटिस, पैघ छूटल आय (धारा 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'सुधार, अंतिम तारीख (धारा 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न भरबाक तारीखक बिना सूचना आ जाँचक नोटिसक समय सीमा नहि निकालल जा सकैत अछि।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'अपील वा अदालतक आदेश, वा अनुमोदन पैनल (Approving Panel) क निर्देश पर अमल लेल नोटिस बाद मे सेहो आबि सकैत अछि (धारा 283, वित्त अधिनियम, 2026 सँ बदलल)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'जँ नोटिस वा आदेश समय सीमा सँ बाहर आएल अछि, तँ जवाब मे ई लिखू, आ चार्टर्ड अकाउंटेंट कें देखाउ: ई पन्ना अधिनियमक बुझाइ अछि, अहाँक मामलाक फैसला नहि।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'अधिनियमक हमर बुझाइ सँ गनल: कर वर्षक अंत सँ चारि साल 31 मार्च कें, आ चारि साल तीन मास 30 जून कें खतम होइत अछि। जाँचक नोटिस मे अधिनियम ओ दिन गनैत अछि जहिया नोटिस अहाँ कें भेटल; बाँकी मे ओ दिन जहिया ओ जारी वा पारित भेल।',
    'Value':
        'मान',
    'Notice explainer':
        'नोटिस बुझू',
    'Appeal deadline and fee calculator':
        'अपीलक अंतिम तारीख आ फीस',
    'Intimation checker':
        'सूचना (intimation) जाँच',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'कर वर्ष $1$2$3 क समय सीमा'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'समय सीमाक भीतर, जे $1$2$3 धरि अछि'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'समय सीमाक बाद, जे $1$2$3 कें खतम भेल'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'समय पर, केवल तखन जँ छूटल आय $1$2$3 वा बेसी होअए'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'अधिनियमक अनुमति सँ पहिने: $1$2$3 सँ पहिने नहि'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(2): कर वर्षक अंत सँ चारि साल, वा छह साल जतए छूटल आय $1 वा बेसी होअए।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(1): कर वर्षक अंत सँ चारि साल तीन मास, वा छह साल तीन मास जतए छूटल आय $1 वा बेसी होअए।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'पैघ छूटल आय माने $1 वा बेसी (धारा 282(1)(b) आ (2)(b))। धारा 280क नोटिस लेल अधिकारी लग ई देखबए बला खाता, कागजात वा सबूत सेहो होबाक चाही।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
