"""hi page hi/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अपील की आख़िरी तारीख़ और फ़ीस',
    title='आयकर अपील की आख़िरी तारीख़ और फ़ीस: आयुक्त (अपील) और न्यायाधिकरण' + " | " + C.SITE_NAME,
    desc='आयकर आदेश पर अपील की आख़िरी तारीख़, फ़ीस, फ़ॉर्म (Form 35 / 99 या Form 36 / 115) और पहले भरने वाला कर, धारा 358 और 362 के हिसाब से।',
    blurb='आयकर आदेश पर अपील की आख़िरी तारीख़, फ़ीस, फ़ॉर्म, और अपील से पहले भरने वाला कर।',
    h1='अपील की आख़िरी तारीख़ और फ़ीस',
    lede='निर्धारण, जुर्माने या किसी और आदेश को ग़लत मानते हैं? वह आपको किस तारीख़ को मिला, डालें। आपको अपील की आख़िरी तारीख़, फ़ीस, फ़ॉर्म, पहली अपील से पहले भरने वाला कर, और यह दिखेगा कि क्या सुधार (rectification) आसान रहेगा।',
    small='तीस दिन आदेश मिलने के अगले दिन से गिने जाते हैं, जैसा आम तौर पर होता है, और छुट्टी पर पड़ने वाला आख़िरी दिन आगे नहीं खिसकाया जाता। यह समय सीमा की गाइड है, आपके मामले पर फ़ैसला नहीं। ' + SHORT,
    secs=[
        ('समय सीमा, फ़ीस और फ़ॉर्म', [
            'पहली अपील आयुक्त (अपील) या संयुक्त आयुक्त (अपील) के पास Form 35 / 99 पर (नियम 167), ई-फ़ाइलिंग पोर्टल पर। समय: निर्धारण या जुर्माने में माँग नोटिस मिलने से, और बाक़ी आदेशों में आदेश मिलने से 30 दिन (आयकर अधिनियम, 2025 की धारा 358(3); पुरानी 249)।',
            'पहली अपील की फ़ीस (धारा 358(2)): अधिकारी की निकाली कुल आय ₹1,00,000 तक हो तो ₹250, ₹2,00,000 तक ₹500, उससे ऊपर ₹1,000; अपील कुल आय के बारे में न हो तो ₹250।',
            'अपीलीय न्यायाधिकरण के पास अपील Form 36 / 115 पर (नियम 193), उस महीने के अंत से दो महीने के अंदर जिसमें आदेश मिला (धारा 362(3); पुरानी 253)। फ़ीस (धारा 362(6)): ₹500, ₹1,500, या निर्धारित आय का 1%, अधिकतम ₹10,000; बाक़ी मामलों में ₹500।',
            'देर से अपील सिर्फ़ ठोस वजह होने पर मानी जाती है (धारा 358(5) और 362(5))।',
        ]),
        ('पहले कर भरें, और छूट का आवेदन', [
            'पहली अपील तभी मानी जाती है जब अपने रिटर्न की आय पर बनता कर भर दिया गया हो (धारा 358(6)(a))। रिटर्न न भरा हो तो उस साल के बकाया अग्रिम कर के बराबर रक़म; आयुक्त (अपील) इससे छूट दे सकते हैं (धारा 358(7))।',
            'धारा 440 के तहत आप अपील की जगह निर्धारण अधिकारी से जुर्माने की छूट माँग सकते हैं (वित्त अधिनियम, 2026 ने धारा 440 बदली है)। आवेदन अस्वीकार हो तो आवेदन से अस्वीकृति तक के दिन तीस दिनों में नहीं गिने जाते (धारा 358(4))। मंज़ूर हो जाए तो अपील नहीं हो सकती। यह फ़ैसला चार्टर्ड अकाउंटेंट के साथ करें।',
        ]),
        ('सुधार या अपील?', [
            'सुधार (rectification) (धारा 287, पुरानी 154) रिकॉर्ड पर साफ़ दिखती ग़लती ठीक करता है, जैसे छूटा TDS क्रेडिट या जोड़ की ग़लती। इसकी कोई फ़ीस नहीं, और यह उस वित्त वर्ष के अंत से चार साल तक माँगा जा सकता है जिसमें आदेश पारित हुआ (धारा 287(8))।',
            'अपील असहमति के लिए है: अधिकारी ने तथ्य या क़ानून को अलग पढ़ा। हमारी समझ में सुधार माँगने से अपील का समय नहीं रुकता, इसलिए ज़रूरत हो तो समय पर अपील भी करें।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Where does the appeal go?':
        'अपील कहाँ जाएगी?',
    'Commissioner (Appeals)':
        'आयुक्त (अपील)',
    'Appellate Tribunal':
        'अपीलीय न्यायाधिकरण',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'निर्धारण अधिकारी (Assessing Officer) के आदेश पर पहली अपील आयुक्त (अपील) या संयुक्त आयुक्त (अपील) के पास जाती है। उनके आदेश पर अपील अपीलीय न्यायाधिकरण (Appellate Tribunal) के पास जाती है।',
    'What is the order?':
        'आदेश किस तरह का है?',
    'Assessment or reassessment':
        'निर्धारण या पुनर्निर्धारण',
    'Penalty order':
        'जुर्माने का आदेश',
    'Intimation that changed your return':
        'सूचना जिसने आपका रिटर्न बदला',
    'Rectification order':
        'सुधार (rectification) का आदेश',
    'TDS or TCS order':
        'TDS या TCS का आदेश',
    'Other order':
        'कोई और आदेश',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्त (अपील) के पास अपील के लिए काम आता है',
    'Date you received it':
        'आपको मिलने की तारीख़',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'निर्धारण या जुर्माने के लिए, माँग नोटिस (notice of demand) मिलने की तारीख़; किसी और आदेश के लिए, आदेश मिलने की तारीख़',
    'Check as on':
        'इस तारीख़ पर जाँचें',
    'Blank is today':
        'खाली छोड़ें तो आज की तारीख़',
    'Fee':
        'फ़ीस',
    'Total income in the order':
        'आदेश में कुल आय',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'जैसी निर्धारण अधिकारी ने निकाली। अपील कुल आय के बारे में न हो तो खाली छोड़ें',
    'Tax to pay before a first appeal':
        'पहली अपील से पहले भरने वाला कर',
    'Did you file a return for that year?':
        'क्या आपने उस साल का रिटर्न भरा था?',
    'Tax due on the income in your return':
        'आपके रिटर्न की आय पर बनता कर',
    'Tax on the income you returned, before TDS and other payments':
        'आपकी बताई आय पर कर, TDS और दूसरे भुगतानों से पहले',
    'Tax already paid for that year':
        'उस साल का पहले से भरा कर',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, अग्रिम कर और स्व-निर्धारण कर',
    'Waiver application (section 440)':
        'छूट का आवेदन (धारा 440)',
    'Date you applied for the waiver':
        'छूट के लिए आवेदन की तारीख़',
    'Date the rejection reached you':
        'अस्वीकृति मिलने की तारीख़',
    'Blank if there is no decision yet':
        'अभी कोई फ़ैसला न हुआ हो तो खाली छोड़ें',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'सिर्फ़ तब, जब आपने निर्धारण अधिकारी से जुर्माने की छूट माँगी हो',
    'Your appeal':
        'आपकी अपील',
    'Enter the date you received the order.':
        'आदेश मिलने की तारीख़ डालें।',
    'Check the dates.':
        'तारीख़ें जाँचें।',
    'Enter the date you applied for the waiver as well.':
        'छूट के आवेदन की तारीख़ भी डालें।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तारीख़ें जाँचें: छूट का आवेदन आदेश के बाद आता है, और अस्वीकृति आवेदन के बाद।',
    'Amounts can’t be below zero.':
        'रक़में शून्य से कम नहीं हो सकतीं।',
    'Appeal not about total income':
        'अपील कुल आय के बारे में नहीं',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'आपका छूट का आवेदन तीस दिन ख़त्म होने के बाद किया गया, इसलिए उससे कोई समय नहीं छूटता।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'धारा 440 का छूट का आवेदन सिर्फ़ निर्धारण या जुर्माने के आदेश पर समय रोकता है, इसलिए उसकी दी गई तारीख़ें यहाँ नहीं ली गईं।',
    'Time paused while your waiver application is pending':
        'छूट का आवेदन लंबित है, तब तक समय रुका है',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'अगर आवेदन अस्वीकार हुआ, तो बचे दिन अस्वीकृति मिलने के अगले दिन से फिर गिने जाएँगे (धारा 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फ़ाइलिंग पोर्टल पर आयुक्त (अपील) के पास Form 35 / 99 भरें।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'अपीलीय न्यायाधिकरण के पास Form 36 / 115 भरें।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'आप अब भी अपील कर सकते हैं, देरी माफ़ करने की अर्ज़ी के साथ। यह सिर्फ़ ठोस वजह होने पर मानी जाती है (धारा 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'आप अब भी अपील कर सकते हैं, देरी माफ़ करने की अर्ज़ी के साथ। यह सिर्फ़ ठोस वजह होने पर मानी जाती है (धारा 362(5))।',
    'Appeal to':
        'अपील किसके पास',
    'Form':
        'फ़ॉर्म',
    'Time limit':
        'समय सीमा',
    '30 days, section 358(3)':
        '30 दिन, धारा 358(3)',
    'Two months, section 362(3)':
        'दो महीने, धारा 362(3)',
    'Days left once the rejection reaches you':
        'अस्वीकृति मिलने के बाद बचे दिन',
    'Last date':
        'आख़िरी तारीख़',
    'Days left':
        'बचे दिन',
    'Days late':
        'देर के दिन',
    'Waiver application days left out (section 358(4))':
        'छूट के आवेदन के दिन, जो नहीं गिने गए (धारा 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'छूट के आवेदन की आख़िरी तारीख़ (धारा 440(2))',
    'Appeal fee':
        'अपील की फ़ीस',
    'Pay before filing (section 358(6))':
        'अपील से पहले भरें (धारा 358(6))',
    'Advance tax due':
        'बकाया अग्रिम कर',
    'Rectification open until (section 287(8))':
        'सुधार इस तारीख़ तक खुला (धारा 287(8))',
    'Form 35 / 99':
        'फ़ॉर्म 35 / 99',
    'Form 36 / 115':
        'फ़ॉर्म 36 / 115',
    'As you entered':
        'जैसा आपने डाला',
    'Less tax already paid':
        'घटा: पहले से भरा कर',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, अग्रिम और स्व-निर्धारण कर',
    'Pay before filing':
        'अपील से पहले भरें',
    'Not less than zero':
        'शून्य से कम नहीं',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'आपने रिटर्न नहीं भरा, इसलिए अपील से पहले उस साल के बकाया अग्रिम कर के बराबर रक़म भरें, या आयुक्त (अपील) से इसकी छूट माँगें (धारा 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'सुधार रिकॉर्ड पर साफ़ दिखती ग़लती के लिए है, और चार साल उस वित्त वर्ष के अंत से गिने जाते हैं जिसमें आदेश पारित हुआ: ऊपर की तारीख़ उसे वह साल मानती है जिसमें आदेश आपको मिला।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'तीस दिन या दो महीने आदेश मिलने के अगले दिन से गिने गए हैं। आख़िरी दिन रविवार या छुट्टी हो, तो उससे पहले अपील करें।',
    'Which form: Form 35 for years up to 2025-26, Form 99 from tax year 2026-27. Appeals for the earlier years follow the 1961 Act (section 536(2)(c)), whose time limits and fees we understand to be the same.':
        'कौन सा फ़ॉर्म: 2025-26 तक के सालों के लिए Form 35, कर वर्ष 2026-27 से Form 99। पहले के सालों की अपील 1961 के अधिनियम से चलती है (धारा 536(2)(c)); हमारी समझ में उसकी समय-सीमा और फ़ीस यही हैं।',
    'Which form: Form 36 for years up to 2025-26, Form 115 from tax year 2026-27. Appeals for the earlier years follow the 1961 Act (section 536(2)(c)), whose time limits and fees we understand to be the same.':
        'कौन सा फ़ॉर्म: 2025-26 तक के सालों के लिए Form 36, कर वर्ष 2026-27 से Form 115। पहले के सालों की अपील 1961 के अधिनियम से चलती है (धारा 536(2)(c)); हमारी समझ में उसकी समय-सीमा और फ़ीस यही हैं।',
    'Before you file':
        'अपील से पहले',
    'Keep the order, the notice of demand and the date each reached you.':
        'आदेश, माँग नोटिस और हर एक के मिलने की तारीख़ संभालकर रखें।',
    'Pay the tax on your own return first, and keep the challan.':
        'पहले अपने रिटर्न का कर भरें, और चालान रखें।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्त (अपील) का आदेश और Form 35 / 99 वाली अपनी अपील रखें।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'अपील के आधार (grounds of appeal) लिखें: जिस बात से असहमत हैं, हर एक अलग पंक्ति में।',
    'Value':
        'मान',
    'Notice explainer':
        'नोटिस समझें',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'Intimation checker':
        'सूचना (intimation) जाँच',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपील की आख़िरी तारीख़: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपील का समय $1$2$3 को ख़त्म हो गया'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'कुल आय $1 तक'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'कुल आय $1 से ज़्यादा'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'कुल आय का $1, अधिकतम $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'कुल आय का $1, ऊपर के पूरे रुपये तक'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'न्यायाधिकरण से माँग पर रोक (stay of demand) माँगने की फ़ीस $1 और है (धारा 362(8))। धारा 358(6) के तहत अपने रिटर्न का कर अपील से पहले भरना होता है: यह आपने पहली अपील में कर दिया था।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 फ़ीस भरें और ई-फ़ाइलिंग पोर्टल पर Form 35 / 99 भरें।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 फ़ीस भरें और न्यायाधिकरण के पास Form 36 / 115 भरें।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'क्या नोटिस समय पर आया?'})
# ---- END round-64 tax-time-limits-checker
