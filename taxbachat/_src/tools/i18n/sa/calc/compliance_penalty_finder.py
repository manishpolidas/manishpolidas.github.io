"""sa page sa/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अनुपालन-दण्ड-अन्वेषकः',
    title='त्यक्तेषु प्रस्तावेषु आयकर-शुल्कानि दण्डाः च: राशिः अधिकतमसीमा च' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS-विवरणम्, कर-लेखापरीक्षा, SFT सूचना वा त्यक्ता? आयकर-अधिनियमः, 2025 अनुसारं शुल्कं दण्डः वा, तस्य अधिकतमसीमा धारा च।',
    blurb='रिटर्न, TDS-विवरणम्, कर-लेखापरीक्षा सूचना वा त्यक्ता? शुल्कं दण्डः वा, सः अधिकतमं कियान् भवितुम् अर्हति च।',
    h1='अनुपालन-दण्ड-अन्वेषकः',
    lede='किं त्यक्तं कियान् विलम्बः च इति चिनोतु। एतत् शुल्कं वा दण्डः वा, राशिः, अधिकतमसीमा, धारा च दृश्यन्ते। यत्र अन्यः गणकः पूर्णगणनां करोति, तत्र तस्य लिङ्कः लभ्यते।',
    small='कर-लेखापरीक्षायाः धारा 172 प्रतिवेदनस्य च शुल्के 30 दिनपर्यन्तं विलम्बः “एकमासपर्यन्तम्” इति गृहीतः। एतत् विधेः राशीन् दर्शयति; केषुचित् दण्डेषु अधिकारी न्यूनं आरोपयितुं शक्नोति, उचितकारणे सति किमपि न। ' + SHORT,
    secs=[
        ('शुल्कानि दण्डाः च एकदृष्ट्या', [
            'विलम्बितं रिटर्न: कुल-आयः ₹5,00,000 पर्यन्तं चेत् शुल्कं ₹1,000, अन्यथा ₹5,000 (धारा 428(a), पुरातन 234F); नवमासानन्तरं संशोधित-रिटर्न इत्यस्मिन् अपि तदेव शुल्कम् (धारा 428(b))। विलम्बितं TDS TCS वा विवरणम्: प्रतिदिनं ₹200, विवरणस्य TDS पर्यन्तम् (धारा 427(1), पुरातन 234E); मासात् अधिके विलम्बे ₹10,000 तः ₹1,00,000 पर्यन्तं दण्डः अपि (धारा 461)।',
            'कर-लेखापरीक्षा-प्रतिवेदनम्: मासपर्यन्तं विलम्बे ₹75,000, ततः ₹1,50,000 (धारा 428(c), पुरातन 271B)। धारा 172 प्रतिवेदनम्: ₹50,000 ₹1,00,000 च (धारा 428(d))। SFT: प्रतिदिनं ₹200, अधिकतमं ₹1,00,000 (धारा 427(3)); सूचनानन्तरम् अपि अप्रदत्ते प्रतिदिनं ₹1,000, अधिकतमं ₹1,00,000 (धारा 454)।',
            'आधार-PAN विलम्बेन योजनम्: ₹1,000 (धारा 430, नियमः 158(10))। लेखापुस्तकानाम् अरक्षणम्: ₹25,000 (धारा 441)। धारा 268(1) सूचनायाः अनुत्तरम्: प्रत्येकं च्युतौ ₹10,000 (धारा 465(1)(d))। TDS अकर्तनम्: तस्य करस्य समः (धारा 448)। सीमातः अधिकः नगद-व्यवहारः: तस्य राशेः समः (धारा 450, 451, 453)। न्यूनाय-प्रदर्शनम्: तस्य करस्य 50%, मिथ्यासूचनायां 200% (धारा 439)।',
        ]),
        ('शुल्कं वा दण्डः वा?', [
            'शुल्कं (धारा 427 तः 430) विलम्बे जाते एव विधिना भवति, प्रस्तावात् पूर्वं च देयम्। धारा 470 इत्यस्य उचितकारण-मुक्तिः दण्डेभ्यः, न शुल्केभ्यः, इति वयम् अधिनियमं पठित्वा अवगच्छामः। दण्डः श्रवणानन्तरम् आदेशेन आरोप्यते (धारा 471)। वित्त-अधिनियमः, 2026 कर-लेखापरीक्षायाः, धारा 172 प्रतिवेदनस्य, विलम्बित-SFT इत्यस्य च पुरातन-दण्डान् कर-वर्षम् 2026-27 तः निश्चित-शुल्कानि अकरोत्।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'किं जातम्',
    'What did you miss?':
        'किं त्यक्तम्?',
    'Income tax return filed after the due date':
        'अन्तिमतिथेः अनन्तरम् आयकर-रिटर्न प्रदत्तम्',
    'Revised return filed more than nine months after the tax year':
        'कर-वर्षात् नवमासाधिकानन्तरं संशोधित-रिटर्न',
    'TDS or TCS statement filed late':
        'TDS TCS वा विवरणं विलम्बेन प्रदत्तम्',
    'TDS not deducted or not paid':
        'TDS न कर्तितं न जमीकृतं वा',
    'Tax audit report late or not filed':
        'कर-लेखापरीक्षा-प्रतिवेदनं विलम्बितम् अप्रदत्तं वा',
    'Section 172 accountant’s report late (transfer pricing)':
        'धारा 172 लेखाकार-प्रतिवेदनं विलम्बितम् (ट्रान्सफर-प्राइसिंग)',
    'Statement of financial transactions (SFT) filed late':
        'वित्तीय-व्यवहार-विवरणं (SFT) विलम्बेन प्रदत्तम्',
    'SFT still not filed after a notice':
        'सूचनानन्तरम् अपि SFT न प्रदत्तम्',
    'Aadhaar not linked to PAN in time':
        'आधारः समये PAN सह न योजितः',
    'Books of account not kept':
        'लेखापुस्तकानि न रक्षितानि',
    'Notice under section 268(1) not answered':
        'धारा 268(1) सूचनायाः उत्तरं न दत्तम्',
    'Cash loan, receipt or repayment over the limit':
        'सीमातः अधिकं नगद-ऋणं, प्राप्तिः प्रतिदानं वा',
    'Income under-reported in the return':
        'रिटर्न-मध्ये न्यूनः आयः प्रदर्शितः',
    'Days late':
        'विलम्बदिनानि',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'कर-लेखापरीक्षा-प्रतिवेदनाय, धारा 172 प्रतिवेदनाय SFT इत्यस्मै च: अन्तिमतिथेः (सूचनाकालस्य समाप्तेः वा) प्रस्ताव-दिनपर्यन्तं दिनानि',
    'Amount involved':
        'सम्बद्धः राशिः',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'विलम्बित-संशोधित-रिटर्न इत्यस्मै कुल-आयः; TDS इत्यस्मै अकर्तितः अजमीकृतः वा करः; नगद-ऋणाय, प्राप्तये प्रतिदानाय वा नगद-राशिः',
    'Fee or penalty':
        'शुल्कं दण्डः वा',
    'Pick what you missed.':
        'किं त्यक्तम् इति चिनोतु।',
    'Days and amounts can’t be below zero.':
        'दिनानि राशयः च शून्यात् न्यूनाः न भवितुम् अर्हन्ति।',
    'Enter the number of days late.':
        'विलम्बदिनानां सङ्ख्यां लिखतु।',
    'Enter your total income for the year.':
        'वर्षस्य कुल-आयं लिखतु।',
    'Enter the tax not deducted or not paid.':
        'अकर्तितम् अजमीकृतं वा करं लिखतु।',
    'Enter the cash amount.':
        'नगद-राशिं लिखतु।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'प्रायः एकमासः: इदं पृष्ठं 30 दिनपर्यन्तम् एकमासं गृह्णाति। 28 तः 31 दिनानां विलम्बः मासानुसारं कस्मिन्नपि पार्श्वे पतितुं शक्नोति।',
    'Fixed amount':
        'निश्चितः राशिः',
    'The TDS or TCS in the statement':
        'विवरणस्य TDS TCS वा',
    'The tax not deducted or not paid':
        'अकर्तितः अजमीकृतः वा करः',
    'Fixed amount for each default':
        'प्रत्येकं च्युतौ निश्चितः राशिः',
    'The amount in cash':
        'नगद-राशिः',
    'Set by the tax on the under-reported income':
        'न्यूनप्रदर्शित-आयस्य करानुसारम्',
    'Equal to the tax not deducted or not paid':
        'अकर्तितस्य अजमीकृतस्य वा करस्य समः',
    'Equal to the amount taken, received or repaid in cash':
        'नगदरूपेण गृहीतस्य, प्राप्तस्य प्रतिदत्तस्य वा राशेः समः',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'यदि भवतः रिटर्न-प्रदानम् अनिवार्यम् एव नासीत्, तर्हि शुल्कं नास्ति। अवशिष्टकरे मासिकं 1% वृद्धिः पृथक् (धारा 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'कर-वर्षस्य समाप्तेः नवमासाधिकानन्तरं प्रदत्ते संशोधित-रिटर्न इत्यस्मिन् प्रवर्तते। धारा 263(5) द्वादशमासपर्यन्तं संशोधित-रिटर्न अनुमन्यते।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'अकर्तिते विलम्बेन जमीकृते वा TDS इत्यस्मिन् वृद्धिः अपि भवति (धारा 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त-अधिनियमः, 2026 इमं दण्डं कर-वर्षम् 2026-27 तः निश्चित-शुल्कम् अकरोत्।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'धारा 508(7) सूचनानन्तरम् अपि अप्रदत्ते धारा 454 दण्डः अपि भवितुम् अर्हति: तं द्रष्टुं तं विकल्पं चिनोतु।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर-नियमाः, 2026 इत्येषां नियमः 158(10) इदं शुल्कं निर्धारयति। शुल्कं दत्त्वा आधार-योजनपर्यन्तं भवतः PAN निष्क्रियं तिष्ठति (नियमः 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'विलम्बे सति अपि सूचनायाः उत्तरं ददातु, उत्तरस्य प्रमाणं च रक्षतु।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'नगद-सीमा प्रवर्तते वा न वा इति राशिः, व्यक्तिः, धनप्रकारः च निर्धारयन्ति: अग्रे गमनात् पूर्वं परीक्षताम्।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'करं, वृद्धिम्, अतिरिक्त-आयकरं च दत्त्वा अपील न क्रियते चेत् क्षमामार्गः उद्घाटितः (धारा 440)।',
    'Fee':
        'शुल्कम्',
    'Penalty':
        'दण्डः',
    'Penalty that can be imposed':
        'आरोपणीयः दण्डः',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'अधः लिङ्कितः गणकः पूर्णगणनां करोति, यत्र प्रवर्तते तत्र वृद्ध्या सह।',
    'A fee is due by law once you are late, and is paid before you file.':
        'विलम्बे जाते एव शुल्कं विधिना भवति, प्रस्तावात् पूर्वं च देयम्।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'दण्डः श्रवणानन्तरम् आदेशेन आरोप्यते (धारा 471)। उचितकारणे दर्शिते न आरोप्यते (धारा 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'दण्डः श्रवणानन्तरम् आदेशेन आरोप्यते (धारा 471)। धारा 470 इत्यस्य उचितकारण-मुक्तिः अत्र न प्रवर्तते।',
    'Section (Income-tax Act, 2025)':
        'धारा (आयकर-अधिनियमः, 2025)',
    'Old section (1961 Act)':
        'पुरातन-धारा (1961 अधिनियमः)',
    'Rule':
        'नियमः',
    'Most it can be':
        'अधिकतमम्',
    'Total income':
        'कुल-आयः',
    'Amount':
        'राशिः',
    'Worked out on another calculator':
        'गणना अन्यस्मिन् गणके',
    'Work out the full sum:':
        'पूर्णगणनां करोतु:',
    'Late filing fee and interest calculator':
        'विलम्बित-रिटर्न-शुल्क-वृद्धि-गणकः',
    'Revised return checker':
        'संशोधित-रिटर्न-परीक्षा',
    'TDS late interest and fee calculator':
        'TDS विलम्ब-वृद्धि-शुल्क-गणकः',
    'Tax audit checker':
        'कर-लेखापरीक्षा-परीक्षणम्',
    'Books of account checker':
        'लेखापुस्तक-परीक्षणम्',
    'Cash rules checker':
        'नगद-नियम-परीक्षणम्',
    'Penalty and waiver calculator':
        'दण्ड-क्षमा-गणकः',
    'Item':
        'विषयः',
    'Value':
        'मूल्यम्',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'कुल-आयः $2 पर्यन्तं चेत् $1, अन्यथा $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'विवरण-विलम्बस्य प्रतिदिनं $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'मासात् अधिके विलम्बे अप्रदाने वा $1 तः $2 पर्यन्तं दण्डः अपि भवितुम् अर्हति (धारा 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'मासपर्यन्तं विलम्बे $1, ततः $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'सूचनाकालस्य समाप्तेः अनन्तरं प्रतिदिनं $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'निश्चितः $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'प्रत्येकं च्युतौ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'न्यूनप्रदर्शित-आयस्य करस्य $1, मिथ्यासूचनायां $2'),
    ('^(\\d+) days?$',
     '$1 दिनानि'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
