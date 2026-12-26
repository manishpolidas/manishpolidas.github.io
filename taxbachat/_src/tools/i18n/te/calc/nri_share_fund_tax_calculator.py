"""te page te/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' లక్షలు')

PAGE = dict(
    name='షేర్లు, మ్యూచువల్ ఫండ్లపై NRI పన్ను',
    title='భారతీయ షేర్లు, మ్యూచువల్ ఫండ్లపై NRI పన్ను: పన్ను, TDS, రీఫండ్' + " | " + C.SITE_NAME,
    desc='NRIగా భారతీయ షేర్లు లేదా మ్యూచువల్ ఫండ్లు అమ్మారా? నాన్-రెసిడెంట్\u200cగా పన్ను, ప్రాథమిక మినహాయింపు లేదా రిబేట్ ఎందుకు ఉండదో, TDS రీఫండ్ లేదా మిగిలిన పన్ను చూడండి.',
    blurb='భారతీయ షేర్లు, మ్యూచువల్ ఫండ్ల లాభాలపై నాన్-రెసిడెంట్ పన్ను, లాభాలపై ప్రాథమిక మినహాయింపు, రిబేట్ లేకుండా, TDSతో పోల్చి: మీ రీఫండ్ లేదా కట్టాల్సిన పన్ను.',
    h1='భారతీయ షేర్లు, మ్యూచువల్ ఫండ్లపై NRI పన్ను: పన్ను, TDS, రీఫండ్',
    lede='ఏడాది పొడవునా మీరు నాన్-రెసిడెంట్ (non-resident)గా ఉండి భారతీయ షేర్లు లేదా మ్యూచువల్ ఫండ్ యూనిట్లు అమ్మితే, రకం వారీగా మీ లాభాలు, ఇతర భారతీయ ఆదాయం, TDS నమోదు చేయండి. నాన్-రెసిడెంట్\u200cగా పన్ను, అదే ఆదాయం ఉన్న రెసిడెంట్ పన్ను, రీఫండ్ వస్తుందా లేక పన్ను మిగిలి ఉందా అనేది మీకు కనిపిస్తుంది.',
    small=('పన్ను సంవత్సరం {ty}, ఏడాదంతా నాన్-రెసిడెంట్\u200cగా ఉన్న వ్యక్తి, లాభాలు ఇప్పటికే రూపాయల్లో లెక్కించినవి, పన్ను ఒప్పందం (treaty) ఉపశమనం లేదు. సర్\u200cఛార్జ్ (surcharge), 4% సెస్ (cess) కలిపి ఉన్నాయి. రెసిడెంట్ అంకె 60 ఏళ్ల లోపు రెసిడెంట్\u200cది.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('నాన్-రెసిడెంట్\u200cకు పన్ను ఎలా లెక్కిస్తారు', [
            ('రేట్లు రెసిడెంట్\u200cకు ఉన్నవే: లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై స్వల్పకాలిక లాభం {st} (సెక్షన్ 196); దీర్ఘకాలిక లాభంలో ఏడాదికి {ex} దాటిన భాగంపై {lt} (సెక్షన్ 198); ఇతర దీర్ఘకాలిక లాభాలు {lt} (సెక్షన్ 197); మిగతా స్వల్పకాలిక లాభాలు స్లాబ్ రేట్లపై.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'లాభాలపై ప్రాథమిక మినహాయింపు లేదు: సెక్షన్లు 196(2), 197(2), 198(3) వాడని ప్రాథమిక మినహాయింపు పరిమితితో ఈ లాభాలను తగ్గించే వీలును “రెసిడెంట్ వ్యక్తి లేదా హిందూ అవిభక్త కుటుంబం”కు మాత్రమే ఇస్తాయి.',
            'రిబేట్ లేదు: సెక్షన్ 156 “భారతదేశంలో రెసిడెంట్ అయిన వ్యక్తి” కోసం, కాబట్టి నాన్-రెసిడెంట్\u200cకు ఏ విధానంలోనూ ఇది రాదు.',
            'పెద్ద ఆదాయాలపై సర్\u200cఛార్జ్ (surcharge), ఈ లాభాలపై ఎప్పుడూ 15% మించదు, తర్వాత 4% ఆరోగ్య, విద్యా సెస్ (cess).',
            'TDS పన్ను నుంచి తీసివేస్తారు. మీ పన్ను కంటే ఎక్కువ TDS కట్ అయితే, అదనపు మొత్తం రిటర్న్ (ITR-2) దాఖలు చేసినప్పుడే తిరిగి వస్తుంది.',
        ]),
        ('నాన్-రెసిడెంట్\u200cపై TDS', [
            ('ఆర్థిక చట్టం, 2026, మొదటి షెడ్యూల్, భాగం II: సెక్షన్ 196 స్వల్పకాలిక లాభాలపై {st}, దీర్ఘకాలిక లాభాలపై {lt} (సెక్షన్ 198 లాభాలపై {ex} దాటిన భాగానికే), NRO వడ్డీ వంటి ఇతర ఆదాయంపై {top}, దానికి సర్\u200cఛార్జ్, సెస్.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'ప్రతి చెల్లింపుదారు తన చెల్లింపులపైనే TDS లెక్కిస్తారు, కాబట్టి Form 168 (పాత Form 26AS)లో మొత్తం మీ ఏడాది పన్నుకు భిన్నంగా ఉండొచ్చు.',
        ]),
        ('ఈ పేజీ ఏం చేయదు', [
            'ఇది ప్రతి లాభాన్ని విడిగా లెక్కించదు: షేర్ లేదా మ్యూచువల్ ఫండ్ కాలిక్యులేటర్, లేదా మీ బ్రోకర్ స్టేట్\u200cమెంట్ వాడి, ఇక్కడ మొత్తాలు నమోదు చేయండి.',
            'ఇది లాభాలను విదేశీ కరెన్సీలోకి మార్చదు. నాన్-రెసిడెంట్\u200cకు భారతీయ కంపెనీ షేర్లపై లాభం, లిస్టెడ్ ఈక్విటీ షేర్లు తప్ప, కొనడానికి వాడిన విదేశీ కరెన్సీలోనే లెక్కిస్తారు (సెక్షన్ 72(6)). దాని కోసం ఒక కాలిక్యులేటర్ రాబోతోంది.',
            'ఇది పన్ను ఒప్పందాన్ని (treaty) వర్తింపజేయదు; మీ దేశంతో ఒప్పందం కొన్ని లాభాలపై పన్ను తగ్గించవచ్చు.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ఈ సంవత్సరానికి మీ పన్ను విధానం',
    'Non-residents can choose either. The new regime is the default':
        'నాన్-రెసిడెంట్లు ఏదైనా ఎంచుకోవచ్చు. కొత్త విధానం డిఫాల్ట్',
    'Your gains in the year, after costs':
        'ఏడాదిలో మీ లాభాలు, ఖర్చులు తీసేసి',
    'Short-term gains: listed shares and equity funds':
        'స్వల్పకాలిక లాభాలు: లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లు',
    'Long-term gains: listed shares and equity funds':
        'దీర్ఘకాలిక లాభాలు: లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లు',
    'Short-term gains taxed at slab rates':
        'స్లాబ్ రేట్లపై పన్ను పడే స్వల్పకాలిక లాభాలు',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'నష్టాన్ని మైనస్ గుర్తుతో నమోదు చేయండి. లాభాలను మీ బ్రోకర్ లేదా ఫండ్ హౌస్ మూలధన లాభాల స్టేట్\u200cమెంట్ నుంచి తీసుకోండి.',
    'Your other Indian income and TDS':
        'మీ ఇతర భారతీయ ఆదాయం, TDS',
    'Other Indian income':
        'ఇతర భారతీయ ఆదాయం',
    'TDS deducted in the year':
        'ఏడాదిలో కట్ అయిన TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'మొత్తం, Form 168 (పాత Form 26AS) లేదా మీ AIS నుంచి',
    'Advance or self-assessment tax paid':
        'కట్టిన ముందస్తు పన్ను లేదా స్వీయ-అంచనా పన్ను',
    'Losses from earlier years':
        'గత సంవత్సరాల నష్టాలు',
    'Short-term loss brought forward':
        'ముందుకు తెచ్చిన స్వల్పకాలిక నష్టం',
    'Long-term loss brought forward':
        'ముందుకు తెచ్చిన దీర్ఘకాలిక నష్టం',
    'Enter your gains to see the tax and the refund.':
        'పన్ను, రీఫండ్ చూడటానికి మీ లాభాలు నమోదు చేయండి.',
    'Your tax and TDS':
        'మీ పన్ను, TDS',
    'Work out the gain on each share sale':
        'ప్రతి షేర్ అమ్మకంపై లాభం లెక్కించండి',
    'Work out the gain on each fund redemption':
        'ప్రతి ఫండ్ రిడెంప్షన్\u200cపై లాభం లెక్కించండి',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'రీఫండ్ లేదా మిగిలిన పన్ను చూడటానికి Form 168 (పాత Form 26AS) లేదా AIS నుంచి TDS నమోదు చేయండి.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>మీ TDS మీ పన్నుకు సరిగ్గా సమానం</em>',
    'Your TDS covers your tax exactly':
        'మీ TDS మీ పన్నుకు సరిగ్గా సమానం',
    'Short-term gains, listed shares and equity funds':
        'స్వల్పకాలిక లాభాలు, లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లు',
    'Short-term gains at slab rates':
        'స్లాబ్ రేట్ల స్వల్పకాలిక లాభాలు',
    'Long-term gains, listed shares and equity funds':
        'దీర్ఘకాలిక లాభాలు, లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లు',
    'Of which tax-free':
        'అందులో పన్ను లేనిది',
    'Tax as a non-resident':
        'నాన్-రెసిడెంట్\u200cగా పన్ను',
    'TDS and tax paid':
        'TDS, కట్టిన పన్ను',
    'Balance to pay':
        'కట్టాల్సిన మిగతా',
    'A resident with the same income would pay':
        'అదే ఆదాయం ఉన్న రెసిడెంట్ కట్టే పన్ను',
    'TDS on these gains at the Part II rates (estimate)':
        'భాగం II రేట్లలో ఈ లాభాలపై TDS (అంచనా)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'రీఫండ్ రిటర్న్ ద్వారానే వస్తుంది: ఆ ఏడాది ITR-2 దాఖలు చేసి, TDS అంతా Form 168 (పాత Form 26AS)లో కనిపిస్తుందో లేదో చూసుకోండి.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'మిగిలిన పన్నును రిటర్న్ దాఖలుకు ముందు స్వీయ-అంచనా పన్నుగా, లేదా ఏడాదిలో ముందస్తు పన్నుగా కట్టండి: ఆలస్యంగా కట్టిన పన్నుపై వడ్డీ పడవచ్చు.',
    'Losses set off':
        'నష్టాల సర్దుబాటు',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'స్వల్పకాలిక నష్టం ఏ లాభం నుంచైనా తగ్గుతుంది, దీర్ఘకాలిక నష్టం దీర్ఘకాలిక లాభాల నుంచే',
    'Other Indian income and short-term gains at slab rates':
        'ఇతర భారతీయ ఆదాయం, స్లాబ్ రేట్ల స్వల్పకాలిక లాభాలు',
    'No rebate for a non-resident':
        'నాన్-రెసిడెంట్\u200cకు రిబేట్ లేదు',
    'Tax-free long-term gains':
        'పన్ను లేని దీర్ఘకాలిక లాభాలు',
    'Tax at special rates':
        'ప్రత్యేక రేట్లపై పన్ను',
    'On a larger income, capped on these gains':
        'పెద్ద ఆదాయంపై, ఈ లాభాలపై పరిమితితో',
    'Health and education cess':
        'ఆరోగ్య, విద్యా సెస్ (cess)',
    'On the tax and surcharge':
        'పన్ను, సర్\u200cఛార్జ్\u200cపై',
    'Less TDS and tax paid':
        'తీసివేయండి: TDS, కట్టిన పన్ను',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'లాభాలను మీరు నమోదు చేసినట్లే రూపాయల్లో తీసుకుంటారు. భారతీయ కంపెనీ షేర్లపై నాన్-రెసిడెంట్ లాభం, లిస్టెడ్ ఈక్విటీ షేర్లు తప్ప, ముందు కొనడానికి వాడిన విదేశీ కరెన్సీలో లెక్కిస్తారు (సెక్షన్ 72(6)); దాని కోసం ఒక కాలిక్యులేటర్ రాబోతోంది.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 నెలలు లేదా తక్కువ ఉంచినవి, అమ్మకంపై STT కట్టినవి. పన్ను $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 నెలలకు మించి ఉంచినవి, STT కట్టినవి. $3 దాటిన భాగంపై $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'అన్\u200cలిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లు కాని ఇతర ఫండ్లు, $1 నెలలకు మించి ఉంచినవి. పన్ను $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 నెలలు లేదా తక్కువ ఉంచిన అన్\u200cలిస్టెడ్ షేర్లు, $2 నుంచి కొన్న డెట్ ఫండ్లు'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO వడ్డీ, $1 తగ్గింపు తర్వాత అద్దె, డివిడెండ్లు'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'నాన్-రెసిడెంట్\u200cగా మీ పన్ను: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'రావాల్సిన TDS రీఫండ్: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ఇంకా కట్టాల్సిన పన్ను: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'నాన్-రెసిడెంట్\u200cగా పన్ను: $1. TDS, కట్టిన పన్ను: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'లాభాలపై ప్రాథమిక మినహాయింపు లేదు: అదే ఆదాయం ఉన్న రెసిడెంట్\u200cకు ఈ లాభాల నుంచి $1 వాడని ప్రాథమిక మినహాయింపు తగ్గేది (సెక్షన్లు 196(2), 197(2), 198(3) “రెసిడెంట్ వ్యక్తి లేదా హిందూ అవిభక్త కుటుంబం”కు మాత్రమే).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'రిబేట్ లేదు: రెసిడెంట్\u200cకు సెక్షన్ 156 కింద $1 తగ్గేది, ఇది “భారతదేశంలో రెసిడెంట్ అయిన వ్యక్తి”కి మాత్రమే.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'భాగం II రేట్లలో బ్రోకర్ లేదా ఫండ్ హౌస్ ఈ లాభాలపై సాధారణంగా సుమారు $1 TDS కట్ చేస్తారు. నిజంగా ఎంత కట్ అయిందో Form 168 (పాత Form 26AS)లో కనిపిస్తుంది.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'మిగిలిన నష్టం: $1, గడువు తేదీలోగా రిటర్న్ దాఖలు చేస్తే ముందుకు తీసుకెళ్లవచ్చు.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై దీర్ఘకాలిక లాభాల్లో మొదటి $1 (సెక్షన్ 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'స్వల్పకాలిక లాభాలు $1, దీర్ఘకాలిక $2, వాటిపై ప్రాథమిక మినహాయింపు తగ్గించకుండా'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 కోసం భారతీయ షేర్లు, ఫండ్లపై నాన్-రెసిడెంట్\u200cగా నా పన్ను: $2. TDS, కట్టిన పన్ను: $3.'),
]
