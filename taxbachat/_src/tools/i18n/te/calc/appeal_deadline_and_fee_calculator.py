"""te page te/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='అప్పీలు చివరి తేదీ, ఫీజు',
    title='ఆదాయపు పన్ను అప్పీలు చివరి తేదీ, ఫీజు: కమిషనర్ (అప్పీల్స్), ట్రైబ్యునల్' + " | " + C.SITE_NAME,
    desc='ఆదాయపు పన్ను ఉత్తర్వుపై అప్పీలుకు చివరి తేదీ, ఫీజు, ఫారం (Form 35 / 99 లేదా Form 36 / 115), ముందు కట్టాల్సిన పన్ను, సెక్షన్లు 358, 362 ప్రకారం.',
    blurb='ఆదాయపు పన్ను ఉత్తర్వుపై అప్పీలుకు చివరి తేదీ, ఫీజు, ఫారం, అప్పీలుకు ముందు కట్టాల్సిన పన్ను.',
    h1='అప్పీలు చివరి తేదీ, ఫీజు',
    lede='పన్ను నిర్ధారణ, జరిమానా లేదా మరో ఉత్తర్వు తప్పని అనిపిస్తోందా? అది మీకు అందిన తేదీ నమోదు చేయండి. అప్పీలు చివరి తేదీ, ఫీజు, ఫారం, మొదటి అప్పీలుకు ముందు కట్టాల్సిన పన్ను, సవరణ (rectification) సులువా అన్నది కనిపిస్తుంది.',
    small='ముప్పై రోజులు ఉత్తర్వు అందిన మరుసటి రోజు నుంచి లెక్కిస్తాం, సాధారణంగా చేసినట్లే; సెలవు రోజున పడే చివరి రోజును జరపం. ఇది గడువుల గైడ్, మీ కేసుపై తీర్పు కాదు. ' + SHORT,
    secs=[
        ('గడువు, ఫీజు, ఫారం', [
            'మొదటి అప్పీలు: కమిషనర్ (అప్పీల్స్) లేదా జాయింట్ కమిషనర్ (అప్పీల్స్)కు Form 35 / 99 (రూల్ 167), ఇ-ఫైలింగ్ పోర్టల్\u200cలో, డిమాండ్ నోటీసు లేదా ఉత్తర్వు అందిన 30 రోజుల్లో (ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 358(3); పాత 249). ఫీజు (సెక్షన్ 358(2)): మొత్తం ఆదాయం ₹1,00,000 వరకు ₹250, ₹2,00,000 వరకు ₹500, ఆపై ₹1,000; మొత్తం ఆదాయం గురించి కాకపోతే ₹250.',
            'అప్పిలేట్ ట్రైబ్యునల్: Form 36 / 115 (రూల్ 193), ఉత్తర్వు అందిన నెల చివరి నుంచి రెండు నెలల్లో (సెక్షన్ 362(3); పాత 253). ఫీజు (సెక్షన్ 362(6)): ₹500, ₹1,500, లేదా నిర్ధారిత ఆదాయంలో 1%, గరిష్ఠం ₹10,000; ఇతర సందర్భాల్లో ₹500. ఆలస్యపు అప్పీలు తగిన కారణంతోనే అంగీకరిస్తారు (సెక్షన్ 358(5), 362(5)).',
        ]),
        ('ముందుగా పన్ను కట్టండి, మినహాయింపు దరఖాస్తు', [
            'మీ రిటర్న్ ఆదాయంపై పన్ను కట్టినప్పుడే మొదటి అప్పీలు అంగీకరిస్తారు (సెక్షన్ 358(6)(a)); రిటర్న్ లేకపోతే బాకీ ముందస్తు పన్నుకు సమానమైన మొత్తం, దీనికి కమిషనర్ (అప్పీల్స్) మినహాయింపు ఇవ్వవచ్చు (సెక్షన్ 358(7)).',
            'సెక్షన్ 440 కింద అప్పీలుకు బదులు జరిమానా మినహాయింపు కోరవచ్చు (ఆర్థిక చట్టం, 2026 సెక్షన్ 440ను మార్చింది). తిరస్కరిస్తే దరఖాస్తు నుంచి తిరస్కరణ వరకు రోజులు ముప్పై రోజుల్లో లెక్కించరు (సెక్షన్ 358(4)); ఆమోదిస్తే అప్పీలు చేయలేరు. ఈ నిర్ణయం చార్టర్డ్ అకౌంటెంట్\u200cతో కలిసి తీసుకోండి.',
        ]),
        ('సవరణా, అప్పీలా?', [
            'సవరణ (rectification) (సెక్షన్ 287, పాత 154) రికార్డులో స్పష్టమైన తప్పును సరిచేస్తుంది, ఉదా. వదిలేసిన TDS క్రెడిట్. ఫీజు లేదు; ఉత్తర్వు జారీ అయిన ఆర్థిక సంవత్సరం చివరి నుంచి నాలుగు సంవత్సరాల వరకు కోరవచ్చు (సెక్షన్ 287(8)).',
            'అప్పీలు అభిప్రాయభేదం కోసం. మా అవగాహనలో సవరణ కోరితే అప్పీలు గడువు ఆగదు, కాబట్టి అవసరమైతే సమయానికి అప్పీలు కూడా చేయండి.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ఉత్తర్వు',
    'Where does the appeal go?':
        'అప్పీలు ఎక్కడికి వెళ్తుంది?',
    'Commissioner (Appeals)':
        'కమిషనర్ (అప్పీల్స్)',
    'Appellate Tribunal':
        'అప్పిలేట్ ట్రైబ్యునల్',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'అసెస్సింగ్ ఆఫీసర్ ఉత్తర్వుపై మొదటి అప్పీలు కమిషనర్ (అప్పీల్స్) లేదా జాయింట్ కమిషనర్ (అప్పీల్స్) వద్దకు వెళ్తుంది. వారి ఉత్తర్వుపై అప్పీలు అప్పిలేట్ ట్రైబ్యునల్\u200cకు వెళ్తుంది.',
    'What is the order?':
        'ఉత్తర్వు ఏ రకమైనది?',
    'Assessment or reassessment':
        'పన్ను నిర్ధారణ లేదా పునర్నిర్ధారణ',
    'Penalty order':
        'జరిమానా ఉత్తర్వు',
    'Intimation that changed your return':
        'మీ రిటర్న్\u200cను మార్చిన సమాచారం',
    'Rectification order':
        'సవరణ (rectification) ఉత్తర్వు',
    'TDS or TCS order':
        'TDS లేదా TCS ఉత్తర్వు',
    'Other order':
        'ఇతర ఉత్తర్వు',
    'Used for an appeal to the Commissioner (Appeals)':
        'కమిషనర్ (అప్పీల్స్)కు అప్పీలు కోసం వాడతారు',
    'Date you received it':
        'మీకు అందిన తేదీ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'నిర్ధారణ లేదా జరిమానాకు, డిమాండ్ నోటీసు (notice of demand) అందిన తేదీ; ఇతర ఉత్తర్వుకు, ఉత్తర్వు అందిన తేదీ',
    'Check as on':
        'ఈ తేదీ నాటికి చూడండి',
    'Blank is today':
        'ఖాళీగా ఉంచితే ఈరోజు',
    'Fee':
        'ఫీజు',
    'Total income in the order':
        'ఉత్తర్వులో మొత్తం ఆదాయం',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'అసెస్సింగ్ ఆఫీసర్ లెక్కించినట్లు. అప్పీలు మొత్తం ఆదాయం గురించి కాకపోతే ఖాళీగా ఉంచండి',
    'Tax to pay before a first appeal':
        'మొదటి అప్పీలుకు ముందు కట్టాల్సిన పన్ను',
    'Did you file a return for that year?':
        'ఆ సంవత్సరం రిటర్న్ దాఖలు చేశారా?',
    'Tax due on the income in your return':
        'మీ రిటర్న్\u200cలోని ఆదాయంపై చెల్లించాల్సిన పన్ను',
    'Tax on the income you returned, before TDS and other payments':
        'మీరు చూపిన ఆదాయంపై పన్ను, TDS మరియు ఇతర చెల్లింపులకు ముందు',
    'Tax already paid for that year':
        'ఆ సంవత్సరానికి ఇప్పటికే కట్టిన పన్ను',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, ముందస్తు పన్ను మరియు స్వీయ నిర్ధారణ పన్ను',
    'Waiver application (section 440)':
        'మినహాయింపు దరఖాస్తు (సెక్షన్ 440)',
    'Date you applied for the waiver':
        'మినహాయింపు కోసం దరఖాస్తు చేసిన తేదీ',
    'Date the rejection reached you':
        'తిరస్కరణ అందిన తేదీ',
    'Blank if there is no decision yet':
        'ఇంకా నిర్ణయం రాకపోతే ఖాళీగా ఉంచండి',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'అసెస్సింగ్ ఆఫీసర్\u200cను జరిమానా మినహాయింపు కోరితే మాత్రమే',
    'Your appeal':
        'మీ అప్పీలు',
    'Enter the date you received the order.':
        'ఉత్తర్వు అందిన తేదీ నమోదు చేయండి.',
    'Check the dates.':
        'తేదీలను సరిచూడండి.',
    'Enter the date you applied for the waiver as well.':
        'మినహాయింపు దరఖాస్తు తేదీ కూడా నమోదు చేయండి.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'తేదీలను సరిచూడండి: మినహాయింపు దరఖాస్తు ఉత్తర్వు తర్వాత, తిరస్కరణ దరఖాస్తు తర్వాత వస్తాయి.',
    'Amounts can’t be below zero.':
        'మొత్తాలు సున్నా కంటే తక్కువ ఉండకూడదు.',
    'Appeal not about total income':
        'అప్పీలు మొత్తం ఆదాయం గురించి కాదు',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'మీ మినహాయింపు దరఖాస్తు ముప్పై రోజులు ముగిసిన తర్వాత చేశారు, కాబట్టి ఏ సమయమూ మినహాయించబడదు.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'సెక్షన్ 440 మినహాయింపు దరఖాస్తు నిర్ధారణ లేదా జరిమానా ఉత్తర్వుకే సమయాన్ని ఆపుతుంది, కాబట్టి దాని తేదీలు ఇక్కడ తీసుకోలేదు.',
    'Time paused while your waiver application is pending':
        'మినహాయింపు దరఖాస్తు పెండింగ్\u200cలో ఉన్నంత వరకు సమయం ఆగి ఉంది',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'దరఖాస్తు తిరస్కరిస్తే, తిరస్కరణ అందిన మరుసటి రోజు నుంచి మిగిలిన రోజులు మళ్లీ లెక్కిస్తారు (సెక్షన్ 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ఇ-ఫైలింగ్ పోర్టల్\u200cలో కమిషనర్ (అప్పీల్స్)కు Form 35 / 99 దాఖలు చేయండి.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'అప్పిలేట్ ట్రైబ్యునల్\u200cకు Form 36 / 115 దాఖలు చేయండి.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ఆలస్యాన్ని మన్నించమనే విన్నపంతో ఇప్పటికీ అప్పీలు చేయవచ్చు. తగిన కారణం ఉంటేనే అంగీకరిస్తారు (సెక్షన్ 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ఆలస్యాన్ని మన్నించమనే విన్నపంతో ఇప్పటికీ అప్పీలు చేయవచ్చు. తగిన కారణం ఉంటేనే అంగీకరిస్తారు (సెక్షన్ 362(5)).',
    'Appeal to':
        'అప్పీలు ఎవరికి',
    'Form':
        'ఫారం',
    'Time limit':
        'గడువు',
    '30 days, section 358(3)':
        '30 రోజులు, సెక్షన్ 358(3)',
    'Two months, section 362(3)':
        'రెండు నెలలు, సెక్షన్ 362(3)',
    'Days left once the rejection reaches you':
        'తిరస్కరణ అందాక మిగిలే రోజులు',
    'Last date':
        'చివరి తేదీ',
    'Days left':
        'మిగిలిన రోజులు',
    'Days late':
        'ఆలస్యమైన రోజులు',
    'Waiver application days left out (section 358(4))':
        'మినహాయింపు దరఖాస్తు వల్ల లెక్కించని రోజులు (సెక్షన్ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'మినహాయింపు దరఖాస్తు చివరి తేదీ (సెక్షన్ 440(2))',
    'Appeal fee':
        'అప్పీలు ఫీజు',
    'Pay before filing (section 358(6))':
        'అప్పీలుకు ముందు కట్టండి (సెక్షన్ 358(6))',
    'Advance tax due':
        'బాకీ ముందస్తు పన్ను',
    'Rectification open until (section 287(8))':
        'సవరణ ఈ తేదీ వరకు అవకాశం (సెక్షన్ 287(8))',
    'Form 35 / 99':
        'ఫారం 35 / 99',
    'Form 36 / 115':
        'ఫారం 36 / 115',
    'As you entered':
        'మీరు నమోదు చేసినట్లు',
    'Less tax already paid':
        'తీసివేత: ఇప్పటికే కట్టిన పన్ను',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, ముందస్తు మరియు స్వీయ నిర్ధారణ పన్ను',
    'Pay before filing':
        'అప్పీలుకు ముందు కట్టండి',
    'Not less than zero':
        'సున్నా కంటే తక్కువ కాదు',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'మీరు రిటర్న్ దాఖలు చేయలేదు, కాబట్టి అప్పీలుకు ముందు ఆ సంవత్సరం బాకీ ముందస్తు పన్నుకు సమానమైన మొత్తం కట్టండి, లేదా కమిషనర్ (అప్పీల్స్)ను మినహాయింపు కోరండి (సెక్షన్ 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'సవరణ రికార్డులో స్పష్టంగా కనిపించే తప్పుకు; నాలుగు సంవత్సరాలు ఉత్తర్వు జారీ అయిన ఆర్థిక సంవత్సరం చివరి నుంచి లెక్కిస్తారు: పై తేదీ దాన్ని ఉత్తర్వు అందిన సంవత్సరంగా తీసుకుంది.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ముప్పై రోజులు లేదా రెండు నెలలు ఉత్తర్వు అందిన మరుసటి రోజు నుంచి లెక్కించాం. చివరి రోజు ఆదివారం లేదా సెలవు అయితే, దానికి ముందే అప్పీలు చేయండి.',
    'Before you file':
        'అప్పీలు చేసే ముందు',
    'Keep the order, the notice of demand and the date each reached you.':
        'ఉత్తర్వు, డిమాండ్ నోటీసు, ఒక్కొక్కటి అందిన తేదీ భద్రంగా ఉంచండి.',
    'Pay the tax on your own return first, and keep the challan.':
        'ముందుగా మీ రిటర్న్ పన్ను కట్టి, చలాన్ ఉంచుకోండి.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'కమిషనర్ (అప్పీల్స్) ఉత్తర్వు, మీ Form 35 / 99 అప్పీలు ఉంచుకోండి.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'అప్పీలు కారణాలు (grounds of appeal) రాయండి: మీరు అంగీకరించని ప్రతి అంశం వేరే వరుసలో.',
    'Value':
        'విలువ',
    'Notice explainer':
        'నోటీసు వివరణ',
    'Revised return checker':
        'సవరించిన రిటర్న్ తనిఖీ',
    'Intimation checker':
        'సమాచారం (intimation) తనిఖీ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'అప్పీలుకు చివరి తేదీ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'అప్పీలు గడువు $1$2$3న ముగిసింది'),
    ('^(\\d+) days?$',
     '$1 రోజులు'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'మొత్తం ఆదాయం $1 వరకు'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'మొత్తం ఆదాయం $1 కంటే ఎక్కువ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'మొత్తం ఆదాయంలో $1, గరిష్ఠం $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'మొత్తం ఆదాయంలో $1, తర్వాతి పూర్తి రూపాయికి'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ట్రైబ్యునల్\u200cను డిమాండ్ నిలుపుదల (stay of demand) కోరడానికి అదనంగా $1 (సెక్షన్ 362(8)). సెక్షన్ 358(6) ప్రకారం అప్పీలుకు ముందు మీ రిటర్న్ పన్ను కట్టాలి: అది మొదటి అప్పీలప్పుడే అయిపోయింది.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ఫీజు కట్టి, ఇ-ఫైలింగ్ పోర్టల్\u200cలో Form 35 / 99 దాఖలు చేయండి.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ఫీజు కట్టి, ట్రైబ్యునల్\u200cకు Form 36 / 115 దాఖలు చేయండి.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'నోటీసు గడువులో వచ్చిందా?'})
# ---- END round-64 tax-time-limits-checker
