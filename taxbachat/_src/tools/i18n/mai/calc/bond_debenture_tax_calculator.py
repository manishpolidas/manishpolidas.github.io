"""Maithili page mai/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='बॉन्ड आ डिबेंचर पर कर कैलकुलेटर',
    title='बॉन्ड आ डिबेंचर पर कर कैलकुलेटर: सूचीबद्ध, असूचीबद्ध, मार्केट-लिंक्ड, मैथिलीमे' + " | " + C.SITE_NAME,
    desc='बॉन्ड, डिबेंचर, मार्केट-लिंक्ड डिबेंचर वा जीरो-कूपन बॉन्ड बेचलहुँ वा भुनेलहुँ? देखू लाभ अल्पकालीन अछि वा दीर्घकालीन, ओहि पर आ सूद पर कतेक कर लगैत अछि।',
    blurb='सूचीबद्ध, असूचीबद्ध, मार्केट-लिंक्ड वा जीरो-कूपन: अल्पकालीन वा दीर्घकालीन, लाभ आ सूद पर कर, आ TDS।',
    h1='बॉन्ड आ डिबेंचर पर कर कैलकुलेटर',
    lede='अहाँ लग की छल से चुनू, कतेक देलहुँ, कतेक भेटल, तारीख आ सालक सूद भरू। देखू लाभ अल्पकालीन अछि वा दीर्घकालीन, सभ व्यवस्थामे ओहि पर आ सूद पर कर, आ सूद पर TDS।',
    small='निवेशक रूपमे बॉन्ड राखयबला निवासी व्यक्तिक लेल, {CD} जुलाई {CY} सँ कर वर्ष {TY} क अंत धरिक बिक्री पर। कर, लाभक संग आ बिना, फेर सूद जोड़ि, सालमे अहाँक करक अंतर अछि, छूट (rebate), अधिभार आ सेस सहित।'.format(**_F) + " " + SHORT,
    secs=[
        ('हिसाब कोना होइत अछि', [
            "लाभ = जे भेटल, ओहिमेसँ देल दाम आ बेचबाक खर्च घटा क', बिना इंडेक्सेशन (धारा 72)। सूचीबद्ध बॉन्ड वा डिबेंचर, वा जीरो-कूपन बॉन्ड, {M} माससँ बेसी राखल तँ दीर्घकालीन (धारा 2(101)) आ ओहि पर {R} कर (धारा 197)।".format(**_F),
            'मार्केट-लिंक्ड डिबेंचर, आ {CD} जुलाई {CY} सँ बेचल, भुनाओल वा परिपक्व असूचीबद्ध बॉन्ड वा डिबेंचर, सदिखन अल्पकालीन (धारा 76)। अल्पकालीन लाभ अहाँक आयमे जुड़ैत अछि आ स्लैब दरसँ कर लगैत अछि।'.format(**_F),
            'सूद पर ओही साल स्लैब दरसँ कर लगैत अछि जाहिमे भेटल। सालमे {X} सँ बेसी भेला पर देनिहार {T} TDS कटैत छथि (धारा 393(1)), PAN नहि रहला पर {N}; ई अहाँक करेमे गनल जाइत अछि।'.format(**_F),
        ]),
        ('ध्यान राखू', [
            'एतय जीरो-कूपन बॉन्ड ओ अछि जकरा केंद्र सरकार अधिसूचित कयने अछि (धारा 2(112))। ई पन्ना धारा 76 केँ असूचीबद्ध जीरो-कूपन बॉन्ड पर सेहो लागू मानैत अछि; कर सलाहकारसँ पूछि लिअ।',
            'कर-मुक्त बॉन्डक सूद छूटमे अछि: सूद खाली छोड़ू। दू कूपन तारीखक बीच बेचल सूचीबद्ध बॉन्डक दाम कॉन्ट्रैक्ट नोटक अनुसार भरू; दाममे सम्मिलित सूद पर करक हिसाब एतय नहि अछि।',
            "घाटा पूँजीगत लाभसँ घटाओल जा सकैत अछि (दीर्घकालीन घाटा मात्र दीर्घकालीन लाभसँ) आ {Y} कर वर्ष धरि आगाँ ल' जाओल जा सकैत अछि। कर वर्ष {TY} सँ पहिलुक बिक्री लेल यैह नियम आयकर अधिनियम, 1961 मे छल।".format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बॉन्ड वा डिबेंचर',
    'What you held':
        'अहाँ लग की छल',
    'Listed bond or debenture':
        'सूचीबद्ध बॉन्ड वा डिबेंचर',
    'Unlisted bond or debenture':
        'असूचीबद्ध बॉन्ड वा डिबेंचर',
    'Market-linked debenture':
        'मार्केट-लिंक्ड डिबेंचर',
    'Zero-coupon bond, listed':
        'जीरो-कूपन बॉन्ड, सूचीबद्ध',
    'Zero-coupon bond, not listed':
        'जीरो-कूपन बॉन्ड, सूचीबद्ध नहि',
    'Date you bought it':
        'कीनबाक तारीख',
    'The day it was allotted to you, or the day you bought it':
        'जाहि दिन अहाँकेँ आवंटित भेल, वा जाहि दिन अहाँ कीनलहुँ',
    'What you paid':
        'अहाँ कतेक देलहुँ',
    'The price, plus brokerage when you bought':
        'दाम, आ कीनैत कालक ब्रोकरेज',
    'Date you sold it, or it was redeemed or matured':
        'बेचबाक, भुनेबाक वा परिपक्व होयबाक तारीख',
    'What you got':
        'अहाँकेँ कतेक भेटल',
    'The sale price or the redemption amount, without the interest':
        'बिक्रीक दाम वा भुनेबाक रकम, सूदक बिना',
    'Costs of selling':
        'बेचबाक खर्च',
    'Brokerage and charges':
        'ब्रोकरेज आ शुल्क',
    'Interest you got in that tax year':
        'ओहि कर वर्षमे भेटल सूद',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'सालमे एहि बॉन्ड वा डिबेंचर पर भेटल कूपन; नहि भेटल हो तँ खाली छोड़ू',
    'Tax on your bond':
        'अहाँक बॉन्ड पर कर',
    'Pick what you held and enter the dates and the amounts.':
        'अहाँ लग की छल से चुनू आ तारीख आ रकम भरू।',
    'TDS rates on interest and more':
        'सूद आ आन भुगतान पर TDS दर',
    'Short or long-term, any asset':
        'अल्पकालीन वा दीर्घकालीन, कोनो संपत्ति पर',
    'Enter both dates, what you paid and what you got.':
        'दुनू तारीख, अहाँ कतेक देलहुँ आ कतेक भेटल, भरू।',
    'The sale date is before the purchase date. Check both dates.':
        'बेचबाक तारीख कीनबाक तारीखसँ पहिने अछि। दुनू तारीख जाँचि लिअ।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिंक्ड डिबेंचरक लाभ सदिखन अल्पकालीन होइत अछि (धारा 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'अल्पकालीन लाभ अहाँक आयमे जुड़ैत अछि आ ओहि पर अहाँक स्लैब दरसँ कर लगैत अछि।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'जीरो-कूपन बॉन्ड पर सूद नहि भेटैत अछि: परिपक्वता पर भेटल पूरा अंतर पूँजीगत लाभ अछि। मात्र केंद्र सरकार द्वारा अधिसूचित बॉन्डे गनल जाइत अछि (धारा 2(112))।',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ई पन्ना धारा 76 केँ असूचीबद्ध जीरो-कूपन बॉन्ड पर सेहो लागू मानैत अछि। कर सलाहकारसँ पूछि लिअ।',
    'No gain and no loss':
        'ने लाभ, ने घाटा',
    'Long-term loss':
        'दीर्घकालीन घाटा',
    'Short-term loss':
        'अल्पकालीन घाटा',
    'Gain':
        'लाभ',
    'Loss':
        'घाटा',
    'Tax on the gain, new regime':
        'लाभ पर कर, नव व्यवस्था',
    'Tax on the gain, old regime':
        'लाभ पर कर, पुरान व्यवस्था',
    'Tax on the interest, new regime':
        'सूद पर कर, नव व्यवस्था',
    'Tax on the interest, old regime':
        'सूद पर कर, पुरान व्यवस्था',
    'TDS on the interest':
        'सूद पर TDS',
    'On the gain':
        'लाभ पर',
    'On the interest':
        'सूद पर',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ई कैलकुलेटर $1 सँ भेल बिक्रीक लेल अछि, जखन वर्तमान नियम शुरू भेल।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ई कैलकुलेटर कर वर्ष $1 क अंत धरिक बिक्रीक लेल अछि।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 सँ बेचल वा भुनाओल असूचीबद्ध बॉन्ड वा डिबेंचर सदिखन अल्पकालीन होइत अछि (धारा 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 माससँ बेसी राखल, तेँ दीर्घकालीन (धारा 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 मास वा ओहिसँ कम राखल, तेँ अल्पकालीन (धारा 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बॉन्ड वा डिबेंचरक दीर्घकालीन लाभ पर इंडेक्सेशन नहि भेटैत अछि; ओहि पर $1 कर लगैत अछि (धारा 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     "अल्पकालीन घाटा कोनो पूँजीगत लाभसँ घटाओल जा सकैत अछि, दीर्घकालीन घाटा मात्र दीर्घकालीन लाभसँ। जे बाँचय से $1 कर वर्ष धरि आगाँ ल' जाओल जा सकैत अछि (धारा 108 आ 111)।"),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'एक देनिहारसँ सालमे सूद $2 सँ बेसी हो तँ $1 TDS कटैत अछि (धारा 393(1)), PAN बिना $3। ई अहाँक करेक भाग अछि, अतिरिक्त नहि: रिटर्नमे क्लेम करू।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'दीर्घकालीन लाभ: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'दीर्घकालीन घाटा: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'अल्पकालीन लाभ: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'अल्पकालीन घाटा: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 सँ पहिलुक कर वर्ष लेल यैह नियम आयकर अधिनियम, $2 मे छल।'),
]
