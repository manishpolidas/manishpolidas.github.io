"""kok page kok/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अपीलाची निमाणी तारीख आनी शुल्क',
    title='आयकर अपीलाची निमाणी तारीख आनी शुल्क: आयुक्त (अपील) आनी न्यायाधिकरण' + " | " + C.SITE_NAME,
    desc='आयकर आदेशा आड अपीलाची निमाणी तारीख, शुल्क, फॉर्म (Form 35 / 99 वा Form 36 / 115) आनी आदीं भरपाचो कर, कलम 358 आनी 362 प्रमाण.',
    blurb='आयकर आदेशा आड अपीलाची निमाणी तारीख, शुल्क, फॉर्म, आनी अपीला आदीं भरपाचो कर.',
    h1='अपीलाची निमाणी तारीख आनी शुल्क',
    lede='कर निर्धारण, दंड वा हेर आदेश चुकीचो दिसता? तो तुमकां मेळ्ळ्याची तारीख घालात. अपीलाची निमाणी तारीख, शुल्क, फॉर्म, पयल्या अपीला आदीं भरपाचो कर, आनी सुदारणा (rectification) सोपी जातली काय ना, तें दिसतलें.',
    small='तीस दीस आदेश मेळ्ळ्याच्या दुसऱ्या दिसासावन मेजतात, सदांच्या भशेन; सुटयेच्या दिसा पडपी निमाणो दीस फुडें व्हरिनात. हें मुदतींचें मार्गदर्शन, तुमच्या प्रकरणाचो निर्णय न्हय. ' + SHORT,
    secs=[
        ('मुदत, शुल्क आनी फॉर्म', [
            'पयली अपील: आयुक्त (अपील) वा सहआयुक्त (अपील) हांचेकडेन Form 35 / 99 चेर (नेम 167), ई-फायलिंग पोर्टलाचेर, मागणी नोटीस वा आदेश मेळ्ळ्यासावन 30 दिसां भितर (आयकर कायदो, 2025 चें कलम 358(3); पोरनें 249). शुल्क (कलम 358(2)): एकूण उत्पन्न ₹1,00,000 मेरेन ₹250, ₹2,00,000 मेरेन ₹500, ताचे वयर ₹1,000; एकूण उत्पन्नाविशीं ना जाल्यार ₹250.',
            'अपील न्यायाधिकरण: Form 36 / 115 (नेम 193), आदेश मेळ्ळ्या म्हयन्याच्या अखेरेसावन दोन म्हयन्यां भितर (कलम 362(3); पोरनें 253). शुल्क (कलम 362(6)): ₹500, ₹1,500, वा निर्धारीत उत्पन्नाच्या 1%, चडांत चड ₹10,000; हेर प्रकरणांनी ₹500. उशिरा अपील पुरत्या कारणानूच मान्य जाता (कलम 358(5), 362(5)).',
        ]),
        ('पयलीं कर भरात, आनी माफेचो अर्ज', [
            'आपल्या रिटर्नांतल्या उत्पन्नाचेर कर भरला जाल्यारूच पयली अपील मान्य जाता (कलम 358(6)(a)); रिटर्न ना जाल्यार येणें आशिल्ल्या आगाऊ करा इतली रक्कम, जातूंत आयुक्त (अपील) सूट दिवंक शकतात (कलम 358(7)).',
            'कलम 440 खाला अपीला बदला दंड माफ मागूं येता (वित्त कायदो, 2026 न कलम 440 बदलां). अर्ज नाकारलो जाल्यार अर्जासावन नकारामेरेनचे दीस तीस दिसांत मेजनात (कलम 358(4)); मान्य जालो जाल्यार अपील करूंक मेळना. हो निर्णय चार्टर्ड अकाउंटंटा वांगडा घेयात.',
        ]),
        ('सुदारणा काय अपील?', [
            'सुदारणा (rectification) (कलम 287, पोरनें 154) नोंदीचेरली स्पश्ट चूक सुदारता, देखीक सुटिल्लें TDS क्रेडिट. शुल्क ना; आदेशाच्या आर्थिक वर्साच्या अखेरेसावन चार वर्सां मेरेन मागूं येता (कलम 287(8)).',
            'अपील मतभेदाखातीर. आमच्या समजुतीप्रमाण सुदारणा मागल्यार अपीलाची मुदत थांबना, देखून गरज आसल्यार वेळार अपीलय करात.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Where does the appeal go?':
        'अपील खंय वता?',
    'Commissioner (Appeals)':
        'आयुक्त (अपील)',
    'Appellate Tribunal':
        'अपील न्यायाधिकरण',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'कर निर्धारण अधिकाऱ्याच्या (Assessing Officer) आदेशा आड पयली अपील आयुक्त (अपील) वा सहआयुक्त (अपील) हांचेकडेन वता. तांच्या आदेशा आड अपील अपील न्यायाधिकरणाकडेन वता.',
    'What is the order?':
        'आदेश खंयच्या प्रकारचो?',
    'Assessment or reassessment':
        'कर निर्धारण वा परतून निर्धारण',
    'Penalty order':
        'दंडाचो आदेश',
    'Intimation that changed your return':
        'तुमचें रिटर्न बदलपी सुचोवणी',
    'Rectification order':
        'सुदारणेचो (rectification) आदेश',
    'TDS or TCS order':
        'TDS वा TCS चो आदेश',
    'Other order':
        'हेर आदेश',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्त (अपील) हांचेकडेन अपीलाखातीर वापरतात',
    'Date you received it':
        'तुमकां मेळ्ळ्याची तारीख',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'निर्धारण वा दंडाखातीर, मागणी नोटीस (notice of demand) मेळ्ळ्याची तारीख; हेर आदेशाखातीर, आदेश मेळ्ळ्याची तारीख',
    'Check as on':
        'ह्या तारखेक तपासात',
    'Blank is today':
        'रितें दवरल्यार आयची तारीख',
    'Fee':
        'शुल्क',
    'Total income in the order':
        'आदेशांतलें एकूण उत्पन्न',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'कर निर्धारण अधिकाऱ्यान काडलां तशें. अपील एकूण उत्पन्नाविशीं ना जाल्यार रितें दवरात',
    'Tax to pay before a first appeal':
        'पयल्या अपीला आदीं भरपाचो कर',
    'Did you file a return for that year?':
        'त्या वर्साचें रिटर्न तुमी भरिल्लें?',
    'Tax due on the income in your return':
        'तुमच्या रिटर्नांतल्या उत्पन्नाचेर देवपाचो कर',
    'Tax on the income you returned, before TDS and other payments':
        'तुमी दाखयल्ल्या उत्पन्नाचेर कर, TDS आनी हेर भरण्यां आदीं',
    'Tax already paid for that year':
        'त्या वर्साखातीर आदींच भरिल्लो कर',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, आगाऊ कर आनी स्वनिर्धारण कर',
    'Waiver application (section 440)':
        'माफेचो अर्ज (कलम 440)',
    'Date you applied for the waiver':
        'माफेखातीर अर्ज केल्ली तारीख',
    'Date the rejection reached you':
        'नकार मेळ्ळ्याची तारीख',
    'Blank if there is no decision yet':
        'अजून निर्णय जावंक ना जाल्यार रितें दवरात',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'कर निर्धारण अधिकाऱ्याकडेन दंड माफेचो अर्ज केल्लो जाल्यारूच',
    'Your appeal':
        'तुमची अपील',
    'Enter the date you received the order.':
        'आदेश मेळ्ळ्याची तारीख घालात.',
    'Check the dates.':
        'तारखो तपासात.',
    'Enter the date you applied for the waiver as well.':
        'माफेच्या अर्जाची तारीखय घालात.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तारखो तपासात: माफेचो अर्ज आदेशा उपरांत येता, आनी नकार अर्जा उपरांत.',
    'Amounts can’t be below zero.':
        'रक्कम शुन्यापरस उणी आसूंक शकना.',
    'Appeal not about total income':
        'अपील एकूण उत्पन्नाविशीं न्हय',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'तुमचो माफेचो अर्ज तीस दीस सोंपले उपरांत केलो, देखून खंयचोच वेळ वगळना.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'कलम 440 चो माफेचो अर्ज फकत निर्धारण वा दंडाच्या आदेशाचेर वेळ थांबयता, देखून ताच्यो तारखो हांगा घेवंक नात.',
    'Time paused while your waiver application is pending':
        'माफेचो अर्ज प्रलंबित आसा तितलो वेळ थांबला',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'अर्ज नाकारलो जाल्यार, नकार मेळ्ळ्याच्या दुसऱ्या दिसासावन उरिल्ले दीस परत मेजतले (कलम 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फायलिंग पोर्टलाचेर आयुक्त (अपील) हांचेकडेन Form 35 / 99 भरात.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'अपील न्यायाधिकरणाकडेन Form 36 / 115 भरात.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'उशीर माफ करपाच्या विनंतीवांगडा तुमी अजूनय अपील करूंक शकतात. पुरतें कारण आसल्यारूच ती मान्य जाता (कलम 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'उशीर माफ करपाच्या विनंतीवांगडा तुमी अजूनय अपील करूंक शकतात. पुरतें कारण आसल्यारूच ती मान्य जाता (कलम 362(5)).',
    'Appeal to':
        'अपील कोणाकडेन',
    'Form':
        'फॉर्म',
    'Time limit':
        'मुदत',
    '30 days, section 358(3)':
        '30 दीस, कलम 358(3)',
    'Two months, section 362(3)':
        'दोन म्हयने, कलम 362(3)',
    'Days left once the rejection reaches you':
        'नकार मेळ्ळ्या उपरांत उरिल्ले दीस',
    'Last date':
        'निमाणी तारीख',
    'Days left':
        'उरिल्ले दीस',
    'Days late':
        'उशीराचे दीस',
    'Waiver application days left out (section 358(4))':
        'माफेच्या अर्जाचे वगळिल्ले दीस (कलम 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'माफेच्या अर्जाची निमाणी तारीख (कलम 440(2))',
    'Appeal fee':
        'अपील शुल्क',
    'Pay before filing (section 358(6))':
        'अपीला आदीं भरात (कलम 358(6))',
    'Advance tax due':
        'येणें आशिल्लो आगाऊ कर',
    'Rectification open until (section 287(8))':
        'सुदारणा ह्या तारखेमेरेन उकती (कलम 287(8))',
    'Form 35 / 99':
        'फॉर्म 35 / 99',
    'Form 36 / 115':
        'फॉर्म 36 / 115',
    'As you entered':
        'तुमी घाल्ला तशें',
    'Less tax already paid':
        'वजा: आदींच भरिल्लो कर',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, आगाऊ आनी स्वनिर्धारण कर',
    'Pay before filing':
        'अपीला आदीं भरात',
    'Not less than zero':
        'शुन्यापरस उणें ना',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'तुमी रिटर्न भरूंक ना, देखून अपीला आदीं त्या वर्साच्या येणें आशिल्ल्या आगाऊ करा इतली रक्कम भरात, वा आयुक्त (अपील) हांचेकडेन सूट मागात (कलम 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'सुदारणा नोंदीचेर स्पश्ट दिसपी चुकीखातीर आसता, आनी चार वर्सां आदेश जाल्ल्या आर्थिक वर्साच्या अखेरेसावन मेजतात: वयली तारीख तें वर्स आदेश मेळ्ळें तें वर्स मानता.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'तीस दीस वा दोन म्हयने आदेश मेळ्ळ्याच्या दुसऱ्या दिसासावन मेजल्यात. निमाणो दीस आयतार वा सुटी आसल्यार, ताचे आदींच अपील करात.',
    'Before you file':
        'अपील करचे आदीं',
    'Keep the order, the notice of demand and the date each reached you.':
        'आदेश, मागणी नोटीस आनी दरेक मेळ्ळ्याची तारीख सांबाळून दवरात.',
    'Pay the tax on your own return first, and keep the challan.':
        'पयलीं आपल्या रिटर्नाचो कर भरात, आनी चलन दवरात.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्त (अपील) हांचो आदेश आनी तुमची Form 35 / 99 ची अपील दवरात.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'अपीलाचीं कारणां (grounds of appeal) बरयात: जे मुद्दे तुमकां मान्य नात, दरेक वेगळ्या वळींत.',
    'Value':
        'मोल',
    'Notice explainer':
        'नोटीस समजून घेयात',
    'Revised return checker':
        'सुदारिल्लें रिटर्न तपासणी',
    'Intimation checker':
        'सुचोवणी (intimation) तपासणी',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलाची निमाणी तारीख: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलाची मुदत $1$2$3 दिसा सोंपली'),
    ('^(\\d+) days?$',
     '$1 दीस'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'एकूण उत्पन्न $1 मेरेन'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'एकूण उत्पन्न $1 परस चड'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'एकूण उत्पन्नाच्या $1, चडांत चड $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'एकूण उत्पन्नाच्या $1, फुडल्या पुराय रुपयामेरेन'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'न्यायाधिकरणाकडेन मागणेक स्थगिती (stay of demand) मागपाक आनीक $1 लागतात (कलम 362(8)). कलम 358(6) प्रमाण अपीला आदीं आपल्या रिटर्नाचो कर भरचो पडटा: तो पयल्या अपीलाच्या वेळार भरला.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 शुल्क भरात आनी ई-फायलिंग पोर्टलाचेर Form 35 / 99 भरात.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 शुल्क भरात आनी न्यायाधिकरणाकडेन Form 36 / 115 भरात.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'नोटीस वेळार आयली काय?'})
# ---- END round-64 tax-time-limits-checker
