"""doi page doi/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='कमी आह्ली रिटर्न (defective return) जांच',
    title='कमी आह्ली रिटर्न जांच: धारा 263(7) ते नियम 166, इसगी कि’यां ठीक करचै' + " | " + C.SITE_NAME,
    desc='नियम 166 दियें चार कमियें चा कुसदी कमी तुंदी रिटर्न उप्पर लागू ऐ, उसगी कि’यां ठीक करचै, नोटिस दे जवाब आस्तै 15 दिन ते अमान्य रिटर्न दा मतलब।',
    blurb='कमी आह्ली रिटर्न दा नोटिस थ्होआ? दिक्खो चार शर्तें चा कुसदी लागू ऐ, उसगी कि’यां ठीक करचै ते कुस तरीकै तगर।',
    h1='कमी आह्ली रिटर्न (defective return) जांच',
    lede='नोटिस आया ऐ जे तुंदी आमदन कर रिटर्न च कमी ऐ, जां इस थमां बचना चांह्दे ओ? किश सुआलें दे जवाब देओ। तुसेंगी दिक्खग जे नियम 166 दी कुसदी शर्त लागू ऐ, उसगी कि’यां ठीक करचै, नोटिस दे जवाब दी आखरी तरीक, ते ठीक नेईं करने पर केह् होंदा ऐ।',
    small='पंदरां दिन नोटिस दी तरीक दे अगले दिनै थमां गिने जंदे न, ते छुट्टी आह्ले दिन पौने आह्ला आखरी दिन अग्गें नेईं कीता जंदा। तुंदी तरीक नोटिस गै तैह् करदा ऐ। एह् इक गाइड ऐ, तुंदी रिटर्न उप्पर फैसला नेईं। ' + SHORT,
    secs=[
        ('नियम 166 दियां चार शर्तां', [
            'आमदन कर नियम, 2026 दे नियम 166(1) मताबक रिटर्न च कमी तदूं ऐ जिसलै: (a) तुंदे उप्पर लागू कोई हिस्सा, अनुसूची जां कालम खाल्ली होऐ, जिस च हर मद दी आमदन, कुल सकल आमदन ते कुल आमदन शामल ऐ; (b) खातें दा टैक्स ऑडिट जरूरी होऐ (धारा 63, पराना 44AB) पर ऑडिट रिपोर्ट रिटर्न थमां पैह्लें नेईं भरोई होऐ; (c) अपडेटेड रिटर्न (धारा 263(6)) च धारा 267 तैह्त भरे दे कर दा ब्यौरा नेईं होऐ; (d) अग्गें आंदा गेदा MAT जां AMT क्रेडिट तुंदी पिछली रिटर्न च अग्गें लेई जाए गेदे ते मंजूर क्रेडिट कन्नै मेल नेईं खाऐ।',
            'केंद्री प्रत्यक्ष कर बोर्ड किश लोकें आस्तै कोई शर्त हटाई जां बदली सकदा ऐ (नियम 166(2))। एह् सफा नेह्यां अधिसूचनां नेईं जांचदा।',
        ]),
        ('धारा 263(7) केह् आखदी ऐ', [
            'असेसिंग अफसर कमी दस्सियै उसगी ठीक करने आस्तै नोटिस दी तरीक थमां पंदरां दिन देई सकदा ऐ, ते अर्जी देने पर होर समां (धारा 263(7)(a), पराना 139(9))। समें सिर ठीक नेईं होऐ तां रिटर्न अमान्य मन्नी जंदी ऐ, जि’यां भरी गै नेईं (धारा 263(7)(b))। साढ़ी समझ च तदूं देरी कन्नै जां नेईं भरी दी रिटर्न दा ब्याज (धारा 423, पराना 234A) लग्गी सकदा ऐ ते उस रिटर्न दा घाटा अग्गें नेईं लेई जाया जाई सकदा (धारा 121, पराना 80)।',
            'देरी कन्नै पर निर्धारण थमां पैह्लें ठीक करो तां अफसर देरी माफ करियै रिटर्न गी मान्य मन्नी सकदा ऐ (धारा 263(7)(c))। पोर्टल दे e-Proceedings FAQ च नोटिस थ्होने थमां 15 दिन लिखे दा ऐ; नोटिस आह्ली तरीक मन्नो ते छेती जवाब देओ।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'तुंदी रिटर्न',
    'Which return is it?':
        'एह् कुसदी रिटर्न ऐ?',
    'Original, late or revised':
        'मूल, देरी कन्नै भरी दी जां सोधी दी',
    'Updated return':
        'अपडेटेड रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अपडेटेड रिटर्न ओह् ऐ जेह्ड़ी बाद्धू कर कन्नै धारा 263(6) (पराना 139(8A)) तैह्त भरी जंदी ऐ',
    'Is any part of the return that applies to you left blank?':
        'केह् रिटर्न दा कोई हिस्सा, जेह्ड़ा तुंदे उप्पर लागू ऐ, खाल्ली रेही गेदा ऐ?',
    'Not sure':
        'पक्का नेईं पता',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'कोई अनुसूची, हिस्सा, ब्यौरा जां कालम, जिस च हर मद दी आमदन, कुल सकल आमदन ते कुल आमदन शामल न',
    'Audit, tax paid and MAT credit':
        'ऑडिट, भरेआ दा कर ते MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'केह् तुंदे खातें दा धारा 63 तैह्त टैक्स ऑडिट जरूरी ऐ?',
    'Old section 44AB':
        'पराना धारा 44AB',
    'Was the audit report filed before the return?':
        'केह् ऑडिट रिपोर्ट रिटर्न थमां पैह्लें भरोई ही?',
    'Only if your accounts are audited':
        'सिर्फ जेकर तुंदे खातें दा ऑडिट होंदा ऐ',
    'Are the details of the tax you paid filled in?':
        'केह् तुंदे भरे दे कर दा ब्यौरा रिटर्न च भरेआ दा ऐ?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'सिर्फ अपडेटेड रिटर्न आस्तै: धारा 267 (पराना 140B) तैह्त भरेआ दा कर, ब्याज, फीस ते बाद्धू कर',
    'Do you claim MAT or AMT credit brought forward?':
        'केह् तुस पिछले ब’रें दा MAT जां AMT क्रेडिट लै करदे ओ?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'पिछले ब’रें च भरेआ दा घट्टोघट्ट बदलवां कर (MAT) जां बदलवां घट्टोघट्ट कर (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'केह् एह् तुंदी पिछली रिटर्न च अग्गें लेई जाए गेदे ते मंजूर क्रेडिट कन्नै मेल खंदा ऐ?',
    'Only if you claim MAT or AMT credit':
        'सिर्फ जेकर तुस MAT जां AMT क्रेडिट लै करदे ओ',
    'The defect notice':
        'कमी दा नोटिस',
    'Date of the defect notice':
        'कमी दे नोटिस दी तरीक',
    'Blank if you have not had one':
        'नोटिस नेईं आया तां खाल्ली छोड़ो',
    'Check as on':
        'इस तरीकै पर जांचो',
    'Blank is today':
        'खाल्ली छोड़ो तां अज्ज दी तरीक',
    'Answer the questions to see the result.':
        'नतीजा दिक्खने आस्तै सुआलें दे जवाब देओ।',
    'Check the dates.':
        'तरीकां जांचो।',
    'Parts left blank (rule 166(1)(a))':
        'खाल्ली हिस्से (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'रिटर्न दे बाद ऑडिट रिपोर्ट (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'भरे दे कर दे ब्यौरे बगैर अपडेटेड रिटर्न (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT जां AMT क्रेडिट मेल नेईं खंदा (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्न दे खाल्ली रेह् दे हिस्से',
    'Audit report not filed before the return':
        'ऑडिट रिपोर्ट रिटर्न थमां पैह्लें नेईं भरोई',
    'Tax paid details missing in the updated return':
        'अपडेटेड रिटर्न च भरे दे कर दा ब्यौरा नेईं',
    'MAT or AMT credit does not match':
        'MAT जां AMT क्रेडिट मेल नेईं खंदा',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'फार्म च तुंदी आमदन आस्तै दिक्खने आह्ली हर अनुसूची, हिस्सा ते कालम भरो, हर मद दी आमदन, कुल सकल आमदन ते कुल आमदन समेत। फ्ही सोधी दी रिटर्न अपलोड करो।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'पैह्लें अपने चार्टर्ड अकाउंटेंट कोला पोर्टल उप्पर टैक्स ऑडिट रिपोर्ट भरोआओ। फ्ही सोधी दी रिटर्न अपलोड करो, तां जे ओह् रिपोर्ट दे बाद आवै।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अपडेटेड रिटर्न च कर, ब्याज, फीस ते बाद्धू कर दा हर चलान भरो। एह् अपडेटेड रिटर्न भरने थमां पैह्लें गै चुकाने पौंदे न (धारा 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'सिर्फ उऐ क्रेडिट लैओ जेह्ड़ा तुंदी पिछली रिटर्न च अग्गें लेई जाया गेआ ते महकमे दी कुसै तब्दीली दे बाद मंजूर ऐ, ते रकम ठीक करो।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'पक्का नेईं पता: फार्म च तुंदी आमदन आस्तै दिक्खने आह्ली हर अनुसूची दिक्खो, ते जांचो जे कुल सकल आमदन ते कुल आमदन भरी दी ऐ।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'पक्का नेईं पता: जेह्ड़ा क्रेडिट तुस लै करदे ओ, उसगी पिछली रिटर्न च अग्गें लेई जाए गेदे क्रेडिट कन्नै मलाओ, महकमे दी कुसै तब्दीली दे बाद।',
    'Applies':
        'लागू ऐ',
    'Does not apply':
        'लागू नेईं',
    'Not relevant':
        'सरबंधत नेईं',
    'Last date to fix (15 days, section 263(7)(a))':
        'ठीक करने दी आखरी तरीक (15 दिन, धारा 263(7)(a))',
    'Days left':
        'बचे दे दिन',
    'Days late':
        'देरी दे दिन',
    'If not fixed in time':
        'समें सिर ठीक नेईं होऐ तां',
    'Invalid return':
        'अमान्य रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'जेकर सोधी दी रिटर्न दा समां अजें खु’ल्ला ऐ तां हुनै उस कन्नै ठीक करो, जां कमी दा नोटिस औने पर पंदरां दिनें दे अंदर (धारा 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न सिर्फ नियम 166(1) दियें चार शर्तें कन्नै गै कमी आह्ली होंदी ऐ। ख’ल्ल निशान आह्लियां जांचो।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'फ्ही बी नोटिस आया होऐ तां उस च लिखी दी कमी पढ़ो ते रिटर्न दा ओह् हिस्सा जांचो: नियम 166(1) च सिर्फ एह् चार शर्तां न।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'समें सिर कमी ठीक नेईं होऐ तां रिटर्न अमान्य मन्नी जंदी ऐ, जि’यां तुसें भरी गै नेईं (धारा 263(7)(b))। साढ़ी समझ च तदूं देरी कन्नै जां नेईं भरी दी रिटर्न दा ब्याज लग्गी सकदा ऐ (धारा 423), ते उस रिटर्न दा घाटा अग्गें नेईं लेई जाया जाई सकदा (धारा 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पंदरां दिनें दे बाद पर निर्धारण थमां पैह्लें ठीक कीता तां असेसिंग अफसर देरी माफ करी सकदा ऐ (धारा 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पंदरां दिन नोटिस दी तरीक दे अगले दिनै थमां गिने गेदे न। पोर्टल दा FAQ उनेंगी नोटिस थ्होने आह्ले दिनै थमां गिनदा ऐ: अपने नोटिस दी तरीक मन्नो, ते लोड़ होऐ तां समां मुक्कने थमां पैह्लें होर समां मंगो।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'बोर्ड किश लोकें आस्तै कोई शर्त हटाई जां बदली सकदा ऐ (नियम 166(2))। एह् सफा नेह्यां अधिसूचनां नेईं जांचदा।',
    'How to answer the notice':
        'नोटिस दा जवाब कि’यां देचै',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फाइलिंग पोर्टल उप्पर: Pending Actions, फ्ही e-Proceedings, फ्ही View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree चुनियै सोधी दी रिटर्न अपलोड करो, जां Disagree चुनियै लिखो जे रिटर्न च कमी कीऽ नेईं।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID संभालियै रक्खो, ते सोधी दी रिटर्न दा ई-वेरिफिकेशन करो।',
    'Value':
        'मुल्ल',
    'Notice explainer':
        'नोटिस समझो',
    'Revised return checker':
        'सोधी दी रिटर्न जांच',
    'Tax audit checker':
        'टैक्स ऑडिट जांच',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'तुंदी रिटर्न च $1कमी$2 लभदी ऐ'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'तुंदी रिटर्न च $3 थाह्रें $1कमी$2 लभदी ऐ'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'जिनें हिस्सें बारै $1पक्का नेईं पता$2, उनेंगी जांचो'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चारें चा कोई शर्त $1लागू नेईं$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 तगर ठीक करो: ई-फाइलिंग पोर्टल उप्पर सोधी दी रिटर्न कन्नै नोटिस दा जवाब देओ।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पंदरां दिन $1 गी मुक्की गे। फ्ही बी ठीक करो: निर्धारण थमां पैह्लें असेसिंग अफसर रिटर्न गी मान्य मन्नी सकदा ऐ (धारा 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
