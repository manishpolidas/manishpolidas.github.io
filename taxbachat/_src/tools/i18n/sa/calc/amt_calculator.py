"""sa page sa/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='वैकल्पिक-न्यूनतम-कर (AMT) गणकम्',
    title='वैकल्पिक-न्यूनतम-कर (AMT) गणकम्: फर्म-LLP-आदीनां कृते' + " | " + C.SITE_NAME,
    desc='धारा 206(2) अनुसारं 2026-27 वर्षस्य वैकल्पिकः न्यूनतमः करः: समायोजिता सकल-आयः, सामान्य-करेण सह तुलना, अग्रे नीयमानं क्रेडिट् च।',
    blurb='लाभे कटौतीं गृह्णतां फर्म-LLP-सहकारिसमिति-व्यक्तीनां कृते: वैकल्पिकः न्यूनतमः करः, सः सामान्य-करात् अधिकः वा, अग्रे गच्छत् क्रेडिट् च।',
    h1='वैकल्पिक-न्यूनतम-कर (AMT) गणकम्',
    lede='लाभे कटौतीं गृह्णती फर्म, LLP, सहकारिसमितिः व्यक्तिः वा समायोजितायाः सकल-आयस्य न्यूनातिन्यूनं {rate} करं ददाति। वर्षस्य अङ्कान् लिखतु, AMT भवतः सामान्य-करात् अधिकः वा, कियत् क्रेडिट् अवशिष्यते इति च पश्यतु।'.format(**R),
    small='कर-वर्षम् 2026-27, निवासी, सर्वा आयः सामान्य-दरेषु (विशेष-दरस्य मूलधन-लाभः नास्ति), विदेशीय-कर-क्रेडिट् नास्ति। सामान्य-करे AMT मध्ये च अधिभारः (सीमान्त-राहत्या सह) उपकरः च योजितौ, यथा प्रत्यावेदन-प्रपत्रेषु भवति स्म; सनदी-लेखाकारेण सह निश्चिनोतु।' + ' ' + SHORT,
    secs=[
        ('एतत् कथं कार्यं करोति', [
            'समायोजिता सकल-आयः: सकल-आयः, तस्मिन् धारा 138 तः 152 पर्यन्तं (149 न) कटौतयः योजिताः, धारा 46 कटौत्याः च तेषां सम्पत्तीनां लभ्यम् अवमूल्यनं न्यूनीकृतम् (धारा 206(2)(b)(i))।',
            'AMT: समायोजितायाः सकल-आयस्य {rate}; सहकारिसमितेः कृते {coop}, केवलं परिवर्तनीय-विदेशीय-मुद्रायाम् अर्जयन्त्याः IFSC इकायाः कृते {ifsc}। सामान्य-करवत् अधिभारः उपकरः च योज्यते।'.format(**R),
            'कः देयः: यदि सामान्यः करः AMT तः न्यूनः, तर्हि भवान् AMT ददाति (धारा 206(2)(a))।',
            'क्रेडिट्: सामान्य-करात् अधिकं दत्तः AMT क्रेडिट् भवति। अनन्तरे कस्मिंश्चित् वर्षे यदा सामान्यः करः AMT तः अधिकः, तदा तस्य अन्तरस्य पर्यन्तं समायोज्यते, अधिकतमं {yrs} कर-वर्षाणि। अस्मिन् व्याजं न लभ्यते।'.format(**R),
        ]),
        ('एतत् कस्य कृते न प्रवर्तते', [
            'यः धारा 138 तः 152 (149 विहाय) धारा 46 अधीनं वा काञ्चित् कटौतीं न गृह्णाति।',
            'नूतना कर-व्यवस्था (धारा 202), धारा 203 अथवा 204 दरं वृतवती सहकारिसमितिः च (एतत् गणकं समितिं सामान्य-दरेषु गृह्णाति)।',
            'यस्य व्यक्तेः HUF इत्यस्य वा समायोजिता सकल-आयः {free} पर्यन्तम्।'.format(**R),
            'कम्पन्यः: तासां कृते अस्य स्थाने पुस्तक-लाभे न्यूनतमः वैकल्पिकः करः (MAT) अस्ति (धारा 206(1))।',
        ]),
        ('प्रश्नाः', [
            'LLP किमर्थं AMT ददाति? स्टार्टअप्-कटौतीं (धारा 140) गृह्णत्याः LLP इत्यस्याः सामान्यः करः AMT तः बहु न्यूनः भवितुम् अर्हति। तदा सा AMT ददाति, अधिकं दत्तं धनं पश्चात् क्रेडिट्-रूपेण पुनः उपयुज्यते।',
            'किं प्रतिवेदनम् आवश्यकम्? आम्: निर्धारित-दिनाङ्कात् पूर्वं Form No. 67 (नियमः 138) मध्ये लेखाकारस्य प्रतिवेदनम् (धारा 206(2)(j))।',
            'यस्मिन् वर्षे AMT न प्रवर्तते, तस्मिन् पुरातनं क्रेडिट् उपयोक्तुं शक्यते वा? आम्, सामान्य-करात् AMT न्यूनीकृत्य यत् अवशिष्यते तावत् (धारा 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'कः ददाति',
    'You are':
        'भवान्',
    'An individual':
        'व्यक्तिः',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फर्म अथवा LLP',
    'A co-operative society':
        'सहकारिसमितिः',
    'Tax regime':
        'कर-व्यवस्था',
    'Old regime':
        'पुरातनी व्यवस्था',
    'New regime':
        'नूतना व्यवस्था',
    'Individuals and HUFs only':
        'केवलं व्यक्तयः HUF च',
    'Age on 31 March 2027':
        '31 मार्च 2027 दिनाङ्के वयः',
    'Individuals only':
        'केवलं व्यक्तयः',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'किं भवान् IFSC मध्ये तादृशी इकाई या केवलं परिवर्तनीय-विदेशीय-मुद्रायाम् अर्जयति?',
    'Tax year 2026-27':
        'कर-वर्षम् 2026-27',
    'Total income':
        'सकल-आयः',
    'After all deductions':
        'सर्वासां कटौतीनाम् अनन्तरम्',
    'Deductions under sections 138 to 152':
        'धारा 138 तः 152 अधीनं कटौतयः',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टअप्, आधारभूत-संरचना, लाभे अन्याः कटौतयः च (पुरातनाः 80-IA तः 80RRB), धारा 149 न',
    'Section 46 deduction':
        'धारा 46 कटौती',
    'Capital spending of a specified business (old 35AD)':
        'निर्दिष्ट-व्यापारस्य मूलधन-व्ययः (पुरातनः 35AD)',
    'Depreciation those assets would have got':
        'तेषां सम्पत्तीनां लभ्यम् अवमूल्यनम्',
    'Under section 33':
        'धारा 33 अधीनम्',
    'AMT credit from earlier years':
        'पूर्व-वर्षाणाम् AMT क्रेडिट्',
    'AMT credit brought forward':
        'अग्रे आनीतं AMT क्रेडिट्',
    'Your alternate minimum tax':
        'भवतः वैकल्पिकः न्यूनतमः करः',
    'Enter your total income and the deductions you claimed.':
        'स्वस्य सकल-आयं गृहीताः कटौतीः च लिखतु।',
    'Firm, company or sole proprietor: tax compared':
        'फर्म, कम्पनी एकल-स्वामी वा: करस्य तुलना',
    'Tax saved by the section 46 write-off':
        'धारा 46 पूर्ण-कटौत्या कर-बचतम्',
    'Work out your advance tax':
        'स्वस्य अग्रिम-करं गणयतु',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'यदि भवान् धारा 138 तः 152 (149 विहाय) धारा 46 अधीनं वा कटौतीं गृह्णाति तदा एव AMT प्रवर्तते (धारा 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'नूतनायां कर-व्यवस्थायां AMT न प्रवर्तते (धारा 206(2)(d)(ii))।',
    'Adjusted total income':
        'समायोजिता सकल-आयः',
    'Regular tax':
        'सामान्यः करः',
    'Tax payable':
        'देयः करः',
    'AMT credit made this year':
        'अस्मिन् वर्षे जातं AMT क्रेडिट्',
    'AMT credit set off this year':
        'अस्मिन् वर्षे समायोजितं AMT क्रेडिट्',
    'AMT credit carried forward':
        'अग्रे नीतं AMT क्रेडिट्',
    'As you entered':
        'यथा भवता लिखितम्',
    'Add: deductions under sections 138 to 152':
        'योजयतु: धारा 138 तः 152 कटौतयः',
    'Section 206(2)(b)(i)(I)':
        'धारा 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'योजयतु: धारा 46 कटौती, अवमूल्यनं न्यूनीकृत्य',
    'Section 206(2)(b)(i)':
        'धारा 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'सामान्यः करः, अधिभार-उपकराभ्यां सह',
    'On total income':
        'सकल-आये',
    'AMT, with surcharge and cess':
        'AMT, अधिभार-उपकराभ्यां सह',
    'Less: AMT credit set off':
        'न्यूनीकरोतु: समायोजितं AMT क्रेडिट्',
    'Up to regular tax less AMT, section 206(2)(g)':
        'सामान्य-करात् AMT न्यूनीकृत्य यत् अवशिष्यते तावत्, धारा 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, धारा 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'निर्धारित-दिनाङ्कात् पूर्वं Form No. 67 (नियमः 138) मध्ये लेखाकारस्य प्रतिवेदनम् आवश्यकम् (धारा 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'अस्मिन् वर्षे किमपि क्रेडिट् समायोजयितुं न शक्यते: सामान्यः करः AMT तः अधिकः नास्ति।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'सामान्यः करः पुरातन्यां व्यवस्थायां, स्लैब्-दरेषु गणितः।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिट् इत्यस्मिन् व्याजं न लभ्यते (धारा 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'भवान् वैकल्पिकं न्यूनतमं करं ददाति: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'भवान् सामान्यं करं ददाति: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'एषः भवतः $2 सामान्य-करात् $1 अधिकः। एतत् $3 अनन्तर-वर्षाणां कृते क्रेडिट्, यदा सामान्यः करः AMT तः अधिकः, अधिकतमं $4 कर-वर्षाणि।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT न प्रवर्तते: भवतः समायोजिता सकल-आयः $1 तः अधिका नास्ति (धारा 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 सामान्यः करः $2 AMT तः न्यूनः नास्ति, अतः AMT देयः नास्ति।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 दरेण AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'समायोजितायाः सकल-आयस्य $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
