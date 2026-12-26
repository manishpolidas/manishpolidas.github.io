"""mai page mai/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    title='वैकल्पिक न्यूनतम कर (AMT) कैलकुलेटर: फर्म, LLP आ आन लोकक लेल' + " | " + C.SITE_NAME,
    desc='धारा 206(2) अंतर्गत 2026-27 क वैकल्पिक न्यूनतम कर: समायोजित कुल आय, सामान्य कर सँ तुलना, आ आगाँ लऽ जाएल जाए बला क्रेडिट।',
    blurb='मुनाफा पर कटौती लेबऽ बला फर्म, LLP, सहकारी समिति वा व्यक्तिक लेल: वैकल्पिक न्यूनतम कर, की ई सामान्य कर सँ बेसी अछि, आ आगाँ जाए बला क्रेडिट।',
    h1='वैकल्पिक न्यूनतम कर (AMT) कैलकुलेटर',
    lede='मुनाफा पर कटौती लेबऽ बला फर्म, LLP, सहकारी समिति वा व्यक्तिकेँ समायोजित कुल आयक कम सँ कम {rate} कर देबऽ पड़ैत छैक। सालक आँकड़ा भरू आ देखू जे AMT अहाँक सामान्य कर सँ बेसी अछि वा नहि, आ कतेक क्रेडिट बचैत अछि।'.format(**R),
    small='कर वर्ष 2026-27, निवासी, सभ आय सामान्य दर पर (विशेष दर बला पूँजीगत लाभ नहि), आ कोनो विदेशी कर क्रेडिट नहि। सामान्य कर आ AMT दुनूमे सरचार्ज (सीमांत राहतक संग) आ सेस जोड़ल गेल अछि, जेना रिटर्न फॉर्ममे होइत आएल अछि; चार्टर्ड अकाउंटेंट सँ पुष्टि करू।' + ' ' + SHORT,
    secs=[
        ('ई कोना काज करैत अछि', [
            'समायोजित कुल आय: कुल आय, ओहिमे धारा 138 सँ 152 (149 नहि) क कटौती जोड़ि कऽ, आ धारा 46 क कटौतीमे सँ ओ मूल्यह्रास घटा कऽ जे ओहि संपत्तिकेँ भेटितैक (धारा 206(2)(b)(i))।',
            'AMT: समायोजित कुल आयक {rate}; सहकारी समितिक लेल {coop}, आ मात्र परिवर्तनीय विदेशी मुद्रामे कमाइ बला IFSC इकाइक लेल {ifsc}। सामान्य कर जकाँ सरचार्ज आ सेस जुड़ैत अछि।'.format(**R),
            'कोन कर देब: जँ सामान्य कर AMT सँ कम अछि तँ अहाँ AMT दैत छी (धारा 206(2)(a))।',
            'क्रेडिट: सामान्य कर सँ बेसी देल AMT क्रेडिट बनैत अछि। बादक कोनो साल, जखन सामान्य कर AMT सँ बेसी हो, ओहि अंतर धरि एकर समायोजन होइत अछि, बेसी सँ बेसी {yrs} कर वर्ष। एहि पर ब्याज नहि भेटैत अछि।'.format(**R),
        ]),
        ('ई ककरा पर लागू नहि होइत अछि', [
            'जे धारा 138 सँ 152 (149 छोड़ि कऽ) वा धारा 46 अंतर्गत कोनो कटौती नहि लैत छथि।',
            'नव कर व्यवस्था (धारा 202), आ धारा 203 वा 204 क दर चुनऽ बला सहकारी समिति (ई कैलकुलेटर समितिकेँ सामान्य दर पर लैत अछि)।',
            'ओ व्यक्ति वा HUF जकर समायोजित कुल आय {free} धरि अछि।'.format(**R),
            'कंपनी सभ: ओकरा सभ पर एकर बदला बुक प्रॉफिट पर न्यूनतम वैकल्पिक कर (MAT) लगैत अछि (धारा 206(1))।',
        ]),
        ('प्रश्न', [
            'LLP किएक AMT देत? स्टार्टअप कटौती (धारा 140) लेबऽ बला LLP क सामान्य कर AMT सँ बहुत नीचाँ जा सकैत अछि। तखन ओ AMT दैत अछि, आ बेसी देल रकम बादमे क्रेडिटक रूपमे घुरि काज अबैत अछि।',
            'की रिपोर्ट चाही? हँ: निर्धारित तिथि सँ पहिने Form No. 67 (नियम 138) मे अकाउंटेंटक रिपोर्ट (धारा 206(2)(j))।',
            'जाहि साल AMT लागू नहि हो, ओहिमे पुरान क्रेडिट उपयोग भऽ सकैत अछि? हँ, सामान्य करमे सँ AMT घटेला पर जे बचै, ओतबा धरि (धारा 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'के दैत अछि',
    'You are':
        'अहाँ छी',
    'An individual':
        'व्यक्ति',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फर्म वा LLP',
    'A co-operative society':
        'सहकारी समिति',
    'Tax regime':
        'कर व्यवस्था',
    'Old regime':
        'पुरान व्यवस्था',
    'New regime':
        'नव व्यवस्था',
    'Individuals and HUFs only':
        'मात्र व्यक्ति आ HUF',
    'Age on 31 March 2027':
        '31 मार्च 2027 केँ उमेर',
    'Individuals only':
        'मात्र व्यक्ति',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'की अहाँ IFSC मे एहन इकाइ छी जे मात्र परिवर्तनीय विदेशी मुद्रामे कमाइत अछि?',
    'Tax year 2026-27':
        'कर वर्ष 2026-27',
    'Total income':
        'कुल आय',
    'After all deductions':
        'सभ कटौतीक बाद',
    'Deductions under sections 138 to 152':
        'धारा 138 सँ 152 अंतर्गत कटौती',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप, आधारभूत संरचना आ मुनाफा पर आन कटौती (पुरान 80-IA सँ 80RRB), धारा 149 नहि',
    'Section 46 deduction':
        'धारा 46 क कटौती',
    'Capital spending of a specified business (old 35AD)':
        'निर्दिष्ट कारोबारक पूँजीगत खर्च (पुरान 35AD)',
    'Depreciation those assets would have got':
        'ओहि संपत्तिकेँ भेटऽ बला मूल्यह्रास',
    'Under section 33':
        'धारा 33 अंतर्गत',
    'AMT credit from earlier years':
        'पछिला सालक AMT क्रेडिट',
    'AMT credit brought forward':
        'आगाँ आनल AMT क्रेडिट',
    'Your alternate minimum tax':
        'अहाँक वैकल्पिक न्यूनतम कर',
    'Enter your total income and the deductions you claimed.':
        'अपन कुल आय आ लेल गेल कटौती भरू।',
    'Firm, company or sole proprietor: tax compared':
        'फर्म, कंपनी वा एकल मालिक: करक तुलना',
    'Tax saved by the section 46 write-off':
        'धारा 46 क पूरा कटौती सँ कर बचत',
    'Work out your advance tax':
        'अपन अग्रिम कर निकालू',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT तखने लागू होइत अछि जखन अहाँ धारा 138 सँ 152 (149 छोड़ि कऽ) वा धारा 46 अंतर्गत कटौती लैत छी (धारा 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नव कर व्यवस्थामे AMT लागू नहि होइत अछि (धारा 206(2)(d)(ii))।',
    'Adjusted total income':
        'समायोजित कुल आय',
    'Regular tax':
        'सामान्य कर',
    'Tax payable':
        'देय कर',
    'AMT credit made this year':
        'एहि साल बनल AMT क्रेडिट',
    'AMT credit set off this year':
        'एहि साल समायोजित AMT क्रेडिट',
    'AMT credit carried forward':
        'आगाँ लऽ जाएल AMT क्रेडिट',
    'As you entered':
        'जेना अहाँ भरलहुँ',
    'Add: deductions under sections 138 to 152':
        'जोड़ू: धारा 138 सँ 152 क कटौती',
    'Section 206(2)(b)(i)(I)':
        'धारा 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'जोड़ू: धारा 46 क कटौती, मूल्यह्रास घटा कऽ',
    'Section 206(2)(b)(i)':
        'धारा 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'सामान्य कर, सरचार्ज आ सेस सहित',
    'On total income':
        'कुल आय पर',
    'AMT, with surcharge and cess':
        'AMT, सरचार्ज आ सेस सहित',
    'Less: AMT credit set off':
        'घटाउ: समायोजित AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'सामान्य करमे सँ AMT घटेला पर जे बचै ओतबा धरि, धारा 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, धारा 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'निर्धारित तिथि सँ पहिने Form No. 67 (नियम 138) मे अकाउंटेंटक रिपोर्ट चाही (धारा 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'एहि साल कोनो क्रेडिट समायोजित नहि भऽ सकैत अछि: सामान्य कर AMT सँ बेसी नहि अछि।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'सामान्य कर पुरान व्यवस्थामे, स्लैब दर पर निकालल गेल अछि।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिट पर कोनो ब्याज नहि भेटैत अछि (धारा 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अहाँ वैकल्पिक न्यूनतम कर देब: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अहाँ सामान्य कर देब: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ई अहाँक $2 क सामान्य कर सँ $1 बेसी अछि। ई $3 बादक सालक लेल क्रेडिट अछि, जखन सामान्य कर AMT सँ बेसी हो, बेसी सँ बेसी $4 कर वर्ष।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT लागू नहि होइत अछि: अहाँक समायोजित कुल आय $1 सँ बेसी नहि अछि (धारा 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 क सामान्य कर $2 क AMT सँ कम नहि अछि, तेँ AMT देय नहि अछि।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 पर AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजित कुल आयक $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
