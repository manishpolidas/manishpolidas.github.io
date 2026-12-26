"""sa page sa/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='दोषयुक्त-रिटर्न (defective return) परीक्षा',
    title='दोषयुक्त-रिटर्न परीक्षा: धारा 263(7) नियमः 166 च, कथं संशोधनीयम्' + " | " + C.SITE_NAME,
    desc='नियम 166 इत्यस्य चतुर्षु दोषेषु कः भवतः रिटर्न-पत्रे प्रवर्तते, कथं संशोधनीयः, सूचनायाः उत्तराय 15 दिनानि, अमान्य-रिटर्नस्य अर्थः च।',
    blurb='दोषयुक्त-रिटर्नस्य सूचना प्राप्ता? चतसृषु शर्तेषु का प्रवर्तते, कथं संशोधनीया, कस्यां तिथौ यावत् इति पश्यतु।',
    h1='दोषयुक्त-रिटर्न (defective return) परीक्षा',
    lede='भवतः आयकर-रिटर्न दोषयुक्तम् इति सूचना आगता, अथवा तत् परिहर्तुम् इच्छति? कतिपयानां प्रश्नानाम् उत्तराणि ददातु। नियम 166 इत्यस्य का शर्ता प्रवर्तते, कथं संशोधनीयम्, सूचनायाः उत्तरस्य अन्तिमतिथिः, असंशोधने किं भवति इति द्रक्ष्यति।',
    small='पञ्चदश दिनानि सूचनातिथेः परदिनात् गण्यन्ते, अवकाशदिने पतितः अन्तिमदिवसः न अग्रे क्रियते। भवतः तिथिं सूचना एव निश्चिनोति। एषः मार्गदर्शकः, भवतः रिटर्न-विषये निर्णयः न। ' + SHORT,
    secs=[
        ('नियम 166 इत्यस्य चतस्रः शर्ताः', [
            'आयकरनियमाः, 2026 इत्यस्य नियम 166(1) अनुसारं रिटर्न दोषयुक्तं यदा: (a) भवते प्रवर्तमानः कोऽपि भागः, अनुसूची, स्तम्भः वा रिक्तः, प्रत्येकशीर्षकस्य आयः, सकल-कुल-आयः, कुल-आयः च सहितः; (b) लेखानां कर-लेखापरीक्षा आवश्यकी (धारा 63, पुरातनी 44AB) किन्तु लेखापरीक्षा-प्रतिवेदनं रिटर्नात् पूर्वं न प्रस्तुतम्; (c) अद्यतन-रिटर्ने (धारा 263(6)) धारा 267 अन्तर्गतं दत्तस्य करस्य विवरणं नास्ति; (d) अग्रे आनीतं MAT अथवा AMT क्रेडिट् भवतः नवीनतमे रिटर्ने अग्रे नीतेन स्वीकृतेन क्रेडिट् इत्यनेन सह न मिलति।',
            'केन्द्रीय-प्रत्यक्षकर-मण्डलं केषाञ्चित् जनानां कृते काञ्चित् शर्तां निष्कासयितुं परिवर्तयितुं वा शक्नोति (नियम 166(2))। इदं पृष्ठं तादृशीः अधिसूचनाः न परीक्षते।',
        ]),
        ('धारा 263(7) किं वदति', [
            'निर्धारणाधिकारी दोषं सूचयित्वा तस्य संशोधनाय सूचनातिथेः पञ्चदश दिनानि दातुं शक्नोति, आवेदने अधिकं कालं च (धारा 263(7)(a), पुरातनी 139(9))। समये असंशोधिते रिटर्न अमान्यं मन्यते, यथा प्रस्तुतम् एव न (धारा 263(7)(b))। अस्माकं बोधे तदा विलम्बितस्य अप्रस्तुतस्य वा रिटर्नस्य व्याजम् (धारा 423, पुरातनी 234A) लगितुं शक्नोति, तस्य रिटर्नस्य हानिः अग्रे नेतुं न शक्यते (धारा 121, पुरातनी 80)।',
            'विलम्बेन किन्तु निर्धारणात् पूर्वं संशोधिते अधिकारी विलम्बं क्षान्त्वा रिटर्न मान्यं मन्तुं शक्नोति (धारा 263(7)(c))। पोर्टलस्य e-Proceedings FAQ मध्ये सूचनाप्राप्तेः 15 दिनानि इति लिखितम्; सूचनायाः तिथिं पालयतु, शीघ्रम् उत्तरं ददातु।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'भवतः रिटर्न',
    'Which return is it?':
        'इदं किं रिटर्न?',
    'Original, late or revised':
        'मूलं, विलम्बेन प्रस्तुतं संशोधितं वा',
    'Updated return':
        'अद्यतन-रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अद्यतन-रिटर्न नाम अतिरिक्तकरेण सह धारा 263(6) (पुरातनी 139(8A)) अन्तर्गतं प्रस्तुतं रिटर्न',
    'Is any part of the return that applies to you left blank?':
        'भवते प्रवर्तमानः रिटर्नस्य कोऽपि भागः रिक्तः अवशिष्टः किम्?',
    'Not sure':
        'निश्चयः नास्ति',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'काचित् अनुसूची, भागः, विवरणं स्तम्भः वा, प्रत्येकशीर्षकस्य आयः, सकल-कुल-आयः, कुल-आयः च सहितः',
    'Audit, tax paid and MAT credit':
        'लेखापरीक्षा, दत्तः करः, MAT क्रेडिट् च',
    'Do your accounts need a tax audit under section 63?':
        'भवतः लेखानां धारा 63 अन्तर्गतं कर-लेखापरीक्षा आवश्यकी किम्?',
    'Old section 44AB':
        'पुरातनी धारा 44AB',
    'Was the audit report filed before the return?':
        'लेखापरीक्षा-प्रतिवेदनं रिटर्नात् पूर्वं प्रस्तुतम् आसीत् किम्?',
    'Only if your accounts are audited':
        'केवलं यदि भवतः लेखानां लेखापरीक्षा भवति',
    'Are the details of the tax you paid filled in?':
        'भवता दत्तस्य करस्य विवरणं रिटर्ने पूरितं किम्?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'केवलम् अद्यतन-रिटर्नाय: धारा 267 (पुरातनी 140B) अन्तर्गतं दत्तः करः, व्याजम्, शुल्कम्, अतिरिक्तकरः च',
    'Do you claim MAT or AMT credit brought forward?':
        'भवान् पूर्ववर्षाणां MAT अथवा AMT क्रेडिट् याचते किम्?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'पूर्ववर्षेषु दत्तः न्यूनतम-वैकल्पिक-करः (MAT) वैकल्पिक-न्यूनतम-करः (AMT) वा',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'तत् भवतः नवीनतमे रिटर्ने अग्रे नीतेन स्वीकृतेन क्रेडिट् इत्यनेन सह मिलति किम्?',
    'Only if you claim MAT or AMT credit':
        'केवलं यदि भवान् MAT अथवा AMT क्रेडिट् याचते',
    'The defect notice':
        'दोषसूचना',
    'Date of the defect notice':
        'दोषसूचनायाः तिथिः',
    'Blank if you have not had one':
        'सूचना न आगता चेत् रिक्तं त्यजतु',
    'Check as on':
        'अस्यां तिथौ परीक्षताम्',
    'Blank is today':
        'रिक्तं चेत् अद्यतनी तिथिः',
    'Answer the questions to see the result.':
        'परिणामं द्रष्टुं प्रश्नानाम् उत्तराणि ददातु।',
    'Check the dates.':
        'तिथीः परीक्षताम्।',
    'Parts left blank (rule 166(1)(a))':
        'रिक्ताः भागाः (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'रिटर्नात् परं लेखापरीक्षा-प्रतिवेदनम् (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'दत्तकर-विवरणं विना अद्यतन-रिटर्न (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT अथवा AMT क्रेडिट् न मिलति (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्नस्य रिक्ताः अवशिष्टाः भागाः',
    'Audit report not filed before the return':
        'लेखापरीक्षा-प्रतिवेदनं रिटर्नात् पूर्वं न प्रस्तुतम्',
    'Tax paid details missing in the updated return':
        'अद्यतन-रिटर्ने दत्तकर-विवरणं नास्ति',
    'MAT or AMT credit does not match':
        'MAT अथवा AMT क्रेडिट् न मिलति',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'प्रपत्रे भवतः आयाय दृश्यमानां प्रत्येकाम् अनुसूचीं, भागं, स्तम्भं च पूरयतु, प्रत्येकशीर्षकस्य आयः, सकल-कुल-आयः, कुल-आयः च सहितम्। ततः संशोधितं रिटर्न अपलोड् करोतु।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'प्रथमं स्वस्य चार्टर्ड्-अकाउण्टेण्ट् द्वारा पोर्टले कर-लेखापरीक्षा-प्रतिवेदनं प्रस्तावयतु। ततः संशोधितं रिटर्न अपलोड् करोतु, यथा तत् प्रतिवेदनात् परम् आगच्छेत्।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अद्यतन-रिटर्ने करस्य, व्याजस्य, शुल्कस्य, अतिरिक्तकरस्य च प्रत्येकं चलानं लिखतु। एते अद्यतन-रिटर्न-प्रस्तुतेः पूर्वम् एव देयाः (धारा 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'केवलं तत् क्रेडिट् याचतु यत् भवतः नवीनतमे रिटर्ने अग्रे नीतं विभागस्य कस्यापि परिवर्तनस्य अनन्तरं स्वीकृतं च, राशिं च संशोधयतु।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'निश्चयः नास्ति: प्रपत्रे भवतः आयाय दृश्यमानां प्रत्येकाम् अनुसूचीं पश्यतु, सकल-कुल-आयः कुल-आयः च पूरितौ वा इति परीक्षताम्।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'निश्चयः नास्ति: भवता याचितं क्रेडिट् नवीनतमे रिटर्ने अग्रे नीतेन क्रेडिट् इत्यनेन सह तोलयतु, विभागस्य कस्यापि परिवर्तनस्य अनन्तरम्।',
    'Applies':
        'प्रवर्तते',
    'Does not apply':
        'न प्रवर्तते',
    'Not relevant':
        'न प्रासङ्गिकम्',
    'Last date to fix (15 days, section 263(7)(a))':
        'संशोधनस्य अन्तिमतिथिः (15 दिनानि, धारा 263(7)(a))',
    'Days left':
        'अवशिष्टदिनानि',
    'Days late':
        'विलम्बदिनानि',
    'If not fixed in time':
        'समये असंशोधिते',
    'Invalid return':
        'अमान्यं रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'यदि संशोधित-रिटर्नस्य कालः अद्यापि उद्घाटितः तर्हि इदानीम् एव तेन संशोधयतु, अन्यथा दोषसूचनायाः पञ्चदशदिनाभ्यन्तरे (धारा 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न केवलं नियम 166(1) इत्यस्य चतसृभिः शर्ताभिः एव दोषयुक्तं भवति। अधः चिह्निताः परीक्षताम्।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'तथापि सूचना आगता चेत् तत्र लिखितं दोषं पठतु, रिटर्नस्य तं भागं परीक्षताम्: नियम 166(1) मध्ये एताः एव चतस्रः शर्ताः।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'समये दोषः असंशोधितः चेत् रिटर्न अमान्यं मन्यते, यथा भवता प्रस्तुतम् एव न (धारा 263(7)(b))। अस्माकं बोधे तदा विलम्बितस्य अप्रस्तुतस्य वा रिटर्नस्य व्याजं लगितुं शक्नोति (धारा 423), तस्य रिटर्नस्य हानिः अग्रे नेतुं न शक्यते (धारा 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पञ्चदशदिनानन्तरं किन्तु निर्धारणात् पूर्वं संशोधिते निर्धारणाधिकारी विलम्बं क्षन्तुं शक्नोति (धारा 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पञ्चदश दिनानि सूचनातिथेः परदिनात् गणितानि। पोर्टलस्य FAQ तानि सूचनाप्राप्तिदिनात् गणयति: स्वसूचनायाः तिथिं पालयतु, आवश्यके कालसमाप्तेः पूर्वम् अधिकं कालं याचतु।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'मण्डलं केषाञ्चित् जनानां कृते काञ्चित् शर्तां निष्कासयितुं परिवर्तयितुं वा शक्नोति (नियम 166(2))। इदं पृष्ठं तादृशीः अधिसूचनाः न परीक्षते।',
    'How to answer the notice':
        'सूचनायाः उत्तरं कथं देयम्',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फाइलिङ्ग्-पोर्टले: Pending Actions, ततः e-Proceedings, ततः View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree चित्वा संशोधितं रिटर्न अपलोड् करोतु, अथवा Disagree चित्वा रिटर्न किमर्थं दोषयुक्तं न इति लिखतु।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID रक्षतु, संशोधितस्य रिटर्नस्य ई-सत्यापनं (e-verify) करोतु।',
    'Value':
        'मूल्यम्',
    'Notice explainer':
        'सूचनाबोधः',
    'Revised return checker':
        'संशोधित-रिटर्न-परीक्षा',
    'Tax audit checker':
        'कर-लेखापरीक्षा-परीक्षा',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'भवतः रिटर्न $1दोषयुक्तम्$2 इव दृश्यते'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'भवतः रिटर्न $3 विषयेषु $1दोषयुक्तम्$2 इव दृश्यते'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'येषु भागेषु $1निश्चयः नास्ति$2, तान् परीक्षताम्'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चतसृषु शर्तासु काऽपि $1न प्रवर्तते$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 यावत् संशोधयतु: ई-फाइलिङ्ग्-पोर्टले संशोधितेन रिटर्नेन सह सूचनायाः उत्तरं ददातु।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पञ्चदश दिनानि $1 दिने समाप्तानि। तथापि संशोधयतु: निर्धारणात् पूर्वं निर्धारणाधिकारी रिटर्न मान्यं मन्तुं शक्नोति (धारा 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 दिनानि'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
