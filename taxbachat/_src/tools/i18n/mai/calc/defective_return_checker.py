"""mai page mai/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='त्रुटिपूर्ण रिटर्न (defective return) जाँच',
    title='त्रुटिपूर्ण रिटर्न जाँच: धारा 263(7) आ नियम 166, एकरा कोना ठीक करी' + " | " + C.SITE_NAME,
    desc='नियम 166 क चारि त्रुटि मे सँ कोन अहाँक रिटर्न पर लागू अछि, ओकरा कोना ठीक करी, नोटिसक जवाबक 15 दिन आ अमान्य रिटर्नक मतलब।',
    blurb='त्रुटिपूर्ण रिटर्नक नोटिस भेटल? देखू जे चारि शर्त मे सँ कोन लागू अछि, ओकरा कोना ठीक करी आ कोन तारीख धरि।',
    h1='त्रुटिपूर्ण रिटर्न (defective return) जाँच',
    lede='नोटिस आयल अछि जे अहाँक आयकर रिटर्न त्रुटिपूर्ण अछि, वा ओहि सँ बचय चाहैत छी? किछु प्रश्नक उत्तर दिअ। अहाँ देखब जे नियम 166 क कोन शर्त लागू अछि, ओकरा कोना ठीक करी, नोटिसक जवाबक अंतिम तारीख, आ ठीक नहि करला पर की होइत अछि।',
    small='पंद्रह दिन नोटिसक तारीखक अगिला दिन सँ गानल जाइत अछि, आ छुट्टी पर पड़ऽ वला अंतिम दिन आगाँ नहि घुसकाओल जाइत अछि। अहाँक तारीख नोटिसे तय करैत अछि। ई एकटा गाइड अछि, अहाँक रिटर्न पर निर्णय नहि। ' + SHORT,
    secs=[
        ('नियम 166 क चारि शर्त', [
            'आयकर नियम, 2026 क नियम 166(1) अनुसार रिटर्न त्रुटिपूर्ण अछि जखन: (a) अहाँ पर लागू कोनो भाग, अनुसूची वा कॉलम खाली हो, जाहि मे प्रत्येक मदक आय, सकल कुल आय आ कुल आय सम्मिलित अछि; (b) खाताक टैक्स ऑडिट जरूरी हो (धारा 63, पुरान 44AB) मुदा ऑडिट रिपोर्ट रिटर्न सँ पहिने नहि भरल गेल हो; (c) अपडेटेड रिटर्न (धारा 263(6)) मे धारा 267 क अंतर्गत भरल करक विवरण नहि हो; (d) आगाँ आनल MAT वा AMT क्रेडिट अहाँक पछिला रिटर्न मे आगाँ लऽ जायल आ मंजूर क्रेडिट सँ मेल नहि खाय।',
            'केंद्रीय प्रत्यक्ष कर बोर्ड किछु लोकक लेल कोनो शर्त हटा वा बदलि सकैत अछि (नियम 166(2))। ई पन्ना एहन अधिसूचना नहि जाँचैत अछि।',
        ]),
        ('धारा 263(7) की कहैत अछि', [
            'निर्धारण अधिकारी त्रुटि बता कऽ ओकरा ठीक करबाक लेल नोटिसक तारीख सँ पंद्रह दिन दऽ सकैत छथि, आ आवेदन पर बेसी समय (धारा 263(7)(a), पुरान 139(9))। समय पर ठीक नहि भेने रिटर्न अमान्य मानल जाइत अछि, जेना भरले नहि गेल (धारा 263(7)(b))। हमरा सभक बुझबा मे तखन देरी सँ वा नहि भरल रिटर्नक ब्याज (धारा 423, पुरान 234A) लागि सकैत अछि आ ओहि रिटर्नक घाटा आगाँ नहि लऽ जायल जा सकैत अछि (धारा 121, पुरान 80)।',
            'देरी सँ मुदा निर्धारण सँ पहिने ठीक करी तँ अधिकारी देरी माफ कऽ कऽ रिटर्न केँ मान्य मानि सकैत छथि (धारा 263(7)(c))। पोर्टलक e-Proceedings FAQ मे नोटिस भेटला सँ 15 दिन लिखल अछि; नोटिसक तारीख मानू आ जल्दी जवाब दिअ।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'अहाँक रिटर्न',
    'Which return is it?':
        'ई कोन रिटर्न अछि?',
    'Original, late or revised':
        'मूल, देरी सँ भरल वा संशोधित',
    'Updated return':
        'अपडेटेड रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अपडेटेड रिटर्न ओ अछि जे अतिरिक्त कर संग धारा 263(6) (पुरान 139(8A)) क अंतर्गत भरल जाइत अछि',
    'Is any part of the return that applies to you left blank?':
        'की रिटर्नक कोनो भाग, जे अहाँ पर लागू अछि, खाली छूटि गेल अछि?',
    'Not sure':
        'पक्का नहि बुझल',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'कोनो अनुसूची, भाग, विवरण वा कॉलम, जाहि मे प्रत्येक मदक आय, सकल कुल आय आ कुल आय सम्मिलित अछि',
    'Audit, tax paid and MAT credit':
        'ऑडिट, भरल कर आ MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'की अहाँक खाताक धारा 63 क अंतर्गत टैक्स ऑडिट जरूरी अछि?',
    'Old section 44AB':
        'पुरान धारा 44AB',
    'Was the audit report filed before the return?':
        'की ऑडिट रिपोर्ट रिटर्न सँ पहिने भरल गेल छल?',
    'Only if your accounts are audited':
        'मात्र तखन, जखन अहाँक खाताक ऑडिट होइत अछि',
    'Are the details of the tax you paid filled in?':
        'की अहाँक भरल करक विवरण रिटर्न मे भरल अछि?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'मात्र अपडेटेड रिटर्नक लेल: धारा 267 (पुरान 140B) क अंतर्गत भरल कर, ब्याज, फीस आ अतिरिक्त कर',
    'Do you claim MAT or AMT credit brought forward?':
        'की अहाँ पछिला वर्षक MAT वा AMT क्रेडिट लऽ रहल छी?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'पछिला वर्ष सभ मे भरल न्यूनतम वैकल्पिक कर (MAT) वा वैकल्पिक न्यूनतम कर (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'की ई अहाँक पछिला रिटर्न मे आगाँ लऽ जायल आ मंजूर क्रेडिट सँ मेल खाइत अछि?',
    'Only if you claim MAT or AMT credit':
        'मात्र तखन, जखन अहाँ MAT वा AMT क्रेडिट लऽ रहल छी',
    'The defect notice':
        'त्रुटिक नोटिस',
    'Date of the defect notice':
        'त्रुटिक नोटिसक तारीख',
    'Blank if you have not had one':
        'नोटिस नहि आयल हो तँ खाली छोड़ू',
    'Check as on':
        'एहि तारीख पर जाँचू',
    'Blank is today':
        'खाली छोड़ू तँ आजुक तारीख',
    'Answer the questions to see the result.':
        'परिणाम देखबाक लेल प्रश्नक उत्तर दिअ।',
    'Check the dates.':
        'तारीख सभ जाँचू।',
    'Parts left blank (rule 166(1)(a))':
        'खाली छूटल भाग (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'रिटर्नक बाद ऑडिट रिपोर्ट (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'भरल करक विवरण बिना अपडेटेड रिटर्न (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT वा AMT क्रेडिट मेल नहि खाइत अछि (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्नक खाली छूटल भाग',
    'Audit report not filed before the return':
        'ऑडिट रिपोर्ट रिटर्न सँ पहिने नहि भरल गेल',
    'Tax paid details missing in the updated return':
        'अपडेटेड रिटर्न मे भरल करक विवरण नहि अछि',
    'MAT or AMT credit does not match':
        'MAT वा AMT क्रेडिट मेल नहि खाइत अछि',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'फॉर्म मे अहाँक आयक लेल देखाइत प्रत्येक अनुसूची, भाग आ कॉलम भरू, प्रत्येक मदक आय, सकल कुल आय आ कुल आय सहित। तखन सुधारल रिटर्न अपलोड करू।',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'पहिने अपन चार्टर्ड अकाउंटेंट सँ पोर्टल पर टैक्स ऑडिट रिपोर्ट भरबाउ। तखन सुधारल रिटर्न अपलोड करू, जाहि सँ ओ रिपोर्टक बाद आबय।',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अपडेटेड रिटर्न मे कर, ब्याज, फीस आ अतिरिक्त करक प्रत्येक चालान भरू। ई सभ अपडेटेड रिटर्न भरबा सँ पहिने चुकाबय पड़ैत अछि (धारा 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'मात्र ओहे क्रेडिट लिअ जे अहाँक पछिला रिटर्न मे आगाँ लऽ जायल गेल आ विभागक कोनो बदलावक बाद मंजूर अछि, आ रकम ठीक करू।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'पक्का नहि बुझल: फॉर्म मे अहाँक आयक लेल देखाइत प्रत्येक अनुसूची देखू, आ जाँचू जे सकल कुल आय आ कुल आय भरल अछि।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'पक्का नहि बुझल: अहाँ जे क्रेडिट लऽ रहल छी, ओकरा पछिला रिटर्न मे आगाँ लऽ जायल क्रेडिट सँ मिलाउ, विभागक कोनो बदलावक बाद।',
    'Applies':
        'लागू अछि',
    'Does not apply':
        'लागू नहि',
    'Not relevant':
        'प्रासंगिक नहि',
    'Last date to fix (15 days, section 263(7)(a))':
        'ठीक करबाक अंतिम तारीख (15 दिन, धारा 263(7)(a))',
    'Days left':
        'बाँचल दिन',
    'Days late':
        'देरीक दिन',
    'If not fixed in time':
        'समय पर ठीक नहि भेने',
    'Invalid return':
        'अमान्य रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'जँ संशोधित रिटर्नक समय एखनो खुजल अछि तँ एखने ओहि सँ ठीक करू, वा त्रुटिक नोटिस अयला पर पंद्रह दिनक भीतर (धारा 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न मात्र नियम 166(1) क चारि शर्त सँ त्रुटिपूर्ण होइत अछि। नीचाँ चिह्नित केँ जाँचू।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'तैयो नोटिस आयल हो तँ ओहि मे लिखल त्रुटि पढ़ू आ रिटर्नक ओ भाग जाँचू: नियम 166(1) मे मात्र यैह चारि शर्त अछि।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'समय पर त्रुटि ठीक नहि भेने रिटर्न अमान्य मानल जाइत अछि, जेना अहाँ भरबे नहि केलहुँ (धारा 263(7)(b))। हमरा सभक बुझबा मे तखन देरी सँ वा नहि भरल रिटर्नक ब्याज लागि सकैत अछि (धारा 423), आ ओहि रिटर्नक घाटा आगाँ नहि लऽ जायल जा सकैत अछि (धारा 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पंद्रह दिनक बाद मुदा निर्धारण सँ पहिने ठीक केलहुँ तँ निर्धारण अधिकारी देरी माफ कऽ सकैत छथि (धारा 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पंद्रह दिन नोटिसक तारीखक अगिला दिन सँ गानल गेल अछि। पोर्टलक FAQ ओकरा नोटिस भेटबाक दिन सँ गनैत अछि: अपन नोटिसक तारीख मानू, आ जरूरत हो तँ समय खतम होयबा सँ पहिने बेसी समय माँगू।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'बोर्ड किछु लोकक लेल कोनो शर्त हटा वा बदलि सकैत अछि (नियम 166(2))। ई पन्ना एहन अधिसूचना नहि जाँचैत अछि।',
    'How to answer the notice':
        'नोटिसक जवाब कोना दी',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फाइलिंग पोर्टल पर: Pending Actions, तखन e-Proceedings, तखन View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree चुनि कऽ सुधारल रिटर्न अपलोड करू, वा Disagree चुनि कऽ लिखू जे रिटर्न त्रुटिपूर्ण किएक नहि अछि।',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID सम्हारि कऽ राखू, आ सुधारल रिटर्नक ई-वेरिफिकेशन करू।',
    'Value':
        'मान',
    'Notice explainer':
        'नोटिस बुझू',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'Tax audit checker':
        'टैक्स ऑडिट जाँच',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'अहाँक रिटर्न $1त्रुटिपूर्ण$2 बुझाइत अछि'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'अहाँक रिटर्न $3 ठाम $1त्रुटिपूर्ण$2 बुझाइत अछि'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'जाहि भाग सभक बारे मे $1पक्का नहि बुझल$2, ओकरा जाँचू'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चारि मे सँ कोनो शर्त $1लागू नहि$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 धरि ठीक करू: ई-फाइलिंग पोर्टल पर सुधारल रिटर्नक संग नोटिसक जवाब दिअ।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पंद्रह दिन $1 केँ खतम भऽ गेल। तैयो ठीक करू: निर्धारण सँ पहिने निर्धारण अधिकारी रिटर्न केँ मान्य मानि सकैत छथि (धारा 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
