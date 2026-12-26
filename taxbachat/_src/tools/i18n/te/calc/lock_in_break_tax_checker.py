"""Telugu page te/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='లాక్-ఇన్ తెంచితే పన్ను',
    title='ముందుగానే అమ్మారా లేదా ఆపారా? లాక్-ఇన్ తెంచితే పన్ను (Schedule XV), తెలుగులో' + " | " + C.SITE_NAME,
    desc='ఇల్లు {H} ఏళ్లలోపు అమ్మారా, పాలసీ ఆపారా, SCSS లేదా పోస్టాఫీసు డిపాజిట్ ముందే తీశారా? ఆదాయంలో మళ్లీ కలిసే డిడక్షన్, అదనపు పన్ను, సురక్షిత తేదీ చూడండి.'.format(**_F),
    blurb='ఇల్లు, పాలసీ లేదా డిపాజిట్ ముందే తెంచారా? ఎంత మళ్లీ పన్నులోకి వస్తుంది, అదనపు పన్ను, సురక్షిత తేదీ చూడండి.',
    h1='ముందుగానే అమ్మారా లేదా ఆపారా? ఏది మళ్లీ పన్నులోకి వస్తుంది',
    lede='పాత విధానంలోని కొన్ని పన్ను ఆదాలు షరతులతో వస్తాయి: ఇల్లు చాలా త్వరగా అమ్మినా, పాలసీ ఆపినా, డిపాజిట్ తెంచినా, తీసుకున్న డిడక్షన్ ఆదాయంగా తిరిగి వస్తుంది. మీరు ఏం చేశారో ఎంచుకోండి, తేదీలు, మొత్తాలు ఇవ్వండి, ఎంత మళ్లీ కలుస్తుందో, ప్రతి విధానంలో అదనపు పన్ను, ఏ తేదీ నుంచి ఇది సురక్షితం అయ్యేదో చూడండి.',
    small='డిడక్షన్ లేదా ఎగ్జెంప్షన్, మీరు అమ్మిన, ఆపిన లేదా డబ్బు తీసిన పన్ను సంవత్సరపు ఆదాయంగా తిరిగి వస్తుంది (Schedule XV, పేరాలు 4, 5; సెక్షన్లు 82, 86). అదనపు పన్ను అంటే ఆ సంవత్సరం ఈ మొత్తంతో, లేకుండా మీ పన్నులో తేడా, రిబేట్, సర్\u200cఛార్జ్, సెస్ కలిపి.' + " " + SHORT,
    secs=[
        ('లెక్క ఎలా వేస్తారు', [
            'తిరిగి వచ్చేది, మీరు అమ్మిన, ఆపిన లేదా డబ్బు తీసిన పన్ను సంవత్సరపు ఆదాయం (ఆదాయపు పన్ను చట్టం, 2025 Schedule XV, పేరాలు 4, 5). స్వాధీనం దొరికిన పన్ను సంవత్సరం ముగింపు నుంచి {H} ఏళ్లు నిండకముందే ఇల్లు అమ్మితే, దానిపై తీసుకున్న సెక్షన్ 123 (పాత 80C) ప్రతి డిడక్షన్ తిరిగి వస్తుంది.'.format(**_F),
            'జీవిత బీమా పాలసీ: మొదలైన {L} ఏళ్లలోపు ఆపితే (సింగిల్ ప్రీమియం) లేదా {L} ఏళ్ల ప్రీమియంలు కట్టకముందే. UTI లేదా LIC Mutual Fund ULIP: {U} ఏళ్ల చందాల కంటే ముందు. ఆమోదించిన eligible issue షేర్లు: {S} ఏళ్లలోపు అమ్మితే. SCSS లేదా ఐదేళ్ల పోస్టాఫీసు డిపాజిట్: {D} ఏళ్లలోపు తీసిన డబ్బుపై పన్ను, ఇంతకుముందు పన్ను పడిన వడ్డీ తీసివేసి. బీమా కంపెనీ పెన్షన్ ప్లాన్ (పాత 80CCC): వచ్చిన మొత్తం అంతటిపై పన్ను.'.format(**_F),
            'సెక్షన్ 82 లేదా 86 ఎగ్జెంప్షన్\u200cతో కొన్న కొత్త ఇల్లు {G} ఏళ్లలోపు అమ్మితే: ఎగ్జెంప్షన్ మూలధన లాభంగా తిరిగి వస్తుంది. అదనపు పన్ను అంటే ప్రతి విధానంలో ఈ మొత్తంతో, లేకుండా మీ పన్నులో తేడా.'.format(**_F),
        ]),
        ('ఇవి గమనించండి', [
            'ఈ డిడక్షన్లు పాత విధానంలో మాత్రమే వస్తాయి (సెక్షన్ 202(2)). మీరు ఎప్పుడూ డిడక్షన్ తీసుకోకపోతే ఏమీ తిరిగి రాదు. కొత్త విధానంలో ఈ మొత్తం వదిలేస్తారని చట్టం చెప్పదు, అందుకే రెండు విధానాలూ చూపించాం.',
            'బీమా కంపెనీ ULIP, Schedule XV లో జీవిత బీమా పాలసీ, అందుకే పాఠం {L} ఏళ్ల నియమాన్నే సూచిస్తుంది; మీ బీమా కంపెనీని లేదా పన్ను నిపుణుడిని అడగండి.'.format(**_F),
            'ఇల్లు అమ్మితే గృహ రుణ వడ్డీ తిరిగి తీసుకోరు. 2026-27 కి ముందు పన్ను సంవత్సరాలకు ఇవే నియమాలు ఆదాయపు పన్ను చట్టం, 1961 లో ఉండేవి.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'మీరు ఏం అమ్మారు, ఆపారు లేదా తీశారు',
    'What was it?':
        'అది ఏమిటి?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'గృహ రుణంతో కొన్న ఇల్లు (అసలు లేదా స్టాంప్ డ్యూటీ డిడక్షన్ తీసుకున్నారు)',
    'Life insurance policy, regular premiums':
        'జీవిత బీమా పాలసీ, క్రమం తప్పని ప్రీమియంలు',
    'Life insurance policy, single premium':
        'జీవిత బీమా పాలసీ, సింగిల్ ప్రీమియం',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 ప్లాన్) లేదా LIC Mutual Fund ULIP',
    'Shares or debentures of an approved eligible issue':
        'ఆమోదించిన eligible issue షేర్లు లేదా డిబెంచర్లు',
    'Senior Citizens’ Savings Scheme deposit':
        'సీనియర్ సిటిజన్స్ సేవింగ్స్ స్కీమ్ (SCSS) డిపాజిట్',
    'Five-year post office time deposit':
        'ఐదేళ్ల పోస్టాఫీసు టైమ్ డిపాజిట్',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC లేదా ఇతర బీమా కంపెనీ పెన్షన్ ప్లాన్ (పాత 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'ఇంటి అమ్మకంపై పన్ను ఆదా కోసం కొన్న కొత్త ఇల్లు (సెక్షన్ 82)',
    'New house bought to save tax on another sale (section 86)':
        'ఇతర అమ్మకంపై పన్ను ఆదా కోసం కొన్న కొత్త ఇల్లు (సెక్షన్ 86)',
    'Start date':
        'మొదలైన తేదీ',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'ఇల్లు: స్వాధీనం దొరికిన రోజు. పాలసీ, ప్లాన్ లేదా డిపాజిట్: మొదలైన రోజు. షేర్లు: రిజిస్టర్\u200cలో మీ పేరు నమోదైన రోజు. కొత్త ఇల్లు: కొన్న లేదా కట్టడం పూర్తయిన రోజు.',
    'Date you sold, stopped or withdrew':
        'అమ్మిన, ఆపిన లేదా తీసిన తేదీ',
    'Leave it blank to see what happens if you do it today.':
        'ఖాళీగా వదిలితే ఈ రోజు చేస్తే ఏమవుతుందో చూపిస్తుంది.',
    'Years of premiums paid':
        'ఎన్ని ఏళ్ల ప్రీమియంలు కట్టారు',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'క్రమం తప్పని ప్రీమియంల జీవిత బీమా పాలసీ లేదా ULIP: మీరు ఎన్ని ఏళ్ల ప్రీమియంలు కట్టారు',
    'The money':
        'మొత్తాలు',
    'Deduction or exemption you claimed on it':
        'దీనిపై తీసుకున్న డిడక్షన్ లేదా ఎగ్జెంప్షన్',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'ఇల్లు, పాలసీ, ULIP లేదా షేర్లు: ఏళ్లుగా సెక్షన్ 123 (పాత 80C) కింద తీసుకున్న మొత్తం డిడక్షన్. కొత్త ఇల్లు: పన్ను కట్టని మూలధన లాభం.',
    'Amount you received or withdrew':
        'వచ్చిన లేదా తీసిన మొత్తం',
    'Deposit or pension plan: what you got, interest included':
        'డిపాజిట్ లేదా పెన్షన్ ప్లాన్: వచ్చినది, వడ్డీతో కలిపి',
    'Interest already taxed in earlier years':
        'గత సంవత్సరాల్లో పన్ను పడిన వడ్డీ',
    'Deposit: interest you showed in earlier returns':
        'డిపాజిట్: గత రిటర్న్\u200cలలో చూపిన వడ్డీ',
    'Did you claim the deduction on what you put in?':
        'కట్టిన డబ్బుపై డిడక్షన్ తీసుకున్నారా?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'డిపాజిట్ లేదా పెన్షన్ ప్లాన్: పాత విధానంలో సెక్షన్ 123 (పాత 80C లేదా 80CCC) డిడక్షన్',
    'Your other income that year':
        'ఆ సంవత్సరం మీ ఇతర ఆదాయం',
    'What is taxed back':
        'ఏది మళ్లీ పన్నులోకి వస్తుంది',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'మీరు ఏం అమ్మారో, ఆపారో లేదా తీశారో ఎంచుకుని, దాని మొదలైన తేదీ ఇవ్వండి.',
    'When each tax saver unlocks':
        'ప్రతి పన్ను ఆదా ఎప్పుడు విడుదలవుతుంది',
    'SCSS interest and tax':
        'SCSS వడ్డీ, పన్ను',
    'The rules did not load. Reload the page.':
        'నియమాలు లోడ్ కాలేదు. పేజీని మళ్లీ తెరవండి.',
    'Enter the start date.':
        'మొదలైన తేదీ ఇవ్వండి.',
    'The date you sold, stopped or withdrew is before the start date.':
        'అమ్మిన, ఆపిన లేదా తీసిన తేదీ మొదలైన తేదీ కంటే ముందుంది.',
    'Enter the deduction or exemption you claimed on it.':
        'దీనిపై తీసుకున్న డిడక్షన్ లేదా ఎగ్జెంప్షన్ ఇవ్వండి.',
    'Enter the amount you received or withdrew.':
        'వచ్చిన లేదా తీసిన మొత్తం ఇవ్వండి.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'అమ్మకం లేదా ఉపసంహరణ తేదీ ఇవ్వలేదు, అందుకే ఈ రోజు తేదీ తీసుకున్నాం.',
    'Amount you received':
        'వచ్చిన మొత్తం',
    'Less interest already taxed':
        'తీసివేత: ఇంతకుముందు పన్ను పడిన వడ్డీ',
    'Deduction or exemption you claimed':
        'తీసుకున్న డిడక్షన్ లేదా ఎగ్జెంప్షన్',
    'Safe date':
        'సురక్షిత తేదీ',
    'Safe after':
        'సురక్షితం, దీని తర్వాత',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ఈ ప్లాన్\u200cకు సురక్షిత తేదీ లేదు: దీని నుంచి వచ్చేది, సరెండర్\u200cపై లేదా పెన్షన్\u200cగా, వచ్చిన సంవత్సరంలోనే పన్ను పడుతుంది.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'ఏదీ మళ్లీ పన్నులోకి రాదు: కట్టిన డబ్బుపై మీరు డిడక్షన్ తీసుకోలేదు.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'ఏదీ మళ్లీ పన్నులోకి రాదు: ఇంతకుముందు పన్ను పడిన వడ్డీ ఈ మొత్తానికి సమానం లేదా ఎక్కువ.',
    'Nothing is taxed back: you are past the safe date.':
        'ఏదీ మళ్లీ పన్నులోకి రాదు: మీరు సురక్షిత తేదీ దాటేశారు.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'వడ్డీపై ఏటా మామూలుగానే పన్ను పడుతుంది; గడువుకు ముందు తీసిన మొత్తంపైనే ఈ విధంగా పన్ను.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'మీరు సెక్షన్ 123 (పాత 80C) కింద డిడక్షన్ తీసుకున్న అసలు, స్టాంప్ డ్యూటీ, రిజిస్ట్రేషన్ మాత్రమే తిరిగి వస్తాయి. గృహ రుణ వడ్డీ రాదు.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'ఈ నియమం UTI, LIC Mutual Fund ప్లాన్ల కోసం రాసినది. బీమా కంపెనీ ULIP చట్టంలో జీవిత బీమా పాలసీ: మీ ప్లాన్\u200cకు ఏ నియమం వర్తిస్తుందో చూసుకోండి.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'మూడేళ్లు, సభ్యుల లేదా డిబెంచర్ హోల్డర్ల రిజిస్టర్\u200cలో మీ పేరు నమోదైన రోజు నుంచి లెక్కిస్తారు.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'డిపాజిటర్ మరణిస్తే నామినీ లేదా చట్టబద్ధ వారసుడికి వచ్చే మొత్తంపై ఈ విధంగా పన్ను పడదు, ఇంతకుముందు పన్ను పడని వడ్డీ తప్ప.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'సెక్షన్ 82 ఎగ్జెంప్షన్ మొత్తాన్ని కొత్త ఇంటి ఖర్చు నుంచి తీసేస్తుంది, అందుకే దానిపై మీ లాభం అంత పెరుగుతుంది. నష్టానికి అమ్మితే నష్టం అంత తగ్గుతుంది.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'మీరు అమ్మిన, ఆపిన లేదా తీసిన సంవత్సరపు ఆదాయంగా చట్టం దీన్ని పరిగణిస్తుంది. కొత్త విధానంలో దీన్ని వదిలేస్తారని అది చెప్పదు, అందుకే రెండు విధానాలూ చూపించాం.',
    'Added to your capital gains':
        'మీ మూలధన లాభానికి కలిపింది',
    'Added back to your income':
        'మీ ఆదాయంలో మళ్లీ కలిపింది',
    'Without it':
        'ఇది లేకుండా',
    'With it':
        'దీనితో కలిపి',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ఏళ్ల ప్రీమియంలు'),
    (r"^Safe from " + D + r"\.$",
     '$1 నుంచి సురక్షితం.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ఏళ్ల ప్రీమియంలు కట్టిన తర్వాత సురక్షితం. ఇప్పటివరకు కట్టిన ఏళ్లు: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'మీ మూలధన లాభానికి కలిపింది: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'మీ ఆదాయంలో మళ్లీ కలిపింది: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'పన్ను సంవత్సరం $1. అదనపు పన్ను: కొత్త విధానంలో $2, పాత విధానంలో $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'మీరు కొత్త ఇంటిని $1 నెలలు లేదా అంతకంటే తక్కువ ఉంచారు, అందుకే లాభం స్వల్పకాలికం, స్లాబ్ రేట్లలో పన్ను.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'మీరు కొత్త ఇంటిని $1 నెలలకంటే ఎక్కువ ఉంచారు, అందుకే లాభం దీర్ఘకాలికం, $2 రేటుతో పన్ను.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'సెక్షన్ 86(7) ఎగ్జెంప్షన్ మొత్తంపై, కొత్త ఇల్లు అమ్మిన సంవత్సరపు దీర్ఘకాలిక మూలధన లాభంగా $1 రేటుతో పన్ను వేస్తుంది.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'పన్ను $1 రేట్లతో లెక్కించాం; పన్ను సంవత్సరం $2 రేట్లు ఈ సైట్\u200cలో లేవు.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 కి ముందు పన్ను సంవత్సరాలకు ఇవే నియమాలు ఆదాయపు పన్ను చట్టం, $2 లో ఉండేవి.'),
    (r"^Safe date: " + D + r"$",
     'సురక్షిత తేదీ: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'సురక్షితం, దీని తర్వాత: $1 ఏళ్ల ప్రీమియంలు'),
]
