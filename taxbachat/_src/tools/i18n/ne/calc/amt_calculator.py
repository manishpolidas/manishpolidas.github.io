"""ne page ne/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='वैकल्पिक न्यूनतम कर (AMT) क्याल्कुलेटर',
    title='वैकल्पिक न्यूनतम कर (AMT) क्याल्कुलेटर: फर्म, LLP र अरूका लागि' + " | " + C.SITE_NAME,
    desc='धारा 206(2) अन्तर्गत 2026-27 को वैकल्पिक न्यूनतम कर: समायोजित कुल आय, नियमित करसँग तुलना, र अघि सारिने क्रेडिट।',
    blurb='नाफामा कटौती लिने फर्म, LLP, सहकारी संस्था वा व्यक्तिका लागि: वैकल्पिक न्यूनतम कर, यो नियमित करभन्दा बढी छ कि छैन, र अघि सारिने क्रेडिट।',
    h1='वैकल्पिक न्यूनतम कर (AMT) क्याल्कुलेटर',
    lede='नाफामा कटौती लिने फर्म, LLP, सहकारी संस्था वा व्यक्तिले समायोजित कुल आयको कम्तीमा {rate} कर तिर्नुपर्छ। वर्षका अङ्क भर्नुहोस् र हेर्नुहोस् AMT तपाईंको नियमित करभन्दा बढी छ कि छैन, र कति क्रेडिट बाँकी रहन्छ।'.format(**R),
    small='कर वर्ष 2026-27, बासिन्दा, सबै आय सामान्य दरमा (विशेष दरको पुँजीगत लाभ छैन), र कुनै विदेशी कर क्रेडिट छैन। नियमित कर र AMT दुवैमा सरचार्ज (सीमान्त राहतसहित) र सेस समावेश छ, रिटर्न फारममा हुँदै आएजस्तै; चार्टर्ड एकाउन्टेन्टसँग पक्का गर्नुहोस्।' + ' ' + SHORT,
    secs=[
        ('यसले कसरी काम गर्छ', [
            'समायोजित कुल आय: कुल आय, त्यसमा धारा 138 देखि 152 (149 होइन) का कटौती जोडेर, र धारा 46 को कटौतीबाट ती सम्पत्तिले पाउने ह्रासकट्टी घटाएर (धारा 206(2)(b)(i))।',
            'AMT: समायोजित कुल आयको {rate}; सहकारी संस्थाका लागि {coop}, र परिवर्तनीय विदेशी मुद्रामा मात्र कमाउने IFSC एकाइका लागि {ifsc}। नियमित करजस्तै सरचार्ज र सेस थपिन्छ।'.format(**R),
            'कुन तिर्ने: नियमित कर AMT भन्दा कम भए तपाईं AMT तिर्नुहुन्छ (धारा 206(2)(a))।',
            'क्रेडिट: नियमित करभन्दा बढी तिरेको AMT क्रेडिट बन्छ। पछिको कुनै वर्ष, जब नियमित कर AMT भन्दा बढी हुन्छ, त्यो फरकसम्म यो मिलान हुन्छ, बढीमा {yrs} कर वर्ष। यसमा ब्याज पाइँदैन।'.format(**R),
        ]),
        ('यो कसलाई लागू हुँदैन', [
            'जसले धारा 138 देखि 152 (149 बाहेक) वा धारा 46 अन्तर्गत कुनै कटौती लिँदैन।',
            'नयाँ कर प्रणाली (धारा 202), र धारा 203 वा 204 को दर रोजेको सहकारी संस्था (यो क्याल्कुलेटरले संस्थालाई सामान्य दरमा लिन्छ)।',
            'समायोजित कुल आय {free} सम्म भएको व्यक्ति वा HUF।'.format(**R),
            'कम्पनीहरू: तिनलाई यसको सट्टा बुक प्रोफिटमा न्यूनतम वैकल्पिक कर (MAT) लाग्छ (धारा 206(1))।',
        ]),
        ('प्रश्नहरू', [
            'LLP ले किन AMT तिर्छ? स्टार्टअप कटौती (धारा 140) लिने LLP को नियमित कर AMT भन्दा धेरै तल जान सक्छ। त्यसबेला यसले AMT तिर्छ, र बढी तिरेको रकम पछि क्रेडिटका रूपमा फर्केर काम लाग्छ।',
            'प्रतिवेदन चाहिन्छ? हो: तोकिएको मितिअघि Form No. 67 (नियम 138) मा एकाउन्टेन्टको प्रतिवेदन (धारा 206(2)(j))।',
            'AMT लागू नहुने वर्षमा पुरानो क्रेडिट प्रयोग गर्न सकिन्छ? सकिन्छ, नियमित करबाट AMT घटाएपछि बाँकी रहने रकमसम्म (धारा 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'कसले तिर्छ',
    'You are':
        'तपाईं',
    'An individual':
        'व्यक्ति',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फर्म वा LLP',
    'A co-operative society':
        'सहकारी संस्था',
    'Tax regime':
        'कर प्रणाली',
    'Old regime':
        'पुरानो प्रणाली',
    'New regime':
        'नयाँ प्रणाली',
    'Individuals and HUFs only':
        'व्यक्ति र HUF मात्र',
    'Age on 31 March 2027':
        '31 मार्च 2027 मा उमेर',
    'Individuals only':
        'व्यक्ति मात्र',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'के तपाईं IFSC मा परिवर्तनीय विदेशी मुद्रामा मात्र कमाउने एकाइ हो?',
    'Tax year 2026-27':
        'कर वर्ष 2026-27',
    'Total income':
        'कुल आय',
    'After all deductions':
        'सबै कटौतीपछि',
    'Deductions under sections 138 to 152':
        'धारा 138 देखि 152 अन्तर्गतका कटौती',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप, पूर्वाधार र नाफामा अन्य कटौती (पुरानो 80-IA देखि 80RRB), धारा 149 होइन',
    'Section 46 deduction':
        'धारा 46 को कटौती',
    'Capital spending of a specified business (old 35AD)':
        'तोकिएको व्यवसायको पुँजीगत खर्च (पुरानो 35AD)',
    'Depreciation those assets would have got':
        'ती सम्पत्तिले पाउने ह्रासकट्टी',
    'Under section 33':
        'धारा 33 अन्तर्गत',
    'AMT credit from earlier years':
        'अघिल्ला वर्षहरूको AMT क्रेडिट',
    'AMT credit brought forward':
        'अघि सारेर ल्याएको AMT क्रेडिट',
    'Your alternate minimum tax':
        'तपाईंको वैकल्पिक न्यूनतम कर',
    'Enter your total income and the deductions you claimed.':
        'आफ्नो कुल आय र लिएका कटौती भर्नुहोस्।',
    'Firm, company or sole proprietor: tax compared':
        'फर्म, कम्पनी वा एकल स्वामित्व: करको तुलना',
    'Tax saved by the section 46 write-off':
        'धारा 46 को पूरा कटौतीबाट कर बचत',
    'Work out your advance tax':
        'आफ्नो अग्रिम कर निकाल्नुहोस्',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'तपाईंले धारा 138 देखि 152 (149 बाहेक) वा धारा 46 अन्तर्गत कटौती लिएमा मात्र AMT लागू हुन्छ (धारा 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नयाँ कर प्रणालीमा AMT लागू हुँदैन (धारा 206(2)(d)(ii))।',
    'Adjusted total income':
        'समायोजित कुल आय',
    'Regular tax':
        'नियमित कर',
    'Tax payable':
        'तिर्नुपर्ने कर',
    'AMT credit made this year':
        'यो वर्ष बनेको AMT क्रेडिट',
    'AMT credit set off this year':
        'यो वर्ष मिलान गरिएको AMT क्रेडिट',
    'AMT credit carried forward':
        'अघि सारिएको AMT क्रेडिट',
    'As you entered':
        'तपाईंले भरेअनुसार',
    'Add: deductions under sections 138 to 152':
        'जोड्नुहोस्: धारा 138 देखि 152 का कटौती',
    'Section 206(2)(b)(i)(I)':
        'धारा 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'जोड्नुहोस्: धारा 46 को कटौती, ह्रासकट्टी घटाएर',
    'Section 206(2)(b)(i)':
        'धारा 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'नियमित कर, सरचार्ज र सेससहित',
    'On total income':
        'कुल आयमा',
    'AMT, with surcharge and cess':
        'AMT, सरचार्ज र सेससहित',
    'Less: AMT credit set off':
        'घटाउनुहोस्: मिलान गरिएको AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'नियमित करबाट AMT घटाएपछि बाँकीसम्म, धारा 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, धारा 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'तोकिएको मितिअघि Form No. 67 (नियम 138) मा एकाउन्टेन्टको प्रतिवेदन चाहिन्छ (धारा 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'यो वर्ष कुनै क्रेडिट मिलान गर्न सकिँदैन: नियमित कर AMT भन्दा बढी छैन।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'नियमित कर पुरानो प्रणालीमा, स्ल्याब दरमा निकालिएको छ।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिटमा कुनै ब्याज पाइँदैन (धारा 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तपाईं वैकल्पिक न्यूनतम कर तिर्नुहुन्छ: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'तपाईं नियमित कर तिर्नुहुन्छ: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'यो तपाईंको $2 को नियमित करभन्दा $1 बढी हो। यो $3 पछिका वर्षका लागि क्रेडिट हो, जब नियमित कर AMT भन्दा बढी हुन्छ, बढीमा $4 कर वर्ष।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT लागू हुँदैन: तपाईंको समायोजित कुल आय $1 भन्दा बढी छैन (धारा 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 को नियमित कर $2 को AMT भन्दा कम छैन, त्यसैले AMT तिर्नु पर्दैन।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 दरमा AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजित कुल आयको $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
