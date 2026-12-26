"""Bodo page brx/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='बोनास आरो डिभिडेन्ड स्ट्रिपिं नायसंनाय',
    title='बोनास आरो डिभिडेन्ड स्ट्रिपिं: नोंथांनि लोकसानखौ सानाय नङा नामा? (दफा 175), बड़ो रावआव' + " | " + C.SITE_NAME,
    desc='रेकर्ड तारिखनि सिगां शेयार एबा युनिट बायनानै लोकसानाव फान्नो? दफा 175 आ लोकसानखौ नागारो नामा आरो बोनास युनिटआ माखासे खरसा मोनो नाय।',
    blurb='रेकर्ड तारिखनि सिगां बायदों, लोकसानाव फान्दों? लोकसानखौ सानगोन नामा आरो बोनास युनिटनि खरसा नाय।',
    h1='बोनास आरो डिभिडेन्ड स्ट्रिपिं नायसंनाय',
    lede='बोसोर जोबनायनि सिगां लोकसान बुक खालामदों नामा? रेकर्ड तारिखनि जानोसे सिगां बायनाय आरो बेनि उनाव गोख्रोंनै फान्नाय शेयार एबा युनिटनि लोकसानखौ नागारनो हायो। तारिख आरो रां हो आरो नाय, दफा 175 आ फोथार नामा, लोकसाननि माखासे बाहागो नागारो, माखासे सानो, आरो बोनास शेयार एबा युनिटआ माखासे खरसा मोनो।',
    small='आयकर आइन, 2025 नि दफा 175(8) निफ्राय (10) बादि, खाजना बोसोर 2026-27 एबा बेनि उनावनि फान्नायनि थाखाय। डिभिडेन्ड एबा आयआ नोंथांनि थाखाय खाजना रेहाइ जादोंमोन नामा, बेयो नोंथांनि फिननाय; बे बिलाइआ बेखौ नायसंआ।' + " " + SHORT,
    secs=[
        ('हिसाबखौ माबोरै खालामो', [
            'बायनायनि सम: रेकर्ड तारिखनि {P} दान सिगां निफ्राय रेकर्ड तारिख सिम। फान्नायनि सम: रेकर्ड तारिख निफ्राय, डिभिडेन्ड एबा आयाव शेयार आरो गुबुन सिकिउरिटिनि थाखाय {S} दान, युनिटनि थाखाय {U} दान, आरो बोनासाव {B} दान सिम। जायखिजाया समनि बाहेराव नियमआ फोथारा आरो नोंथांनि लोकसानखौ सानो।'.format(**_F),
            'डिभिडेन्ड एबा आय: आयकर आइन, 2025 नि दफा 175(8) आ लोकसानखौ बेबेलाल नागारो जेब्ला बे डिभिडेन्ड एबा आयआ नोंथांनि थाखाय खाजना रेहाइ जादोंमोन, आरो बे रां सिमसो। बाकि लोकसानखौ सानो।',
            'बोनास: फान्नाय सानाव नोंथांनि खाथियाव खायसे बोनास शेयार एबा युनिट थाब्ला दफा 175(9) आ गासै लोकसानखौ नागारो। दफा 175(10) आ बे लोकसानखौ बै बोनास शेयार एबा युनिटनि खरसा बानायो, बेनिखाय बेसोरखौ फान्नायाव बेयो फिनगासिनो।',
        ]),
        ('बेखौ नायनो', [
            'रेकर्ड तारिखाव एबा जायखिजाया समनि जोबथा सानाव बायनाय एबा फान्नायखौ बेयाव समनि गेजेराव सानाय जादों; सानफोरखौ माबोरै सानगोन आइनआ बुङा, बेनिखाय मोनसे साननि गोजान दोबोंखौ फोजोबो। खरसाखौ गासै बोनास शेयार एबा युनिटआव समानै राननाय जादों।',
            'डिभिडेन्ड आरो मिउचुयेल फान्डनि आयाव जायगाथि नोंथांनि आखायाव खाजना गोनां; बेब्ला दफा 175(8) आ फोथारा। 1 एप्रिल 2026 नि सिगांनि फान्नायनि थाखाय आयकर आइन, 1961 नि दफा 94(7) आरो (8) आव बेबादि नियम दङमोन।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'नोंथाङा मा बायदों आरो फान्दों',
    'What came on the record date?':
        'रेकर्ड तारिखाव मा फैदों?',
    'A dividend or income':
        'डिभिडेन्ड एबा आय',
    'Bonus shares or units':
        'बोनास शेयार एबा युनिट',
    'What did you buy?':
        'नोंथाङा मा बायदोंमोन?',
    'Shares or other securities':
        'शेयार एबा गुबुन सिकिउरिटि',
    'Units':
        'युनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'युनिट: मिउचुयेल फान्ड, REIT एबा InvIT, एबा AIF नि',
    'Date you bought':
        'बायनायनि तारिख',
    'Record date':
        'रेकर्ड तारिख',
    'The date the company or fund fixed for the dividend, income or bonus':
        'कोम्पानि एबा फान्डआ डिभिडेन्ड, आय एबा बोनासनि थाखाय थि खालामनाय तारिख',
    'Date you sold':
        'फान्नायनि तारिख',
    'Leave it blank to see what happens if you sell today.':
        'लांदां नागारब्ला दिनै फान्नो मा जागोन दिन्थिगोन।',
    'The amounts':
        'रां',
    'Loss on the sale':
        'फान्नायाव लोकसान',
    'What you paid for the shares or units you sold, minus what you got for them':
        'फान्नाय शेयार एबा युनिटनि थाखाय नोंथाङा होनाय रां निफ्राय फान्नायाव मोननाय रां खमनानै',
    'Dividend or income received on them':
        'बेसोरनि सायाव मोननाय डिभिडेन्ड एबा आय',
    'Dividend: what was paid on the shares or units you sold':
        'डिभिडेन्ड: फान्नाय शेयार एबा युनिटनि सायाव होनाय',
    'Was that dividend or income exempt from tax for you?':
        'बे डिभिडेन्ड एबा आयआ नोंथांनि थाखाय खाजना रेहाइ जादोंमोन नामा?',
    'No, it is taxed':
        'नङा, बेयाव खाजना गोनां',
    'Yes, it is exempt':
        'नंगौ, खाजना रेहाइ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिभिडेन्ड आरो मिउचुयेल फान्डनि आयआ जायगाथि नोंथांनि आयाव दाजाबो आरो बेयाव खाजना गोनां',
    'Bonus shares or units you still hold on the sale day':
        'फान्नाय सानाव नोंथांनि खाथियाव थानाय बोनास शेयार एबा युनिट',
    'Bonus: how many of the free ones you kept':
        'बोनास: बेखाबनि मोननायफोरनि माखासे नोंथाङा दोनदों',
    'Enter the date you bought, the record date and the date you sold.':
        'बायनायनि तारिख, रेकर्ड तारिख आरो फान्नायनि तारिख हो।',
    'Is the loss ignored?':
        'लोकसानखौ नागारो नामा?',
    'Plan your tax-loss harvesting':
        'टेक्स-लस हार्भेस्टिंनि आनजाद खालाम',
    'Tax on your dividends':
        'नोंथांनि डिभिडेन्डनि सायाव खाजना',
    'The rules did not load. Reload the page.':
        'नियमफोरा लोड जायाखै। बिलाइखौ फिन खेव।',
    'The sale date is before the date you bought.':
        'फान्नायनि तारिखआ बायनायनि तारिखनि सिगांनि।',
    'The amount can’t be below zero.':
        'रांआ लाफानि खमसि जानो हाया।',
    'Enter your loss on the sale.':
        'फान्नायाव नोंथांनि लोकसानखौ हो।',
    'No sale date entered, so today’s date is used.':
        'फान्नायनि तारिख होआखै, बेनिखाय दिनैनि तारिख लानाय जादों।',
    'You bought after the record date, so this record date does not touch the sale.':
        'नोंथाङा रेकर्ड तारिखनि उनाव बायदों, बेनिखाय बे रेकर्ड तारिखआ बे फान्नायखौ फोथारा।',
    'You sold before the record date.':
        'नोंथाङा रेकर्ड तारिखनि सिगांनो फान्दों।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिभिडेन्ड एबा आयाव नोंथांनि आखायाव खाजना गोनां, बेनिखाय दफा 175(8) आ फोथारा।',
    'No dividend or income was received on these, so nothing is ignored.':
        'बेसोरनि सायाव जायखिजाया डिभिडेन्ड एबा आय मोनाखै, बेनिखाय जेबो नागारा।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'नोंथांनि खाथियाव दा जायखिजाया बोनास शेयार एबा युनिट गैया, बेनिखाय दफा 175(9) आ फोथारा।',
    'Exempt dividend or income':
        'खाजना रेहाइ डिभिडेन्ड एबा आय',
    'Dividend or income (taxed)':
        'डिभिडेन्ड एबा आय (खाजना गोनां)',
    'Loss ignored':
        'नागारनाय लोकसान',
    'Loss you can still set off':
        'नोंथाङा दासिमबो सेट अफ (set off) खालामनो हानाय लोकसान',
    'Cost of the bonus shares or units you hold':
        'नोंथांनि खाथियाव थानाय बोनास शेयार एबा युनिटनि खरसा',
    'Cost per bonus share or unit':
        'मोनफ्रोम बोनास शेयार एबा युनिटनि खरसा',
    'Buying window':
        'बायनायनि सम',
    'Selling window':
        'फान्नायनि सम',
    'Safe to sell from':
        'बे तारिख निफ्राय फान्नायआ रैखाथि',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'दफा 175(9) आ फोथारो: गासै लोकसानखौ नागारो आरो बेयो नोंथांनि बोनास शेयार एबा युनिटनि खरसा जायो।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'दफा 175(8) आ फोथारो: खाजना रेहाइ डिभिडेन्ड एबा आयनि रां सिम लोकसानखौ नागारो।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'लोकसाननि खाजना रेहाइ डिभिडेन्ड एबा आय सिमनि बाहागोखौल नागारो; बाकिखौ पुंजि लोकसान महरै सानो।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'नोंथाङा बोनास शेयार एबा युनिट फान्ब्ला बे खरसाखौ फान्नाय बेसेन निफ्राय खमगोन, बेनिखाय नागारनाय लोकसानआ बेब्ला फिनगासिनो।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'खरसाखौ बोनास शेयार एबा युनिटआव माबोरै राननो आइनआ बुङा; बेयाव समानै राननाय जादों।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'रेकर्ड तारिखाव, एबा जायखिजाया समनि जोबथा सानाव बायनाय एबा फान्नायखौ बेयाव समनि गेजेराव सानाय जादों; सानफोरखौ माबोरै सानगोन आइनआ बुङा।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 आव बायनाय, बायनायनि समनि सिगां, जाय $2 आव जागायो।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 आव फान्नाय, फान्नायनि समनि उनाव, जाय $2 आव जोबो।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'नोंथांनि लोकसानखौ सानो: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'नागारनाय लोकसान: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'खाजना बोसोर $1 आव बे लोकसानखौ बुक खालामनाया हाबाया: बेखौ नागारो। $2 निफ्राय फान्नायआ नियमनि बाहेराव, खाजना बोसोर $3 आव।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 निफ्राय फान्नायआ नियमनि बाहेराव आरो बेबो खाजना बोसोर $2 आवनो गोग्लैयो।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 नि सिगांनि फान्नायनि थाखाय आयकर आइन, $2 नि दफा 94(7) आरो (8) आव बेबादि नियम दङमोन।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 निफ्राय $2 सिम'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'बायनायनि सम: $1 निफ्राय $2 सिम'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'फान्नायनि सम: $1 निफ्राय $2 सिम'),
    (r"^Safe to sell from: " + D + r"$",
     'बे तारिख निफ्राय फान्नायआ रैखाथि: $1'),
]
