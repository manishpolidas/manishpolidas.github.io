"""Telugu page te/bond-debenture-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/bond_debenture.py (the form and the page; the holding period, the section 76 date,
the carry-forward years and the TDS row in RULES, read here too), static/t/bond-tax.js (the results). Generated
for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.bond_debenture import LTR, NPR, RULES, THR, TDSR

# The figures, from the English page's data: 12 months, the 12.5% rate, the TDS rate, limit and no-PAN rate,
# the 23 July 2024 date of section 76 (day and year; the month is a word) and the carry-forward years.
_F = dict(M=RULES["listed"], R=LTR, T=TDSR, X=THR, N=NPR, CD=int(RULES["cut"][8:]), CY=RULES["cut"][:4],
          Y=RULES["carry"], TY=C.TAX_YEAR)

PAGE = dict(
    name='బాండ్లు, డిబెంచర్లపై పన్ను కాలిక్యులేటర్',
    title='బాండ్లు, డిబెంచర్లపై పన్ను కాలిక్యులేటర్: లిస్టెడ్, లిస్ట్ కాని, మార్కెట్-లింక్డ్, తెలుగులో' + " | " + C.SITE_NAME,
    desc='బాండ్, డిబెంచర్, మార్కెట్-లింక్డ్ డిబెంచర్ లేదా జీరో-కూపన్ బాండ్ అమ్మారా, రిడీమ్ అయిందా? లాభం స్వల్పకాలికమా దీర్ఘకాలికమా, దానిపై, వడ్డీపై పన్ను చూడండి.',
    blurb='లిస్టెడ్, లిస్ట్ కాని, మార్కెట్-లింక్డ్ లేదా జీరో-కూపన్: స్వల్పకాలికమా దీర్ఘకాలికమా, లాభంపై, వడ్డీపై పన్ను, TDS.',
    h1='బాండ్లు, డిబెంచర్లపై పన్ను కాలిక్యులేటర్',
    lede='మీ దగ్గర ఏముందో ఎంచుకోండి, ఎంత కట్టారు, ఎంత వచ్చింది, తేదీలు, సంవత్సరపు వడ్డీ నమోదు చేయండి. లాభం స్వల్పకాలికమా దీర్ఘకాలికమా, ప్రతి విధానంలో దానిపై, వడ్డీపై పన్ను, వడ్డీపై TDS చూడండి.',
    small='పెట్టుబడిగా బాండ్ ఉంచిన నివాసి వ్యక్తి కోసం, {CD} జూలై {CY} నుంచి పన్ను సంవత్సరం {TY} చివరి వరకు అమ్మకాలపై. పన్ను అంటే లాభంతో, లేకుండా, తర్వాత వడ్డీ కలిపి, ఆ సంవత్సరం మీ పన్నులో తేడా, రిబేట్, సర్\u200cఛార్జ్, సెస్\u200cతో సహా.'.format(**_F) + " " + SHORT,
    secs=[
        ('లెక్క ఎలా వేస్తారు', [
            'లాభం = వచ్చిన మొత్తం నుంచి కట్టిన ధర, అమ్మకపు ఖర్చు తీసివేసి, ఇండెక్సేషన్ లేకుండా (సెక్షన్ 72). లిస్టెడ్ బాండ్ లేదా డిబెంచర్, లేదా జీరో-కూపన్ బాండ్, {M} నెలల కంటే ఎక్కువ ఉంచితే దీర్ఘకాలికం (సెక్షన్ 2(101)), దానిపై {R} పన్ను (సెక్షన్ 197).'.format(**_F),
            'మార్కెట్-లింక్డ్ డిబెంచర్, {CD} జూలై {CY} నుంచి అమ్మిన, రిడీమ్ అయిన లేదా మెచ్యూర్ అయిన లిస్ట్ కాని బాండ్ లేదా డిబెంచర్, ఎప్పుడూ స్వల్పకాలికమే (సెక్షన్ 76). స్వల్పకాలిక లాభం మీ ఆదాయంలో కలుస్తుంది, స్లాబ్ రేట్లలో పన్ను.'.format(**_F),
            'వడ్డీపై అది వచ్చిన సంవత్సరంలోనే స్లాబ్ రేట్లలో పన్ను. సంవత్సరంలో {X} దాటితే చెల్లించేవారు {T} TDS కోస్తారు (సెక్షన్ 393(1)), PAN లేకపోతే {N}; ఇది మీ పన్నులోనే లెక్కకు వస్తుంది.'.format(**_F),
        ]),
        ('ఇవి గమనించండి', [
            'ఇక్కడ జీరో-కూపన్ బాండ్ అంటే కేంద్ర ప్రభుత్వం నోటిఫై చేసినది (సెక్షన్ 2(112)). ఈ పేజీ సెక్షన్ 76ను లిస్ట్ కాని జీరో-కూపన్ బాండ్\u200cకూ వర్తిస్తుందని చదువుతుంది; పన్ను నిపుణుడిని అడగండి.',
            'పన్ను లేని బాండ్ల వడ్డీకి మినహాయింపు ఉంది: వడ్డీ ఖాళీగా వదలండి. రెండు కూపన్ తేదీల మధ్య అమ్మిన లిస్టెడ్ బాండ్ ధరను కాంట్రాక్ట్ నోట్\u200cలో ఉన్నట్టే నమోదు చేయండి; ధరలోని వడ్డీపై పన్ను ఇక్కడ లెక్కించలేదు.',
            'నష్టాన్ని మూలధన లాభాల నుంచి తీసివేయవచ్చు (దీర్ఘకాలిక నష్టం దీర్ఘకాలిక లాభాల నుంచి మాత్రమే), {Y} పన్ను సంవత్సరాల వరకు ముందుకు తీసుకెళ్లవచ్చు. పన్ను సంవత్సరం {TY}కి ముందు అమ్మకాలకు ఇవే నియమాలు ఆదాయపు పన్ను చట్టం, 1961లో ఉండేవి.'.format(**_F),
        ]),
    ])

W = {}

E = {
    'The bond or debenture':
        'బాండ్ లేదా డిబెంచర్',
    'What you held':
        'మీ దగ్గర ఏముంది',
    'Listed bond or debenture':
        'లిస్టెడ్ బాండ్ లేదా డిబెంచర్',
    'Unlisted bond or debenture':
        'లిస్ట్ కాని బాండ్ లేదా డిబెంచర్',
    'Market-linked debenture':
        'మార్కెట్-లింక్డ్ డిబెంచర్',
    'Zero-coupon bond, listed':
        'జీరో-కూపన్ బాండ్, లిస్టెడ్',
    'Zero-coupon bond, not listed':
        'జీరో-కూపన్ బాండ్, లిస్ట్ కానిది',
    'Date you bought it':
        'కొన్న తేదీ',
    'The day it was allotted to you, or the day you bought it':
        'మీకు కేటాయించిన రోజు, లేదా మీరు కొన్న రోజు',
    'What you paid':
        'మీరు ఎంత కట్టారు',
    'The price, plus brokerage when you bought':
        'ధర, కొన్నప్పటి బ్రోకరేజ్ కలిపి',
    'Date you sold it, or it was redeemed or matured':
        'అమ్మిన, రిడీమ్ అయిన లేదా మెచ్యూర్ అయిన తేదీ',
    'What you got':
        'మీకు ఎంత వచ్చింది',
    'The sale price or the redemption amount, without the interest':
        'అమ్మకపు ధర లేదా రిడెంప్షన్ మొత్తం, వడ్డీ లేకుండా',
    'Costs of selling':
        'అమ్మకపు ఖర్చులు',
    'Brokerage and charges':
        'బ్రోకరేజ్, ఛార్జీలు',
    'Interest you got in that tax year':
        'ఆ పన్ను సంవత్సరంలో వచ్చిన వడ్డీ',
    'Coupons paid on this bond or debenture in the year; blank if none':
        'సంవత్సరంలో ఈ బాండ్ లేదా డిబెంచర్\u200cపై వచ్చిన కూపన్లు; లేకపోతే ఖాళీగా వదలండి',
    'Tax on your bond':
        'మీ బాండ్\u200cపై పన్ను',
    'Pick what you held and enter the dates and the amounts.':
        'మీ దగ్గర ఏముందో ఎంచుకుని తేదీలు, మొత్తాలు నమోదు చేయండి.',
    'TDS rates on interest and more':
        'వడ్డీ, ఇతర చెల్లింపులపై TDS రేట్లు',
    'Short or long-term, any asset':
        'స్వల్పకాలికమా దీర్ఘకాలికమా, ఏ ఆస్తికైనా',
    'Enter both dates, what you paid and what you got.':
        'రెండు తేదీలు, మీరు ఎంత కట్టారు, ఎంత వచ్చింది నమోదు చేయండి.',
    'The sale date is before the purchase date. Check both dates.':
        'అమ్మిన తేదీ కొన్న తేదీ కంటే ముందుంది. రెండు తేదీలూ సరిచూడండి.',
    'A market-linked debenture’s gain is always short-term (section 76).':
        'మార్కెట్-లింక్డ్ డిబెంచర్ లాభం ఎప్పుడూ స్వల్పకాలికమే (సెక్షన్ 76).',
    'A short-term gain is added to your income and taxed at your slab rates.':
        'స్వల్పకాలిక లాభం మీ ఆదాయంలో కలుస్తుంది, మీ స్లాబ్ రేట్లలో పన్ను పడుతుంది.',
    'A zero-coupon bond pays no interest: the whole difference at maturity is a capital gain. Only a bond the Central Government has notified counts (section 2(112)).':
        'జీరో-కూపన్ బాండ్\u200cపై వడ్డీ రాదు: మెచ్యూరిటీలో వచ్చే మొత్తం తేడా మూలధన లాభమే. కేంద్ర ప్రభుత్వం నోటిఫై చేసిన బాండ్ మాత్రమే లెక్కకు వస్తుంది (సెక్షన్ 2(112)).',
    'This page reads section 76 as covering an unlisted zero-coupon bond too. Check with a tax professional.':
        'ఈ పేజీ సెక్షన్ 76ను లిస్ట్ కాని జీరో-కూపన్ బాండ్\u200cకూ వర్తిస్తుందని చదువుతుంది. పన్ను నిపుణుడిని అడగండి.',
    'No gain and no loss':
        'లాభమూ లేదు, నష్టమూ లేదు',
    'Long-term loss':
        'దీర్ఘకాలిక నష్టం',
    'Short-term loss':
        'స్వల్పకాలిక నష్టం',
    'Gain':
        'లాభం',
    'Loss':
        'నష్టం',
    'Tax on the gain, new regime':
        'లాభంపై పన్ను, కొత్త విధానం',
    'Tax on the gain, old regime':
        'లాభంపై పన్ను, పాత విధానం',
    'Tax on the interest, new regime':
        'వడ్డీపై పన్ను, కొత్త విధానం',
    'Tax on the interest, old regime':
        'వడ్డీపై పన్ను, పాత విధానం',
    'TDS on the interest':
        'వడ్డీపై TDS',
    'On the gain':
        'లాభంపై',
    'On the interest':
        'వడ్డీపై',
}

P = [
    (r"^This calculator is for sales from " + D + r", when the current rules began\.$",
     'ఈ కాలిక్యులేటర్ $1 నుంచి జరిగిన అమ్మకాల కోసం, అప్పుడే ప్రస్తుత నియమాలు మొదలయ్యాయి.'),
    (r"^This calculator covers sales up to the end of tax year (\d{4}-\d{2})\.$",
     'ఈ కాలిక్యులేటర్ పన్ను సంవత్సరం $1 చివరి వరకు అమ్మకాల కోసం.'),
    (r"^An unlisted bond or debenture sold or redeemed from " + D + r" is always short-term \(section 76\)\.$",
     '$1 నుంచి అమ్మిన లేదా రిడీమ్ అయిన లిస్ట్ కాని బాండ్ లేదా డిబెంచర్ ఎప్పుడూ స్వల్పకాలికమే (సెక్షన్ 76).'),
    (r"^Held more than (\d+) months, so long-term \(section 2\(101\)\)\.$",
     '$1 నెలల కంటే ఎక్కువ ఉంచారు, అందుకే దీర్ఘకాలికం (సెక్షన్ 2(101)).'),
    (r"^Held (\d+) months or less, so short-term \(section 2\(101\)\)\.$",
     '$1 నెలలు లేదా అంతకంటే తక్కువ ఉంచారు, అందుకే స్వల్పకాలికం (సెక్షన్ 2(101)).'),
    (r"^A long-term gain on a bond or debenture gets no indexation; it is taxed at " + RATE + r" \(section 197\)\.$",
     'బాండ్ లేదా డిబెంచర్ దీర్ఘకాలిక లాభానికి ఇండెక్సేషన్ లేదు; దానిపై $1 పన్ను (సెక్షన్ 197).'),
    (r"^A short-term loss can be set off against any capital gain, a long-term loss only against long-term gains\. What is left is carried forward for up to (\d+) tax years \(sections 108 and 111\)\.$",
     'స్వల్పకాలిక నష్టాన్ని ఏ మూలధన లాభం నుంచైనా తీసివేయవచ్చు, దీర్ఘకాలిక నష్టాన్ని దీర్ఘకాలిక లాభాల నుంచి మాత్రమే. మిగిలినది $1 పన్ను సంవత్సరాల వరకు ముందుకు వెళ్తుంది (సెక్షన్లు 108, 111).'),
    (r"^TDS on interest from one payer is " + RATE + r" once it is above " + A + r" in the year \(section 393\(1\)\), " + RATE + r" without a PAN\. It is part of your tax, not extra: claim it in your return\.$",
     'ఒకే చెల్లింపుదారు నుంచి సంవత్సరంలో వడ్డీ $2 దాటితే $1 TDS కోస్తారు (సెక్షన్ 393(1)), PAN లేకుండా $3. ఇది మీ పన్నులో భాగమే, అదనం కాదు: రిటర్న్\u200cలో క్లెయిమ్ చేయండి.'),
    (r"^Long-term gain: " + EM + A + EM2 + r"$",
     'దీర్ఘకాలిక లాభం: $1$2$3'),
    (r"^Long-term loss: " + EM + A + EM2 + r"$",
     'దీర్ఘకాలిక నష్టం: $1$2$3'),
    (r"^Short-term gain: " + EM + A + EM2 + r"$",
     'స్వల్పకాలిక లాభం: $1$2$3'),
    (r"^Short-term loss: " + EM + A + EM2 + r"$",
     'స్వల్పకాలిక నష్టం: $1$2$3'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 కి ముందు పన్ను సంవత్సరాలకు ఇవే నియమాలు ఆదాయపు పన్ను చట్టం, $2 లో ఉండేవి.'),
]
