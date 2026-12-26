"""Bodo page brx/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT आरो InvIT पेआउटआव खाजना',
    title='REIT आरो InvIT पेआउट खाजना हिसाबगिरि: खाजना गोनां, रेहाइ मोननाय बाहागो आरो गोदान खरसा, बड़ो रावआव' + " | " + C.SITE_NAME,
    desc='REIT एबा InvIT नि पेआउटखौ सुद, डिभिडेन्ड, भारा आरो फिन होनायआव राननो: मावनो खाजना, मा रेहाइ मोनो, TDS आरो युनिट फ्रोमबोनि गोदान खरसा नाय।',
    blurb='REIT एबा InvIT नि पेआउटखौ राननो: खाजना गोनां बाहागो, रेहाइ मोननाय बाहागो, TDS आरो युनिट फ्रोमबोनि गोदान खरसा।',
    h1='REIT आरो InvIT पेआउट: मावनो खाजना आरो मावनो गैया',
    lede='REIT एबा InvIT आ नोंथाङाव बाहागो बाहागो रां होयो: सुद, डिभिडेन्ड, भारा आरो धार फिन होनाय। बाहागो फ्रोमबोआ ट्रास्टआव जाय गुणा दंमोन बेखौनो लायो, बेनिखाय खायसेआव खाजना गोनां आरो खायसेआव नङा। ट्रास्टनि स्टेटमेन्टनिफ्राय बाहागोफोरखौ लिर आरो खाजना गोनां आरो रेहाइ मोननाय रां, TDS, गुबुन खाजना आरो युनिट फ्रोमबोनि गोदान खरसा नाय।',
    small='बाहागो फ्रोमबोआ ट्रास्टआव जाय गुणा दंमोन बेखौनो लायो (आय खाजना आइन, 2025 नि दफा 223(1))। खाजना गोनां बाहागोफोरा गुबुन फुंखानिफ्राय आय, नोंथांनि स्लेबनि दरजों; गुबुन खाजना जादों बेफोरजों आरो गैयाब्ला बोसोरनि खाजनानि फारागो, सेसजों लोगो। थाग्रानि थाखाय, 2026-27 नि दरजों।' + " " + SHORT,
    secs=[
        ('हिसाबआ माबोरै जायो', [
            'पेआउटनि बाहागो फ्रोमबोआ ट्रास्टआव जाय गुणा दंमोन बेखौनो लायो (आय खाजना आइन, 2025 नि दफा 223(1))। ट्रास्टआ गावनि प्रजेक्ट कम्पानिफोरनिफ्राय मोननाय सुद, REIT आ सरासरि गावनि सम्पत्तिनिफ्राय मोननाय भारा, आरो दफा 200 नि खम दर सायखनाय कम्पानिनि डिभिडेन्ड नोंथांनि स्लेबनि दरजों खाजना गोनां। अदबाया रेहाइ मोनो (Schedule V, Sl. 5)।',
            'धार एबा पुंजि फिन होनायआ गिबियाव आय नङा: बेयो युनिट फ्रोमबोयाव नोंथांनि खरसानिफ्राय खमायो (दफा 72(4))। युनिट ओनसोलनायनिफ्राय फिन होनायआ बेनि इस्यु दामखौ बारलांब्ला, सायनि बाहागोआ खाजना गोनां: दफा 92(2)(k) नि थि खालामनाय रां A − B − C।',
            'ट्रास्टआ थाग्रानि सुद, भारा आरो खाजना गोनां डिभिडेन्डआव {T}% TDS दायो (दफा 393(1), Table Sl. 4(ii))। गुबुन खाजना जादों खाजना गोनां बाहागोफोरजों आरो गैयाब्ला बोसोरनि नोंथांनि खाजनानि फारागो।'.format(**_F),
        ]),
        ('बेखौ नाय', [
            "ट्रास्टनि स्टेटमेन्ट (Form 77) एबा नोंथांनि AIS नि राननायखौ बाहायनो; बे बिलाइआ बेनि सायाव नियमल' बाहायो। ओनसोलनायनिफ्राय युनिट फ्रोमबोयाव फिन होनाय मिथियाब्ला ट्रास्टखौ सोंनो।",
            'खाजना गोनां जायै फिन होनायआ नोंथांनि खरसानिख्रुइ बांसिन जाब्ला बे बिलाइआ लाथि दिन्थियो; अदबानि मा जायो बेखौ बेयाव थि खालामा। बे बिलाइआ थाग्राफोरनि थाखाय; थाग्रा नङैफोरनि थाखाय गुबुन दर।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'बे बोसोरनि पेआउट, नोंथांनि गासै युनिटनि सायाव',
    'Interest':
        'सुद',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रास्टनि स्टेटमेन्ट (Form 77) एबा नोंथांनि AIS निफ्राय',
    'Dividend':
        'डिभिडेन्ड (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'डिभिडेन्ड होग्रा कम्पानिआ दफा 200 नि खम खाजना दरखौ सायखखांदोंना?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'डिभिडेन्डआ खाजना गोनां नामा रेहाइ मोननाय, बेखौ ट्रास्टनि स्टेटमेन्टआव लिरनाय थायो',
    'Rent':
        'भारा',
    'REIT only: rent from property the trust owns directly':
        "REIT ल': ट्रास्टनि सरासरि गावनि सम्पत्तिनि भारा",
    'Other income, exempt':
        'गुबुन आय, रेहाइ मोननाय',
    'Income the trust has already paid tax on':
        'जाय आयनि सायाव ट्रास्टआ सिगाङावनो खाजना होखांदों',
    'Repayment of debt or capital':
        'धार एबा पुंजि फिन होनाय',
    'Also called return of capital or capital reduction':
        'बेखौ पुंजि फिन होनाय (return of capital) एबा पुंजि खमायनाय बुङानैबो बुङो',
    'Your units':
        'नोंथांनि युनिट',
    'Number of units':
        'युनिटनि अनजिमा',
    'Issue price per unit':
        'युनिट फ्रोमबोनि इस्यु दाम',
    'The price at which the trust first issued the unit (in the offer document)':
        'जाय दामाव ट्रास्टआ युनिटखौ गिबि खेप ओनसोलदों (अफार दस्तावेजआव)',
    'Repaid per unit in earlier years':
        'सिगांनि बोसोरफोराव युनिट फ्रोमबोयाव फिन होनाय',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'युनिट ओनसोलनायनिफ्राय दा सिम युनिट फ्रोमबोयाव धार एबा पुंजि फिन होनाय, नोंथाङाव एबा सिगांनि दिनथुमगिरिफोराव',
    'Taxed per unit in earlier years':
        'सिगांनि बोसोरफोराव युनिट फ्रोमबोयाव खाजना गोनां जानाय रां',
    'Specified sum on each unit already taxed in an earlier year':
        'युनिट फ्रोमबोनि थि खालामनाय रां (specified sum) जायनि सायाव सिगांनि बोसोराव खाजना गोनां जादों',
    'Your cost per unit now':
        'दा युनिट फ्रोमबोयाव नोंथांनि खरसा',
    'What you paid, less repayments already taken off it':
        'नोंथाङा जाय होखांदों, सिगाङाव खमानाय फिन होनायखौ खमायना',
    'Your other income':
        'नोंथांनि गुबुन आय',
    'Other income for the year, after deductions':
        'बोसोरनि गुबुन आय, डिडाकसननि उनाव',
    'Salary after the standard deduction, interest and the rest':
        'स्टेन्डार्ड डिडाकसननि उनावनि दरमाहा, सुद आरो गुबुनफोर',
    'Your payout, part by part':
        'नोंथांनि पेआउट, बाहागो बाहागो',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रास्टनि स्टेटमेन्टनिफ्राय नोंथांनि पेआउटनि बाहागोफोरखौ लिर।',
    'Tax on dividends from companies':
        'कम्पानिनि डिभिडेन्डआव खाजना',
    'Short-term or long-term gain when you sell':
        'फानब्ला मुनाफाआ गुसुङ समनि नामा गोलाव समनि',
    'The rules did not load. Reload the page.':
        'नियमफोरा लोड जायाखै। बिलाइखौ फिन खेव।',
    'The amount can’t be below zero.':
        'रांआ लाथिनिख्रुइ खम जानो हाया।',
    'Enter the number of units you hold.':
        'नोंथांहाव बेसे युनिट दं लिर।',
    'Enter the issue price per unit.':
        'युनिट फ्रोमबोनि इस्यु दाम लिर।',
    'Dividend, taxable':
        'डिभिडेन्ड, खाजना गोनां',
    'Dividend, exempt':
        'डिभिडेन्ड, रेहाइ मोननाय',
    'Repayment taxed as specified sum':
        'थि खालामनाय रां (specified sum) बादि खाजना गोनां फिन होनाय',
    'Repayment that cuts your cost':
        'नोंथांनि खरसा खमायग्रा फिन होनाय',
    'Taxable in your hands':
        'नोंथांनि आखायाव खाजना गोनां',
    'Exempt':
        'रेहाइ मोननाय',
    'TDS by the trust':
        'ट्रास्टआ दानाय TDS',
    'Extra tax, new regime':
        'गुबुन खाजना, गोदान बेबस्था',
    'Extra tax, old regime':
        'गुबुन खाजना, गोजाम बेबस्था',
    'Repaid per unit, earlier years and this year (A)':
        'युनिट फ्रोमबोयाव फिन होनाय, सिगांनि बोसोर आरो बे बोसोर (A)',
    'Issue price per unit (B)':
        'युनिट फ्रोमबोनि इस्यु दाम (B)',
    'Taxed per unit in earlier years (C)':
        'सिगांनि बोसोरफोराव युनिट फ्रोमबोयाव खाजना गोनां जानाय रां (C)',
    'Specified sum per unit (A − B − C)':
        'युनिट फ्रोमबोनि थि खालामनाय रां (A − B − C)',
    'Cost per unit, before':
        'युनिट फ्रोमबोनि खरसा, सिगाङाव',
    'Cost per unit, after':
        'युनिट फ्रोमबोनि खरसा, उनाव',
    'Tax for the year':
        'बोसोरनि खाजना',
    'Without the payout':
        'पेआउट गैयाब्ला',
    'With the payout':
        'पेआउट लोगो',
    'Extra tax':
        'गुबुन खाजना',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'खाजना गोनां जायै फिन होनायआ नोंथांनि खरसानिख्रुइ बांसिन, बेनिखाय गोदान खरसाखौ लाथि दिन्थिनाय जादों। अदबा रांनि मा जायो, बेखौ बे साइटआव थि खालामा।',
    'Enter your cost per unit to see the new cost.':
        'गोदान खरसा नायनो युनिट फ्रोमबोयाव नोंथांनि खरसा लिर।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'कम्पानिआ दफा 200 सायखाखै, बेनिखाय डिभिडेन्डआ रेहाइ मोनो। बेनि सायाव TDS दाया।',
    'The dividend is taxed because the company chose section 200.':
        'कम्पानिआ दफा 200 सायखखांदों, बेनिखाय डिभिडेन्डआव खाजना गोनां।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'युनिट फ्रोमबोयाव फिन होनायआ दासिमबो बेनि इस्यु दामनि गेजेराव, बेनिखाय बे बोसोरनि फिन होनायआव खाजना गैया। बेयो नोंथांनि खरसानिफ्राय खमायो।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'युनिट फ्रोमबोयाव फिन होनायआ बेनि इस्यु दामखौ बारलांबाय। बेनि सायनि बाहागोआ गुबुन फुंखानिफ्राय आय बादि खाजना गोनां (दफा 92(2)(k)); आइननि TDS फारिलाइआव बेनि थाखाय सारि गैया।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'नोंथांनि आखायाव खाजना गोनां: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'रेहाइ मोननाय: $1। नोंथांनि खरसा खमायो: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'रेहाइ मोननाय: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'सुद, भारा आरो खाजना गोनां डिभिडेन्डआव $1 TDS (दफा 393(1), Table Sl. 4(ii)), थाग्रानि थाखाय। बेखौ नोंथांनि रिटार्नआव दाबि खालाम।'),
]
