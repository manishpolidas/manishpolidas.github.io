"""Telugu page te/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='బోనస్, డివిడెండ్ స్ట్రిప్పింగ్ చెకర్',
    title='బోనస్, డివిడెండ్ స్ట్రిప్పింగ్: మీ నష్టం లెక్కలోకి రాదా? (సెక్షన్ 175), తెలుగులో' + " | " + C.SITE_NAME,
    desc='రికార్డ్ తేదీకి కొద్దిగా ముందు షేర్లు లేదా యూనిట్లు కొని నష్టానికి అమ్మారా? సెక్షన్ 175 నష్టాన్ని వదిలేస్తుందా, బోనస్ యూనిట్లకు ఎంత ఖర్చు వస్తుందో చూడండి.',
    blurb='రికార్డ్ తేదీకి ముందు కొని నష్టానికి అమ్మారా? నష్టం లెక్కలోకి వస్తుందా, బోనస్ యూనిట్ల ఖర్చు చూడండి.',
    h1='బోనస్, డివిడెండ్ స్ట్రిప్పింగ్ చెకర్',
    lede='సంవత్సరం ముగిసేలోపు నష్టాలు బుక్ చేస్తున్నారా? రికార్డ్ తేదీకి కొద్దిగా ముందు కొని, ఆ వెంటనే అమ్మిన షేర్లు లేదా యూనిట్లపై నష్టం లెక్కలోకి రాకపోవచ్చు. తేదీలు, మొత్తాలు ఇవ్వండి; సెక్షన్ 175 వర్తిస్తుందా, నష్టంలో ఎంత వదిలేస్తారు, ఎంత లెక్కలోకి వస్తుంది, బోనస్ షేర్లు లేదా యూనిట్లకు ఎంత ఖర్చు వస్తుందో చూడండి.',
    small='ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 175(8) నుండి (10) ప్రకారం, పన్ను సంవత్సరం 2026-27 లేదా తర్వాత జరిగే అమ్మకానికి. డివిడెండ్ లేదా ఆదాయం మీకు పన్ను మినహాయింపు పొందిందా అన్నది మీ జవాబు; ఈ పేజీ దాన్ని తనిఖీ చేయదు.' + " " + SHORT,
    secs=[
        ('లెక్క ఎలా వేస్తారు', [
            'కొనుగోలు గడువు: రికార్డ్ తేదీకి {P} నెలల ముందు నుండి రికార్డ్ తేదీ వరకు. అమ్మకం గడువు: రికార్డ్ తేదీ నుండి, డివిడెండ్ లేదా ఆదాయంలో షేర్లు, ఇతర సెక్యూరిటీలకు {S} నెలలు, యూనిట్లకు {U} నెలలు, బోనస్\u200cలో {B} నెలల వరకు. ఏదైనా గడువు బయట అయితే నియమం వర్తించదు, మీ నష్టం లెక్కలోకి వస్తుంది.'.format(**_F),
            'డివిడెండ్ లేదా ఆదాయం: ఆదాయపు పన్ను చట్టం, 2025 సెక్షన్ 175(8) ఆ డివిడెండ్ లేదా ఆదాయం మీకు పన్ను లేనిదైతేనే నష్టాన్ని వదిలేస్తుంది, అదీ ఆ మొత్తం వరకే. మిగతా నష్టం లెక్కలోకి వస్తుంది.',
            'బోనస్: అమ్మిన రోజున మీ దగ్గర కొన్ని బోనస్ షేర్లు లేదా యూనిట్లు ఉంటే సెక్షన్ 175(9) మొత్తం నష్టాన్ని వదిలేస్తుంది. సెక్షన్ 175(10) ఈ నష్టాన్ని ఆ బోనస్ షేర్లు లేదా యూనిట్ల ఖర్చుగా చేస్తుంది, కాబట్టి వాటిని అమ్మినప్పుడు ఇది తిరిగి వస్తుంది.',
        ]),
        ('ఇవి చూసుకోండి', [
            'రికార్డ్ తేదీన లేదా గడువు చివరి రోజున కొనడం లేదా అమ్మడం ఇక్కడ గడువు లోపలే లెక్కించాం; రోజులు ఎలా లెక్కించాలో చట్టం చెప్పదు, కాబట్టి ఒక రోజు తేడా ఉంచితే సందేహం ఉండదు. ఖర్చును అన్ని బోనస్ షేర్లు లేదా యూనిట్లపై సమానంగా పంచాం.',
            'డివిడెండ్, మ్యూచువల్ ఫండ్ ఆదాయంపై సాధారణంగా మీ చేతిలో పన్ను పడుతుంది; అప్పుడు సెక్షన్ 175(8) వర్తించదు. 1 ఏప్రిల్ 2026కి ముందు అమ్మకానికి ఆదాయపు పన్ను చట్టం, 1961 సెక్షన్ 94(7), (8)లో ఇలాంటి నియమాలే ఉండేవి.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'మీరు ఏం కొన్నారు, ఏం అమ్మారు',
    'What came on the record date?':
        'రికార్డ్ తేదీన ఏం వచ్చింది?',
    'A dividend or income':
        'డివిడెండ్ లేదా ఆదాయం',
    'Bonus shares or units':
        'బోనస్ షేర్లు లేదా యూనిట్లు',
    'What did you buy?':
        'మీరు ఏం కొన్నారు?',
    'Shares or other securities':
        'షేర్లు లేదా ఇతర సెక్యూరిటీలు',
    'Units':
        'యూనిట్లు',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'యూనిట్లు: మ్యూచువల్ ఫండ్, REIT లేదా InvIT, లేదా AIFవి',
    'Date you bought':
        'కొన్న తేదీ',
    'Record date':
        'రికార్డ్ తేదీ',
    'The date the company or fund fixed for the dividend, income or bonus':
        'డివిడెండ్, ఆదాయం లేదా బోనస్ కోసం కంపెనీ లేదా ఫండ్ నిర్ణయించిన తేదీ',
    'Date you sold':
        'అమ్మిన తేదీ',
    'Leave it blank to see what happens if you sell today.':
        'ఖాళీగా వదిలితే ఈరోజు అమ్మితే ఏమవుతుందో కనిపిస్తుంది.',
    'The amounts':
        'మొత్తాలు',
    'Loss on the sale':
        'అమ్మకంపై నష్టం',
    'What you paid for the shares or units you sold, minus what you got for them':
        'అమ్మిన షేర్లు లేదా యూనిట్లకు మీరు చెల్లించిన దాని నుండి అమ్మకంలో వచ్చింది తీసివేసి',
    'Dividend or income received on them':
        'వాటిపై వచ్చిన డివిడెండ్ లేదా ఆదాయం',
    'Dividend: what was paid on the shares or units you sold':
        'డివిడెండ్: అమ్మిన షేర్లు లేదా యూనిట్లపై చెల్లించినది',
    'Was that dividend or income exempt from tax for you?':
        'ఆ డివిడెండ్ లేదా ఆదాయం మీకు పన్ను లేనిదా?',
    'No, it is taxed':
        'కాదు, దానిపై పన్ను పడుతుంది',
    'Yes, it is exempt':
        'అవును, పన్ను లేదు',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'డివిడెండ్, మ్యూచువల్ ఫండ్ ఆదాయం సాధారణంగా మీ ఆదాయంలో కలిసి దానిపై పన్ను పడుతుంది',
    'Bonus shares or units you still hold on the sale day':
        'అమ్మిన రోజున మీ దగ్గర మిగిలిన బోనస్ షేర్లు లేదా యూనిట్లు',
    'Bonus: how many of the free ones you kept':
        'బోనస్: ఉచితంగా వచ్చిన వాటిలో ఎన్ని ఉంచుకున్నారు',
    'Enter the date you bought, the record date and the date you sold.':
        'కొన్న తేదీ, రికార్డ్ తేదీ, అమ్మిన తేదీ ఇవ్వండి.',
    'Is the loss ignored?':
        'నష్టం లెక్కలోకి రాదా?',
    'Plan your tax-loss harvesting':
        'ట్యాక్స్-లాస్ హార్వెస్టింగ్ ప్లాన్ చేసుకోండి',
    'Tax on your dividends':
        'మీ డివిడెండ్\u200cపై పన్ను',
    'The rules did not load. Reload the page.':
        'నియమాలు లోడ్ కాలేదు. పేజీని మళ్లీ తెరవండి.',
    'The sale date is before the date you bought.':
        'అమ్మిన తేదీ కొన్న తేదీకి ముందుది.',
    'The amount can’t be below zero.':
        'మొత్తం సున్నా కంటే తక్కువ ఉండకూడదు.',
    'Enter your loss on the sale.':
        'అమ్మకంపై మీ నష్టం ఇవ్వండి.',
    'No sale date entered, so today’s date is used.':
        'అమ్మిన తేదీ ఇవ్వలేదు, కాబట్టి ఈరోజు తేదీ తీసుకున్నాం.',
    'You bought after the record date, so this record date does not touch the sale.':
        'మీరు రికార్డ్ తేదీ తర్వాత కొన్నారు, కాబట్టి ఈ రికార్డ్ తేదీ ఈ అమ్మకాన్ని తాకదు.',
    'You sold before the record date.':
        'మీరు రికార్డ్ తేదీకి ముందే అమ్మారు.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'డివిడెండ్ లేదా ఆదాయంపై మీ చేతిలో పన్ను పడుతుంది, కాబట్టి సెక్షన్ 175(8) వర్తించదు.',
    'No dividend or income was received on these, so nothing is ignored.':
        'వీటిపై డివిడెండ్ లేదా ఆదాయం ఏదీ రాలేదు, కాబట్టి ఏదీ వదిలేయరు.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'మీ దగ్గర ఇక బోనస్ షేర్లు లేదా యూనిట్లు ఏవీ లేవు, కాబట్టి సెక్షన్ 175(9) వర్తించదు.',
    'Exempt dividend or income':
        'పన్ను లేని డివిడెండ్ లేదా ఆదాయం',
    'Dividend or income (taxed)':
        'డివిడెండ్ లేదా ఆదాయం (పన్ను పడేది)',
    'Loss ignored':
        'లెక్కలోకి రాని నష్టం',
    'Loss you can still set off':
        'మీరు ఇంకా సెట్ ఆఫ్ (set off) చేసుకోగల నష్టం',
    'Cost of the bonus shares or units you hold':
        'మీ దగ్గరున్న బోనస్ షేర్లు లేదా యూనిట్ల ఖర్చు',
    'Cost per bonus share or unit':
        'ఒక్కో బోనస్ షేర్ లేదా యూనిట్ ఖర్చు',
    'Buying window':
        'కొనుగోలు గడువు',
    'Selling window':
        'అమ్మకం గడువు',
    'Safe to sell from':
        'ఈ తేదీ నుండి అమ్మడం సురక్షితం',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'సెక్షన్ 175(9) వర్తిస్తుంది: మొత్తం నష్టం లెక్కలోకి రాదు, అది మీ బోనస్ షేర్లు లేదా యూనిట్ల ఖర్చు అవుతుంది.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'సెక్షన్ 175(8) వర్తిస్తుంది: పన్ను లేని డివిడెండ్ లేదా ఆదాయం మొత్తం వరకు నష్టం లెక్కలోకి రాదు.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'పన్ను లేని డివిడెండ్ లేదా ఆదాయం వరకు ఉన్న నష్టం భాగం మాత్రమే లెక్కలోకి రాదు; మిగతాది మూలధన నష్టంగా లెక్కలోకి వస్తుంది.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'బోనస్ షేర్లు లేదా యూనిట్లు అమ్మినప్పుడు ఈ ఖర్చు అమ్మకపు ధర నుండి తీసివేస్తారు, కాబట్టి వదిలేసిన నష్టం అప్పుడు తిరిగి వస్తుంది.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'ఖర్చును బోనస్ షేర్లు లేదా యూనిట్లపై ఎలా పంచాలో చట్టం చెప్పదు; ఇక్కడ సమానంగా పంచాం.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'రికార్డ్ తేదీన, లేదా గడువు చివరి రోజున కొనడం లేదా అమ్మడం ఇక్కడ గడువు లోపలే లెక్కించాం; రోజులు ఎలా లెక్కించాలో చట్టం చెప్పదు.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1న కొన్నారు, కొనుగోలు గడువుకు ముందు; అది $2న మొదలవుతుంది.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1న అమ్మారు, అమ్మకం గడువు తర్వాత; అది $2న ముగుస్తుంది.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'మీ నష్టం లెక్కలోకి వస్తుంది: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'లెక్కలోకి రాని నష్టం: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'పన్ను సంవత్సరం $1లో ఈ నష్టం బుక్ చేసినా పని చేయదు: అది లెక్కలోకి రాదు. $2 నుండి అమ్మకం నియమం బయట ఉంటుంది, పన్ను సంవత్సరం $3లో.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 నుండి అమ్మకం నియమం బయట ఉంటుంది, అయినా పన్ను సంవత్సరం $2లోనే పడుతుంది.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1కి ముందు అమ్మకానికి ఆదాయపు పన్ను చట్టం, $2 సెక్షన్ 94(7), (8)లో ఇలాంటి నియమాలే ఉండేవి.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 నుండి $2 వరకు'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'కొనుగోలు గడువు: $1 నుండి $2 వరకు'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'అమ్మకం గడువు: $1 నుండి $2 వరకు'),
    (r"^Safe to sell from: " + D + r"$",
     'ఈ తేదీ నుండి అమ్మడం సురక్షితం: $1'),
]
