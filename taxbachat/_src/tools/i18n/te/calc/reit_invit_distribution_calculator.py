"""Telugu page te/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT మరియు InvIT పేఅవుట్\u200cపై పన్ను',
    title='REIT మరియు InvIT పేఅవుట్ పన్ను కాలిక్యులేటర్: పన్ను పడేది, మినహాయింపు మరియు కొత్త ఖర్చు, తెలుగులో' + " | " + C.SITE_NAME,
    desc='REIT లేదా InvIT పేఅవుట్\u200cను వడ్డీ, డివిడెండ్, అద్దె, వాపసుగా విడదీయండి: దేనిపై పన్ను, ఏది మినహాయింపు, TDS, ఒక్కో యూనిట్ కొత్త ఖర్చు చూడండి.',
    blurb='REIT లేదా InvIT పేఅవుట్\u200cను విడదీయండి: పన్ను పడే భాగం, మినహాయింపు భాగం, TDS మరియు ఒక్కో యూనిట్ కొత్త ఖర్చు.',
    h1='REIT మరియు InvIT పేఅవుట్: దేనిపై పన్ను ఉంది, దేనిపై లేదు',
    lede='REIT లేదా InvIT మీకు భాగాలుగా చెల్లిస్తుంది: వడ్డీ, డివిడెండ్, అద్దె మరియు అప్పు వాపసు. ప్రతి భాగం ట్రస్ట్\u200cలో ఉన్న స్వభావాన్నే నిలుపుకుంటుంది, కాబట్టి కొన్నిటిపై పన్ను పడుతుంది, కొన్నిటిపై పడదు. ట్రస్ట్ స్టేట్\u200cమెంట్ నుంచి భాగాలను నమోదు చేసి పన్ను పడే మరియు మినహాయింపు మొత్తాలు, TDS, అదనపు పన్ను మరియు ఒక్కో యూనిట్ కొత్త ఖర్చు చూడండి.',
    small='ప్రతి భాగం ట్రస్ట్\u200cలో ఉన్న స్వభావాన్నే నిలుపుకుంటుంది (ఆదాయపు పన్ను చట్టం, 2025, సెక్షన్ 223(1)). పన్ను పడే భాగాలు ఇతర మార్గాల నుంచి ఆదాయం, మీ స్లాబ్ రేటుపై; అదనపు పన్ను అంటే అవి కలిపి మరియు లేకుండా ఏడాది పన్నులో తేడా, సెస్\u200cతో కలిపి. నివాసికి, 2026-27 రేట్లతో.' + " " + SHORT,
    secs=[
        ('లెక్క ఎలా వేస్తారు', [
            'పేఅవుట్\u200cలోని ప్రతి భాగం ట్రస్ట్\u200cలో ఉన్న స్వభావాన్నే నిలుపుకుంటుంది (ఆదాయపు పన్ను చట్టం, 2025, సెక్షన్ 223(1)). ట్రస్ట్\u200cకు తన ప్రాజెక్ట్ కంపెనీల నుంచి వచ్చిన వడ్డీ, REIT\u200cకు నేరుగా సొంత ఆస్తి నుంచి వచ్చిన అద్దె, సెక్షన్ 200 తక్కువ రేటు ఎంచుకున్న కంపెనీ డివిడెండ్ మీ స్లాబ్ రేటుపై పన్ను పడతాయి. మిగతాది మినహాయింపు (Schedule V, Sl. 5).',
            'అప్పు లేదా మూలధనం వాపసు మొదట ఆదాయం కాదు: అది ఒక్కో యూనిట్\u200cకు మీ ఖర్చు నుంచి తగ్గుతుంది (సెక్షన్ 72(4)). జారీ అయినప్పటి నుంచి ఒక యూనిట్\u200cపై వాపసులు దాని ఇష్యూ ధరను దాటితే, పైన ఉన్న భాగంపై పన్ను: సెక్షన్ 92(2)(k) నిర్దిష్ట మొత్తం A − B − C.',
            'ట్రస్ట్ నివాసి వడ్డీ, అద్దె మరియు పన్ను పడే డివిడెండ్\u200cపై {T}% TDS కోస్తుంది (సెక్షన్ 393(1), Table Sl. 4(ii)). అదనపు పన్ను అంటే పన్ను పడే భాగాలు కలిపి మరియు లేకుండా ఏడాది మీ పన్నులో తేడా.'.format(**_F),
        ]),
        ('ఇవి చూసుకోండి', [
            'ట్రస్ట్ స్టేట్\u200cమెంట్ (Form 77) లేదా మీ AIS\u200cలోని విభజనను వాడండి; ఈ పేజీ దానికి నియమాలను మాత్రమే వర్తింపజేస్తుంది. జారీ నుంచి ఒక్కో యూనిట్\u200cపై వాపసులు తెలియకపోతే ట్రస్ట్\u200cను అడగండి.',
            'పన్ను పడని వాపసు మీ ఖర్చు కంటే ఎక్కువైతే ఈ పేజీ సున్నా చూపిస్తుంది; మిగతాది ఎలా పరిగణిస్తారో ఇక్కడ నిర్ణయించలేదు. ఈ పేజీ నివాసులకు; ప్రవాసులకు వేరే రేట్లు.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ఈ ఏడాది పేఅవుట్లు, మీ అన్ని యూనిట్లపై',
    'Interest':
        'వడ్డీ',
    'From the trust’s statement (Form 77) or your AIS':
        'ట్రస్ట్ స్టేట్\u200cమెంట్ (Form 77) లేదా మీ AIS నుంచి',
    'Dividend':
        'డివిడెండ్',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'డివిడెండ్ ఇచ్చే కంపెనీ సెక్షన్ 200 తక్కువ పన్ను రేటును ఎంచుకుందా?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'డివిడెండ్\u200cపై పన్ను ఉందా లేక మినహాయింపా అనేది ట్రస్ట్ స్టేట్\u200cమెంట్\u200cలో ఉంటుంది',
    'Rent':
        'అద్దె',
    'REIT only: rent from property the trust owns directly':
        'REIT మాత్రమే: ట్రస్ట్\u200cకు నేరుగా సొంతమైన ఆస్తి అద్దె',
    'Other income, exempt':
        'ఇతర ఆదాయం, మినహాయింపు',
    'Income the trust has already paid tax on':
        'ట్రస్ట్ ఇప్పటికే పన్ను కట్టిన ఆదాయం',
    'Repayment of debt or capital':
        'అప్పు లేదా మూలధనం తిరిగి చెల్లింపు',
    'Also called return of capital or capital reduction':
        'దీన్ని మూలధనం వాపసు (return of capital) లేదా మూలధన తగ్గింపు అని కూడా అంటారు',
    'Your units':
        'మీ యూనిట్లు',
    'Number of units':
        'యూనిట్ల సంఖ్య',
    'Issue price per unit':
        'ఒక్కో యూనిట్ ఇష్యూ ధర',
    'The price at which the trust first issued the unit (in the offer document)':
        'ట్రస్ట్ యూనిట్\u200cను మొదట జారీ చేసిన ధర (ఆఫర్ డాక్యుమెంట్\u200cలో)',
    'Repaid per unit in earlier years':
        'గత ఏళ్లలో ఒక్కో యూనిట్\u200cపై తిరిగి చెల్లించినది',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'యూనిట్ జారీ అయినప్పటి నుంచి ఒక్కో యూనిట్\u200cపై అప్పు లేదా మూలధనం వాపసు, మీకు లేదా ముందటి హోల్డర్లకు',
    'Taxed per unit in earlier years':
        'గత ఏళ్లలో ఒక్కో యూనిట్\u200cపై పన్ను పడినది',
    'Specified sum on each unit already taxed in an earlier year':
        'ఒక్కో యూనిట్ నిర్దిష్ట మొత్తం (specified sum) గత ఏడాది ఇప్పటికే పన్ను పడినది',
    'Your cost per unit now':
        'ఇప్పుడు ఒక్కో యూనిట్\u200cకు మీ ఖర్చు',
    'What you paid, less repayments already taken off it':
        'మీరు చెల్లించినది, ఇప్పటికే తగ్గిన వాపసులు తీసేసి',
    'Your other income':
        'మీ ఇతర ఆదాయం',
    'Other income for the year, after deductions':
        'ఏడాది ఇతర ఆదాయం, తగ్గింపుల తర్వాత',
    'Salary after the standard deduction, interest and the rest':
        'స్టాండర్డ్ డిడక్షన్ తర్వాత జీతం, వడ్డీ మరియు మిగతావి',
    'Your payout, part by part':
        'మీ పేఅవుట్, భాగాల వారీగా',
    'Enter the parts of your payout from the trust’s statement.':
        'ట్రస్ట్ స్టేట్\u200cమెంట్ నుంచి మీ పేఅవుట్ భాగాలను నమోదు చేయండి.',
    'Tax on dividends from companies':
        'కంపెనీల డివిడెండ్లపై పన్ను',
    'Short-term or long-term gain when you sell':
        'అమ్మినప్పుడు లాభం స్వల్పకాలికమా దీర్ఘకాలికమా',
    'The rules did not load. Reload the page.':
        'నియమాలు లోడ్ కాలేదు. పేజీని మళ్లీ తెరవండి.',
    'The amount can’t be below zero.':
        'మొత్తం సున్నా కంటే తక్కువ ఉండకూడదు.',
    'Enter the number of units you hold.':
        'మీ దగ్గర ఎన్ని యూనిట్లు ఉన్నాయో నమోదు చేయండి.',
    'Enter the issue price per unit.':
        'ఒక్కో యూనిట్ ఇష్యూ ధరను నమోదు చేయండి.',
    'Dividend, taxable':
        'డివిడెండ్, పన్ను పడేది',
    'Dividend, exempt':
        'డివిడెండ్, మినహాయింపు',
    'Repayment taxed as specified sum':
        'నిర్దిష్ట మొత్తంగా (specified sum) పన్ను పడే వాపసు',
    'Repayment that cuts your cost':
        'మీ ఖర్చును తగ్గించే వాపసు',
    'Taxable in your hands':
        'మీ చేతిలో పన్ను పడేది',
    'Exempt':
        'మినహాయింపు',
    'TDS by the trust':
        'ట్రస్ట్ కోసిన TDS',
    'Extra tax, new regime':
        'అదనపు పన్ను, కొత్త విధానం',
    'Extra tax, old regime':
        'అదనపు పన్ను, పాత విధానం',
    'Repaid per unit, earlier years and this year (A)':
        'ఒక్కో యూనిట్\u200cపై వాపసు, గత ఏళ్లు మరియు ఈ ఏడాది (A)',
    'Issue price per unit (B)':
        'ఒక్కో యూనిట్ ఇష్యూ ధర (B)',
    'Taxed per unit in earlier years (C)':
        'గత ఏళ్లలో ఒక్కో యూనిట్\u200cపై పన్ను పడినది (C)',
    'Specified sum per unit (A − B − C)':
        'ఒక్కో యూనిట్ నిర్దిష్ట మొత్తం (A − B − C)',
    'Cost per unit, before':
        'ఒక్కో యూనిట్ ఖర్చు, ముందు',
    'Cost per unit, after':
        'ఒక్కో యూనిట్ ఖర్చు, తర్వాత',
    'Tax for the year':
        'సంవత్సర పన్ను',
    'Without the payout':
        'పేఅవుట్ లేకుండా',
    'With the payout':
        'పేఅవుట్\u200cతో కలిపి',
    'Extra tax':
        'అదనపు పన్ను',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'పన్ను పడని వాపసు మీ ఖర్చు కంటే ఎక్కువ, కాబట్టి కొత్త ఖర్చు సున్నాగా చూపించాం. మిగతాది ఎలా పరిగణిస్తారో ఈ సైట్\u200cలో నిర్ణయించలేదు.',
    'Enter your cost per unit to see the new cost.':
        'కొత్త ఖర్చు చూడటానికి ఒక్కో యూనిట్\u200cకు మీ ఖర్చును నమోదు చేయండి.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'కంపెనీ సెక్షన్ 200 ఎంచుకోలేదు కాబట్టి డివిడెండ్\u200cకు మినహాయింపు ఉంది. దానిపై TDS కోయరు.',
    'The dividend is taxed because the company chose section 200.':
        'కంపెనీ సెక్షన్ 200 ఎంచుకుంది కాబట్టి డివిడెండ్\u200cపై పన్ను పడుతుంది.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ఒక్కో యూనిట్\u200cపై వాపసు ఇంకా దాని ఇష్యూ ధర లోపలే ఉంది, కాబట్టి ఈ ఏడాది వాపసుపై పన్ను లేదు. బదులుగా అది మీ ఖర్చు నుంచి తగ్గుతుంది.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ఒక్కో యూనిట్\u200cపై వాపసు దాని ఇష్యూ ధరను దాటింది. దానికి పైన ఉన్న భాగం ఇతర మార్గాల నుంచి ఆదాయంగా పన్ను పడుతుంది (సెక్షన్ 92(2)(k)); చట్టంలోని TDS పట్టికలో దీనికి వరుస లేదు.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'మీ చేతిలో పన్ను పడేది: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'మినహాయింపు: $1. మీ ఖర్చు తగ్గేది: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'మినహాయింపు: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'వడ్డీ, అద్దె మరియు పన్ను పడే డివిడెండ్\u200cపై $1 TDS (సెక్షన్ 393(1), Table Sl. 4(ii)), నివాసికి. దాన్ని మీ రిటర్న్\u200cలో క్లెయిమ్ చేయండి.'),
]
