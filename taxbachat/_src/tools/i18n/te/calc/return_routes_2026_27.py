"""te page te/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 రిటర్న్: మార్గాలు, రుసుము, వడ్డీ',
    title='2026-27 రిటర్న్ తప్పిందా లేదా తప్పుగా ఉందా? మార్గాలు, రుసుము, వడ్డీ' + " | " + C.SITE_NAME,
    desc='2026-27 రిటర్న్ తప్పిందా లేదా తప్పుగా ఉందా? ఏ తేదీకైనా చూడండి: గడువు, ఆలస్య, సవరించిన, అప్\u200cడేటెడ్ రిటర్న్ గడువులు, ఆలస్య రుసుము, వడ్డీ.',
    blurb='2026-27 రిటర్న్ ఫైల్ చేయలేదా లేదా తప్పు దొరికిందా? ఏప్రిల్ 2027 నుంచి ఏ తేదీనైనా తెరిచి ఉన్న మార్గాలు: ఆలస్య, సవరించిన లేదా అప్\u200cడేటెడ్ రిటర్న్, రుసుము, వడ్డీ.',
    h1='2026-27 రిటర్న్ తప్పిందా లేదా తప్పుగా ఉందా? మీ మార్గాలు, రుసుము, వడ్డీ',
    lede='పన్ను సంవత్సరం 2026-27 ఆదాయపు పన్ను చట్టం, 2025 కింద మొదటి సంవత్సరం, దాని రిటర్న్ ఏప్రిల్ 2027 నుంచి ఫైల్ చేయవచ్చు. మీ ఆదాయం ఏ రకమో, రిటర్న్ ఫైల్ చేశారో లేదో, దానిలో మార్పు కావాలో చెప్పండి. ఆ తేదీన తెరిచి ఉన్న మార్గం, దాని చివరి తేదీ, రుసుము, చెల్లించని పన్నుపై వడ్డీ కనిపిస్తాయి.',
    small='పన్ను సంవత్సరం 2026-27, సాధారణ కేసులకు మాత్రమే: మదింపు (assessment), సోదా లేదా సర్వే జరుగుతున్న సంవత్సరం కాదు, ట్రాన్స్\u200cఫర్ ప్రైసింగ్ నివేదిక ఉన్న కేసు కాదు. ' + SHORT,
    secs=[
        ('2026-27 మార్గాలు, తేదీలు', [
            'అసలు రిటర్న్ (సెక్షన్ 263(1)): 31 జూలై 2027 లోగా; ఆడిట్ లేని వ్యాపార ఆదాయం ఉంటే 31 ఆగస్టు 2027, ఆడిట్ ఉంటే 31 అక్టోబర్ 2027. రుసుము లేదు.',
            'ఆలస్య రిటర్న్ (సెక్షన్ 263(4)): 31 డిసెంబర్ 2027 వరకు, అంటే పన్ను సంవత్సరం ముగిసిన తొమ్మిది నెలల లోపు. ఆలస్య రుసుము: మొత్తం ఆదాయం ₹5 లక్షలు వరకు ఉంటే ₹1,000, అంతకు మించితే ₹5,000 (సెక్షన్ 428(a)), దానితో పాటు చెల్లించని పన్నుపై నెలకు 1% వడ్డీ (సెక్షన్ 423).',
            'సవరించిన రిటర్న్ (సెక్షన్ 263(5), ఆర్థిక చట్టం, 2026 మార్చినది): 31 మార్చి 2028 వరకు, అంటే పన్ను సంవత్సరం ముగిసిన పన్నెండు నెలల లోపు. 31 డిసెంబర్ 2027 తర్వాత అదే రుసుము (సెక్షన్ 428(b)).',
            'అప్\u200cడేటెడ్ రిటర్న్ (సెక్షన్ 263(6)): 31 మార్చి 2032 వరకు, తర్వాతి ఆర్థిక సంవత్సరం ముగింపు నుంచి 48 నెలలు, పన్ను, వడ్డీపై 25% నుంచి 70% అదనపు పన్నుతో.',
        ]),
        ('ఎలా ఉపయోగించాలి', [
            'మీ ఆదాయ రకాన్ని ఎంచుకోండి, రిటర్న్ ఫైల్ చేశారో లేదో, దానిలో మార్పు కావాలో చెప్పండి.',
            'కావాలంటే మొత్తం ఆదాయం, చెల్లించని పన్ను ఇవ్వండి: ఆదాయం రుసుమును, మిగిలిన పన్ను వడ్డీని నిర్ణయిస్తాయి.',
            'తేదీ ఖాళీగా వదిలితే భారతదేశంలో ఈ రోజు తేదీ తీసుకుంటాం; 31 మార్చి 2027 తర్వాతి తేదీ ఎంచుకుని అప్పుడు ఏది తెరిచి ఉంటుందో చూడండి.',
        ]),
        ('గుర్తుంచుకోండి', [
            '2026-27 రిటర్న్ పన్ను సంవత్సరం ముగిసిన (31 మార్చి 2027) తర్వాతే ఫైల్ చేయవచ్చు. 25 డిసెంబర్ 2026 నాటికి పోర్టల్\u200cలో 2026-27 ఫారాలు రాలేదు: ఫైల్ చేసే ముందు తేదీలు, రుసుము అక్కడ సరిచూసుకోండి.',
            'ఈ తేదీలు, మొత్తాలు చట్టాన్ని మా అవగాహన మేరకు చదివి ఇచ్చినవి. ఏ రిటర్న్ అయినా 30 రోజుల్లో ఈ-వెరిఫై అయితేనే లెక్కలోకి వస్తుంది.',
            'ఈ పేజీ ఏదీ ఫైల్ చేయదు, ఆలస్య మాఫీపై నిర్ణయం తీసుకోదు, 30 నవంబర్ ట్రాన్స్\u200cఫర్ ప్రైసింగ్ కేసులను చూడదు.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'మీ 2026-27 రిటర్న్',
    'Your income':
        'మీ ఆదాయం',
    'Salary, pension or other income':
        'జీతం, పెన్షన్ లేదా ఇతర ఆదాయం',
    'Business, no audit':
        'వ్యాపారం, ఆడిట్ లేదు',
    'Accounts audited':
        'ఖాతాలకు ఆడిట్ ఉంది',
    'Filed your 2026-27 return?':
        '2026-27 రిటర్న్ ఫైల్ చేశారా?',
    'Not yet':
        'ఇంకా లేదు',
    'If filed: need to change something?':
        'ఫైల్ చేసి ఉంటే: ఏదైనా మార్చాలా?',
    'Correct a mistake or add income':
        'తప్పు సరిదిద్దాలి లేదా ఆదాయం చేర్చాలి',
    'Fee and interest':
        'రుసుము, వడ్డీ',
    'Total income for 2026-27':
        '2026-27 మొత్తం ఆదాయం',
    'Tax unpaid at the due date':
        'గడువు తేదీకి చెల్లించని పన్ను',
    'Your tax less TDS and advance tax':
        'మీ పన్నులో TDS, ముందస్తు పన్ను తీసివేసి',
    'Check another date':
        'మరో తేదీ చూడండి',
    'Blank is today; pick a date to plan ahead':
        'ఖాళీగా ఉంటే ఈ రోజు; ముందుగా ప్లాన్ చేయడానికి తేదీ ఎంచుకోండి',
    'Your routes':
        'మీ మార్గాలు',
    'Choose whether you filed your 2026-27 return.':
        'మీరు 2026-27 రిటర్న్ ఫైల్ చేశారో లేదో ఎంచుకోండి.',
    'Work out the late fee and interest':
        'ఆలస్య రుసుము, వడ్డీ లెక్కించండి',
    'Work out the tax on an updated return':
        'అప్\u200cడేటెడ్ రిటర్న్\u200cపై పన్ను లెక్కించండి',
    '1 day left':
        '1 రోజు మిగిలింది',
    'today is the last day':
        'ఈ రోజే చివరి రోజు',
    'Every window for 2026-27 has closed.':
        '2026-27 అన్ని మార్గాలు మూసుకుపోయాయి.',
    'Enter the tax unpaid at the due date to see the interest.':
        'వడ్డీ చూడడానికి గడువు తేదీకి చెల్లించని పన్ను ఇవ్వండి.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'అప్\u200cడేటెడ్ రిటర్న్ ఆదాయం లేదా పన్నును మాత్రమే చేర్చగలదు. మీ పన్ను తగ్గించే తప్పును ఈ విధంగా సరిదిద్దలేరు.',
    'Route':
        'మార్గం',
    'On this date':
        'ఈ తేదీన',
    'Cost':
        'ఖర్చు',
    'Original return':
        'అసలు రిటర్న్',
    'Belated return (not filed)':
        'ఆలస్య రిటర్న్ (ఫైల్ చేయలేదు)',
    'Revised return (filed)':
        'సవరించిన రిటర్న్ (ఫైల్ చేశారు)',
    'Updated return':
        'అప్\u200cడేటెడ్ రిటర్న్',
    'No fee':
        'రుసుము లేదు',
    'Fee by income':
        'ఆదాయాన్ని బట్టి రుసుము',
    'Fee by income, plus interest':
        'ఆదాయాన్ని బట్టి రుసుము, దానితో వడ్డీ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'రుసుము $1 అవుతుందా $2 అవుతుందా అని ఇది నిర్ణయిస్తుంది'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 వరకు ఆదాయంపై $1, అంతకు మించితే $3 (రిటర్న్ తప్పనిసరి కాకపోతే రుసుము లేదు)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 వరకు ఆదాయంపై $1, అంతకు మించితే $3'),
    ('^(\\d+) days left$',
     '$1 రోజులు మిగిలాయి'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'ఫైల్ చేయాల్సింది ఏమీ లేదు: $1మీ రిటర్న్ అలాగే ఉంటుంది$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 అన్ని మార్గాలు మూసుకుపోయాయి: $1చార్టర్డ్ అకౌంటెంట్\u200cతో మాట్లాడండి$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'పన్ను సంవత్సరం 2026-27 $1 న ముగుస్తుంది: $2మీ రిటర్న్ $3 లోగా ఫైల్ చేయాలి$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'మీ రిటర్న్ $1 లోగా ఫైల్ చేయాలి: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ఆలస్య రిటర్న్ $1 వరకు తెరిచి ఉంది: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'ఆలస్య రిటర్న్ గడువు $1 న ముగిసింది: $2అప్\u200cడేటెడ్ రిటర్న్ లేదా ఆలస్య మాఫీ$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'మీ రిటర్న్ సవరించండి: $1$2 వరకు తెరిచి ఉంది$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'సవరణ గడువు $1 న ముగిసింది: $2అప్\u200cడేటెడ్ రిటర్న్$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 రిటర్న్ పన్ను సంవత్సరం ముగిసిన తర్వాతే, ఈ-ఫైలింగ్ పోర్టల్\u200cలో దాని ఫారాలు వచ్చాక ఫైల్ చేయవచ్చు. $1 లోగా ఫైల్ చేస్తే ఆలస్య రుసుము ఉండదు, ఆలస్యానికి వడ్డీ కూడా ఉండదు.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 లోగా ఫైల్ చేస్తే ఆలస్య రుసుము ఉండదు, ఆలస్యానికి వడ్డీ కూడా ఉండదు.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'గడువు తేదీ $1. ఇప్పుడు ఫైల్ చేసే రిటర్న్\u200cపై $2 ఆలస్య రుసుము (సెక్షన్ 428(a)), గడువు తేదీకి చెల్లించని పన్నుపై ప్రతి నెలకు లేదా నెలలో భాగానికి $3 వడ్డీ (సెక్షన్ 423) ఉంటాయి. $4ఆలస్య ఫైలింగ్ రుసుము కాలిక్యులేటర్$5 చూడండి.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 అప్\u200cడేటెడ్ రిటర్న్ (సెక్షన్ 263(6)) $1 వరకు తెరిచి ఉంది. దానితో పన్ను పెరగాలి: అది మీ పన్ను తగ్గించలేదు, రీఫండ్ పెంచలేదు, సంవత్సరానికి ఒక్కటే. $2 లోగా ఫైల్ చేస్తే పన్ను, వడ్డీపై $3 అదనపు పన్ను (సెక్షన్ 267(5)). $4అప్\u200cడేటెడ్ రిటర్న్ కాలిక్యులేటర్$5 చూడండి.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'ఆలస్య మాఫీ తర్వాత రిటర్న్: రీఫండ్ తీసుకోవాలన్నా, నష్టాన్ని ముందుకు తీసుకెళ్లాలన్నా, నిజమైన ఇబ్బంది ఉంటే, మీరు ఆలస్య మాఫీ (condonation) అడగవచ్చు, ఆమోదం వచ్చాకే ఫైల్ చేయవచ్చు. రిటర్న్ ఫైలింగ్ గైడ్\u200cలో $1ఆలస్య మాఫీ తర్వాత ఫైలింగ్$2 చూడండి.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 లోగా సవరిస్తే రుసుము లేదు; ఇది పన్ను సంవత్సరం ముగిసిన తొమ్మిది నెలల తేదీ. ఆ తర్వాత రుసుము $2 (సెక్షన్ 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 తర్వాత, అంటే పన్ను సంవత్సరం ముగిసిన తొమ్మిది నెలల తర్వాత, సవరించిన రిటర్న్\u200cపై $2 రుసుము ఉంటుంది (సెక్షన్ 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'సవరించిన రిటర్న్ మీరు ఫైల్ చేసిన రిటర్న్ స్థానంలోకి వస్తుంది: ఆదాయం, మినహాయింపులు, TDS క్రెడిట్ లేదా వివరాలు. $1సవరించిన రిటర్న్ తనిఖీ$2 చూడండి.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ఏదైనా తప్పు దొరికితే సవరించిన రిటర్న్ $1 వరకు తెరిచి ఉంది. $2సవరించిన రిటర్న్ తనిఖీ$3 చూడండి.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'సవరణ గడువు $1 న ముగిసింది. వదిలేసిన ఆదాయం దొరికితే అప్\u200cడేటెడ్ రిటర్న్ $2 వరకు తెరిచి ఉంది.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'అప్\u200cడేటెడ్ రిటర్న్ గడువు $1 వరకు ఉంది. ఆ తర్వాత కూడా శాఖ మళ్లీ మదింపు చేయవచ్చు.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'గడువు తప్పితే ఆలస్య రిటర్న్ $1 వరకు తెరిచి ఉంటుంది, $2 ఆలస్య రుసుము (సెక్షన్ 428(a)), చెల్లించని పన్నుపై నెలకు $3 వడ్డీ (సెక్షన్ 423)తో.'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 బకాయి పన్నుపై వడ్డీ: $4 వరకు $3 నెలలకు $2, $6 న ఫైల్ చేస్తే $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 వరకు తెరిచి ఉంది (ఫైల్ చేసిన రిటర్న్ తర్వాత బహుశా $2 మరుసటి రోజు నుంచే: పోర్టల్\u200cలో చూడండి)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 వరకు తెరిచి ఉంది'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 నుంచి మూసి ఉంది'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 మరుసటి రోజు నుంచి'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 రుసుము, దానితో వడ్డీ'),
    ('^(₹[\\d,]+) fee$',
     '$1 రుసుము'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 వరకు రుసుము లేదు'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 నుంచి $2 అదనపు పన్ను'),
    ('^(\\d+%) more tax$',
     '$1 అదనపు పన్ను'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 నాటికి చూసినది. ఏ రిటర్న్ అయినా $2 రోజుల్లో ఈ-వెరిఫై చేయండి, లేకుంటే ఫైల్ చేయనట్లే. ఇది సమాచారం మాత్రమే, సలహా కాదు: మదింపు జరుగుతున్న సంవత్సరానికి చార్టర్డ్ అకౌంటెంట్\u200cను అడగండి.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 రిటర్న్\u200cకు నా మార్గాలు: $1'),
]
