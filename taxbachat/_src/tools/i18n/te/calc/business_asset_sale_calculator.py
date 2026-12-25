"""te page te/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='వ్యాపార ఆస్తి అమ్మకం, తరుగుదల',
    title='వ్యాపార ఆస్తి అమ్మకం: తరుగుదల, చివరి విలువ, స్వల్పకాలిక లాభం' + " | " + C.SITE_NAME,
    desc='వ్యాపార ఆస్తుల బ్లాక్\u200cపై 2026-27 తరుగుదల, సంవత్సరాంతపు విలువ, అమ్మకంపై స్వల్పకాలిక మూలధన లాభం, సెక్షన్ 74 ప్రకారం.',
    blurb='వ్యాపారంలో వాడిన యంత్రం, కారు లేదా కంప్యూటర్ అమ్మినప్పుడు సంవత్సరపు తరుగుదల, బ్లాక్ చివరి విలువ, స్వల్పకాలిక లాభం.',
    h1='వ్యాపార ఆస్తి అమ్మకం, తరుగుదల',
    lede='సంవత్సరం మొదట్లో బ్లాక్ విలువ, మీరు ఏమి కొన్నారు, ఎప్పటి నుంచి వాడుతున్నారు, ఏమి అమ్మారు నమోదు చేయండి. సంవత్సరపు తరుగుదల, తర్వాతి సంవత్సరానికి వెళ్లే విలువ, అమ్మకంపై స్వల్పకాలిక మూలధన లాభం లేదా నష్టం కనిపిస్తాయి.',
    small='ఒక బ్లాక్, పన్ను సంవత్సరం 2026-27, సాధారణ తరుగుదల మాత్రమే (అదనపు తరుగుదల కాదు), ఆస్తి వ్యాపారానికే వాడినది, వ్యాపారం ఖాతా పుస్తకాలపై నడుస్తుంది, అంచనా పన్ను (presumptive tax) పై కాదు. తరుగుదల సంవత్సరపు లాభం వరకే (సెక్షన్ 33(11)).' + ' ' + SHORT,
    secs=[
        ('ఇది ఎలా పనిచేస్తుంది', [
            'ఒకే రకం ఆస్తులు కలిసి ఒక బ్లాక్, దాని తరుగుదల తర్వాతి విలువపై దాని రేటుతో తరుగుదల వస్తుంది (సెక్షన్ 33(3), నియమం 25, Appendix I). సంవత్సరంలో కొని {d} రోజుల కంటే తక్కువ వాడిన ఆస్తికి ఆ సంవత్సరం సగం రేటు (సెక్షన్ 33(4)).'.format(d=_R['halfDays']),
            'అమ్మకం ధర, స్క్రాప్ విలువతో సహా, బ్లాక్ విలువ నుంచి తీసివేస్తారు, కానీ సున్నా కంటే తక్కువకు కాదు (సెక్షన్ 41(1)(c)). మేము దాన్ని ముందు పూర్తి రేటు విలువ నుంచి, తర్వాత సగం రేటు ఆస్తుల నుంచి తీసివేస్తాం, రిటర్న్ తరుగుదల షెడ్యూల్\u200cలో జరుగుతూ వచ్చినట్లు; మీ పన్ను సలహాదారుతో సరిచూసుకోండి.',
            'అమ్మకం ధర ప్రారంభ విలువ, సంవత్సరంలో కొన్న ఆస్తులు, అమ్మకం ఖర్చులు కలిపిన దానికంటే ఎక్కువైతే, ఎంత ఎక్కువో అది స్వల్పకాలిక మూలధన లాభం, ఆస్తులను ఎంత కాలం ఉంచుకున్నా (సెక్షన్ 74(2)).',
            'బ్లాక్\u200cలోని ప్రతి ఆస్తీ అమ్మితే ఆ సంవత్సరం తరుగుదల లేదు: అమ్మకం ధర నుంచి అమ్మకం ఖర్చులు, ప్రారంభ విలువ, సంవత్సరంలో కొన్నవి తీసేయగా మిగిలేది స్వల్పకాలిక మూలధన లాభం లేదా నష్టం (సెక్షన్ 74(3)).',
        ]),
        ('ప్రశ్నలు', [
            'పదేళ్ల పాత యంత్రం స్వల్పకాలిక ఆస్తి ఎందుకు? సెక్షన్ 74 తరుగుదల పొందిన ఆస్తుల బ్లాక్\u200cపై ప్రతి లాభాన్నీ స్వల్పకాలికంగా పరిగణిస్తుంది, కాబట్టి దానికి దీర్ఘకాలిక రేటు లేదు.',
            'అమ్మకం ఖర్చులు బ్లాక్ విలువను తగ్గిస్తాయా? లేదు. బ్లాక్ నుంచి అమ్మకం ధర మాత్రమే తీసివేస్తారు (సెక్షన్ 41(1)(c)); ఖర్చులు లాభం లెక్కించేటప్పుడే లెక్కలోకి వస్తాయి (సెక్షన్ 74(2)(a)).',
            'తయారీదారులకు కొత్త యంత్రాలపై వచ్చే అదనపు తరుగుదల (సెక్షన్ 33(8)) ఇక్కడ చేర్చలేదు.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'ఆస్తుల బ్లాక్ (block of assets)',
    'Kind of asset (its depreciation rate)':
        'ఆస్తి రకం (దాని తరుగుదల రేటు)',
    'Machinery and plant, general (15%)':
        'యంత్రాలు, ప్లాంట్, సాధారణం (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'రబ్బరు, ప్లాస్టిక్ వస్తువుల కర్మాగారాల్లో వాడే అచ్చులు (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'కాలుష్య నియంత్రణ, ఇంధన పొదుపు లేదా పునరుత్పాదక ఇంధన ప్లాంట్ (40%)',
    'Computers and computer software (40%)':
        'కంప్యూటర్లు, కంప్యూటర్ సాఫ్ట్\u200cవేర్ (40%)',
    'Motor cars not run on hire (15%)':
        'అద్దెకు నడపని మోటారు కార్లు (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'అద్దెకు నడిపే బస్సులు, లారీలు, ట్యాక్సీలు (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'ప్రధానంగా నివాసం కాని భవనాలు, ఉదా. ఫ్యాక్టరీ, హోటల్ లేదా గిడ్డంగి (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'ప్రధానంగా నివాస భవనాలు, హోటళ్లు లేదా బోర్డింగ్ హౌస్\u200cలు కాదు (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'పూర్తిగా తాత్కాలిక నిర్మాణాలు, ఉదా. చెక్కవి (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'ఫర్నిచర్, ఫిట్టింగ్\u200cలు, విద్యుత్ ఫిట్టింగ్\u200cలతో సహా (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'నో-హౌ, పేటెంట్లు, కాపీరైట్లు, ట్రేడ్\u200cమార్కులు, లైసెన్సులు, ఫ్రాంచైజీలు (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'రేట్లు ఆదాయపు పన్ను నియమాలు, 2026 లోని అనుబంధం I (Appendix I) నుంచి',
    'Written-down value on 1 April 2026':
        '1 ఏప్రిల్ 2026 నాటి తరుగుదల తర్వాతి విలువ (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'సంవత్సరం మొదట్లో బ్లాక్ విలువ: గత సంవత్సరం చివరి విలువ, దాని తరుగుదల తర్వాత',
    'Bought during the year':
        'సంవత్సరంలో కొన్నవి',
    'First asset bought: cost':
        'మొదట కొన్న ఆస్తి: ఖర్చు',
    'What it cost, with freight and installation':
        'దాని ఖర్చు, రవాణా, అమర్చడం ఖర్చులతో సహా',
    'Date it was first put to use':
        'మొదటిసారి వాడకం మొదలైన తేదీ',
    'Between 1 April 2026 and 31 March 2027':
        '1 ఏప్రిల్ 2026 నుంచి 31 మార్చి 2027 మధ్య',
    'Second asset bought: cost':
        'రెండో కొన్న ఆస్తి: ఖర్చు',
    'Leave blank if none':
        'లేకపోతే ఖాళీగా వదలండి',
    'Date the second asset was first put to use':
        'రెండో ఆస్తి మొదటిసారి వాడకం మొదలైన తేదీ',
    'Sold during the year':
        'సంవత్సరంలో అమ్మినవి',
    'Sale price':
        'అమ్మకం ధర',
    'What you got for the assets of this block you sold, with any scrap value':
        'ఈ బ్లాక్\u200cలో అమ్మిన ఆస్తులకు మీకు వచ్చిన మొత్తం, స్క్రాప్ విలువతో సహా',
    'Selling expenses':
        'అమ్మకం ఖర్చులు',
    'Brokerage, transport and other costs of the sale only':
        'బ్రోకరేజ్, రవాణా, అమ్మకానికి మాత్రమే అయిన ఇతర ఖర్చులు',
    'Is anything left in the block after the sale?':
        'అమ్మకం తర్వాత బ్లాక్\u200cలో ఏమైనా మిగిలిందా?',
    'Yes, some assets remain':
        'అవును, కొన్ని ఆస్తులు మిగిలాయి',
    'No, all were sold':
        'లేదు, అన్నీ అమ్మేశాం',
    'Your block of assets':
        'మీ ఆస్తుల బ్లాక్',
    'Enter the block’s value, an asset you bought or a sale.':
        'బ్లాక్ విలువ, కొన్న ఆస్తి లేదా అమ్మకం నమోదు చేయండి.',
    'Tax saved on new machinery':
        'కొత్త యంత్రాలపై పన్ను ఆదా',
    'Business expense calculator':
        'వ్యాపార ఖర్చుల కాలిక్యులేటర్',
    'Work out your advance tax':
        'మీ ముందస్తు పన్ను లెక్కించండి',
    'Enter the date each asset you bought was first put to use.':
        'కొన్న ప్రతి ఆస్తి మొదటిసారి వాడకం మొదలైన తేదీని నమోదు చేయండి.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'ఇది పన్ను సంవత్సరం 2026-27 లెక్క: 1 ఏప్రిల్ 2026 నుంచి 31 మార్చి 2027 మధ్య తేదీలు నమోదు చేయండి.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'బ్లాక్\u200cలోని ప్రతి ఆస్తీ అమ్ముడైంది: అమ్మకం ధర నుంచి ఖర్చులు, బ్లాక్ విలువ తీసేయగా మిగిలేది స్వల్పకాలిక లాభం, ఈ సంవత్సరం తరుగుదల లేదు (సెక్షన్ 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'అమ్మకం ధర బ్లాక్ విలువ, అమ్మకం ఖర్చులు కలిపిన దానికంటే ఎక్కువ: ఎంత ఎక్కువో అది స్వల్పకాలిక లాభం, ఆస్తులను ఎంత కాలం ఉంచుకున్నా (సెక్షన్ 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'బ్లాక్\u200cలోని ప్రతి ఆస్తీ దాని విలువ, ఖర్చుల కంటే తక్కువకు అమ్ముడైంది: తేడా స్వల్పకాలిక నష్టం, ఈ సంవత్సరం తరుగుదల లేదు (సెక్షన్ 74(3)).',
    'No gain or loss: the block ends':
        'లాభమూ లేదు, నష్టమూ లేదు: బ్లాక్ ముగిసింది',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'బ్లాక్\u200cలోని ప్రతి ఆస్తీ సరిగ్గా దాని విలువ, ఖర్చులకు సమానంగా అమ్ముడైంది, కాబట్టి ఈ సంవత్సరం తరుగుదల లేదు (సెక్షన్ 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27 లో తరుగుదలా లేదు, లాభమూ లేదు',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'అమ్మకం ధర బ్లాక్ విలువను పూర్తిగా తీసేసింది, కానీ బ్లాక్ విలువ, అమ్మకం ఖర్చులు కలిపిన దాన్ని దాటలేదు.',
    'Rate for this block':
        'ఈ బ్లాక్ రేటు',
    'Depreciation for 2026-27':
        '2026-27 తరుగుదల',
    'Written-down value on 31 March 2027':
        '31 మార్చి 2027 నాటి తరుగుదల తర్వాతి విలువ (WDV)',
    'Short-term capital gain':
        'స్వల్పకాలిక మూలధన లాభం',
    'Short-term capital loss':
        'స్వల్పకాలిక మూలధన నష్టం',
    'As you entered':
        'మీరు నమోదు చేసినట్లు',
    'First asset bought':
        'మొదట కొన్న ఆస్తి',
    'Second asset bought':
        'రెండో కొన్న ఆస్తి',
    'Less: sale price':
        'తీసివేత: అమ్మకం ధర',
    'Section 41(1)(c)':
        'సెక్షన్ 41(1)(c)',
    'Depreciation at the full rate':
        'పూర్తి రేటుతో తరుగుదల',
    'Depreciation at half the rate':
        'సగం రేటుతో తరుగుదల',
    'Less: selling expenses':
        'తీసివేత: అమ్మకం ఖర్చులు',
    'Section 74(2)(a)':
        'సెక్షన్ 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'తీసివేత: కొన్న ఆస్తులతో సహా బ్లాక్ విలువ',
    'Section 74(3)(a)':
        'సెక్షన్ 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'సెక్షన్ 74(2)(b), (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'తరుగుదల సంవత్సరపు వ్యాపార లాభం వరకే తీసుకోవచ్చు; మిగిలింది తర్వాతి సంవత్సరాలకు వెళ్తుంది (సెక్షన్ 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'బ్లాక్ సున్నా విలువతో కొనసాగుతుంది: ఈ రకం ఆస్తులు మళ్లీ కొన్నప్పుడే దానిపై మళ్లీ తరుగుదల వస్తుంది.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'తరుగుదల పొందిన ఆస్తుల బ్లాక్\u200cపై లాభం ఎప్పుడూ స్వల్పకాలికమే, ఆస్తులను ఎంత కాలం ఉంచుకున్నా, కాబట్టి దానికి దీర్ఘకాలిక రేటు లేదు (సెక్షన్ 74(2), (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'అమ్మకం ఖర్చులు బ్లాక్ విలువను తగ్గించవు; లాభం ఉన్నప్పుడే వాటిని లెక్కిస్తారు (సెక్షన్ 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 తరుగుదల: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 మార్చి 2027 నాటికి బ్లాక్ విలువ $1, వచ్చే సంవత్సరం ఇక్కడి నుంచే మొదలు.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'స్వల్పకాలిక మూలధన లాభం: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'స్వల్పకాలిక మూలధన నష్టం: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 రోజులు వాడకం: సగం రేటు'),
    ('^(\\d+) days in use: full rate$',
     '$1 రోజులు వాడకం: పూర్తి రేటు'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'అమ్మకం ధరను ముందు పూర్తి రేటు విలువ నుంచి, తర్వాత $1 రోజుల కంటే తక్కువ వాడిన ఆస్తుల నుంచి తీసివేశాం, రిటర్న్ తరుగుదల షెడ్యూల్\u200cలో జరుగుతూ వచ్చినట్లు.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
