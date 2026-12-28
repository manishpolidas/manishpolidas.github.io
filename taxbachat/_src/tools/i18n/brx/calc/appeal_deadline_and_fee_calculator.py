"""brx page brx/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='आपिलनि जोबथा तारिख आरो फि',
    title='इनकाम खाजना आपिलनि जोबथा तारिख आरो फि: कमिसनार (आपिल) आरो ट्राइबुनाल' + " | " + C.SITE_NAME,
    desc='इनकाम खाजना हुकुमनि सिनायथियाव आपिलनि जोबथा तारिख, फि, फर्म (Form 35 / 99 एबा Form 36 / 115) आरो सिगां होनांगौ खाजना, दफा 358 आरो 362 बादि।',
    blurb='इनकाम खाजना हुकुमनि सिनायथियाव आपिलनि जोबथा तारिख, फि, फर्म, आरो आपिलनि सिगां होनांगौ खाजना।',
    h1='आपिलनि जोबथा तारिख आरो फि',
    lede='खाजना थि खालामनाय, बानद्लाय एबा गुबुन हुकुमआ गोरोन्थि नुयो? बेखौ मोननाय तारिख हो। आपिलनि जोबथा तारिख, फि, फर्म, गिबि आपिलनि सिगां होनांगौ खाजना, आरो सुजुनाया (rectification) गोरलै जागोन नामा नुगोन।',
    small='थामजि सानखौ हुकुम मोननाय गाबोन सान निफ्राय सान खालामो, सरासनस्रा जायनाय बादि; बन्द सानआव गोग्लैनाय जोबथा सानखौ सिगांथाङा। बेयो समनि सीमानि लामा दिन्थिनाय, नोंथांनि गोजाथाइनि फैसला नङा। ' + SHORT,
    secs=[
        ('समनि सीमा, फि आरो फर्म', [
            'गिबि आपिल: कमिसनार (आपिल) एबा जइन्ट कमिसनार (आपिल)नि सिम Form 35 / 99 (नियम 167), इ-फाइलिं पर्टालआव, नागिरनायनि नटिस एबा हुकुम मोननायनिफ्राय 30 साननि सिङाव (इनकाम-खाजना आइन, 2025नि दफा 358(3); गोजाम 249)। फि (दफा 358(2)): गासै आय ₹1,00,000सिम ₹250, ₹2,00,000सिम ₹500, बेनिख्रुइ बांसिन ₹1,000; गासै आयनि सोमोन्दै नङाब्ला ₹250।',
            'आपिल ट्राइबुनाल: Form 36 / 115 (नियम 193), हुकुम मोननाय दाननि जोबनायनिफ्राय नैदाननि सिङाव (दफा 362(3); गोजाम 253)। फि (दफा 362(6)): ₹500, ₹1,500, एबा थि खालामनाय आयनि 1%, बांसिनबाव ₹10,000; गुबुन जायगायाव ₹500। देरिआव आपिलखौ गोनां जाहोन थाब्लासो मानो (दफा 358(5), 362(5))।',
        ]),
        ('सिगांनो खाजना हो, आरो निमाहानि आबेदन', [
            'गावनि रिटार्ननि आयनि खाजना होब्लासो गिबि आपिलखौ मानो (दफा 358(6)(a)); रिटार्न गैयाब्ला होनांगौ एडभान्स खाजनानि समान रां, जेरावनिफ्राय कमिसनार (आपिल)आ निमाहा होनो हायो (दफा 358(7))।',
            'दफा 440नि सिङाव आपिलनि सोलायाव बानद्लायनि निमाहा नागिरनो हायो (फाइनान्स आइन, 2026आ दफा 440 सोलायदों)। नेवसिब्ला आबेदननिफ्राय नेवसिनायसिम सानफोरखौ थामजि सानआव सान खालामा (दफा 358(4)); मानब्ला आपिल होनो हाया। बे फैसलाखौ चार्टार्ड एकाउन्टेन्टजों लाखो।',
        ]),
        ('सुजुनाय नामा आपिल?', [
            'सुजुनाया (rectification) (दफा 287, गोजाम 154) रेकर्डनि गोसारै नुनाय गोरोनथिखौ सुजुयो, जेरै गोग्लैनाय TDS क्रेडिट। फि गैया; हुकुमनि रां बोसोरनि जोबनायनिफ्राय ब्रै बोसोरसिम नागिरनो हायो (दफा 287(8))।',
            'आपिलआ गोरोब्लायाखै थाखाय। जोंनि बुजिनायाव सुजुनाय नागिरब्ला आपिलनि समआ थादोना, बेनिखाय गोनांथि जायोब्ला समआव आपिलबो हो।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'हुकुम',
    'Where does the appeal go?':
        'आपिलआ बबेआव थांगोन?',
    'Commissioner (Appeals)':
        'कमिसनार (आपिल)',
    'Appellate Tribunal':
        'आपिल ट्राइबुनाल',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'एसेसिं अफिसारनि हुकुमनि सिनायथियाव गिबि आपिलआ कमिसनार (आपिल) एबा जइन्ट कमिसनार (आपिल)नि सिम थांगौ। बिसोरनि हुकुमनि सिनायथियाव आपिलआ आपिल ट्राइबुनालआव थांगौ।',
    'What is the order?':
        'हुकुमआ माबादि?',
    'Assessment or reassessment':
        'खाजना थि खालामनाय एबा फिन थि खालामनाय',
    'Penalty order':
        'बानद्लायनि हुकुम',
    'Intimation that changed your return':
        'नोंथांनि रिटार्न सोलायनाय फोरमायनाय',
    'Rectification order':
        'सुजुनायनि (rectification) हुकुम',
    'TDS or TCS order':
        'TDS एबा TCSनि हुकुम',
    'Other order':
        'गुबुन हुकुम',
    'Used for an appeal to the Commissioner (Appeals)':
        'कमिसनार (आपिल)नि सिम आपिलनि थाखाय बाहायनाय जायो',
    'Date you received it':
        'नोंथाङो मोननाय तारिख',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'थि खालामनाय एबा बानद्लायनि थाखाय, नागिरनायनि नटिस (notice of demand) मोननाय तारिख; गुबुन हुकुमनि थाखाय, हुकुम मोननाय तारिख',
    'Check as on':
        'बे तारिखआव नायसं',
    'Blank is today':
        'लांदां दोनब्ला दिनैनि तारिख',
    'Fee':
        'फि',
    'Total income in the order':
        'हुकुमआव गासै आयखौ',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'एसेसिं अफिसारा सान खालामबाय बादि। आपिलआ गासै आयनि सोमोन्दै नङाब्ला लांदां दोन',
    'Tax to pay before a first appeal':
        'गिबि आपिलनि सिगां होनांगौ खाजना',
    'Did you file a return for that year?':
        'नोंथाङो बै बोसोरनि रिटार्न होदोंमोना?',
    'Tax due on the income in your return':
        'नोंथांनि रिटार्ननि आयनि सायाव होनांगौ खाजना',
    'Tax on the income you returned, before TDS and other payments':
        'नोंथाङो दिन्थिफुंनाय आयनि सायाव खाजना, TDS आरो गुबुन होनायनि सिगां',
    'Tax already paid for that year':
        'बै बोसोरनि थाखाय सिगांनो होखानाय खाजना',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, एडभान्स खाजना आरो गावनो थि खालामनाय खाजना',
    'Waiver application (section 440)':
        'निमाहा होनायनि आबेदन (दफा 440)',
    'Date you applied for the waiver':
        'निमाहानि थाखाय आबेदन होनाय तारिख',
    'Date the rejection reached you':
        'नेवसिनायखौ मोननाय तारिख',
    'Blank if there is no decision yet':
        'दासिमबो फैसला जायाखैब्ला लांदां दोन',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'एसेसिं अफिसारनिफ्राय बानद्लायनि निमाहा नागिरब्लासो',
    'Your appeal':
        'नोंथांनि आपिल',
    'Enter the date you received the order.':
        'हुकुम मोननाय तारिख हो।',
    'Check the dates.':
        'तारिखफोरखौ नायसं।',
    'Enter the date you applied for the waiver as well.':
        'निमाहानि आबेदननि तारिखबो हो।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तारिखफोरखौ नायसं: निमाहानि आबेदनआ हुकुमनि उनाव फैयो, आरो नेवसिनायआ आबेदननि उनाव।',
    'Amounts can’t be below zero.':
        'रां बिबांआ लाओनि खिथि गाहायाव जाया।',
    'Appeal not about total income':
        'आपिलआ गासै आयनि सोमोन्दै नङा',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'नोंथांनि निमाहानि आबेदनआ थामजि सान जोबनाय उनाव होनाय जादों, बेनिखाय मोनसेबो सम दोनखारनाय जाया।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        "दफा 440नि निमाहानि आबेदनआ थि खालामनाय एबा बानद्लायनि हुकुमआवल' सम थादोनो, बेनिखाय बेनि तारिखफोरखौ बेयाव लानाय जायाखै।",
    'Time paused while your waiver application is pending':
        'निमाहानि आबेदनआ थानायसिम समआ थादों',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'आबेदनखौ नेवसिब्ला, नेवसिनायखौ मोननाय गाबोन सान निफ्राय थां सानफोरखौ फिन सान खालामगोन (दफा 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'इ-फाइलिं पर्टालआव कमिसनार (आपिल)नि सिम Form 35 / 99 हो।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'आपिल ट्राइबुनालआव Form 36 / 115 हो।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        "देरि निमाहा होनायनि आरज'जों नोंथाङो दासिमबो आपिल होनो हायो। गोनां जाहोन थाब्लासो बेखौ मानो (दफा 358(5))।",
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        "देरि निमाहा होनायनि आरज'जों नोंथाङो दासिमबो आपिल होनो हायो। गोनां जाहोन थाब्लासो बेखौ मानो (दफा 362(5))।",
    'Appeal to':
        'आपिल सोरनि सिम',
    'Form':
        'फर्म',
    'Time limit':
        'समनि सीमा',
    '30 days, section 358(3)':
        '30 सान, दफा 358(3)',
    'Two months, section 362(3)':
        'नैदान, दफा 362(3)',
    'Days left once the rejection reaches you':
        'नेवसिनाय मोननाय उनाव थां सान',
    'Last date':
        'जोबथा तारिख',
    'Days left':
        'थां सान',
    'Days late':
        'देरि जानाय सान',
    'Waiver application days left out (section 358(4))':
        'निमाहानि आबेदनाव दोनखारनाय सान (दफा 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'निमाहानि आबेदननि जोबथा तारिख (दफा 440(2))',
    'Appeal fee':
        'आपिलनि फि',
    'Pay before filing (section 358(6))':
        'आपिलनि सिगां हो (दफा 358(6))',
    'Advance tax due':
        'होनांगौ एडभान्स खाजना',
    'Rectification open until (section 287(8))':
        'सुजुनाया बे तारिखसिम खेवनाय (दफा 287(8))',
    'Form 35 / 99':
        'फर्म 35 / 99',
    'Form 36 / 115':
        'फर्म 36 / 115',
    'As you entered':
        'नोंथाङो लिरनाय बादि',
    'Less tax already paid':
        'होखारनाय: सिगांनो होखानाय खाजना',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, एडभान्स आरो गावनो थि खालामनाय खाजना',
    'Pay before filing':
        'आपिलनि सिगां हो',
    'Not less than zero':
        'लाओनि खिथि गाहायाव नङा',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'नोंथाङो रिटार्न होआखै, बेनिखाय आपिलनि सिगां बै बोसोरनि होनांगौ एडभान्स खाजनानि समान रां हो, एबा कमिसनार (आपिल)निफ्राय निमाहा नागिर (दफा 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'सुजुनाया रेकर्डआव गोसारै नुनाय गोरोनथि गैयि थाखाय, आरो ब्रै बोसोरखौ हुकुम होनाय रां बोसोरनि जोबनायनिफ्राय सान खालामो: सायनि तारिखआ बेखौ हुकुम मोननाय बोसोर होन्ना लादों।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'थामजि सान एबा नैदानखौ हुकुम मोननाय गाबोन सान निफ्राय सान खालामनाय जादों। जोबथा सानआ रबिबार एबा बन्द सान जायोब्ला, बेनि सिगांनो आपिल हो।',
    'Before you file':
        'आपिल होनायनि सिगां',
    'Keep the order, the notice of demand and the date each reached you.':
        'हुकुम, नागिरनायनि नटिस आरो मोनफ्रोमबो मोननाय तारिखखौ रैखा खालामना दोन।',
    'Pay the tax on your own return first, and keep the challan.':
        'गिबियावनो गावनि रिटार्ननि खाजना हो, आरो चालान दोन।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'कमिसनार (आपिल)नि हुकुम आरो नोंथांनि Form 35 / 99नि आपिलखौ दोन।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'आपिलनि जाहोन (grounds of appeal) लिर: नोंथाङो मानि नङा मोनफ्रोम खौरां गुबुन गुबुन सारियाव।',
    'Value':
        'बेसेन',
    'Notice explainer':
        'नटिस बुजि',
    'Revised return checker':
        'सुजुनाय रिटार्न नायसंनाय',
    'Intimation checker':
        'फोरमायनाय (intimation) नायसंनाय',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'आपिलनि जोबथा तारिख: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'आपिलनि समआ $1$2$3आव जोबबाय'),
    ('^(\\d+) days?$',
     '$1 सान'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'गासै आय $1सिम'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'गासै आय $1निख्रुइ बांसिन'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'गासै आयनि $1, बांसिनबाव $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'गासै आयनि $1, उनाव आबुं रां सिम'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ट्राइबुनालनिफ्राय नागिरनाय थादोननाय (stay of demand) नागिरनो $1 बांसिन (दफा 362(8))। दफा 358(6) बादि आपिलनि सिगां गावनि रिटार्ननि खाजना होनांगौ: बेयो गिबि आपिलआवनो जाबाय।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 फि हो आरो इ-फाइलिं पर्टालआव Form 35 / 99 हो।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 फि हो आरो ट्राइबुनालआव Form 36 / 115 हो।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'नटिसआ समाव फैदोंना?'})
# ---- END round-64 tax-time-limits-checker
