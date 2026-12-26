"""kok page kok/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अनुपालन दंड सोदपी',
    title='चुकिल्ल्या फायलिंगाचेर आयकर शुल्क आनी दंड: रक्कम आनी चड मर्यादा' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS स्टेटमेंट, टॅक्स ऑडिट, SFT वा नोटीस चुकली? आयकर कायदो, 2025 प्रमाण शुल्क वा दंड, ताची चड मर्यादा आनी कलम.',
    blurb='रिटर्न, TDS स्टेटमेंट, टॅक्स ऑडिट वा नोटीस चुकली? शुल्क वा दंड, आनी तो चडांत चड कितलो जावं येता.',
    h1='अनुपालन दंड सोदपी',
    lede='कितें चुकलें आनी कितलो उशीर जालो तें वेंचात. हें शुल्क की दंड, रक्कम, चड मर्यादा आनी कलम दिसतलें. जंय दुसरो कॅल्क्युलेटर पुराय हिशोब करता, थंय ताची लिंक मेळटली.',
    small='टॅक्स ऑडिट आनी कलम 172 अहवालाच्या शुल्कांत 30 दिसां मेरेनचो उशीर “एक म्हयन्या मेरेन” धरला. हें कायद्यांतल्यो रक्कमो दाखयता; कांय दंडांनी अधिकारी उणो लावंक शकता, वा योग्य कारण आसल्यार कांयच ना. ' + SHORT,
    secs=[
        ('शुल्क आनी दंड एका नदरेंत', [
            'उशिरा रिटर्न: एकूण उत्पन्न ₹5,00,000 मेरेन आसल्यार शुल्क ₹1,000, ना जाल्यार ₹5,000 (कलम 428(a), पोरनें 234F); णव म्हयन्यां उपरांतच्या सुदारिल्ल्या रिटर्नाकूय हेंच शुल्क (कलम 428(b)). उशिरा TDS वा TCS स्टेटमेंट: दिसाक ₹200, स्टेटमेंटांतल्या TDS मेरेन (कलम 427(1), पोरनें 234E); एका म्हयन्यापरस चड उशीर जाल्यार ₹10,000 ते ₹1,00,000 दंडूय (कलम 461).',
            'टॅक्स ऑडिट अहवाल: एक म्हयनो मेरेन उशिरा ₹75,000, उपरांत ₹1,50,000 (कलम 428(c), पोरनें 271B). कलम 172 अहवाल: ₹50,000 आनी ₹1,00,000 (कलम 428(d)). SFT: दिसाक ₹200, चडांत चड ₹1,00,000 (कलम 427(3)); नोटिसी उपरांतय भरूंक ना जाल्यार दिसाक ₹1,000, चडांत चड ₹1,00,000 (कलम 454).',
            'आधार-PAN उशिरा जोडप: ₹1,000 (कलम 430, नेम 158(10)). हिशोबाच्यो वह्यो दवरूंक नात: ₹25,000 (कलम 441). कलम 268(1) च्या नोटिसीक जाप दिवंक ना: दर एका चुकीक ₹10,000 (कलम 465(1)(d)). TDS कापूंक ना: त्या कराइतलो (कलम 448). मर्यादेपरस चड रोख वेव्हार: त्या रकमेइतलो (कलम 450, 451, 453). उणें उत्पन्न दाखोवप: ताचेर कराचो 50%, चुकीच्या म्हायतेक 200% (कलम 439).',
        ]),
        ('शुल्क की दंड?', [
            'शुल्क (कलम 427 ते 430) उशीर जाता तेन्नाच कायद्यान लागता आनी भरचे आदीं भरचें पडटा. कलम 470 ची योग्य कारणाची सवलत दंडांखातीर, शुल्काखातीर न्हय, अशें आमी कायदो वाचून समजतात. दंड सुनावणे उपरांत आदेशान लागता (कलम 471). वित्त कायदो, 2026 हाणें टॅक्स ऑडिट, कलम 172 अहवाल आनी उशिराच्या SFT चे पोरने दंड कर वर्स 2026-27 सावन थारायिल्लें शुल्क केले.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'कितें जालें',
    'What did you miss?':
        'कितें चुकलें?',
    'Income tax return filed after the due date':
        'निमाण्या तारखे उपरांत आयकर रिटर्न भरलें',
    'Revised return filed more than nine months after the tax year':
        'कर वर्सा उपरांत णव म्हयन्यांपरस चड उशिरा सुदारिल्लें रिटर्न',
    'TDS or TCS statement filed late':
        'TDS वा TCS स्टेटमेंट उशिरा भरलें',
    'TDS not deducted or not paid':
        'TDS कापूंक ना वा भरूंक ना',
    'Tax audit report late or not filed':
        'टॅक्स ऑडिट अहवाल उशिरा वा भरूंक ना',
    'Section 172 accountant’s report late (transfer pricing)':
        'कलम 172 चो लेखापालाचो अहवाल उशिरा (ट्रान्सफर प्रायसिंग)',
    'Statement of financial transactions (SFT) filed late':
        'आर्थीक वेव्हारांचें स्टेटमेंट (SFT) उशिरा भरलें',
    'SFT still not filed after a notice':
        'नोटिसी उपरांतय SFT भरूंक ना',
    'Aadhaar not linked to PAN in time':
        'आधार वेळार PAN कडेन जोडूंक ना',
    'Books of account not kept':
        'हिशोबाच्यो वह्यो दवरूंक नात',
    'Notice under section 268(1) not answered':
        'कलम 268(1) च्या नोटिसीक जाप दिवंक ना',
    'Cash loan, receipt or repayment over the limit':
        'मर्यादेपरस चड रोख रीण, येणें वा परतफेड',
    'Income under-reported in the return':
        'रिटर्नांत उणें उत्पन्न दाखयलें',
    'Days late':
        'उशीराचे दीस',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'टॅक्स ऑडिट अहवाल, कलम 172 अहवाल आनी SFT खातीर: निमाण्या तारखे सावन (वा नोटिसीची मुदत सोंपतकच) भरपाच्या दिसा मेरेनचे दीस',
    'Amount involved':
        'संबंदीत रक्कम',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'उशिराच्या सुदारिल्ल्या रिटर्नाखातीर एकूण उत्पन्न; TDS खातीर कापूंक नाशिल्लो वा भरूंक नाशिल्लो कर; रोख रीण, येणें वा परतफेडीखातीर रोख रक्कम',
    'Fee or penalty':
        'शुल्क वा दंड',
    'Pick what you missed.':
        'कितें चुकलें तें वेंचात.',
    'Days and amounts can’t be below zero.':
        'दीस आनी रक्कमो शुन्यापरस उण्यो आसूंक शकनात.',
    'Enter the number of days late.':
        'उशीराचे दीस घालात.',
    'Enter your total income for the year.':
        'वर्साचें एकूण उत्पन्न घालात.',
    'Enter the tax not deducted or not paid.':
        'कापूंक नाशिल्लो वा भरूंक नाशिल्लो कर घालात.',
    'Enter the cash amount.':
        'रोख रक्कम घालात.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'सुमार एक म्हयनो: हें पान 30 दिसां मेरेन एक म्हयनो धरता. 28 ते 31 दिसांचो उशीर म्हयन्या प्रमाण खंयच्याय वटेन पडूंक शकता.',
    'Fixed amount':
        'थारायिल्ली रक्कम',
    'The TDS or TCS in the statement':
        'स्टेटमेंटांतलो TDS वा TCS',
    'The tax not deducted or not paid':
        'कापूंक नाशिल्लो वा भरूंक नाशिल्लो कर',
    'Fixed amount for each default':
        'दर एका चुकीक थारायिल्ली रक्कम',
    'The amount in cash':
        'रोख रक्कम',
    'Set by the tax on the under-reported income':
        'उण्या दाखयल्ल्या उत्पन्नाचेर कराप्रमाण',
    'Equal to the tax not deducted or not paid':
        'कापूंक नाशिल्ल्या वा भरूंक नाशिल्ल्या कराइतलो',
    'Equal to the amount taken, received or repaid in cash':
        'रोखीन घेतिल्ल्या, मेळिल्ल्या वा परत दिल्ल्या रकमेइतलो',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'तुमकां रिटर्न भरप बंधनकारकूच नाशिल्लें जाल्यार शुल्क ना. उरिल्ल्या कराचेर म्हयन्याक 1% व्याज वेगळें (कलम 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'कर वर्स सोंपल्या उपरांत णव म्हयन्यांपरस चड उशिरा भरिल्ल्या सुदारिल्ल्या रिटर्नाक लागता. कलम 263(5) बारा म्हयन्यां मेरेन सुदारिल्लें रिटर्न भरूंक दिता.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'कापूंक नाशिल्ल्या वा उशिरा भरिल्ल्या TDS चेर व्याजूय लागता (कलम 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त कायदो, 2026 हाणें हो दंड कर वर्स 2026-27 सावन थारायिल्लें शुल्क केलो.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'कलम 508(7) च्या नोटिसी उपरांतय भरूंक ना जाल्यार कलम 454 चो दंडूय लागूं येता: तो पळोवंक तो पर्याय वेंचात.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर नेम, 2026 चो नेम 158(10) हें शुल्क थारायता. शुल्क भरून आधार जोडमेरेन तुमचो PAN निष्क्रिय उरता (नेम 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'उशीर जालो तरी नोटिसीक जाप दियात, आनी जापेचो पुरावो दवरात.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'रोख मर्यादा लागू जाता की ना हें रक्कम, व्यक्ती आनी पयशांच्या प्रकाराचेर आदारून आसा: फुडें वचचे आदीं तपासात.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'कर, व्याज आनी अतिरिक्त आयकर भरून अपील करूंक ना जाल्यार माफीची वाट उक्ती आसा (कलम 440).',
    'Fee':
        'शुल्क',
    'Penalty':
        'दंड',
    'Penalty that can be imposed':
        'लागूं येता असो दंड',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'सकयल लिंक केल्लो कॅल्क्युलेटर पुराय हिशोब करता, लागू आसा थंय व्याजा सयत.',
    'A fee is due by law once you are late, and is paid before you file.':
        'उशीर जाता तेन्नाच शुल्क कायद्यान लागता, आनी भरचे आदीं भरचें पडटा.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'दंड सुनावणे उपरांत आदेशान लागता (कलम 471). योग्य कारण दाखयल्यार लागना (कलम 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'दंड सुनावणे उपरांत आदेशान लागता (कलम 471). कलम 470 ची योग्य कारणाची सवलत हाका लागू ना.',
    'Section (Income-tax Act, 2025)':
        'कलम (आयकर कायदो, 2025)',
    'Old section (1961 Act)':
        'पोरनें कलम (1961 कायदो)',
    'Rule':
        'नेम',
    'Most it can be':
        'चडांत चड',
    'Total income':
        'एकूण उत्पन्न',
    'Amount':
        'रक्कम',
    'Worked out on another calculator':
        'हिशोब दुसऱ्या कॅल्क्युलेटराचेर',
    'Work out the full sum:':
        'पुराय हिशोब करात:',
    'Late filing fee and interest calculator':
        'उशिराच्या रिटर्नाचें शुल्क आनी व्याज कॅल्क्युलेटर',
    'Revised return checker':
        'सुदारिल्लें रिटर्न तपासणी',
    'TDS late interest and fee calculator':
        'TDS उशिराचें व्याज आनी शुल्क कॅल्क्युलेटर',
    'Tax audit checker':
        'टॅक्स ऑडिट तपासणी',
    'Books of account checker':
        'हिशोबाच्यो वह्यो तपासणी',
    'Cash rules checker':
        'रोख नेम तपासणी',
    'Penalty and waiver calculator':
        'दंड आनी माफी कॅल्क्युलेटर',
    'Item':
        'बाब',
    'Value':
        'मोल',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'एकूण उत्पन्न $2 मेरेन आसल्यार $1, ना जाल्यार $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेंटाच्या उशीराच्या दर दिसाक $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'एका म्हयन्यापरस चड उशीर जाल्यार वा भरूंकूच ना जाल्यार $1 ते $2 मेरेन दंडूय लागूं येता (कलम 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'एक म्हयनो मेरेन उशिरा $1, उपरांत $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'नोटिसीची मुदत सोंपल्या उपरांत दिसाक $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'थारायिल्ले $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'दर एका चुकीक $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'उण्या दाखयल्ल्या उत्पन्नाचेर कराचो $1, चुकीची म्हायती आसल्यार $2'),
    ('^(\\d+) days?$',
     '$1 दीस'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
