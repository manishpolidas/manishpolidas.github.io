"""te page te/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='పన్ను నోటీసు గడువు తనిఖీ',
    title='ఆదాయపు పన్ను నోటీసు గడువులో వచ్చిందా? 2025 చట్టం గడువులు' + " | " + C.SITE_NAME,
    desc='సమాచారం, పరిశీలన (scrutiny) నోటీసు, పునర్నిర్ధారణ నోటీసు లేదా సవరణ గడువులో వచ్చిందో లేదో చూడండి: ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్లు 270, 282, 287.',
    blurb='నోటీసు గడువులో ఉందా? సమాచారం, పరిశీలన నోటీసు, పునర్నిర్ధారణ నోటీసు, సవరణకు చివరి తేదీ.',
    h1='పన్ను నోటీసు గడువు తనిఖీ',
    lede='సమాచారం (intimation), పరిశీలన (scrutiny) నోటీసు, తప్పిపోయిన ఆదాయం (escaped income) నోటీసు లేదా సవరణ ఉత్తర్వు వచ్చిందా? పన్ను సంవత్సరం, రిటర్న్ దాఖలు తేదీ, నోటీసుపై తేదీ ఇవ్వండి. ప్రతి దశకు చట్టం ఇచ్చిన చివరి తేదీ, మీ నోటీసు దాని లోపల వచ్చిందో లేదో కనిపిస్తుంది.',
    small='పన్ను సంవత్సరం 2026-27 నుంచి ఆదాయపు పన్ను చట్టం, 2025 గడువులను లెక్కిస్తుంది. ఒక సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాలు 31 మార్చితో, నాలుగు సంవత్సరాల మూడు నెలలు 30 జూన్\u200cతో ముగుస్తాయని తీసుకున్నాం. ఇది చట్టంపై మా అవగాహన, మీ కేసుపై తీర్పు కాదు. ' + SHORT,
    secs=[
        ('గడువులు', [
            'ప్రాసెసింగ్ తర్వాత సమాచారం: రిటర్న్ దాఖలు చేసిన ఆర్థిక సంవత్సరం ముగింపు నుంచి తొమ్మిది నెలలు (సెక్షన్ 270(4); పాత 143(1)). పరిశీలన (scrutiny) నోటీసు: అదే ఆర్థిక సంవత్సరం ముగింపు నుంచి మూడు నెలలు (సెక్షన్ 270(9); పాత 143(2)).',
            'కారణం చూపమనే నోటీసు: పన్ను సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాలు; తప్పిపోయిన ఆదాయం ₹50 లక్షలు లేదా ఎక్కువైతే ఆరు సంవత్సరాలు (సెక్షన్ 282(2); పాత 148A). తప్పిపోయిన ఆదాయం నోటీసు: నాలుగు సంవత్సరాల మూడు నెలలు, లేదా ₹50 లక్షలు లేదా ఎక్కువైతే ఆరు సంవత్సరాల మూడు నెలలు (సెక్షన్ 282(1); పాత 148). పన్ను సంవత్సరం ముగింపు నుంచి ఒక సంవత్సరం లోపు వీటిలో ఏ నోటీసూ రాదు (సెక్షన్ 282(3)).',
            'సవరణ (rectification): ఉత్తర్వు లేదా సమాచారం జారీ అయిన ఆర్థిక సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాలు (సెక్షన్ 287(8); పాత 154).',
        ]),
        ('నమ్మే ముందు', [
            'ఈ పేజీ పన్ను సంవత్సరం 2026-27 నుంచి. అంతకు ముందు సంవత్సరాలకు ఆదాయపు పన్ను చట్టం, 1961, 2025 చట్టం మార్పు నియమాలు (సెక్షన్ 536) నిర్ణయిస్తాయి: చార్టర్డ్ అకౌంటెంట్\u200cతో సరిచూసుకోండి.',
            'అప్పీలు లేదా కోర్టు ఉత్తర్వు, లేదా ఆమోద ప్యానెల్ (Approving Panel) ఆదేశాలను అమలు చేయడానికి నోటీసు ఎప్పుడైనా రావచ్చు (సెక్షన్ 283, ఆర్థిక చట్టం, 2026 మార్చింది).',
            'చివరి రోజు ఎలా లెక్కించాలి, నోటీసుపై ఏ తేదీ లెక్క, ఆలస్యంగా వచ్చిన నోటీసు చెల్లుతుందా అనేది కోర్టులు నిర్ణయిస్తాయి. తేదీ దగ్గరగా ఉంటే చార్టర్డ్ అకౌంటెంట్\u200cను కలవండి, జవాబు మాత్రం గడువులోనే ఇవ్వండి.',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'పన్ను సంవత్సరం, మీ రిటర్న్',
    'Before 2026-27':
        '2026-27 కంటే ముందు',
    'The year the income was earned':
        'ఆదాయం వచ్చిన సంవత్సరం',
    'Date you filed the return':
        'రిటర్న్ దాఖలు చేసిన తేదీ',
    'Blank if you have not filed':
        'దాఖలు చేయకపోతే ఖాళీగా ఉంచండి',
    'The notice or order':
        'నోటీసు లేదా ఉత్తర్వు',
    'What did you get?':
        'మీకు ఏమి వచ్చింది?',
    'Nothing yet: show the dates':
        'ఇంకా ఏమీ లేదు: తేదీలు చూపించండి',
    'Intimation after processing (section 270(1))':
        'ప్రాసెసింగ్ తర్వాత సమాచారం (సెక్షన్ 270(1))',
    'Scrutiny notice (section 270(8))':
        'పరిశీలన (scrutiny) నోటీసు (సెక్షన్ 270(8))',
    'Notice to show cause (section 281)':
        'కారణం చూపమనే నోటీసు (సెక్షన్ 281)',
    'Notice about escaped income (section 280)':
        'తప్పిపోయిన ఆదాయం నోటీసు (సెక్షన్ 280)',
    'Rectification order (section 287)':
        'సవరణ (rectification) ఉత్తర్వు (సెక్షన్ 287)',
    'Date on the notice or order':
        'నోటీసు లేదా ఉత్తర్వుపై తేదీ',
    'For a scrutiny notice, the date it was served on you':
        'పరిశీలన నోటీసుకు, అది మీకు అందిన తేదీ',
    'Escaped income named in the notice':
        'నోటీసులో చెప్పిన తప్పిపోయిన ఆదాయం',
    'Blank if the notice does not say':
        'నోటీసులో లేకపోతే ఖాళీగా ఉంచండి',
    'Rectification':
        'సవరణ (rectification)',
    'Date of the order or intimation being corrected':
        'సవరిస్తున్న ఉత్తర్వు లేదా సమాచారం తేదీ',
    'Only for a rectification order':
        'సవరణ ఉత్తర్వుకు మాత్రమే',
    'Time limits':
        'గడువులు',
    'Pick the tax year to see the time limits.':
        'గడువులు చూడటానికి పన్ను సంవత్సరం ఎంచుకోండి.',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ఈ పేజీ పన్ను సంవత్సరం 2026-27 నుంచి ఆదాయపు పన్ను చట్టం, 2025 గడువులను లెక్కిస్తుంది. అంతకు ముందు సంవత్సరానికి పాత చట్టం గడువులు, 2025 చట్టం మార్పు నియమాలు (సెక్షన్ 536) నిర్ణయిస్తాయి: చార్టర్డ్ అకౌంటెంట్\u200cతో సరిచూసుకోండి.',
    'Pick the tax year.':
        'పన్ను సంవత్సరం ఎంచుకోండి.',
    'Check the dates.':
        'తేదీలను సరిచూడండి.',
    'Amounts can’t be below zero.':
        'మొత్తాలు సున్నా కంటే తక్కువ ఉండకూడదు.',
    'Check the filing date: a return is filed after its tax year ends.':
        'రిటర్న్ దాఖలు తేదీని సరిచూడండి: పన్ను సంవత్సరం ముగిసిన తర్వాతే రిటర్న్ దాఖలవుతుంది.',
    'Enter the date on the notice or order.':
        'నోటీసు లేదా ఉత్తర్వుపై తేదీ ఇవ్వండి.',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'రిటర్న్ దాఖలు తేదీ ఇవ్వండి: సమాచారం, పరిశీలన నోటీసుల గడువు దాని నుంచే లెక్కిస్తారు.',
    'Enter the date of the order or intimation being corrected.':
        'సవరిస్తున్న ఉత్తర్వు లేదా సమాచారం తేదీ ఇవ్వండి.',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'తేదీలను సరిచూడండి: నోటీసు రిటర్న్ తర్వాత వస్తుంది, సవరణ అది సవరించే ఉత్తర్వు తర్వాత వస్తుంది.',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'సెక్షన్ 270(4): రిటర్న్ దాఖలు చేసిన ఆర్థిక సంవత్సరం ముగింపు నుంచి తొమ్మిది నెలల తర్వాత ఏ సమాచారమూ రాదు.',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'సెక్షన్ 270(9): రిటర్న్ దాఖలు చేసిన ఆర్థిక సంవత్సరం ముగింపు నుంచి మూడు నెలల తర్వాత ఏ పరిశీలన నోటీసూ రాదు.',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'సెక్షన్ 287(8): సవరిస్తున్న ఉత్తర్వు లేదా సమాచారం ఆర్థిక సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాల తర్వాత ఏ సవరణా ఉండదు.',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ప్రతి దశకు చివరి తేదీ, ఆదాయపు పన్ను చట్టం, 2025 నిర్ణయించినట్లు.',
    'Days to spare':
        'మిగిలిన రోజులు',
    'Days after the last date':
        'చివరి తేదీ తర్వాత రోజులు',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'మీ రిటర్న్\u200cకు నోటీసు ఇవ్వగల అతి ముందు తేదీ (సెక్షన్ 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'మీ రిటర్న్\u200cకు నోటీసు ఇవ్వగల అతి చివరి తేదీ (సెక్షన్ 280(1)(c))',
    'Needs the filing date':
        'రిటర్న్ దాఖలు తేదీ కావాలి',
    'Intimation after processing, last date (section 270(4))':
        'ప్రాసెసింగ్ తర్వాత సమాచారం, చివరి తేదీ (సెక్షన్ 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'పరిశీలన నోటీసు, చివరి తేదీ (సెక్షన్ 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'కారణం చూపమనే లేదా తప్పిపోయిన ఆదాయం నోటీసు, దీనికి ముందు కాదు (సెక్షన్ 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'కారణం చూపమనే నోటీసు, చివరి తేదీ (సెక్షన్ 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'కారణం చూపమనే నోటీసు, పెద్ద మొత్తం తప్పిపోయిన ఆదాయం (సెక్షన్ 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'తప్పిపోయిన ఆదాయం నోటీసు, చివరి తేదీ (సెక్షన్ 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'తప్పిపోయిన ఆదాయం నోటీసు, పెద్ద మొత్తం తప్పిపోయిన ఆదాయం (సెక్షన్ 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'సవరణ, చివరి తేదీ (సెక్షన్ 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'రిటర్న్ దాఖలు తేదీ లేకుండా సమాచారం, పరిశీలన నోటీసుల గడువు లెక్కించలేం.',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'అప్పీలు లేదా కోర్టు ఉత్తర్వు, లేదా ఆమోద ప్యానెల్ (Approving Panel) ఆదేశాలను అమలు చేయడానికి నోటీసు తర్వాత కూడా రావచ్చు (సెక్షన్ 283, ఆర్థిక చట్టం, 2026 మార్చింది).',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'నోటీసు లేదా ఉత్తర్వు గడువు దాటి వస్తే, మీ జవాబులో ఆ విషయం రాయండి, చార్టర్డ్ అకౌంటెంట్\u200cకు చూపించండి: ఈ పేజీ చట్టంపై అవగాహన, మీ కేసుపై తీర్పు కాదు.',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'చట్టంపై మా అవగాహనతో లెక్కించాం: పన్ను సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాలు 31 మార్చితో, నాలుగు సంవత్సరాల మూడు నెలలు 30 జూన్\u200cతో ముగుస్తాయి. పరిశీలన నోటీసుకు చట్టం అది మీకు అందిన రోజును లెక్కిస్తుంది; మిగతావాటికి అది జారీ అయిన రోజును.',
    'Value':
        'విలువ',
    'Notice explainer':
        'నోటీసు వివరణ',
    'Appeal deadline and fee calculator':
        'అప్పీలు చివరి తేదీ, ఫీజు',
    'Intimation checker':
        'సమాచారం (intimation) తనిఖీ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'పన్ను సంవత్సరం $1$2$3 గడువులు'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'గడువు లోపలే, అది $1$2$3 వరకు'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'గడువు తర్వాత, అది $1$2$3న ముగిసింది'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'గడువులోనే, తప్పిపోయిన ఆదాయం $1$2$3 లేదా ఎక్కువైతే మాత్రమే'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'చట్టం అనుమతించే దానికంటే ముందు: $1$2$3 కంటే ముందు కాదు'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'సెక్షన్ 282(2): పన్ను సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాలు, లేదా తప్పిపోయిన ఆదాయం $1 లేదా ఎక్కువైతే ఆరు సంవత్సరాలు.'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'సెక్షన్ 282(1): పన్ను సంవత్సరం ముగింపు నుంచి నాలుగు సంవత్సరాల మూడు నెలలు, లేదా తప్పిపోయిన ఆదాయం $1 లేదా ఎక్కువైతే ఆరు సంవత్సరాల మూడు నెలలు.'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'పెద్ద మొత్తం తప్పిపోయిన ఆదాయం అంటే $1 లేదా ఎక్కువ (సెక్షన్ 282(1)(b), (2)(b)). సెక్షన్ 280 నోటీసుకు అధికారి దగ్గర దాన్ని చూపే ఖాతాలు, పత్రాలు లేదా ఆధారాలు కూడా ఉండాలి.'),
    ('^(\\d+) days?$',
     '$1 రోజులు'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
