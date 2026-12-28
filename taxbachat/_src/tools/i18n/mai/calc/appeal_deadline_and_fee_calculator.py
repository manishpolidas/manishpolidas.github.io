"""mai page mai/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अपीलक अंतिम तारीख आ फीस',
    title='आयकर अपीलक अंतिम तारीख आ फीस: आयुक्त (अपील) आ न्यायाधिकरण' + " | " + C.SITE_NAME,
    desc='आयकर आदेश पर अपीलक अंतिम तारीख, फीस, फॉर्म (Form 35 / 99 वा Form 36 / 115) आ पहिने भरबाक कर, धारा 358 आ 362 क हिसाबसँ।',
    blurb='आयकर आदेश पर अपीलक अंतिम तारीख, फीस, फॉर्म, आ अपीलसँ पहिने भरबाक कर।',
    h1='अपीलक अंतिम तारीख आ फीस',
    lede='निर्धारण, जुर्माना वा कोनो आन आदेश गलत बुझाइत अछि? ओ अहाँकेँ कोन तारीख केँ भेटल, भरू। अहाँकेँ अपीलक अंतिम तारीख, फीस, फॉर्म, पहिल अपीलसँ पहिने भरबाक कर, आ ई देखाएत जे सुधार (rectification) सहज रहत की नहि।',
    small='तीस दिन आदेश भेटबाक अगिला दिनसँ गनल जाइत अछि, जेना सामान्यतः होइत अछि; छुट्टी पर पड़ैत अंतिम दिन आगाँ नहि घुसकाओल जाइत अछि। ई समय सीमाक गाइड अछि, अहाँक मामला पर फैसला नहि। ' + SHORT,
    secs=[
        ('समय सीमा, फीस आ फॉर्म', [
            'पहिल अपील: आयुक्त (अपील) वा संयुक्त आयुक्त (अपील) लग Form 35 / 99 पर (नियम 167), ई-फाइलिंग पोर्टल पर, माँग नोटिस वा आदेश भेटलाक 30 दिनक भीतर (आयकर अधिनियम, 2025 क धारा 358(3); पुरान 249)। फीस (धारा 358(2)): कुल आय ₹1,00,000 धरि ₹250, ₹2,00,000 धरि ₹500, ओहिसँ ऊपर ₹1,000; कुल आयक बारेमे नहि हो तँ ₹250।',
            'अपीलीय न्यायाधिकरण: Form 36 / 115 (नियम 193), आदेश भेटबाक मासक अंतसँ दू मासक भीतर (धारा 362(3); पुरान 253)। फीस (धारा 362(6)): ₹500, ₹1,500, वा निर्धारित आयक 1%, अधिकतम ₹10,000; आन मामलामे ₹500। देरीसँ अपील मात्र ठोस कारण पर मानल जाइत अछि (धारा 358(5), 362(5))।',
        ]),
        ('पहिने कर भरू, आ छूटक आवेदन', [
            'पहिल अपील तखने मानल जाइत अछि जखन अपन रिटर्नक आय पर कर भरि देल गेल हो (धारा 358(6)(a)); रिटर्न नहि हो तँ बकाया अग्रिम करक बराबर रकम, जाहिसँ आयुक्त (अपील) छूट द सकैत छथि (धारा 358(7))।',
            'धारा 440 मे अपीलक बदला जुर्मानाक छूट माँगल जा सकैत अछि (वित्त अधिनियम, 2026 धारा 440 बदललक)। अस्वीकार भेला पर आवेदनसँ अस्वीकृति धरिक दिन तीस दिनमे नहि गनल जाइत अछि (धारा 358(4)); मंजूर भेला पर अपील नहि भ सकैत अछि। ई फैसला चार्टर्ड अकाउंटेंटक संग करू।',
        ]),
        ('सुधार वा अपील?', [
            'सुधार (rectification) (धारा 287, पुरान 154) रिकॉर्ड पर साफ गलती ठीक करैत अछि, जेना छुटल TDS क्रेडिट। कोनो फीस नहि; आदेशक वित्त वर्षक अंतसँ चारि साल धरि माँगल जा सकैत अछि (धारा 287(8))।',
            'अपील असहमति लेल अछि। हमर सभक बुझबामे सुधार मँगलासँ अपीलक समय नहि रुकैत अछि, तेँ जरूरी हो तँ समय पर अपील सेहो करू।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Where does the appeal go?':
        'अपील कतए जाएत?',
    'Commissioner (Appeals)':
        'आयुक्त (अपील)',
    'Appellate Tribunal':
        'अपीलीय न्यायाधिकरण',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'निर्धारण अधिकारी (Assessing Officer) क आदेश पर पहिल अपील आयुक्त (अपील) वा संयुक्त आयुक्त (अपील) लग जाइत अछि। हुनक आदेश पर अपील अपीलीय न्यायाधिकरण लग जाइत अछि।',
    'What is the order?':
        'आदेश कोन तरहक अछि?',
    'Assessment or reassessment':
        'निर्धारण वा पुनर्निर्धारण',
    'Penalty order':
        'जुर्मानाक आदेश',
    'Intimation that changed your return':
        'सूचना जे अहाँक रिटर्न बदलि देलक',
    'Rectification order':
        'सुधार (rectification) क आदेश',
    'TDS or TCS order':
        'TDS वा TCS क आदेश',
    'Other order':
        'आन कोनो आदेश',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्त (अपील) लग अपील लेल काज अबैत अछि',
    'Date you received it':
        'अहाँकेँ भेटबाक तारीख',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'निर्धारण वा जुर्माना लेल, माँग नोटिस (notice of demand) भेटबाक तारीख; आन आदेश लेल, आदेश भेटबाक तारीख',
    'Check as on':
        'एहि तारीख पर जाँचू',
    'Blank is today':
        'खाली छोड़ू तँ आजुक तारीख',
    'Fee':
        'फीस',
    'Total income in the order':
        'आदेशमे कुल आय',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'जेना निर्धारण अधिकारी निकाललनि। अपील कुल आयक बारेमे नहि हो तँ खाली छोड़ू',
    'Tax to pay before a first appeal':
        'पहिल अपीलसँ पहिने भरबाक कर',
    'Did you file a return for that year?':
        'की अहाँ ओहि सालक रिटर्न भरने रही?',
    'Tax due on the income in your return':
        'अहाँक रिटर्नक आय पर बनैत कर',
    'Tax on the income you returned, before TDS and other payments':
        'अहाँक देखाओल आय पर कर, TDS आ आन भुगतानसँ पहिने',
    'Tax already paid for that year':
        'ओहि सालक पहिनहि भरल कर',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, अग्रिम कर आ स्व-निर्धारण कर',
    'Waiver application (section 440)':
        'छूटक आवेदन (धारा 440)',
    'Date you applied for the waiver':
        'छूट लेल आवेदनक तारीख',
    'Date the rejection reached you':
        'अस्वीकृति भेटबाक तारीख',
    'Blank if there is no decision yet':
        'एखन धरि फैसला नहि भेल हो तँ खाली छोड़ू',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'मात्र तखन, जँ अहाँ निर्धारण अधिकारीसँ जुर्मानाक छूट मँगने होइ',
    'Your appeal':
        'अहाँक अपील',
    'Enter the date you received the order.':
        'आदेश भेटबाक तारीख भरू।',
    'Check the dates.':
        'तारीख सभ जाँचू।',
    'Enter the date you applied for the waiver as well.':
        'छूटक आवेदनक तारीख सेहो भरू।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तारीख सभ जाँचू: छूटक आवेदन आदेशक बाद अबैत अछि, आ अस्वीकृति आवेदनक बाद।',
    'Amounts can’t be below zero.':
        'रकम शून्यसँ कम नहि भ सकैत अछि।',
    'Appeal not about total income':
        'अपील कुल आयक बारेमे नहि',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'अहाँक छूटक आवेदन तीस दिन खतम भेलाक बाद भेल, तेँ कोनो समय नहि छुटैत अछि।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'धारा 440 क छूटक आवेदन मात्र निर्धारण वा जुर्मानाक आदेश पर समय रोकैत अछि, तेँ ओकर देल तारीख एतए नहि लेल गेल।',
    'Time paused while your waiver application is pending':
        'छूटक आवेदन लंबित अछि, ताधरि समय रुकल अछि',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'जँ आवेदन अस्वीकार भेल, तँ बाँचल दिन अस्वीकृति भेटबाक अगिला दिनसँ फेर गनल जाएत (धारा 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फाइलिंग पोर्टल पर आयुक्त (अपील) लग Form 35 / 99 भरू।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'अपीलीय न्यायाधिकरण लग Form 36 / 115 भरू।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'अहाँ एखनो अपील क सकैत छी, देरी माफ करबाक अर्जीक संग। ई मात्र ठोस कारण भेला पर मानल जाइत अछि (धारा 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'अहाँ एखनो अपील क सकैत छी, देरी माफ करबाक अर्जीक संग। ई मात्र ठोस कारण भेला पर मानल जाइत अछि (धारा 362(5))।',
    'Appeal to':
        'अपील ककरा लग',
    'Form':
        'फॉर्म',
    'Time limit':
        'समय सीमा',
    '30 days, section 358(3)':
        '30 दिन, धारा 358(3)',
    'Two months, section 362(3)':
        'दू मास, धारा 362(3)',
    'Days left once the rejection reaches you':
        'अस्वीकृति भेटलाक बाद बाँचल दिन',
    'Last date':
        'अंतिम तारीख',
    'Days left':
        'बाँचल दिन',
    'Days late':
        'देरीक दिन',
    'Waiver application days left out (section 358(4))':
        'छूटक आवेदनक दिन, जे नहि गनल गेल (धारा 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'छूटक आवेदनक अंतिम तारीख (धारा 440(2))',
    'Appeal fee':
        'अपीलक फीस',
    'Pay before filing (section 358(6))':
        'अपीलसँ पहिने भरू (धारा 358(6))',
    'Advance tax due':
        'बकाया अग्रिम कर',
    'Rectification open until (section 287(8))':
        'सुधार एहि तारीख धरि खुजल (धारा 287(8))',
    'Form 35 / 99':
        'फॉर्म 35 / 99',
    'Form 36 / 115':
        'फॉर्म 36 / 115',
    'As you entered':
        'जेना अहाँ भरलहुँ',
    'Less tax already paid':
        'घटाउ: पहिनहि भरल कर',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, अग्रिम आ स्व-निर्धारण कर',
    'Pay before filing':
        'अपीलसँ पहिने भरू',
    'Not less than zero':
        'शून्यसँ कम नहि',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'अहाँ रिटर्न नहि भरलहुँ, तेँ अपीलसँ पहिने ओहि सालक बकाया अग्रिम करक बराबर रकम भरू, वा आयुक्त (अपील) सँ एकर छूट माँगू (धारा 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'सुधार रिकॉर्ड पर साफ देखाइत गलती लेल अछि, आ चारि साल ओहि वित्त वर्षक अंतसँ गनल जाइत अछि जाहिमे आदेश पारित भेल: ऊपरक तारीख ओकरा ओ साल मानैत अछि जाहिमे आदेश अहाँकेँ भेटल।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'तीस दिन वा दू मास आदेश भेटबाक अगिला दिनसँ गनल गेल अछि। अंतिम दिन रवि दिन वा छुट्टी हो, तँ ओहिसँ पहिने अपील करू।',
    'Before you file':
        'अपीलसँ पहिने',
    'Keep the order, the notice of demand and the date each reached you.':
        'आदेश, माँग नोटिस आ सभक भेटबाक तारीख सम्हारि क राखू।',
    'Pay the tax on your own return first, and keep the challan.':
        'पहिने अपन रिटर्नक कर भरू, आ चालान राखू।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्त (अपील) क आदेश आ Form 35 / 99 बला अपन अपील राखू।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'अपीलक आधार (grounds of appeal) लिखू: जाहि बातसँ असहमत छी, सभ अलग पाँतिमे।',
    'Value':
        'मान',
    'Notice explainer':
        'नोटिस बुझू',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'Intimation checker':
        'सूचना (intimation) जाँच',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलक अंतिम तारीख: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलक समय $1$2$3 केँ खतम भ गेल'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'कुल आय $1 धरि'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'कुल आय $1 सँ बेसी'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'कुल आयक $1, अधिकतम $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'कुल आयक $1, ऊपरक पूरा टाका धरि'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'न्यायाधिकरणसँ माँग पर रोक (stay of demand) मँगबाक फीस $1 आओर अछि (धारा 362(8))। धारा 358(6) अनुसार अपीलसँ पहिने अपन रिटर्नक कर भरए पड़ैत अछि: ई पहिल अपीलमे भ गेल छल।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 फीस भरू आ ई-फाइलिंग पोर्टल पर Form 35 / 99 भरू।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 फीस भरू आ न्यायाधिकरण लग Form 36 / 115 भरू।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'की नोटिस समय पर आएल?'})
# ---- END round-64 tax-time-limits-checker
