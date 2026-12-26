"""kok page kok/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='कर नोटिशीची मुदत तपासणी',
    title='आयकर नोटीस वेळार आयली काय? 2025 च्या कायद्यांतल्यो मुदती' + " | " + C.SITE_NAME,
    desc='सुचोवणी, छाननेची (scrutiny) नोटीस, परतून निर्धारणाची नोटीस वा सुदारणा वेळार आयली काय ते पळयात: आयकर कायदो, 2025 चीं कलमां 270, 282 आनी 287.',
    blurb='नोटीस वेळार आसा काय? सुचोवणी, छाननेची नोटीस, परतून निर्धारणाची नोटीस आनी सुदारणेची निमाणी तारीख.',
    h1='कर नोटिशीची मुदत तपासणी',
    lede='सुचोवणी (intimation), छाननेची (scrutiny) नोटीस, सुटिल्ल्या उत्पन्नाची (escaped income) नोटीस वा सुदारणेचो आदेश मेळ्ळा? कर वर्स, रिटर्न भरिल्ली तारीख आनी नोटिशीवयली तारीख घालात. दर एका पावलाक कायद्यान दिल्ली निमाणी तारीख, आनी तुमची नोटीस तिचे भितर आयली काय तें दिसतलें.',
    small='कर वर्स 2026-27 सावन आयकर कायदो, 2025 च्यो मुदती काडटा. खंयच्याय वर्साच्या शेवटा सावन चार वर्सां 31 मार्चाक, आनी चार वर्सां तीन म्हयने 30 जुनाक सोंपतात अशें धरलां. हो कायद्याचो आमचो अर्थ, तुमच्या प्रकरणाचो निर्णय न्हय. ' + SHORT,
    secs=[
        ('मुदती', [
            'प्रक्रिये उपरांतची सुचोवणी: ज्या आर्थीक वर्सांत रिटर्न भरलें ताच्या शेवटा सावन णव म्हयने (कलम 270(4); पोरनें 143(1)). छाननेची (scrutiny) नोटीस: त्याच आर्थीक वर्साच्या शेवटा सावन तीन म्हयने (कलम 270(9); पोरनें 143(2)).',
            'कारण दाखयात नोटीस: कर वर्साच्या शेवटा सावन चार वर्सां; सुटिल्लें उत्पन्न ₹50 लाख वा चड जाल्यार स वर्सां (कलम 282(2); पोरनें 148A). सुटिल्ल्या उत्पन्नाची नोटीस: चार वर्सां तीन म्हयने, वा ₹50 लाख वा चड जाल्यार स वर्सां तीन म्हयने (कलम 282(1); पोरनें 148). कर वर्साच्या शेवटा सावन एका वर्सा भितर हातूंतली खंयचीच नोटीस ना (कलम 282(3)).',
            'सुदारणा (rectification): ज्या आर्थीक वर्सांत आदेश वा सुचोवणी दिली ताच्या शेवटा सावन चार वर्सां (कलम 287(8); पोरनें 154).',
        ]),
        ('विस्वास दवरचे आदीं', [
            'हें पान कर वर्स 2026-27 सावन फुडल्या वर्सां खातीर. आदल्या वर्सां खातीर आयकर कायदो, 1961 आनी 2025 च्या कायद्यांतले बदलाचे नेम (कलम 536) थारायतात: चार्टर्ड अकाउंटंटा कडल्यान तपासून घेयात.',
            'अपील वा न्यायालयाचो आदेश, वा मान्यताय पॅनलाचे (Approving Panel) निर्देश लागू करपाक नोटीस केन्नाय येवंक शकता (कलम 283, वित्त कायदो, 2026 न बदल्लां).',
            'निमाणो दीस कसो मेजचो, नोटिशीवयली खंयची तारीख धरची, आनी उशीरा आयिल्ली नोटीस अवैध काय, हें न्यायालयां थारायतात. तारीख लागीं आसल्यार चार्टर्ड अकाउंटंटाक मेळात, आनी जाप तरी लेगीत वेळार दियात.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'कर वर्स आनी तुमचें रिटर्न',
    'Before 2026-27':
        '2026-27 आदीं',
    'The year the income was earned':
        'ज्या वर्सांत उत्पन्न जालें',
    'Date you filed the return':
        'रिटर्न भरिल्ली तारीख',
    'Blank if you have not filed':
        'भरूंक ना जाल्यार रिकामें दवरात',
    'The notice or order':
        'नोटीस वा आदेश',
    'What did you get?':
        'तुमकां कितें मेळ्ळें?',
    'Nothing yet: show the dates':
        'अजून कांयच ना: तारखो दाखयात',
    'Intimation after processing (section 270(1))':
        'प्रक्रिये उपरांतची सुचोवणी (कलम 270(1))',
    'Scrutiny notice (section 270(8))':
        'छाननेची (scrutiny) नोटीस (कलम 270(8))',
    'Notice to show cause (section 281)':
        'कारण दाखयात नोटीस (कलम 281)',
    'Notice about escaped income (section 280)':
        'सुटिल्ल्या उत्पन्नाची नोटीस (कलम 280)',
    'Rectification order (section 287)':
        'सुदारणेचो (rectification) आदेश (कलम 287)',
    'Date on the notice or order':
        'नोटीस वा आदेशावयली तारीख',
    'For a scrutiny notice, the date it was served on you':
        'छाननेच्या नोटिशी खातीर, ती तुमकां मेळिल्ली तारीख',
    'Escaped income named in the notice':
        'नोटिशींत सांगिल्लें सुटिल्लें उत्पन्न',
    'Blank if the notice does not say':
        'नोटिशींत ना जाल्यार रिकामें दवरात',
    'Rectification':
        'सुदारणा (rectification)',
    'Date of the order or intimation being corrected':
        'सुदारपाचो आदेश वा सुचोवणेची तारीख',
    'Only for a rectification order':
        'फकत सुदारणेच्या आदेशा खातीर',
    'Time limits':
        'मुदती',
    'Pick the tax year to see the time limits.':
        'मुदती पळोवंक कर वर्स वेंचात.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'हें पान कर वर्स 2026-27 सावन आयकर कायदो, 2025 च्यो मुदती काडटा. आदल्या वर्सा खातीर पोरन्या कायद्याच्यो मुदती आनी 2025 च्या कायद्यांतले बदलाचे नेम (कलम 536) थारायतात: चार्टर्ड अकाउंटंटा कडल्यान तपासून घेयात.',
    'Pick the tax year.':
        'कर वर्स वेंचात.',
    'Check the dates.':
        'तारखो तपासात.',
    'Amounts can’t be below zero.':
        'रक्कम शुन्यापरस उणी आसूंक शकना.',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न भरिल्ली तारीख तपासात: रिटर्न कर वर्स सोंपले उपरांत भरतात.',
    'Enter the date on the notice or order.':
        'नोटीस वा आदेशावयली तारीख घालात.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न भरिल्ली तारीख घालात: सुचोवणी आनी छाननेच्या नोटिशीची मुदत थंयच्यान मेजतात.',
    'Enter the date of the order or intimation being corrected.':
        'सुदारपाचो आदेश वा सुचोवणेची तारीख घालात.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तारखो तपासात: नोटीस रिटर्ना उपरांत येता, आनी सुदारणा ती सुदारता त्या आदेशा उपरांत.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'कलम 270(4): ज्या आर्थीक वर्सांत रिटर्न भरलें ताच्या शेवटा सावन णव म्हयन्यां उपरांत खंयचीच सुचोवणी ना.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'कलम 270(9): ज्या आर्थीक वर्सांत रिटर्न भरलें ताच्या शेवटा सावन तीन म्हयन्यां उपरांत छाननेची खंयचीच नोटीस ना.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'कलम 287(8): सुदारपाच्या आदेशाच्या वा सुचोवणेच्या आर्थीक वर्साच्या शेवटा सावन चार वर्सां उपरांत खंयचीच सुदारणा ना.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'दर एका पावलाची निमाणी तारीख, आयकर कायदो, 2025 थारायता तशी.',
    'Days to spare':
        'उरिल्ले दीस',
    'Days after the last date':
        'निमाण्या तारखे उपरांतचे दीस',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'नोटीस तुमच्या रिटर्ना खातीर दिवंक शकता ती सगळ्यांत आदली तारीख (कलम 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'नोटीस तुमच्या रिटर्ना खातीर दिवंक शकता ती सगळ्यांत उशीराची तारीख (कलम 280(1)(c))',
    'Needs the filing date':
        'रिटर्न भरिल्ली तारीख जाय',
    'Intimation after processing, last date (section 270(4))':
        'प्रक्रिये उपरांतची सुचोवणी, निमाणी तारीख (कलम 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'छाननेची नोटीस, निमाणी तारीख (कलम 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारण दाखयात वा सुटिल्ल्या उत्पन्नाची नोटीस, हाचे आदीं ना (कलम 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारण दाखयात नोटीस, निमाणी तारीख (कलम 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारण दाखयात नोटीस, व्हडलें सुटिल्लें उत्पन्न (कलम 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'सुटिल्ल्या उत्पन्नाची नोटीस, निमाणी तारीख (कलम 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'सुटिल्ल्या उत्पन्नाची नोटीस, व्हडलें सुटिल्लें उत्पन्न (कलम 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'सुदारणा, निमाणी तारीख (कलम 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न भरिल्ल्या तारखे बगर सुचोवणी आनी छाननेच्या नोटिशीची मुदत काडूंक जायना.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'अपील वा न्यायालयाचो आदेश, वा मान्यताय पॅनलाचे (Approving Panel) निर्देश लागू करपाक नोटीस उपरांतूय येवंक शकता (कलम 283, वित्त कायदो, 2026 न बदल्लां).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'नोटीस वा आदेश मुदती भायर आयला जाल्यार, जापेंत तें बरयात, आनी चार्टर्ड अकाउंटंटाक दाखयात: हें पान कायद्याचो अर्थ, तुमच्या प्रकरणाचो निर्णय न्हय.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'कायद्याच्या आमच्या अर्था प्रमाण मेजलां: कर वर्साच्या शेवटा सावन चार वर्सां 31 मार्चाक, चार वर्सां तीन म्हयने 30 जुनाक सोंपतात. छाननेच्या नोटिशींत कायदो ती तुमकां मेळिल्लो दीस मेजता; हेरांनी ती काडिल्लो वा दिल्लो दीस.',
    'Value':
        'मोल',
    'Notice explainer':
        'नोटीस समजून घेयात',
    'Appeal deadline and fee calculator':
        'अपीलाची निमाणी तारीख आनी शुल्क',
    'Intimation checker':
        'सुचोवणी (intimation) तपासणी',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'कर वर्स $1$2$3 च्यो मुदती'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'मुदती भितर, जी $1$2$3 मेरेन आसा'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'मुदती उपरांत, जी $1$2$3 दिसा सोंपली'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'वेळार, फकत सुटिल्लें उत्पन्न $1$2$3 वा चड आसल्यार'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'कायदो परवानगी दिता ताचे आदीं: $1$2$3 आदीं ना'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'कलम 282(2): कर वर्साच्या शेवटा सावन चार वर्सां, वा सुटिल्लें उत्पन्न $1 वा चड आसल्यार स वर्सां.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'कलम 282(1): कर वर्साच्या शेवटा सावन चार वर्सां तीन म्हयने, वा सुटिल्लें उत्पन्न $1 वा चड आसल्यार स वर्सां तीन म्हयने.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'व्हडलें सुटिल्लें उत्पन्न म्हळ्यार $1 वा चड (कलम 282(1)(b) आनी (2)(b)). कलम 280 च्या नोटिशी खातीर अधिकाऱ्या कडेन तें दाखोवपी खातीं, कागदपत्रां वा पुरावेय आसूंक जाय.'),
    ('^(\\d+) days?$',
     '$1 दीस'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
