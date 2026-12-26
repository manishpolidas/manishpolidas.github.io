"""Nepali page ne/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='बोनस र डिभिडेन्ड स्ट्रिपिङ जाँच',
    title='बोनस र डिभिडेन्ड स्ट्रिपिङ: के तपाईंको नोक्सानी गनिँदैन? (धारा 175), नेपालीमा' + " | " + C.SITE_NAME,
    desc='रेकर्ड मितिभन्दा ठीक अघि सेयर वा युनिट किनेर नोक्सानीमा बेच्नुभयो? धारा 175 ले नोक्सानी छाड्छ कि छैन र बोनस युनिटलाई कति लागत मिल्छ हेर्नुहोस्।',
    blurb='रेकर्ड मितिअघि किन्नुभयो, नोक्सानीमा बेच्नुभयो? नोक्सानी गनिन्छ कि छैन र बोनस युनिटको लागत हेर्नुहोस्।',
    h1='बोनस र डिभिडेन्ड स्ट्रिपिङ जाँच',
    lede='वर्ष सकिनुअघि नोक्सानी बुक गर्दै हुनुहुन्छ? रेकर्ड मितिभन्दा ठीक अघि किनेर त्यसपछि छिट्टै बेचेको सेयर वा युनिटको नोक्सानी छाडिन सक्छ। मिति र रकम हाल्नुहोस् र हेर्नुहोस् धारा 175 लागू हुन्छ कि हुँदैन, नोक्सानीको कति भाग छाडिन्छ, कति गनिन्छ, र बोनस सेयर वा युनिटलाई कति लागत मिल्छ।',
    small='आयकर ऐन, 2025 को धारा 175(8) देखि (10) अनुसार, कर वर्ष 2026-27 वा त्यसपछिको बिक्रीका लागि। डिभिडेन्ड वा आय तपाईंका लागि करमुक्त थियो कि थिएन, त्यो तपाईंको उत्तर हो; यो पेजले त्यसको जाँच गर्दैन।' + " " + SHORT,
    secs=[
        ('हिसाब कसरी हुन्छ', [
            'किन्ने अवधि: रेकर्ड मितिभन्दा {P} महिना अघिदेखि रेकर्ड मितिसम्म। बेच्ने अवधि: रेकर्ड मितिदेखि, डिभिडेन्ड वा आयमा सेयर र अन्य धितोपत्रका लागि {S} महिना, युनिटका लागि {U} महिना, र बोनसमा {B} महिनासम्म। कुनै पनि अवधिबाहिर नियम लागू हुँदैन र तपाईंको नोक्सानी गनिन्छ।'.format(**_F),
            'डिभिडेन्ड वा आय: आयकर ऐन, 2025 को धारा 175(8) ले नोक्सानी तब मात्र छाड्छ जब त्यो डिभिडेन्ड वा आय तपाईंका लागि करमुक्त थियो, र त्यो रकमसम्म मात्र। बाँकी नोक्सानी गनिन्छ।',
            'बोनस: बिक्रीको दिन तपाईंसँग केही बोनस सेयर वा युनिट बाँकी छन् भने धारा 175(9) ले पूरै नोक्सानी छाड्छ। धारा 175(10) ले यो नोक्सानीलाई ती बोनस सेयर वा युनिटको लागत बनाउँछ, त्यसैले तिनलाई बेच्दा यो फर्किन्छ।',
        ]),
        ('यो हेर्नुहोस्', [
            'रेकर्ड मितिमा वा कुनै अवधिको अन्तिम दिन गरिएको किनबेच यहाँ अवधिभित्रै गनिएको छ; दिन कसरी गन्ने भनेर ऐनले भन्दैन, त्यसैले एक दिनको फरकले शङ्का हटाउँछ। लागत सबै बोनस सेयर वा युनिटमा बराबर बाँडिएको छ।',
            'डिभिडेन्ड र म्युचुअल फन्डको आयमा सामान्यतया तपाईंको हातमा कर लाग्छ; त्यसबेला धारा 175(8) लागू हुँदैन। 1 अप्रिल 2026 अघिको बिक्रीका लागि आयकर ऐन, 1961 को धारा 94(7) र (8) मा यस्तै नियम थिए।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'तपाईंले के किन्नुभयो र बेच्नुभयो',
    'What came on the record date?':
        'रेकर्ड मितिमा के आयो?',
    'A dividend or income':
        'डिभिडेन्ड वा आय',
    'Bonus shares or units':
        'बोनस सेयर वा युनिट',
    'What did you buy?':
        'तपाईंले के किन्नुभयो?',
    'Shares or other securities':
        'सेयर वा अन्य धितोपत्र',
    'Units':
        'युनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'युनिट: म्युचुअल फन्ड, REIT वा InvIT, वा AIF का',
    'Date you bought':
        'किनेको मिति',
    'Record date':
        'रेकर्ड मिति',
    'The date the company or fund fixed for the dividend, income or bonus':
        'कम्पनी वा फन्डले डिभिडेन्ड, आय वा बोनसका लागि तोकेको मिति',
    'Date you sold':
        'बेचेको मिति',
    'Leave it blank to see what happens if you sell today.':
        'खाली छोड्नुभयो भने आज बेचे के हुन्छ देखाउँछ।',
    'The amounts':
        'रकम',
    'Loss on the sale':
        'बिक्रीमा नोक्सानी',
    'What you paid for the shares or units you sold, minus what you got for them':
        'बेचेको सेयर वा युनिटका लागि तपाईंले तिरेको रकमबाट बिक्रीमा पाएको रकम घटाएर',
    'Dividend or income received on them':
        'तिनमा पाएको डिभिडेन्ड वा आय',
    'Dividend: what was paid on the shares or units you sold':
        'डिभिडेन्ड: बेचेको सेयर वा युनिटमा दिइएको',
    'Was that dividend or income exempt from tax for you?':
        'के त्यो डिभिडेन्ड वा आय तपाईंका लागि करमुक्त थियो?',
    'No, it is taxed':
        'होइन, त्यसमा कर लाग्छ',
    'Yes, it is exempt':
        'हो, करमुक्त छ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिभिडेन्ड र म्युचुअल फन्डको आय सामान्यतया तपाईंको आयमा जोडिन्छ र त्यसमा कर लाग्छ',
    'Bonus shares or units you still hold on the sale day':
        'बिक्रीको दिन तपाईंसँग बाँकी बोनस सेयर वा युनिट',
    'Bonus: how many of the free ones you kept':
        'बोनस: सित्तैमा पाएकामध्ये कति राख्नुभयो',
    'Enter the date you bought, the record date and the date you sold.':
        'किनेको मिति, रेकर्ड मिति र बेचेको मिति हाल्नुहोस्।',
    'Is the loss ignored?':
        'के नोक्सानी छाडिन्छ?',
    'Plan your tax-loss harvesting':
        'ट्याक्स-लस हार्भेस्टिङको योजना बनाउनुहोस्',
    'Tax on your dividends':
        'तपाईंको डिभिडेन्डमा कर',
    'The rules did not load. Reload the page.':
        'नियम लोड भएनन्। पेज फेरि खोल्नुहोस्।',
    'The sale date is before the date you bought.':
        'बेचेको मिति किनेको मितिभन्दा अघिको छ।',
    'The amount can’t be below zero.':
        'रकम शून्यभन्दा कम हुन सक्दैन।',
    'Enter your loss on the sale.':
        'बिक्रीमा आफ्नो नोक्सानी हाल्नुहोस्।',
    'No sale date entered, so today’s date is used.':
        'बेचेको मिति हालिएन, त्यसैले आजको मिति लिइएको छ।',
    'You bought after the record date, so this record date does not touch the sale.':
        'तपाईंले रेकर्ड मितिपछि किन्नुभयो, त्यसैले यो रेकर्ड मितिले यो बिक्रीलाई छुँदैन।',
    'You sold before the record date.':
        'तपाईंले रेकर्ड मितिभन्दा अघि बेच्नुभयो।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिभिडेन्ड वा आयमा तपाईंको हातमा कर लाग्छ, त्यसैले धारा 175(8) लागू हुँदैन।',
    'No dividend or income was received on these, so nothing is ignored.':
        'यिनमा कुनै डिभिडेन्ड वा आय पाइएन, त्यसैले केही छाडिँदैन।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'तपाईंसँग अब कुनै बोनस सेयर वा युनिट छैन, त्यसैले धारा 175(9) लागू हुँदैन।',
    'Exempt dividend or income':
        'करमुक्त डिभिडेन्ड वा आय',
    'Dividend or income (taxed)':
        'डिभिडेन्ड वा आय (करयोग्य)',
    'Loss ignored':
        'छाडिएको नोक्सानी',
    'Loss you can still set off':
        'तपाईंले अझै मिलान (set off) गर्न सक्ने नोक्सानी',
    'Cost of the bonus shares or units you hold':
        'तपाईंसँग भएका बोनस सेयर वा युनिटको लागत',
    'Cost per bonus share or unit':
        'प्रति बोनस सेयर वा युनिटको लागत',
    'Buying window':
        'किन्ने अवधि',
    'Selling window':
        'बेच्ने अवधि',
    'Safe to sell from':
        'यो मितिदेखि बेच्न सुरक्षित',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'धारा 175(9) लागू हुन्छ: पूरै नोक्सानी छाडिन्छ र तपाईंको बोनस सेयर वा युनिटको लागत बन्छ।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'धारा 175(8) लागू हुन्छ: करमुक्त डिभिडेन्ड वा आयको रकमसम्म नोक्सानी छाडिन्छ।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'नोक्सानीको करमुक्त डिभिडेन्ड वा आयसम्मको भाग मात्र छाडिन्छ; बाँकी पुँजीगत नोक्सानीका रूपमा गनिन्छ।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'बोनस सेयर वा युनिट बेच्दा यो लागत बिक्री मूल्यबाट घटाइन्छ, त्यसैले छाडिएको नोक्सानी त्यसबेला फर्किन्छ।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'लागत बोनस सेयर वा युनिटमा कसरी बाँड्ने भनेर ऐनले भन्दैन; यहाँ बराबर बाँडिएको छ।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'रेकर्ड मितिमा, वा कुनै अवधिको अन्तिम दिन गरिएको किनबेच यहाँ अवधिभित्रै गनिएको छ; दिन कसरी गन्ने भनेर ऐनले भन्दैन।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 मा किनेको, किन्ने अवधिभन्दा अघि, जुन $2 मा सुरु हुन्छ।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 मा बेचेको, बेच्ने अवधिपछि, जुन $2 मा सकिन्छ।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'तपाईंको नोक्सानी गनिन्छ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'छाडिएको नोक्सानी: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'कर वर्ष $1 मा यो नोक्सानी बुक गर्दा काम लाग्दैन: यो छाडिन्छ। $2 देखिको बिक्री नियमबाहिर छ, कर वर्ष $3 मा।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 देखिको बिक्री नियमबाहिर छ र पनि कर वर्ष $2 मै पर्छ।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 अघिको बिक्रीका लागि आयकर ऐन, $2 को धारा 94(7) र (8) मा यस्तै नियम थिए।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 देखि $2 सम्म'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'किन्ने अवधि: $1 देखि $2 सम्म'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'बेच्ने अवधि: $1 देखि $2 सम्म'),
    (r"^Safe to sell from: " + D + r"$",
     'यो मितिदेखि बेच्न सुरक्षित: $1'),
]
