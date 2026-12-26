"""Bodo page brx/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='लक-इन सिफायनायाव खाजना',
    title='गोख्रोंनै फालिदों एबा थादखांदों? लक-इन सिफायनायाव खाजना (Schedule XV), बड़ो रावआव' + " | " + C.SITE_NAME,
    desc='न {H} बोसोरनि गेजेराव फालिदों, पलिसि थादखांदों, SCSS एबा डाकघरनि जमा गोख्रोंनै सिफायदों? आयाव फिन दाजाबनाय डिडाकसन, गुबुन खाजना आरो रैखाथि तारिख नाय।'.format(**_F),
    blurb='न, पलिसि एबा जमा गोख्रोंनै सिफायदों? माखाव फिन खाजनाआव फैयो, गुबुन खाजना आरो रैखाथि तारिख नाय।',
    h1='गोख्रोंनै फालिदों एबा थादखांदों? मा फिन खाजनाआव फैयो',
    lede='गोजाम बेबस्थानि खायसे खाजना थुलुंनाया सर्तजों फैयो: नखौ जोबोद गोख्रोंनै फालिब्ला, पलिसि थादखांब्ला एबा जमा सिफायब्ला, लानाय डिडाकसनआ आय जानानै फिनफैयो। नोंथाङा मा खालामदों सायख, तारिख आरो रां लिर, आरो माखाव फिन दाजाबो, फोरोबा बेबस्थायाव गुबुन खाजना, आरो बबे तारिखनिफ्राय बेयो रैखाथि जागोन नाय।',
    small='डिडाकसन एबा रेहाइआ बे खाजना बोसोरनि आय जानानै फिनफैयो जाय बोसोराव नोंथाङा फालिदों, थादखांदों एबा रां बोखावदों (Schedule XV, अनुच्छेद 4 आरो 5; दफा 82 आरो 86)। गुबुन खाजना जादों बे बोसोराव बे रांजों आरो गैयाबाला नोंथांनि खाजनानि फारागो, रिबेट, सारचार्ज आरो सेसजों लोगो।' + " " + SHORT,
    secs=[
        ('हिसाबआ माबोरै जायो', [
            'जाय फिनफैयो बेयो बे खाजना बोसोरनि आय जाय बोसोराव नोंथाङा फालिदों, थादखांदों एबा रां बोखावदों (आय खाजना आइन, 2025 नि Schedule XV, अनुच्छेद 4 आरो 5)। दखल मोननाय खाजना बोसोरनि जोबनायनिफ्राय {H} बोसोर आबुङाखैनि सिगाङाव नखौ फालिब्ला, बेनि सायाव लानाय दफा 123 (गोजाम 80C) नि फोरोबा डिडाकसनआ फिनफैयो।'.format(**_F),
            'जिउ बिमा पलिसि: जागायनायनिफ्राय {L} बोसोरनि गेजेराव थादखांब्ला (मोनसे प्रिमियाम) एबा {L} बोसोरनि प्रिमियाम होनायनि सिगाङाव। UTI एबा LIC Mutual Fund नि ULIP: {U} बोसोरनि होनायनि सिगाङाव। मंजुर eligible issue नि सेयार: {S} बोसोरनि गेजेराव फालिब्ला। SCSS एबा बोसोर बादि डाकघर जमा: {D} बोसोरनि सिगाङाव बोखावनाय रांआव खाजना, सिगाङाव खाजना गोनां जानाय सुदखौ खमायना। बिमा कम्पानिनि पेन्सन आंसिनि (गोजाम 80CCC): मोननाय गासैबोआव खाजना।'.format(**_F),
            'दफा 82 एबा 86 नि रेहाइजों बायनाय गोदान नखौ {G} बोसोरनि गेजेराव फालिब्ला: रेहाइआ पुंजि मुनाफा जानानै फिनफैयो। गुबुन खाजना जादों फोरोबा बेबस्थायाव बे रांजों आरो गैयाबाला नोंथांनि खाजनानि फारागो।'.format(**_F),
        ]),
        ('बेखौ नाय', [
            "बे डिडाकसनफोरा गोजाम बेबस्थायावल' मोनो (दफा 202(2))। नोंथाङा माब्लाबो डिडाकसन लायाखिब्ला जेबो फिनफैया। गोदान बेबस्थायाव बे रांआ बाद जायो होन्ना आइनआ बुङा, बेनिखाय मोननैबो बेबस्था दिन्थिनाय जादों।",
            'बिमा कम्पानिनि ULIP आ Schedule XV आव जिउ बिमा पलिसि, बेनिखाय लिरनाया {L} बोसोरनि नियमखौनो दिन्थियो; नोंथांनि बिमा कम्पानि एबा खाजना रोंगिरिखौ सोंनो।'.format(**_F),
            'नखौ फालिब्ला नखर धारनि सुदखौ फिन लाया। 2026-27 नि सिगांनि खाजना बोसोरनि थाखाय बे नियमफोरा आय खाजना आइन, 1961 आव दंमोन।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'नोंथाङा मा फालिदों, थादखांदों एबा बोखावदों',
    'What was it?':
        'बेयो मा जादोंमोन?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'नखर धारजों बायनाय न (गुदि रां एबा स्टाम्प डिउटिनि डिडाकसन लानाय)',
    'Life insurance policy, regular premiums':
        'जिउ बिमा पलिसि, सानफ्रोम प्रिमियाम',
    'Life insurance policy, single premium':
        'जिउ बिमा पलिसि, मोनसे प्रिमियाम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 आंसिन) एबा LIC Mutual Fund नि ULIP',
    'Shares or debentures of an approved eligible issue':
        'मंजुर eligible issue नि सेयार एबा डिबेन्चार',
    'Senior Citizens’ Savings Scheme deposit':
        'गेदेर हारिमुनि थुलुंनाय आंसिन (SCSS) नि जमा',
    'Five-year post office time deposit':
        'बोसोर बादि डाकघरनि सम जमा',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC एबा गुबुन बिमा कम्पानिनि पेन्सन आंसिन (गोजाम 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'न फालिनायनि खाजना थुलुंनो बायनाय गोदान न (दफा 82)',
    'New house bought to save tax on another sale (section 86)':
        'गुबुन फालिनायनि खाजना थुलुंनो बायनाय गोदान न (दफा 86)',
    'Start date':
        'जागायनायनि तारिख',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'न: जाय सानाव दखल मोनदों। पलिसि, आंसिन एबा जमा: जाय सानाव जागायदों। सेयार: जाय सानाव रेजिस्टारआव नोंथांनि मुंआ लिरदों। गोदान न: जाय सानाव बायदों एबा बानाय जोबदों।',
    'Date you sold, stopped or withdrew':
        'फालिनाय, थादखांनाय एबा बोखावनायनि तारिख',
    'Leave it blank to see what happens if you do it today.':
        'लांदां नागारब्ला दिनै खालामब्ला मा जागोन दिन्थिगोन।',
    'Years of premiums paid':
        'बोसोर बेसेबांनि प्रिमियाम होखांदों',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'सानफ्रोम प्रिमियामनि जिउ बिमा पलिसि एबा ULIP: नोंथाङा बोसोर बेसेबांनि प्रिमियाम होखांदों',
    'The money':
        'रां',
    'Deduction or exemption you claimed on it':
        'बेनि सायाव लानाय डिडाकसन एबा रेहाइ',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'न, पलिसि, ULIP एबा सेयार: बोसोरफोराव दफा 123 (गोजाम 80C) नि सिङाव लानाय गासै डिडाकसन। गोदान न: खाजना होयाखै पुंजि मुनाफा।',
    'Amount you received or withdrew':
        'मोननाय एबा बोखावनाय रां',
    'Deposit or pension plan: what you got, interest included':
        'जमा एबा पेन्सन आंसिन: जाय मोनदों, सुदजों लोगो',
    'Interest already taxed in earlier years':
        'सिगांनि बोसोरफोराव खाजना गोनां जानाय सुद',
    'Deposit: interest you showed in earlier returns':
        'जमा: सिगांनि रिटार्नआव दिन्थिनाय सुद',
    'Did you claim the deduction on what you put in?':
        'जमा खालामनाय रांआव डिडाकसन लादोंमोना?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'जमा एबा पेन्सन आंसिन: गोजाम बेबस्थायाव दफा 123 (गोजाम 80C एबा 80CCC) नि डिडाकसन',
    'Your other income that year':
        'बे बोसोराव नोंथांनि गुबुन आय',
    'What is taxed back':
        'मा फिन खाजनाआव फैयो',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'नोंथाङा मा फालिदों, थादखांदों एबा बोखावदों सायख, आरो बेनि जागायनायनि तारिख लिर।',
    'When each tax saver unlocks':
        'फोरोबा खाजना थुलुंनाया माब्ला खेवगोन',
    'SCSS interest and tax':
        'SCSS नि सुद आरो खाजना',
    'The rules did not load. Reload the page.':
        'नियमफोरा लोड जायाखै। बिलाइखौ फिन खेव।',
    'Enter the start date.':
        'जागायनायनि तारिख लिर।',
    'The date you sold, stopped or withdrew is before the start date.':
        'फालिनाय, थादखांनाय एबा बोखावनायनि तारिखआ जागायनायनि तारिखनि सिगाङाव।',
    'Enter the deduction or exemption you claimed on it.':
        'बेनि सायाव लानाय डिडाकसन एबा रेहाइ लिर।',
    'Enter the amount you received or withdrew.':
        'मोननाय एबा बोखावनाय रां लिर।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'फालिनाय एबा बोखावनायनि तारिख लिराखै, बेनिखाय दिनैनि तारिख लानाय जादों।',
    'Amount you received':
        'मोननाय रां',
    'Less interest already taxed':
        'खमाय: सिगाङाव खाजना गोनां जानाय सुद',
    'Deduction or exemption you claimed':
        'लानाय डिडाकसन एबा रेहाइ',
    'Safe date':
        'रैखाथि तारिख',
    'Safe after':
        'रैखाथि, बेनि उनाव',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'बे आंसिननि रैखाथि तारिख गैया: बेनिफ्राय जाय मोनो, सारेन्डारआव एबा पेन्सन महरै, मोननाय बोसोरावनो खाजना गोनां जायो।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'जेबो फिन खाजनाआव फैया: जमा खालामनाय रांआव नोंथाङा डिडाकसन लायाखै।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'जेबो फिन खाजनाआव फैया: सिगाङाव खाजना गोनां जानाय सुदआ बे रांनि समान एबा बांसिन।',
    'Nothing is taxed back: you are past the safe date.':
        'जेबो फिन खाजनाआव फैया: नोंथाङा रैखाथि तारिखखौ गोजोन बारदों।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        "सुदआव फोरोबा बोसोरनि बादिनो खाजना गोनां जायो; सम जोबनायनि सिगांनि बोखावनायावल' बेबादि खाजना।",
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        "नोंथाङा दफा 123 (गोजाम 80C) नि सिङाव डिडाकसन लानाय गुदि रां, स्टाम्प डिउटि आरो रेजिस्ट्रेसनल' फिनफैयो। नखर धारनि सुदआ फिनफैया।",
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'बे नियमआ UTI आरो LIC Mutual Fund नि आंसिननि थाखाय लिरनाय। बिमा कम्पानिनि ULIP आ आइनआव जिउ बिमा पलिसि: नोंथांनि आंसिनआव बबे नियम खाटियो नायनानै नाय।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'मोनथाम बोसोरखौ जाय सानाव सदस्य एबा डिबेन्चार गिरिनि रेजिस्टारआव नोंथांनि मुं लिरदों बे सानिफ्राय सानो।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'जमा गिरिया थैब्ला नमिनि एबा आइनारि वारिसआ मोननाय रांआव बेबादि खाजना गोनां जाया, सिगाङाव खाजना गोनां जायाखै सुदखौ नागारनानै।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'दफा 82 आ रेहाइनि रांखौ गोदान ननि खरचनिफ्राय खमायो, बेनिखाय बेनि सायाव नोंथांनि मुनाफाआ बेखालि बांयो। खहायाव फालिब्ला खहायाआ बेखालि खमियो।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'आइनआ बेखौ बे बोसोरनि आय होन्ना मानियो जाय बोसोराव नोंथाङा फालिदों, थादखांदों एबा बोखावदों। गोदान बेबस्थायाव बेयो बाद जायो होन्ना बेयो बुङा, बेनिखाय मोननैबो बेबस्था दिन्थिनाय जादों।',
    'Added to your capital gains':
        'नोंथांनि पुंजि मुनाफायाव दाजाबनाय',
    'Added back to your income':
        'नोंथांनि आयाव फिन दाजाबनाय',
    'Without it':
        'बे गैयाब्ला',
    'With it':
        'बेजों लोगो',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 बोसोरनि प्रिमियाम'),
    (r"^Safe from " + D + r"\.$",
     '$1 निफ्राय रैखाथि।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 बोसोरनि प्रिमियाम होनायनि उनाव रैखाथि। दानो सिम होनाय बोसोर: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'नोंथांनि पुंजि मुनाफायाव दाजाबनाय: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'नोंथांनि आयाव फिन दाजाबनाय: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'खाजना बोसोर $1। गुबुन खाजना: गोदान बेबस्थायाव $2, गोजाम बेबस्थायाव $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'नोंथाङा गोदान नखौ $1 दान एबा बेनिख्रुइ खम दोनदों, बेनिखाय मुनाफाआ गुसुं समनि आरो स्लेब रेटजों खाजना।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'नोंथाङा गोदान नखौ $1 दाननिख्रुइ बांसिन दोनदों, बेनिखाय मुनाफाआ गोलाव समनि, $2 आव खाजना।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'दफा 86(7) आ रेहाइनि रांआव गोदान न फालिनाय बोसोरनि गोलाव समनि पुंजि मुनाफा महरै $1 आव खाजना होयो।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'खाजनानि हिसाबआ $1 नि रेटजों; खाजना बोसोर $2 नि रेटफोरा बे साइटआव गैया।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 नि सिगांनि खाजना बोसोरनि थाखाय बे नियमफोरा आय खाजना आइन, $2 आव दंमोन।'),
    (r"^Safe date: " + D + r"$",
     'रैखाथि तारिख: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'रैखाथि, बेनि उनाव: $1 बोसोरनि प्रिमियाम'),
]
