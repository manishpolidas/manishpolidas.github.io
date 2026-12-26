"""kok page kok/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    title='पर्यायी किमान कर (AMT) कॅल्क्युलेटर: फर्म, LLP आनी हेरां खातीर' + " | " + C.SITE_NAME,
    desc='कलम 206(2) प्रमाण 2026-27 चो पर्यायी किमान कर: समायोजीत एकूण उत्पन्न, साद्या कराकडेन तुळा, आनी फुडें व्हरपाचें क्रेडिट.',
    blurb='फायद्यार कपात घेवपी फर्म, LLP, सहकारी संस्था वा व्यक्ती खातीर: पर्यायी किमान कर, तो साद्या करापरस चड आसा काय, आनी फुडें वचपी क्रेडिट.',
    h1='पर्यायी किमान कर (AMT) कॅल्क्युलेटर',
    lede='फायद्यार कपात घेवपी फर्म, LLP, सहकारी संस्था वा व्यक्तीक समायोजीत एकूण उत्पन्नाचो उणो उणो {rate} कर भरचो पडटा. वर्साचे आंकडे भरात आनी पळयात AMT तुमच्या साद्या करापरस चड आसा काय, आनी कितलें क्रेडिट उरता.'.format(**R),
    small='कर वर्स 2026-27, रावपी, सगळें उत्पन्न सादे दरांचेर (विशेश दराचो भांडवली फायदो ना), आनी खंयचेंय परदेशी कर क्रेडिट ना. सादो कर आनी AMT दोनूंतूय अधिभार (सीमांत सवलती सयत) आनी उपकर धरला, रिटर्न फॉर्मांनी धरतात तशें; चार्टर्ड अकाउंटंटाकडल्यान खात्री करात.' + ' ' + SHORT,
    secs=[
        ('हें कशें काम करता', [
            'समायोजीत एकूण उत्पन्न: एकूण उत्पन्न, तातूंत कलम 138 ते 152 (149 न्हय) चीं कपातीं जोडून, आनी कलम 46 च्या कपातींतल्यान त्या मालमत्तेक मेळटलो तो घसारो वजा करून (कलम 206(2)(b)(i)).',
            'AMT: समायोजीत एकूण उत्पन्नाचो {rate}; सहकारी संस्थे खातीर {coop}, आनी फकत रुपांतरीत जावपी परकी चलनांत कमयपी IFSC युनिटा खातीर {ifsc}. साद्या करा भशेन अधिभार आनी उपकर जोडटात.'.format(**R),
            'खंयचो कर भरतात: सादो कर AMT परस उणो जाल्यार तुमी AMT भरतात (कलम 206(2)(a)).',
            'क्रेडिट: साद्या करापरस चड भरिल्लो AMT क्रेडिट जाता. मागीर खंयच्याय वर्सा, जेन्ना सादो कर AMT परस चड आसता, त्या फरका मेरेन तो वळतो जाता, चडांत चड {yrs} कर वर्सां. ताचेर व्याज मेळना.'.format(**R),
        ]),
        ('हें कोणाक लागू जायना', [
            'जो कलम 138 ते 152 (149 सोडून) वा कलम 46 खाला खंयचीच कपात घेना.',
            'नवी कर पद्दत (कलम 202), आनी कलम 203 वा 204 चो दर वेंचिल्ली सहकारी संस्था (हो कॅल्क्युलेटर संस्थेक सादे दरांचेर धरता).',
            'जाचें समायोजीत एकूण उत्पन्न {free} मेरेन आसा अशी व्यक्ती वा HUF.'.format(**R),
            'कंपनी: तांकां हाचे बदला बुक प्रॉफिटाचेर किमान पर्यायी कर (MAT) लागता (कलम 206(1)).',
        ]),
        ('प्रस्न', [
            'LLP AMT कित्याक भरतली? स्टार्टअप कपात (कलम 140) घेवपी LLP चो सादो कर AMT परस खूब सकयल वचूं येता. तेन्ना ती AMT भरता, आनी चड भरिल्ली रक्कम उपरांत क्रेडिट म्हूण परत उपयोगाक येता.',
            'अहवाल जाय काय? हय: थारायल्ले तारखे आदीं Form No. 67 (नेम 138) हातूंत अकाउंटंटाचो अहवाल (कलम 206(2)(j)).',
            'जे वर्सा AMT लागू ना, ते वर्सा पोरनें क्रेडिट वापरूं येता काय? हय, साद्या करांतल्यान AMT वजा केल्या उपरांत उरता तितलें मेरेन (कलम 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'कोण भरता',
    'You are':
        'तुमी आसात',
    'An individual':
        'व्यक्ती',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फर्म वा LLP',
    'A co-operative society':
        'सहकारी संस्था',
    'Tax regime':
        'कर पद्दत',
    'Old regime':
        'पोरनी पद्दत',
    'New regime':
        'नवी पद्दत',
    'Individuals and HUFs only':
        'फकत व्यक्ती आनी HUF',
    'Age on 31 March 2027':
        '31 मार्च 2027 दिसा पिराय',
    'Individuals only':
        'फकत व्यक्ती',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'तुमी IFSC तलें अशें युनिट आसात काय जें फकत रुपांतरीत जावपी परकी चलनांत कमयता?',
    'Tax year 2026-27':
        'कर वर्स 2026-27',
    'Total income':
        'एकूण उत्पन्न',
    'After all deductions':
        'सगळ्या कपाती उपरांत',
    'Deductions under sections 138 to 152':
        'कलम 138 ते 152 खालचीं कपातीं',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप, पायाभूत सुविधा आनी फायद्याचेर हेर कपातीं (पोरनें 80-IA ते 80RRB), कलम 149 न्हय',
    'Section 46 deduction':
        'कलम 46 ची कपात',
    'Capital spending of a specified business (old 35AD)':
        'थारायल्ल्या वेवसायाचो भांडवली खर्च (पोरनें 35AD)',
    'Depreciation those assets would have got':
        'त्या मालमत्तेक मेळटलो तो घसारो',
    'Under section 33':
        'कलम 33 प्रमाण',
    'AMT credit from earlier years':
        'आदल्या वर्सांचें AMT क्रेडिट',
    'AMT credit brought forward':
        'फुडें हाडिल्लें AMT क्रेडिट',
    'Your alternate minimum tax':
        'तुमचो पर्यायी किमान कर',
    'Enter your total income and the deductions you claimed.':
        'तुमचें एकूण उत्पन्न आनी घेतिल्लीं कपातीं भरात.',
    'Firm, company or sole proprietor: tax compared':
        'फर्म, कंपनी वा एकलो मालक: कराची तुळा',
    'Tax saved by the section 46 write-off':
        'कलम 46 च्या पुराय कपातीन कर बचत',
    'Work out your advance tax':
        'तुमचो आगाऊ कर काडात',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'तुमी कलम 138 ते 152 (149 सोडून) वा कलम 46 खाला कपात घेतल्यारूच AMT लागू जाता (कलम 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नव्या कर पद्दतींत AMT लागू जायना (कलम 206(2)(d)(ii)).',
    'Adjusted total income':
        'समायोजीत एकूण उत्पन्न',
    'Regular tax':
        'सादो कर',
    'Tax payable':
        'भरपाचो कर',
    'AMT credit made this year':
        'ह्या वर्सा जाल्लें AMT क्रेडिट',
    'AMT credit set off this year':
        'ह्या वर्सा वळतें केल्लें AMT क्रेडिट',
    'AMT credit carried forward':
        'फुडें व्हेल्लें AMT क्रेडिट',
    'As you entered':
        'तुमी भरिल्ले प्रमाण',
    'Add: deductions under sections 138 to 152':
        'जोडात: कलम 138 ते 152 चीं कपातीं',
    'Section 206(2)(b)(i)(I)':
        'कलम 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'जोडात: कलम 46 ची कपात, घसारो वजा करून',
    'Section 206(2)(b)(i)':
        'कलम 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'सादो कर, अधिभार आनी उपकरा सयत',
    'On total income':
        'एकूण उत्पन्नाचेर',
    'AMT, with surcharge and cess':
        'AMT, अधिभार आनी उपकरा सयत',
    'Less: AMT credit set off':
        'वजा: वळतें केल्लें AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'साद्या करांतल्यान AMT वजा केल्या उपरांत उरता तितलें मेरेन, कलम 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, कलम 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'थारायल्ले तारखे आदीं Form No. 67 (नेम 138) हातूंत अकाउंटंटाचो अहवाल जाय (कलम 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ह्या वर्सा खंयचेंच क्रेडिट वळतें करूंक जायना: सादो कर AMT परस चड ना.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'सादो कर पोरन्या पद्दतींत, स्लॅब दरांचेर काडला.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिटाचेर व्याज मेळना (कलम 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तुमी पर्यायी किमान कर भरतात: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तुमी सादो कर भरतात: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'हो तुमच्या $2 च्या साद्या करापरस $1 चड. हें $3 मुखावेल्या वर्सां खातीर क्रेडिट, जेन्ना सादो कर AMT परस चड आसता, चडांत चड $4 कर वर्सां.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT लागू जायना: तुमचें समायोजीत एकूण उत्पन्न $1 परस चड ना (कलम 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 चो सादो कर $2 च्या AMT परस उणो ना, देखून AMT भरपाक ना.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 दरान AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजीत एकूण उत्पन्नाचो $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
