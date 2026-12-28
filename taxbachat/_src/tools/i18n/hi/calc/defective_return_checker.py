"""hi page hi/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='रिटर्न में कमी (defective return) जाँच',
    title='रिटर्न में कमी (defective return) जाँच: धारा 263(7) और नियम 166, इसे कैसे ठीक करें' + " | " + C.SITE_NAME,
    desc='नियम 166 की चार कमियों में से कौन-सी आपके रिटर्न पर लागू है, उसे कैसे ठीक करें, नोटिस के जवाब के 15 दिन और अमान्य रिटर्न का मतलब।',
    blurb='रिटर्न में कमी का नोटिस मिला? देखें कि चार शर्तों में से कौन-सी लागू है, उसे कैसे ठीक करें, और किस तारीख़ तक।',
    h1='रिटर्न में कमी (defective return) जाँच',
    lede='नोटिस आया है कि आपके आयकर रिटर्न में कमी है, या उससे बचना चाहते हैं? कुछ सवालों के जवाब दें। आपको दिखेगा कि नियम 166 की कौन-सी शर्त लागू है, उसे कैसे ठीक करें, नोटिस के जवाब की आख़िरी तारीख़, और ठीक न करने पर क्या होता है।',
    small='पंद्रह दिन नोटिस की तारीख़ के अगले दिन से गिने जाते हैं, और छुट्टी पर पड़ने वाला आख़िरी दिन आगे नहीं खिसकाया जाता। आपकी तारीख़ नोटिस से तय होती है। यह एक गाइड है, आपके रिटर्न पर फ़ैसला नहीं। ' + SHORT,
    secs=[
        ('नियम 166 की चार शर्तें', [
            'आयकर नियम, 2026 के नियम 166(1) के हिसाब से रिटर्न में कमी तब है जब: (a) आप पर लागू कोई हिस्सा, अनुसूची या कॉलम खाली हो, जिसमें हर मद की आय, सकल कुल आय और कुल आय शामिल है; (b) खातों का टैक्स ऑडिट ज़रूरी हो (धारा 63, पुरानी 44AB) और ऑडिट रिपोर्ट रिटर्न से पहले न भरी गई हो; (c) अपडेटेड रिटर्न (धारा 263(6)) में धारा 267 के तहत भरे कर का ब्योरा न हो; (d) आगे लाया गया MAT या AMT क्रेडिट आपके पिछले रिटर्न में आगे ले जाए गए और मंज़ूर क्रेडिट से मेल न खाए।',
            'केंद्रीय प्रत्यक्ष कर बोर्ड कुछ लोगों के लिए कोई शर्त हटा या बदल सकता है (नियम 166(2))। यह पेज ऐसी अधिसूचनाएँ नहीं जाँचता।',
        ]),
        ('धारा 263(7) क्या कहती है', [
            'निर्धारण अधिकारी कमी बताकर उसे ठीक करने के लिए नोटिस की तारीख़ से पंद्रह दिन दे सकता है, और आवेदन पर ज़्यादा समय (धारा 263(7)(a), पुरानी 139(9))। समय पर ठीक न हो, तो रिटर्न अमान्य माना जाता है, जैसे भरा ही नहीं (धारा 263(7)(b))। हमारी समझ में तब देर से या न भरे रिटर्न का ब्याज (धारा 423, पुरानी 234A) लग सकता है और उस रिटर्न का घाटा आगे नहीं ले जाया जा सकता (धारा 121, पुरानी 80)।',
            'देर से ठीक करें पर निर्धारण से पहले, तो अधिकारी देरी माफ़ करके रिटर्न को मान्य मान सकता है (धारा 263(7)(c))। पोर्टल के e-Proceedings FAQ में नोटिस मिलने से 15 दिन लिखे हैं; नोटिस में दी गई तारीख़ मानें और जल्दी जवाब दें।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'आपका रिटर्न',
    'Which return is it?':
        'यह कौन-सा रिटर्न है?',
    'Original, late or revised':
        'मूल, देर से भरा या संशोधित',
    'Updated return':
        'अपडेटेड रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अपडेटेड रिटर्न वह है जो अतिरिक्त कर के साथ धारा 263(6) (पुरानी 139(8A)) के तहत भरा जाता है',
    'Is any part of the return that applies to you left blank?':
        'क्या रिटर्न का कोई हिस्सा, जो आप पर लागू है, खाली छूटा है?',
    'Not sure':
        'पक्का नहीं पता',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'कोई अनुसूची, हिस्सा, विवरण या कॉलम, जिसमें हर मद की आय, सकल कुल आय और कुल आय शामिल हैं',
    'Audit, tax paid and MAT credit':
        'ऑडिट, भरा गया कर और MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'क्या आपके खातों का धारा 63 के तहत टैक्स ऑडिट ज़रूरी है?',
    'Old section 44AB':
        'पुरानी धारा 44AB',
    'Was the audit report filed before the return?':
        'क्या ऑडिट रिपोर्ट रिटर्न से पहले भरी गई थी?',
    'Only if your accounts are audited':
        'सिर्फ़ तब, जब आपके खातों का ऑडिट होता है',
    'Are the details of the tax you paid filled in?':
        'क्या आपके भरे कर का ब्योरा रिटर्न में भरा है?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'सिर्फ़ अपडेटेड रिटर्न के लिए: धारा 267 (पुरानी 140B) के तहत भरा कर, ब्याज, फ़ीस और अतिरिक्त कर',
    'Do you claim MAT or AMT credit brought forward?':
        'क्या आप पिछले सालों का MAT या AMT क्रेडिट ले रहे हैं?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'पिछले सालों में भरा न्यूनतम वैकल्पिक कर (MAT) या वैकल्पिक न्यूनतम कर (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'क्या यह आपके पिछले रिटर्न में आगे ले जाए गए और मंज़ूर क्रेडिट से मेल खाता है?',
    'Only if you claim MAT or AMT credit':
        'सिर्फ़ तब, जब आप MAT या AMT क्रेडिट ले रहे हैं',
    'The defect notice':
        'कमी का नोटिस',
    'Date of the defect notice':
        'कमी के नोटिस की तारीख़',
    'Blank if you have not had one':
        'नोटिस नहीं आया हो तो खाली छोड़ें',
    'Check as on':
        'इस तारीख़ पर जाँचें',
    'Blank is today':
        'खाली छोड़ें तो आज की तारीख़',
    'Answer the questions to see the result.':
        'नतीजा देखने के लिए सवालों के जवाब दें।',
    'Check the dates.':
        'तारीख़ें जाँचें।',
    'Parts left blank (rule 166(1)(a))':
        'खाली छूटे हिस्से (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ऑडिट रिपोर्ट रिटर्न के बाद (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'अपडेटेड रिटर्न में भरे कर का ब्योरा नहीं (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT या AMT क्रेडिट मेल नहीं खाता (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्न के खाली छूटे हिस्से',
    'Audit report not filed before the return':
        'ऑडिट रिपोर्ट रिटर्न से पहले नहीं भरी गई',
    'Tax paid details missing in the updated return':
        'अपडेटेड रिटर्न में भरे कर का ब्योरा नहीं है',
    'MAT or AMT credit does not match':
        'MAT या AMT क्रेडिट मेल नहीं खाता',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'फ़ॉर्म में आपकी आय के लिए दिखने वाली हर अनुसूची, हिस्सा और कॉलम भरें, जिसमें हर मद की आय, सकल कुल आय और कुल आय शामिल हैं। फिर सुधरा हुआ रिटर्न अपलोड करें।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'पहले अपने चार्टर्ड अकाउंटेंट से पोर्टल पर टैक्स ऑडिट रिपोर्ट भरवाएँ। फिर सुधरा हुआ रिटर्न अपलोड करें, ताकि वह रिपोर्ट के बाद आए।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अपडेटेड रिटर्न पर कर, ब्याज, फ़ीस और अतिरिक्त कर का हर चालान भरें। ये अपडेटेड रिटर्न भरने से पहले चुकाने होते हैं (धारा 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'सिर्फ़ वही क्रेडिट लें जो आपके पिछले रिटर्न में आगे ले जाया गया और विभाग के किसी बदलाव के बाद मंज़ूर है, और रक़म ठीक करें।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'पक्का नहीं पता: फ़ॉर्म में आपकी आय के लिए दिखने वाली हर अनुसूची देखें, और जाँचें कि सकल कुल आय और कुल आय भरी हैं।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'पक्का नहीं पता: आप जो क्रेडिट ले रहे हैं, उसे पिछले रिटर्न में आगे ले जाए गए क्रेडिट से मिलाएँ, विभाग के किसी बदलाव के बाद।',
    'Applies':
        'लागू है',
    'Does not apply':
        'लागू नहीं',
    'Not relevant':
        'प्रासंगिक नहीं',
    'Last date to fix (15 days, section 263(7)(a))':
        'ठीक करने की आख़िरी तारीख़ (15 दिन, धारा 263(7)(a))',
    'Days left':
        'बचे दिन',
    'Days late':
        'देर के दिन',
    'If not fixed in time':
        'समय पर ठीक न हो तो',
    'Invalid return':
        'अमान्य रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'अगर संशोधित रिटर्न का समय अभी खुला है तो अभी उससे ठीक करें, या कमी का नोटिस आने पर पंद्रह दिन के अंदर (धारा 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न में कमी सिर्फ़ नियम 166(1) की चार शर्तों से होती है। नीचे जिन पर निशान है, उन्हें जाँचें।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'फिर भी नोटिस आया हो, तो उसमें लिखी कमी पढ़ें और रिटर्न का वह हिस्सा जाँचें: नियम 166(1) में सिर्फ़ यही चार शर्तें हैं।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'समय पर कमी ठीक न हो, तो रिटर्न अमान्य माना जाता है, जैसे आपने भरा ही नहीं (धारा 263(7)(b))। हमारी समझ में तब देर से या न भरे रिटर्न का ब्याज लग सकता है (धारा 423), और उस रिटर्न का घाटा आगे नहीं ले जाया जा सकता (धारा 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पंद्रह दिन के बाद पर निर्धारण से पहले ठीक किया, तो निर्धारण अधिकारी देरी माफ़ कर सकता है (धारा 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पंद्रह दिन नोटिस की तारीख़ के अगले दिन से गिने गए हैं। पोर्टल का FAQ उन्हें नोटिस मिलने के दिन से गिनता है: अपने नोटिस की तारीख़ मानें, और ज़रूरत हो तो समय ख़त्म होने से पहले और समय माँगें।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'बोर्ड कुछ लोगों के लिए कोई शर्त हटा या बदल सकता है (नियम 166(2))। यह पेज ऐसी अधिसूचनाएँ नहीं जाँचता।',
    'Is the return for 2025-26 or an earlier year?':
        'क्या रिटर्न 2025-26 या उससे पहले के साल का है?',
    'Then the notice is under section 139(9) of the 1961 Act (section 536(2)(c) of the 2025 Act), not rule 166. That Act has its own list of defects, which this page has not checked: fix the defect your notice names. The portal gives 15 days there too.':
        'तब नोटिस 1961 के अधिनियम की धारा 139(9) में है (2025 के अधिनियम की धारा 536(2)(c)), नियम 166 में नहीं। उस अधिनियम में कमियों की अपनी सूची है, जो इस पेज ने नहीं जाँची: नोटिस में लिखी कमी ठीक करें। वहाँ भी पोर्टल 15 दिन देता है।',
    'How to answer the notice':
        'नोटिस का जवाब कैसे दें',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फ़ाइलिंग पोर्टल पर: Pending Actions, फिर e-Proceedings, फिर View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree चुनकर सुधरा हुआ रिटर्न अपलोड करें, या Disagree चुनकर लिखें कि रिटर्न में कमी क्यों नहीं है।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID संभालकर रखें, और सुधरे हुए रिटर्न को ई-वेरिफ़ाई करें।',
    'Value':
        'मान',
    'Notice explainer':
        'नोटिस समझें',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'Tax audit checker':
        'टैक्स ऑडिट जाँच',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'आपके रिटर्न में $1कमी$2 दिखती है'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'आपके रिटर्न में $3 जगह $1कमी$2 दिखती है'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'जिन हिस्सों के बारे में $1पक्का नहीं पता$2, उन्हें जाँचें'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चार में से कोई शर्त $1लागू नहीं$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 तक ठीक करें: ई-फ़ाइलिंग पोर्टल पर सुधरे हुए रिटर्न के साथ नोटिस का जवाब दें।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पंद्रह दिन $1 को ख़त्म हो गए। फिर भी ठीक करें: निर्धारण से पहले, निर्धारण अधिकारी रिटर्न को मान्य मान सकता है (धारा 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
