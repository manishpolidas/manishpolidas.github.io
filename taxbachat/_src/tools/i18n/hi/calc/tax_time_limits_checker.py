"""hi page hi/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result)."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='कर नोटिस की समय सीमा जाँच',
    title='क्या आयकर नोटिस समय पर आया? 2025 के अधिनियम की समय सीमाएँ' + " | " + C.SITE_NAME,
    desc='जाँचें कि सूचना, जाँच (scrutiny) का नोटिस, पुनर्निर्धारण का नोटिस या सुधार समय पर आया या नहीं: आयकर अधिनियम, 2025 की धारा 270, 282 और 287।',
    blurb='क्या नोटिस समय पर है? सूचना, जाँच के नोटिस, पुनर्निर्धारण के नोटिस और सुधार की आख़िरी तारीख़।',
    h1='कर नोटिस की समय सीमा जाँच',
    lede='सूचना (intimation), जाँच (scrutiny) का नोटिस, छूटी हुई आय (escaped income) का नोटिस या सुधार का आदेश मिला है? कर वर्ष, रिटर्न भरने की तारीख़ और नोटिस की तारीख़ डालें। आपको हर क़दम के लिए अधिनियम की दी हुई आख़िरी तारीख़ दिखेगी, और यह कि आपका नोटिस उसके अंदर आया या नहीं।',
    small='कर वर्ष 2026-27 से आगे के लिए आयकर अधिनियम, 2025 की समय सीमाएँ निकालता है। किसी साल के अंत से चार साल 31 मार्च को, और चार साल तीन महीने 30 जून को ख़त्म माने गए हैं। यह अधिनियम की हमारी समझ है, आपके मामले पर फ़ैसला नहीं। ' + SHORT,
    secs=[
        ('समय सीमाएँ', [
            'प्रोसेसिंग के बाद सूचना: जिस वित्त वर्ष में रिटर्न भरा, उसके अंत से नौ महीने (धारा 270(4); पुरानी 143(1))। जाँच (scrutiny) का नोटिस: उसी वित्त वर्ष के अंत से तीन महीने (धारा 270(9); पुरानी 143(2))।',
            'कारण बताओ नोटिस: कर वर्ष के अंत से चार साल; छूटी हुई आय ₹50 लाख या ज़्यादा हो तो छह साल (धारा 282(2); पुरानी 148A)। छूटी हुई आय का नोटिस: चार साल तीन महीने, या ₹50 लाख या ज़्यादा पर छह साल तीन महीने (धारा 282(1); पुरानी 148)। कर वर्ष के अंत से एक साल के अंदर इनमें से कोई नोटिस नहीं (धारा 282(3))।',
            'सुधार (rectification): जिस वित्त वर्ष में आदेश या सूचना पारित हुई, उसके अंत से चार साल (धारा 287(8); पुरानी 154)।',
        ]),
        ('भरोसा करने से पहले', [
            'यह पेज कर वर्ष 2026-27 से आगे के लिए है। पहले के सालों पर आयकर अधिनियम, 1961 और 2025 के अधिनियम के बदलाव के नियम (धारा 536) लागू होते हैं: चार्टर्ड अकाउंटेंट से जाँच कराएँ।',
            'अपील या अदालत के आदेश, या अनुमोदन पैनल (Approving Panel) के निर्देश पर अमल के लिए नोटिस कभी भी आ सकता है (धारा 283, वित्त अधिनियम, 2026 से बदली गई)।',
            'आख़िरी दिन कैसे गिना जाए, नोटिस की कौन-सी तारीख़ मानी जाए, और देर से आया नोटिस अमान्य है या नहीं, यह अदालतें तय करती हैं। तारीख़ क़रीब हो तो चार्टर्ड अकाउंटेंट से मिलें, और जवाब फिर भी समय पर दें।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'कर वर्ष और आपका रिटर्न',
    'Before 2026-27':
        '2026-27 से पहले',
    'The year the income was earned':
        'वह साल जिसमें आय हुई',
    'Date you filed the return':
        'रिटर्न भरने की तारीख़',
    'Blank if you have not filed':
        'रिटर्न नहीं भरा हो तो खाली छोड़ें',
    'The notice or order':
        'नोटिस या आदेश',
    'What did you get?':
        'आपको क्या मिला?',
    'Nothing yet: show the dates':
        'अभी कुछ नहीं: तारीख़ें दिखाएँ',
    'Intimation after processing (section 270(1))':
        'प्रोसेसिंग के बाद सूचना (धारा 270(1))',
    'Scrutiny notice (section 270(8))':
        'जाँच (scrutiny) का नोटिस (धारा 270(8))',
    'Notice to show cause (section 281)':
        'कारण बताओ नोटिस (धारा 281)',
    'Notice about escaped income (section 280)':
        'छूटी हुई आय का नोटिस (धारा 280)',
    'Rectification order (section 287)':
        'सुधार (rectification) का आदेश (धारा 287)',
    'Date on the notice or order':
        'नोटिस या आदेश की तारीख़',
    'For a scrutiny notice, the date it was served on you':
        'जाँच के नोटिस के लिए, वह तारीख़ जिस दिन यह आपको मिला',
    'Escaped income named in the notice':
        'नोटिस में बताई गई छूटी हुई आय',
    'Blank if the notice does not say':
        'नोटिस में न लिखी हो तो खाली छोड़ें',
    'Rectification':
        'सुधार (rectification)',
    'Date of the order or intimation being corrected':
        'जिस आदेश या सूचना को सुधारा जा रहा है, उसकी तारीख़',
    'Only for a rectification order':
        'सिर्फ़ सुधार के आदेश के लिए',
    'Time limits':
        'समय सीमाएँ',
    'Pick the tax year to see the time limits.':
        'समय सीमाएँ देखने के लिए कर वर्ष चुनें।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'यह पेज कर वर्ष 2026-27 से आगे के लिए आयकर अधिनियम, 2025 की समय सीमाएँ निकालता है। पहले के साल के लिए पुराने अधिनियम की सीमाएँ और 2025 के अधिनियम के बदलाव के नियम (धारा 536) तय करते हैं: चार्टर्ड अकाउंटेंट से जाँच कराएँ।',
    'Pick the tax year.':
        'कर वर्ष चुनें।',
    'Check the dates.':
        'तारीख़ें जाँचें।',
    'Amounts can’t be below zero.':
        'रक़में शून्य से कम नहीं हो सकतीं।',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न भरने की तारीख़ जाँचें: रिटर्न कर वर्ष ख़त्म होने के बाद भरा जाता है।',
    'Enter the date on the notice or order.':
        'नोटिस या आदेश की तारीख़ डालें।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न भरने की तारीख़ डालें: सूचना और जाँच के नोटिस की समय सीमा उसी से गिनी जाती है।',
    'Enter the date of the order or intimation being corrected.':
        'जिस आदेश या सूचना को सुधारा जा रहा है, उसकी तारीख़ डालें।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तारीख़ें जाँचें: नोटिस रिटर्न के बाद आता है, और सुधार उस आदेश के बाद जिसे वह सुधारता है।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'धारा 270(4): जिस वित्त वर्ष में रिटर्न भरा गया, उसके अंत से नौ महीने के बाद कोई सूचना नहीं।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'धारा 270(9): जिस वित्त वर्ष में रिटर्न भरा गया, उसके अंत से तीन महीने के बाद जाँच का कोई नोटिस नहीं।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'धारा 287(8): सुधारे जा रहे आदेश या सूचना के वित्त वर्ष के अंत से चार साल के बाद कोई सुधार नहीं।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'हर क़दम की आख़िरी तारीख़, जैसी आयकर अधिनियम, 2025 तय करता है।',
    'Days to spare':
        'बचे दिन',
    'Days after the last date':
        'आख़िरी तारीख़ के बाद के दिन',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'नोटिस आपके रिटर्न के लिए सबसे पहली कौन-सी तारीख़ दे सकता है (धारा 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'नोटिस आपके रिटर्न के लिए सबसे आख़िरी कौन-सी तारीख़ दे सकता है (धारा 280(1)(c))',
    'Needs the filing date':
        'रिटर्न भरने की तारीख़ चाहिए',
    'Intimation after processing, last date (section 270(4))':
        'प्रोसेसिंग के बाद सूचना, आख़िरी तारीख़ (धारा 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'जाँच का नोटिस, आख़िरी तारीख़ (धारा 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारण बताओ या छूटी हुई आय का नोटिस, इससे पहले नहीं (धारा 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारण बताओ नोटिस, आख़िरी तारीख़ (धारा 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारण बताओ नोटिस, बड़ी छूटी हुई आय (धारा 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'छूटी हुई आय का नोटिस, आख़िरी तारीख़ (धारा 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'छूटी हुई आय का नोटिस, बड़ी छूटी हुई आय (धारा 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'सुधार, आख़िरी तारीख़ (धारा 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न भरने की तारीख़ के बिना सूचना और जाँच के नोटिस की समय सीमा नहीं निकाली जा सकती।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'अपील या अदालत के आदेश, या अनुमोदन पैनल (Approving Panel) के निर्देश पर अमल के लिए नोटिस बाद में भी आ सकता है (धारा 283, वित्त अधिनियम, 2026 से बदली गई)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'अगर नोटिस या आदेश समय सीमा से बाहर आया है, तो जवाब में यह लिखें, और चार्टर्ड अकाउंटेंट को दिखाएँ: यह पेज अधिनियम की समझ है, आपके मामले पर फ़ैसला नहीं।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'अधिनियम की हमारी समझ से गिना गया: कर वर्ष के अंत से चार साल 31 मार्च को, और चार साल तीन महीने 30 जून को ख़त्म होते हैं। जाँच के नोटिस में अधिनियम वह दिन गिनता है जब नोटिस आपको मिला; बाक़ी में वह दिन जब वह जारी या पारित हुआ।',
    'Value':
        'मान',
    'Notice explainer':
        'नोटिस समझें',
    'Appeal deadline and fee calculator':
        'अपील की आख़िरी तारीख़ और फ़ीस',
    'Intimation checker':
        'सूचना (intimation) जाँच',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'कर वर्ष $1$2$3 की समय सीमाएँ'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'समय सीमा के अंदर, जो $1$2$3 तक है'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'समय सीमा के बाद, जो $1$2$3 को ख़त्म हुई'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'समय पर, सिर्फ़ तब जब छूटी हुई आय $1$2$3 या ज़्यादा हो'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'अधिनियम की अनुमति से पहले: $1$2$3 से पहले नहीं'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(2): कर वर्ष के अंत से चार साल, या छह साल जहाँ छूटी हुई आय $1 या ज़्यादा हो।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(1): कर वर्ष के अंत से चार साल तीन महीने, या छह साल तीन महीने जहाँ छूटी हुई आय $1 या ज़्यादा हो।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'बड़ी छूटी हुई आय यानी $1 या ज़्यादा (धारा 282(1)(b) और (2)(b))। धारा 280 के नोटिस के लिए अधिकारी के पास इसे दिखाने वाले खाते, दस्तावेज़ या सबूत भी होने चाहिए।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
