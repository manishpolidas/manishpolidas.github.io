"""ne page ne/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='पुनरावेदनको अन्तिम मिति र दस्तुर',
    title='आयकर पुनरावेदनको अन्तिम मिति र दस्तुर: आयुक्त (पुनरावेदन) र न्यायाधिकरण' + " | " + C.SITE_NAME,
    desc='आयकर आदेशविरुद्ध पुनरावेदनको अन्तिम मिति, दस्तुर, फारम (Form 35 / 99 वा Form 36 / 115) र पहिले तिर्नुपर्ने कर, धारा 358 र 362 अनुसार।',
    blurb='आयकर आदेशविरुद्ध पुनरावेदनको अन्तिम मिति, दस्तुर, फारम, र पुनरावेदनअघि तिर्नुपर्ने कर।',
    h1='पुनरावेदनको अन्तिम मिति र दस्तुर',
    lede='कर निर्धारण, जरिवाना वा अर्को आदेश गलत लाग्छ? त्यो पाएको मिति हाल्नुहोस्। पुनरावेदनको अन्तिम मिति, दस्तुर, फारम, पहिलो पुनरावेदनअघि तिर्नुपर्ने कर, र सच्याउने (rectification) बाटो सजिलो हुन्छ कि हुँदैन देख्नुहुनेछ।',
    small='तीस दिन आदेश पाएको भोलिपल्टदेखि गनिन्छ, सामान्यतया जस्तै; बिदामा पर्ने अन्तिम दिन सारिँदैन। यो समय सीमाको मार्गदर्शन हो, तपाईंको मुद्दाको फैसला होइन। ' + SHORT,
    secs=[
        ('समय सीमा, दस्तुर र फारम', [
            'पहिलो पुनरावेदन: आयुक्त (पुनरावेदन) वा संयुक्त आयुक्त (पुनरावेदन) कहाँ Form 35 / 99 मा (नियम 167), ई-फाइलिङ पोर्टलमा, माग सूचना वा आदेश पाएको 30 दिनभित्र (आयकर ऐन, 2025 को धारा 358(3); पुरानो 249)। दस्तुर (धारा 358(2)): कुल आय ₹1,00,000 सम्म ₹250, ₹2,00,000 सम्म ₹500, त्यसभन्दा माथि ₹1,000; कुल आयबारे नभए ₹250।',
            'पुनरावेदन न्यायाधिकरण: Form 36 / 115 (नियम 193), आदेश पाएको महिनाको अन्त्यदेखि दुई महिनाभित्र (धारा 362(3); पुरानो 253)। दस्तुर (धारा 362(6)): ₹500, ₹1,500, वा निर्धारित आयको 1%, बढीमा ₹10,000; अरू अवस्थामा ₹500। ढिलो पुनरावेदन पर्याप्त कारण भए मात्र स्वीकार हुन्छ (धारा 358(5), 362(5))।',
        ]),
        ('पहिले कर तिर्नुहोस्, र छुटको निवेदन', [
            'आफ्नो रिटर्नको आयमा कर तिरेपछि मात्र पहिलो पुनरावेदन स्वीकार हुन्छ (धारा 358(6)(a)); रिटर्न नभए बाँकी अग्रिम कर बराबरको रकम, जसबाट आयुक्त (पुनरावेदन) ले छुट दिन सक्छन् (धारा 358(7))।',
            'धारा 440 अनुसार पुनरावेदनको सट्टा जरिवाना छुट माग्न सकिन्छ (वित्त ऐन, 2026 ले धारा 440 बदलेको छ)। अस्वीकार भए निवेदनदेखि अस्वीकृतिसम्मका दिन तीस दिनमा गनिँदैनन् (धारा 358(4)); स्वीकृत भए पुनरावेदन गर्न पाइँदैन। यो निर्णय चार्टर्ड एकाउन्टेन्टसँग गर्नुहोस्।',
        ]),
        ('सच्याउने कि पुनरावेदन?', [
            'सच्याउने (rectification) (धारा 287, पुरानो 154) ले रेकर्डको प्रस्ट गल्ती सच्याउँछ, जस्तै छुटेको TDS क्रेडिट। दस्तुर छैन; आदेशको आर्थिक वर्षको अन्त्यदेखि चार वर्षसम्म माग्न सकिन्छ (धारा 287(8))।',
            'पुनरावेदन असहमतिका लागि हो। हाम्रो बुझाइमा सच्याउन माग्दा पुनरावेदनको समय रोकिँदैन, त्यसैले आवश्यक भए समयमै पुनरावेदन पनि गर्नुहोस्।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Where does the appeal go?':
        'पुनरावेदन कहाँ जान्छ?',
    'Commissioner (Appeals)':
        'आयुक्त (पुनरावेदन)',
    'Appellate Tribunal':
        'पुनरावेदन न्यायाधिकरण',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'कर निर्धारण अधिकारी (Assessing Officer) को आदेशविरुद्ध पहिलो पुनरावेदन आयुक्त (पुनरावेदन) वा संयुक्त आयुक्त (पुनरावेदन) कहाँ जान्छ। उनीहरूको आदेशविरुद्ध पुनरावेदन पुनरावेदन न्यायाधिकरणमा जान्छ।',
    'What is the order?':
        'आदेश कस्तो प्रकारको हो?',
    'Assessment or reassessment':
        'कर निर्धारण वा पुनर्निर्धारण',
    'Penalty order':
        'जरिवानाको आदेश',
    'Intimation that changed your return':
        'तपाईंको रिटर्न बदलेको सूचना',
    'Rectification order':
        'सच्याउने (rectification) आदेश',
    'TDS or TCS order':
        'TDS वा TCS को आदेश',
    'Other order':
        'अर्को आदेश',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्त (पुनरावेदन) कहाँ पुनरावेदनका लागि प्रयोग हुन्छ',
    'Date you received it':
        'तपाईंले पाएको मिति',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'निर्धारण वा जरिवानाका लागि, माग सूचना (notice of demand) पाएको मिति; अरू आदेशका लागि, आदेश पाएको मिति',
    'Check as on':
        'यो मितिमा जाँच्नुहोस्',
    'Blank is today':
        'खाली छोडे आजको मिति',
    'Fee':
        'दस्तुर',
    'Total income in the order':
        'आदेशमा कुल आय',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'कर निर्धारण अधिकारीले निकालेअनुसार। पुनरावेदन कुल आयबारे होइन भने खाली छोड्नुहोस्',
    'Tax to pay before a first appeal':
        'पहिलो पुनरावेदनअघि तिर्नुपर्ने कर',
    'Did you file a return for that year?':
        'के तपाईंले त्यो वर्षको रिटर्न भर्नुभएको थियो?',
    'Tax due on the income in your return':
        'तपाईंको रिटर्नको आयमा लाग्ने कर',
    'Tax on the income you returned, before TDS and other payments':
        'तपाईंले देखाएको आयमा कर, TDS र अरू भुक्तानीअघि',
    'Tax already paid for that year':
        'त्यो वर्षका लागि पहिल्यै तिरेको कर',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, अग्रिम कर र स्व-निर्धारण कर',
    'Waiver application (section 440)':
        'छुटको निवेदन (धारा 440)',
    'Date you applied for the waiver':
        'छुटका लागि निवेदन दिएको मिति',
    'Date the rejection reached you':
        'अस्वीकृति पाएको मिति',
    'Blank if there is no decision yet':
        'अझै निर्णय भएको छैन भने खाली छोड्नुहोस्',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'कर निर्धारण अधिकारीसँग जरिवाना छुट मागेको भए मात्र',
    'Your appeal':
        'तपाईंको पुनरावेदन',
    'Enter the date you received the order.':
        'आदेश पाएको मिति हाल्नुहोस्।',
    'Check the dates.':
        'मितिहरू जाँच्नुहोस्।',
    'Enter the date you applied for the waiver as well.':
        'छुटको निवेदनको मिति पनि हाल्नुहोस्।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'मितिहरू जाँच्नुहोस्: छुटको निवेदन आदेशपछि आउँछ, र अस्वीकृति निवेदनपछि।',
    'Amounts can’t be below zero.':
        'रकम शून्यभन्दा कम हुन सक्दैन।',
    'Appeal not about total income':
        'पुनरावेदन कुल आयबारे होइन',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'तपाईंको छुटको निवेदन तीस दिन सकिएपछि दिइयो, त्यसैले कुनै समय छुट्दैन।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'धारा 440 को छुटको निवेदनले निर्धारण वा जरिवानाको आदेशमा मात्र समय रोक्छ, त्यसैले त्यसका मितिहरू यहाँ लिइएनन्।',
    'Time paused while your waiver application is pending':
        'छुटको निवेदन विचाराधीन रहुन्जेल समय रोकिएको छ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'निवेदन अस्वीकार भए, अस्वीकृति पाएको भोलिपल्टदेखि बाँकी दिन फेरि गनिन्छन् (धारा 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फाइलिङ पोर्टलमा आयुक्त (पुनरावेदन) कहाँ Form 35 / 99 भर्नुहोस्।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'पुनरावेदन न्यायाधिकरणमा Form 36 / 115 भर्नुहोस्।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ढिलाइ माफीको अनुरोधसहित तपाईं अझै पुनरावेदन गर्न सक्नुहुन्छ। पर्याप्त कारण भए मात्र स्वीकार हुन्छ (धारा 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ढिलाइ माफीको अनुरोधसहित तपाईं अझै पुनरावेदन गर्न सक्नुहुन्छ। पर्याप्त कारण भए मात्र स्वीकार हुन्छ (धारा 362(5))।',
    'Appeal to':
        'पुनरावेदन कसकहाँ',
    'Form':
        'फारम',
    'Time limit':
        'समय सीमा',
    '30 days, section 358(3)':
        '30 दिन, धारा 358(3)',
    'Two months, section 362(3)':
        'दुई महिना, धारा 362(3)',
    'Days left once the rejection reaches you':
        'अस्वीकृति पाएपछि बाँकी दिन',
    'Last date':
        'अन्तिम मिति',
    'Days left':
        'बाँकी दिन',
    'Days late':
        'ढिलाइका दिन',
    'Waiver application days left out (section 358(4))':
        'छुटको निवेदनका नगनिएका दिन (धारा 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'छुटको निवेदनको अन्तिम मिति (धारा 440(2))',
    'Appeal fee':
        'पुनरावेदन दस्तुर',
    'Pay before filing (section 358(6))':
        'पुनरावेदनअघि तिर्नुहोस् (धारा 358(6))',
    'Advance tax due':
        'बाँकी अग्रिम कर',
    'Rectification open until (section 287(8))':
        'सच्याउने बाटो यो मितिसम्म खुला (धारा 287(8))',
    'Form 35 / 99':
        'फारम 35 / 99',
    'Form 36 / 115':
        'फारम 36 / 115',
    'As you entered':
        'तपाईंले हालेअनुसार',
    'Less tax already paid':
        'घटाउ: पहिल्यै तिरेको कर',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, अग्रिम र स्व-निर्धारण कर',
    'Pay before filing':
        'पुनरावेदनअघि तिर्नुहोस्',
    'Not less than zero':
        'शून्यभन्दा कम होइन',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'तपाईंले रिटर्न भर्नुभएन, त्यसैले पुनरावेदनअघि त्यो वर्षको बाँकी अग्रिम कर बराबरको रकम तिर्नुहोस्, वा आयुक्त (पुनरावेदन) सँग छुट माग्नुहोस् (धारा 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'सच्याउने काम रेकर्डमा प्रस्ट देखिने गल्तीका लागि हो, र चार वर्ष आदेश पारित भएको आर्थिक वर्षको अन्त्यदेखि गनिन्छ: माथिको मितिले त्यसलाई आदेश पाएको वर्ष मानेको छ।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'तीस दिन वा दुई महिना आदेश पाएको भोलिपल्टदेखि गनिएको हो। अन्तिम दिन आइतबार वा बिदा परे, त्यसअघि नै पुनरावेदन गर्नुहोस्।',
    'Before you file':
        'पुनरावेदनअघि',
    'Keep the order, the notice of demand and the date each reached you.':
        'आदेश, माग सूचना र प्रत्येक पाएको मिति सुरक्षित राख्नुहोस्।',
    'Pay the tax on your own return first, and keep the challan.':
        'पहिले आफ्नो रिटर्नको कर तिर्नुहोस्, र चलान राख्नुहोस्।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्त (पुनरावेदन) को आदेश र आफ्नो Form 35 / 99 पुनरावेदन राख्नुहोस्।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'पुनरावेदनका आधार (grounds of appeal) लेख्नुहोस्: असहमत हरेक कुरा छुट्टै लाइनमा।',
    'Value':
        'मान',
    'Notice explainer':
        'सूचना बुझ्नुहोस्',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'Intimation checker':
        'जानकारी (intimation) जाँच',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'पुनरावेदनको अन्तिम मिति: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'पुनरावेदनको समय $1$2$3 मा सकियो'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'कुल आय $1 सम्म'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'कुल आय $1 भन्दा बढी'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'कुल आयको $1, बढीमा $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'कुल आयको $1, माथिको पूरा रुपैयाँसम्म'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'न्यायाधिकरणसँग माग रोक्का (stay of demand) माग्न थप $1 लाग्छ (धारा 362(8))। धारा 358(6) अनुसार पुनरावेदनअघि आफ्नो रिटर्नको कर तिर्नुपर्छ: त्यो पहिलो पुनरावेदनमै भइसक्यो।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 दस्तुर तिर्नुहोस् र ई-फाइलिङ पोर्टलमा Form 35 / 99 भर्नुहोस्।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 दस्तुर तिर्नुहोस् र न्यायाधिकरणमा Form 36 / 115 भर्नुहोस्।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'के सूचना समयमै आयो?'})
# ---- END round-64 tax-time-limits-checker
