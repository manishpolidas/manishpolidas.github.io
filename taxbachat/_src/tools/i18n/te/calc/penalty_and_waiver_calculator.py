"""Telugu page te/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'జరిమానా, దాని మాఫీ',
    title=f'తక్కువ లేదా తప్పు ఆదాయం చూపినందుకు జరిమానా, దాని మాఫీ, రెండు చట్టాల్లో' + ' | ' + C.SITE_NAME,
    desc=f'అసెస్\u200cమెంట్ ఆర్డర్\u200cలో ఆదాయం పెరిగిందా? తక్కువ లేదా తప్పు ఆదాయం చూపినందుకు జరిమానా ఎంత, మాఫీ దారి తెరిచి ఉందా, దాని ఖర్చు, దరఖాస్తు చివరి తేదీ చూడండి.',
    blurb=f'తక్కువ లేదా తప్పు ఆదాయం చూపినందుకు జరిమానా, అప్పీల్\u200cకు బదులు పన్ను కట్టి దాని మాఫీ, రెండు చట్టాల్లో.',
    h1=f'జరిమానా, దాని మాఫీ',
    lede=f'అసెస్\u200cమెంట్ ఆర్డర్ మీ ఆదాయాన్ని పెంచింది, జరిమానా నోటీసు రావచ్చు. మీ రిటర్న్, ఆర్డర్ అంకెలు ఇవ్వండి: తక్కువ లేదా తప్పు ఆదాయానికి జరిమానా, మాఫీ దారి తెరిచి ఉందా, దానికి ఎంత అవుతుంది, దరఖాస్తు చివరి తేదీ.',
    small=f'సీనియర్ సిటిజన్ కాని నివాసి వ్యక్తికి, స్లాబ్ రేట్ల ఆదాయంపై (సెక్షన్ 195 ఆదాయం దాని సొంత రేటుతో). జరిమానా మొత్తం తేడాపై లెక్కించాం; ఎంత ఆదాయం తక్కువ చూపారో ఆర్డర్ నిర్ణయిస్తుంది. వడ్డీ లెక్కించలేదు.' + ' ' + SHORT,
    secs=[
        (f'ఇది ఎలా లెక్కిస్తారు', [
            f'అసెస్\u200cమెంట్\u200cలో రిటర్న్ కంటే ఎక్కువ ఆదాయం తేలితే ఆ తేడానే తక్కువ చూపిన ఆదాయం. జరిమానా దానిపై పన్నులో {p50}, తప్పు సమాచారం (misreporting) అయితే {p200}: వాస్తవాలు దాచడం, పెట్టుబడి లేదా వసూలు నమోదు చేయకపోవడం, తప్పుడు ఎంట్రీలు, ఆధారం లేని ఖర్చు, పన్ను సంవత్సరం 2026-27 నుంచి రిటర్న్\u200cలో లేని సెక్షన్ 195 ఆదాయం (ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 439; ఇంతకు ముందు 1961 చట్టం సెక్షన్ 270A).',
            f'జరిమానాకు బదులు మీరు అసెస్సింగ్ అధికారికి దరఖాస్తు చేయవచ్చు, ఆర్డర్\u200cలోని పన్ను, వడ్డీ డిమాండ్ నోటీసు తేదీలోగా కట్టి, అప్పీల్ చేయకపోతే. తప్పు సమాచారం కేసులో జరిమానాకు బదులు తక్కువ చూపిన ఆదాయంపై పన్నులో {p100} అదనపు ఆదాయపు పన్ను కూడా కట్టాలి (సెక్షన్ 195 ఆదాయంపై {p120}). ఆర్థిక చట్టం, 2026 ఈ దారిని తప్పు సమాచారం కేసులకూ తెరిచింది: 2025 చట్టం సెక్షన్ 440, 1961 చట్టం సెక్షన్ 270AA.',
            f'ఆర్డర్ అందిన నెల ముగిసిన తర్వాత ఒక నెలలోగా దరఖాస్తు చేయాలి. దరఖాస్తు అందిన నెల ముగిసిన తర్వాత మూడు నెలల్లో అధికారి నిర్ణయిస్తారు.',
        ]),
        (f'నిర్ణయించే ముందు', [
            f'మాఫీ దారి అంటే అప్పీల్ వదులుకోవడం. వాస్తవాలు లేదా చట్టం ప్రకారం ఆదాయం తప్పుగా కలిపితే, ఆదా అయ్యే జరిమానా కంటే అప్పీల్ ఎక్కువ ఉపయోగపడవచ్చు. ఒక చార్టర్డ్ అకౌంటెంట్ లేదా పన్ను న్యాయవాదితో కలిసి ఆర్డర్ చదవండి.',
            f'అధ్యాయం XXII కింద ప్రాసిక్యూషన్ చర్యలు మొదలైతే మాఫీ ఇవ్వరు (సెక్షన్ 440(4); 1961 చట్టంలో సెక్షన్ 270AA(3A)).',
            f'దరఖాస్తు తిరస్కరిస్తే, దానికి పట్టిన సమయం అప్పీల్ గడువులో లెక్కలోకి రాదు (సెక్షన్ 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ఆర్డర్',
    'Tax year of the order':
        'ఆర్డర్ పన్ను సంవత్సరం',
    'What the order says':
        'ఆర్డర్\u200cలో ఏం చెప్పారు',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'తప్పు సమాచారం (misreporting) అంటే సెక్షన్ 439(11)లోని కేసుల్లో ఒకటి, ఉదాహరణకు వాస్తవాలు దాచడం లేదా ఖాతాల్లో తప్పుడు ఎంట్రీలు.',
    'Under-reporting':
        'తక్కువ ఆదాయం చూపడం',
    'Misreporting':
        'తప్పు సమాచారం ఇవ్వడం',
    'Unexplained income (section 195)':
        'మూలం లేని ఆదాయం (సెక్షన్ 195)',
    'Date you received the order':
        'ఆర్డర్ అందిన తేదీ',
    'The assessment or reassessment order with its demand notice':
        'అసెస్\u200cమెంట్ లేదా రీఅసెస్\u200cమెంట్ ఆర్డర్, డిమాండ్ నోటీసుతో',
    'Tax and interest in the order':
        'ఆర్డర్\u200cలోని పన్ను, వడ్డీ',
    'Paid in time, or still in time':
        'సమయానికి కట్టాం, లేదా ఇంకా సమయం ఉంది',
    'Not paid in time':
        'సమయానికి కట్టలేదు',
    'Appeal against the order':
        'ఆర్డర్\u200cపై అప్పీల్',
    'No appeal':
        'అప్పీల్ చేయలేదు',
    'Appeal filed':
        'అప్పీల్ చేశాం',
    'Income':
        'ఆదాయం',
    'Did you file a return?':
        'మీరు రిటర్న్ దాఖలు చేశారా?',
    'Answer No also if you filed only after a reassessment notice.':
        'రీఅసెస్\u200cమెంట్ నోటీసు తర్వాతే రిటర్న్ దాఖలు చేసినా కాదు ఎంచుకోండి.',
    'Income in your return':
        'మీ రిటర్న్\u200cలో ఆదాయం',
    'Total income as processed, in the intimation':
        'ఇంటిమేషన్\u200cలో ప్రాసెస్ చేసిన మొత్తం ఆదాయం',
    'Income in the order':
        'ఆర్డర్\u200cలో ఆదాయం',
    'Total income assessed or reassessed':
        'అసెస్ లేదా రీఅసెస్ చేసిన మొత్తం ఆదాయం',
    'Tax regime':
        'పన్ను విధానం',
    'Penalty and waiver':
        'జరిమానా, మాఫీ',
    'Enter the income in the order to see the penalty.':
        'జరిమానా చూడటానికి ఆర్డర్\u200cలోని ఆదాయం ఇవ్వండి.',
    'No under-reported income on these figures':
        'ఈ అంకెల ప్రకారం తక్కువ చూపిన ఆదాయం లేదు',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ఆర్డర్\u200cలోని ఆదాయం మీ రిటర్న్\u200cలోని ఆదాయం కంటే ఎక్కువ కాదు (రిటర్న్ లేకపోతే ప్రాథమిక మినహాయింపు పరిమితి కంటే).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ఇది సమాచారం, సలహా కాదు. పన్ను కట్టి దరఖాస్తు చేయాలా, అప్పీల్ చేయాలా అనేది ఆర్డర్ బలాబలాలపై ఆధారపడుతుంది: ఒక చార్టర్డ్ అకౌంటెంట్ లేదా పన్ను న్యాయవాది మీతో కలిసి దాన్ని చదవగలరు.',
    'An appeal has been filed; the waiver needs no appeal.':
        'అప్పీల్ దాఖలైంది; మాఫీకి అప్పీల్ ఉండకూడదు.',
    'The tax and interest were not paid in time.':
        'పన్ను, వడ్డీ సమయానికి కట్టలేదు.',
    'Enter the date you received the order to see the last day to apply.':
        'దరఖాస్తు చివరి తేదీ చూడటానికి ఆర్డర్ అందిన తేదీ ఇవ్వండి.',
    'Under-reported income':
        'తక్కువ చూపిన ఆదాయం',
    'Tax on under-reported income':
        'తక్కువ చూపిన ఆదాయంపై పన్ను',
    'Additional income-tax in lieu':
        'జరిమానాకు బదులు అదనపు ఆదాయపు పన్ను',
    'Saved by the waiver route':
        'మాఫీ దారితో ఆదా',
    'Last day to apply':
        'దరఖాస్తు చివరి తేదీ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ఈ అంకెలు అంచనా మాత్రమే; అసలు మొత్తాలను జరిమానా ఆర్డర్, డిమాండ్ నోటీసు నిర్ణయిస్తాయి.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'సెక్షన్ 440, ఆర్థిక చట్టం, 2026 మార్చినట్లు: పన్ను, వడ్డీ డిమాండ్ నోటీసు తేదీలోగా కట్టండి, జరిమానాకు బదులు అదనపు ఆదాయపు పన్ను ఉంటే అదీ అదే గడువులో కట్టండి, అప్పీల్ చేయవద్దు, ఆర్డర్ అందిన నెల ముగిసిన తర్వాత ఒక నెలలోగా దరఖాస్తు చేయండి.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ఇది సెక్షన్ 270(10) అసెస్\u200cమెంట్\u200cకు లేదా సెక్షన్ 279 రీఅసెస్\u200cమెంట్\u200cకు వర్తిస్తుంది. సెక్షన్ 271 బెస్ట్ జడ్జ్\u200cమెంట్ (best judgment) అసెస్\u200cమెంట్ పేరు ఇందులో లేదు.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ఇది సెక్షన్ 143(3) అసెస్\u200cమెంట్\u200cకు లేదా సెక్షన్ 147 రీఅసెస్\u200cమెంట్\u200cకు వర్తిస్తుంది. సెక్షన్ 144 బెస్ట్ జడ్జ్\u200cమెంట్ (best judgment) అసెస్\u200cమెంట్ పేరు ఇందులో లేదు.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'క్లాజ్ (g) 2025 చట్టంలో మాత్రమే ఉంది, అందుకే 1961 చట్టం సంవత్సరానికి దీన్ని తప్పు సమాచారం కేసుగా లెక్కించాం.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'అధ్యాయం XXII కింద ప్రాసిక్యూషన్ చర్యలు మొదలైతే మాఫీ ఇవ్వరు (సెక్షన్ 440(4); 1961 చట్టంలో సెక్షన్ 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'తక్కువ చూపిన ఆదాయంపై పన్ను సెక్షన్ 439(12) ప్రకారం: రిటర్న్ ఆదాయం, తక్కువ చూపిన ఆదాయం కలిపి పన్ను, తీసివేత రిటర్న్ ఆదాయంపై పన్ను; రిటర్న్ లేకపోతే రిటర్న్ ఆదాయం స్థానంలో ప్రాథమిక మినహాయింపు పరిమితి. ఆ సంవత్సరపు స్లాబ్ రేట్లు, సెస్\u200cతో, సీనియర్ సిటిజన్ కాని నివాసి వ్యక్తికి.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'అధికారి నిజాయితీగా వివరించారని అంగీకరించిన మొత్తాలు, కొన్ని అంచనాలు, కొన్ని ట్రాన్స్\u200cఫర్ ప్రైసింగ్ చేర్పులు ఇందులో లెక్కలోకి రావు (సెక్షన్ 439(8)). ఈ పేజీ మొత్తం తేడాను తీసుకుంటుంది; అసలు మొత్తాన్ని ఆర్డర్ నిర్ణయిస్తుంది.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ఆదాయపు పన్ను చట్టం, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'పన్ను సంవత్సరం $1 నుంచి ఆదాయపు పన్ను చట్టం, 2025 వర్తిస్తుంది; అంతకు ముందు సంవత్సరాలు ఆదాయపు పన్ను చట్టం, 1961 కిందే ఉంటాయి.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'జరిమానా: $1$2$3. మాఫీ దారి: దానికి బదులు $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'జరిమానా: $1$2$3. మాఫీ దారి: అదనపు పన్ను లేదు'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'జరిమానా: $1$2$3. మాఫీ దారి మూసుకుపోయింది'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 లోగా అసెస్సింగ్ అధికారికి దరఖాస్తు చేయండి (ఆదాయపు పన్ను చట్టం, $3 సెక్షన్ $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'దరఖాస్తు చివరి తేదీ $1.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'జరిమానా, ఆ పన్నులో $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'జరిమానాకు బదులు అదనపు ఆదాయపు పన్ను, ఆ పన్నులో $1'),
    (r"^Last day to apply: " + D + r"$",
     'దరఖాస్తు చివరి తేదీ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 439: జరిమానా తక్కువ చూపిన ఆదాయంపై కట్టాల్సిన పన్నులో $1 (ఉప సెక్షన్ (9)), తప్పు సమాచారం అయితే $2 (ఉప సెక్షన్లు (10), (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'సెక్షన్ 195(1)(b) ఆదాయం సెక్షన్ 439(11)(g) ప్రకారం తప్పు సమాచారం, దీన్ని ఆర్థిక చట్టం, 2026 చేర్చింది: అదనపు ఆదాయపు పన్ను $1. ఇక్కడ దాని పన్ను సెక్షన్ 195 రేటుతో, దాని సర్\u200cచార్జ్, సెస్\u200cతో.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'ఆదాయపు పన్ను చట్టం, 1961 సెక్షన్ 270Aలోనూ ఇవే $1, $2 రేట్లు. ఈ పేజీ ఆ పాఠాన్ని సరిచూడలేకపోయింది; మీ జరిమానా నోటీసుతో రేటు సరిపోల్చుకోండి.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'సెక్షన్ 270AA, ఆర్థిక చట్టం, 2026 $1 నుంచి మార్చినట్లు: అవే షరతులు, సెక్షన్ 270A(9) తప్పు సమాచారానికి $2 అదనపు ఆదాయపు పన్ను.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'కొత్త సెక్షన్ 270AA $1 నుంచి వర్తిస్తుంది. అంతకు ముందు అందిన ఆర్డర్\u200cకు ఏ పాఠం వర్తిస్తుందో ఒక పన్ను నిపుణుడిని అడగండి.'),
]
