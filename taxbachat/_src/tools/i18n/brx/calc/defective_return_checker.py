"""brx page brx/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='गोरोनथि गोनां रिटार्न (defective return) नायसंनाय',
    title='गोरोनथि गोनां रिटार्न नायसंनाय: दफा 263(7) आरो नियम 166, माबोरै सुजुनो' + " | " + C.SITE_NAME,
    desc='नियम 166नि गोरोनथि बोनैनि गेजेराव माबेया नोंथांनि रिटार्नआव गोनां, माबोरै सुजुनो, नटिसनि फिन्नायनि थाखाय 15 सान आरो गोनां नङै रिटार्ननि ओंथि।',
    blurb='गोरोनथि गोनां रिटार्ननि नटिस मोनदों? बोनै सर्तनि गेजेराव माबेया गोनां, माबोरै सुजुनो आरो माबे तारिखसिम, नाय।',
    h1='गोरोनथि गोनां रिटार्न (defective return) नायसंनाय',
    lede='नोंथांनि इनकाम खाजना रिटार्नआव गोरोनथि दं होन्ना नटिस फैदों, एबा बेनिफ्राय रैखा जानो सानो? खायसे सोंनायनि फिन्नाय हो। नियम 166नि माबे सर्तआ गोनां, माबोरै सुजुनो, नटिसनि फिन्नाय होनायनि जोबथा तारिख, आरो सुजुयाब्ला मा जायो, नुथाव।',
    small='दसबां सानखौ नटिसनि तारिखनि गाबोन सान निफ्राय सान खालामो, आरो बन्द सानआव गोग्लैनाय जोबथा सानखौ सिगांथाङा। नोंथांनि तारिखखौ नटिसआनो थिर खालामो। बेयो लामा दिन्थिनाय, नोंथांनि रिटार्ननि फैसला नङा। ' + SHORT,
    secs=[
        ('नियम 166नि बोनै सर्त', [
            'इनकाम खाजना नियम, 2026नि नियम 166(1) बादि रिटार्नआव गोरोनथि दं जेब्ला: (a) नोंथांनि थाखाय गोनां मोनसे बाहागो, अनुसुचि एबा कलाम लांदां थायो, मोनफ्रोम खोन्दोनि आय, गासै सोरोब आय आरो गासै आय लोगोसे; (b) हिसाबनि खाजना अडिट नांगौ (दफा 63, गोजाम 44AB) नाथाय अडिट रिपर्टआ रिटार्ननि सिगां होआखै; (c) आपडेटेड रिटार्नआव (दफा 263(6)) दफा 267 सिङाव होखानाय खाजनानि बिबुंथि गैया; (d) सिगांथाङै लाबोनाय MAT एबा AMT क्रेडिटआ नोंथांनि जोबथा रिटार्नआव सिगांथाङै लाबोनाय आरो मंजुर जानाय क्रेडिटजों गोरोबा।',
            'मिरु सोजा खाजना बर्डआ खायसे सुबुंनि थाखाय मोनसे सर्तखौ एखुनो एबा सोलायनो हायो (नियम 166(2))। बे बिलाइया बेबादि जानायखौ नायसंआ।',
        ]),
        ('दफा 263(7)आ मा बुङो', [
            'एसेसिं अफिसारा गोरोनथिखौ फोरमायनानै बेखौ सुजुनो नटिसनि तारिखनिफ्राय दसबां सान होनो हायो, आरो आबेदन होब्ला बांसिन सम (दफा 263(7)(a), गोजाम 139(9))। समाव सुजुयाब्ला रिटार्नखौ गोनां नङै होन्ना सानो, होयासो बादि (दफा 263(7)(b))। जोंनि बुजिनायाव अब्ला देरियै एबा होयि रिटार्ननि सुद (दफा 423, गोजाम 234A) गोनां जानो हायो आरो बै रिटार्ननि खहाखौ सिगांथाङै लाबोनो हाया (दफा 121, गोजाम 80)।',
            'देरियै नाथाय बिजिरनायनि सिगां सुजुब्ला अफिसारा देरिखौ निमाहा होनानै रिटार्नखौ गोनां होन्ना सानो हायो (दफा 263(7)(c))। पर्टालनि e-Proceedings FAQआव नटिस मोननायनिफ्राय 15 सान लिरदों; नटिसनि तारिखखौ मान आरो गोख्रैयै फिन्नाय हो।',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'नोंथांनि रिटार्न',
    'Which return is it?':
        'बेयो माबे रिटार्न?',
    'Original, late or revised':
        'गुदि, देरियै होनाय एबा सुजुनाय',
    'Updated return':
        'आपडेटेड रिटार्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'आपडेटेड रिटार्न जायो बांसिन खाजनाजों दफा 263(6) (गोजाम 139(8A)) सिङाव होनाय रिटार्न',
    'Is any part of the return that applies to you left blank?':
        'नोंथांनि थाखाय गोनां रिटार्ननि मोनसे बाहागो लांदां थादोंना?',
    'Not sure':
        'थार गियाखै',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'मोनसे अनुसुचि, बाहागो, बिबुंथि एबा कलाम, मोनफ्रोम खोन्दोनि आय, गासै सोरोब आय आरो गासै आय लोगोसे',
    'Audit, tax paid and MAT credit':
        'अडिट, होखानाय खाजना आरो MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'नोंथांनि हिसाबनि दफा 63 सिङाव खाजना अडिट नांगौना?',
    'Old section 44AB':
        'गोजाम दफा 44AB',
    'Was the audit report filed before the return?':
        'अडिट रिपर्टआ रिटार्ननि सिगां होखानायमोना?',
    'Only if your accounts are audited':
        'नोंथांनि हिसाबनि अडिट जायोब्लासो',
    'Are the details of the tax you paid filled in?':
        'नोंथाङो होखानाय खाजनानि बिबुंथिखौ रिटार्नआव आफाखांदोंना?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'आपडेटेड रिटार्ननि थाखायलासो: दफा 267 (गोजाम 140B) सिङाव होखानाय खाजना, सुद, फि आरो बांसिन खाजना',
    'Do you claim MAT or AMT credit brought forward?':
        'नोंथाङो सिगांनि बोसोरनि MAT एबा AMT क्रेडिट नागिरदोंना?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'सिगांनि बोसोरफोराव होखानाय खमसिनै सोलायग्रा खाजना (MAT) एबा सोलायग्रा खमसिनै खाजना (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'बेयो नोंथांनि जोबथा रिटार्नआव सिगांथाङै लाबोनाय आरो मंजुर जानाय क्रेडिटजों गोरोबोना?',
    'Only if you claim MAT or AMT credit':
        'नोंथाङो MAT एबा AMT क्रेडिट नागिरब्लासो',
    'The defect notice':
        'गोरोनथिनि नटिस',
    'Date of the defect notice':
        'गोरोनथिनि नटिसनि तारिख',
    'Blank if you have not had one':
        'नटिस फैयाब्ला लांदां दोन',
    'Check as on':
        'बे तारिखआव नायसं',
    'Blank is today':
        'लांदां दोनब्ला दिनैनि तारिख',
    'Answer the questions to see the result.':
        'फिथाइ नुनो सोंनायफोरनि फिन्नाय हो।',
    'Check the dates.':
        'तारिखफोरखौ नायसं।',
    'Parts left blank (rule 166(1)(a))':
        'लांदां बाहागो (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'रिटार्ननि उनाव अडिट रिपर्ट (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'होखानाय खाजनानि बिबुंथि गैयि आपडेटेड रिटार्न (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT एबा AMT क्रेडिट गोरोबा (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटार्ननि लांदां थानाय बाहागोफोर',
    'Audit report not filed before the return':
        'अडिट रिपर्टआ रिटार्ननि सिगां होआखै',
    'Tax paid details missing in the updated return':
        'आपडेटेड रिटार्नआव होखानाय खाजनानि बिबुंथि गैया',
    'MAT or AMT credit does not match':
        'MAT एबा AMT क्रेडिट गोरोबा',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        "फर्मआव नोंथांनि आयनि थाखाय नुजानाय मोनफ्रोम अनुसुचि, बाहागो आरो कलाम आफाद, मोनफ्रोम खोन्दोनि आय, गासै सोरोब आय आरो गासै आय लोगोसे। बेनि उनाव सुजुनाय रिटार्न आपल'ड खालाम।",
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        "गिबियाव नोंथांनि चार्टार्ड एकाउन्टेन्टजों पर्टालआव खाजना अडिट रिपर्ट होहो। बेनि उनाव सुजुनाय रिटार्न आपल'ड खालाम, बेनि थाखाय बेयो रिपर्टनि उनाव फैयो।",
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'आपडेटेड रिटार्नआव खाजना, सुद, फि आरो बांसिन खाजनानि मोनफ्रोम चालान लिर। बेफोरखौ आपडेटेड रिटार्न होनायनि सिगांनो होनांगौ (दफा 267(1))।',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'नोंथांनि जोबथा रिटार्नआव सिगांथाङै लाबोनाय आरो बिफाननि जायखिजाया सोलायनायनि उनाव मंजुर जानाय क्रेडिटखौलासो नागिर, आरो रांखौ सुजु।',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'थार गियाखै: फर्मआव नोंथांनि आयनि थाखाय नुजानाय मोनफ्रोम अनुसुचि नाय, आरो गासै सोरोब आय आरो गासै आय आफादोंना नायसं।',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'थार गियाखै: नोंथाङो नागिरनाय क्रेडिटखौ जोबथा रिटार्नआव सिगांथाङै लाबोनाय क्रेडिटजों रुजु, बिफाननि जायखिजाया सोलायनायनि उनाव।',
    'Applies':
        'गोनां',
    'Does not apply':
        'गोनां नङा',
    'Not relevant':
        'सोमोन्दो गैया',
    'Last date to fix (15 days, section 263(7)(a))':
        'सुजुनायनि जोबथा तारिख (15 सान, दफा 263(7)(a))',
    'Days left':
        'थां सान',
    'Days late':
        'देरि जानाय सान',
    'If not fixed in time':
        'समाव सुजुयाब्ला',
    'Invalid return':
        'गोनां नङै रिटार्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'सुजुनाय रिटार्ननि समआ दासिमबो खेव थाब्ला दानो बेजों सुजु, नङाब्ला गोरोनथिनि नटिस फैनायनिफ्राय दसबां साननि सिङाव (दफा 263(7)(a))।',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटार्नआ नियम 166(1)नि बोनै सर्तजोंसो गोरोनथि गोनां जायो। सिङाव चिन्हा होनायफोरखौ नायसं।',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'बेबो नटिस फैब्ला, बेनि गेजेराव लिरनाय गोरोनथिखौ फरा आरो रिटार्ननि बै बाहागोखौ नायसं: नियम 166(1)आव बे बोनै सर्तनोसो दं।',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'समाव गोरोनथि सुजुयाब्ला रिटार्नखौ गोनां नङै होन्ना सानो, नोंथाङो होयासो बादि (दफा 263(7)(b))। जोंनि बुजिनायाव अब्ला देरियै एबा होयि रिटार्ननि सुद गोनां जानो हायो (दफा 423), आरो बै रिटार्ननि खहाखौ सिगांथाङै लाबोनो हाया (दफा 121)।',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'दसबां साननि उनाव नाथाय बिजिरनायनि सिगां सुजुब्ला, एसेसिं अफिसारा देरिखौ निमाहा होनो हायो (दफा 263(7)(c))।',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'दसबां सानखौ नटिसनि तारिखनि गाबोन सान निफ्राय सान खालामनाय जादों। पर्टालनि FAQआ बेखौ नटिस मोननाय सान निफ्राय सान खालामो: नोंथांनि नटिसनि तारिखखौ मान, आरो नांब्ला सम जोबनायनि सिगां बांसिन सम नागिर।',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'बर्डआ खायसे सुबुंनि थाखाय मोनसे सर्तखौ एखुनो एबा सोलायनो हायो (नियम 166(2))। बे बिलाइया बेबादि जानायखौ नायसंआ।',
    'How to answer the notice':
        'नटिसनि फिन्नाय माबोरै होनो',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'इ-फाइलिं पर्टालआव: Pending Actions, बेनि उनाव e-Proceedings, बेनि उनाव View Notice।',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        "Agree सायखनानै सुजुनाय रिटार्न आपल'ड खालाम, एबा Disagree सायखनानै रिटार्नआ मानो गोरोनथि गोनां नङा लिर।",
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID रैखा खालामना दोन, आरो सुजुनाय रिटार्नखौ इ-भेरिफाइ खालाम।',
    'Value':
        'बेसेन',
    'Notice explainer':
        'नटिस बुजि',
    'Revised return checker':
        'सुजुनाय रिटार्न नायसंनाय',
    'Tax audit checker':
        'खाजना अडिट नायसंनाय',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'नोंथांनि रिटार्नआव $1गोरोनथि$2 दं होन्ना नुयो'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'नोंथांनि रिटार्नआव $3 जायगाआव $1गोरोनथि$2 दं होन्ना नुयो'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'जाय बाहागोनि सोमोन्दै $1थार गियाखै$2, बेफोरखौ नायसं'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'बोनै सर्तनि गेजेराव मोनसेबो $1गोनां नङा$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1सिम सुजु: इ-फाइलिं पर्टालआव सुजुनाय रिटार्नजों नटिसनि फिन्नाय हो।'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'दसबां सानआ $1आव जोबबाय। बेबो सुजु: बिजिरनायनि सिगां एसेसिं अफिसारा रिटार्नखौ गोनां होन्ना सानो हायो (दफा 263(7)(c))।'),
    ('^(\\d+) days?$',
     '$1 सान'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
