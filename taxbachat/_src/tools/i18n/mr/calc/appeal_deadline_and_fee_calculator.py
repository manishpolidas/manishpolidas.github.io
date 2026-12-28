"""mr page mr/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अपीलची शेवटची तारीख आणि शुल्क',
    title='आयकर अपीलची शेवटची तारीख आणि शुल्क: आयुक्त (अपील) आणि न्यायाधिकरण' + " | " + C.SITE_NAME,
    desc='आयकर आदेशावर अपीलची शेवटची तारीख, शुल्क, फॉर्म (Form 35 / 99 किंवा Form 36 / 115) आणि आधी भरायचा कर, कलम 358 आणि 362 नुसार.',
    blurb='आयकर आदेशावर अपीलची शेवटची तारीख, शुल्क, फॉर्म, आणि अपीलपूर्वी भरायचा कर.',
    h1='अपीलची शेवटची तारीख आणि शुल्क',
    lede='करनिर्धारण, दंड किंवा इतर आदेश चुकीचा वाटतो? तो तुम्हाला मिळाल्याची तारीख भरा. अपीलची शेवटची तारीख, शुल्क, फॉर्म, पहिल्या अपीलपूर्वी भरायचा कर, आणि दुरुस्ती (rectification) सोपी ठरेल का, हे दिसेल.',
    small='तीस दिवस आदेश मिळाल्याच्या दुसऱ्या दिवसापासून मोजले जातात, नेहमीप्रमाणे; सुट्टीला येणारा शेवटचा दिवस पुढे ढकलला जात नाही. ही मुदतींची माहिती आहे, तुमच्या प्रकरणाचा निर्णय नाही. ' + SHORT,
    secs=[
        ('मुदत, शुल्क आणि फॉर्म', [
            'पहिली अपील: आयुक्त (अपील) किंवा सहआयुक्त (अपील) यांच्याकडे Form 35 / 99 वर (नियम 167), ई-फायलिंग पोर्टलवर, मागणी नोटीस किंवा आदेश मिळाल्यापासून 30 दिवसांत (आयकर अधिनियम, 2025 चे कलम 358(3); जुने 249). शुल्क (कलम 358(2)): एकूण उत्पन्न ₹1,00,000 पर्यंत ₹250, ₹2,00,000 पर्यंत ₹500, त्यापुढे ₹1,000; एकूण उत्पन्नाबद्दल नसेल तर ₹250.',
            'अपील न्यायाधिकरण: Form 36 / 115 (नियम 193), आदेश मिळालेल्या महिन्याच्या शेवटापासून दोन महिन्यांत (कलम 362(3); जुने 253). शुल्क (कलम 362(6)): ₹500, ₹1,500, किंवा निर्धारित उत्पन्नाच्या 1%, कमाल ₹10,000; इतर बाबतीत ₹500. उशिराची अपील पुरेशा कारणानेच स्वीकारली जाते (कलम 358(5), 362(5)).',
        ]),
        ('आधी कर भरा, आणि माफीचा अर्ज', [
            'पहिली अपील स्वतःच्या रिटर्नमधील उत्पन्नावरचा कर भरला असेल तरच स्वीकारली जाते (कलम 358(6)(a)); रिटर्न नसेल तर देय आगाऊ कराइतकी रक्कम, ज्यातून आयुक्त (अपील) सूट देऊ शकतात (कलम 358(7)).',
            'कलम 440 नुसार अपीलऐवजी दंडमाफीचा अर्ज करता येतो (वित्त अधिनियम, 2026 ने कलम 440 बदलले). अर्ज नाकारला तर अर्जापासून नकारापर्यंतचे दिवस तीस दिवसांत धरले जात नाहीत (कलम 358(4)); मंजूर झाला तर अपील करता येत नाही. हा निर्णय चार्टर्ड अकाउंटंटसोबत घ्या.',
        ]),
        ('दुरुस्ती की अपील?', [
            'दुरुस्ती (rectification) (कलम 287, जुने 154) नोंदीवरची स्पष्ट चूक सुधारते, जसे सुटलेले TDS क्रेडिट. शुल्क नाही, आणि आदेश झालेल्या आर्थिक वर्षाच्या शेवटापासून चार वर्षांपर्यंत मागता येते (कलम 287(8)).',
            'अपील मतभेदासाठी असते. आमच्या समजुतीनुसार दुरुस्ती मागितल्याने अपीलची मुदत थांबत नाही, म्हणून गरज असल्यास वेळेत अपीलही करा.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Where does the appeal go?':
        'अपील कुठे जाईल?',
    'Commissioner (Appeals)':
        'आयुक्त (अपील)',
    'Appellate Tribunal':
        'अपील न्यायाधिकरण',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'करनिर्धारण अधिकाऱ्याच्या (Assessing Officer) आदेशावर पहिली अपील आयुक्त (अपील) किंवा सहआयुक्त (अपील) यांच्याकडे जाते. त्यांच्या आदेशावर अपील अपील न्यायाधिकरणाकडे (Appellate Tribunal) जाते.',
    'What is the order?':
        'आदेश कोणत्या प्रकारचा आहे?',
    'Assessment or reassessment':
        'करनिर्धारण किंवा फेरनिर्धारण',
    'Penalty order':
        'दंडाचा आदेश',
    'Intimation that changed your return':
        'तुमचे रिटर्न बदलणारी सूचना',
    'Rectification order':
        'दुरुस्तीचा (rectification) आदेश',
    'TDS or TCS order':
        'TDS किंवा TCS चा आदेश',
    'Other order':
        'इतर आदेश',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्त (अपील) यांच्याकडील अपीलसाठी वापरले जाते',
    'Date you received it':
        'तुम्हाला मिळाल्याची तारीख',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'करनिर्धारण किंवा दंडासाठी, मागणी नोटीस (notice of demand) मिळाल्याची तारीख; इतर आदेशासाठी, आदेश मिळाल्याची तारीख',
    'Check as on':
        'या तारखेला तपासा',
    'Blank is today':
        'रिकामे ठेवल्यास आजची तारीख',
    'Fee':
        'शुल्क',
    'Total income in the order':
        'आदेशातील एकूण उत्पन्न',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'करनिर्धारण अधिकाऱ्याने काढल्याप्रमाणे. अपील एकूण उत्पन्नाबद्दल नसेल तर रिकामे ठेवा',
    'Tax to pay before a first appeal':
        'पहिल्या अपीलपूर्वी भरायचा कर',
    'Did you file a return for that year?':
        'त्या वर्षाचे रिटर्न भरले होते का?',
    'Tax due on the income in your return':
        'तुमच्या रिटर्नमधील उत्पन्नावर देय कर',
    'Tax on the income you returned, before TDS and other payments':
        'तुम्ही दाखवलेल्या उत्पन्नावरील कर, TDS व इतर भरण्यांपूर्वी',
    'Tax already paid for that year':
        'त्या वर्षासाठी आधीच भरलेला कर',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, आगाऊ कर आणि स्वयंनिर्धारण कर',
    'Waiver application (section 440)':
        'माफीचा अर्ज (कलम 440)',
    'Date you applied for the waiver':
        'माफीसाठी अर्ज केल्याची तारीख',
    'Date the rejection reached you':
        'नकार मिळाल्याची तारीख',
    'Blank if there is no decision yet':
        'अजून निर्णय झाला नसेल तर रिकामे ठेवा',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'फक्त करनिर्धारण अधिकाऱ्याकडे दंडमाफीचा अर्ज केला असेल तर',
    'Your appeal':
        'तुमची अपील',
    'Enter the date you received the order.':
        'आदेश मिळाल्याची तारीख भरा.',
    'Check the dates.':
        'तारखा तपासा.',
    'Enter the date you applied for the waiver as well.':
        'माफीच्या अर्जाची तारीखही भरा.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तारखा तपासा: माफीचा अर्ज आदेशानंतर येतो, आणि नकार अर्जानंतर.',
    'Amounts can’t be below zero.':
        'रक्कम शून्यापेक्षा कमी असू शकत नाही.',
    'Appeal not about total income':
        'अपील एकूण उत्पन्नाबद्दल नाही',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'तुमचा माफीचा अर्ज तीस दिवस संपल्यानंतर केला, त्यामुळे कोणताही काळ वगळला जात नाही.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'कलम 440 चा माफीचा अर्ज फक्त करनिर्धारण किंवा दंडाच्या आदेशावर वेळ थांबवतो, म्हणून त्याच्या तारखा इथे घेतल्या नाहीत.',
    'Time paused while your waiver application is pending':
        'माफीचा अर्ज प्रलंबित असेपर्यंत वेळ थांबलेली आहे',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'अर्ज नाकारला गेला तर नकार मिळाल्याच्या दुसऱ्या दिवसापासून उरलेले दिवस पुन्हा मोजले जातील (कलम 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फायलिंग पोर्टलवर आयुक्त (अपील) यांच्याकडे Form 35 / 99 भरा.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'अपील न्यायाधिकरणाकडे Form 36 / 115 भरा.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'विलंब माफीच्या विनंतीसह तुम्ही अजूनही अपील करू शकता. पुरेसे कारण असेल तरच ती स्वीकारली जाते (कलम 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'विलंब माफीच्या विनंतीसह तुम्ही अजूनही अपील करू शकता. पुरेसे कारण असेल तरच ती स्वीकारली जाते (कलम 362(5)).',
    'Appeal to':
        'अपील कोणाकडे',
    'Form':
        'फॉर्म',
    'Time limit':
        'मुदत',
    '30 days, section 358(3)':
        '30 दिवस, कलम 358(3)',
    'Two months, section 362(3)':
        'दोन महिने, कलम 362(3)',
    'Days left once the rejection reaches you':
        'नकार मिळाल्यानंतर उरलेले दिवस',
    'Last date':
        'शेवटची तारीख',
    'Days left':
        'उरलेले दिवस',
    'Days late':
        'उशिराचे दिवस',
    'Waiver application days left out (section 358(4))':
        'माफीच्या अर्जाचे वगळलेले दिवस (कलम 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'माफीच्या अर्जाची शेवटची तारीख (कलम 440(2))',
    'Appeal fee':
        'अपील शुल्क',
    'Pay before filing (section 358(6))':
        'अपीलपूर्वी भरा (कलम 358(6))',
    'Advance tax due':
        'देय आगाऊ कर',
    'Rectification open until (section 287(8))':
        'दुरुस्ती या तारखेपर्यंत खुली (कलम 287(8))',
    'Form 35 / 99':
        'फॉर्म 35 / 99',
    'Form 36 / 115':
        'फॉर्म 36 / 115',
    'As you entered':
        'तुम्ही भरल्याप्रमाणे',
    'Less tax already paid':
        'वजा: आधीच भरलेला कर',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, आगाऊ आणि स्वयंनिर्धारण कर',
    'Pay before filing':
        'अपीलपूर्वी भरा',
    'Not less than zero':
        'शून्यापेक्षा कमी नाही',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'तुम्ही रिटर्न भरले नाही, म्हणून अपीलपूर्वी त्या वर्षाच्या देय आगाऊ कराइतकी रक्कम भरा, किंवा आयुक्त (अपील) यांच्याकडे सूट मागा (कलम 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'दुरुस्ती नोंदीवर स्पष्ट दिसणाऱ्या चुकीसाठी असते, आणि चार वर्षे आदेश ज्या आर्थिक वर्षात झाला त्याच्या शेवटापासून मोजली जातात: वरची तारीख ते वर्ष म्हणजे आदेश मिळाल्याचे वर्ष धरते.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'तीस दिवस किंवा दोन महिने आदेश मिळाल्याच्या दुसऱ्या दिवसापासून मोजले आहेत. शेवटचा दिवस रविवार किंवा सुट्टी असेल तर त्याआधी अपील करा.',
    'Before you file':
        'अपील करण्यापूर्वी',
    'Keep the order, the notice of demand and the date each reached you.':
        'आदेश, मागणी नोटीस आणि प्रत्येक मिळाल्याची तारीख जपून ठेवा.',
    'Pay the tax on your own return first, and keep the challan.':
        'आधी स्वतःच्या रिटर्नचा कर भरा आणि चलन ठेवा.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्त (अपील) यांचा आदेश आणि तुमची Form 35 / 99 ची अपील ठेवा.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'अपीलची कारणे (grounds of appeal) लिहा: ज्या मुद्द्याशी असहमत आहात, प्रत्येक वेगळ्या ओळीत.',
    'Value':
        'मूल्य',
    'Notice explainer':
        'नोटीस समजून घ्या',
    'Revised return checker':
        'सुधारित रिटर्न तपासणी',
    'Intimation checker':
        'सूचना (intimation) तपासणी',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलची शेवटची तारीख: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलची मुदत $1$2$3 रोजी संपली'),
    ('^(\\d+) days?$',
     '$1 दिवस'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'एकूण उत्पन्न $1 पर्यंत'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'एकूण उत्पन्न $1 पेक्षा जास्त'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'एकूण उत्पन्नाच्या $1, कमाल $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'एकूण उत्पन्नाच्या $1, पुढच्या पूर्ण रुपयापर्यंत'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'न्यायाधिकरणाकडे मागणीला स्थगिती (stay of demand) मागण्यासाठी आणखी $1 लागतात (कलम 362(8)). कलम 358(6) नुसार अपीलपूर्वी स्वतःच्या रिटर्नचा कर भरावा लागतो: तो पहिल्या अपीलच्या वेळी भरला गेला.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 शुल्क भरा आणि ई-फायलिंग पोर्टलवर Form 35 / 99 भरा.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 शुल्क भरा आणि न्यायाधिकरणाकडे Form 36 / 115 भरा.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'नोटीस वेळेत आली का?'})
# ---- END round-64 tax-time-limits-checker
