"""te page te/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ప్రత్యామ్నాయ కనీస పన్ను (AMT) కాలిక్యులేటర్',
    title='ప్రత్యామ్నాయ కనీస పన్ను (AMT) కాలిక్యులేటర్: ఫర్మ్\u200cలు, LLPలు, ఇతరుల కోసం' + " | " + C.SITE_NAME,
    desc='సెక్షన్ 206(2) ప్రకారం 2026-27 ప్రత్యామ్నాయ కనీస పన్ను: సర్దుబాటు చేసిన మొత్తం ఆదాయం, సాధారణ పన్నుతో పోలిక, ముందుకు వెళ్లే క్రెడిట్.',
    blurb='లాభంపై మినహాయింపు తీసుకునే ఫర్మ్, LLP, సహకార సంఘం లేదా వ్యక్తి కోసం: ప్రత్యామ్నాయ కనీస పన్ను, అది సాధారణ పన్ను కంటే ఎక్కువా, ముందుకు వెళ్లే క్రెడిట్.',
    h1='ప్రత్యామ్నాయ కనీస పన్ను (AMT) కాలిక్యులేటర్',
    lede='లాభంపై మినహాయింపు తీసుకునే ఫర్మ్, LLP, సహకార సంఘం లేదా వ్యక్తి సర్దుబాటు చేసిన మొత్తం ఆదాయంలో కనీసం {rate} పన్ను కట్టాలి. సంవత్సరపు అంకెలు నమోదు చేసి, AMT మీ సాధారణ పన్ను కంటే ఎక్కువా, ఎంత క్రెడిట్ మిగులుతుందో చూడండి.'.format(**R),
    small='పన్ను సంవత్సరం 2026-27, నివాసి, ఆదాయమంతా సాధారణ రేట్లలో (ప్రత్యేక రేటు మూలధన లాభాలు లేవు), విదేశీ పన్ను క్రెడిట్ లేదు. సాధారణ పన్ను, AMT రెండింటిలోనూ సర్\u200cచార్జ్ (మార్జినల్ రిలీఫ్\u200cతో), సెస్ కలిపాం, రిటర్న్ ఫారాల్లో ఉన్నట్లే; చార్టర్డ్ అకౌంటెంట్\u200cతో నిర్ధారించుకోండి.' + ' ' + SHORT,
    secs=[
        ('ఇది ఎలా పనిచేస్తుంది', [
            'సర్దుబాటు చేసిన మొత్తం ఆదాయం: మొత్తం ఆదాయం, దానికి సెక్షన్లు 138 నుంచి 152 (149 కాదు) మినహాయింపులు కలిపి, సెక్షన్ 46 మినహాయింపులోంచి ఆ ఆస్తులకు వచ్చే తరుగుదల తీసివేసి (సెక్షన్ 206(2)(b)(i)).',
            'AMT: సర్దుబాటు చేసిన మొత్తం ఆదాయంలో {rate}; సహకార సంఘానికి {coop}, మార్చుకోగల విదేశీ కరెన్సీలో మాత్రమే సంపాదించే IFSC యూనిట్\u200cకు {ifsc}. సాధారణ పన్నులాగే సర్\u200cచార్జ్, సెస్ కలుస్తాయి.'.format(**R),
            'ఏది కడతారు: సాధారణ పన్ను AMT కంటే తక్కువైతే మీరు AMT కడతారు (సెక్షన్ 206(2)(a)).',
            'క్రెడిట్: సాధారణ పన్ను కంటే ఎక్కువ కట్టిన AMT క్రెడిట్ అవుతుంది. తర్వాతి ఏ సంవత్సరంలోనైనా సాధారణ పన్ను AMT కంటే ఎక్కువైనప్పుడు, ఆ తేడా వరకు సర్దుబాటు అవుతుంది, గరిష్ఠంగా {yrs} పన్ను సంవత్సరాలు. దీనిపై వడ్డీ రాదు.'.format(**R),
        ]),
        ('ఇది ఎవరికి వర్తించదు', [
            'సెక్షన్లు 138 నుంచి 152 (149 కాకుండా) లేదా సెక్షన్ 46 కింద ఏ మినహాయింపూ తీసుకోనివారు.',
            'కొత్త పన్ను విధానం (సెక్షన్ 202), సెక్షన్ 203 లేదా 204 రేటు ఎంచుకున్న సహకార సంఘం (ఈ కాలిక్యులేటర్ సంఘాన్ని సాధారణ రేట్లలో తీసుకుంటుంది).',
            'సర్దుబాటు చేసిన మొత్తం ఆదాయం {free} వరకు ఉన్న వ్యక్తి లేదా HUF.'.format(**R),
            'కంపెనీలు: వాటికి బదులుగా బుక్ ప్రాఫిట్\u200cపై కనీస ప్రత్యామ్నాయ పన్ను (MAT) ఉంటుంది (సెక్షన్ 206(1)).',
        ]),
        ('ప్రశ్నలు', [
            'LLP ఎందుకు AMT కడుతుంది? స్టార్టప్ మినహాయింపు (సెక్షన్ 140) తీసుకునే LLP సాధారణ పన్ను AMT కంటే చాలా తక్కువకు పడిపోవచ్చు. అప్పుడు అది AMT కడుతుంది, ఎక్కువ కట్టిన మొత్తం తర్వాత క్రెడిట్\u200cగా తిరిగి ఉపయోగపడుతుంది.',
            'రిపోర్ట్ కావాలా? అవును: గడువు తేదీకి ముందు Form No. 67 (రూల్ 138)లో అకౌంటెంట్ రిపోర్ట్ (సెక్షన్ 206(2)(j)).',
            'AMT వర్తించని సంవత్సరంలో పాత క్రెడిట్ వాడుకోవచ్చా? అవును, సాధారణ పన్నులోంచి AMT తీసేయగా మిగిలినంత వరకు (సెక్షన్ 206(2)(i)).',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'ఎవరు కడతారు',
    'You are':
        'మీరు',
    'An individual':
        'వ్యక్తి',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ఫర్మ్ లేదా LLP',
    'A co-operative society':
        'సహకార సంఘం',
    'Tax regime':
        'పన్ను విధానం',
    'Old regime':
        'పాత విధానం',
    'New regime':
        'కొత్త విధానం',
    'Individuals and HUFs only':
        'వ్యక్తులు, HUFలు మాత్రమే',
    'Age on 31 March 2027':
        '31 మార్చి 2027 నాటికి వయసు',
    'Individuals only':
        'వ్యక్తులు మాత్రమే',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        'మీరు మార్చుకోగల విదేశీ కరెన్సీలో మాత్రమే సంపాదించే IFSC యూనిటా?',
    'Tax year 2026-27':
        'పన్ను సంవత్సరం 2026-27',
    'Total income':
        'మొత్తం ఆదాయం',
    'After all deductions':
        'అన్ని మినహాయింపుల తర్వాత',
    'Deductions under sections 138 to 152':
        'సెక్షన్లు 138 నుంచి 152 కింద మినహాయింపులు',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'స్టార్టప్, మౌలిక సదుపాయాలు, లాభంపై ఇతర మినహాయింపులు (పాత 80-IA నుంచి 80RRB), సెక్షన్ 149 కాదు',
    'Section 46 deduction':
        'సెక్షన్ 46 మినహాయింపు',
    'Capital spending of a specified business (old 35AD)':
        'నిర్దిష్ట వ్యాపారపు మూలధన వ్యయం (పాత 35AD)',
    'Depreciation those assets would have got':
        'ఆ ఆస్తులకు వచ్చే తరుగుదల',
    'Under section 33':
        'సెక్షన్ 33 ప్రకారం',
    'AMT credit from earlier years':
        'గత సంవత్సరాల AMT క్రెడిట్',
    'AMT credit brought forward':
        'ముందుకు తెచ్చిన AMT క్రెడిట్',
    'Your alternate minimum tax':
        'మీ ప్రత్యామ్నాయ కనీస పన్ను',
    'Enter your total income and the deductions you claimed.':
        'మీ మొత్తం ఆదాయం, తీసుకున్న మినహాయింపులు నమోదు చేయండి.',
    'Firm, company or sole proprietor: tax compared':
        'ఫర్మ్, కంపెనీ లేదా ఏకైక యజమాని: పన్ను పోలిక',
    'Tax saved by the section 46 write-off':
        'సెక్షన్ 46 పూర్తి మినహాయింపుతో పన్ను ఆదా',
    'Work out your advance tax':
        'మీ ముందస్తు పన్ను లెక్కించండి',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'మీరు సెక్షన్లు 138 నుంచి 152 (149 కాకుండా) లేదా సెక్షన్ 46 కింద మినహాయింపు తీసుకుంటేనే AMT వర్తిస్తుంది (సెక్షన్ 206(2)(c)).',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'కొత్త పన్ను విధానంలో AMT వర్తించదు (సెక్షన్ 206(2)(d)(ii)).',
    'Adjusted total income':
        'సర్దుబాటు చేసిన మొత్తం ఆదాయం',
    'Regular tax':
        'సాధారణ పన్ను',
    'Tax payable':
        'కట్టాల్సిన పన్ను',
    'AMT credit made this year':
        'ఈ సంవత్సరం ఏర్పడిన AMT క్రెడిట్',
    'AMT credit set off this year':
        'ఈ సంవత్సరం సర్దుబాటు చేసిన AMT క్రెడిట్',
    'AMT credit carried forward':
        'ముందుకు తీసుకెళ్లే AMT క్రెడిట్',
    'As you entered':
        'మీరు నమోదు చేసినట్లు',
    'Add: deductions under sections 138 to 152':
        'కలపండి: సెక్షన్లు 138 నుంచి 152 మినహాయింపులు',
    'Section 206(2)(b)(i)(I)':
        'సెక్షన్ 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'కలపండి: సెక్షన్ 46 మినహాయింపు, తరుగుదల తీసివేసి',
    'Section 206(2)(b)(i)':
        'సెక్షన్ 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'సాధారణ పన్ను, సర్\u200cచార్జ్, సెస్\u200cతో',
    'On total income':
        'మొత్తం ఆదాయంపై',
    'AMT, with surcharge and cess':
        'AMT, సర్\u200cచార్జ్, సెస్\u200cతో',
    'Less: AMT credit set off':
        'తీసివేయండి: సర్దుబాటు చేసిన AMT క్రెడిట్',
    'Up to regular tax less AMT, section 206(2)(g)':
        'సాధారణ పన్నులోంచి AMT తీసేయగా మిగిలినంత వరకు, సెక్షన్ 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, సెక్షన్ 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'గడువు తేదీకి ముందు Form No. 67 (రూల్ 138)లో అకౌంటెంట్ రిపోర్ట్ కావాలి (సెక్షన్ 206(2)(j)).',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ఈ సంవత్సరం ఏ క్రెడిట్\u200cనూ సర్దుబాటు చేయలేరు: సాధారణ పన్ను AMT కంటే ఎక్కువ కాదు.',
    'Regular tax is worked out in the old regime, at slab rates.':
        'సాధారణ పన్నును పాత విధానంలో, స్లాబ్ రేట్లలో లెక్కించాం.',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT క్రెడిట్\u200cపై వడ్డీ రాదు (సెక్షన్ 206(2)(f)).',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'మీరు ప్రత్యామ్నాయ కనీస పన్ను కడతారు: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'మీరు సాధారణ పన్ను కడతారు: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ఇది మీ $2 సాధారణ పన్ను కంటే $1 ఎక్కువ. ఈ $3 తర్వాతి సంవత్సరాలకు క్రెడిట్, సాధారణ పన్ను AMT కంటే ఎక్కువైనప్పుడు, గరిష్ఠంగా $4 పన్ను సంవత్సరాలు.'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT వర్తించదు: మీ సర్దుబాటు చేసిన మొత్తం ఆదాయం $1 కంటే ఎక్కువ కాదు (సెక్షన్ 206(2)(d)(iii)).'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 సాధారణ పన్ను $2 AMT కంటే తక్కువ కాదు, కాబట్టి AMT కట్టనక్కర్లేదు.'),
    ('^AMT at ([\\d.]+%)$',
     '$1 రేటుతో AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'సర్దుబాటు చేసిన మొత్తం ఆదాయంలో $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
