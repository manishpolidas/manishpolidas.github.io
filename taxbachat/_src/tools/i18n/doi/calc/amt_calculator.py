"""doi page doi/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='वैकल्पिक घट्टोघट्ट टैक्स (AMT) कैलकुलेटर',
    title='वैकल्पिक घट्टोघट्ट टैक्स (AMT) कैलकुलेटर: फर्म, LLP ते होरनें आस्तै' + " | " + C.SITE_NAME,
    desc='धारा 206(2) तैहत 2026-27 दा वैकल्पिक घट्टोघट्ट टैक्स: समायोजत कुल आमदनी, आम टैक्स कन्नै तुलना, ते अग्गें लेई जाने आह्ला क्रेडिट।',
    blurb='मुनाफे पर कटौती लैने आह्ली फर्म, LLP, सैह्कारी सभा जां व्यक्ति आस्तै: वैकल्पिक घट्टोघट्ट टैक्स, केह् एह् आम टैक्स शा मता ऐ, ते अग्गें जाने आह्ला क्रेडिट।',
    h1='वैकल्पिक घट्टोघट्ट टैक्स (AMT) कैलकुलेटर',
    lede='मुनाफे पर कटौती लैने आह्ली फर्म, LLP, सैह्कारी सभा जां व्यक्ति गी समायोजत कुल आमदनी दा घट्टोघट्ट {rate} टैक्स देना पौंदा ऐ। साल दे आंकड़े भरो ते दिक्खो जे AMT तुंदे आम टैक्स शा मता ऐ जां नेईं, ते किन्ना क्रेडिट बचदा ऐ।'.format(**R),
    small="टैक्स साल 2026-27, निवासी, सारी आमदनी आम दरें पर (खास दर आह्ला पूंजी लाह् नेईं), ते कोई बदेशी टैक्स क्रेडिट नेईं। आम टैक्स ते AMT दौनें च सरचार्ज (सीमांत राहत समेत) ते सेस शामल ऐ, जि'यां रिटर्न फार्में च होंदा आया ऐ; चार्टर्ड अकाउंटेंट कोला पक्का करो।" + ' ' + SHORT,
    secs=[
        ("एह् कि'यां कम्म करदा ऐ", [
            'समायोजत कुल आमदनी: कुल आमदनी, उस च धारा 138 थमां 152 (149 नेईं) दियां कटौतियां जोड़िये, ते धारा 46 दी कटौती चा ओह् घसाई घटाइयै जेह्ड़ी उनें संपत्तियें गी मिलदी (धारा 206(2)(b)(i))।',
            'AMT: समायोजत कुल आमदनी दा {rate}; सैह्कारी सभा आस्तै {coop}, ते सिर्फ बदलने जोग बदेशी मुद्रा च कमाने आह्ली IFSC इकाई आस्तै {ifsc}। आम टैक्स आंगर सरचार्ज ते सेस जुड़दे न।'.format(**R),
            'केह्ड़ा देगे: जेकर आम टैक्स AMT शा घट्ट ऐ तां तुस AMT दिंदे ओ (धारा 206(2)(a))।',
            'क्रेडिट: आम टैक्स शा मता दित्ता AMT क्रेडिट बनदा ऐ। बाद दे कुसै साल, जिसलै आम टैक्स AMT शा मता होऐ, उस फर्क तगर एह् मुजरा होंदा ऐ, बद्धोबद्ध {yrs} टैक्स साल। इस पर ब्याज नेईं मिलदा।'.format(**R),
        ]),
        ('एह् कुस पर लागू नेईं होंदा', [
            'जेह्ड़ा धारा 138 थमां 152 (149 छोड़िये) जां धारा 46 तैहत कोई कटौती नेईं लैंदा।',
            'नमीं टैक्स व्यवस्था (धारा 202), ते धारा 203 जां 204 दी दर चुनने आह्ली सैह्कारी सभा (एह् कैलकुलेटर सभा गी आम दरें पर लैंदा ऐ)।',
            'ओह् व्यक्ति जां HUF जिसदी समायोजत कुल आमदनी {free} तगर ऐ।'.format(**R),
            'कंपनियां: उंदे पर इसदी थाह्र बुक प्रॉफिट पर घट्टोघट्ट वैकल्पिक टैक्स (MAT) लगदा ऐ (धारा 206(1))।',
        ]),
        ('सुआल', [
            'LLP AMT कीऽ देग? स्टार्टअप कटौती (धारा 140) लैने आह्ली LLP दा आम टैक्स AMT शा बड़ा थल्लै जाई सकदा ऐ। तदूं ओह् AMT दिंदी ऐ, ते मती दित्ती रकम बाद च क्रेडिट दे रूप च परतोइयै कम्म औंदी ऐ।',
            'केह् रिपोर्ट चाहिदी ऐ? हां: मिथी तरीक शा पैह्लें Form No. 67 (नियम 138) च अकाउंटेंट दी रिपोर्ट (धारा 206(2)(j))।',
            'जिस साल AMT लागू नेईं होऐ, उस च पराना क्रेडिट बरती सकदे ओ? हां, आम टैक्स चा AMT घटाइयै जेह्ड़ा बचै, उत्थें तगर (धारा 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'कुन दिंदा ऐ',
    'You are':
        'तुस ओ',
    'An individual':
        'व्यक्ति',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फर्म जां LLP',
    'A co-operative society':
        'सैह्कारी सभा',
    'Tax regime':
        'टैक्स व्यवस्था',
    'Old regime':
        'परानी व्यवस्था',
    'New regime':
        'नमीं व्यवस्था',
    'Individuals and HUFs only':
        'सिर्फ व्यक्ति ते HUF',
    'Age on 31 March 2027':
        '31 मार्च 2027 गी उमर',
    'Individuals only':
        'सिर्फ व्यक्ति',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'केह् तुस IFSC च ऐसी इकाई ओ जेह्ड़ी सिर्फ बदलने जोग बदेशी मुद्रा च कमांदी ऐ?',
    'Tax year 2026-27':
        'टैक्स साल 2026-27',
    'Total income':
        'कुल आमदनी',
    'After all deductions':
        'सारियां कटौतियें दे बाद',
    'Deductions under sections 138 to 152':
        'धारा 138 थमां 152 तैहत कटौतियां',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप, बुनियादी ढांचे ते मुनाफे पर होर कटौतियां (परानी 80-IA थमां 80RRB), धारा 149 नेईं',
    'Section 46 deduction':
        'धारा 46 दी कटौती',
    'Capital spending of a specified business (old 35AD)':
        'मिथे दे कारोबार दा पूंजी खर्च (परानी 35AD)',
    'Depreciation those assets would have got':
        'उनें संपत्तियें गी मिलने आह्ली घसाई',
    'Under section 33':
        'धारा 33 तैहत',
    'AMT credit from earlier years':
        'पिछले सालें दा AMT क्रेडिट',
    'AMT credit brought forward':
        'अग्गें आंदा गेदा AMT क्रेडिट',
    'Your alternate minimum tax':
        'तुंदा वैकल्पिक घट्टोघट्ट टैक्स',
    'Enter your total income and the deductions you claimed.':
        'अपनी कुल आमदनी ते लैती दियां कटौतियां भरो।',
    'Firm, company or sole proprietor: tax compared':
        'फर्म, कंपनी जां किल्ला मालक: टैक्स दी तुलना',
    'Tax saved by the section 46 write-off':
        'धारा 46 दी पूरी कटौती कन्नै टैक्स बचत',
    'Work out your advance tax':
        'अपना अग्रिम टैक्स कड्डो',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'AMT तां गै लागू होंदा ऐ जेकर तुस धारा 138 थमां 152 (149 छोड़िये) जां धारा 46 तैहत कटौती लैंदे ओ (धारा 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नमीं टैक्स व्यवस्था च AMT लागू नेईं होंदा (धारा 206(2)(d)(ii))।',
    'Adjusted total income':
        'समायोजत कुल आमदनी',
    'Regular tax':
        'आम टैक्स',
    'Tax payable':
        'देने जोग टैक्स',
    'AMT credit made this year':
        'इस साल बनेआ AMT क्रेडिट',
    'AMT credit set off this year':
        'इस साल मुजरा कीता गेदा AMT क्रेडिट',
    'AMT credit carried forward':
        'अग्गें लेई जाया गेदा AMT क्रेडिट',
    'As you entered':
        "जि'यां तुसें भरेआ",
    'Add: deductions under sections 138 to 152':
        'जोड़ो: धारा 138 थमां 152 दियां कटौतियां',
    'Section 206(2)(b)(i)(I)':
        'धारा 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'जोड़ो: धारा 46 दी कटौती, घसाई घटाइयै',
    'Section 206(2)(b)(i)':
        'धारा 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'आम टैक्स, सरचार्ज ते सेस समेत',
    'On total income':
        'कुल आमदनी पर',
    'AMT, with surcharge and cess':
        'AMT, सरचार्ज ते सेस समेत',
    'Less: AMT credit set off':
        'घटाओ: मुजरा कीता गेदा AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'आम टैक्स चा AMT घटाइयै जेह्ड़ा बचै उत्थें तगर, धारा 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, धारा 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'मिथी तरीक शा पैह्लें Form No. 67 (नियम 138) च अकाउंटेंट दी रिपोर्ट चाहिदी ऐ (धारा 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'इस साल कोई क्रेडिट मुजरा नेईं होई सकदा: आम टैक्स AMT शा मता नेईं ऐ।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'आम टैक्स परानी व्यवस्था च, स्लैब दरें पर कड्डेआ गेदा ऐ।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिट पर कोई ब्याज नेईं मिलदा (धारा 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तुस वैकल्पिक घट्टोघट्ट टैक्स देगे: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तुस आम टैक्स देगे: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'एह् तुंदे $2 दे आम टैक्स शा $1 मता ऐ। एह् $3 बाद दे सालें आस्तै क्रेडिट ऐ, जिसलै आम टैक्स AMT शा मता होऐ, बद्धोबद्ध $4 टैक्स साल।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT लागू नेईं होंदा: तुंदी समायोजत कुल आमदनी $1 शा मती नेईं ऐ (धारा 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 दा आम टैक्स $2 दे AMT शा घट्ट नेईं ऐ, इस करी AMT देने जोग नेईं।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 दर पर AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजत कुल आमदनी दा $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
