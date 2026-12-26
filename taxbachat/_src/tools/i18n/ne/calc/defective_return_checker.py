"""ne page ne/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='त्रुटिपूर्ण रिटर्न (defective return) जाँच',
    title='त्रुटिपूर्ण रिटर्न जाँच: धारा 263(7) र नियम 166, कसरी सच्याउने' + " | " + C.SITE_NAME,
    desc='नियम 166 का चार त्रुटिमध्ये कुन तपाईंको रिटर्नमा लागू हुन्छ, कसरी सच्याउने, सूचनाको जवाफका लागि 15 दिन र अमान्य रिटर्नको अर्थ।',
    blurb='त्रुटिपूर्ण रिटर्नको सूचना आयो? चार सर्तमध्ये कुन लागू हुन्छ, कसरी सच्याउने र कुन मितिसम्म, हेर्नुहोस्।',
    h1='त्रुटिपूर्ण रिटर्न (defective return) जाँच',
    lede='तपाईंको आयकर रिटर्न त्रुटिपूर्ण छ भन्ने सूचना आयो, वा त्यसबाट बच्न चाहनुहुन्छ? केही प्रश्नको उत्तर दिनुहोस्। नियम 166 को कुन सर्त लागू हुन्छ, कसरी सच्याउने, सूचनाको जवाफको अन्तिम मिति, र नसच्याए के हुन्छ, देख्नुहुनेछ।',
    small='पन्ध्र दिन सूचनाको मितिको भोलिपल्टदेखि गनिन्छ, र बिदाको दिन पर्ने अन्तिम दिन पर सारिँदैन। तपाईंको मिति सूचनाले नै तय गर्छ। यो मार्गदर्शन हो, तपाईंको रिटर्नमाथि निर्णय होइन। ' + SHORT,
    secs=[
        ('नियम 166 का चार सर्त', [
            'आयकर नियम, 2026 को नियम 166(1) अनुसार रिटर्न त्रुटिपूर्ण हुन्छ जब: (a) तपाईंलाई लागू हुने कुनै भाग, अनुसूची वा स्तम्भ खाली हुन्छ, प्रत्येक शीर्षकको आय, कुल सकल आय र कुल आय सहित; (b) खाताको कर लेखापरीक्षण (टैक्स अडिट) चाहिन्छ (धारा 63, पुरानो 44AB) तर अडिट प्रतिवेदन रिटर्नअघि बुझाइएको छैन; (c) अपडेटेड रिटर्नमा (धारा 263(6)) धारा 267 अन्तर्गत तिरेको करको विवरण छैन; (d) अघि ल्याइएको MAT वा AMT क्रेडिट तपाईंको पछिल्लो रिटर्नमा अघि सारिएको र स्वीकृत क्रेडिटसँग मेल खाँदैन।',
            'केन्द्रीय प्रत्यक्ष कर बोर्डले केही व्यक्तिका लागि कुनै सर्त हटाउन वा बदल्न सक्छ (नियम 166(2))। यो पृष्ठले त्यस्ता अधिसूचना जाँच्दैन।',
        ]),
        ('धारा 263(7) ले के भन्छ', [
            'कर निर्धारण अधिकारीले त्रुटि जनाएर सच्याउन सूचनाको मितिदेखि पन्ध्र दिन दिन सक्छ, र निवेदन दिए थप समय (धारा 263(7)(a), पुरानो 139(9))। समयमै नसच्याए रिटर्न अमान्य मानिन्छ, जस्तो बुझाइएकै छैन (धारा 263(7)(b))। हाम्रो बुझाइमा त्यसपछि ढिला वा नबुझाइएको रिटर्नको ब्याज (धारा 423, पुरानो 234A) लाग्न सक्छ र त्यो रिटर्नको नोक्सानी अघि सार्न पाइँदैन (धारा 121, पुरानो 80)।',
            'ढिला तर कर निर्धारणअघि सच्याए अधिकारीले ढिलाइ माफ गरेर रिटर्नलाई मान्य मान्न सक्छ (धारा 263(7)(c))। पोर्टलको e-Proceedings FAQ मा सूचना पाएदेखि 15 दिन लेखिएको छ; सूचनाको मिति मान्नुहोस् र छिटो जवाफ दिनुहोस्।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'तपाईंको रिटर्न',
    'Which return is it?':
        'यो कुन रिटर्न हो?',
    'Original, late or revised':
        'मूल, ढिला बुझाइएको वा संशोधित',
    'Updated return':
        'अपडेटेड रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अपडेटेड रिटर्न भनेको थप करसहित धारा 263(6) (पुरानो 139(8A)) अन्तर्गत बुझाइने रिटर्न हो',
    'Is any part of the return that applies to you left blank?':
        'तपाईंलाई लागू हुने रिटर्नको कुनै भाग खाली छुटेको छ?',
    'Not sure':
        'पक्का छैन',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'कुनै अनुसूची, भाग, विवरण वा स्तम्भ, प्रत्येक शीर्षकको आय, कुल सकल आय र कुल आय सहित',
    'Audit, tax paid and MAT credit':
        'अडिट, तिरेको कर र MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'तपाईंको खाताको धारा 63 अन्तर्गत टैक्स अडिट चाहिन्छ?',
    'Old section 44AB':
        'पुरानो धारा 44AB',
    'Was the audit report filed before the return?':
        'अडिट प्रतिवेदन रिटर्नअघि बुझाइएको थियो?',
    'Only if your accounts are audited':
        'तपाईंको खाताको अडिट हुन्छ भने मात्र',
    'Are the details of the tax you paid filled in?':
        'तपाईंले तिरेको करको विवरण रिटर्नमा भरिएको छ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'अपडेटेड रिटर्नका लागि मात्र: धारा 267 (पुरानो 140B) अन्तर्गत तिरेको कर, ब्याज, शुल्क र थप कर',
    'Do you claim MAT or AMT credit brought forward?':
        'तपाईं अघिल्ला वर्षको MAT वा AMT क्रेडिट दाबी गर्दै हुनुहुन्छ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'अघिल्ला वर्षहरूमा तिरेको न्यूनतम वैकल्पिक कर (MAT) वा वैकल्पिक न्यूनतम कर (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'यो तपाईंको पछिल्लो रिटर्नमा अघि सारिएको र स्वीकृत क्रेडिटसँग मेल खान्छ?',
    'Only if you claim MAT or AMT credit':
        'तपाईं MAT वा AMT क्रेडिट दाबी गर्नुहुन्छ भने मात्र',
    'The defect notice':
        'त्रुटिको सूचना',
    'Date of the defect notice':
        'त्रुटिको सूचनाको मिति',
    'Blank if you have not had one':
        'सूचना आएको छैन भने खाली छोड्नुहोस्',
    'Check as on':
        'यो मितिमा जाँच्नुहोस्',
    'Blank is today':
        'खाली छोडे आजको मिति',
    'Answer the questions to see the result.':
        'नतिजा हेर्न प्रश्नहरूको उत्तर दिनुहोस्।',
    'Check the dates.':
        'मितिहरू जाँच्नुहोस्।',
    'Parts left blank (rule 166(1)(a))':
        'खाली भाग (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'रिटर्नपछि अडिट प्रतिवेदन (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'तिरेको करको विवरणबिनाको अपडेटेड रिटर्न (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT वा AMT क्रेडिट मेल खाँदैन (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्नका खाली छुटेका भाग',
    'Audit report not filed before the return':
        'अडिट प्रतिवेदन रिटर्नअघि बुझाइएको छैन',
    'Tax paid details missing in the updated return':
        'अपडेटेड रिटर्नमा तिरेको करको विवरण छैन',
    'MAT or AMT credit does not match':
        'MAT वा AMT क्रेडिट मेल खाँदैन',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'फारममा तपाईंको आयका लागि देखिने प्रत्येक अनुसूची, भाग र स्तम्भ भर्नुहोस्, प्रत्येक शीर्षकको आय, कुल सकल आय र कुल आय सहित। त्यसपछि सच्याइएको रिटर्न अपलोड गर्नुहोस्।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'पहिले आफ्नो चार्टर्ड एकाउन्टेन्टबाट पोर्टलमा टैक्स अडिट प्रतिवेदन बुझाउनुहोस्। त्यसपछि सच्याइएको रिटर्न अपलोड गर्नुहोस्, ताकि त्यो प्रतिवेदनपछि आओस्।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अपडेटेड रिटर्नमा कर, ब्याज, शुल्क र थप करको प्रत्येक चलान भर्नुहोस्। यी अपडेटेड रिटर्न बुझाउनुअघि नै तिर्नुपर्छ (धारा 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'तपाईंको पछिल्लो रिटर्नमा अघि सारिएको र विभागको कुनै परिवर्तनपछि स्वीकृत क्रेडिट मात्र दाबी गर्नुहोस्, र रकम सच्याउनुहोस्।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'पक्का छैन: फारममा तपाईंको आयका लागि देखिने प्रत्येक अनुसूची हेर्नुहोस्, र कुल सकल आय र कुल आय भरिएको छ कि छैन जाँच्नुहोस्।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'पक्का छैन: तपाईंले दाबी गर्ने क्रेडिटलाई पछिल्लो रिटर्नमा अघि सारिएको क्रेडिटसँग दाँज्नुहोस्, विभागको कुनै परिवर्तनपछि।',
    'Applies':
        'लागू हुन्छ',
    'Does not apply':
        'लागू हुँदैन',
    'Not relevant':
        'सम्बन्धित छैन',
    'Last date to fix (15 days, section 263(7)(a))':
        'सच्याउने अन्तिम मिति (15 दिन, धारा 263(7)(a))',
    'Days left':
        'बाँकी दिन',
    'Days late':
        'ढिलाइका दिन',
    'If not fixed in time':
        'समयमै नसच्याए',
    'Invalid return':
        'अमान्य रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'संशोधित रिटर्नको समय अझै खुला छ भने अहिल्यै त्यसबाट सच्याउनुहोस्, नत्र त्रुटिको सूचना आएको पन्ध्र दिनभित्र (धारा 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न नियम 166(1) का चार सर्तले मात्र त्रुटिपूर्ण हुन्छ। तल चिनो लगाइएका जाँच्नुहोस्।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'तैपनि सूचना आयो भने त्यसमा लेखिएको त्रुटि पढ्नुहोस् र रिटर्नको त्यो भाग जाँच्नुहोस्: नियम 166(1) मा यिनै चार सर्त मात्र छन्।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'समयमै त्रुटि नसच्याए रिटर्न अमान्य मानिन्छ, जस्तो तपाईंले बुझाउनुभएकै छैन (धारा 263(7)(b))। हाम्रो बुझाइमा त्यसपछि ढिला वा नबुझाइएको रिटर्नको ब्याज लाग्न सक्छ (धारा 423), र त्यो रिटर्नको नोक्सानी अघि सार्न पाइँदैन (धारा 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पन्ध्र दिनपछि तर कर निर्धारणअघि सच्याए कर निर्धारण अधिकारीले ढिलाइ माफ गर्न सक्छ (धारा 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पन्ध्र दिन सूचनाको मितिको भोलिपल्टदेखि गनिएको छ। पोर्टलको FAQ ले तिनलाई सूचना पाएको दिनदेखि गन्छ: आफ्नो सूचनाको मिति मान्नुहोस्, र चाहिए समय सकिनुअघि थप समय माग्नुहोस्।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'बोर्डले केही व्यक्तिका लागि कुनै सर्त हटाउन वा बदल्न सक्छ (नियम 166(2))। यो पृष्ठले त्यस्ता अधिसूचना जाँच्दैन।',
    'How to answer the notice':
        'सूचनाको जवाफ कसरी दिने',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फाइलिङ पोर्टलमा: Pending Actions, त्यसपछि e-Proceedings, त्यसपछि View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree छानेर सच्याइएको रिटर्न अपलोड गर्नुहोस्, वा Disagree छानेर रिटर्न किन त्रुटिपूर्ण छैन लेख्नुहोस्।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID राख्नुहोस्, र सच्याइएको रिटर्न ई-भेरिफाइ गर्नुहोस्।',
    'Value':
        'मान',
    'Notice explainer':
        'सूचना बुझ्नुहोस्',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'Tax audit checker':
        'टैक्स अडिट जाँच',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'तपाईंको रिटर्न $1त्रुटिपूर्ण$2 देखिन्छ'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'तपाईंको रिटर्न $3 कारणले $1त्रुटिपूर्ण$2 देखिन्छ'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'जुन भागबारे $1पक्का छैन$2, ती जाँच्नुहोस्'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चार सर्तमध्ये कुनै पनि $1लागू हुँदैन$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 सम्म सच्याउनुहोस्: ई-फाइलिङ पोर्टलमा सच्याइएको रिटर्नसहित सूचनाको जवाफ दिनुहोस्।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पन्ध्र दिन $1 मा सकियो। तैपनि सच्याउनुहोस्: कर निर्धारणअघि कर निर्धारण अधिकारीले रिटर्नलाई मान्य मान्न सक्छ (धारा 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
