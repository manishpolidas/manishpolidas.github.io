"""mr page mr/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='पर्यायी किमान कर (AMT) कॅल्क्युलेटर',
    title='पर्यायी किमान कर (AMT) कॅल्क्युलेटर: फर्म, LLP आणि इतरांसाठी' + " | " + C.SITE_NAME,
    desc='कलम 206(2) नुसार 2026-27 चा पर्यायी किमान कर: समायोजित एकूण उत्पन्न, नियमित कराशी तुलना आणि पुढे नेले जाणारे क्रेडिट.',
    blurb='नफ्यावर वजावट घेणाऱ्या फर्म, LLP, सहकारी संस्था किंवा व्यक्तीसाठी: पर्यायी किमान कर, तो नियमित करापेक्षा जास्त आहे का, आणि पुढे जाणारे क्रेडिट.',
    h1='पर्यायी किमान कर (AMT) कॅल्क्युलेटर',
    lede='नफ्यावर वजावट घेणाऱ्या फर्म, LLP, सहकारी संस्था किंवा व्यक्तीला समायोजित एकूण उत्पन्नाच्या किमान {rate} कर भरावा लागतो. वर्षाचे आकडे भरा आणि पाहा की AMT तुमच्या नियमित करापेक्षा जास्त आहे का, आणि किती क्रेडिट उरते.'.format(**R),
    small='कर वर्ष 2026-27, निवासी, सर्व उत्पन्न सामान्य दरांवर (विशेष दराचा भांडवली नफा नाही), आणि परदेशी कर क्रेडिट नाही. नियमित कर आणि AMT दोन्हींमध्ये अधिभार (सीमांत सवलतीसह) आणि उपकर धरला आहे, जसा रिटर्न फॉर्ममध्ये धरला जात आला आहे; चार्टर्ड अकाउंटंटकडून खात्री करून घ्या.' + ' ' + SHORT,
    secs=[
        ('हे कसे काम करते', [
            'समायोजित एकूण उत्पन्न: एकूण उत्पन्न, त्यात कलम 138 ते 152 (149 नाही) च्या वजावटी मिळवून, आणि कलम 46 च्या वजावटीतून त्या मालमत्तेला मिळाला असता तो घसारा वजा करून (कलम 206(2)(b)(i)).',
            'AMT: समायोजित एकूण उत्पन्नाच्या {rate}; सहकारी संस्थेसाठी {coop}, आणि फक्त परिवर्तनीय परकीय चलनात कमावणाऱ्या IFSC युनिटसाठी {ifsc}. नियमित कराप्रमाणेच अधिभार आणि उपकर जोडले जातात.'.format(**R),
            'कोणता कर भरायचा: नियमित कर AMT पेक्षा कमी असेल तर तुम्ही AMT भरता (कलम 206(2)(a)).',
            'क्रेडिट: नियमित करापेक्षा जास्त भरलेला AMT क्रेडिट बनतो. नंतरच्या एखाद्या वर्षी, जेव्हा नियमित कर AMT पेक्षा जास्त असेल, त्या फरकापर्यंत तो वळता होतो, जास्तीत जास्त {yrs} कर वर्षे. त्यावर व्याज मिळत नाही.'.format(**R),
        ]),
        ('हे कोणाला लागू होत नाही', [
            'जो कलम 138 ते 152 (149 वगळून) किंवा कलम 46 खाली कोणतीही वजावट घेत नाही.',
            'नवी कर प्रणाली (कलम 202), आणि कलम 203 किंवा 204 चा दर निवडलेली सहकारी संस्था (हा कॅल्क्युलेटर संस्थेला सामान्य दरांवर धरतो).',
            'ज्या व्यक्तीचे किंवा HUF चे समायोजित एकूण उत्पन्न {free} पर्यंत आहे.'.format(**R),
            'कंपन्या: त्यांना याऐवजी बुक प्रॉफिटवर किमान पर्यायी कर (MAT) लागतो (कलम 206(1)).',
        ]),
        ('प्रश्न', [
            'LLP AMT का भरेल? स्टार्टअप वजावट (कलम 140) घेणाऱ्या LLP चा नियमित कर AMT पेक्षा खूप खाली जाऊ शकतो. तेव्हा ती AMT भरते, आणि जास्तीची रक्कम नंतर क्रेडिट म्हणून परत उपयोगी पडते.',
            'अहवाल लागतो का? हो: देय तारखेपूर्वी Form No. 67 (नियम 138) मध्ये अकाउंटंटचा अहवाल (कलम 206(2)(j)).',
            'ज्या वर्षी AMT लागू नाही, त्या वर्षी जुने क्रेडिट वापरता येते का? हो, नियमित करातून AMT वजा केल्यावर जे उरते तेवढ्यापर्यंत (कलम 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'कर कोण भरतो',
    'You are':
        'तुम्ही आहात',
    'An individual':
        'व्यक्ती',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फर्म किंवा LLP',
    'A co-operative society':
        'सहकारी संस्था',
    'Tax regime':
        'कर प्रणाली',
    'Old regime':
        'जुनी प्रणाली',
    'New regime':
        'नवी प्रणाली',
    'Individuals and HUFs only':
        'फक्त व्यक्ती आणि HUF',
    'Age on 31 March 2027':
        '31 मार्च 2027 रोजी वय',
    'Individuals only':
        'फक्त व्यक्ती',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'तुम्ही IFSC मधील असे युनिट आहात का जे फक्त परिवर्तनीय परकीय चलनात कमावते?',
    'Tax year 2026-27':
        'कर वर्ष 2026-27',
    'Total income':
        'एकूण उत्पन्न',
    'After all deductions':
        'सर्व वजावटींनंतर',
    'Deductions under sections 138 to 152':
        'कलम 138 ते 152 खालील वजावटी',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप, पायाभूत सुविधा आणि नफ्यावरील इतर वजावटी (जुने 80-IA ते 80RRB), कलम 149 नाही',
    'Section 46 deduction':
        'कलम 46 ची वजावट',
    'Capital spending of a specified business (old 35AD)':
        'विनिर्दिष्ट व्यवसायाचा भांडवली खर्च (जुने 35AD)',
    'Depreciation those assets would have got':
        'त्या मालमत्तेला मिळाला असता तो घसारा',
    'Under section 33':
        'कलम 33 नुसार',
    'AMT credit from earlier years':
        'मागील वर्षांचे AMT क्रेडिट',
    'AMT credit brought forward':
        'पुढे आणलेले AMT क्रेडिट',
    'Your alternate minimum tax':
        'तुमचा पर्यायी किमान कर',
    'Enter your total income and the deductions you claimed.':
        'तुमचे एकूण उत्पन्न आणि घेतलेल्या वजावटी भरा.',
    'Firm, company or sole proprietor: tax compared':
        'फर्म, कंपनी की एकल मालकी: कराची तुलना',
    'Tax saved by the section 46 write-off':
        'कलम 46 च्या पूर्ण वजावटीने कर बचत',
    'Work out your advance tax':
        'तुमचा आगाऊ कर काढा',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'तुम्ही कलम 138 ते 152 (149 वगळून) किंवा कलम 46 खाली वजावट घेतली तरच AMT लागू होतो (कलम 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नव्या कर प्रणालीत AMT लागू होत नाही (कलम 206(2)(d)(ii)).',
    'Adjusted total income':
        'समायोजित एकूण उत्पन्न',
    'Regular tax':
        'नियमित कर',
    'Tax payable':
        'देय कर',
    'AMT credit made this year':
        'या वर्षी तयार झालेले AMT क्रेडिट',
    'AMT credit set off this year':
        'या वर्षी वळते केलेले AMT क्रेडिट',
    'AMT credit carried forward':
        'पुढे नेलेले AMT क्रेडिट',
    'As you entered':
        'तुम्ही भरल्याप्रमाणे',
    'Add: deductions under sections 138 to 152':
        'मिळवा: कलम 138 ते 152 च्या वजावटी',
    'Section 206(2)(b)(i)(I)':
        'कलम 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'मिळवा: कलम 46 ची वजावट, घसारा वजा करून',
    'Section 206(2)(b)(i)':
        'कलम 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'नियमित कर, अधिभार आणि उपकरासह',
    'On total income':
        'एकूण उत्पन्नावर',
    'AMT, with surcharge and cess':
        'AMT, अधिभार आणि उपकरासह',
    'Less: AMT credit set off':
        'वजा: वळते केलेले AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'नियमित करातून AMT वजा केल्यावर उरते तेवढ्यापर्यंत, कलम 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, कलम 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'देय तारखेपूर्वी Form No. 67 (नियम 138) मध्ये अकाउंटंटचा अहवाल लागेल (कलम 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'या वर्षी कोणतेही क्रेडिट वळते करता येत नाही: नियमित कर AMT पेक्षा जास्त नाही.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'नियमित कर जुन्या प्रणालीत, स्लॅब दरांवर काढला आहे.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिटवर व्याज मिळत नाही (कलम 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तुम्ही पर्यायी किमान कर भरता: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तुम्ही नियमित कर भरता: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'हा तुमच्या $2 नियमित करापेक्षा $1 जास्त आहे. हे $3 पुढील वर्षांसाठी क्रेडिट आहे, जेव्हा नियमित कर AMT पेक्षा जास्त असेल, जास्तीत जास्त $4 कर वर्षे.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT लागू नाही: तुमचे समायोजित एकूण उत्पन्न $1 पेक्षा जास्त नाही (कलम 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 चा नियमित कर $2 च्या AMT पेक्षा कमी नाही, म्हणून AMT देय नाही.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 दराने AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजित एकूण उत्पन्नाच्या $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
