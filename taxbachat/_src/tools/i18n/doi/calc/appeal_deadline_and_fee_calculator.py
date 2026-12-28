"""doi page doi/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अपील दी आखरी तरीक ते फीस',
    title='इनकम टैक्स अपील दी आखरी तरीक ते फीस: आयुक्त (अपील) ते ट्रिब्यूनल' + " | " + C.SITE_NAME,
    desc='इनकम टैक्स हुकमै दे खलाफ अपील दी आखरी तरीक, फीस, फार्म (Form 35 / 99 जां Form 36 / 115) ते पैह्लें भरने आह्ला टैक्स, धारा 358 ते 362 मताबक।',
    blurb='इनकम टैक्स हुकमै दे खलाफ अपील दी आखरी तरीक, फीस, फार्म, ते अपील शा पैह्लें भरने आह्ला टैक्स।',
    h1='अपील दी आखरी तरीक ते फीस',
    lede='टैक्स निर्धारण, जुर्माने जां कुसै होर हुकमै गी गलत मनदे ओ? ओह् तुसेंगी कुस तरीकै गी थ्होआ, पाओ। तुसेंगी अपील दी आखरी तरीक, फीस, फार्म, पैह्ली अपील शा पैह्लें भरने आह्ला टैक्स, ते एह् दिक्खग जे सुधार (rectification) सौखा रौह्ग जां नेईं।',
    small='त्रीह् दिन हुकम थ्होने दे अगले दिन थमां गिने जंदे न, जिय्यां आम तौर पर होंदा ऐ; छुट्टी आह्ला आखरी दिन अग्गें नेईं कीता जंदा। एह् समां सीमा दी गाइड ऐ, तुंदे मामले पर फैसला नेईं। ' + SHORT,
    secs=[
        ('समां सीमा, फीस ते फार्म', [
            'पैह्ली अपील: आयुक्त (अपील) जां संयुक्त आयुक्त (अपील) कोल Form 35 / 99 पर (नियम 167), ई-फाइलिंग पोर्टल पर, मंग नोटिस जां हुकम थ्होने दे 30 दिनें दे अंदर (इनकम-टैक्स ऐक्ट, 2025 दी धारा 358(3); पराना 249)। फीस (धारा 358(2)): कुल आमदन ₹1,00,000 तगर ₹250, ₹2,00,000 तगर ₹500, उस शा मती ₹1,000; कुल आमदन बारै नेईं तां ₹250।',
            'अपीली ट्रिब्यूनल: Form 36 / 115 (नियम 193), हुकम थ्होने आह्ले म्हीने दे अंत थमां दो म्हीनें दे अंदर (धारा 362(3); पराना 253)। फीस (धारा 362(6)): ₹500, ₹1,500, जां निर्धारत आमदन दा 1%, बद्ध शा बद्ध ₹10,000; होर मामलें च ₹500। देरी कन्नै अपील सिर्फ ठोस बजह पर मन्नी जंदी ऐ (धारा 358(5), 362(5))।',
        ]),
        ('पैह्लें टैक्स भरो, ते माफी दी अर्जी', [
            'पैह्ली अपील तां गै मन्नी जंदी ऐ जेकर अपनी रिटर्न दी आमदन पर टैक्स भरी दित्ता गेदा ऐ (धारा 358(6)(a)); रिटर्न नेईं ऐ तां बकाया अग्गूं टैक्स जिन्नी रकम, जिस थमां आयुक्त (अपील) छूट देई सकदे न (धारा 358(7))।',
            'धारा 440 हेठ अपील दी थाह्र जुर्माने दी माफी मंगी जाई सकदी ऐ (वित्त ऐक्ट, 2026 नै धारा 440 बदली ऐ)। नामंजूर होने पर अर्जी थमां नामंजूरी तगर दे दिन त्रीह् दिनें च नेईं गिने जंदे (धारा 358(4)); मंजूर होने पर अपील नेईं होई सकदी। एह् फैसला चार्टर्ड अकाउंटेंट कन्नै करो।',
        ]),
        ('सुधार जां अपील?', [
            'सुधार (rectification) (धारा 287, पराना 154) रिकार्ड पर साफ गलती ठीक करदा ऐ, जिय्यां छुड़े दा TDS क्रेडिट। कोई फीस नेईं; हुकमै दे वित्त साल दे अंत थमां चार साल तगर मंगेआ जाई सकदा ऐ (धारा 287(8))।',
            'अपील असैह्मती आस्तै ऐ। साढ़ी समझ च सुधार मंगने कन्नै अपील दा समां नेईं रुकदा, इस करी लोड़ होऐ तां बेल्लै सिर अपील बी करो।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'हुकम',
    'Where does the appeal go?':
        'अपील कुत्थें जाग?',
    'Commissioner (Appeals)':
        'आयुक्त (अपील)',
    'Appellate Tribunal':
        'अपीली ट्रिब्यूनल',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'असेसिंग अफसर दे हुकमै दे खलाफ पैह्ली अपील आयुक्त (अपील) जां संयुक्त आयुक्त (अपील) कोल जंदी ऐ। उंदे हुकमै दे खलाफ अपील अपीली ट्रिब्यूनल कोल जंदी ऐ।',
    'What is the order?':
        'हुकम कुस किस्मा दा ऐ?',
    'Assessment or reassessment':
        'टैक्स निर्धारण जां मुड़ी निर्धारण',
    'Penalty order':
        'जुर्माने दा हुकम',
    'Intimation that changed your return':
        'सूचना जिसनै तुंदी रिटर्न बदली',
    'Rectification order':
        'सुधार (rectification) दा हुकम',
    'TDS or TCS order':
        'TDS जां TCS दा हुकम',
    'Other order':
        'कोई होर हुकम',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्त (अपील) कोल अपील आस्तै बरतेआ जंदा ऐ',
    'Date you received it':
        'तुसेंगी थ्होने दी तरीक',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'निर्धारण जां जुर्माने आस्तै, मंग नोटिस (notice of demand) थ्होने दी तरीक; कुसै होर हुकमै आस्तै, हुकम थ्होने दी तरीक',
    'Check as on':
        'इस तरीकै पर जांचो',
    'Blank is today':
        'खाल्ली छोड़ो तां अज्ज दी तरीक',
    'Fee':
        'फीस',
    'Total income in the order':
        'हुकमै च कुल आमदन',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'जिय्यां असेसिंग अफसर नै कड्ढी। अपील कुल आमदन बारै नेईं ऐ तां खाल्ली छोड़ो',
    'Tax to pay before a first appeal':
        'पैह्ली अपील शा पैह्लें भरने आह्ला टैक्स',
    'Did you file a return for that year?':
        'केह् तुसें उस साल दी रिटर्न भरी ही?',
    'Tax due on the income in your return':
        'तुंदी रिटर्न दी आमदन पर बनदा टैक्स',
    'Tax on the income you returned, before TDS and other payments':
        'तुंदी दस्सी दी आमदन पर टैक्स, TDS ते होर भुगतानें शा पैह्लें',
    'Tax already paid for that year':
        'उस साल दा पैह्लें गै भरेआ टैक्स',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, अग्गूं टैक्स ते सैल्फ-असेसमेंट टैक्स',
    'Waiver application (section 440)':
        'माफी दी अर्जी (धारा 440)',
    'Date you applied for the waiver':
        'माफी आस्तै अर्जी दी तरीक',
    'Date the rejection reached you':
        'नामंजूरी थ्होने दी तरीक',
    'Blank if there is no decision yet':
        'अजें फैसला नेईं होआ तां खाल्ली छोड़ो',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'सिर्फ तां, जेकर तुसें असेसिंग अफसर कोला जुर्माने दी माफी मंगी ऐ',
    'Your appeal':
        'तुंदी अपील',
    'Enter the date you received the order.':
        'हुकम थ्होने दी तरीक पाओ।',
    'Check the dates.':
        'तरीकां जांचो।',
    'Enter the date you applied for the waiver as well.':
        'माफी दी अर्जी दी तरीक बी पाओ।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तरीकां जांचो: माफी दी अर्जी हुकमै दे बाद औंदी ऐ, ते नामंजूरी अर्जी दे बाद।',
    'Amounts can’t be below zero.':
        'रकमां सिफर शा घट्ट नेईं होई सकदियां।',
    'Appeal not about total income':
        'अपील कुल आमदन बारै नेईं',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'तुंदी माफी दी अर्जी त्रीह् दिन मुक्कने दे बाद दित्ती गेई, इस करी कोई समां नेईं छुड़दा।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'धारा 440 दी माफी दी अर्जी सिर्फ निर्धारण जां जुर्माने दे हुकमै पर समां रोकदी ऐ, इस करी उसदियां तरीकां इत्थें नेईं लैतियां गेइयां।',
    'Time paused while your waiver application is pending':
        'माफी दी अर्जी बकाया ऐ, तद तगर समां रुके दा ऐ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'जेकर अर्जी नामंजूर होई, तां बचे दे दिन नामंजूरी थ्होने दे अगले दिन थमां फ्ही गिने जांगन (धारा 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फाइलिंग पोर्टल पर आयुक्त (अपील) कोल Form 35 / 99 भरो।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'अपीली ट्रिब्यूनल कोल Form 36 / 115 भरो।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'देरी माफ करने दी अर्जी कन्नै तुस अजें बी अपील करी सकदे ओ। एह् सिर्फ ठोस बजह होने पर मन्नी जंदी ऐ (धारा 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'देरी माफ करने दी अर्जी कन्नै तुस अजें बी अपील करी सकदे ओ। एह् सिर्फ ठोस बजह होने पर मन्नी जंदी ऐ (धारा 362(5))।',
    'Appeal to':
        'अपील कुसदे कोल',
    'Form':
        'फार्म',
    'Time limit':
        'समां सीमा',
    '30 days, section 358(3)':
        '30 दिन, धारा 358(3)',
    'Two months, section 362(3)':
        'दो म्हीने, धारा 362(3)',
    'Days left once the rejection reaches you':
        'नामंजूरी थ्होने दे बाद बचे दे दिन',
    'Last date':
        'आखरी तरीक',
    'Days left':
        'बचे दे दिन',
    'Days late':
        'देरी दे दिन',
    'Waiver application days left out (section 358(4))':
        'माफी दी अर्जी दे दिन, जेह्ड़े नेईं गिने गे (धारा 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'माफी दी अर्जी दी आखरी तरीक (धारा 440(2))',
    'Appeal fee':
        'अपील दी फीस',
    'Pay before filing (section 358(6))':
        'अपील शा पैह्लें भरो (धारा 358(6))',
    'Advance tax due':
        'बकाया अग्गूं टैक्स',
    'Rectification open until (section 287(8))':
        'सुधार इस तरीकै तगर खुल्ला (धारा 287(8))',
    'Form 35 / 99':
        'फार्म 35 / 99',
    'Form 36 / 115':
        'फार्म 36 / 115',
    'As you entered':
        'जनेहा तुसें पाया',
    'Less tax already paid':
        'घटाओ: पैह्लें गै भरेआ टैक्स',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, अग्गूं ते सैल्फ-असेसमेंट टैक्स',
    'Pay before filing':
        'अपील शा पैह्लें भरो',
    'Not less than zero':
        'सिफर शा घट्ट नेईं',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'तुसें रिटर्न नेईं भरी, इस करी अपील शा पैह्लें उस साल दे बकाया अग्गूं टैक्स जिन्नी रकम भरो, जां आयुक्त (अपील) कोला छूट मंगो (धारा 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'सुधार रिकार्ड पर साफ दिखदी गलती आस्तै ऐ, ते चार साल उस वित्त साल दे अंत थमां गिने जंदे न जिस च हुकम पास होआ: उप्पर आह्ली तरीक उसगी हुकम थ्होने आह्ला साल मनदी ऐ।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'त्रीह् दिन जां दो म्हीने हुकम थ्होने दे अगले दिन थमां गिने गेदे न। आखरी दिन ऐतवार जां छुट्टी होऐ तां उसदे शा पैह्लें अपील करो।',
    'Before you file':
        'अपील शा पैह्लें',
    'Keep the order, the notice of demand and the date each reached you.':
        'हुकम, मंग नोटिस ते हर इक दे थ्होने दी तरीक संभाली रक्खो।',
    'Pay the tax on your own return first, and keep the challan.':
        'पैह्लें अपनी रिटर्न दा टैक्स भरो, ते चलान रक्खो।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्त (अपील) दा हुकम ते अपनी Form 35 / 99 आह्ली अपील रक्खो।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'अपील दे अधार (grounds of appeal) लिखो: जिस गल्लै कन्नै असैह्मत ओ, हर इक बक्खरी लाइन च।',
    'Value':
        'मुल्ल',
    'Notice explainer':
        'नोटिस समझो',
    'Revised return checker':
        'सोधी दी रिटर्न जांच',
    'Intimation checker':
        'सूचना (intimation) जांच',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपील दी आखरी तरीक: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपील दा समां $1$2$3 गी मुक्की गेआ'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'कुल आमदन $1 तगर'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'कुल आमदन $1 शा मता'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'कुल आमदन दा $1, बद्ध शा बद्ध $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'कुल आमदन दा $1, अगले पूरे रपे तगर'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ट्रिब्यूनल कोला मंग पर रोक (stay of demand) मंगने दी फीस $1 होर ऐ (धारा 362(8))। धारा 358(6) मताबक अपील शा पैह्लें अपनी रिटर्न दा टैक्स भरना पौंदा ऐ: एह् पैह्ली अपील च होई गेआ हा।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 फीस भरो ते ई-फाइलिंग पोर्टल पर Form 35 / 99 भरो।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 फीस भरो ते ट्रिब्यूनल कोल Form 36 / 115 भरो।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'क्या नोटिस बेल्लै पर आया?'})
# ---- END round-64 tax-time-limits-checker
