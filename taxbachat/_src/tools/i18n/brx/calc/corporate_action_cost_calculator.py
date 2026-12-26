"""brx page brx/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बनास, राइटस आरो डिमार्जार खरसा कैलकुलेटर',
    title='बनास शेयार, राइटस इस्यु आरो डिमार्जार: खरसा आरो दोननाय तारिख' + " | " + C.SITE_NAME,
    desc='बनास इस्यु, राइटस इस्यु एबा डिमार्जारनि उनाव लट फ्रोमबोनि खरसा आरो दोननाय तारिख, 2025 नि आइननि दफा 90(6), 73 आरो 2(101) बादि।',
    blurb='बनास शेयार, राइटस शेयार एबा डिमार्जारनिफ्राय शेयार मोनदों? लट फ्रोमबोनि खरसा आरो दोननाय तारिख नाय।',
    h1='बनास, राइटस आरो डिमार्जार खरसा कैलकुलेटर',
    lede='बनास इस्यु, राइटस इस्यु एबा डिमार्जारा नोंथांनि शेयारखौ गुबुन गुबुन लटआव राननो हो, मोनफ्रोमनि गावनि खरसा आरो तारिख। नोंथांनि मोननाय शेयार आरो कम्पानिनि सर्तफोर हाबहो। लट फ्रोमबोनि खरसा, शेयार फ्रोमबोनि खरसा, बबे तारिखनिफ्राय सान्नाय जागोन आरो माब्ला गोलाव समनि जागोन, नुथारगोन।',
    small='शेयारनि बाहागोफोरखौ नागारनाय जायो। दिन्थिनाय तारिखनिफ्राय 12 दान (लिस्टेड) एबा 24 दान जोबनायनि गाबोननिफ्राय लटआ गोलाव समनि जायो; बेनिखायनो जोबथा बोसोर जोबनाय सानाव फाननायाबो दासिमबो गुसु समनि। सैथो अनजिमाफोरखौ नोंथांनि कन्ट्रेक्ट न’ट आरो कम्पानिनि नटिसआ थि खालामो। ' + SHORT,
    secs=[
        ('कर्परेट एक्सन फ्रोमबोनि आइन', [
            'बनास शेयारनि खरसा लाथि, आरो बेफोरखौ होनाय (allotment) तारिखनिफ्राय सानो (दफा 90(6)(d), गोजाम 55(2)(aa); दफा 2(101))। गुबै शेयारफोरा गावनि खरसा आरो तारिख दोनो। लानाय राइटस शेयारनि खरसा नोंथां होनाय रांनो (दफा 90(6)(c)), आरो होनाय तारिखनिफ्राय सानो। फाननाय एबा नागारनाय राइटसनि मोनथायनि खरसा लाथि, अफार तारिखनिफ्राय सानो (दफा 90(6)(b))।',
            'डिमार्जारआव गोदान कम्पानिनि शेयारनि खरसा नोंथांनि गुबै खरसानि A × B ÷ C, बाकिया गुबै शेयारनि थाखाय थायो (दफा 73, फारिलाइ: सारि 14 आरो 15, गोजाम 49(2C) आरो (2D))। B जाबाय डिमार्जारआव हगारनाय मुवानि नेट बुक भेलु, C जाबाय डिमार्जारनि सिगां कम्पानिनि नेटवर्थ: होनाय शेयार बिलिराइ आरो सरासनस्रा रिजार्भ (दफा 73(2)(c))। गोदान कम्पानिया भारतनि जाब्ला बेनि शेयारखौ गुबै शेयार बायनाय तारिखनिफ्राय सानो (दफा 2(101))।',
        ]),
        ('गुसु समनि एबा गोलाव समनि', [
            'भारतनि स्टक एक्सचेन्जआव लिस्टेड शेयार 12 दाननिख्रुइ बांसिन दोनब्ला गोलाव समनि; लिस्टेड नङै एबा बिदेसि शेयार 24 दाननिख्रुइ बांसिन (दफा 2(101), गोजाम 2(42A))। बनास आरो राइटस शेयारनि सान्नाया होनाय तारिखनिफ्राय गुबुनै जागायो; बेनिखायनो गुबै शेयारा गोलाव समनि जाबाबो बेफोरा गुसु समनि जानो हागौ।',
            'शेयार मोननाया फाननाय नङा। जोंनि बुजिनायाव खाजनाया फाननाय समाव नोंखायो, आरो अब्ला बे खरसा आरो तारिखा मावथियो।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कर्परेट एक्सन',
    'What did the company do?':
        'कम्पानिया मा खालामदों?',
    'Bonus issue':
        'बनास इस्यु',
    'Rights issue':
        'राइटस इस्यु',
    'Demerger':
        'डिमार्जार',
    'Are the shares listed on a stock exchange in India?':
        'शेयारफोरा भारतनि मोनसे स्टक एक्सचेन्जआव लिस्टेड नामा?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'लिस्टेड: 12 दाननि उनाव गोलाव समनि। नङाब्ला 24 दाननि उनाव (दफा 2(101))',
    'Your shares before it':
        'बेनि सिगांनि नोंथांनि शेयार',
    'Number of shares you held':
        'नोंथांहाव बेसेबां शेयार दङमोन',
    'Before the bonus, rights or demerger':
        'बनास, राइटस एबा डिमार्जारनि सिगां',
    'What you paid for them, in all':
        'बेफोरनि थाखाय गासैयाव बेसेबां होदोंमोन',
    '₹, with the charges of buying':
        '₹, बायनायनि खरसा लोगो',
    'Date you bought them':
        'नोंथां बेफोरखौ माब्ला बायदोंमोन',
    'Shares bought on different days: one purchase at a time':
        'गुबुन गुबुन सानाव बायनाय शेयार: खेबसेयाव मोनसे बायनाय',
    'The company’s terms':
        'कम्पानिनि सर्तफोर',
    'New shares in the ratio':
        'अनुपातआव गोदान शेयार',
    'The first number: 1 in a 1:2 ratio':
        'गिबि अनजिमा: 1:2 अनुपातआव 1',
    'For every this many shares held':
        'बेसेबां शेयार फ्रोमफ्रोमनि थाखाय',
    'The second number: 2 in a 1:2 ratio':
        'नैथि अनजिमा: 1:2 अनुपातआव 2',
    'Date of allotment':
        'होनाय (allotment) तारिख',
    'For rights you sold, the date of the offer':
        'फाननाय राइटसनि थाखाय अफार तारिख',
    'Did you take the rights shares?':
        'नोंथां राइटस शेयार लादोंमोना?',
    'Yes, I paid for them':
        'नंगौ, आं बेनि रां होदोंमोन',
    'No, I sold or gave up the right':
        'नङा, आं मोनथायखौ फानदोंमोन एबा नागारदोंमोन',
    'Price paid per rights share':
        'राइटस शेयार फ्रोमबोयाव होनाय दाम',
    '₹, as in the offer':
        '₹, अफारआव दङबादि',
    'What did the company publish?':
        'कम्पानिया मा फोसावदों?',
    'Net book value and net worth':
        'नेट बुक भेलु आरो नेटवर्थ',
    'A cost split percentage':
        'खरसा राननायनि जौखोन्दो',
    'Net book value of the assets transferred':
        'डिमार्जारआव हगारनाय मुवानि नेट बुक भेलु (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'कम्पानिया फोसावबादि, जायखिजाया युनिटआव, जेरै ₹ क’टि',
    'Net worth of the company before the demerger':
        'डिमार्जारनि सिगां कम्पानिनि नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'होनाय बिलिराइ आरो सरासनस्रा रिजार्भ, बेखोनो युनिटआव',
    'Share of the cost for the new company, in %':
        'गोदान कम्पानिनि बाहागोनि खरसा, %आव',
    'From the company’s note to shareholders':
        'शेयारगिरिफोरनि थाखाय कम्पानिनि न’टनिफ्राय',
    'Enter your shares and the company’s terms to see each lot.':
        'लट फ्रोमबो नायनो नोंथांनि शेयार आरो कम्पानिनि सर्तफोर हाबहो।',
    'Your lots':
        'नोंथांनि लटफोर',
    'Short-term or long-term on the sale date':
        'फाननाय तारिखाव गुसु समनि एबा गोलाव समनि',
    'Tax on the shares you sell':
        'फाननाय शेयारनि खाजना',
    'Check the dates.':
        'तारिखफोरखौ नायसं।',
    'Enter the number of shares you held and the date you bought them.':
        'नोंथांहाव बेसेबां शेयार दङमोन आरो माब्ला बायदोंमोन, हाबहो।',
    'Enter what you paid for the shares.':
        'शेयारनि थाखाय नोंथां होनाय रां हाबहो।',
    'Enter the ratio: new shares for every so many shares held.':
        'अनुपात हाबहो: बेसेबां शेयार फ्रोमफ्रोमनि थाखाय बेसेबां गोदान शेयार।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'बे अनुपातआव नोंथां मोनसेबो गोदान शेयार मोनाखै। अनुपात आरो शेयारनि अनजिमा नायसं।',
    'Enter the date of the offer.':
        'अफार तारिख हाबहो।',
    'Enter the date of allotment.':
        'होनाय तारिख हाबहो।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'होनाय तारिखा शेयार बायनाय तारिखनि सिगां। मोननैबो तारिख नायसं।',
    'Enter the price you paid per rights share.':
        'राइटस शेयार फ्रोमबोयाव होनाय दाम हाबहो।',
    'Enter the net book value and the net worth the company published.':
        'कम्पानिया फोसावनाय नेट बुक भेलु आरो नेटवर्थ हाबहो।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'नेट बुक भेलुआ नेटवर्थनिख्रुइ बांसिन: बेनि थाखाय गोदान शेयाराव नोंथांनि गासै खरसानिख्रुइबो बांसिन थांगोन। कम्पानिनि अनजिमाफोर नायसं।',
    'Lot':
        'लट',
    'Shares':
        'शेयार',
    'Cost per share':
        'शेयार फ्रोमबोनि खरसा',
    'Held from':
        'बबे तारिखनिफ्राय',
    'Long-term if sold from':
        'बे तारिखनिफ्राय फानब्ला गोलाव समनि',
    'Original shares':
        'गुबै शेयार',
    'Original shares, after the demerger':
        'गुबै शेयार, डिमार्जारनि उनाव',
    'Bonus shares':
        'बनास शेयार',
    'Rights shares':
        'राइटस शेयार',
    'Rights entitlement sold':
        'फाननाय राइटसनि मोनथाय',
    'New company’s shares':
        'गोदान कम्पानिनि शेयार',
    'New shares':
        'गोदान शेयार',
    'Cost of the bonus shares':
        'बनास शेयारनि खरसा',
    'Nil (section 90(6)(d))':
        'लाथि (दफा 90(6)(d))',
    'Cost of the rights shares':
        'राइटस शेयारनि खरसा',
    'Cost of the rights entitlement':
        'राइटसनि मोनथायनि खरसा',
    'Nil (section 90(6)(b))':
        'लाथि (दफा 90(6)(b))',
    'New company’s share of the cost':
        'गोदान कम्पानिनि बाहागोनि खरसा',
    'Left with the original shares':
        'गुबै शेयारनि थाखाय थानाय खरसा',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइटसनि मोनथायखौ 12 दाननि आइननि थाखाय लिस्टेड होन्ना सानो नामा, बेखौ बेयाव थि खालामाखै। गोबां मोनथाया अफारनि उनाव खाबोलाव हप्ताखालि फाननाय जायो, जेरैबो गुसु समनि।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'जोंनि बुजिनायाव गोदान कम्पानिया भारतनि कम्पानि जाब्लासो बेनि शेयारफोरा नोंथांनि बायनाय तारिख दोनो (दफा 2(101))। नेटवर्थ होन्नाया डिमार्जारनि सिगां कम्पानिनि बहियाव दङा होनाय शेयार बिलिराइ आरो सरासनस्रा रिजार्भ (दफा 73(2)(c))। कम्पानिया फोसावनाय अनजिमाखौल’ बाहायदो।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेयारनि बाहागोफोरखौ नागारनाय जादों; कम्पानिफोरा सरासनस्रायै बेनि सोलायाव नगद होयो। नोंथांनि डिमेट एकाउन्टआव शेयारनि अनजिमा नायसं।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फेब्रुवारी 2018 नि सिगां बायनाय लिस्टेड शेयार, एबा बेनि सिगां होनाय बनास शेयारफोरा बांसिन खरसा लानो हायो: 31 जानुवारी 2018 नि दाम (दफा 90(7))। शेयार केपिटेल गेइन कैलकुलेटरा बेखौ हिसाब खालामो।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 एप्रिल 2001 नि सिगांनिफ्राय दोननाय शेयारनि थाखाय खरसानि सोलायाव 1 एप्रिल 2001 नि बेसेन लानो हागौ (दफा 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'फोरमायथि, बुद्धि नङा। सैथो खरसा आरो तारिखफोरखौ कम्पानिनि नटिस आरो नोंथांनि कन्ट्रेक्ट न’टआ थि खालामो। शेयार मोननाया फाननाय नङा: खरसा आरो तारिखा फाननाय समाव मावथियो।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बनास शेयार, $4लाथि$5 खरसायाव'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइटस शेयार, खरसा $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'फाननाय राइटसनि मोनथाय: खरसा $1लाथि$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'नोंथांनि खरसानिफ्राय $1$2$3 गोदान कम्पानिनि शेयाराव थांयो'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'नोंथांनि बनास शेयारखौ $1 निफ्राय सानो, बेयो होनाय तारिख (दफा 2(101))। गुबै शेयारफोरा गावनि खरसा आरो तारिख दोनो।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'नोंथांनि राइटस शेयारखौ $1 निफ्राय सानो, बेयो होनाय तारिख (दफा 2(101))। गुबै शेयारफोरा गावनि खरसा आरो तारिख दोनो।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'मोनथायनि थाखाय मोननाय गासै दाम, फाननायनि खरसा होखारनानै, मुनाफा। बेखौ $1 निफ्राय सानो, बेयो अफार तारिख (दफा 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'मोननैबो लटखौ $1 निफ्राय सानो, नोंथां गुबै शेयार बायनाय सान (दफा 2(101))। मोननैनि खरसा गलायनानै नोंथां होनाय $2।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, आबुं शेयारल’'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (दफा 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (दफा 73, फारिलाइ: सारि 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (दफा 73, फारिलाइ: सारि 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (सारि 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कम्पानिया होनाय जौखोन्दो हाबहो, $1 निख्रुइ बांसिन आरो $2 सिम।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेयार, खरसा $2, $3 निफ्राय'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
