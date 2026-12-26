"""brx page brx/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='बेपार सम्पत्तिनि फान्नाय आरो बेसेन खमनाय',
    title='बेपार सम्पत्तिनि फान्नाय: बेसेन खमनाय, जोबथा बेसेन आरो गुसुं समनि मुनाफा' + " | " + C.SITE_NAME,
    desc='बेपार सम्पत्तिनि ब्लकआव 2026-27 नि बेसेन खमनाय, बोसोर जोबनायनि लिरनाय बेसेन आरो फान्नायाव गुसुं समनि केपिटेल गेइन, दफा 74 बादि।',
    blurb='बेपाराव बाहायनाय मेसिन, गारि एबा कम्पिउटार फान्नायाव बोसोरनि बेसेन खमनाय, ब्लकनि जोबथा बेसेन आरो गुसुं समनि मुनाफा।',
    h1='बेपार सम्पत्तिनि फान्नाय आरो बेसेन खमनाय',
    lede='बोसोरनि जागायनायाव ब्लकनि बेसेन, नोंथाङो मा बायदों आरो माब्लानिफ्राय बाहायदों, आरो मा फान्दों, हो। बोसोरनि बेसेन खमनाय, उननि बोसोराव थांनाय बेसेन, आरो फान्नायाव गुसुं समनि केपिटेल गेइन एबा खहा नुगोन।',
    small='मोनसे ब्लक, खाजना बोसोर 2026-27, सरासनस्रा बेसेन खमनायल’ (बांसिन बेसेन खमनाय नङा), सम्पत्तिखौ बेपाराव ल’ बाहायनाय, आरो बेपारआ हिसाबनि बिजाबआव थायो, गनायनाय खाजना (presumptive tax) आव नङा। बेसेन खमनायआ बोसोरनि मुनाफासिमल’ (दफा 33(11))।' + ' ' + SHORT,
    secs=[
        ('बेयो माबोरै खामानि मावो', [
            'मोनफार रोखोमनि सम्पत्तिफोर जोलैनानै मोनसे ब्लक जायो, बेनि लिरनाय बेसेनआव बेनि दरजों बेसेन खमनाय मोनो (दफा 33(3), नियम 25 आरो Appendix I)। बोसोरआव बायनाय आरो {d} साननिख्राय खम बाहायनाय सम्पत्तिया बै बोसोरआव खावसे दर मोनो (दफा 33(4))।'.format(d=_R['halfDays']),
            'फान्नाय बेसेनआ, गुदुं-गुरा बेसेनबो लाना, ब्लकनि बेसेनिफ्राय होखारनाय जायो, नाथाय लाओनि सिंथियाव नङा (दफा 41(1)(c))। जों बेखौ गिबियाव आबुं दरनि बेसेनिफ्राय, उनाव खावसे दरनि सम्पत्तिनिफ्राय होखारो, रिटार्ननि बेसेन खमनाय फारिलाइआव जायाबोनाय बादि; नोंथांनि खाजना बुद्धि होग्रानिफ्राय नायसं।',
            'फान्नाय बेसेनआ जागायनाय बेसेन, बोसोरआव बायनाय सम्पत्ति आरो फान्नायनि खरसा गोरोबनायनिख्राय बांसिन जाब्ला, बेसेबां बांसिन बेयो गुसुं समनि केपिटेल गेइन, सम्पत्ति बेसेबां सम दोनलाबोब्लाबो (दफा 74(2))।',
            'ब्लकनि गासैबो सम्पत्ति फान्नाय जाब्ला बै बोसोरआव बेसेन खमनाय गैया: फान्नाय बेसेनिफ्राय फान्नायनि खरसा, जागायनाय बेसेन आरो बोसोरनि बायनाय होखारना थां जानाया गुसुं समनि केपिटेल गेइन एबा खहा (दफा 74(3))।',
        ]),
        ('सोंथिफोर', [
            'जि बोसोर गोजाम मेसिनआ मानो गुसुं समनि सम्पत्ति? दफा 74 आ बेसेन खमनाय मोननाय सम्पत्तिनि ब्लकनि गासैबो मुनाफाखौ गुसुं समनि होन्नानै मानो, बेनिखाय गोलाव समनि दर गैया।',
            'फान्नायनि खरसाया ब्लकनि बेसेनखौ खमहोयो नामा? नङा। ब्लकनिफ्राय फान्नाय बेसेनल’ होखारनाय जायो (दफा 41(1)(c)); खरसाखौ मुनाफा दिहुननाय समल’ सान खालामो (दफा 74(2)(a))।',
            'बानायग्राफोरनो गोदान मेसिनारिआव मोननाय बांसिन बेसेन खमनाय (दफा 33(8)) बेयाव लाखाया।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'सम्पत्तिनि ब्लक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'सम्पत्तिनि रोखोम (बेनि बेसेन खमनायनि दर)',
    'Machinery and plant, general (15%)':
        'मेसिनारि आरो प्लान्ट, सरासनस्रा (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर आरो प्लास्टिकनि मुवा दानाय कारखानानि सांसा (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'दैथाय नेवसिनाय, गोहो दोनथुमनाय एबा गोदान गोहोनि प्लान्ट (40%)',
    'Computers and computer software (40%)':
        'कम्पिउटार आरो कम्पिउटार सफ्टवेर (40%)',
    'Motor cars not run on hire (15%)':
        'भारायाव खालामि मोटर गारि (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भारायाव खालामग्रा बास, लरि आरो टेक्सि (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'गाहायै थानाय नोनि नङा दालानफोर, जेरै कारखाना, हटेल एबा गदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'गाहायै थानाय नोनि दालानफोर, हटेल एबा बर्डिं हाउस नङा (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'आबुङै सम खथानाय दानाय, जेरै बोलोंनि (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'आसबाब आरो फिटिं, बिजुलि फिटिंबो लाना (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'न’-हाउ, पेटेन्ट, कपिराइट, ट्रेडमार्क, लाइसेन्स, फ्रेन्साइज (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दरफोर आय खाजना नियम, 2026 नि आपेन्डिक्स I (Appendix I) निफ्राय',
    'Written-down value on 1 April 2026':
        '1 एप्रिल 2026 आव लिरनाय बेसेन (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'बोसोरनि जागायनायाव ब्लकनि बेसेन: सिगांनि बोसोरनि जोबथा बेसेन, बेनि बेसेन खमनायनि उनाव',
    'Bought during the year':
        'बोसोरआव बायनाय',
    'First asset bought: cost':
        'गिबि बायनाय सम्पत्ति: खरसा',
    'What it cost, with freight and installation':
        'बेनि खरसा, लादाय-लाबोनाय आरो फोनांजाबनायबो लाना',
    'Date it was first put to use':
        'गिबियावनो बाहायनाय जागायनाय तारिख',
    'Between 1 April 2026 and 31 March 2027':
        '1 एप्रिल 2026 आरो 31 मार्च 2027 नि गेजेराव',
    'Second asset bought: cost':
        'नैथि बायनाय सम्पत्ति: खरसा',
    'Leave blank if none':
        'गैयाब्ला लांदां दोन',
    'Date the second asset was first put to use':
        'नैथि सम्पत्ति गिबियावनो बाहायनाय जागायनाय तारिख',
    'Sold during the year':
        'बोसोरआव फान्नाय',
    'Sale price':
        'फान्नाय बेसेन',
    'What you got for the assets of this block you sold, with any scrap value':
        'बे ब्लकनि फान्नाय सम्पत्तिनि थाखाय मोननाय रां, गुदुं-गुरा बेसेनबो लाना',
    'Selling expenses':
        'फान्नायनि खरसा',
    'Brokerage, transport and other costs of the sale only':
        'दालालि, लादाय-लाबोनाय आरो फान्नायनि थाखायल’ गुबुन खरसा',
    'Is anything left in the block after the sale?':
        'फान्नायनि उनाव ब्लकआव माबा थां दङ नामा?',
    'Yes, some assets remain':
        'नंगौ, माखासे सम्पत्ति थां दङ',
    'No, all were sold':
        'नङा, गासैबो फान्नाय जादों',
    'Your block of assets':
        'नोंथांनि सम्पत्तिनि ब्लक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लकनि बेसेन, बायनाय सम्पत्ति एबा फान्नाय हो।',
    'Tax saved on new machinery':
        'गोदान मेसिनारिआव खाजना दोनथुमनाय',
    'Business expense calculator':
        'बेपार खरसा हिसाबगिरि',
    'Work out your advance tax':
        'नोंथांनि एडभान्स खाजना दिहुन',
    'Enter the date each asset you bought was first put to use.':
        'बायनाय गासैबो सम्पत्तिनि गिबि बाहायनाय तारिख हो।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'बेयो खाजना बोसोर 2026-27 नि हिसाब: 1 एप्रिल 2026 निफ्राय 31 मार्च 2027 नि गेजेरनि तारिख हो।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लकनि गासैबो सम्पत्ति फान्नाय जादों: फान्नाय बेसेनिफ्राय खरसा आरो ब्लकनि बेसेन होखारना थां जानाया गुसुं समनि मुनाफा, आरो बे बोसोरआव बेसेन खमनाय गैया (दफा 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'फान्नाय बेसेनआ ब्लकनि बेसेन आरो फान्नायनि खरसा गोरोबनायनिख्राय बांसिन: बेसेबां बांसिन, बेयो गुसुं समनि मुनाफा, सम्पत्ति बेसेबां सम दोनलाबोब्लाबो (दफा 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लकनि गासैबो सम्पत्ति बेनि बेसेन आरो खरसानिख्राय खम बेसेनाव फान्नाय जादों: फारागआ गुसुं समनि खहा, आरो बे बोसोरआव बेसेन खमनाय गैया (दफा 74(3))।',
    'No gain or loss: the block ends':
        'मुनाफाबो गैया, खहाबो गैया: ब्लकआ जोबखांदों',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लकनि गासैबो सम्पत्ति बेनि बेसेन आरो खरसानि समान बेसेनाव फान्नाय जादों, बेनिखाय बे बोसोरआव बेसेन खमनाय गैया (दफा 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 आव बेसेन खमनायबो गैया, मुनाफाबो गैया',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'फान्नाय बेसेनआ ब्लकनि बेसेनखौ आबुङै जोबहोदों, नाथाय ब्लकनि बेसेन आरो फान्नायनि खरसा गोरोबनायखौ बारखांथाखै।',
    'Rate for this block':
        'बे ब्लकनि दर',
    'Depreciation for 2026-27':
        '2026-27 नि बेसेन खमनाय',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 आव लिरनाय बेसेन (WDV)',
    'Short-term capital gain':
        'गुसुं समनि केपिटेल गेइन',
    'Short-term capital loss':
        'गुसुं समनि केपिटेल खहा',
    'As you entered':
        'नोंथाङो होनाय बादि',
    'First asset bought':
        'गिबि बायनाय सम्पत्ति',
    'Second asset bought':
        'नैथि बायनाय सम्पत्ति',
    'Less: sale price':
        'होखार: फान्नाय बेसेन',
    'Section 41(1)(c)':
        'दफा 41(1)(c)',
    'Depreciation at the full rate':
        'आबुं दराव बेसेन खमनाय',
    'Depreciation at half the rate':
        'खावसे दराव बेसेन खमनाय',
    'Less: selling expenses':
        'होखार: फान्नायनि खरसा',
    'Section 74(2)(a)':
        'दफा 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'होखार: बायनाय सम्पत्तिजों लाना ब्लकनि बेसेन',
    'Section 74(3)(a)':
        'दफा 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'दफा 74(2)(b) आरो (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'बेसेन खमनायखौ बोसोरनि बेपारनि मुनाफासिमल’ लानो हायो; बाथां जानायखौ उननि बोसोरआव लाङो (दफा 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लकआ लाओ बेसेनाव थायो: बे रोखोमनि सम्पत्ति फिन बायब्लासो बेयाव फिन बेसेन खमनाय मोनगोन।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'बेसेन खमनाय मोननाय सम्पत्तिनि ब्लकआव मुनाफाया सबसमाव गुसुं समनि, सम्पत्ति बेसेबां सम दोनलाबोब्लाबो, बेनिखाय बेयाव गोलाव समनि दर गैया (दफा 74(2) आरो (3))।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'फान्नायनि खरसाया ब्लकनि बेसेनखौ खमहोआ; मुनाफा थाब्लासो बेखौ सान खालामो (दफा 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 नि बेसेन खमनाय: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 आव ब्लकनि बेसेनआ $1, उननि बोसोरआ बेनिफ्रायनो जागायगोन।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'गुसुं समनि केपिटेल गेइन: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'गुसुं समनि केपिटेल खहा: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 सान बाहायनाय: खावसे दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 सान बाहायनाय: आबुं दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'फान्नाय बेसेनखौ गिबियाव आबुं दरनि बेसेनिफ्राय, उनाव $1 साननिख्राय खम बाहायनाय सम्पत्तिनिफ्राय होखारनाय जादों, रिटार्ननि बेसेन खमनाय फारिलाइआव जायाबोनाय बादि।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
