"""Dogri page doi/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='बॉन्ड ते डिबेंचर टैक्स कैलकुलेटर',
    title='बॉन्ड ते डिबेंचर टैक्स कैलकुलेटर: सूचीबद्ध, असूचीबद्ध, मार्केट-लिंक्ड, डोगरी च' + " | " + C.SITE_NAME,
    desc='बॉन्ड, डिबेंचर, मार्केट-लिंक्ड डिबेंचर जां ज़ीरो-कूपन बॉन्ड बेचेआ जां भुनाया? दिक्खो लाभ अल्पकालिक ऐ जां दीर्घकालिक, उस पर ते ब्याज पर किन्ना टैक्स बनदा ऐ।',
    blurb='सूचीबद्ध, असूचीबद्ध, मार्केट-लिंक्ड जां ज़ीरो-कूपन: अल्पकालिक जां दीर्घकालिक, लाभ ते ब्याज पर टैक्स, ते TDS।',
    h1='बॉन्ड ते डिबेंचर टैक्स कैलकुलेटर',
    lede='तुंदे कोल केह् हा ओह् चुनो, किन्ना दित्ता, किन्ना मिलेआ, तरीकां ते साल दा ब्याज भरो। दिक्खो लाभ अल्पकालिक ऐ जां दीर्घकालिक, हर व्यवस्था च उस पर ते ब्याज पर टैक्स, ते ब्याज पर TDS।',
    small='निवेश दे तौर पर बॉन्ड रक्खने आह्\u200cले निवासी व्यक्ति आस्तै, {CD} जुलाई {CY} थमां टैक्स साल {TY} दे अंत तगर दी बिक्री पर। टैक्स लाभ कन्नै ते बगैर, फ्ही ब्याज जोड़ियै, साल दे तुंदे टैक्स दा फर्क ऐ, छूट (rebate), सरचार्ज ते सेस समेत।'.format(**_F) + " " + SHORT,
    secs=[
        ("हिसाब कि'यां होंदा ऐ", [
            'लाभ = जो मिलेआ, उसदे चा दित्ती कीमत ते बेचने दा खर्चा घटाइयै, इंडेक्सेशन बगैर (धारा 72)। सूचीबद्ध बॉन्ड जां डिबेंचर, जां ज़ीरो-कूपन बॉन्ड, {M} म्हीनें शा मता रक्खेआ तां दीर्घकालिक (धारा 2(101)) ते उस पर {R} टैक्स (धारा 197)।'.format(**_F),
            'मार्केट-लिंक्ड डिबेंचर, ते {CD} जुलाई {CY} थमां बेचेआ, भुनाया जां पक्केआ असूचीबद्ध बॉन्ड जां डिबेंचर, हमेशां अल्पकालिक ऐ (धारा 76)। अल्पकालिक लाभ तुंदी आमदनी च जुड़दा ऐ ते स्लैब दरें कन्नै टैक्स लगदा ऐ।'.format(**_F),
            'ब्याज पर उस्सै साल स्लैब दरें कन्नै टैक्स लगदा ऐ जिस च मिलेआ। साल च {X} शा मता होने पर देने आह्\u200cला {T} TDS कटदा ऐ (धारा 393(1)), PAN नेईं होऐ तां {N}; एह् तुंदे टैक्स च गै गिनेआ जंदा ऐ।'.format(**_F),
        ]),
        ('ध्यान रक्खो', [
            'इत्थें ज़ीरो-कूपन बॉन्ड ओह् ऐ जेह्\u200cदा केंद्र सरकार नै अधिसूचित कीते दा ऐ (धारा 2(112))। एह् सफा धारा 76 गी असूचीबद्ध ज़ीरो-कूपन बॉन्ड पर बी लागू मनदा ऐ; टैक्स सलाहकार कोला पुच्छी लैओ।',
            'टैक्स-मुक्त बॉन्ड दा ब्याज छूट च ऐ: ब्याज खाली छोड़ो। दो कूपन तरीकें दे बिच्च बेचे दे सूचीबद्ध बॉन्ड दी कीमत कॉन्ट्रैक्ट नोट मताबक भरो; कीमत च शामल ब्याज पर टैक्स दा हिसाब इत्थें नेईं ऐ।',
            'घाटा पूंजीगत लाभ चा घटाया जाई सकदा ऐ (दीर्घकालिक घाटा सिर्फ दीर्घकालिक लाभ चा) ते {Y} टैक्स सालें तगर अग्गें लेई जाया जाई सकदा ऐ। टैक्स साल {TY} शा पैह्\u200cले दी बिक्री आस्तै एह्\u200cऐ नियम आयकर अधिनियम, 1961 च हे।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बॉन्ड जां डिबेंचर',
    'What you held':
        'तुंदे कोल केह् हा',
    'Listed bond or debenture':
        'सूचीबद्ध बॉन्ड जां डिबेंचर',
    'Unlisted bond or debenture':
        'असूचीबद्ध बॉन्ड जां डिबेंचर',
    'Market-linked debenture':
        'मार्केट-लिंक्ड डिबेंचर',
    'Zero-coupon bond, listed':
        'ज़ीरो-कूपन बॉन्ड, सूचीबद्ध',
    'Zero-coupon bond, not listed':
        'ज़ीरो-कूपन बॉन्ड, सूचीबद्ध नेईं',
    'Date you bought it':
        'खरीदने दी तरीक',
    'The day it was allotted to you, or the day you bought it':
        'जिस दिन तुसेंगी अलाट होआ, जां जिस दिन तुसें खरीदेआ',
    'What you paid':
        'तुसें किन्ना दित्ता',
    'The price, plus brokerage when you bought':
        'कीमत, ते खरीददे बेल्लै दी ब्रोकरेज',
    'Date you sold it, or it was redeemed or matured':
        'बेचने, भुनाने जां पक्कने दी तरीक',
    'What you got':
        'तुसेंगी किन्ना मिलेआ',
    'The sale price or the redemption amount, without the interest':
        'बिक्री दी कीमत जां भुनाने दी रकम, ब्याज बगैर',
    'Costs of selling':
        'बेचने दा खर्चा',
    'Brokerage and charges':
        'ब्रोकरेज ते शुल्क',
    'Interest you got in that tax year':
        'उस टैक्स साल च मिलेआ ब्याज',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'साल च इस बॉन्ड जां डिबेंचर पर मिले कूपन; नेईं मिले होन तां खाली छोड़ो',
    'Tax on your bond':
        'तुंदे बॉन्ड पर टैक्स',
    'Pick what you held and enter the dates and the amounts.':
        'तुंदे कोल केह् हा ओह् चुनो ते तरीकां ते रकमां भरो।',
    'TDS rates on interest and more':
        'ब्याज ते होर भुगतानें पर TDS दरां',
    'Short or long-term, any asset':
        'अल्पकालिक जां दीर्घकालिक, कुसै बी संपत्ति पर',
    'Enter both dates, what you paid and what you got.':
        'दोऐ तरीकां, तुसें किन्ना दित्ता ते किन्ना मिलेआ, भरो।',
    'The sale date is before the purchase date. Check both dates.':
        'बेचने दी तरीक खरीदने दी तरीक शा पैह्\u200cले दी ऐ। दोऐ तरीकां जांची लैओ।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिंक्ड डिबेंचर दा लाभ हमेशां अल्पकालिक होंदा ऐ (धारा 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्पकालिक लाभ तुंदी आमदनी च जुड़दा ऐ ते उस पर तुंदी स्लैब दरें कन्नै टैक्स लगदा ऐ।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'ज़ीरो-कूपन बॉन्ड पर ब्याज नेईं मिलदा: पक्कने पर मिले दा पूरा फर्क पूंजीगत लाभ ऐ। सिर्फ केंद्र सरकार आसेआ अधिसूचित बॉन्ड गै गिनेआ जंदा ऐ (धारा 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'एह् सफा धारा 76 गी असूचीबद्ध ज़ीरो-कूपन बॉन्ड पर बी लागू मनदा ऐ। टैक्स सलाहकार कोला पुच्छी लैओ।',
    'No gain and no loss':
        'नां लाभ, नां घाटा',
    'Long-term loss':
        'दीर्घकालिक घाटा',
    'Short-term loss':
        'अल्पकालिक घाटा',
    'Gain':
        'लाभ',
    'Loss':
        'घाटा',
    'Tax on the gain, new regime':
        'लाभ पर टैक्स, नमीं व्यवस्था',
    'Tax on the gain, old regime':
        'लाभ पर टैक्स, परानी व्यवस्था',
    'Tax on the interest, new regime':
        'ब्याज पर टैक्स, नमीं व्यवस्था',
    'Tax on the interest, old regime':
        'ब्याज पर टैक्स, परानी व्यवस्था',
    'TDS on the interest':
        'ब्याज पर TDS',
    'On the gain':
        'लाभ पर',
    'On the interest':
        'ब्याज पर',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'एह् कैलकुलेटर $1 थमां होई दी बिक्री आस्तै ऐ, जदूं मौजूदा नियम शुरू होए।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'एह् कैलकुलेटर टैक्स साल $1 दे अंत तगर दी बिक्री आस्तै ऐ।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 थमां बेचेआ जां भुनाया गेदा असूचीबद्ध बॉन्ड जां डिबेंचर हमेशां अल्पकालिक होंदा ऐ (धारा 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 म्हीनें शा मता रक्खेआ, इस करी दीर्घकालिक (धारा 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 म्हीने जां घट्ट रक्खेआ, इस करी अल्पकालिक (धारा 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बॉन्ड जां डिबेंचर दे दीर्घकालिक लाभ पर इंडेक्सेशन नेईं मिलदा; उस पर $1 टैक्स लगदा ऐ (धारा 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'अल्पकालिक घाटा कुसै बी पूंजीगत लाभ चा घटाया जाई सकदा ऐ, दीर्घकालिक घाटा सिर्फ दीर्घकालिक लाभ चा। जेह्\u200cड़ा बचै ओह् $1 टैक्स सालें तगर अग्गें लेई जाया जाई सकदा ऐ (धारा 108 ते 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'इक देने आह्\u200cले कोला साल च ब्याज $2 शा मता होऐ तां $1 TDS कटदा ऐ (धारा 393(1)), PAN बगैर $3। एह् तुंदे टैक्स दा हिस्सा ऐ, अतिरिक्त नेईं: रिटर्न च क्लेम करो।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घकालिक लाभ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घकालिक घाटा: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्पकालिक लाभ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्पकालिक घाटा: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     "$1 शा पैह्\u200cलें दे टैक्स ब'रें आस्तै एह्\u200cऐ नियम आमदन टैक्स अधिनियम, $2 च हे।"),
]
