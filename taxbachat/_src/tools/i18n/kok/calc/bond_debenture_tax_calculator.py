"""Konkani page kok/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='बॉण्ड आनी डिबेंचर कर कॅल्क्युलेटर',
    title='बॉण्ड आनी डिबेंचर कर कॅल्क्युलेटर: वळेरेंतलो, वळेरे भायलो, मार्केट-लिंक्ड, कोंकणींत' + " | " + C.SITE_NAME,
    desc='बॉण्ड, डिबेंचर, मार्केट-लिंक्ड डिबेंचर वा झिरो-कूपन बॉण्ड विकलो वा रिडीम केलो? फायदो अल्प मुदतीचो काय दीर्घ मुदतीचो, ताचेर आनी व्याजाचेर कितलो कर तें पळयात.',
    blurb='वळेरेंतलो, वळेरे भायलो, मार्केट-लिंक्ड वा झिरो-कूपन: अल्प वा दीर्घ मुदतीचो, फायद्याचेर आनी व्याजाचेर कर, आनी TDS.',
    h1='बॉण्ड आनी डिबेंचर कर कॅल्क्युलेटर',
    lede='तुमचे कडेन कितें आशिल्लें तें वेंचात, कितले दिले, कितले मेळ्ळे, तारखो आनी वर्साचें व्याज भरात. फायदो अल्प मुदतीचो काय दीर्घ मुदतीचो, दरेक पद्दतींत ताचेर आनी व्याजाचेर कर, आनी व्याजाचेर TDS पळयात.',
    small='गुंतवणूक म्हूण बॉण्ड दवरपी निवासी व्यक्तीखातीर, {CD} जुलय {CY} सावन कर वर्स {TY} चो शेवट मेरेनच्या विक्रेचेर. कर म्हळ्यार फायदो धरून आनी धरनासतना, मागीर व्याज जोडून, वर्सांतल्या तुमच्या कराचो फरक, सवलत (rebate), अधिभार आनी सेस धरून.'.format(**_F) + " " + SHORT,
    secs=[
        ('हिशोब कसो जाता', [
            'फायदो = मेळिल्ली रक्कम, तातूंतल्यान दिल्लें मोल आनी विकपाचो खर्च वजा करून, इंडेक्सेशन नासतना (कलम 72). वळेरेंतलो बॉण्ड वा डिबेंचर, वा झिरो-कूपन बॉण्ड, {M} म्हयन्यां परस चड दवरलो जाल्यार दीर्घ मुदतीचो (कलम 2(101)) आनी ताचेर {R} कर (कलम 197).'.format(**_F),
            'मार्केट-लिंक्ड डिबेंचर, आनी {CD} जुलय {CY} सावन विकिल्लो, रिडीम जाल्लो वा मुदत पुराय जाल्लो वळेरे भायलो बॉण्ड वा डिबेंचर, सदांच अल्प मुदतीचो (कलम 76). अल्प मुदतीचो फायदो तुमच्या उत्पन्नांत जोडटात आनी स्लॅब दरान कर लागता.'.format(**_F),
            'व्याजाचेर तें मेळिल्ल्या वर्साकच स्लॅब दरान कर लागता. वर्सांत {X} परस चड जाल्यार दिवपी {T} TDS कापता (कलम 393(1)), PAN नासल्यार {N}; हो तुमच्या करांतूच मेजतात.'.format(**_F),
        ]),
        ('हें लक्षांत दवरात', [
            'हांगा झिरो-कूपन बॉण्ड म्हळ्यार केंद्र सरकारान अधिसूचीत केल्लो बॉण्ड (कलम 2(112)). हें पान कलम 76 वळेरे भायल्या झिरो-कूपन बॉण्डाकूय लागू मानता; कर सल्लागाराक विचारात.',
            'कर-मुक्त बॉण्डाचें व्याज सुटींत आसा: व्याज रिकामें दवरात. दोन कूपन तारखां मदीं विकिल्ल्या वळेरेंतल्या बॉण्डाचें मोल कॉन्ट्रॅक्ट नोटा प्रमाण भरात; मोलांतल्या व्याजाचेर कराचो हिशोब हांगा ना.',
            'लुकसाण भांडवली फायद्यांतल्यान वजा जाता (दीर्घ मुदतीचें लुकसाण फकत दीर्घ मुदतीच्या फायद्यांतल्यान) आनी {Y} कर वर्सां मेरेन फुडें व्हरूंक मेळटा. कर वर्स {TY} चे आदल्या विक्रेक हेच नेम आयकर कायदो, 1961 हातूंत आशिल्ले.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बॉण्ड वा डिबेंचर',
    'What you held':
        'तुमचे कडेन कितें आशिल्लें',
    'Listed bond or debenture':
        'वळेरेंतलो बॉण्ड वा डिबेंचर',
    'Unlisted bond or debenture':
        'वळेरे भायलो बॉण्ड वा डिबेंचर',
    'Market-linked debenture':
        'मार्केट-लिंक्ड डिबेंचर',
    'Zero-coupon bond, listed':
        'झिरो-कूपन बॉण्ड, वळेरेंतलो',
    'Zero-coupon bond, not listed':
        'झिरो-कूपन बॉण्ड, वळेरे भायलो',
    'Date you bought it':
        'विकतें घेतिल्ली तारीक',
    'The day it was allotted to you, or the day you bought it':
        'जे दीस तुमकां वांटप जालें, वा जे दीस तुमी विकतें घेतलें',
    'What you paid':
        'तुमी कितले दिले',
    'The price, plus brokerage when you bought':
        'मोल, आनी विकतें घेतना ब्रोकरेज',
    'Date you sold it, or it was redeemed or matured':
        'विकिल्ली, रिडीम जाल्ली वा मुदत पुराय जाल्ली तारीक',
    'What you got':
        'तुमकां कितले मेळ्ळे',
    'The sale price or the redemption amount, without the interest':
        'विक्रेचें मोल वा रिडीमची रक्कम, व्याज नासतना',
    'Costs of selling':
        'विकपाचो खर्च',
    'Brokerage and charges':
        'ब्रोकरेज आनी शुल्क',
    'Interest you got in that tax year':
        'त्या कर वर्सांत मेळिल्लें व्याज',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'वर्सांत ह्या बॉण्डाचेर वा डिबेंचराचेर मेळिल्ले कूपन; ना जाल्यार रिकामें दवरात',
    'Tax on your bond':
        'तुमच्या बॉण्डाचेर कर',
    'Pick what you held and enter the dates and the amounts.':
        'तुमचे कडेन कितें आशिल्लें तें वेंचात आनी तारखो आनी रकमो भरात.',
    'TDS rates on interest and more':
        'व्याज आनी हेर पावत्यांचेर TDS दर',
    'Short or long-term, any asset':
        'अल्प वा दीर्घ मुदतीचो, खंयच्याय मालमत्तेचेर',
    'Enter both dates, what you paid and what you got.':
        'दोनूय तारखो, तुमी कितले दिले आनी कितले मेळ्ळे, भरात.',
    'The sale date is before the purchase date. Check both dates.':
        'विकिल्ली तारीक विकतें घेतिल्ल्या तारखे आदीं आसा. दोनूय तारखो तपासात.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिंक्ड डिबेंचराचो फायदो सदांच अल्प मुदतीचो आसता (कलम 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्प मुदतीचो फायदो तुमच्या उत्पन्नांत जोडटात आनी ताचेर तुमच्या स्लॅब दरान कर लागता.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'झिरो-कूपन बॉण्डाचेर व्याज मेळना: मुदत पुराय जातना मेळपी सगळो फरक भांडवली फायदो. फकत केंद्र सरकारान अधिसूचीत केल्लो बॉण्डूच मेजतात (कलम 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'हें पान कलम 76 वळेरे भायल्या झिरो-कूपन बॉण्डाकूय लागू मानता. कर सल्लागाराक विचारात.',
    'No gain and no loss':
        'ना फायदो, ना लुकसाण',
    'Long-term loss':
        'दीर्घ मुदतीचें लुकसाण',
    'Short-term loss':
        'अल्प मुदतीचें लुकसाण',
    'Gain':
        'फायदो',
    'Loss':
        'लुकसाण',
    'Tax on the gain, new regime':
        'फायद्याचेर कर, नवी पद्दत',
    'Tax on the gain, old regime':
        'फायद्याचेर कर, पोरणी पद्दत',
    'Tax on the interest, new regime':
        'व्याजाचेर कर, नवी पद्दत',
    'Tax on the interest, old regime':
        'व्याजाचेर कर, पोरणी पद्दत',
    'TDS on the interest':
        'व्याजाचेर TDS',
    'On the gain':
        'फायद्याचेर',
    'On the interest':
        'व्याजाचेर',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'हो कॅल्क्युलेटर $1 सावन जाल्ल्या विक्रेखातीर, जेन्ना सद्याचे नेम सुरू जाले.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'हो कॅल्क्युलेटर कर वर्स $1 चो शेवट मेरेनच्या विक्रेखातीर.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 सावन विकिल्लो वा रिडीम केल्लो वळेरे भायलो बॉण्ड वा डिबेंचर सदांच अल्प मुदतीचो (कलम 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 म्हयन्यां परस चड दवरलो, देखून दीर्घ मुदतीचो (कलम 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 म्हयने वा उणो दवरलो, देखून अल्प मुदतीचो (कलम 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बॉण्डाच्या वा डिबेंचराच्या दीर्घ मुदतीच्या फायद्याक इंडेक्सेशन मेळना; ताचेर $1 कर लागता (कलम 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'अल्प मुदतीचें लुकसाण खंयच्याय भांडवली फायद्यांतल्यान वजा जाता, दीर्घ मुदतीचें लुकसाण फकत दीर्घ मुदतीच्या फायद्यांतल्यान. उरिल्लें $1 कर वर्सां मेरेन फुडें व्हरूंक मेळटा (कलम 108 आनी 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'एका दिवप्या कडल्यान वर्सांत व्याज $2 परस चड जाल्यार $1 TDS कापतात (कलम 393(1)), PAN नासतना $3. हो तुमच्या कराचोच भाग, चड न्हय: रिटर्नांत क्लेम करात.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घ मुदतीचो फायदो: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घ मुदतीचें लुकसाण: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्प मुदतीचो फायदो: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्प मुदतीचें लुकसाण: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 आदल्या कर वर्सां खातीर हेच नेम आयकर अधिनियम, $2 त आशिल्ले.'),
]
