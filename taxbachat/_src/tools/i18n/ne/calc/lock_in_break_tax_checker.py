"""Nepali page ne/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='लक-इन तोड्दा कर',
    title='चाँडै बेच्नुभयो वा बन्द गर्नुभयो? लक-इन तोड्दा कर (Schedule XV), नेपालीमा' + " | " + C.SITE_NAME,
    desc='घर {H} वर्षभित्र बेच्नुभयो, पोलिसी बन्द गर्नुभयो, SCSS वा हुलाक निक्षेप चाँडै तोड्नुभयो? आयमा फेरि जोडिने कट्टी, थप कर र सुरक्षित मिति हेर्नुहोस्।'.format(**_F),
    blurb='घर, पोलिसी वा निक्षेप चाँडै तोड्नुभयो? कति फेरि करमा आउँछ, थप कर र सुरक्षित मिति हेर्नुहोस्।',
    h1='चाँडै बेच्नुभयो वा बन्द गर्नुभयो? के फेरि करमा आउँछ',
    lede='पुरानो व्यवस्थाका केही कर बचत सर्तसहित आउँछन्: घर धेरै चाँडै बेच्नुभयो, पोलिसी बन्द गर्नुभयो वा निक्षेप तोड्नुभयो भने लिएको कट्टी आय भएर फर्किन्छ। तपाईंले के गर्नुभयो छान्नुहोस्, मिति र रकम भर्नुहोस्, अनि कति फेरि जोडिन्छ, हरेक व्यवस्थामा थप कर, र कुन मितिदेखि यो सुरक्षित हुन्थ्यो हेर्नुहोस्।',
    small='कट्टी वा छुट त्यो कर वर्षको आय भएर फर्किन्छ जुन वर्ष तपाईंले बेच्नुभयो, बन्द गर्नुभयो वा पैसा झिक्नुभयो (Schedule XV, अनुच्छेद 4 र 5; धारा 82 र 86)। थप कर भनेको त्यो वर्ष यो रकमसहित र बिना तपाईंको करको फरक हो, छुट (rebate), अधिभार र सेससहित।' + " " + SHORT,
    secs=[
        ('हिसाब कसरी हुन्छ', [
            'जे फर्किन्छ त्यो त्यस कर वर्षको आय हो जुन वर्ष तपाईंले बेच्नुभयो, बन्द गर्नुभयो वा पैसा झिक्नुभयो (आयकर ऐन, 2025 को Schedule XV, अनुच्छेद 4 र 5)। कब्जा पाएको कर वर्षको अन्त्यबाट {H} वर्ष पूरा हुनुअघि घर बेचे, त्यसमा लिएको धारा 123 (पुरानो 80C) को हरेक कट्टी फर्किन्छ।'.format(**_F),
            'जीवन बीमा पोलिसी: सुरुदेखि {L} वर्षभित्र बन्द (एकल प्रिमियम) वा {L} वर्षको प्रिमियम तिर्नुअघि। UTI वा LIC Mutual Fund को ULIP: {U} वर्षको योगदानअघि। स्वीकृत eligible issue का सेयर: {S} वर्षभित्र बेचे। SCSS वा पाँच वर्षे हुलाक निक्षेप: {D} वर्षअघि झिकेको पैसामा कर, पहिले कर लागेको ब्याज घटाएर। बीमा कम्पनीको पेन्सन योजना (पुरानो 80CCC): जे पाइन्छ सबैमा कर।'.format(**_F),
            'धारा 82 वा 86 को छुटबाट किनेको नयाँ घर {G} वर्षभित्र बेचे: छुट पुँजीगत लाभ भएर फर्किन्छ। थप कर भनेको हरेक व्यवस्थामा यो रकमसहित र बिना तपाईंको करको फरक हो।'.format(**_F),
        ]),
        ('ध्यान दिनुहोस्', [
            'यी कट्टी पुरानो व्यवस्थामा मात्र पाइन्छ (धारा 202(2))। तपाईंले कहिल्यै कट्टी लिनुभएको छैन भने केही फर्किंदैन। नयाँ व्यवस्थामा यो रकम छुट्छ भनी ऐनले भन्दैन, त्यसैले दुवै व्यवस्था देखाइएको छ।',
            'बीमा कम्पनीको ULIP, Schedule XV मा जीवन बीमा पोलिसी हो, त्यसैले पाठले {L} वर्षको नियमतिर औंल्याउँछ; आफ्नो बीमा कम्पनी वा कर विज्ञलाई सोध्नुहोस्।'.format(**_F),
            'घर बेच्दा होम लोनको ब्याज फिर्ता लिइँदैन। 2026-27 अघिका कर वर्षका लागि यही नियम आयकर ऐन, 1961 मा थिए।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'तपाईंले के बेच्नुभयो, बन्द गर्नुभयो वा झिक्नुभयो',
    'What was it?':
        'त्यो के थियो?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'होम लोनबाट लिएको घर (साँवा वा स्ट्याम्प शुल्कको कट्टी लिएको)',
    'Life insurance policy, regular premiums':
        'जीवन बीमा पोलिसी, नियमित प्रिमियम',
    'Life insurance policy, single premium':
        'जीवन बीमा पोलिसी, एकल प्रिमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 योजना) वा LIC Mutual Fund को ULIP',
    'Shares or debentures of an approved eligible issue':
        'स्वीकृत eligible issue का सेयर वा डिबेन्चर',
    'Senior Citizens’ Savings Scheme deposit':
        'ज्येष्ठ नागरिक बचत योजना (SCSS) को निक्षेप',
    'Five-year post office time deposit':
        'पाँच वर्षे हुलाक मुद्दती निक्षेप',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC वा अर्को बीमा कम्पनीको पेन्सन योजना (पुरानो 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'घर बिक्रीको कर बचाउन किनेको नयाँ घर (धारा 82)',
    'New house bought to save tax on another sale (section 86)':
        'अर्को बिक्रीको कर बचाउन किनेको नयाँ घर (धारा 86)',
    'Start date':
        'सुरु मिति',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'घर: जुन दिन कब्जा पाउनुभयो। पोलिसी, योजना वा निक्षेप: जुन दिन सुरु भयो। सेयर: जुन दिन दर्तामा तपाईंको नाम चढ्यो। नयाँ घर: जुन दिन किन्नुभयो वा बनेर सकियो।',
    'Date you sold, stopped or withdrew':
        'बेचेको, बन्द गरेको वा झिकेको मिति',
    'Leave it blank to see what happens if you do it today.':
        'खाली छोड्नुभयो भने आज गरे के हुन्छ देखाउँछ।',
    'Years of premiums paid':
        'कति वर्षको प्रिमियम तिर्नुभयो',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'नियमित प्रिमियमको जीवन बीमा पोलिसी वा ULIP: तपाईंले कति वर्षको प्रिमियम तिर्नुभएको छ',
    'The money':
        'रकम',
    'Deduction or exemption you claimed on it':
        'यसमा लिएको कट्टी वा छुट',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'घर, पोलिसी, ULIP वा सेयर: वर्षौंमा धारा 123 (पुरानो 80C) अन्तर्गत लिएको कुल कट्टी। नयाँ घर: कर नतिरेको पुँजीगत लाभ।',
    'Amount you received or withdrew':
        'पाएको वा झिकेको रकम',
    'Deposit or pension plan: what you got, interest included':
        'निक्षेप वा पेन्सन योजना: जे पाउनुभयो, ब्याजसहित',
    'Interest already taxed in earlier years':
        'अघिल्ला वर्षमा कर लागिसकेको ब्याज',
    'Deposit: interest you showed in earlier returns':
        'निक्षेप: अघिल्ला रिटर्नमा देखाएको ब्याज',
    'Did you claim the deduction on what you put in?':
        'जम्मा गरेको रकममा कट्टी लिनुभएको थियो?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'निक्षेप वा पेन्सन योजना: पुरानो व्यवस्थामा धारा 123 (पुरानो 80C वा 80CCC) को कट्टी',
    'Your other income that year':
        'त्यो वर्ष तपाईंको अन्य आय',
    'What is taxed back':
        'के फेरि करमा आउँछ',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'तपाईंले के बेच्नुभयो, बन्द गर्नुभयो वा झिक्नुभयो छान्नुहोस्, र त्यसको सुरु मिति भर्नुहोस्।',
    'When each tax saver unlocks':
        'हरेक कर बचत कहिले खुल्छ',
    'SCSS interest and tax':
        'SCSS को ब्याज र कर',
    'The rules did not load. Reload the page.':
        'नियम लोड भएनन्। पेज फेरि खोल्नुहोस्।',
    'Enter the start date.':
        'सुरु मिति भर्नुहोस्।',
    'The date you sold, stopped or withdrew is before the start date.':
        'बेचेको, बन्द गरेको वा झिकेको मिति सुरु मितिभन्दा अघिको छ।',
    'Enter the deduction or exemption you claimed on it.':
        'यसमा लिएको कट्टी वा छुट भर्नुहोस्।',
    'Enter the amount you received or withdrew.':
        'पाएको वा झिकेको रकम भर्नुहोस्।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'बिक्री वा झिकेको मिति भरिएको छैन, त्यसैले आजको मिति लिइएको छ।',
    'Amount you received':
        'पाएको रकम',
    'Less interest already taxed':
        'घटाउनुहोस्: पहिले कर लागेको ब्याज',
    'Deduction or exemption you claimed':
        'लिएको कट्टी वा छुट',
    'Safe date':
        'सुरक्षित मिति',
    'Safe after':
        'सुरक्षित, यसपछि',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'यो योजनाको कुनै सुरक्षित मिति छैन: यसबाट जे पाइन्छ, सरेन्डरमा वा पेन्सनका रूपमा, पाएकै वर्ष कर लाग्छ।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'केही फेरि करमा आउँदैन: जम्मा गरेको रकममा तपाईंले कुनै कट्टी लिनुभएन।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'केही फेरि करमा आउँदैन: पहिले कर लागेको ब्याज यो रकमबराबर वा बढी छ।',
    'Nothing is taxed back: you are past the safe date.':
        'केही फेरि करमा आउँदैन: तपाईंले सुरक्षित मिति पार गरिसक्नुभयो।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'ब्याजमा हरेक वर्षझैं कर लाग्छ; म्यादअघि झिकेको रकममा मात्र यसरी कर लाग्छ।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'तपाईंले धारा 123 (पुरानो 80C) अन्तर्गत कट्टी लिएको साँवा र स्ट्याम्प शुल्क तथा दर्ता मात्र फर्किन्छ। होम लोनको ब्याज फर्किंदैन।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'यो नियम UTI र LIC Mutual Fund का योजनाका लागि लेखिएको हो। बीमा कम्पनीको ULIP ऐनमा जीवन बीमा पोलिसी हो: तपाईंको योजनामा कुन नियम लाग्छ जाँच्नुहोस्।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'तीन वर्ष त्यस दिनदेखि गनिन्छ जुन दिन सदस्य वा डिबेन्चरधनीको दर्तामा तपाईंको नाम चढ्यो।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'निक्षेपकर्ताको मृत्युमा मनोनीत वा कानुनी हकवालाले पाउने रकममा यसरी कर लाग्दैन, पहिले कर नलागेको ब्याजबाहेक।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'धारा 82 ले छुटको रकम नयाँ घरको लागतबाट घटाउँछ, त्यसैले त्यसमा तपाईंको लाभ त्यति नै बढ्छ। घाटामा बेचे घाटा त्यति नै घट्छ।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'ऐनले यसलाई त्यस वर्षको आय मान्छ जुन वर्ष तपाईंले बेच्नुभयो, बन्द गर्नुभयो वा झिक्नुभयो। नयाँ व्यवस्थामा यो छुट्छ भनी यसले भन्दैन, त्यसैले दुवै व्यवस्था देखाइएको छ।',
    'Added to your capital gains':
        'तपाईंको पुँजीगत लाभमा जोडियो',
    'Added back to your income':
        'तपाईंको आयमा फेरि जोडियो',
    'Without it':
        'यसबिना',
    'With it':
        'यससहित',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 वर्षको प्रिमियम'),
    (r"^Safe from " + D + r"\.$",
     '$1 देखि सुरक्षित।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 वर्षको प्रिमियम तिरेपछि सुरक्षित। अहिलेसम्म तिरेका वर्ष: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'तपाईंको पुँजीगत लाभमा जोडियो: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'तपाईंको आयमा फेरि जोडियो: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'कर वर्ष $1। थप कर: नयाँ व्यवस्थामा $2, पुरानो व्यवस्थामा $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'तपाईंले नयाँ घर $1 महिना वा कम राख्नुभयो, त्यसैले लाभ अल्पकालीन हो र स्ल्याब दरमा कर लाग्छ।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'तपाईंले नयाँ घर $1 महिनाभन्दा बढी राख्नुभयो, त्यसैले लाभ दीर्घकालीन हो, $2 मा कर।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'धारा 86(7) ले छुटको रकममा नयाँ घर बेचेको वर्षको दीर्घकालीन पुँजीगत लाभका रूपमा $1 मा कर लगाउँछ।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'करको हिसाब $1 का दरले; कर वर्ष $2 का दर यो साइटमा छैनन्।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 अघिका कर वर्षका लागि यही नियम आयकर ऐन, $2 मा थिए।'),
    (r"^Safe date: " + D + r"$",
     'सुरक्षित मिति: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'सुरक्षित, यसपछि: $1 वर्षको प्रिमियम'),
]
