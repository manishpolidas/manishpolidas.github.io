"""Telugu page te/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='వ్యాపార పరిమితుల మీటర్',
    title=f'వ్యాపార పరిమితుల మీటర్: ఆడిట్, పుస్తకాలు, GST, అంచనా పన్ను, తెలుగులో, {Y}' + f" | {C.SITE_NAME}",
    desc='ఇప్పటివరకు, ఆశిస్తున్న రసీదులు నమోదు చేయండి: అంచనా పన్ను పథకం, పన్ను ఆడిట్, ఖాతా పుస్తకాలు, GST రిజిస్ట్రేషన్ పరిమితులకు ముందు ఎంత అవకాశం మిగిలింది.',
    blurb='ఈ సంవత్సరం మీ వ్యాపారం ఏ పరిమితులు దాటింది, ఎంత అవకాశం మిగిలింది.',
    h1='వ్యాపార పరిమితుల మీటర్',
    lede='ఈ సంవత్సరం ఇప్పటివరకు రసీదులు, మిగతా సంవత్సరంలో ఆశిస్తున్న రసీదులు నమోదు చేయండి. అంచనా పన్ను పథకం, పన్ను ఆడిట్, ఖాతా పుస్తకాలు, GST రిజిస్ట్రేషన్ పరిమితులకు ముందు ఎంత అవకాశం మిగిలిందో, ఏ పరిమితులు ఇప్పటికే దాటారో చూడండి.',
    small=f'నివాసి వ్యక్తి లేదా HUF కోసం, పన్ను సంవత్సరం {Y}, కొత్త విధానం ప్రాథమిక మినహాయింపుతో. అంకెలు వ్యాపారం లేదా వృత్తికి మాత్రమే.' + " " + SHORT,
    secs=[('పరిమితులు', [
        'అంచనా పన్ను పథకం (సెక్షన్ 58): టర్నోవర్ ₹2 కోట్ల వరకు, నగదు రసీదుల్లో 5% లేదా తక్కువైతే ₹3 కోట్లు; సెక్షన్ 62(4) జాబితాలోని వృత్తికి ₹50 లక్షలు లేదా ₹75 లక్షలు.',
        'పన్ను ఆడిట్ (సెక్షన్ 63): టర్నోవర్ ₹1 కోటి దాటితే, నగదు రసీదులు, నగదు చెల్లింపులు రెండూ 5% లేదా తక్కువైతే ₹10 కోట్లు; వృత్తిలో ₹50 లక్షలు దాటితే. పథకం పరిమితిలో అంచనా లాభం ప్రకటిస్తే ఆడిట్ లేదు.',
        'ఖాతా పుస్తకాలు (సెక్షన్ 62): గత మూడు సంవత్సరాల్లో ఏదో ఒకదానిలో ఆదాయం ₹2,50,000 లేదా టర్నోవర్ ₹25 లక్షలు దాటితే; సెక్షన్ 62(4) జాబితాలోని వృత్తికి ఎప్పుడూ.',
        'GST రిజిస్ట్రేషన్: సరుకులకు ₹40 లక్షలు, సేవలకు ₹20 లక్షలు దాటిన టర్నోవర్, కొన్ని రాష్ట్రాల్లో తక్కువ. దాటిన 30 రోజుల్లో రిజిస్టర్ చేసుకోండి.',
    ]), ('మీటర్ ఎలా పనిచేస్తుంది', [
        'సంవత్సరానికి మీ అంకె = ఇప్పటివరకు వచ్చిన మొత్తం, 31 మార్చి 2027 వరకు ఆశిస్తున్న మొత్తం; మిగిలిన అవకాశం అంటే ప్రతి పరిమితి వరకు ఉన్న తేడా.',
        'ప్రాథమిక మినహాయింపు కంటే ఎక్కువ ఆదాయంతో అంచనా లాభం కంటే తక్కువ ప్రకటిస్తే ఈ సంవత్సరమే పుస్తకాలు, ఆడిట్ అవసరం (సెక్షన్ 58(3), 62(2)(c)).',
        'ఇది సమాచారం, సలహా కాదు. నియమాలు పన్ను ఆడిట్, ఖాతా పుస్తకాలు, GST రిజిస్ట్రేషన్ చెకర్లలో ఉన్నవే.',
    ])])

W = {}

E = {
    'Your business':
        'మీ వ్యాపారం',
    'Your work':
        'మీ పని',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'సెక్షన్ 62(4) జాబితా: న్యాయ, వైద్య, ఇంజనీరింగ్, ఆర్కిటెక్చర్, అకౌంటెన్సీ, సాంకేతిక సలహా, ఇంటీరియర్ డెకరేషన్, సమాచార సాంకేతికత (IT), కంపెనీ సెక్రటరీ',
    'A business selling goods':
        'సరుకులు అమ్మే వ్యాపారం',
    'A business selling services':
        'సేవలు అందించే వ్యాపారం',
    'A business selling goods and services':
        'సరుకులు, సేవలు రెండూ ఉన్న వ్యాపారం',
    'A profession on the section 62(4) list':
        'సెక్షన్ 62(4) జాబితాలోని వృత్తి',
    'Another profession or freelancing':
        'మరో వృత్తి లేదా ఫ్రీలాన్సింగ్',
    'Pick your state':
        'మీ రాష్ట్రాన్ని ఎంచుకోండి',
    'Your state or union territory':
        'మీ రాష్ట్రం లేదా కేంద్రపాలిత ప్రాంతం',
    'For the GST limit, which is lower in some states':
        'GST పరిమితి కోసం, ఇది కొన్ని రాష్ట్రాల్లో తక్కువ',
    'Receipts for 2026-27':
        '2026-27 రసీదులు',
    'Receipts so far':
        'ఇప్పటివరకు రసీదులు',
    'Sales or fees since 1 April 2026':
        '1 ఏప్రిల్ 2026 నుంచి అమ్మకాలు లేదా ఫీజులు',
    'Expected for the rest of the year':
        'మిగతా సంవత్సరంలో ఆశిస్తున్నవి',
    'Up to 31 March 2027':
        '31 మార్చి 2027 వరకు',
    'Share received in cash (%)':
        'నగదుగా వచ్చిన భాగం (%)',
    'Cash, and cheques or drafts that are not account payee':
        'నగదు, అకౌంట్-పేయీ కాని చెక్కులు లేదా డ్రాఫ్ట్\u200cలు',
    'More than 5% of my payments are in cash':
        'నా చెల్లింపుల్లో 5% కంటే ఎక్కువ నగదులో జరుగుతాయి',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'అప్పుడు ఆడిట్ పరిమితి ₹10 కోట్లు కాదు, ₹1 కోటి',
    'Profit and other income':
        'లాభం, ఇతర ఆదాయం',
    'Profit you will declare for the year':
        'సంవత్సరానికి మీరు ప్రకటించే లాభం',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ఖాళీ: అంచనా లాభం (6% లేదా 8%, లేదా 50%)',
    'Other income':
        'ఇతర ఆదాయం',
    'Salary after the standard deduction, interest, rent and the rest':
        'స్టాండర్డ్ డిడక్షన్ తర్వాత జీతం, వడ్డీ, అద్దె మొదలైనవి',
    'I used the presumptive scheme in any of the last five years':
        'గత ఐదు సంవత్సరాల్లో ఏదో ఒక సంవత్సరం నేను అంచనా పన్ను పథకం వాడాను',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'ఇప్పుడు తక్కువ ప్రకటిస్తే పుస్తకాలు, ఆడిట్ అవసరం (సెక్షన్ 58(7), (8))',
    'Do you need a tax audit?':
        'మీకు పన్ను ఆడిట్ అవసరమా?',
    'Do you need books of account?':
        'మీరు ఖాతా పుస్తకాలు నిర్వహించాలా?',
    'Do you need GST registration?':
        'మీకు GST రిజిస్ట్రేషన్ అవసరమా?',
    'Presumptive tax':
        'అంచనా పన్ను',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'మీరు నివాసి వ్యక్తి లేదా HUF అని, అంకెలు వ్యాపారం లేదా వృత్తికి మాత్రమే అని, ప్రాథమిక మినహాయింపు కొత్త విధానానిదని అనుకున్నాం.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ఈ సంవత్సరం ఇప్పటివరకు రసీదులు, మిగతా సంవత్సరంలో ఆశిస్తున్న రసీదులు నమోదు చేయండి.',
    'Within':
        'పరిమితి లోపల',
    'Close: within 10%':
        'దగ్గరగా: 10% లోపల',
    'Crossed already: out of the scheme':
        'ఇప్పటికే దాటింది: పథకం బయట',
    'Expected to cross: out of the scheme':
        'దాటే అవకాశం: పథకం బయట',
    'Audit needed':
        'ఆడిట్ అవసరం',
    'Audit probably needed':
        'ఆడిట్ బహుశా అవసరం',
    'Over, but excused while you declare the presumptive profit':
        'దాటింది, కానీ అంచనా లాభం ప్రకటిస్తున్నంత వరకు మినహాయింపు',
    'Always needed for a profession on the section 62(4) list':
        'సెక్షన్ 62(4) జాబితాలోని వృత్తికి ఎప్పుడూ అవసరం',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'బహుశా అవసరం: చట్టం అంచనా పన్ను పథకానికి స్పష్టమైన మినహాయింపు ఇవ్వదు',
    'Crossed: books from 2027-28':
        'దాటింది: 2027-28 నుంచి పుస్తకాలు',
    'Crossed: books probably needed from 2027-28':
        'దాటింది: 2027-28 నుంచి పుస్తకాలు బహుశా అవసరం',
    'Enter your profit to check':
        'తనిఖీకి మీ లాభం నమోదు చేయండి',
    'Needed: you declare less than the presumptive profit':
        'అవసరం: మీరు అంచనా లాభం కంటే తక్కువ ప్రకటిస్తున్నారు',
    'Crossed already: register within 30 days':
        'ఇప్పటికే దాటింది: 30 రోజుల్లో రిజిస్టర్ చేసుకోండి',
    'Expected to cross: register within 30 days of crossing':
        'దాటే అవకాశం: దాటిన 30 రోజుల్లో రిజిస్టర్ చేసుకోండి',
    'Not open to this work':
        'ఈ పనికి వర్తించదు',
    'Presumptive scheme (section 58)':
        'అంచనా పన్ను పథకం (సెక్షన్ 58)',
    'Tax audit (section 63)':
        'పన్ను ఆడిట్ (సెక్షన్ 63)',
    'Books of account (section 62)':
        'ఖాతా పుస్తకాలు (సెక్షన్ 62)',
    'Books: turnover (section 62)':
        'పుస్తకాలు: టర్నోవర్ (సెక్షన్ 62)',
    'Books: income (section 62)':
        'పుస్తకాలు: ఆదాయం (సెక్షన్ 62)',
    'Books this year (section 62(2)(c))':
        'ఈ సంవత్సరం పుస్తకాలు (సెక్షన్ 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST రిజిస్ట్రేషన్ (CGST చట్టం సెక్షన్ 22)',
    '<em>No</em> limit crossed':
        '<em>ఏ</em> పరిమితీ దాటలేదు',
    'Receipts for the year':
        'సంవత్సర రసీదులు',
    'Next limit':
        'తర్వాతి పరిమితి',
    'Room left before it':
        'దానికి ముందు మిగిలిన అవకాశం',
    'Limit':
        'పరిమితి',
    'Limit amount':
        'పరిమితి మొత్తం',
    'Room left':
        'మిగిలిన అవకాశం',
    'Your figure':
        'మీ అంకె',
    'Status':
        'స్థితి',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>రెండు రకాలుగా చదువుతారు.</b> ప్రాథమిక మినహాయింపు కంటే ఎక్కువ ఆదాయంతో అంచనా లాభం కంటే తక్కువ ప్రకటిస్తే, సూటిగా చదివితే సెక్షన్ 58(3) ప్రకారం పుస్తకాలు, ఆడిట్ అవసరం; గత ఐదు సంవత్సరాల్లో పథకం వాడిన వారికే ఇది అని కొందరు భావిస్తారు. CA ని అడగండి.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>మీ రాష్ట్రంలో GST పరిమితి తక్కువ.</b> ఇక్కడ తక్కువ మొత్తం తీసుకున్నాం; మీ రాష్ట్ర GST కార్యాలయంలో నిర్ధారించుకోండి.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>మీ రాష్ట్రాన్ని ఎంచుకోండి.</b> కొన్ని రాష్ట్రాల్లో GST పరిమితి తక్కువ; అప్పటివరకు సాధారణ పరిమితి తీసుకున్నాం.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'మిగిలిన అవకాశం = పరిమితి మైనస్ ఈ సంవత్సరం అంకె (ఇప్పటివరకు, ఆశిస్తున్న రసీదులు); మైనస్ అంకె అంటే మీరు పరిమితి దాటారు.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'ఈ సంవత్సరం పుస్తకాల పరిమితి ఏదైనా దాటితే తర్వాతి మూడు సంవత్సరాలు పుస్తకాలు నిర్వహించాలి (సెక్షన్ 62(2)(a)); అంచనా లాభం కంటే తక్కువ ప్రకటిస్తే ఈ సంవత్సరమే (సెక్షన్ 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST టర్నోవర్\u200cలో మీ PAN కింద భారతమంతా ఉన్న ప్రతి సరఫరా లెక్కలోకి వస్తుంది, మినహాయింపు ఉన్నవి, ఎగుమతులు కూడా; కొన్ని సందర్భాల్లో మొదటి రూపాయి నుంచే రిజిస్ట్రేషన్ అవసరం, ఉదా. మరో రాష్ట్రానికి సరుకులు అమ్మడం.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'అకౌంట్-పేయీ కాని చెక్కు లేదా డ్రాఫ్ట్\u200cను నగదుగా లెక్కిస్తారు (సెక్షన్ 58(9), 63(5)(b)).',
    'So far plus expected':
        'ఇప్పటివరకు, ఆశిస్తున్నవి',
    'Received in cash':
        'నగదుగా వచ్చినవి',
    'Presumptive profit':
        'తీసుకున్న లాభం',
    '6% of receipts by bank or UPI, 8% of cash':
        'బ్యాంక్ లేదా UPI ద్వారా వచ్చిన రసీదుల్లో 6%, నగదులో 8%',
    'Profit for the year':
        'సంవత్సర లాభం',
    'As you entered':
        'మీరు నమోదు చేసినట్లు',
    'Taken as the presumptive profit':
        'అంచనా లాభం తీసుకున్నాం',
    'Total income':
        'మొత్తం ఆదాయం',
    'Profit plus other income':
        'లాభం, ఇతర ఆదాయం',
    'Basic exemption':
        'ప్రాథమిక మినహాయింపు',
    'New regime':
        'కొత్త విధానం',
    'Result':
        'ఫలితం',
    'No limit crossed':
        'ఏ పరిమితీ దాటలేదు',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 లో $1$2$4 పరిమితులు దాటాయి'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 రసీదులు: $1 (ఇప్పటివరకు $2, ఆశిస్తున్నవి $3), $4 నగదులో.'),
    (r"^" + RATE + r" of receipts$",
     'రసీదుల్లో $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 లో వ్యాపార పరిమితులు: $2 లో $1 దాటాయి.'),
]
