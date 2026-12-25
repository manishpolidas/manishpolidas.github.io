"""Nepali page ne/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='पुनः लगानीका अन्तिम मितिहरू',
    title='पुनः लगानीका अन्तिम मितिहरू: दफा 82, 85, 86, नेपालीमा' + " | " + C.SITE_NAME,
    desc='घर, जग्गा वा सेयर बेचेपछि नयाँ घर किन्ने वा बनाउने, दफा 85 का बन्ड किन्ने र क्यापिटल गेन्स एकाउन्टमा जम्मा गर्ने अन्तिम मितिहरू, क्यालेन्डर फाइलसहित।',
    blurb='बिक्रीपछि घर किन्ने वा बनाउने, बन्ड र क्यापिटल गेन्स एकाउन्टका अन्तिम मितिहरू।',
    h1='दीर्घकालीन लाभको पुनः लगानीका अन्तिम मितिहरू',
    lede='बिक्रीको मिति र अहिलेसम्म के गर्नुभयो राख्नुहोस्। हरेक अन्तिम मिति, कुन पूरा भयो, नयाँ घर वा बन्ड कहिलेसम्म राख्ने, जम्मा प्रयोग नभए कति कर, र एउटा क्यालेन्डर फाइल देख्नुहुनेछ।',
    small='दीर्घकालीन लाभ भएका व्यक्ति वा HUF का लागि। मितिहरू तपाईंले राखेको बिक्रीको मितिबाट गनिन्छन्। यसले मिति मात्र हेर्छ: छुटको रकम क्यापिटल गेन्स छुट क्यालकुलेटर (अङ्ग्रेजी पृष्ठ) मा निकालिन्छ। ' + SHORT,
    empty='आफ्ना अन्तिम मितिहरू हेर्न बिक्रीको मिति राख्नुहोस्।',
    secs=[
        ('अन्तिम मितिहरू', [
            '<b>घर किन्नुहोस्:</b> बिक्रीभन्दा एक वर्षअघिदेखि दुई वर्षपछिसम्म। <b>घर बनाउनुहोस्:</b> बिक्रीपछि तीन वर्षभित्र (दफा 82, पुरानो 54; दफा 86, पुरानो 54F)।',
            '<b>दफा 85 (पुरानो 54EC) का बन्ड:</b> जग्गा वा भवन बिक्रीको छ महिनाभित्र। क्यापिटल गेन्स एकाउन्टमा जम्माले यो अवधि बढ्दैन।',
            '<b>क्यापिटल गेन्स एकाउन्ट स्किम:</b> रिटर्न बुझाउँदासम्म घरमा खर्च नभएको रकम रिटर्न बुझाउनुअघि र त्यसको अन्तिम मितिभित्र यसमा जम्मा गर्नुहोस्, र जम्माको प्रमाण रिटर्नसँग दिनुहोस् (दफा 82(2), 86(2))।',
            '<b>राख्नुहोस्:</b> नयाँ घर तीन वर्ष, बन्ड पाँच वर्ष। बन्डमा ऋण लिनु पनि बिक्री मानिन्छ (दफा 85(4))।',
        ]),
        ('भर पर्नुअघि', [
            'बिक्रीको एक वर्षपछि भनेको अर्को वर्षको सोही मिति; जहाँ त्यो मिति हुँदैन, त्यहाँ महिनाको अन्तिम दिन देखाइन्छ। अन्तिम मितिभन्दा धेरै अघि नै काम गर्नुहोस्।',
            'प्रयोग नभएको जम्मामा त्यो कर वर्षमा कर लाग्छ जसमा बिक्रीको तीन वर्ष पुग्छ: घर बेचेको भए बाँकी रकममा, अन्य सम्पत्तिमा त्यो रकमले जनाउने लाभको भागमा (दफा 82(4), 86(4))। अनुमान यो वर्षको नयाँ व्यवस्थाको दरमा छ।',
            'दफा 86: बिक्रीको दिन नयाँ घरबाहेक एकभन्दा बढी घर हुनु हुँदैन; दुई वर्षभित्र अर्को घर किने वा तीन वर्षभित्र बनाए लाभमा फेरि कर लाग्छ।',
            'तपाईंका मितिहरू यही ब्राउजरमा रहन्छन्; क्यालेन्डर फाइल यही उपकरणमा बन्छ।',
        ]),
    ])

W = {}

E = {
    'The sale':
        'बिक्री',
    'What you sold':
        'तपाईंले के बेच्नुभयो',
    'A residential house':
        'बसोबासको घर',
    'Land or a building, not a house':
        'जग्गा वा भवन, जुन घर होइन',
    'Shares, gold or another long-term asset':
        'सेयर, सुन वा अन्य दीर्घकालीन सम्पत्ति',
    'Date of the sale':
        'बिक्रीको मिति',
    'The day the sale was registered':
        'बिक्रीको रजिस्ट्री भएको दिन',
    'Long-term capital gain':
        'दीर्घकालीन पुँजीगत लाभ',
    'Optional. For the tax on an unused deposit':
        'ऐच्छिक। प्रयोग नभएको जम्मामा करका लागि',
    'Net sale price':
        'खुद बिक्री मूल्य',
    'The price less selling costs. Not needed for a house':
        'मूल्यबाट बिक्रीको खर्च घटाएर। घरका लागि चाहिँदैन',
    'What you have done':
        'तपाईंले अहिलेसम्म के गर्नुभयो',
    'New house bought on':
        'नयाँ घर किनेको मिति',
    'Leave dates blank if not done yet':
        'अहिलेसम्म नगरेकाको मिति खाली छोड्नुहोस्',
    'New house built by':
        'नयाँ घर बनिसकेको मिति',
    'The day construction finished':
        'निर्माण सकिएको दिन',
    'Section 85 bonds bought on':
        'दफा 85 का बन्ड किनेको मिति',
    'Land or building sales only':
        'जग्गा वा भवनको बिक्रीमा मात्र',
    'Capital Gains Account Scheme':
        'क्यापिटल गेन्स एकाउन्ट स्किम',
    'Your return’s due date':
        'तपाईंको रिटर्नको अन्तिम मिति',
    'Return filed on':
        'रिटर्न बुझाएको मिति',
    'Amount deposited':
        'जम्मा गरेको रकम',
    'Deposited on':
        'जम्मा गरेको मिति',
    'Spent from it so far':
        'त्यसबाट अहिलेसम्म खर्च',
    'If you sold the new house or the bonds':
        'यदि तपाईंले नयाँ घर वा बन्ड बेच्नुभयो भने',
    'New house sold on':
        'नयाँ घर बेचेको मिति',
    'Bonds sold, redeemed or pledged on':
        'बन्ड बेचेको, साटेको वा धितो राखेको मिति',
    'Other income in the year the deposit runs out':
        'जम्माको अवधि सकिने वर्षको अन्य आय',
    'For the tax estimate':
        'करको अनुमानका लागि',
    'Work out how much is exempt':
        'कति रकममा छुट पाइन्छ हेर्नुहोस्',
    'What you keep from the sale':
        'बिक्रीबाट तपाईंको हातमा कति आउँछ',
    'Your last dates':
        'तपाईंका अन्तिम मितिहरू',
    'Buy a new house (from a year before the sale)':
        'नयाँ घर किन्नुहोस् (बिक्रीभन्दा एक वर्षअघिदेखि)',
    'Build a new house':
        'नयाँ घर बनाउनुहोस्',
    'Buy section 85 bonds (old 54EC)':
        'दफा 85 का बन्ड किन्नुहोस् (पुरानो 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'क्यापिटल गेन्स एकाउन्ट स्किममा जम्मा गर्नुहोस्',
    'Use the deposit to buy a house':
        'जम्मा रकमले घर किन्नुहोस्',
    'Use the deposit to build a house':
        'जम्मा रकमले घर बनाउनुहोस्',
    'Keep the new house until':
        'नयाँ घर यो मितिसम्म राख्नुहोस्',
    'Keep the bonds until':
        'बन्ड यो मितिसम्म राख्नुहोस्',
    'Don’t buy another house before':
        'यो मितिअघि अर्को घर नकिन्नुहोस्',
    'Don’t build another house before':
        'यो मितिअघि अर्को घर नबनाउनुहोस्',
    'Done in time':
        'समयमै भयो',
    'Too early: doesn’t count':
        'धेरै अघि: गनिँदैन',
    'Too late: doesn’t count':
        'धेरै ढिलो: गनिँदैन',
    'Missed':
        'समय गुज्रियो',
    'Last day today':
        'आज अन्तिम दिन',
    'Not used':
        'प्रयोग भएन',
    'Used in full':
        'पूरै प्रयोग भयो',
    'Lock-in over':
        'लक-इन सकियो',
    'Sold too soon: the exempt gain is taxed':
        'धेरै छिटो बेच्नुभयो: छुट पाएको लाभमा कर लाग्छ',
    'Period over':
        'अवधि सकियो',
    'Enter the date of the sale to start.':
        'सुरु गर्न बिक्रीको मिति राख्नुहोस्।',
    'No reinvestment dates still open':
        'पुनः लगानीको कुनै मिति अब खुला छैन',
    'The table shows what was done in time and what was missed.':
        'के समयमै भयो र के छुट्यो, तालिकामा हेर्नुहोस्।',
    'What to do':
        'के गर्ने',
    'Last date':
        'अन्तिम मिति',
    'Your date':
        'तपाईंको मिति',
    'Status':
        'स्थिति',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'तपाईंले नयाँ घर तीन वर्षभित्र बेच्नुभयो। छुट पाएको लाभ त्यसको लागतबाट घट्छ (लाभ बढी भए लागत शून्य), त्यसैले यो बिक्रीको लाभमा त्यसमा कर लाग्छ (दफा 82(1))।',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'तपाईंले नयाँ घर तीन वर्षभित्र बेच्नुभयो। पुरानो बिक्रीको जुन लाभमा कर लागेको थिएन, त्यसमा यो बिक्रीको वर्ष दीर्घकालीन पुँजीगत लाभका रूपमा कर लाग्छ (दफा 86(7))।',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'तपाईंले पाँच वर्षभित्र बन्ड बेच्नुभयो, साट्नुभयो वा त्यसमा ऋण लिनुभयो। जुन लाभमा कर लागेको थिएन, त्यसमा सोही वर्ष दीर्घकालीन पुँजीगत लाभका रूपमा कर लाग्छ (दफा 85(3) र (4))।',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'जम्मा अन्तिम मितिपछि भयो, त्यसैले यो नयाँ घरको लागतमा गनिँदैन (दफा 82(2) वा 86(2))।',
    'Enter the date of the deposit to check it was made in time.':
        'जम्मा समयमै भयो कि भएन हेर्न जम्माको मिति राख्नुहोस्।',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'प्रयोग नभएको जम्मामा कर हेर्न लाभ र खुद बिक्री मूल्य राख्नुहोस्।',
    'Deposit not yet used':
        'अहिलेसम्म प्रयोग नभएको जम्मा',
    'Taxed as long-term capital gain if left unused':
        'प्रयोग नभए दीर्घकालीन पुँजीगत लाभका रूपमा करयोग्य',
    'Extra tax at this year’s rates (new regime)':
        'यो वर्षको दरमा थप कर (नयाँ व्यवस्था)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'मितिहरू तपाईंले राखेको बिक्रीको मितिबाट गनिएका छन्। अन्तिम मितिभन्दा धेरै अघि नै काम गर्नुहोस्।',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'दफा 82 (पुरानो 54): बिक्रीभन्दा एक वर्षअघिदेखि दुई वर्षपछिसम्म घर किन्नुहोस्, वा तीन वर्षभित्र बनाउनुहोस्।',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'दफा 86 (पुरानो 54F): घर बिक्रीकै मितिहरू। बिक्रीको दिन नयाँ घरबाहेक तपाईंसँग एकभन्दा बढी घर हुनु हुँदैन।',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'दफा 85 (पुरानो 54EC) का बन्ड: बिक्रीको छ महिनाभित्र। क्यापिटल गेन्स एकाउन्टमा जम्माले यो अवधि बढ्दैन।',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'यो पृष्ठले मिति मात्र हेर्छ। कति रकममा छुट पाइन्छ भन्ने क्यापिटल गेन्स छुट क्यालकुलेटरमा निकालिन्छ।',
    'Download calendar file (.ics)':
        'क्यालेन्डर फाइल डाउनलोड गर्नुहोस् (.ics)',
    'No dates are left to put in a calendar.':
        'क्यालेन्डरमा राख्न कुनै मिति बाँकी छैन।',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'खुला: $1 दिन बाँकी'),
    (r"^Locked: (\d+) days? to go$",
     'राखिराख्नुहोस्: $1 दिन बाँकी'),
    (r"^Avoid: (\d+) days? to go$",
     'नगर्नुहोस्: $1 दिन बाँकी'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'अर्को अन्तिम मिति: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: $2 दिन बाँकी।'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: आज अन्तिम दिन हो।'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'जम्माको जुन भाग $1 सम्म प्रयोग हुँदैन, त्यसमा कर वर्ष $2 मा दीर्घकालीन पुँजीगत लाभका रूपमा कर लाग्नेछ।'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: धेरैजसो मानिस'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: व्यवसायको आय, अडिट छैन'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: हिसाबको अडिट हुन्छ'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ट्रान्सफर प्राइसिङ प्रतिवेदन'),
]
