"""mr page mr/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अनुपालन दंड शोधक',
    title='चुकलेल्या फायलिंगवरील आयकर शुल्क आणि दंड: रक्कम आणि कमाल मर्यादा' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS स्टेटमेंट, टॅक्स ऑडिट, SFT किंवा नोटीस चुकली? आयकर कायदा, 2025 नुसार शुल्क किंवा दंड, त्याची कमाल मर्यादा आणि कलम.',
    blurb='रिटर्न, TDS स्टेटमेंट, टॅक्स ऑडिट किंवा नोटीस चुकली? शुल्क किंवा दंड, आणि तो जास्तीत जास्त किती असू शकतो.',
    h1='अनुपालन दंड शोधक',
    lede='काय चुकले आणि किती उशीर झाला ते निवडा. हे शुल्क आहे की दंड, रक्कम, कमाल मर्यादा आणि कलम दिसेल. जिथे दुसरे कॅल्क्युलेटर पूर्ण हिशोब करते, तिथे त्याची लिंक मिळेल.',
    small='टॅक्स ऑडिट आणि कलम 172 अहवालाच्या शुल्कात 30 दिवसांपर्यंतचा उशीर “एक महिन्यापर्यंत” धरला आहे. हे कायद्यातील रकमा दाखवते; काही दंडांत अधिकारी कमी लावू शकतात, किंवा वाजवी कारण असल्यास काहीच नाही. ' + SHORT,
    secs=[
        ('शुल्क आणि दंड एका नजरेत', [
            'उशिरा रिटर्न: एकूण उत्पन्न ₹5,00,000 पर्यंत असल्यास शुल्क ₹1,000, नाहीतर ₹5,000 (कलम 428(a), जुने 234F); नऊ महिन्यांनंतरच्या सुधारित रिटर्नलाही हेच शुल्क (कलम 428(b)). उशिरा TDS किंवा TCS स्टेटमेंट: दररोज ₹200, स्टेटमेंटमधील TDS पर्यंत (कलम 427(1), जुने 234E); एक महिन्यापेक्षा जास्त उशिरा ₹10,000 ते ₹1,00,000 दंडही (कलम 461).',
            'टॅक्स ऑडिट अहवाल: एक महिन्यापर्यंत उशिरा ₹75,000, नंतर ₹1,50,000 (कलम 428(c), जुने 271B). कलम 172 अहवाल: ₹50,000 आणि ₹1,00,000 (कलम 428(d)). SFT: दररोज ₹200, कमाल ₹1,00,000 (कलम 427(3)); नोटीसनंतरही न भरल्यास दररोज ₹1,000, कमाल ₹1,00,000 (कलम 454).',
            'आधार-PAN उशिरा जोडणे: ₹1,000 (कलम 430, नियम 158(10)). हिशोबाच्या वह्या न ठेवणे: ₹25,000 (कलम 441). कलम 268(1) च्या नोटीसला उत्तर न देणे: प्रत्येक चुकीला ₹10,000 (कलम 465(1)(d)). TDS न कापणे: त्या कराइतका (कलम 448). मर्यादेपेक्षा जास्त रोख व्यवहार: त्या रकमेइतका (कलम 450, 451, 453). कमी उत्पन्न दाखवणे: त्यावरील कराच्या 50%, चुकीच्या माहितीवर 200% (कलम 439).',
        ]),
        ('शुल्क की दंड?', [
            'शुल्क (कलम 427 ते 430) उशीर होताच कायद्याने लागते आणि भरण्यापूर्वी भरावे लागते. कलम 470 ची वाजवी कारणाची सवलत दंडांसाठी आहे, शुल्कासाठी नाही, असे आम्ही कायदा वाचून समजतो. दंड सुनावणीनंतर आदेशाने लागतो (कलम 471). वित्त कायदा, 2026 ने टॅक्स ऑडिट, कलम 172 अहवाल आणि उशिरा SFT चे जुने दंड कर वर्ष 2026-27 पासून ठरावीक शुल्क केले.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'काय झाले',
    'What did you miss?':
        'काय चुकले?',
    'Income tax return filed after the due date':
        'देय तारखेनंतर आयकर रिटर्न भरले',
    'Revised return filed more than nine months after the tax year':
        'कर वर्षानंतर नऊ महिन्यांपेक्षा जास्त काळाने सुधारित रिटर्न',
    'TDS or TCS statement filed late':
        'TDS किंवा TCS स्टेटमेंट उशिरा भरले',
    'TDS not deducted or not paid':
        'TDS कापला नाही किंवा भरला नाही',
    'Tax audit report late or not filed':
        'टॅक्स ऑडिट अहवाल उशिरा किंवा भरला नाही',
    'Section 172 accountant’s report late (transfer pricing)':
        'कलम 172 चा लेखापालाचा अहवाल उशिरा (ट्रान्सफर प्राइसिंग)',
    'Statement of financial transactions (SFT) filed late':
        'आर्थिक व्यवहारांचे स्टेटमेंट (SFT) उशिरा भरले',
    'SFT still not filed after a notice':
        'नोटीसनंतरही SFT भरले नाही',
    'Aadhaar not linked to PAN in time':
        'आधार वेळेत PAN शी जोडले नाही',
    'Books of account not kept':
        'हिशोबाच्या वह्या ठेवल्या नाहीत',
    'Notice under section 268(1) not answered':
        'कलम 268(1) च्या नोटीसला उत्तर दिले नाही',
    'Cash loan, receipt or repayment over the limit':
        'मर्यादेपेक्षा जास्त रोख कर्ज, जमा किंवा परतफेड',
    'Income under-reported in the return':
        'रिटर्नमध्ये कमी उत्पन्न दाखवले',
    'Days late':
        'उशिराचे दिवस',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'टॅक्स ऑडिट अहवाल, कलम 172 अहवाल आणि SFT साठी: देय तारखेपासून (किंवा नोटीसची मुदत संपल्यापासून) भरण्याच्या दिवसापर्यंतचे दिवस',
    'Amount involved':
        'संबंधित रक्कम',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'उशिराच्या सुधारित रिटर्नसाठी एकूण उत्पन्न; TDS साठी न कापलेला किंवा न भरलेला कर; रोख कर्ज, जमा किंवा परतफेडीसाठी रोख रक्कम',
    'Fee or penalty':
        'शुल्क किंवा दंड',
    'Pick what you missed.':
        'काय चुकले ते निवडा.',
    'Days and amounts can’t be below zero.':
        'दिवस आणि रकमा शून्यापेक्षा कमी असू शकत नाहीत.',
    'Enter the number of days late.':
        'उशिराचे दिवस भरा.',
    'Enter your total income for the year.':
        'वर्षाचे एकूण उत्पन्न भरा.',
    'Enter the tax not deducted or not paid.':
        'न कापलेला किंवा न भरलेला कर भरा.',
    'Enter the cash amount.':
        'रोख रक्कम भरा.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'जवळपास एक महिना: हे पान 30 दिवसांपर्यंत एक महिना धरते. 28 ते 31 दिवसांचा उशीर महिन्यानुसार कोणत्याही बाजूला पडू शकतो.',
    'Fixed amount':
        'ठरावीक रक्कम',
    'The TDS or TCS in the statement':
        'स्टेटमेंटमधील TDS किंवा TCS',
    'The tax not deducted or not paid':
        'न कापलेला किंवा न भरलेला कर',
    'Fixed amount for each default':
        'प्रत्येक चुकीला ठरावीक रक्कम',
    'The amount in cash':
        'रोख रक्कम',
    'Set by the tax on the under-reported income':
        'कमी दाखवलेल्या उत्पन्नावरील करानुसार',
    'Equal to the tax not deducted or not paid':
        'न कापलेल्या किंवा न भरलेल्या कराइतका',
    'Equal to the amount taken, received or repaid in cash':
        'रोखीने घेतलेल्या, मिळालेल्या किंवा परत केलेल्या रकमेइतका',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'तुम्हाला रिटर्न भरणे बंधनकारकच नसेल तर शुल्क नाही. थकीत करावर दरमहा 1% व्याज वेगळे (कलम 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'कर वर्ष संपल्यानंतर नऊ महिन्यांपेक्षा जास्त काळाने भरलेल्या सुधारित रिटर्नला लागते. कलम 263(5) बारा महिन्यांपर्यंत सुधारित रिटर्न भरू देते.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'न कापलेल्या किंवा उशिरा भरलेल्या TDS वर व्याजही लागते (कलम 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त कायदा, 2026 ने हा दंड कर वर्ष 2026-27 पासून ठरावीक शुल्क केला.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'कलम 508(7) च्या नोटीसनंतरही न भरल्यास कलम 454 चा दंडही लागू शकतो: तो पाहण्यासाठी तो पर्याय निवडा.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर नियम, 2026 चा नियम 158(10) हे शुल्क ठरवतो. शुल्क भरून आधार जोडेपर्यंत तुमचा PAN निष्क्रिय राहतो (नियम 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'उशीर झाला तरी नोटीसला उत्तर द्या, आणि उत्तराचा पुरावा ठेवा.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'रोख मर्यादा लागू होते की नाही हे रक्कम, व्यक्ती आणि पैशाच्या प्रकारावर अवलंबून आहे: पुढे जाण्यापूर्वी तपासा.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'कर, व्याज आणि अतिरिक्त आयकर भरून अपील न केल्यास माफीचा मार्ग खुला आहे (कलम 440).',
    'Fee':
        'शुल्क',
    'Penalty':
        'दंड',
    'Penalty that can be imposed':
        'लागू शकणारा दंड',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'खाली लिंक केलेले कॅल्क्युलेटर पूर्ण हिशोब करते, लागू असेल तिथे व्याजासह.',
    'A fee is due by law once you are late, and is paid before you file.':
        'उशीर होताच शुल्क कायद्याने लागते, आणि भरण्यापूर्वी भरावे लागते.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'दंड सुनावणीनंतर आदेशाने लागतो (कलम 471). वाजवी कारण दाखवल्यास लागत नाही (कलम 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'दंड सुनावणीनंतर आदेशाने लागतो (कलम 471). कलम 470 ची वाजवी कारणाची सवलत याला लागू नाही.',
    'Section (Income-tax Act, 2025)':
        'कलम (आयकर कायदा, 2025)',
    'Old section (1961 Act)':
        'जुने कलम (1961 कायदा)',
    'Rule':
        'नियम',
    'Most it can be':
        'जास्तीत जास्त',
    'Total income':
        'एकूण उत्पन्न',
    'Amount':
        'रक्कम',
    'Worked out on another calculator':
        'हिशोब दुसऱ्या कॅल्क्युलेटरवर',
    'Work out the full sum:':
        'पूर्ण हिशोब करा:',
    'Late filing fee and interest calculator':
        'उशिराच्या रिटर्नचे शुल्क आणि व्याज कॅल्क्युलेटर',
    'Revised return checker':
        'सुधारित रिटर्न तपासणी',
    'TDS late interest and fee calculator':
        'TDS उशिराचे व्याज आणि शुल्क कॅल्क्युलेटर',
    'Tax audit checker':
        'टॅक्स ऑडिट तपासणी',
    'Books of account checker':
        'हिशोबाच्या वह्या तपासणी',
    'Cash rules checker':
        'रोख नियम तपासणी',
    'Penalty and waiver calculator':
        'दंड आणि माफी कॅल्क्युलेटर',
    'Item':
        'बाब',
    'Value':
        'मूल्य',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'एकूण उत्पन्न $2 पर्यंत असल्यास $1, नाहीतर $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेंटच्या उशिराचे दररोज $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'एक महिन्यापेक्षा जास्त उशीर झाल्यास किंवा भरलेच नसल्यास $1 ते $2 दंडही लागू शकतो (कलम 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'एक महिन्यापर्यंत उशिरा $1, नंतर $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'नोटीसची मुदत संपल्यानंतर दररोज $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'ठरावीक $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'प्रत्येक चुकीला $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'कमी दाखवलेल्या उत्पन्नावरील कराच्या $1, चुकीची माहिती असल्यास $2'),
    ('^(\\d+) days?$',
     '$1 दिवस'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
