"""hi page hi/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='वैकल्पिक न्यूनतम कर (AMT) कैलकुलेटर',
    title='वैकल्पिक न्यूनतम कर (AMT) कैलकुलेटर: फ़र्म, LLP और दूसरों के लिए' + " | " + C.SITE_NAME,
    desc='धारा 206(2) के तहत 2026-27 का वैकल्पिक न्यूनतम कर: समायोजित कुल आय, सामान्य कर से तुलना, और आगे ले जाया जाने वाला क्रेडिट।',
    blurb='मुनाफ़े पर कटौती लेने वाली फ़र्म, LLP, सहकारी समिति या व्यक्ति के लिए: वैकल्पिक न्यूनतम कर, क्या यह सामान्य कर से ज़्यादा है, और आगे जाने वाला क्रेडिट।',
    h1='वैकल्पिक न्यूनतम कर (AMT) कैलकुलेटर',
    lede='मुनाफ़े पर कटौती लेने वाली फ़र्म, LLP, सहकारी समिति या व्यक्ति को अपनी समायोजित कुल आय का कम से कम {rate} कर देना होता है। साल के आँकड़े डालें और देखें कि AMT आपके सामान्य कर से ज़्यादा है या नहीं, और कितना क्रेडिट बचता है।'.format(**R),
    small='कर वर्ष 2026-27, निवासी, सारी आय सामान्य दरों पर (विशेष दर वाले पूँजीगत लाभ नहीं), और कोई विदेशी कर क्रेडिट नहीं। सामान्य कर और AMT दोनों में सरचार्ज (सीमांत राहत के साथ) और सेस शामिल है, जैसा रिटर्न फ़ॉर्म में होता आया है; चार्टर्ड अकाउंटेंट से पुष्टि करें।' + ' ' + SHORT,
    secs=[
        ('यह कैसे काम करता है', [
            'समायोजित कुल आय: कुल आय, उसमें धारा 138 से 152 (149 नहीं) की कटौतियाँ जोड़कर, और धारा 46 की कटौती में से वह मूल्यह्रास घटाकर जो उन एसेट को मिलता (धारा 206(2)(b)(i))।',
            'AMT: समायोजित कुल आय का {rate}; सहकारी समिति के लिए {coop}, और सिर्फ़ परिवर्तनीय विदेशी मुद्रा में कमाने वाली IFSC इकाई के लिए {ifsc}। सामान्य कर की तरह सरचार्ज और सेस जुड़ते हैं।'.format(**R),
            'आप कौन-सा कर देते हैं: अगर सामान्य कर AMT से कम है, तो आप AMT देते हैं (धारा 206(2)(a))।',
            'क्रेडिट: सामान्य कर से ज़्यादा दिया गया AMT क्रेडिट बनता है। बाद के किसी साल में, जब सामान्य कर AMT से ज़्यादा हो, उस अंतर तक इसकी भरपाई होती है, ज़्यादा से ज़्यादा {yrs} कर वर्षों तक। इस पर ब्याज नहीं मिलता।'.format(**R),
        ]),
        ('यह किस पर लागू नहीं होता', [
            'जो धारा 138 से 152 (149 के अलावा) या धारा 46 के तहत कोई कटौती नहीं लेता।',
            'नई कर व्यवस्था (धारा 202), और धारा 203 या 204 की दर चुनने वाली सहकारी समिति (यह कैलकुलेटर समिति को उसकी सामान्य दरों पर लेता है)।',
            'वह व्यक्ति या HUF जिसकी समायोजित कुल आय {free} तक है।'.format(**R),
            'कंपनियाँ: उन पर इसकी जगह बुक प्रॉफ़िट पर न्यूनतम वैकल्पिक कर (MAT) लगता है (धारा 206(1))।',
        ]),
        ('सवाल', [
            'LLP AMT क्यों देगी? स्टार्टअप कटौती (धारा 140) लेने वाली LLP का सामान्य कर AMT से काफ़ी नीचे जा सकता है। तब वह AMT देती है, और ज़्यादा दी गई रक़म बाद में क्रेडिट के रूप में वापस काम आती है।',
            'क्या रिपोर्ट चाहिए? हाँ: नियत तारीख़ से पहले Form No. 67 (नियम 138) में अकाउंटेंट की रिपोर्ट (धारा 206(2)(j))।',
            'जिस साल AMT लागू न हो, क्या उसमें पुराना क्रेडिट इस्तेमाल हो सकता है? हाँ, सामान्य कर में से AMT घटाने पर जो बचे, उस तक (धारा 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'कौन देता है',
    'You are':
        'आप हैं',
    'An individual':
        'व्यक्ति',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फ़र्म या LLP',
    'A co-operative society':
        'सहकारी समिति',
    'Tax regime':
        'कर व्यवस्था',
    'Old regime':
        'पुरानी व्यवस्था',
    'New regime':
        'नई व्यवस्था',
    'Individuals and HUFs only':
        'सिर्फ़ व्यक्ति और HUF',
    'Age on 31 March 2027':
        '31 मार्च 2027 को उम्र',
    'Individuals only':
        'सिर्फ़ व्यक्ति',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'क्या आप IFSC में ऐसी इकाई हैं जो सिर्फ़ परिवर्तनीय विदेशी मुद्रा में कमाती है?',
    'Tax year 2026-27':
        'कर वर्ष 2026-27',
    'Total income':
        'कुल आय',
    'After all deductions':
        'सारी कटौतियों के बाद',
    'Deductions under sections 138 to 152':
        'धारा 138 से 152 के तहत कटौतियाँ',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप, इन्फ्रास्ट्रक्चर और मुनाफ़े पर दूसरी कटौतियाँ (पुरानी 80-IA से 80RRB), धारा 149 नहीं',
    'Section 46 deduction':
        'धारा 46 की कटौती',
    'Capital spending of a specified business (old 35AD)':
        'किसी निर्दिष्ट कारोबार का पूँजीगत ख़र्च (पुरानी 35AD)',
    'Depreciation those assets would have got':
        'उन एसेट को जो मूल्यह्रास मिलता',
    'Under section 33':
        'धारा 33 के तहत',
    'AMT credit from earlier years':
        'पिछले सालों का AMT क्रेडिट',
    'AMT credit brought forward':
        'आगे लाया गया AMT क्रेडिट',
    'Your alternate minimum tax':
        'आपका वैकल्पिक न्यूनतम कर',
    'Enter your total income and the deductions you claimed.':
        'अपनी कुल आय और ली गई कटौतियाँ डालें।',
    'Firm, company or sole proprietor: tax compared':
        'फ़र्म, कंपनी या एकल मालिक: कर की तुलना',
    'Tax saved by the section 46 write-off':
        'धारा 46 की पूरी कटौती से कर बचत',
    'Work out your advance tax':
        'अपना अग्रिम कर निकालें',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT तभी लागू होता है जब आप धारा 138 से 152 (149 के अलावा) या धारा 46 के तहत कटौती लेते हैं (धारा 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नई कर व्यवस्था में AMT लागू नहीं होता (धारा 206(2)(d)(ii))।',
    'Adjusted total income':
        'समायोजित कुल आय',
    'Regular tax':
        'सामान्य कर',
    'Tax payable':
        'देय कर',
    'AMT credit made this year':
        'इस साल बना AMT क्रेडिट',
    'AMT credit set off this year':
        'इस साल भरपाई किया गया AMT क्रेडिट',
    'AMT credit carried forward':
        'आगे ले जाया गया AMT क्रेडिट',
    'As you entered':
        'जैसा आपने डाला',
    'Add: deductions under sections 138 to 152':
        'जोड़ें: धारा 138 से 152 की कटौतियाँ',
    'Section 206(2)(b)(i)(I)':
        'धारा 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'जोड़ें: धारा 46 की कटौती, मूल्यह्रास घटाकर',
    'Section 206(2)(b)(i)':
        'धारा 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'सामान्य कर, सरचार्ज और सेस समेत',
    'On total income':
        'कुल आय पर',
    'AMT, with surcharge and cess':
        'AMT, सरचार्ज और सेस समेत',
    'Less: AMT credit set off':
        'घटाएँ: भरपाई किया गया AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'सामान्य कर में से AMT घटाकर जो बचे, उस तक, धारा 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, धारा 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'आपको नियत तारीख़ से पहले Form No. 67 (नियम 138) में अकाउंटेंट की रिपोर्ट चाहिए (धारा 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'इस साल कोई क्रेडिट भरपाई नहीं हो सकता: सामान्य कर AMT से ज़्यादा नहीं है।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'सामान्य कर पुरानी व्यवस्था में, स्लैब दरों पर निकाला गया है।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिट पर कोई ब्याज नहीं मिलता (धारा 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'आप वैकल्पिक न्यूनतम कर देंगे: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'आप सामान्य कर देंगे: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'यह आपके $2 के सामान्य कर से $1 ज़्यादा है। यह $3 बाद के सालों के लिए क्रेडिट है, जब सामान्य कर AMT से ज़्यादा हो, ज़्यादा से ज़्यादा $4 कर वर्षों तक।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT लागू नहीं होता: आपकी समायोजित कुल आय $1 से ज़्यादा नहीं है (धारा 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 का सामान्य कर $2 के AMT से कम नहीं है, इसलिए AMT देय नहीं है।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 पर AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजित कुल आय का $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
