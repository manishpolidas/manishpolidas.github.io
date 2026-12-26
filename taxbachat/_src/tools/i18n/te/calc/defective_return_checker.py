"""te page te/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='లోపభూయిష్ట రిటర్న్ (defective return) తనిఖీ',
    title='లోపభూయిష్ట రిటర్న్ తనిఖీ: సెక్షన్ 263(7), నియమం 166, ఎలా సరిదిద్దాలి' + " | " + C.SITE_NAME,
    desc='నియమం 166లోని నాలుగు లోపాలలో ఏది మీ రిటర్న్\u200cకు వర్తిస్తుందో, ఎలా సరిదిద్దాలో, నోటీసుకు జవాబిచ్చే 15 రోజులు, చెల్లని రిటర్న్ అంటే ఏమిటో.',
    blurb='లోపభూయిష్ట రిటర్న్ నోటీసు వచ్చిందా? నాలుగు షరతులలో ఏది వర్తిస్తుందో, ఎలా సరిదిద్దాలో, ఏ తేదీలోగా అనేది చూడండి.',
    h1='లోపభూయిష్ట రిటర్న్ (defective return) తనిఖీ',
    lede='మీ ఆదాయపు పన్ను రిటర్న్ లోపభూయిష్టంగా ఉందని నోటీసు వచ్చిందా, లేదా దాన్ని నివారించాలనుకుంటున్నారా? కొన్ని ప్రశ్నలకు జవాబివ్వండి. నియమం 166లో ఏ షరతు వర్తిస్తుందో, ఎలా సరిదిద్దాలో, నోటీసుకు జవాబిచ్చే చివరి తేదీ, సరిదిద్దకపోతే ఏమవుతుందో కనిపిస్తాయి.',
    small='పదిహేను రోజులు నోటీసు తేదీ తర్వాతి రోజు నుంచి లెక్కిస్తాం, సెలవు రోజున పడే చివరి రోజును వాయిదా వేయం. మీ తేదీని నోటీసే నిర్ణయిస్తుంది. ఇది మార్గదర్శి మాత్రమే, మీ రిటర్న్\u200cపై తీర్పు కాదు. ' + SHORT,
    secs=[
        ('నియమం 166లోని నాలుగు షరతులు', [
            'ఆదాయపు పన్ను నియమాలు, 2026లోని నియమం 166(1) ప్రకారం రిటర్న్ లోపభూయిష్టం అయ్యేది: (a) మీకు వర్తించే ఏదైనా భాగం, షెడ్యూల్ లేదా కాలమ్ ఖాళీగా ఉంటే, ప్రతి శీర్షిక కింది ఆదాయం, స్థూల మొత్తం ఆదాయం, మొత్తం ఆదాయం సహా; (b) ఖాతాలకు టాక్స్ ఆడిట్ అవసరమై (సెక్షన్ 63, పాత 44AB) ఆడిట్ నివేదిక రిటర్న్ కంటే ముందు దాఖలు కాకపోతే; (c) అప్\u200cడేటెడ్ రిటర్న్\u200cలో (సెక్షన్ 263(6)) సెక్షన్ 267 కింద చెల్లించిన పన్ను వివరాలు లేకపోతే; (d) ముందుకు తెచ్చిన MAT లేదా AMT క్రెడిట్ మీ తాజా రిటర్న్\u200cలో ముందుకు తీసుకెళ్లిన, అనుమతించిన క్రెడిట్\u200cతో సరిపోలకపోతే.',
            'కేంద్ర ప్రత్యక్ష పన్నుల బోర్డు కొందరికి ఏదైనా షరతును తొలగించవచ్చు లేదా మార్చవచ్చు (నియమం 166(2)). ఈ పేజీ అలాంటి నోటిఫికేషన్లను తనిఖీ చేయదు.',
        ]),
        ('సెక్షన్ 263(7) ఏం చెబుతుంది', [
            'అసెస్సింగ్ ఆఫీసర్ లోపాన్ని తెలిపి, సరిదిద్దడానికి నోటీసు తేదీ నుంచి పదిహేను రోజులు ఇవ్వవచ్చు, దరఖాస్తు చేస్తే ఇంకా సమయం (సెక్షన్ 263(7)(a), పాత 139(9)). సమయానికి సరిదిద్దకపోతే రిటర్న్ చెల్లనిదిగా, అసలు దాఖలు చేయనట్టుగా పరిగణిస్తారు (సెక్షన్ 263(7)(b)). మా అవగాహనలో అప్పుడు ఆలస్యమైన లేదా దాఖలు చేయని రిటర్న్\u200cపై వడ్డీ (సెక్షన్ 423, పాత 234A) పడవచ్చు, ఆ రిటర్న్\u200cలోని నష్టాన్ని ముందుకు తీసుకెళ్లలేరు (సెక్షన్ 121, పాత 80).',
            'ఆలస్యంగా కానీ అసెస్\u200cమెంట్ కంటే ముందు సరిదిద్దితే, ఆఫీసర్ ఆలస్యాన్ని మన్నించి రిటర్న్\u200cను చెల్లుబాటుగా పరిగణించవచ్చు (సెక్షన్ 263(7)(c)). పోర్టల్ e-Proceedings FAQ నోటీసు అందినప్పటి నుంచి 15 రోజులు అంటుంది; నోటీసులోని తేదీని పాటించి త్వరగా జవాబివ్వండి.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'మీ రిటర్న్',
    'Which return is it?':
        'ఇది ఏ రిటర్న్?',
    'Original, late or revised':
        'అసలు, ఆలస్యంగా వేసినది లేదా సవరించినది',
    'Updated return':
        'అప్\u200cడేటెడ్ రిటర్న్',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'అదనపు పన్నుతో సెక్షన్ 263(6) (పాత 139(8A)) కింద వేసే రిటర్నే అప్\u200cడేటెడ్ రిటర్న్',
    'Is any part of the return that applies to you left blank?':
        'మీకు వర్తించే రిటర్న్\u200cలోని ఏదైనా భాగం ఖాళీగా ఉండిపోయిందా?',
    'Not sure':
        'ఖచ్చితంగా తెలియదు',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ఏదైనా షెడ్యూల్, భాగం, స్టేట్\u200cమెంట్ లేదా కాలమ్, ప్రతి శీర్షిక కింది ఆదాయం, స్థూల మొత్తం ఆదాయం, మొత్తం ఆదాయం సహా',
    'Audit, tax paid and MAT credit':
        'ఆడిట్, చెల్లించిన పన్ను, MAT క్రెడిట్',
    'Do your accounts need a tax audit under section 63?':
        'మీ ఖాతాలకు సెక్షన్ 63 కింద టాక్స్ ఆడిట్ అవసరమా?',
    'Old section 44AB':
        'పాత సెక్షన్ 44AB',
    'Was the audit report filed before the return?':
        'ఆడిట్ నివేదిక రిటర్న్ కంటే ముందు దాఖలైందా?',
    'Only if your accounts are audited':
        'మీ ఖాతాలకు ఆడిట్ జరిగితే మాత్రమే',
    'Are the details of the tax you paid filled in?':
        'మీరు చెల్లించిన పన్ను వివరాలు రిటర్న్\u200cలో నింపారా?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'అప్\u200cడేటెడ్ రిటర్న్\u200cకు మాత్రమే: సెక్షన్ 267 (పాత 140B) కింద చెల్లించిన పన్ను, వడ్డీ, ఫీజు, అదనపు పన్ను',
    'Do you claim MAT or AMT credit brought forward?':
        'మీరు గత సంవత్సరాల MAT లేదా AMT క్రెడిట్ క్లెయిమ్ చేస్తున్నారా?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'గత సంవత్సరాల్లో చెల్లించిన కనీస ప్రత్యామ్నాయ పన్ను (MAT) లేదా ప్రత్యామ్నాయ కనీస పన్ను (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'అది మీ తాజా రిటర్న్\u200cలో ముందుకు తీసుకెళ్లిన, అనుమతించిన క్రెడిట్\u200cతో సరిపోతుందా?',
    'Only if you claim MAT or AMT credit':
        'MAT లేదా AMT క్రెడిట్ క్లెయిమ్ చేస్తే మాత్రమే',
    'The defect notice':
        'లోపం నోటీసు',
    'Date of the defect notice':
        'లోపం నోటీసు తేదీ',
    'Blank if you have not had one':
        'నోటీసు రాకపోతే ఖాళీగా ఉంచండి',
    'Check as on':
        'ఈ తేదీ నాటికి చూడండి',
    'Blank is today':
        'ఖాళీగా ఉంచితే ఈరోజు',
    'Answer the questions to see the result.':
        'ఫలితం చూడటానికి ప్రశ్నలకు జవాబివ్వండి.',
    'Check the dates.':
        'తేదీలను సరిచూడండి.',
    'Parts left blank (rule 166(1)(a))':
        'ఖాళీ భాగాలు (నియమం 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'రిటర్న్ తర్వాత ఆడిట్ నివేదిక (నియమం 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'చెల్లించిన పన్ను వివరాలు లేని అప్\u200cడేటెడ్ రిటర్న్ (నియమం 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT లేదా AMT క్రెడిట్ సరిపోలడం లేదు (నియమం 166(1)(d))',
    'Parts of the return left blank':
        'రిటర్న్\u200cలో ఖాళీగా ఉన్న భాగాలు',
    'Audit report not filed before the return':
        'ఆడిట్ నివేదిక రిటర్న్ కంటే ముందు దాఖలు కాలేదు',
    'Tax paid details missing in the updated return':
        'అప్\u200cడేటెడ్ రిటర్న్\u200cలో చెల్లించిన పన్ను వివరాలు లేవు',
    'MAT or AMT credit does not match':
        'MAT లేదా AMT క్రెడిట్ సరిపోలడం లేదు',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'ఫారంలో మీ ఆదాయానికి కనిపించే ప్రతి షెడ్యూల్, భాగం, కాలమ్ నింపండి, ప్రతి శీర్షిక కింది ఆదాయం, స్థూల మొత్తం ఆదాయం, మొత్తం ఆదాయం సహా. ఆ తర్వాత సరిదిద్దిన రిటర్న్ అప్\u200cలోడ్ చేయండి.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'ముందుగా మీ చార్టర్డ్ అకౌంటెంట్ చేత పోర్టల్\u200cలో టాక్స్ ఆడిట్ నివేదిక దాఖలు చేయించండి. ఆ తర్వాత సరిదిద్దిన రిటర్న్ అప్\u200cలోడ్ చేయండి, అది నివేదిక తర్వాత వచ్చేలా.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'అప్\u200cడేటెడ్ రిటర్న్\u200cలో పన్ను, వడ్డీ, ఫీజు, అదనపు పన్ను ప్రతి చలాన్\u200cను నమోదు చేయండి. ఇవి అప్\u200cడేటెడ్ రిటర్న్ వేయక ముందే చెల్లించాలి (సెక్షన్ 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'మీ తాజా రిటర్న్\u200cలో ముందుకు తీసుకెళ్లి, శాఖ చేసిన ఏ మార్పు తర్వాతైనా అనుమతించిన క్రెడిట్\u200cను మాత్రమే క్లెయిమ్ చేసి, మొత్తాన్ని సరిదిద్దండి.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'ఖచ్చితంగా తెలియదు: ఫారంలో మీ ఆదాయానికి కనిపించే ప్రతి షెడ్యూల్ చూసి, స్థూల మొత్తం ఆదాయం, మొత్తం ఆదాయం నింపారో లేదో సరిచూడండి.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'ఖచ్చితంగా తెలియదు: మీరు క్లెయిమ్ చేసే క్రెడిట్\u200cను తాజా రిటర్న్\u200cలో ముందుకు తీసుకెళ్లిన క్రెడిట్\u200cతో పోల్చండి, శాఖ చేసిన ఏ మార్పు తర్వాతైనా.',
    'Applies':
        'వర్తిస్తుంది',
    'Does not apply':
        'వర్తించదు',
    'Not relevant':
        'సంబంధం లేదు',
    'Last date to fix (15 days, section 263(7)(a))':
        'సరిదిద్దడానికి చివరి తేదీ (15 రోజులు, సెక్షన్ 263(7)(a))',
    'Days left':
        'మిగిలిన రోజులు',
    'Days late':
        'ఆలస్యమైన రోజులు',
    'If not fixed in time':
        'సమయానికి సరిదిద్దకపోతే',
    'Invalid return':
        'చెల్లని రిటర్న్',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'సవరించిన రిటర్న్ గడువు ఇంకా ఉంటే ఇప్పుడే దానితో సరిదిద్దండి, లేదా లోపం నోటీసు వచ్చిన పదిహేను రోజుల్లోగా (సెక్షన్ 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'నియమం 166(1)లోని నాలుగు షరతుల వల్ల మాత్రమే రిటర్న్ లోపభూయిష్టం అవుతుంది. కింద గుర్తించినవి సరిచూడండి.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'అయినా నోటీసు వస్తే, అందులోని లోపాన్ని చదివి రిటర్న్\u200cలో ఆ భాగాన్ని సరిచూడండి: నియమం 166(1)లో ఈ నాలుగు షరతులే ఉన్నాయి.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'సమయానికి లోపాన్ని సరిదిద్దకపోతే రిటర్న్ చెల్లనిదిగా, మీరు దాఖలు చేయనట్టుగా పరిగణిస్తారు (సెక్షన్ 263(7)(b)). మా అవగాహనలో అప్పుడు ఆలస్యమైన లేదా దాఖలు చేయని రిటర్న్\u200cపై వడ్డీ పడవచ్చు (సెక్షన్ 423), ఆ రిటర్న్\u200cలోని నష్టాన్ని ముందుకు తీసుకెళ్లలేరు (సెక్షన్ 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'పదిహేను రోజుల తర్వాత కానీ అసెస్\u200cమెంట్ కంటే ముందు సరిదిద్దితే, అసెస్సింగ్ ఆఫీసర్ ఆలస్యాన్ని మన్నించవచ్చు (సెక్షన్ 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'పదిహేను రోజులను నోటీసు తేదీ తర్వాతి రోజు నుంచి లెక్కించాం. పోర్టల్ FAQ నోటీసు అందిన రోజు నుంచి లెక్కిస్తుంది: మీ నోటీసులోని తేదీని పాటించండి, అవసరమైతే గడువు ముగియక ముందే ఎక్కువ సమయం అడగండి.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'బోర్డు కొందరికి ఏదైనా షరతును తొలగించవచ్చు లేదా మార్చవచ్చు (నియమం 166(2)). ఈ పేజీ అలాంటి నోటిఫికేషన్లను తనిఖీ చేయదు.',
    'How to answer the notice':
        'నోటీసుకు ఎలా జవాబివ్వాలి',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ఇ-ఫైలింగ్ పోర్టల్\u200cలో: Pending Actions, తర్వాత e-Proceedings, తర్వాత View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree ఎంచుకుని సరిదిద్దిన రిటర్న్ అప్\u200cలోడ్ చేయండి, లేదా Disagree ఎంచుకుని రిటర్న్ ఎందుకు లోపభూయిష్టం కాదో రాయండి.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID దాచుకోండి, సరిదిద్దిన రిటర్న్\u200cను ఇ-వెరిఫై చేయండి.',
    'Value':
        'విలువ',
    'Notice explainer':
        'నోటీసు వివరణ',
    'Revised return checker':
        'సవరించిన రిటర్న్ తనిఖీ',
    'Tax audit checker':
        'టాక్స్ ఆడిట్ తనిఖీ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'మీ రిటర్న్ $1లోపభూయిష్టంగా$2 కనిపిస్తోంది'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'మీ రిటర్న్ $3 అంశాల్లో $1లోపభూయిష్టంగా$2 కనిపిస్తోంది'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     '$1ఖచ్చితంగా తెలియని$2 భాగాలను సరిచూడండి'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'నాలుగు షరతుల్లో ఏదీ $1వర్తించదు$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1లోగా సరిదిద్దండి: ఇ-ఫైలింగ్ పోర్టల్\u200cలో సరిదిద్దిన రిటర్న్\u200cతో నోటీసుకు జవాబివ్వండి.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'పదిహేను రోజులు $1న ముగిశాయి. అయినా సరిదిద్దండి: అసెస్\u200cమెంట్ కంటే ముందు అసెస్సింగ్ ఆఫీసర్ రిటర్న్\u200cను చెల్లుబాటుగా పరిగణించవచ్చు (సెక్షన్ 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 రోజులు'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
