"""doi page doi/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='टैक्स नोटिस दी समां सीमा जांच',
    title='क्या आमदन टैक्स नोटिस बेल्लै पर आया? 2025 दे एक्ट दियां समां सीमां' + " | " + C.SITE_NAME,
    desc='जांचो जे सूचना, जांच (scrutiny) दा नोटिस, मुड़ी निर्धारण दा नोटिस जां सुधार बेल्लै पर आया जां नेईं: आमदन टैक्स एक्ट, 2025 दी धारा 270, 282 ते 287।',
    blurb='क्या नोटिस बेल्लै पर ऐ? सूचना, जांच दे नोटिस, मुड़ी निर्धारण दे नोटिस ते सुधार दी आखरी तरीक।',
    h1='टैक्स नोटिस दी समां सीमा जांच',
    lede='सूचना (intimation), जांच (scrutiny) दा नोटिस, छुट्टी दी आमदन (escaped income) दा नोटिस जां सुधार दा हुकम मिलेआ ऐ? टैक्स साल, रिटर्न भरने दी तरीक ते नोटिस दी तरीक पाओ। हर कदम आस्तै एक्ट दी दित्ती दी आखरी तरीक, ते एह् जे तुंदा नोटिस उसदे अंदर आया जां नेईं, दिक्खग।',
    small='टैक्स साल 2026-27 थमां अग्गें आस्तै आमदन टैक्स एक्ट, 2025 दियां समां सीमां कढदा ऐ। कुसै साल दे अंत थमां चार साल 31 मार्च गी, ते चार साल त्रै म्हीने 30 जून गी पूरे मन्ने गेदे न। एह् एक्ट दी साढ़ी समझ ऐ, तुंदे मामले दा फैसला नेईं। ' + SHORT,
    secs=[
        ('समां सीमां', [
            'प्रोसेसिंग दे बाद सूचना: जिस वित्त साल च रिटर्न भरी, उसदे अंत थमां नौ म्हीने (धारा 270(4); पराना 143(1))। जांच (scrutiny) दा नोटिस: उस्सै वित्त साल दे अंत थमां त्रै म्हीने (धारा 270(9); पराना 143(2))।',
            'कारण दस्सो नोटिस: टैक्स साल दे अंत थमां चार साल; छुट्टी दी आमदन ₹50 लक्ख जां बद्ध होऐ तां छे साल (धारा 282(2); पराना 148A)। छुट्टी दी आमदन दा नोटिस: चार साल त्रै म्हीने, जां ₹50 लक्ख जां बद्ध पर छे साल त्रै म्हीने (धारा 282(1); पराना 148)। टैक्स साल दे अंत थमां इक साल दे अंदर इंदे चा कोई नोटिस नेईं (धारा 282(3))।',
            'सुधार (rectification): जिस वित्त साल च हुकम जां सूचना पास होई, उसदे अंत थमां चार साल (धारा 287(8); पराना 154)।',
        ]),
        ('भरोसा करने थमां पैह्लें', [
            'एह् पन्ना टैक्स साल 2026-27 थमां अग्गें आस्तै ऐ। पैह्लें दे सालें आस्तै आमदन टैक्स एक्ट, 1961 ते 2025 दे एक्ट दे बदलाऽ दे नियम (धारा 536) तैऽ करदे न: चार्टर्ड अकाउंटेंट कोला जांच कराओ।',
            'अपील जां अदालत दे हुकम, जां मंजूरी पैनल (Approving Panel) दियें हदायतें गी लागू करने आस्तै नोटिस कदें बी आई सकदा ऐ (धारा 283, वित्त एक्ट, 2026 ने बदली)।',
            'आखरी दिन कि’यां गिनेआ जा, नोटिस दी केह्ड़ी तरीक मन्नी जा, ते देरी कन्नै आया नोटिस नाजायज ऐ जां नेईं, एह् अदालतां तैऽ करदियां न। तरीक नेड़ै होऐ तां चार्टर्ड अकाउंटेंट कन्नै मिलो, ते जवाब फ्ही बी बेल्लै पर देओ।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'टैक्स साल ते तुंदी रिटर्न',
    'Before 2026-27':
        '2026-27 थमां पैह्लें',
    'The year the income was earned':
        'ओह् साल जिस च आमदन होई',
    'Date you filed the return':
        'रिटर्न भरने दी तरीक',
    'Blank if you have not filed':
        'नेईं भरी तां खाली छोड़ो',
    'The notice or order':
        'नोटिस जां हुकम',
    'What did you get?':
        'तुसें गी के मिलेआ?',
    'Nothing yet: show the dates':
        'अजें किश नेईं: तरीकां दस्सो',
    'Intimation after processing (section 270(1))':
        'प्रोसेसिंग दे बाद सूचना (धारा 270(1))',
    'Scrutiny notice (section 270(8))':
        'जांच (scrutiny) दा नोटिस (धारा 270(8))',
    'Notice to show cause (section 281)':
        'कारण दस्सो नोटिस (धारा 281)',
    'Notice about escaped income (section 280)':
        'छुट्टी दी आमदन दा नोटिस (धारा 280)',
    'Rectification order (section 287)':
        'सुधार (rectification) दा हुकम (धारा 287)',
    'Date on the notice or order':
        'नोटिस जां हुकम दी तरीक',
    'For a scrutiny notice, the date it was served on you':
        'जांच दे नोटिस आस्तै, ओह् तरीक जिसलै एह् तुसें गी मिलेआ',
    'Escaped income named in the notice':
        'नोटिस च दस्सी दी छुट्टी दी आमदन',
    'Blank if the notice does not say':
        'नोटिस च नेईं लिखी दी तां खाली छोड़ो',
    'Rectification':
        'सुधार (rectification)',
    'Date of the order or intimation being corrected':
        'जिस हुकम जां सूचना दा सुधार होआ करदा ऐ, उसदी तरीक',
    'Only for a rectification order':
        'सिर्फ सुधार दे हुकम आस्तै',
    'Time limits':
        'समां सीमां',
    'Pick the tax year to see the time limits.':
        'समां सीमां दिक्खने आस्तै टैक्स साल चुनो।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'एह् पन्ना टैक्स साल 2026-27 थमां अग्गें आस्तै आमदन टैक्स एक्ट, 2025 दियां समां सीमां कढदा ऐ। पैह्लें दे साल आस्तै पराने एक्ट दियां सीमां ते 2025 दे एक्ट दे बदलाऽ दे नियम (धारा 536) तैऽ करदे न: चार्टर्ड अकाउंटेंट कोला जांच कराओ।',
    'Pick the tax year.':
        'टैक्स साल चुनो।',
    'Check the dates.':
        'तरीकां जांचो।',
    'Amounts can’t be below zero.':
        'रकमां सिफर शा घट्ट नेईं होई सकदियां।',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न भरने दी तरीक जांचो: रिटर्न टैक्स साल मुक्कने दे बाद भरोंदी ऐ।',
    'Enter the date on the notice or order.':
        'नोटिस जां हुकम दी तरीक पाओ।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न भरने दी तरीक पाओ: सूचना ते जांच दे नोटिस दी समां सीमा उत्थूं गै गिनोंदी ऐ।',
    'Enter the date of the order or intimation being corrected.':
        'जिस हुकम जां सूचना दा सुधार होआ करदा ऐ, उसदी तरीक पाओ।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तरीकां जांचो: नोटिस रिटर्न दे बाद औंदा ऐ, ते सुधार उस हुकम दे बाद जिसगी ओह् सुधारदा ऐ।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'धारा 270(4): जिस वित्त साल च रिटर्न भरी गेई, उसदे अंत थमां नौ म्हीनें दे बाद कोई सूचना नेईं।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'धारा 270(9): जिस वित्त साल च रिटर्न भरी गेई, उसदे अंत थमां त्रै म्हीनें दे बाद जांच दा कोई नोटिस नेईं।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'धारा 287(8): सुधारे जा करदे हुकम जां सूचना दे वित्त साल दे अंत थमां चार साल बाद कोई सुधार नेईं।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'हर कदम दी आखरी तरीक, जि’यां आमदन टैक्स एक्ट, 2025 तैऽ करदा ऐ।',
    'Days to spare':
        'बचे दे दिन',
    'Days after the last date':
        'आखरी तरीक दे बाद दे दिन',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'नोटिस तुंदी रिटर्न आस्तै सारें कोला पैह्लें जेह्ड़ी तरीक देई सकदा ऐ (धारा 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'नोटिस तुंदी रिटर्न आस्तै सारें कोला आखरी जेह्ड़ी तरीक देई सकदा ऐ (धारा 280(1)(c))',
    'Needs the filing date':
        'रिटर्न भरने दी तरीक चाहिदी',
    'Intimation after processing, last date (section 270(4))':
        'प्रोसेसिंग दे बाद सूचना, आखरी तरीक (धारा 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'जांच दा नोटिस, आखरी तरीक (धारा 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारण दस्सो जां छुट्टी दी आमदन दा नोटिस, इस थमां पैह्लें नेईं (धारा 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारण दस्सो नोटिस, आखरी तरीक (धारा 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारण दस्सो नोटिस, बड्डी छुट्टी दी आमदन (धारा 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'छुट्टी दी आमदन दा नोटिस, आखरी तरीक (धारा 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'छुट्टी दी आमदन दा नोटिस, बड्डी छुट्टी दी आमदन (धारा 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'सुधार, आखरी तरीक (धारा 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न भरने दी तरीक दे बगैर सूचना ते जांच दे नोटिस दी समां सीमा नेईं कड्ढी जाई सकदी।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'अपील जां अदालत दे हुकम, जां मंजूरी पैनल (Approving Panel) दियें हदायतें गी लागू करने आस्तै नोटिस बाद च बी आई सकदा ऐ (धारा 283, वित्त एक्ट, 2026 ने बदली)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'जेकर नोटिस जां हुकम समां सीमा थमां बाह्र आया ऐ, तां जवाब च एह् लिखो, ते चार्टर्ड अकाउंटेंट गी दस्सो: एह् पन्ना एक्ट दी समझ ऐ, तुंदे मामले दा फैसला नेईं।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'एक्ट दी साढ़ी समझ मताबक गिनेआ: टैक्स साल दे अंत थमां चार साल 31 मार्च गी, ते चार साल त्रै म्हीने 30 जून गी पूरे होंदे न। जांच दे नोटिस च एक्ट ओह् दिन गिनदा ऐ जिसलै नोटिस तुसें गी मिलेआ; बाकियें च ओह् दिन जिसलै ओह् जारी जां पास होआ।',
    'Value':
        'मुल्ल',
    'Notice explainer':
        'नोटिस समझो',
    'Appeal deadline and fee calculator':
        'अपील दी आखरी तरीक ते फीस',
    'Intimation checker':
        'सूचना (intimation) जांच',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'टैक्स साल $1$2$3 दियां समां सीमां'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'समां सीमा दे अंदर, जेह्ड़ी $1$2$3 तगर ऐ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'समां सीमा दे बाद, जेह्ड़ी $1$2$3 गी मुक्की'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'बेल्लै पर, सिर्फ जेकर छुट्टी दी आमदन $1$2$3 जां बद्ध होऐ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'एक्ट दी इजाजत थमां पैह्लें: $1$2$3 थमां पैह्लें नेईं'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(2): टैक्स साल दे अंत थमां चार साल, जां छे साल जित्थें छुट्टी दी आमदन $1 जां बद्ध होऐ।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(1): टैक्स साल दे अंत थमां चार साल त्रै म्हीने, जां छे साल त्रै म्हीने जित्थें छुट्टी दी आमदन $1 जां बद्ध होऐ।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'बड्डी छुट्टी दी आमदन दा मतलब $1 जां बद्ध (धारा 282(1)(b) ते (2)(b))। धारा 280 दे नोटिस आस्तै अफसर कोल इसगी दस्सने आह्\u200cले खाते, कागज जां सबूत बी होने चाहिदे न।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
