"""ne page ne/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='कर सूचनाको समय सीमा जाँच',
    title='के आयकर सूचना समयमै आयो? 2025 को ऐनका समय सीमा' + " | " + C.SITE_NAME,
    desc='जानकारी, छानबिन (scrutiny) सूचना, पुनर्निर्धारण सूचना वा सच्याइ समयमै आयो कि आएन हेर्नुहोस्: आयकर ऐन, 2025 को दफा 270, 282 र 287।',
    blurb='के सूचना समयमै छ? जानकारी, छानबिन सूचना, पुनर्निर्धारण सूचना र सच्याइको अन्तिम मिति।',
    h1='कर सूचनाको समय सीमा जाँच',
    lede='जानकारी (intimation), छानबिन (scrutiny) सूचना, छुटेको आय (escaped income) को सूचना वा सच्याउने आदेश पाउनुभयो? कर वर्ष, रिटर्न भरेको मिति र सूचनामा भएको मिति हाल्नुहोस्। हरेक चरणका लागि ऐनले दिएको अन्तिम मिति, र तपाईंको सूचना त्यसभित्र आयो कि आएन देखिन्छ।',
    small='कर वर्ष 2026-27 देखि आयकर ऐन, 2025 का समय सीमा निकाल्छ। कुनै वर्षको अन्त्यदेखि चार वर्ष 31 मार्चमा, र चार वर्ष तीन महिना 30 जुनमा सकिन्छ भनी लिइएको छ। यो ऐनको हाम्रो बुझाइ हो, तपाईंको मुद्दाको फैसला होइन। ' + SHORT,
    secs=[
        ('समय सीमा', [
            'प्रशोधनपछिको जानकारी: जुन आर्थिक वर्षमा रिटर्न भर्नुभयो त्यसको अन्त्यदेखि नौ महिना (दफा 270(4); पुरानो 143(1))। छानबिन (scrutiny) सूचना: त्यही आर्थिक वर्षको अन्त्यदेखि तीन महिना (दफा 270(9); पुरानो 143(2))।',
            'कारण देखाउ सूचना: कर वर्षको अन्त्यदेखि चार वर्ष; छुटेको आय ₹50 लाख वा बढी भए छ वर्ष (दफा 282(2); पुरानो 148A)। छुटेको आयको सूचना: चार वर्ष तीन महिना, वा ₹50 लाख वा बढीमा छ वर्ष तीन महिना (दफा 282(1); पुरानो 148)। कर वर्षको अन्त्यदेखि एक वर्षभित्र यीमध्ये कुनै सूचना हुँदैन (दफा 282(3))।',
            'सच्याइ (rectification): जुन आर्थिक वर्षमा आदेश वा जानकारी पारित भयो त्यसको अन्त्यदेखि चार वर्ष (दफा 287(8); पुरानो 154)।',
        ]),
        ('भर पर्नुअघि', [
            'यो पृष्ठ कर वर्ष 2026-27 देखि अगाडिका लागि हो। अघिल्ला वर्षका लागि आयकर ऐन, 1961 र 2025 को ऐनका संक्रमणका नियम (दफा 536) ले तय गर्छन्: चार्टर्ड एकाउन्टेन्टबाट जाँच गराउनुहोस्।',
            'पुनरावेदन वा अदालतको आदेश, वा स्वीकृति प्यानल (Approving Panel) को निर्देशन लागू गर्न सूचना जुनसुकै बेला आउन सक्छ (दफा 283, आर्थिक ऐन, 2026 ले बदलेको)।',
            'अन्तिम दिन कसरी गन्ने, सूचनाको कुन मिति मान्ने, र ढिला आएको सूचना अमान्य हो कि होइन, यो अदालतले तय गर्छ। मिति नजिक भए चार्टर्ड एकाउन्टेन्टलाई भेट्नुहोस्, र जवाफ तैपनि समयमै दिनुहोस्।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'कर वर्ष र तपाईंको रिटर्न',
    'Before 2026-27':
        '2026-27 भन्दा अघि',
    'The year the income was earned':
        'आय भएको वर्ष',
    'Date you filed the return':
        'रिटर्न भरेको मिति',
    'Blank if you have not filed':
        'भर्नुभएको छैन भने खाली छोड्नुहोस्',
    'The notice or order':
        'सूचना वा आदेश',
    'What did you get?':
        'तपाईंलाई के आयो?',
    'Nothing yet: show the dates':
        'अहिलेसम्म केही छैन: मितिहरू देखाउनुहोस्',
    'Intimation after processing (section 270(1))':
        'प्रशोधनपछिको जानकारी (दफा 270(1))',
    'Scrutiny notice (section 270(8))':
        'छानबिन (scrutiny) सूचना (दफा 270(8))',
    'Notice to show cause (section 281)':
        'कारण देखाउ सूचना (दफा 281)',
    'Notice about escaped income (section 280)':
        'छुटेको आयको सूचना (दफा 280)',
    'Rectification order (section 287)':
        'सच्याउने (rectification) आदेश (दफा 287)',
    'Date on the notice or order':
        'सूचना वा आदेशको मिति',
    'For a scrutiny notice, the date it was served on you':
        'छानबिन सूचनाका लागि, यो तपाईंलाई प्राप्त भएको मिति',
    'Escaped income named in the notice':
        'सूचनामा उल्लेखित छुटेको आय',
    'Blank if the notice does not say':
        'सूचनामा नलेखिएको भए खाली छोड्नुहोस्',
    'Rectification':
        'सच्याइ (rectification)',
    'Date of the order or intimation being corrected':
        'सच्याइँदै गरेको आदेश वा जानकारीको मिति',
    'Only for a rectification order':
        'सच्याउने आदेशका लागि मात्र',
    'Time limits':
        'समय सीमा',
    'Pick the tax year to see the time limits.':
        'समय सीमा हेर्न कर वर्ष छान्नुहोस्।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'यो पृष्ठले कर वर्ष 2026-27 देखि आयकर ऐन, 2025 का समय सीमा निकाल्छ। अघिल्लो वर्षका लागि पुरानो ऐनका सीमा र 2025 को ऐनका संक्रमणका नियम (दफा 536) ले तय गर्छन्: चार्टर्ड एकाउन्टेन्टबाट जाँच गराउनुहोस्।',
    'Pick the tax year.':
        'कर वर्ष छान्नुहोस्।',
    'Check the dates.':
        'मितिहरू जाँच्नुहोस्।',
    'Amounts can’t be below zero.':
        'रकम शून्यभन्दा कम हुन सक्दैन।',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न भरेको मिति जाँच्नुहोस्: रिटर्न कर वर्ष सकिएपछि भरिन्छ।',
    'Enter the date on the notice or order.':
        'सूचना वा आदेशको मिति हाल्नुहोस्।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न भरेको मिति हाल्नुहोस्: जानकारी र छानबिन सूचनाको समय सीमा त्यहीँबाट गनिन्छ।',
    'Enter the date of the order or intimation being corrected.':
        'सच्याइँदै गरेको आदेश वा जानकारीको मिति हाल्नुहोस्।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'मितिहरू जाँच्नुहोस्: सूचना रिटर्नपछि आउँछ, र सच्याइ त्यसले सच्याउने आदेशपछि।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'दफा 270(4): जुन आर्थिक वर्षमा रिटर्न भरियो त्यसको अन्त्यदेखि नौ महिनापछि कुनै जानकारी हुँदैन।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'दफा 270(9): जुन आर्थिक वर्षमा रिटर्न भरियो त्यसको अन्त्यदेखि तीन महिनापछि कुनै छानबिन सूचना हुँदैन।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'दफा 287(8): सच्याइँदै गरेको आदेश वा जानकारीको आर्थिक वर्षको अन्त्यदेखि चार वर्षपछि कुनै सच्याइ हुँदैन।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'हरेक चरणको अन्तिम मिति, आयकर ऐन, 2025 ले तोकेअनुसार।',
    'Days to spare':
        'बाँकी दिन',
    'Days after the last date':
        'अन्तिम मितिपछिका दिन',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'सूचनाले तपाईंको रिटर्नका लागि दिन सक्ने सबैभन्दा अघिल्लो मिति (दफा 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'सूचनाले तपाईंको रिटर्नका लागि दिन सक्ने सबैभन्दा पछिल्लो मिति (दफा 280(1)(c))',
    'Needs the filing date':
        'रिटर्न भरेको मिति चाहिन्छ',
    'Intimation after processing, last date (section 270(4))':
        'प्रशोधनपछिको जानकारी, अन्तिम मिति (दफा 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'छानबिन सूचना, अन्तिम मिति (दफा 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारण देखाउ वा छुटेको आयको सूचना, यसअघि होइन (दफा 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारण देखाउ सूचना, अन्तिम मिति (दफा 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारण देखाउ सूचना, ठूलो छुटेको आय (दफा 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'छुटेको आयको सूचना, अन्तिम मिति (दफा 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'छुटेको आयको सूचना, ठूलो छुटेको आय (दफा 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'सच्याइ, अन्तिम मिति (दफा 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न भरेको मिति बिना जानकारी र छानबिन सूचनाको समय सीमा निकाल्न सकिँदैन।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'पुनरावेदन वा अदालतको आदेश, वा स्वीकृति प्यानल (Approving Panel) को निर्देशन लागू गर्न सूचना पछि पनि आउन सक्छ (दफा 283, आर्थिक ऐन, 2026 ले बदलेको)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'सूचना वा आदेश समय सीमाबाहिर आएको भए जवाफमा त्यो लेख्नुहोस्, र चार्टर्ड एकाउन्टेन्टलाई देखाउनुहोस्: यो पृष्ठ ऐनको बुझाइ हो, तपाईंको मुद्दाको फैसला होइन।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ऐनको हाम्रो बुझाइअनुसार गनिएको: कर वर्षको अन्त्यदेखि चार वर्ष 31 मार्चमा, र चार वर्ष तीन महिना 30 जुनमा सकिन्छ। छानबिन सूचनामा ऐनले सूचना तपाईंलाई प्राप्त भएको दिन गन्छ; अरूमा जारी वा पारित भएको दिन।',
    'Value':
        'मान',
    'Notice explainer':
        'सूचना बुझ्नुहोस्',
    'Appeal deadline and fee calculator':
        'पुनरावेदनको अन्तिम मिति र दस्तुर',
    'Intimation checker':
        'जानकारी (intimation) जाँच',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'कर वर्ष $1$2$3 का समय सीमा'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'समय सीमाभित्र, जुन $1$2$3 सम्म छ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'समय सीमापछि, जुन $1$2$3 मा सकियो'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'समयमै, छुटेको आय $1$2$3 वा बढी भए मात्र'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ऐनले अनुमति दिनुअघि: $1$2$3 भन्दा अघि होइन'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'दफा 282(2): कर वर्षको अन्त्यदेखि चार वर्ष, वा छुटेको आय $1 वा बढी भए छ वर्ष।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'दफा 282(1): कर वर्षको अन्त्यदेखि चार वर्ष तीन महिना, वा छुटेको आय $1 वा बढी भए छ वर्ष तीन महिना।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ठूलो छुटेको आय भनेको $1 वा बढी (दफा 282(1)(b) र (2)(b))। दफा 280 को सूचनाका लागि अधिकारीसँग त्यो देखाउने खाता, कागजात वा प्रमाण पनि हुनुपर्छ।'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
