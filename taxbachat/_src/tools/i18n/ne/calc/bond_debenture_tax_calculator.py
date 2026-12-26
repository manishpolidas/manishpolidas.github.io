"""Nepali page ne/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='बन्ड र डिबेन्चर कर क्याल्कुलेटर',
    title='बन्ड र डिबेन्चर कर क्याल्कुलेटर: सूचीकृत, असूचीकृत, मार्केट-लिङ्क्ड, नेपालीमा' + " | " + C.SITE_NAME,
    desc='बन्ड, डिबेन्चर, मार्केट-लिङ्क्ड डिबेन्चर वा शून्य-कुपन बन्ड बेच्नुभयो वा रिडिम गर्नुभयो? लाभ अल्पकालीन कि दीर्घकालीन, त्यसमा र ब्याजमा कति कर, हेर्नुहोस्।',
    blurb='सूचीकृत, असूचीकृत, मार्केट-लिङ्क्ड वा शून्य-कुपन: अल्पकालीन कि दीर्घकालीन, लाभ र ब्याजमा कर, र TDS।',
    h1='बन्ड र डिबेन्चर कर क्याल्कुलेटर',
    lede='तपाईंसँग के थियो छान्नुहोस्, कति तिर्नुभयो, कति पाउनुभयो, मितिहरू र वर्षको ब्याज भर्नुहोस्। लाभ अल्पकालीन हो कि दीर्घकालीन, हरेक व्यवस्थामा त्यसमा र ब्याजमा कर, र ब्याजमा TDS हेर्नुहोस्।',
    small='लगानीका रूपमा बन्ड राख्ने निवासी व्यक्तिका लागि, {CD} जुलाई {CY} देखि कर वर्ष {TY} को अन्त्यसम्मको बिक्रीमा। कर भनेको लाभसहित र बिना, त्यसपछि ब्याज जोडेर, वर्षको तपाईंको करको फरक हो, छुट (rebate), अधिभार र सेससहित।'.format(**_F) + " " + SHORT,
    secs=[
        ('हिसाब कसरी हुन्छ', [
            'लाभ = पाएको रकमबाट तिरेको मूल्य र बेच्ने खर्च घटाएर, इन्डेक्सेसन बिना (धारा 72)। सूचीकृत बन्ड वा डिबेन्चर, वा शून्य-कुपन बन्ड, {M} महिनाभन्दा बढी राखे दीर्घकालीन हुन्छ (धारा 2(101)) र त्यसमा {R} कर लाग्छ (धारा 197)।'.format(**_F),
            'मार्केट-लिङ्क्ड डिबेन्चर, र {CD} जुलाई {CY} देखि बेचिएको, रिडिम भएको वा अवधि पुगेको असूचीकृत बन्ड वा डिबेन्चर, सधैं अल्पकालीन हुन्छ (धारा 76)। अल्पकालीन लाभ तपाईंको आयमा जोडिन्छ र स्ल्याब दरमा कर लाग्छ।'.format(**_F),
            'ब्याजमा पाएकै वर्ष स्ल्याब दरमा कर लाग्छ। वर्षमा {X} भन्दा बढी भए तिर्नेले {T} TDS काट्छ (धारा 393(1)), PAN नभए {N}; यो तपाईंको करमै गनिन्छ।'.format(**_F),
        ]),
        ('ध्यान दिनुहोस्', [
            'यहाँ शून्य-कुपन बन्ड भनेको केन्द्र सरकारले अधिसूचित गरेको बन्ड हो (धारा 2(112))। यो पृष्ठले धारा 76 लाई असूचीकृत शून्य-कुपन बन्डमा पनि लागू मान्छ; कर विज्ञलाई सोध्नुहोस्।',
            'कर-मुक्त बन्डको ब्याज छुटमा छ: ब्याज खाली छोड्नुहोस्। दुई कुपन मितिबीच बेचेको सूचीकृत बन्डको मूल्य कन्ट्र्याक्ट नोटअनुसार भर्नुहोस्; मूल्यभित्रको ब्याजमा करको हिसाब यहाँ छैन।',
            'घाटा पुँजीगत लाभबाट घटाउन सकिन्छ (दीर्घकालीन घाटा दीर्घकालीन लाभबाट मात्र) र {Y} कर वर्षसम्म अगाडि लैजान सकिन्छ। कर वर्ष {TY} अघिको बिक्रीमा यिनै नियम आयकर ऐन, 1961 मा थिए।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बन्ड वा डिबेन्चर',
    'What you held':
        'तपाईंसँग के थियो',
    'Listed bond or debenture':
        'सूचीकृत बन्ड वा डिबेन्चर',
    'Unlisted bond or debenture':
        'असूचीकृत बन्ड वा डिबेन्चर',
    'Market-linked debenture':
        'मार्केट-लिङ्क्ड डिबेन्चर',
    'Zero-coupon bond, listed':
        'शून्य-कुपन बन्ड, सूचीकृत',
    'Zero-coupon bond, not listed':
        'शून्य-कुपन बन्ड, असूचीकृत',
    'Date you bought it':
        'किनेको मिति',
    'The day it was allotted to you, or the day you bought it':
        'तपाईंलाई बाँडफाँड भएको दिन, वा तपाईंले किनेको दिन',
    'What you paid':
        'तपाईंले कति तिर्नुभयो',
    'The price, plus brokerage when you bought':
        'मूल्य, र किन्दाको ब्रोकरेज',
    'Date you sold it, or it was redeemed or matured':
        'बेचेको, रिडिम भएको वा अवधि पुगेको मिति',
    'What you got':
        'तपाईंले कति पाउनुभयो',
    'The sale price or the redemption amount, without the interest':
        'बिक्री मूल्य वा रिडिम रकम, ब्याज बिना',
    'Costs of selling':
        'बेच्ने खर्च',
    'Brokerage and charges':
        'ब्रोकरेज र शुल्क',
    'Interest you got in that tax year':
        'त्यो कर वर्षमा पाएको ब्याज',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'वर्षमा यो बन्ड वा डिबेन्चरमा पाएका कुपन; नपाएको भए खाली छोड्नुहोस्',
    'Tax on your bond':
        'तपाईंको बन्डमा कर',
    'Pick what you held and enter the dates and the amounts.':
        'तपाईंसँग के थियो छान्नुहोस् र मिति र रकम भर्नुहोस्।',
    'TDS rates on interest and more':
        'ब्याज र अन्य भुक्तानीमा TDS दर',
    'Short or long-term, any asset':
        'अल्पकालीन कि दीर्घकालीन, जुनसुकै सम्पत्तिमा',
    'Enter both dates, what you paid and what you got.':
        'दुवै मिति, तपाईंले कति तिर्नुभयो र कति पाउनुभयो, भर्नुहोस्।',
    'The sale date is before the purchase date. Check both dates.':
        'बेचेको मिति किनेको मितिभन्दा अघि छ। दुवै मिति जाँच्नुहोस्।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिङ्क्ड डिबेन्चरको लाभ सधैं अल्पकालीन हुन्छ (धारा 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्पकालीन लाभ तपाईंको आयमा जोडिन्छ र तपाईंको स्ल्याब दरमा कर लाग्छ।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'शून्य-कुपन बन्डमा ब्याज आउँदैन: अवधि पुग्दा पाउने पूरै फरक पुँजीगत लाभ हो। केन्द्र सरकारले अधिसूचित गरेको बन्ड मात्र गनिन्छ (धारा 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'यो पृष्ठले धारा 76 लाई असूचीकृत शून्य-कुपन बन्डमा पनि लागू मान्छ। कर विज्ञलाई सोध्नुहोस्।',
    'No gain and no loss':
        'न लाभ, न घाटा',
    'Long-term loss':
        'दीर्घकालीन घाटा',
    'Short-term loss':
        'अल्पकालीन घाटा',
    'Gain':
        'लाभ',
    'Loss':
        'घाटा',
    'Tax on the gain, new regime':
        'लाभमा कर, नयाँ व्यवस्था',
    'Tax on the gain, old regime':
        'लाभमा कर, पुरानो व्यवस्था',
    'Tax on the interest, new regime':
        'ब्याजमा कर, नयाँ व्यवस्था',
    'Tax on the interest, old regime':
        'ब्याजमा कर, पुरानो व्यवस्था',
    'TDS on the interest':
        'ब्याजमा TDS',
    'On the gain':
        'लाभमा',
    'On the interest':
        'ब्याजमा',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'यो क्याल्कुलेटर $1 देखिको बिक्रीका लागि हो, जब हालका नियम सुरु भए।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'यो क्याल्कुलेटर कर वर्ष $1 को अन्त्यसम्मको बिक्रीका लागि हो।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 देखि बेचिएको वा रिडिम गरिएको असूचीकृत बन्ड वा डिबेन्चर सधैं अल्पकालीन हुन्छ (धारा 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 महिनाभन्दा बढी राख्नुभयो, त्यसैले दीर्घकालीन (धारा 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 महिना वा कम राख्नुभयो, त्यसैले अल्पकालीन (धारा 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बन्ड वा डिबेन्चरको दीर्घकालीन लाभमा इन्डेक्सेसन हुँदैन; त्यसमा $1 कर लाग्छ (धारा 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'अल्पकालीन घाटा जुनसुकै पुँजीगत लाभबाट घटाउन सकिन्छ, दीर्घकालीन घाटा दीर्घकालीन लाभबाट मात्र। बाँकी $1 कर वर्षसम्म अगाडि लैजान सकिन्छ (धारा 108 र 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'एउटै तिर्नेबाट वर्षमा ब्याज $2 भन्दा बढी भए $1 TDS काटिन्छ (धारा 393(1)), PAN बिना $3। यो तपाईंको करकै भाग हो, थप होइन: रिटर्नमा दाबी गर्नुहोस्।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घकालीन लाभ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घकालीन घाटा: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्पकालीन लाभ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्पकालीन घाटा: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 अघिका कर वर्षका लागि यही नियम आयकर ऐन, $2 मा थिए।'),
]
