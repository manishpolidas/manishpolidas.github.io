"""sa page sa/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='व्यापारसम्पत्तेः विक्रयः ह्रासः च',
    title='व्यापारसम्पत्तेः विक्रयः: ह्रासः, अन्तिमं मूल्यम्, अल्पकालिकः लाभः च' + " | " + C.SITE_NAME,
    desc='व्यापारसम्पत्तिखण्डे 2026-27 वर्षस्य ह्रासः, वर्षान्ते लिखितमूल्यं, विक्रये अल्पकालिकः मूलधनलाभः च, धारा 74 अनुसारम्।',
    blurb='व्यापारे प्रयुक्तस्य यन्त्रस्य, यानस्य सङ्गणकस्य वा विक्रये वर्षस्य ह्रासः, खण्डस्य अन्तिमं मूल्यम्, अल्पकालिकः लाभः च।',
    h1='व्यापारसम्पत्तेः विक्रयः ह्रासः च',
    lede='वर्षारम्भे खण्डस्य मूल्यं, भवता किं क्रीतं कदा आरभ्य प्रयुज्यते, किं विक्रीतं च लिखतु। वर्षस्य ह्रासः, आगामिवर्षं गच्छत् मूल्यं, विक्रये कश्चन अल्पकालिकः मूलधनलाभः हानिः वा द्रक्ष्यते।',
    small='एकः खण्डः, करवर्षं 2026-27, केवलं सामान्यः ह्रासः (न अतिरिक्तः ह्रासः), सम्पत्तिः केवलं व्यापारे प्रयुक्ता, व्यापारः लेखापुस्तकेषु चलति, न अनुमानितकरे (presumptive tax)। ह्रासः वर्षस्य लाभपर्यन्तम् एव (धारा 33(11))।' + ' ' + SHORT,
    secs=[
        ('एतत् कथं कार्यं करोति', [
            'एकप्रकारकाः सम्पत्तयः मिलित्वा एकं खण्डं रचयन्ति, यस्य लिखितमूल्ये तस्य दरेण ह्रासः लभ्यते (धारा 33(3), नियमः 25, Appendix I च)। वर्षे क्रीता {d} दिनेभ्यः न्यूनं प्रयुक्ता च सम्पत्तिः तस्मिन् वर्षे अर्धदरं लभते (धारा 33(4))।'.format(d=_R['halfDays']),
            'विक्रयमूल्यम्, अवशेषमूल्येन सह, खण्डमूल्यात् व्यवकल्यते, किन्तु शून्यात् अधः न (धारा 41(1)(c))। वयं तत् प्रथमं पूर्णदरमूल्यात्, ततः अर्धदरसम्पत्तिभ्यः व्यवकलयामः, यथा प्रत्यागमस्य ह्रासानुसूच्यां भवति स्म; स्वकरसल्लाहकारेण सह परीक्षताम्।',
            'यदि विक्रयमूल्यम् आरम्भमूल्य-वर्षक्रीतसम्पत्ति-विक्रयव्ययानां योगात् अधिकं, तर्हि यावत् अधिकं तत् अल्पकालिकः मूलधनलाभः, सम्पत्तयः यावत्कालं धृताः स्युः (धारा 74(2))।',
            'यदि खण्डस्य सर्वाः सम्पत्तयः विक्रीयन्ते, तस्मिन् वर्षे ह्रासः नास्ति: विक्रयमूल्यात् विक्रयव्ययान्, आरम्भमूल्यं, वर्षस्य क्रयं च व्यवकल्य यत् अवशिष्यते तत् अल्पकालिकः मूलधनलाभः हानिः वा (धारा 74(3))।',
        ]),
        ('प्रश्नाः', [
            'दशवर्षप्राचीनं यन्त्रं किमर्थम् अल्पकालिकी सम्पत्तिः? धारा 74 ह्रासप्राप्तसम्पत्तिखण्डे सर्वं लाभम् अल्पकालिकं मन्यते, अतः दीर्घकालिकः दरः नास्ति।',
            'किं विक्रयव्ययाः खण्डमूल्यं न्यूनीकुर्वन्ति? न। खण्डात् केवलं विक्रयमूल्यं व्यवकल्यते (धारा 41(1)(c)); व्ययाः केवलं लाभगणनायां गण्यन्ते (धारा 74(2)(a))।',
            'निर्मातृभ्यः नवयन्त्रेषु लभ्यमानः अतिरिक्तः ह्रासः (धारा 33(8)) अत्र न समाविष्टः।',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'सम्पत्तिखण्डः (block of assets)',
    'Kind of asset (its depreciation rate)':
        'सम्पत्तेः प्रकारः (तस्याः ह्रासदरः)',
    'Machinery and plant, general (15%)':
        'यन्त्राणि संयन्त्रं च, सामान्यम् (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर-प्लास्टिक-वस्तुनिर्माणशालासु प्रयुक्ताः साँचाः (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूषणनियन्त्रण-ऊर्जासंरक्षण-नवीकरणीय-ऊर्जा-संयन्त्रम् (40%)',
    'Computers and computer software (40%)':
        'सङ्गणकानि सङ्गणकतन्त्रांशः च (40%)',
    'Motor cars not run on hire (15%)':
        'भाटकेन न चालिताः मोटरयानानि (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भाटकेन चालिताः बसयानानि, भारवाहकानि, टैक्सीयानानि च (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुख्यतया अनिवासीयानि भवनानि, यथा कारखाना, होटलम् गोदामः वा (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुख्यतया निवासीयानि भवनानि, न होटलानि न छात्रावासाः (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पूर्णतया अस्थायिनः ढाँचाः, यथा काष्ठमयाः (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'आसन्दादिसामग्री उपकरणानि च, विद्युदुपकरणैः सह (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाउ, पेटेन्ट्, कॉपीराइट्, ट्रेडमार्क्, अनुज्ञापत्राणि, फ्रेञ्चाइज् (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दराः आयकरनियमाः, 2026 इत्यस्य परिशिष्टात् I (Appendix I)',
    'Written-down value on 1 April 2026':
        '1 एप्रिल 2026 दिनाङ्के लिखितमूल्यम् (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'वर्षारम्भे खण्डस्य मूल्यम्: गतवर्षस्य अन्तिमं मूल्यम्, तस्य ह्रासात् परम्',
    'Bought during the year':
        'वर्षे क्रीतम्',
    'First asset bought: cost':
        'प्रथमं क्रीता सम्पत्तिः: व्ययः',
    'What it cost, with freight and installation':
        'तस्याः व्ययः, परिवहन-स्थापन-व्ययेन सह',
    'Date it was first put to use':
        'प्रथमवारं प्रयोगारम्भस्य तिथिः',
    'Between 1 April 2026 and 31 March 2027':
        '1 एप्रिल 2026 तः 31 मार्च 2027 पर्यन्तम्',
    'Second asset bought: cost':
        'द्वितीया क्रीता सम्पत्तिः: व्ययः',
    'Leave blank if none':
        'नास्ति चेत् रिक्तं त्यजतु',
    'Date the second asset was first put to use':
        'द्वितीयायाः सम्पत्तेः प्रथमप्रयोगारम्भस्य तिथिः',
    'Sold during the year':
        'वर्षे विक्रीतम्',
    'Sale price':
        'विक्रयमूल्यम्',
    'What you got for the assets of this block you sold, with any scrap value':
        'अस्य खण्डस्य विक्रीतानां सम्पत्तीनां कृते प्राप्ता राशिः, अवशेषमूल्येन सह',
    'Selling expenses':
        'विक्रयव्ययाः',
    'Brokerage, transport and other costs of the sale only':
        'दलालीशुल्कं, परिवहनं, केवलं विक्रयस्य अन्ये व्ययाः च',
    'Is anything left in the block after the sale?':
        'विक्रयानन्तरं खण्डे किमपि अवशिष्टम् अस्ति वा?',
    'Yes, some assets remain':
        'आम्, काश्चन सम्पत्तयः अवशिष्टाः',
    'No, all were sold':
        'न, सर्वं विक्रीतम्',
    'Your block of assets':
        'भवतः सम्पत्तिखण्डः',
    'Enter the block’s value, an asset you bought or a sale.':
        'खण्डस्य मूल्यं, क्रीतां सम्पत्तिं विक्रयं वा लिखतु।',
    'Tax saved on new machinery':
        'नवयन्त्रेषु करबचतम्',
    'Business expense calculator':
        'व्यापारव्ययगणकम्',
    'Work out your advance tax':
        'स्वस्य अग्रिमकरं गणयतु',
    'Enter the date each asset you bought was first put to use.':
        'प्रत्येकस्याः क्रीतायाः सम्पत्तेः प्रथमप्रयोगतिथिं लिखतु।',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'एषः करवर्षस्य 2026-27 गणना: 1 एप्रिल 2026 तः 31 मार्च 2027 पर्यन्तं तिथीः लिखतु।',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'खण्डस्य सर्वाः सम्पत्तयः विक्रीताः: विक्रयमूल्यात् व्ययान् खण्डमूल्यं च व्यवकल्य यत् अवशिष्यते तत् अल्पकालिकः लाभः, अस्मिन् वर्षे ह्रासः नास्ति (धारा 74(3))।',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'विक्रयमूल्यं खण्डमूल्य-विक्रयव्यययोः योगात् अधिकम्: यावत् अधिकं तत् अल्पकालिकः लाभः, सम्पत्तयः यावत्कालं धृताः स्युः (धारा 74(2))।',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'खण्डस्य सर्वाः सम्पत्तयः तस्य मूल्य-व्यययोः न्यूनेन विक्रीताः: अन्तरम् अल्पकालिकी हानिः, अस्मिन् वर्षे ह्रासः नास्ति (धारा 74(3))।',
    'No gain or loss: the block ends':
        'न लाभः न हानिः: खण्डः समाप्तः',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'खण्डस्य सर्वाः सम्पत्तयः तस्य मूल्य-व्यययोः समेन एव विक्रीताः, अतः अस्मिन् वर्षे ह्रासः नास्ति (धारा 74(3))।',
    'No depreciation and no gain for 2026-27':
        '2026-27 वर्षे न ह्रासः न लाभः',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'विक्रयमूल्येन खण्डमूल्यं पूर्णतया समाप्तम्, किन्तु खण्डमूल्य-विक्रयव्यययोः योगम् न अतिक्रान्तम्।',
    'Rate for this block':
        'अस्य खण्डस्य दरः',
    'Depreciation for 2026-27':
        '2026-27 वर्षस्य ह्रासः',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 दिनाङ्के लिखितमूल्यम् (WDV)',
    'Short-term capital gain':
        'अल्पकालिकः मूलधनलाभः',
    'Short-term capital loss':
        'अल्पकालिकी मूलधनहानिः',
    'As you entered':
        'यथा भवता लिखितम्',
    'First asset bought':
        'प्रथमं क्रीता सम्पत्तिः',
    'Second asset bought':
        'द्वितीया क्रीता सम्पत्तिः',
    'Less: sale price':
        'न्यूनम्: विक्रयमूल्यम्',
    'Section 41(1)(c)':
        'धारा 41(1)(c)',
    'Depreciation at the full rate':
        'पूर्णदरेण ह्रासः',
    'Depreciation at half the rate':
        'अर्धदरेण ह्रासः',
    'Less: selling expenses':
        'न्यूनम्: विक्रयव्ययाः',
    'Section 74(2)(a)':
        'धारा 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'न्यूनम्: क्रीताभिः सम्पत्तिभिः सह खण्डमूल्यम्',
    'Section 74(3)(a)':
        'धारा 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'धारा 74(2)(b) (c) च',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'ह्रासः केवलं वर्षस्य व्यापारलाभपर्यन्तं गृह्यते; शेषः अग्रे गच्छति (धारा 33(11))।',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'खण्डः शून्यमूल्ये तिष्ठति: अस्य प्रकारस्य सम्पत्तयः पुनः क्रीताः चेत् एव पुनः ह्रासः लभ्यते।',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'ह्रासप्राप्तानां सम्पत्तीनां खण्डे लाभः सर्वदा अल्पकालिकः, सम्पत्तयः यावत्कालं धृताः स्युः, अतः तस्मिन् दीर्घकालिकः दरः नास्ति (धारा 74(2) (3) च)।',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'विक्रयव्ययाः खण्डमूल्यं न न्यूनीकुर्वन्ति; ते केवलं लाभे सति गण्यन्ते (धारा 74(2)(a))।',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 वर्षस्य ह्रासः: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 दिनाङ्के खण्डमूल्यं $1, आगामिवर्षस्य आरम्भः अत्रतः।'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालिकः मूलधनलाभः: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अल्पकालिकी मूलधनहानिः: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दिनानि प्रयोगः: अर्धदरः'),
    ('^(\\d+) days in use: full rate$',
     '$1 दिनानि प्रयोगः: पूर्णदरः'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'विक्रयमूल्यं प्रथमं पूर्णदरमूल्यात्, ततः $1 दिनेभ्यः न्यूनं प्रयुक्ताभ्यः सम्पत्तिभ्यः व्यवकलितम्, यथा प्रत्यागमस्य (return) ह्रासानुसूच्यां भवति स्म।'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
