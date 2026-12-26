"""ne page ne/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अनुपालन जरिवाना खोजक',
    title='छुटेको फाइलिङमा आयकर दस्तुर र जरिवाना: रकम र अधिकतम सीमा' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS स्टेटमेन्ट, ट्याक्स अडिट, SFT वा सूचना छुट्यो? आयकर ऐन, 2025 अनुसार दस्तुर वा जरिवाना, त्यसको अधिकतम सीमा र धारा।',
    blurb='रिटर्न, TDS स्टेटमेन्ट, ट्याक्स अडिट वा सूचना छुट्यो? दस्तुर वा जरिवाना, र त्यो बढीमा कति हुन सक्छ।',
    h1='अनुपालन जरिवाना खोजक',
    lede='के छुट्यो र कति ढिलो भयो छान्नुहोस्। यो दस्तुर हो कि जरिवाना, रकम, अधिकतम सीमा र धारा देख्नुहुनेछ। जहाँ अर्को क्याल्कुलेटरले पूरा हिसाब गर्छ, त्यहाँ त्यसको लिङ्क पाउनुहुनेछ।',
    small='ट्याक्स अडिट र धारा 172 प्रतिवेदनको दस्तुरमा 30 दिनसम्मको ढिलाइलाई “एक महिनासम्म” मानिएको छ। यसले कानुनका रकम देखाउँछ; केही जरिवानामा अधिकारीले कम लगाउन सक्छन्, वा मनासिब कारण भए केही पनि होइन। ' + SHORT,
    secs=[
        ('दस्तुर र जरिवाना एक नजरमा', [
            'ढिलो रिटर्न: कुल आय ₹5,00,000 सम्म भए दस्तुर ₹1,000, नत्र ₹5,000 (धारा 428(a), पुरानो 234F); नौ महिनापछिको संशोधित रिटर्नमा पनि यही दस्तुर (धारा 428(b))। ढिलो TDS वा TCS स्टेटमेन्ट: दिनको ₹200, स्टेटमेन्टको TDS सम्म (धारा 427(1), पुरानो 234E); एक महिनाभन्दा बढी ढिलो भए ₹10,000 देखि ₹1,00,000 सम्म जरिवाना पनि (धारा 461)।',
            'ट्याक्स अडिट प्रतिवेदन: एक महिनासम्म ढिलो भए ₹75,000, त्यसपछि ₹1,50,000 (धारा 428(c), पुरानो 271B)। धारा 172 प्रतिवेदन: ₹50,000 र ₹1,00,000 (धारा 428(d))। SFT: दिनको ₹200, बढीमा ₹1,00,000 (धारा 427(3)); सूचनापछि पनि नबुझाए दिनको ₹1,000, बढीमा ₹1,00,000 (धारा 454)।',
            'आधार-PAN ढिलो जोड्दा: ₹1,000 (धारा 430, नियम 158(10))। हिसाबका किताब नराख्दा: ₹25,000 (धारा 441)। धारा 268(1) को सूचनाको जवाफ नदिँदा: हरेक चुकमा ₹10,000 (धारा 465(1)(d))। TDS नकाट्दा: त्यही करबराबर (धारा 448)। सीमाभन्दा बढी नगद कारोबार: त्यही रकमबराबर (धारा 450, 451, 453)। कम आय देखाउँदा: त्यसमा लाग्ने करको 50%, गलत विवरणमा 200% (धारा 439)।',
        ]),
        ('दस्तुर कि जरिवाना?', [
            'दस्तुर (धारा 427 देखि 430) ढिलो हुनासाथ कानुनअनुसार लाग्छ र बुझाउनुअघि तिर्नुपर्छ। धारा 470 को मनासिब कारणको छुट जरिवानाका लागि हो, दस्तुरका लागि होइन, ऐन पढेर हामी यस्तो बुझ्छौं। जरिवाना सुनुवाइपछि आदेशबाट लाग्छ (धारा 471)। वित्त ऐन, 2026 ले ट्याक्स अडिट, धारा 172 प्रतिवेदन र ढिलो SFT का पुराना जरिवानालाई कर वर्ष 2026-27 देखि तोकिएको दस्तुर बनायो।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'के भयो',
    'What did you miss?':
        'के छुट्यो?',
    'Income tax return filed after the due date':
        'अन्तिम मितिपछि आयकर रिटर्न बुझाइयो',
    'Revised return filed more than nine months after the tax year':
        'कर वर्षपछि नौ महिनाभन्दा बढी समयमा संशोधित रिटर्न',
    'TDS or TCS statement filed late':
        'TDS वा TCS स्टेटमेन्ट ढिलो बुझाइयो',
    'TDS not deducted or not paid':
        'TDS काटिएन वा जम्मा गरिएन',
    'Tax audit report late or not filed':
        'ट्याक्स अडिट प्रतिवेदन ढिलो वा बुझाइएन',
    'Section 172 accountant’s report late (transfer pricing)':
        'धारा 172 को लेखापाल प्रतिवेदन ढिलो (ट्रान्सफर प्राइसिङ)',
    'Statement of financial transactions (SFT) filed late':
        'वित्तीय कारोबारको स्टेटमेन्ट (SFT) ढिलो बुझाइयो',
    'SFT still not filed after a notice':
        'सूचनापछि पनि SFT बुझाइएन',
    'Aadhaar not linked to PAN in time':
        'आधार समयमा PAN सँग जोडिएन',
    'Books of account not kept':
        'हिसाबका किताब राखिएन',
    'Notice under section 268(1) not answered':
        'धारा 268(1) को सूचनाको जवाफ दिइएन',
    'Cash loan, receipt or repayment over the limit':
        'सीमाभन्दा बढी नगद ऋण, प्राप्ति वा भुक्तानी फिर्ता',
    'Income under-reported in the return':
        'रिटर्नमा कम आय देखाइयो',
    'Days late':
        'ढिलाइका दिन',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ट्याक्स अडिट प्रतिवेदन, धारा 172 प्रतिवेदन र SFT का लागि: अन्तिम मितिदेखि (वा सूचनाको समय सकिएदेखि) बुझाएको दिनसम्मका दिन',
    'Amount involved':
        'सम्बन्धित रकम',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ढिलो संशोधित रिटर्नका लागि कुल आय; TDS का लागि नकाटिएको वा जम्मा नगरिएको कर; नगद ऋण, प्राप्ति वा भुक्तानी फिर्ताका लागि नगद रकम',
    'Fee or penalty':
        'दस्तुर वा जरिवाना',
    'Pick what you missed.':
        'के छुट्यो छान्नुहोस्।',
    'Days and amounts can’t be below zero.':
        'दिन र रकम शून्यभन्दा कम हुन सक्दैनन्।',
    'Enter the number of days late.':
        'ढिलाइका दिन हाल्नुहोस्।',
    'Enter your total income for the year.':
        'वर्षको कुल आय हाल्नुहोस्।',
    'Enter the tax not deducted or not paid.':
        'नकाटिएको वा जम्मा नगरिएको कर हाल्नुहोस्।',
    'Enter the cash amount.':
        'नगद रकम हाल्नुहोस्।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'करिब एक महिना: यो पृष्ठले 30 दिनसम्मलाई एक महिना मान्छ। 28 देखि 31 दिनको ढिलाइ महिनाअनुसार जुनसुकै तर्फ पर्न सक्छ।',
    'Fixed amount':
        'तोकिएको रकम',
    'The TDS or TCS in the statement':
        'स्टेटमेन्टको TDS वा TCS',
    'The tax not deducted or not paid':
        'नकाटिएको वा जम्मा नगरिएको कर',
    'Fixed amount for each default':
        'हरेक चुकमा तोकिएको रकम',
    'The amount in cash':
        'नगद रकम',
    'Set by the tax on the under-reported income':
        'कम देखाइएको आयमा लाग्ने करअनुसार',
    'Equal to the tax not deducted or not paid':
        'नकाटिएको वा जम्मा नगरिएको करबराबर',
    'Equal to the amount taken, received or repaid in cash':
        'नगदमा लिएको, पाएको वा फिर्ता गरेको रकमबराबर',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'तपाईंलाई रिटर्न बुझाउन अनिवार्य नै थिएन भने दस्तुर लाग्दैन। बाँकी करमा मासिक 1% ब्याज छुट्टै (धारा 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'कर वर्ष सकिएको नौ महिनाभन्दा बढीपछि बुझाएको संशोधित रिटर्नमा लाग्छ। धारा 263(5) ले बाह्र महिनासम्म संशोधित रिटर्न बुझाउन दिन्छ।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'नकाटिएको वा ढिलो जम्मा भएको TDS मा ब्याज पनि लाग्छ (धारा 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त ऐन, 2026 ले यो जरिवानालाई कर वर्ष 2026-27 देखि तोकिएको दस्तुर बनायो।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'धारा 508(7) को सूचनापछि पनि नबुझाए धारा 454 को जरिवाना पनि लाग्न सक्छ: त्यो हेर्न त्यो विकल्प छान्नुहोस्।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर नियमावली, 2026 को नियम 158(10) ले यो दस्तुर तोक्छ। दस्तुर तिरेर आधार नजोडेसम्म तपाईंको PAN निष्क्रिय रहन्छ (नियम 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ढिलो भए पनि सूचनाको जवाफ दिनुहोस्, र जवाफको प्रमाण राख्नुहोस्।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'नगद सीमा लाग्छ कि लाग्दैन भन्ने कुरा रकम, व्यक्ति र पैसाको प्रकारमा भर पर्छ: अगाडि बढ्नुअघि जाँच्नुहोस्।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'कर, ब्याज र थप आयकर तिरेर पुनरावेदन नगरे मिनाहाको बाटो खुला छ (धारा 440)।',
    'Fee':
        'दस्तुर',
    'Penalty':
        'जरिवाना',
    'Penalty that can be imposed':
        'लगाउन सकिने जरिवाना',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'तल लिङ्क गरिएको क्याल्कुलेटरले पूरा हिसाब गर्छ, लागू हुने ठाउँमा ब्याजसहित।',
    'A fee is due by law once you are late, and is paid before you file.':
        'ढिलो हुनासाथ दस्तुर कानुनअनुसार लाग्छ, र बुझाउनुअघि तिर्नुपर्छ।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'जरिवाना सुनुवाइपछि आदेशबाट लाग्छ (धारा 471)। मनासिब कारण देखाए लाग्दैन (धारा 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'जरिवाना सुनुवाइपछि आदेशबाट लाग्छ (धारा 471)। धारा 470 को मनासिब कारणको छुट यसमा लागू हुँदैन।',
    'Section (Income-tax Act, 2025)':
        'धारा (आयकर ऐन, 2025)',
    'Old section (1961 Act)':
        'पुरानो धारा (1961 ऐन)',
    'Rule':
        'नियम',
    'Most it can be':
        'बढीमा',
    'Total income':
        'कुल आय',
    'Amount':
        'रकम',
    'Worked out on another calculator':
        'हिसाब अर्को क्याल्कुलेटरमा',
    'Work out the full sum:':
        'पूरा हिसाब गर्नुहोस्:',
    'Late filing fee and interest calculator':
        'ढिलो रिटर्नको दस्तुर र ब्याज क्याल्कुलेटर',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'TDS late interest and fee calculator':
        'TDS ढिलाइ ब्याज र दस्तुर क्याल्कुलेटर',
    'Tax audit checker':
        'ट्याक्स अडिट जाँच',
    'Books of account checker':
        'हिसाबका किताब जाँच',
    'Cash rules checker':
        'नगद नियम जाँच',
    'Penalty and waiver calculator':
        'जरिवाना र मिनाहा क्याल्कुलेटर',
    'Item':
        'विवरण',
    'Value':
        'मान',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'कुल आय $2 सम्म भए $1, नत्र $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेन्ट ढिलो भएको हरेक दिन $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'एक महिनाभन्दा बढी ढिलो भए वा बुझाइँदै नबुझाए $1 देखि $2 सम्म जरिवाना पनि लाग्न सक्छ (धारा 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'एक महिनासम्म ढिलो भए $1, त्यसपछि $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'सूचनाको समय सकिएपछि दिनको $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'तोकिएको $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'हरेक चुकमा $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'कम देखाइएको आयमा लाग्ने करको $1, गलत विवरण भए $2'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
