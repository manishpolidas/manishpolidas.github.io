"""mr page mr/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='कर नोटिसची मुदत तपासणी',
    title='आयकर नोटीस वेळेत आली का? 2025 च्या कायद्यातील मुदती' + " | " + C.SITE_NAME,
    desc='सूचना, छाननीची (scrutiny) नोटीस, फेरनिर्धारणाची नोटीस किंवा दुरुस्ती वेळेत आली का ते तपासा: आयकर कायदा, 2025 ची कलमे 270, 282 आणि 287.',
    blurb='नोटीस वेळेत आहे का? सूचना, छाननीची नोटीस, फेरनिर्धारणाची नोटीस आणि दुरुस्तीची शेवटची तारीख.',
    h1='कर नोटिसची मुदत तपासणी',
    lede='सूचना (intimation), छाननीची (scrutiny) नोटीस, सुटलेल्या उत्पन्नाची (escaped income) नोटीस किंवा दुरुस्तीचा आदेश मिळाला आहे? कर वर्ष, रिटर्न भरल्याची तारीख आणि नोटिसवरची तारीख टाका. प्रत्येक टप्प्यासाठी कायद्याने दिलेली शेवटची तारीख दिसेल, आणि तुमची नोटीस त्या आत आली का तेही.',
    small='कर वर्ष 2026-27 पासून आयकर कायदा, 2025 च्या मुदती काढते. एखाद्या वर्षाच्या शेवटापासून चार वर्षे 31 मार्चला, आणि चार वर्षे तीन महिने 30 जूनला संपतात असे धरले आहे. हा कायद्याचा आमचा अर्थ आहे, तुमच्या प्रकरणावरचा निर्णय नाही. ' + SHORT,
    secs=[
        ('मुदती', [
            'प्रक्रियेनंतरची सूचना: ज्या आर्थिक वर्षात रिटर्न भरले त्याच्या शेवटापासून नऊ महिने (कलम 270(4); जुने 143(1)). छाननीची (scrutiny) नोटीस: त्याच आर्थिक वर्षाच्या शेवटापासून तीन महिने (कलम 270(9); जुने 143(2)).',
            'कारणे दाखवा नोटीस: कर वर्षाच्या शेवटापासून चार वर्षे; सुटलेले उत्पन्न ₹50 लाख किंवा जास्त असल्यास सहा वर्षे (कलम 282(2); जुने 148A). सुटलेल्या उत्पन्नाची नोटीस: चार वर्षे तीन महिने, किंवा ₹50 लाख किंवा जास्त असल्यास सहा वर्षे तीन महिने (कलम 282(1); जुने 148). कर वर्षाच्या शेवटापासून एका वर्षाच्या आत यातली कोणतीही नोटीस नाही (कलम 282(3)).',
            'दुरुस्ती (rectification): ज्या आर्थिक वर्षात आदेश किंवा सूचना दिली त्याच्या शेवटापासून चार वर्षे (कलम 287(8); जुने 154).',
        ]),
        ('विसंबून राहण्याआधी', [
            'हे पान कर वर्ष 2026-27 पासूनच्या वर्षांसाठी आहे. आधीच्या वर्षांसाठी आयकर कायदा, 1961 आणि 2025 च्या कायद्यातील संक्रमणाचे नियम (कलम 536) ठरवतात: चार्टर्ड अकाउंटंटकडून तपासून घ्या.',
            'अपील किंवा न्यायालयाचा आदेश, किंवा मान्यता पॅनेलचे (Approving Panel) निर्देश अमलात आणण्यासाठी नोटीस कधीही येऊ शकते (कलम 283, वित्त कायदा, 2026 ने बदललेले).',
            'शेवटचा दिवस कसा मोजायचा, नोटिसवरची कोणती तारीख धरायची, आणि उशिरा आलेली नोटीस अवैध आहे का, हे न्यायालये ठरवतात. तारीख जवळ असेल तर चार्टर्ड अकाउंटंटला भेटा, आणि उत्तर तरीही वेळेत द्या.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'कर वर्ष आणि तुमचे रिटर्न',
    'Before 2026-27':
        '2026-27 पूर्वी',
    'The year the income was earned':
        'ज्या वर्षात उत्पन्न मिळाले',
    'Date you filed the return':
        'रिटर्न भरल्याची तारीख',
    'Blank if you have not filed':
        'भरले नसेल तर रिकामे ठेवा',
    'The notice or order':
        'नोटीस किंवा आदेश',
    'What did you get?':
        'तुम्हाला काय मिळाले?',
    'Nothing yet: show the dates':
        'अजून काही नाही: तारखा दाखवा',
    'Intimation after processing (section 270(1))':
        'प्रक्रियेनंतरची सूचना (कलम 270(1))',
    'Scrutiny notice (section 270(8))':
        'छाननीची (scrutiny) नोटीस (कलम 270(8))',
    'Notice to show cause (section 281)':
        'कारणे दाखवा नोटीस (कलम 281)',
    'Notice about escaped income (section 280)':
        'सुटलेल्या उत्पन्नाची नोटीस (कलम 280)',
    'Rectification order (section 287)':
        'दुरुस्तीचा (rectification) आदेश (कलम 287)',
    'Date on the notice or order':
        'नोटीस किंवा आदेशावरची तारीख',
    'For a scrutiny notice, the date it was served on you':
        'छाननीच्या नोटिससाठी, ती तुम्हाला मिळाल्याची तारीख',
    'Escaped income named in the notice':
        'नोटिसमध्ये सांगितलेले सुटलेले उत्पन्न',
    'Blank if the notice does not say':
        'नोटिसमध्ये नसेल तर रिकामे ठेवा',
    'Rectification':
        'दुरुस्ती (rectification)',
    'Date of the order or intimation being corrected':
        'दुरुस्त होत असलेल्या आदेशाची किंवा सूचनेची तारीख',
    'Only for a rectification order':
        'फक्त दुरुस्तीच्या आदेशासाठी',
    'Time limits':
        'मुदती',
    'Pick the tax year to see the time limits.':
        'मुदती पाहण्यासाठी कर वर्ष निवडा.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'हे पान कर वर्ष 2026-27 पासून आयकर कायदा, 2025 च्या मुदती काढते. आधीच्या वर्षासाठी जुन्या कायद्याच्या मुदती आणि 2025 च्या कायद्यातील संक्रमणाचे नियम (कलम 536) ठरवतात: चार्टर्ड अकाउंटंटकडून तपासून घ्या.',
    'Pick the tax year.':
        'कर वर्ष निवडा.',
    'Check the dates.':
        'तारखा तपासा.',
    'Amounts can’t be below zero.':
        'रक्कम शून्यापेक्षा कमी असू शकत नाही.',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न भरल्याची तारीख तपासा: रिटर्न कर वर्ष संपल्यानंतर भरले जाते.',
    'Enter the date on the notice or order.':
        'नोटीस किंवा आदेशावरची तारीख टाका.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न भरल्याची तारीख टाका: सूचना आणि छाननीच्या नोटिसची मुदत तिथूनच मोजली जाते.',
    'Enter the date of the order or intimation being corrected.':
        'दुरुस्त होत असलेल्या आदेशाची किंवा सूचनेची तारीख टाका.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तारखा तपासा: नोटीस रिटर्ननंतर येते, आणि दुरुस्ती ती ज्या आदेशाची आहे त्यानंतर.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'कलम 270(4): ज्या आर्थिक वर्षात रिटर्न भरले त्याच्या शेवटापासून नऊ महिन्यांनंतर कोणतीही सूचना नाही.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'कलम 270(9): ज्या आर्थिक वर्षात रिटर्न भरले त्याच्या शेवटापासून तीन महिन्यांनंतर छाननीची कोणतीही नोटीस नाही.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'कलम 287(8): दुरुस्त होत असलेल्या आदेशाच्या किंवा सूचनेच्या आर्थिक वर्षाच्या शेवटापासून चार वर्षांनंतर कोणतीही दुरुस्ती नाही.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'प्रत्येक टप्प्याची शेवटची तारीख, आयकर कायदा, 2025 ठरवतो तशी.',
    'Days to spare':
        'हातात असलेले दिवस',
    'Days after the last date':
        'शेवटच्या तारखेनंतरचे दिवस',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'नोटीस तुमच्या रिटर्नसाठी देऊ शकणारी सर्वात लवकरची तारीख (कलम 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'नोटीस तुमच्या रिटर्नसाठी देऊ शकणारी सर्वात उशिराची तारीख (कलम 280(1)(c))',
    'Needs the filing date':
        'रिटर्न भरल्याची तारीख हवी',
    'Intimation after processing, last date (section 270(4))':
        'प्रक्रियेनंतरची सूचना, शेवटची तारीख (कलम 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'छाननीची नोटीस, शेवटची तारीख (कलम 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारणे दाखवा किंवा सुटलेल्या उत्पन्नाची नोटीस, याआधी नाही (कलम 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारणे दाखवा नोटीस, शेवटची तारीख (कलम 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारणे दाखवा नोटीस, मोठे सुटलेले उत्पन्न (कलम 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'सुटलेल्या उत्पन्नाची नोटीस, शेवटची तारीख (कलम 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'सुटलेल्या उत्पन्नाची नोटीस, मोठे सुटलेले उत्पन्न (कलम 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'दुरुस्ती, शेवटची तारीख (कलम 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न भरल्याच्या तारखेशिवाय सूचना आणि छाननीच्या नोटिसची मुदत काढता येत नाही.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'अपील किंवा न्यायालयाचा आदेश, किंवा मान्यता पॅनेलचे (Approving Panel) निर्देश अमलात आणण्यासाठी नोटीस नंतरही येऊ शकते (कलम 283, वित्त कायदा, 2026 ने बदललेले).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'नोटीस किंवा आदेश मुदतीबाहेर आला असेल, तर उत्तरात तसे लिहा, आणि चार्टर्ड अकाउंटंटला दाखवा: हे पान कायद्याचा अर्थ आहे, तुमच्या प्रकरणावरचा निर्णय नाही.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'कायद्याच्या आमच्या अर्थानुसार मोजले: कर वर्षाच्या शेवटापासून चार वर्षे 31 मार्चला, चार वर्षे तीन महिने 30 जूनला संपतात. छाननीच्या नोटिसमध्ये कायदा ती तुम्हाला मिळाल्याचा दिवस मोजतो; इतरांमध्ये ती काढल्याचा किंवा दिल्याचा दिवस.',
    'Value':
        'मूल्य',
    'Notice explainer':
        'नोटीस समजून घ्या',
    'Appeal deadline and fee calculator':
        'अपीलची शेवटची तारीख आणि शुल्क',
    'Intimation checker':
        'सूचना (intimation) तपासणी',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'कर वर्ष $1$2$3 च्या मुदती'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'मुदतीच्या आत, जी $1$2$3 पर्यंत आहे'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'मुदतीनंतर, जी $1$2$3 रोजी संपली'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'वेळेत, फक्त सुटलेले उत्पन्न $1$2$3 किंवा जास्त असेल तर'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'कायदा परवानगी देतो त्याआधी: $1$2$3 पूर्वी नाही'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'कलम 282(2): कर वर्षाच्या शेवटापासून चार वर्षे, किंवा सुटलेले उत्पन्न $1 किंवा जास्त असल्यास सहा वर्षे.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'कलम 282(1): कर वर्षाच्या शेवटापासून चार वर्षे तीन महिने, किंवा सुटलेले उत्पन्न $1 किंवा जास्त असल्यास सहा वर्षे तीन महिने.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'मोठे सुटलेले उत्पन्न म्हणजे $1 किंवा जास्त (कलम 282(1)(b) आणि (2)(b)). कलम 280 च्या नोटिससाठी अधिकाऱ्याकडे ते दाखवणारी खाती, कागदपत्रे किंवा पुरावेही असायला हवेत.'),
    ('^(\\d+) days?$',
     '$1 दिवस'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
