"""Marathi page mr/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='बाँड आणि डिबेंचरवरील कर कॅल्क्युलेटर',
    title='बाँड आणि डिबेंचरवरील कर कॅल्क्युलेटर: सूचीबद्ध, असूचीबद्ध, मार्केट-लिंक्ड, मराठीत' + " | " + C.SITE_NAME,
    desc='बाँड, डिबेंचर, मार्केट-लिंक्ड डिबेंचर किंवा झिरो-कूपन बाँड विकला किंवा रिडीम केला? नफा अल्पकालीन की दीर्घकालीन, त्यावर आणि व्याजावर किती कर ते पाहा.',
    blurb='सूचीबद्ध, असूचीबद्ध, मार्केट-लिंक्ड किंवा झिरो-कूपन: अल्पकालीन की दीर्घकालीन, नफ्यावर आणि व्याजावर कर, आणि TDS.',
    h1='बाँड आणि डिबेंचरवरील कर कॅल्क्युलेटर',
    lede='तुमच्याकडे काय होते ते निवडा, किती दिले, किती मिळाले, तारखा आणि वर्षाचे व्याज भरा. नफा अल्पकालीन की दीर्घकालीन, प्रत्येक करप्रणालीत त्यावर आणि व्याजावर कर, आणि व्याजावरील TDS पाहा.',
    small='गुंतवणूक म्हणून बाँड ठेवणाऱ्या निवासी व्यक्तीसाठी, {CD} जुलै {CY} पासून कर वर्ष {TY} च्या अखेरपर्यंतच्या विक्रीवर. कर म्हणजे नफा धरून आणि न धरता, मग व्याज जोडून, वर्षातील तुमच्या करातील फरक, सवलत (rebate), अधिभार आणि सेससह.'.format(**_F) + " " + SHORT,
    secs=[
        ('हिशेब कसा होतो', [
            'नफा = मिळालेली रक्कम, त्यातून दिलेली किंमत आणि विक्रीचा खर्च वजा करून, इंडेक्सेशनशिवाय (कलम 72). सूचीबद्ध बाँड किंवा डिबेंचर, किंवा झिरो-कूपन बाँड, {M} महिन्यांपेक्षा जास्त ठेवला तर दीर्घकालीन (कलम 2(101)) आणि त्यावर {R} कर (कलम 197).'.format(**_F),
            'मार्केट-लिंक्ड डिबेंचर, आणि {CD} जुलै {CY} पासून विकलेले, रिडीम झालेले किंवा मुदत पूर्ण झालेले असूचीबद्ध बाँड किंवा डिबेंचर, नेहमी अल्पकालीन (कलम 76). अल्पकालीन नफा तुमच्या उत्पन्नात जोडला जातो आणि स्लॅब दराने कर लागतो.'.format(**_F),
            'व्याजावर ज्या वर्षी मिळाले त्याच वर्षी स्लॅब दराने कर लागतो. वर्षात {X} पेक्षा जास्त झाल्यास देणारा {T} TDS कापतो (कलम 393(1)), PAN नसल्यास {N}; हा तुमच्या करातच धरला जातो.'.format(**_F),
        ]),
        ('हे लक्षात ठेवा', [
            'इथे झिरो-कूपन बाँड म्हणजे केंद्र सरकारने अधिसूचित केलेला बाँड (कलम 2(112)). हे पान कलम 76 असूचीबद्ध झिरो-कूपन बाँडलाही लागू मानते; कर सल्लागाराला विचारा.',
            'करमुक्त बाँडचे व्याज सुटीत आहे: व्याज रिकामे ठेवा. दोन कूपन तारखांच्या मध्ये विकलेल्या सूचीबद्ध बाँडची किंमत कॉन्ट्रॅक्ट नोटप्रमाणे भरा; किमतीतील व्याजावरील कराचा हिशेब इथे नाही.',
            'तोटा भांडवली नफ्यातून वजा होतो (दीर्घकालीन तोटा फक्त दीर्घकालीन नफ्यातून) आणि {Y} कर वर्षांपर्यंत पुढे नेता येतो. कर वर्ष {TY} पूर्वीच्या विक्रीला हेच नियम आयकर अधिनियम, 1961 मध्ये होते.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बाँड किंवा डिबेंचर',
    'What you held':
        'तुमच्याकडे काय होते',
    'Listed bond or debenture':
        'सूचीबद्ध बाँड किंवा डिबेंचर',
    'Unlisted bond or debenture':
        'असूचीबद्ध बाँड किंवा डिबेंचर',
    'Market-linked debenture':
        'मार्केट-लिंक्ड डिबेंचर',
    'Zero-coupon bond, listed':
        'झिरो-कूपन बाँड, सूचीबद्ध',
    'Zero-coupon bond, not listed':
        'झिरो-कूपन बाँड, सूचीबद्ध नाही',
    'Date you bought it':
        'खरेदीची तारीख',
    'The day it was allotted to you, or the day you bought it':
        'ज्या दिवशी तुम्हाला वाटप झाले, किंवा ज्या दिवशी तुम्ही खरेदी केले',
    'What you paid':
        'तुम्ही किती दिले',
    'The price, plus brokerage when you bought':
        'किंमत, आणि खरेदीच्या वेळचे ब्रोकरेज',
    'Date you sold it, or it was redeemed or matured':
        'विक्री, रिडीम किंवा मुदतपूर्तीची तारीख',
    'What you got':
        'तुम्हाला किती मिळाले',
    'The sale price or the redemption amount, without the interest':
        'विक्रीची किंमत किंवा रिडीमची रक्कम, व्याजाशिवाय',
    'Costs of selling':
        'विक्रीचा खर्च',
    'Brokerage and charges':
        'ब्रोकरेज आणि शुल्क',
    'Interest you got in that tax year':
        'त्या कर वर्षात मिळालेले व्याज',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'वर्षात या बाँड किंवा डिबेंचरवर मिळालेले कूपन; नसल्यास रिकामे ठेवा',
    'Tax on your bond':
        'तुमच्या बाँडवरील कर',
    'Pick what you held and enter the dates and the amounts.':
        'तुमच्याकडे काय होते ते निवडा आणि तारखा व रकमा भरा.',
    'TDS rates on interest and more':
        'व्याज आणि इतर देयकांवरील TDS दर',
    'Short or long-term, any asset':
        'अल्पकालीन की दीर्घकालीन, कोणत्याही मालमत्तेवर',
    'Enter both dates, what you paid and what you got.':
        'दोन्ही तारखा, तुम्ही किती दिले आणि किती मिळाले, भरा.',
    'The sale date is before the purchase date. Check both dates.':
        'विक्रीची तारीख खरेदीच्या तारखेपूर्वीची आहे. दोन्ही तारखा तपासा.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिंक्ड डिबेंचरचा नफा नेहमी अल्पकालीन असतो (कलम 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्पकालीन नफा तुमच्या उत्पन्नात जोडला जातो आणि त्यावर तुमच्या स्लॅब दराने कर लागतो.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'झिरो-कूपन बाँडवर व्याज मिळत नाही: मुदतपूर्तीला मिळणारा संपूर्ण फरक भांडवली नफा आहे. फक्त केंद्र सरकारने अधिसूचित केलेला बाँडच धरला जातो (कलम 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'हे पान कलम 76 असूचीबद्ध झिरो-कूपन बाँडलाही लागू मानते. कर सल्लागाराला विचारा.',
    'No gain and no loss':
        'ना नफा, ना तोटा',
    'Long-term loss':
        'दीर्घकालीन तोटा',
    'Short-term loss':
        'अल्पकालीन तोटा',
    'Gain':
        'नफा',
    'Loss':
        'तोटा',
    'Tax on the gain, new regime':
        'नफ्यावरील कर, नवीन करप्रणाली',
    'Tax on the gain, old regime':
        'नफ्यावरील कर, जुनी करप्रणाली',
    'Tax on the interest, new regime':
        'व्याजावरील कर, नवीन करप्रणाली',
    'Tax on the interest, old regime':
        'व्याजावरील कर, जुनी करप्रणाली',
    'TDS on the interest':
        'व्याजावरील TDS',
    'On the gain':
        'नफ्यावर',
    'On the interest':
        'व्याजावर',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'हा कॅल्क्युलेटर $1 पासूनच्या विक्रीसाठी आहे, जेव्हा सध्याचे नियम सुरू झाले.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'हा कॅल्क्युलेटर कर वर्ष $1 च्या अखेरपर्यंतच्या विक्रीसाठी आहे.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 पासून विकलेले किंवा रिडीम केलेले असूचीबद्ध बाँड किंवा डिबेंचर नेहमी अल्पकालीन असते (कलम 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 महिन्यांपेक्षा जास्त ठेवले, म्हणून दीर्घकालीन (कलम 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 महिने किंवा कमी ठेवले, म्हणून अल्पकालीन (कलम 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बाँड किंवा डिबेंचरच्या दीर्घकालीन नफ्याला इंडेक्सेशन मिळत नाही; त्यावर $1 कर लागतो (कलम 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'अल्पकालीन तोटा कोणत्याही भांडवली नफ्यातून वजा होतो, दीर्घकालीन तोटा फक्त दीर्घकालीन नफ्यातून. उरलेला तोटा $1 कर वर्षांपर्यंत पुढे नेता येतो (कलम 108 आणि 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'एका देणाऱ्याकडून वर्षात व्याज $2 पेक्षा जास्त झाल्यास $1 TDS कापला जातो (कलम 393(1)), PAN शिवाय $3. हा तुमच्या कराचाच भाग आहे, जादा नाही: रिटर्नमध्ये क्लेम करा.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घकालीन नफा: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घकालीन तोटा: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्पकालीन नफा: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्पकालीन तोटा: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 पूर्वीच्या कर वर्षासाठी हेच नियम आयकर अधिनियम, $2 मध्ये होते.'),
]
