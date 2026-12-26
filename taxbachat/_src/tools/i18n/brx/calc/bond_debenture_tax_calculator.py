"""Bodo page brx/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='बन्ड आरो डिबेन्चार खाजना केलकुलेटर',
    title="बन्ड आरो डिबेन्चार खाजना केलकुलेटर: लिस्टेड, लिस्टेड नङै, मार्केट-लिंक्ड, बर'आव" + " | " + C.SITE_NAME,
    desc='बन्ड, डिबेन्चार, मार्केट-लिंक्ड डिबेन्चार एबा जिरो-कुपन बन्ड फालिदों एबा रिडिम खालामदों? मुनाफाआ गुसु समनि नामा गोलाव समनि, बेयाव आरो सुदआव खाजना नाय।',
    blurb='लिस्टेड, लिस्टेड नङै, मार्केट-लिंक्ड एबा जिरो-कुपन: गुसु समनि नामा गोलाव समनि, मुनाफा आरो सुदआव खाजना, आरो TDS।',
    h1='बन्ड आरो डिबेन्चार खाजना केलकुलेटर',
    lede='नोंथांहा मा दङमोन बाछि, बेसेबां होदों, बेसेबां मोनदों, तारिख आरो बोसोरनि सुद हाबहो। मुनाफाआ गुसु समनि नामा गोलाव समनि, गासै बेबस्थायाव बेयाव आरो सुदआव खाजना, आरो सुदआव TDS नाय।',
    small='बिनियग महरै बन्ड दोनग्रा थाग्रा सुबुंनि थाखाय, {CD} जुलाइ {CY} निफ्राय खाजना बोसोर {TY} नि जोबथा सिम फाननायाव। खाजना जादों मुनाफा लोगो आरो गैयै, बेनि उनाव सुद दाजाबनानै, बोसोराव नोंथांनि खाजनानि फारागथि, रिबेट, सारचार्ज आरो सेस लोगो।'.format(**_F) + " " + SHORT,
    secs=[
        ('हिसाब माबोरै जायो', [
            'मुनाफा = जाय मोनदों, बेनिफ्राय होनाय बेसेन आरो फाननाय खरसा होखारनानै, इनडेक्सेसन गैयै (दफा 72)। लिस्टेड बन्ड एबा डिबेन्चार, एबा जिरो-कुपन बन्ड, {M} दाननिख्रुइ बांसिन दोनब्ला गोलाव समनि (दफा 2(101)) आरो बेयाव {R} खाजना (दफा 197)।'.format(**_F),
            'मार्केट-लिंक्ड डिबेन्चार, आरो {CD} जुलाइ {CY} निफ्राय फालिनाय, रिडिम जानाय एबा समा जोबनाय लिस्टेड नङै बन्ड एबा डिबेन्चार, सबसमाव गुसु समनि (दफा 76)। गुसु समनि मुनाफाआ नोंथांनि आयआव दाजाबो आरो स्लेबनि दरजों खाजना होनो जायो।'.format(**_F),
            'सुदआव जाय बोसोराव मोनो बेनो बोसोरावनो स्लेबनि दरजों खाजना होनो जायो। बोसोराव {X} निख्रुइ बांसिनब्ला होग्राया {T} TDS दानो (दफा 393(1)), PAN गैयाब्ला {N}; बेयो नोंथांनि खाजनायावनो सानायो।'.format(**_F),
        ]),
        ('बेखौ नाय', [
            'बेयाव जिरो-कुपन बन्ड जादों मोदोमथिं सरकारा फोरमायनाय बन्ड (दफा 2(112))। बे बिलाइया दफा 76 खौ लिस्टेड नङै जिरो-कुपन बन्डआवबो खामानि मावो होन्नानै फरायो; खाजना रोंगौसोलाखौ सोंनाय।',
            'खाजना गैयि बन्डनि सुदआ रेहाइआव दं: सुदखौ लांदां दोन। मोननै कुपन तारिखनि गेजेराव फालिनाय लिस्टेड बन्डनि बेसेनखौ कन्ट्राक्ट नोट बादियै हाबहो; बेसेननि गेजेरनि सुदनि खाजनानि हिसाबआ बेयाव गैया।',
            "लोकसानखौ केपिटेल मुनाफानिफ्राय होखारनो हायो (गोलाव समनि लोकसानखौ गोलाव समनि मुनाफानिफ्रायल') आरो {Y} खाजना बोसोर सिम सिगाङाव लाबोनो हायो। खाजना बोसोर {TY} नि सिगांनि फाननायनि थाखाय बेनो नियमफोरा आयकर आइन, 1961 आव दङमोन।".format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'बन्ड एबा डिबेन्चार',
    'What you held':
        'नोंथांहा मा दङमोन',
    'Listed bond or debenture':
        'लिस्टेड बन्ड एबा डिबेन्चार',
    'Unlisted bond or debenture':
        'लिस्टेड नङै बन्ड एबा डिबेन्चार',
    'Market-linked debenture':
        'मार्केट-लिंक्ड डिबेन्चार',
    'Zero-coupon bond, listed':
        'जिरो-कुपन बन्ड, लिस्टेड',
    'Zero-coupon bond, not listed':
        'जिरो-कुपन बन्ड, लिस्टेड नङै',
    'Date you bought it':
        'बायनाय तारिख',
    'The day it was allotted to you, or the day you bought it':
        'जाय सानाव नोंथांनो होबाय, एबा जाय सानाव नोंथाङा बायदों',
    'What you paid':
        'नोंथाङा बेसेबां होदों',
    'The price, plus brokerage when you bought':
        'बेसेन, आरो बायनाय समनि ब्रोकारेज',
    'Date you sold it, or it was redeemed or matured':
        'फाननाय, रिडिम जानाय एबा समा जोबनाय तारिख',
    'What you got':
        'नोंथाङा बेसेबां मोनदों',
    'The sale price or the redemption amount, without the interest':
        'फाननाय बेसेन एबा रिडिमनि रां, सुद गैयै',
    'Costs of selling':
        'फाननाय खरसा',
    'Brokerage and charges':
        'ब्रोकारेज आरो फि',
    'Interest you got in that tax year':
        'बे खाजना बोसोराव मोननाय सुद',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'बोसोराव बे बन्ड एबा डिबेन्चारआव मोननाय कुपन; मोनाखैब्ला लांदां दोन',
    'Tax on your bond':
        'नोंथांनि बन्डआव खाजना',
    'Pick what you held and enter the dates and the amounts.':
        'नोंथांहा मा दङमोन बाछि आरो तारिख आरो रां हाबहो।',
    'TDS rates on interest and more':
        'सुद आरो गुबुन होनायफोराव TDS नि दर',
    'Short or long-term, any asset':
        'गुसु समनि नामा गोलाव समनि, जायखिजाया सम्पत्तियाव',
    'Enter both dates, what you paid and what you got.':
        'मोननैबो तारिख, नोंथाङा बेसेबां होदों आरो बेसेबां मोनदों, हाबहो।',
    'The sale date is before the purchase date. Check both dates.':
        'फाननाय तारिखआ बायनाय तारिखनि सिगाङाव दं। मोननैबो तारिखखौ नायफिन।',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'मार्केट-लिंक्ड डिबेन्चारनि मुनाफाआ सबसमाव गुसु समनि (दफा 76)।',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'गुसु समनि मुनाफाआ नोंथांनि आयआव दाजाबो आरो नोंथांनि स्लेबनि दरजों खाजना होनो जायो।',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        "जिरो-कुपन बन्डआव सुद गैया: समा जोबनायाव मोननाय गासै फारागथिया केपिटेल मुनाफा। मोदोमथिं सरकारा फोरमायनाय बन्डल' सानायो (दफा 2(112))।",
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'बे बिलाइया दफा 76 खौ लिस्टेड नङै जिरो-कुपन बन्डआवबो खामानि मावो होन्नानै फरायो। खाजना रोंगौसोलाखौ सोंनाय।',
    'No gain and no loss':
        'मुनाफाबो गैया, लोकसानबो गैया',
    'Long-term loss':
        'गोलाव समनि लोकसान',
    'Short-term loss':
        'गुसु समनि लोकसान',
    'Gain':
        'मुनाफा',
    'Loss':
        'लोकसान',
    'Tax on the gain, new regime':
        'मुनाफायाव खाजना, गोदान आसोन',
    'Tax on the gain, old regime':
        'मुनाफायाव खाजना, गोजाम बेबस्था',
    'Tax on the interest, new regime':
        'सुदआव खाजना, गोदान आसोन',
    'Tax on the interest, old regime':
        'सुदआव खाजना, गोजाम बेबस्था',
    'TDS on the interest':
        'सुदआव TDS',
    'On the gain':
        'मुनाफायाव',
    'On the interest':
        'सुदआव',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'बे केलकुलेटरा $1 निफ्राय जानाय फाननायनि थाखाय, जेब्ला दानिनि नियमफोरा जागायजेनदोंमोन।'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'बे केलकुलेटरा खाजना बोसोर $1 नि जोबथा सिम फाननायनि थाखाय।'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 निफ्राय फालिनाय एबा रिडिम खालामनाय लिस्टेड नङै बन्ड एबा डिबेन्चारा सबसमाव गुसु समनि (दफा 76)।'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 दाननिख्रुइ बांसिन दोनदों, बेनिखाय गोलाव समनि (दफा 2(101))।'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 दान एबा खम दोनदों, बेनिखाय गुसु समनि (दफा 2(101))।'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'बन्ड एबा डिबेन्चारनि गोलाव समनि मुनाफायाव इनडेक्सेसन गैया; बेयाव $1 खाजना (दफा 197)।'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     "गुसु समनि लोकसानखौ जायखिजाया केपिटेल मुनाफानिफ्राय होखारनो हायो, गोलाव समनि लोकसानखौ गोलाव समनि मुनाफानिफ्रायल'। अरगोनाया $1 खाजना बोसोर सिम सिगाङाव लाबोनो हायो (दफा 108 आरो 111)।"),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'सा मोनसे होग्रानिफ्राय बोसोराव सुदआ $2 निख्रुइ बांसिनब्ला $1 TDS दानो (दफा 393(1)), PAN गैयैब्ला $3। बेयो नोंथांनि खाजनानिनो बाहागो, गुबुन नङा: रिटार्नआव दाबि खालाम।'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'गोलाव समनि मुनाफा: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'गोलाव समनि लोकसान: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'गुसु समनि मुनाफा: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'गुसु समनि लोकसान: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 नि सिगांनि खाजना बोसोरनि थाखाय बे नियमफोरा आय खाजना आइन, $2 आव दंमोन।'),
]
