"""Hindi page hi/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='बॉन्ड और डिबेंचर पर कर कैलकुलेटर',
    title='बॉन्ड और डिबेंचर पर कर कैलकुलेटर: सूचीबद्ध, गैर-सूचीबद्ध, मार्केट-लिंक्ड, हिन्दी में' + " | " + C.SITE_NAME,
    desc='बॉन्ड, डिबेंचर, मार्केट-लिंक्ड डिबेंचर या ज़ीरो-कूपन बॉन्ड बेचा या भुनाया? देखें लाभ अल्पकालिक है या दीर्घकालिक, उस पर और ब्याज पर कितना कर बनता है।',
    blurb='सूचीबद्ध, गैर-सूचीबद्ध, मार्केट-लिंक्ड या ज़ीरो-कूपन: अल्पकालिक या दीर्घकालिक, लाभ और ब्याज पर कर, और TDS।',
    h1='बॉन्ड और डिबेंचर पर कर कैलकुलेटर',
    lede='आपके पास क्या था वह चुनें, कितना दिया, कितना मिला, तारीखें और साल का ब्याज डालें। देखें लाभ अल्पकालिक है या दीर्घकालिक, हर व्यवस्था में उस पर और ब्याज पर कर, और ब्याज पर TDS।',
    small='निवेश के रूप में बॉन्ड रखने वाले निवासी व्यक्ति के लिए, {CD} जुलाई {CY} से कर वर्ष {TY} के अंत तक की बिक्री पर। कर, लाभ के साथ और बिना, फिर ब्याज जोड़कर, साल के आपके कर का अंतर है, छूट (rebate), अधिभार और सेस समेत।'.format(**_F) + " " + SHORT,
    secs=[
        ('हिसाब कैसे होता है', [
            'लाभ = जो मिला, उसमें से दी गई कीमत और बेचने का खर्च घटाकर, बिना इंडेक्सेशन (धारा 72)। सूचीबद्ध बॉन्ड या डिबेंचर, या ज़ीरो-कूपन बॉन्ड, {M} महीने से ज़्यादा रखा तो दीर्घकालिक है (धारा 2(101)) और उस पर {R} कर लगता है (धारा 197)।'.format(**_F),
            'मार्केट-लिंक्ड डिबेंचर, और {CD} जुलाई {CY} से बेचा, भुनाया या परिपक्व हुआ गैर-सूचीबद्ध बॉन्ड या डिबेंचर, हमेशा अल्पकालिक है (धारा 76)। अल्पकालिक लाभ आपकी आय में जुड़ता है और स्लैब दरों से कर लगता है।'.format(**_F),
            'ब्याज पर उसी साल स्लैब दरों से कर लगता है जिसमें मिला। साल में {X} से ज़्यादा होने पर देने वाला {T} TDS काटता है (धारा 393(1)), PAN न हो तो {N}; यह आपके कर में गिना जाता है।'.format(**_F),
        ]),
        ('ध्यान रखें', [
            'यहाँ ज़ीरो-कूपन बॉन्ड वह है जिसे केंद्र सरकार ने अधिसूचित किया है (धारा 2(112))। यह पेज धारा 76 को गैर-सूचीबद्ध ज़ीरो-कूपन बॉन्ड पर भी लागू मानता है; कर सलाहकार से पूछ लें।',
            'कर-मुक्त बॉन्ड का ब्याज छूट में है: ब्याज ख़ाली छोड़ें। दो कूपन तारीखों के बीच बेचे सूचीबद्ध बॉन्ड की कीमत कॉन्ट्रैक्ट नोट के हिसाब से डालें; कीमत में शामिल ब्याज पर कर का हिसाब यहाँ नहीं है।',
            'घाटा पूँजीगत लाभ से घटाया जा सकता है (दीर्घकालिक घाटा सिर्फ़ दीर्घकालिक लाभ से) और {Y} कर वर्षों तक आगे ले जाया जा सकता है। कर वर्ष {TY} से पहले की बिक्री पर यही नियम आयकर अधिनियम, 1961 में थे।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बॉन्ड या डिबेंचर',
    'What you held':
        'आपके पास क्या था',
    'Listed bond or debenture':
        'सूचीबद्ध बॉन्ड या डिबेंचर',
    'Unlisted bond or debenture':
        'गैर-सूचीबद्ध बॉन्ड या डिबेंचर',
    'Market-linked debenture':
        'मार्केट-लिंक्ड डिबेंचर',
    'Zero-coupon bond, listed':
        'ज़ीरो-कूपन बॉन्ड, सूचीबद्ध',
    'Zero-coupon bond, not listed':
        'ज़ीरो-कूपन बॉन्ड, सूचीबद्ध नहीं',
    'Date you bought it':
        'ख़रीदने की तारीख',
    'The day it was allotted to you, or the day you bought it':
        'जिस दिन आपको आवंटित हुआ, या जिस दिन आपने ख़रीदा',
    'What you paid':
        'आपने कितना दिया',
    'The price, plus brokerage when you bought':
        'कीमत, और ख़रीदते समय का ब्रोकरेज',
    'Date you sold it, or it was redeemed or matured':
        'बेचने, भुनाने या परिपक्व होने की तारीख',
    'What you got':
        'आपको कितना मिला',
    'The sale price or the redemption amount, without the interest':
        'बिक्री की कीमत या भुनाने की रकम, ब्याज के बिना',
    'Costs of selling':
        'बेचने का खर्च',
    'Brokerage and charges':
        'ब्रोकरेज और शुल्क',
    'Interest you got in that tax year':
        'उस कर वर्ष में मिला ब्याज',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'साल में इस बॉन्ड या डिबेंचर पर मिले कूपन; न मिले हों तो ख़ाली छोड़ें',
    'Tax on your bond':
        'आपके बॉन्ड पर कर',
    'Pick what you held and enter the dates and the amounts.':
        'आपके पास क्या था वह चुनें और तारीखें व रकम डालें।',
    'TDS rates on interest and more':
        'ब्याज और दूसरे भुगतानों पर TDS दरें',
    'Short or long-term, any asset':
        'अल्पकालिक या दीर्घकालिक, किसी भी संपत्ति पर',
    'Enter both dates, what you paid and what you got.':
        'दोनों तारीखें, आपने कितना दिया और कितना मिला, डालें।',
    'The sale date is before the purchase date. Check both dates.':
        'बेचने की तारीख ख़रीदने की तारीख से पहले है। दोनों तारीखें जाँच लें।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिंक्ड डिबेंचर का लाभ हमेशा अल्पकालिक होता है (धारा 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्पकालिक लाभ आपकी आय में जुड़ता है और उस पर आपकी स्लैब दरों से कर लगता है।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ज़ीरो-कूपन बॉन्ड पर ब्याज नहीं मिलता: परिपक्वता पर मिला पूरा अंतर पूँजीगत लाभ है। सिर्फ़ केंद्र सरकार द्वारा अधिसूचित बॉन्ड ही गिना जाता है (धारा 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'यह पेज धारा 76 को गैर-सूचीबद्ध ज़ीरो-कूपन बॉन्ड पर भी लागू मानता है। कर सलाहकार से पूछ लें।',
    'No gain and no loss':
        'न लाभ, न घाटा',
    'Long-term loss':
        'दीर्घकालिक घाटा',
    'Short-term loss':
        'अल्पकालिक घाटा',
    'Gain':
        'लाभ',
    'Loss':
        'घाटा',
    'Tax on the gain, new regime':
        'लाभ पर कर, नई व्यवस्था',
    'Tax on the gain, old regime':
        'लाभ पर कर, पुरानी व्यवस्था',
    'Tax on the interest, new regime':
        'ब्याज पर कर, नई व्यवस्था',
    'Tax on the interest, old regime':
        'ब्याज पर कर, पुरानी व्यवस्था',
    'TDS on the interest':
        'ब्याज पर TDS',
    'On the gain':
        'लाभ पर',
    'On the interest':
        'ब्याज पर',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'यह कैलकुलेटर $1 से हुई बिक्री के लिए है, जब मौजूदा नियम शुरू हुए।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'यह कैलकुलेटर कर वर्ष $1 के अंत तक की बिक्री के लिए है।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 से बेचा या भुनाया गया गैर-सूचीबद्ध बॉन्ड या डिबेंचर हमेशा अल्पकालिक होता है (धारा 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 महीने से ज़्यादा रखा, इसलिए दीर्घकालिक (धारा 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 महीने या उससे कम रखा, इसलिए अल्पकालिक (धारा 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बॉन्ड या डिबेंचर के दीर्घकालिक लाभ पर इंडेक्सेशन नहीं मिलता; उस पर $1 कर लगता है (धारा 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'अल्पकालिक घाटा किसी भी पूँजीगत लाभ से घटाया जा सकता है, दीर्घकालिक घाटा सिर्फ़ दीर्घकालिक लाभ से। जो बचे वह $1 कर वर्षों तक आगे ले जाया जा सकता है (धारा 108 और 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'एक देने वाले से साल में ब्याज $2 से ज़्यादा हो तो उस पर $1 TDS कटता है (धारा 393(1)), PAN के बिना $3। यह आपके कर का हिस्सा है, अतिरिक्त नहीं: इसे अपने रिटर्न में क्लेम करें।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घकालिक लाभ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घकालिक घाटा: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्पकालिक लाभ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्पकालिक घाटा: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 से पहले के कर वर्ष के लिए यही नियम आयकर अधिनियम, $2 में थे।'),
]
