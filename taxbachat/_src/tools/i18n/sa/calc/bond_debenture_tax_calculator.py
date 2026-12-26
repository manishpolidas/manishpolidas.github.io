"""Sanskrit page sa/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='ऋणपत्र-डिबेञ्चरकर-गणकम्',
    title='ऋणपत्र-डिबेञ्चरकर-गणकम्: सूचीबद्धम्, असूचीबद्धम्, विपणि-सम्बद्धम्, संस्कृते' + " | " + C.SITE_NAME,
    desc='ऋणपत्रं, डिबेञ्चर-पत्रं, विपणि-सम्बद्ध-डिबेञ्चरं, शून्य-कूपन-ऋणपत्रं वा विक्रीतं मोचितं वा? लाभः अल्पकालिकः दीर्घकालिकः वा, तस्मिन् व्याजे च करः पश्यतु।',
    blurb='सूचीबद्धम्, असूचीबद्धम्, विपणि-सम्बद्धं शून्य-कूपनं वा: अल्पकालिकं दीर्घकालिकं वा, लाभे व्याजे च करः, TDS च।',
    h1='ऋणपत्र-डिबेञ्चरकर-गणकम्',
    lede='भवतः समीपे किम् आसीत् इति चिनोतु, कियत् दत्तं, कियत् प्राप्तं, तिथीः वर्षस्य व्याजं च लिखतु। लाभः अल्पकालिकः दीर्घकालिकः वा, प्रत्येकस्यां व्यवस्थायां तस्मिन् व्याजे च करः, व्याजे TDS च पश्यतु।',
    small='निवेशरूपेण ऋणपत्रं धारयतः निवासिव्यक्तेः कृते, {CD} जुलाई {CY} तः करवर्षस्य {TY} अन्तपर्यन्तं विक्रये। करः नाम लाभेन सह विना च, ततः व्याजं योजयित्वा, वर्षे भवतः करस्य अन्तरम्, छूटः (rebate), अधिभारः सेस् च सहितम्।'.format(**_F) + " " + SHORT,
    secs=[
        ('गणना कथम्', [
            'लाभः = प्राप्तात् दत्तं मूल्यं विक्रयव्ययं च अपाकृत्य, इण्डेक्सेशन् विना (धारा 72)। सूचीबद्धम् ऋणपत्रं डिबेञ्चर-पत्रं वा, शून्य-कूपन-ऋणपत्रं वा, {M} मासेभ्यः अधिकं धृतं चेत् दीर्घकालिकम् (धारा 2(101)), तस्मिन् {R} करः (धारा 197)।'.format(**_F),
            'विपणि-सम्बद्धं डिबेञ्चर-पत्रं, {CD} जुलाई {CY} तः विक्रीतं मोचितं परिपक्वं वा असूचीबद्धम् ऋणपत्रं डिबेञ्चर-पत्रं वा, सदा अल्पकालिकम् (धारा 76)। अल्पकालिकलाभः भवतः आये योज्यते स्लैब-दरैः करः च।'.format(**_F),
            'व्याजे यस्मिन् वर्षे प्राप्तं तस्मिन् एव वर्षे स्लैब-दरैः करः। वर्षे {X} अधिकं चेत् दाता {T} TDS कर्तयति (धारा 393(1)), PAN नास्ति चेत् {N}; एतत् भवतः करे एव गण्यते।'.format(**_F),
        ]),
        ('ध्यातव्यम्', [
            'अत्र शून्य-कूपन-ऋणपत्रं नाम केन्द्रसर्वकारेण अधिसूचितम् (धारा 2(112))। इदं पृष्ठं धारां 76 असूचीबद्धे शून्य-कूपन-ऋणपत्रे अपि प्रयोज्यां मन्यते; करविशेषज्ञं पृच्छतु।',
            'करमुक्त-ऋणपत्राणां व्याजं छूटे अस्ति: व्याजं रिक्तं त्यजतु। द्वयोः कूपन-तिथ्योः मध्ये विक्रीतस्य सूचीबद्ध-ऋणपत्रस्य मूल्यं कॉन्ट्रैक्ट-नोट् अनुसारं लिखतु; मूल्ये अन्तर्गतस्य व्याजस्य करगणना अत्र नास्ति।',
            'हानिः मूलधनलाभेभ्यः अपाकर्तुं शक्यते (दीर्घकालिकहानिः केवलं दीर्घकालिकलाभेभ्यः), {Y} करवर्षपर्यन्तम् अग्रे नेतुं च शक्यते। करवर्षात् {TY} पूर्वं विक्रये एते एव नियमाः आयकर-अधिनियमे, 1961 आसन्।'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'ऋणपत्रं डिबेञ्चर-पत्रं वा',
    'What you held':
        'भवतः समीपे किम् आसीत्',
    'Listed bond or debenture':
        'सूचीबद्धम् ऋणपत्रं डिबेञ्चर-पत्रं वा',
    'Unlisted bond or debenture':
        'असूचीबद्धम् ऋणपत्रं डिबेञ्चर-पत्रं वा',
    'Market-linked debenture':
        'विपणि-सम्बद्धं डिबेञ्चर-पत्रम्',
    'Zero-coupon bond, listed':
        'शून्य-कूपन-ऋणपत्रम्, सूचीबद्धम्',
    'Zero-coupon bond, not listed':
        'शून्य-कूपन-ऋणपत्रम्, असूचीबद्धम्',
    'Date you bought it':
        'क्रयतिथिः',
    'The day it was allotted to you, or the day you bought it':
        'यस्मिन् दिने भवते आवण्टितम्, यस्मिन् दिने भवता क्रीतं वा',
    'What you paid':
        'भवता कियत् दत्तम्',
    'The price, plus brokerage when you bought':
        'मूल्यं, क्रयसमये दलाली च',
    'Date you sold it, or it was redeemed or matured':
        'विक्रय-मोचन-परिपक्वता-तिथिः',
    'What you got':
        'भवता कियत् प्राप्तम्',
    'The sale price or the redemption amount, without the interest':
        'विक्रयमूल्यं मोचनराशिः वा, व्याजं विना',
    'Costs of selling':
        'विक्रयव्ययः',
    'Brokerage and charges':
        'दलाली शुल्कानि च',
    'Interest you got in that tax year':
        'तस्मिन् करवर्षे प्राप्तं व्याजम्',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'वर्षे अस्मिन् ऋणपत्रे डिबेञ्चर-पत्रे वा प्राप्ताः कूपनाः; न चेत् रिक्तं त्यजतु',
    'Tax on your bond':
        'भवतः ऋणपत्रे करः',
    'Pick what you held and enter the dates and the amounts.':
        'भवतः समीपे किम् आसीत् इति चिनोतु, तिथीः राशीन् च लिखतु।',
    'TDS rates on interest and more':
        'व्याजे अन्यदेयेषु च TDS-दराः',
    'Short or long-term, any asset':
        'अल्पकालिकं दीर्घकालिकं वा, कस्यामपि सम्पत्तौ',
    'Enter both dates, what you paid and what you got.':
        'उभे तिथी, भवता कियत् दत्तं कियत् प्राप्तं च, लिखतु।',
    'The sale date is before the purchase date. Check both dates.':
        'विक्रयतिथिः क्रयतिथेः पूर्वम् अस्ति। उभे तिथी परीक्षताम्।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'विपणि-सम्बद्ध-डिबेञ्चर-पत्रस्य लाभः सदा अल्पकालिकः (धारा 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्पकालिकलाभः भवतः आये योज्यते, तस्मिन् भवतः स्लैब-दरैः करः भवति।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'शून्य-कूपन-ऋणपत्रे व्याजं नास्ति: परिपक्वतायां प्राप्तं सम्पूर्णम् अन्तरं मूलधनलाभः। केवलं केन्द्रसर्वकारेण अधिसूचितम् ऋणपत्रम् एव गण्यते (धारा 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'इदं पृष्ठं धारां 76 असूचीबद्धे शून्य-कूपन-ऋणपत्रे अपि प्रयोज्यां मन्यते। करविशेषज्ञं पृच्छतु।',
    'No gain and no loss':
        'न लाभः, न हानिः',
    'Long-term loss':
        'दीर्घकालिकहानिः',
    'Short-term loss':
        'अल्पकालिकहानिः',
    'Gain':
        'लाभः',
    'Loss':
        'हानिः',
    'Tax on the gain, new regime':
        'लाभे करः, नूतनव्यवस्था',
    'Tax on the gain, old regime':
        'लाभे करः, पुरातनव्यवस्था',
    'Tax on the interest, new regime':
        'व्याजे करः, नूतनव्यवस्था',
    'Tax on the interest, old regime':
        'व्याजे करः, पुरातनव्यवस्था',
    'TDS on the interest':
        'व्याजे TDS',
    'On the gain':
        'लाभे',
    'On the interest':
        'व्याजे',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'इदं गणकं $1 तः जातानां विक्रयाणां कृते, यदा वर्तमाननियमाः आरब्धाः।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'इदं गणकं करवर्षस्य $1 अन्तपर्यन्तं विक्रयाणां कृते।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 तः विक्रीतं मोचितं वा असूचीबद्धम् ऋणपत्रं डिबेञ्चर-पत्रं वा सदा अल्पकालिकम् (धारा 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 मासेभ्यः अधिकं धृतम्, अतः दीर्घकालिकम् (धारा 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 मासान् न्यूनं वा धृतम्, अतः अल्पकालिकम् (धारा 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'ऋणपत्रस्य डिबेञ्चर-पत्रस्य वा दीर्घकालिकलाभे इण्डेक्सेशन् नास्ति; तस्मिन् $1 करः (धारा 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'अल्पकालिकहानिः कस्मात् अपि मूलधनलाभात् अपाकर्तुं शक्यते, दीर्घकालिकहानिः केवलं दीर्घकालिकलाभेभ्यः। अवशिष्टं $1 करवर्षपर्यन्तम् अग्रे नेतुं शक्यते (धारे 108, 111)।'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'एकस्मात् दातुः वर्षे व्याजं $2 अधिकं चेत् $1 TDS कर्त्यते (धारा 393(1)), PAN विना $3। एतत् भवतः करस्य एव भागः, न अतिरिक्तम्: रिटर्न-पत्रे दावं करोतु।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घकालिकलाभः: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घकालिकहानिः: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्पकालिकलाभः: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्पकालिकहानिः: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 इत्यस्मात् पूर्वतनकरवर्षेभ्यः एते एव नियमाः आयकर-अधिनियमे, $2 आसन्।'),
]
