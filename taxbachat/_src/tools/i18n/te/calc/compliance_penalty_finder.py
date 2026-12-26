"""te page te/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='కంప్లయెన్స్ జరిమానా ఫైండర్',
    title='తప్పిన ఫైలింగ్\u200cపై ఆదాయపు పన్ను ఫీజులు, జరిమానాలు: మొత్తం, గరిష్ఠ పరిమితి' + " | " + C.SITE_NAME,
    desc='రిటర్న్, TDS స్టేట్\u200cమెంట్, ట్యాక్స్ ఆడిట్, SFT లేదా నోటీసు తప్పిందా? ఆదాయపు పన్ను చట్టం, 2025 ప్రకారం ఫీజు లేదా జరిమానా, గరిష్ఠ పరిమితి, సెక్షన్.',
    blurb='రిటర్న్, TDS స్టేట్\u200cమెంట్, ట్యాక్స్ ఆడిట్ లేదా నోటీసు తప్పిందా? ఫీజు లేదా జరిమానా, అది గరిష్ఠంగా ఎంత కావచ్చో.',
    h1='కంప్లయెన్స్ జరిమానా ఫైండర్',
    lede='ఏది తప్పిందో, ఎంత ఆలస్యమైందో ఎంచుకోండి. అది ఫీజా జరిమానానా, మొత్తం, గరిష్ఠ పరిమితి, సెక్షన్ కనిపిస్తాయి. పూర్తి లెక్క వేరే కాలిక్యులేటర్ చేస్తే, దాని లింక్ వస్తుంది.',
    small='ట్యాక్స్ ఆడిట్, సెక్షన్ 172 నివేదిక ఫీజులో 30 రోజుల వరకు ఆలస్యాన్ని “ఒక నెల వరకు”గా తీసుకున్నాం. ఇది చట్టంలోని మొత్తాలను చూపుతుంది; కొన్ని జరిమానాల్లో అధికారి తక్కువ వేయవచ్చు, లేదా సహేతుక కారణం ఉంటే అసలు వేయకపోవచ్చు. ' + SHORT,
    secs=[
        ('ఫీజులు, జరిమానాలు ఒక్క చూపులో', [
            'ఆలస్యమైన రిటర్న్: మొత్తం ఆదాయం ₹5,00,000 వరకు అయితే ఫీజు ₹1,000, లేకపోతే ₹5,000 (సెక్షన్ 428(a), పాత 234F); తొమ్మిది నెలల తర్వాత సవరించిన రిటర్న్\u200cకూ ఇదే ఫీజు (సెక్షన్ 428(b)). ఆలస్యమైన TDS లేదా TCS స్టేట్\u200cమెంట్: రోజుకు ₹200, స్టేట్\u200cమెంట్\u200cలోని TDS వరకు (సెక్షన్ 427(1), పాత 234E); నెల కంటే ఎక్కువ ఆలస్యమైతే ₹10,000 నుంచి ₹1,00,000 జరిమానా కూడా (సెక్షన్ 461).',
            'ట్యాక్స్ ఆడిట్ నివేదిక: ఒక నెల వరకు ఆలస్యానికి ₹75,000, ఆ తర్వాత ₹1,50,000 (సెక్షన్ 428(c), పాత 271B). సెక్షన్ 172 నివేదిక: ₹50,000, ₹1,00,000 (సెక్షన్ 428(d)). SFT: రోజుకు ₹200, గరిష్ఠం ₹1,00,000 (సెక్షన్ 427(3)); నోటీసు తర్వాతా దాఖలు చేయకపోతే రోజుకు ₹1,000, గరిష్ఠం ₹1,00,000 (సెక్షన్ 454).',
            'ఆధార్-PAN ఆలస్యంగా లింక్: ₹1,000 (సెక్షన్ 430, రూల్ 158(10)). లెక్కల పుస్తకాలు ఉంచకపోవడం: ₹25,000 (సెక్షన్ 441). సెక్షన్ 268(1) నోటీసుకు జవాబివ్వకపోవడం: ప్రతి తప్పుకు ₹10,000 (సెక్షన్ 465(1)(d)). TDS కోయకపోవడం: ఆ పన్నుకు సమానం (సెక్షన్ 448). పరిమితి మించిన నగదు లావాదేవీ: ఆ మొత్తానికి సమానం (సెక్షన్ 450, 451, 453). తక్కువ ఆదాయం చూపడం: దానిపై పన్నులో 50%, తప్పు సమాచారమైతే 200% (సెక్షన్ 439).',
        ]),
        ('ఫీజా, జరిమానానా?', [
            'ఫీజు (సెక్షన్ 427 నుంచి 430) ఆలస్యమైన వెంటనే చట్టప్రకారం వర్తిస్తుంది, దాఖలుకు ముందే కట్టాలి. సెక్షన్ 470 సహేతుక కారణ ఉపశమనం జరిమానాలకే, ఫీజులకు కాదు అని చట్టం చదివి మేం అర్థం చేసుకున్నాం. జరిమానా విచారణ తర్వాత ఉత్తర్వుతో వేస్తారు (సెక్షన్ 471). ఆర్థిక చట్టం, 2026 ట్యాక్స్ ఆడిట్, సెక్షన్ 172 నివేదిక, ఆలస్యమైన SFT పాత జరిమానాలను పన్ను సంవత్సరం 2026-27 నుంచి స్థిర ఫీజులుగా మార్చింది.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'ఏమైంది',
    'What did you miss?':
        'ఏది తప్పింది?',
    'Income tax return filed after the due date':
        'గడువు తర్వాత ఆదాయపు పన్ను రిటర్న్ దాఖలు',
    'Revised return filed more than nine months after the tax year':
        'పన్ను సంవత్సరం తర్వాత తొమ్మిది నెలలు దాటి సవరించిన రిటర్న్',
    'TDS or TCS statement filed late':
        'TDS లేదా TCS స్టేట్\u200cమెంట్ ఆలస్యంగా దాఖలు',
    'TDS not deducted or not paid':
        'TDS కోయలేదు లేదా జమ చేయలేదు',
    'Tax audit report late or not filed':
        'ట్యాక్స్ ఆడిట్ నివేదిక ఆలస్యం లేదా దాఖలు కాలేదు',
    'Section 172 accountant’s report late (transfer pricing)':
        'సెక్షన్ 172 అకౌంటెంట్ నివేదిక ఆలస్యం (ట్రాన్స్\u200cఫర్ ప్రైసింగ్)',
    'Statement of financial transactions (SFT) filed late':
        'ఆర్థిక లావాదేవీల స్టేట్\u200cమెంట్ (SFT) ఆలస్యంగా దాఖలు',
    'SFT still not filed after a notice':
        'నోటీసు తర్వాత కూడా SFT దాఖలు కాలేదు',
    'Aadhaar not linked to PAN in time':
        'ఆధార్\u200cను సమయానికి PAN తో లింక్ చేయలేదు',
    'Books of account not kept':
        'లెక్కల పుస్తకాలు ఉంచలేదు',
    'Notice under section 268(1) not answered':
        'సెక్షన్ 268(1) నోటీసుకు జవాబివ్వలేదు',
    'Cash loan, receipt or repayment over the limit':
        'పరిమితి మించిన నగదు అప్పు, వసూలు లేదా తిరిగి చెల్లింపు',
    'Income under-reported in the return':
        'రిటర్న్\u200cలో తక్కువ ఆదాయం చూపారు',
    'Days late':
        'ఆలస్యమైన రోజులు',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ట్యాక్స్ ఆడిట్ నివేదిక, సెక్షన్ 172 నివేదిక, SFT కోసం: గడువు తేదీ నుంచి (లేదా నోటీసు గడువు ముగిసినప్పటి నుంచి) దాఖలు చేసిన రోజు వరకు రోజులు',
    'Amount involved':
        'సంబంధిత మొత్తం',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ఆలస్యమైన సవరించిన రిటర్న్\u200cకు మొత్తం ఆదాయం; TDS కు కోయని లేదా జమ చేయని పన్ను; నగదు అప్పు, వసూలు లేదా తిరిగి చెల్లింపుకు నగదు మొత్తం',
    'Fee or penalty':
        'ఫీజు లేదా జరిమానా',
    'Pick what you missed.':
        'ఏది తప్పిందో ఎంచుకోండి.',
    'Days and amounts can’t be below zero.':
        'రోజులు, మొత్తాలు సున్నా కంటే తక్కువ ఉండకూడదు.',
    'Enter the number of days late.':
        'ఆలస్యమైన రోజుల సంఖ్య నమోదు చేయండి.',
    'Enter your total income for the year.':
        'సంవత్సరపు మొత్తం ఆదాయం నమోదు చేయండి.',
    'Enter the tax not deducted or not paid.':
        'కోయని లేదా జమ చేయని పన్ను నమోదు చేయండి.',
    'Enter the cash amount.':
        'నగదు మొత్తం నమోదు చేయండి.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'దాదాపు ఒక నెల: ఈ పేజీ 30 రోజుల వరకు ఒక నెలగా తీసుకుంటుంది. 28 నుంచి 31 రోజుల ఆలస్యం నెలను బట్టి ఏ వైపైనా పడవచ్చు.',
    'Fixed amount':
        'స్థిర మొత్తం',
    'The TDS or TCS in the statement':
        'స్టేట్\u200cమెంట్\u200cలోని TDS లేదా TCS',
    'The tax not deducted or not paid':
        'కోయని లేదా జమ చేయని పన్ను',
    'Fixed amount for each default':
        'ప్రతి తప్పుకు స్థిర మొత్తం',
    'The amount in cash':
        'నగదు మొత్తం',
    'Set by the tax on the under-reported income':
        'తక్కువ చూపిన ఆదాయంపై పన్నును బట్టి',
    'Equal to the tax not deducted or not paid':
        'కోయని లేదా జమ చేయని పన్నుకు సమానం',
    'Equal to the amount taken, received or repaid in cash':
        'నగదుగా తీసుకున్న, పొందిన లేదా తిరిగి ఇచ్చిన మొత్తానికి సమానం',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'మీరు రిటర్న్ దాఖలు చేయడం తప్పనిసరి కాకపోతే ఫీజు లేదు. బాకీ పన్నుపై నెలకు 1% వడ్డీ అదనం (సెక్షన్ 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'పన్ను సంవత్సరం ముగిసిన తొమ్మిది నెలల తర్వాత దాఖలు చేసిన సవరించిన రిటర్న్\u200cకు వర్తిస్తుంది. సెక్షన్ 263(5) పన్నెండు నెలల వరకు సవరించిన రిటర్న్\u200cను అనుమతిస్తుంది.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'కోయని లేదా ఆలస్యంగా జమ చేసిన TDS పై వడ్డీ కూడా పడుతుంది (సెక్షన్ 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'ఆర్థిక చట్టం, 2026 ఈ జరిమానాను పన్ను సంవత్సరం 2026-27 నుంచి స్థిర ఫీజుగా మార్చింది.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'సెక్షన్ 508(7) నోటీసు తర్వాత కూడా దాఖలు చేయకపోతే సెక్షన్ 454 జరిమానా కూడా పడవచ్చు: దాన్ని చూడటానికి ఆ ఎంపిక ఎంచుకోండి.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ఆదాయపు పన్ను నిబంధనలు, 2026 లోని రూల్ 158(10) ఈ ఫీజును నిర్ణయిస్తుంది. ఫీజు కట్టి ఆధార్ లింక్ చేసే వరకు మీ PAN నిష్క్రియంగా ఉంటుంది (రూల్ 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ఆలస్యమైనా నోటీసుకు జవాబివ్వండి, జవాబు రుజువు ఉంచుకోండి.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'నగదు పరిమితి వర్తిస్తుందో లేదో మొత్తం, వ్యక్తి, డబ్బు రకంపై ఆధారపడుతుంది: ముందుకు వెళ్లే ముందు సరిచూడండి.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'పన్ను, వడ్డీ, అదనపు ఆదాయపు పన్ను కట్టి అప్పీలు చేయకపోతే మాఫీ మార్గం తెరిచి ఉంటుంది (సెక్షన్ 440).',
    'Fee':
        'ఫీజు',
    'Penalty':
        'జరిమానా',
    'Penalty that can be imposed':
        'వేయగల జరిమానా',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'కింద లింక్ చేసిన కాలిక్యులేటర్ పూర్తి లెక్క చేస్తుంది, వర్తించే చోట వడ్డీతో సహా.',
    'A fee is due by law once you are late, and is paid before you file.':
        'ఆలస్యమైన వెంటనే ఫీజు చట్టప్రకారం వర్తిస్తుంది, దాఖలుకు ముందే కట్టాలి.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'జరిమానా విచారణ తర్వాత ఉత్తర్వుతో వేస్తారు (సెక్షన్ 471). సహేతుక కారణం చూపితే వేయరు (సెక్షన్ 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'జరిమానా విచారణ తర్వాత ఉత్తర్వుతో వేస్తారు (సెక్షన్ 471). సెక్షన్ 470 సహేతుక కారణ ఉపశమనం దీనికి వర్తించదు.',
    'Section (Income-tax Act, 2025)':
        'సెక్షన్ (ఆదాయపు పన్ను చట్టం, 2025)',
    'Old section (1961 Act)':
        'పాత సెక్షన్ (1961 చట్టం)',
    'Rule':
        'నియమం',
    'Most it can be':
        'గరిష్ఠంగా',
    'Total income':
        'మొత్తం ఆదాయం',
    'Amount':
        'మొత్తం',
    'Worked out on another calculator':
        'లెక్క వేరే కాలిక్యులేటర్\u200cలో',
    'Work out the full sum:':
        'పూర్తి లెక్క చేయండి:',
    'Late filing fee and interest calculator':
        'ఆలస్య రిటర్న్ ఫీజు, వడ్డీ కాలిక్యులేటర్',
    'Revised return checker':
        'సవరించిన రిటర్న్ తనిఖీ',
    'TDS late interest and fee calculator':
        'TDS ఆలస్య వడ్డీ, ఫీజు కాలిక్యులేటర్',
    'Tax audit checker':
        'ట్యాక్స్ ఆడిట్ తనిఖీ',
    'Books of account checker':
        'లెక్కల పుస్తకాల తనిఖీ',
    'Cash rules checker':
        'నగదు నిబంధనల తనిఖీ',
    'Penalty and waiver calculator':
        'జరిమానా, మాఫీ కాలిక్యులేటర్',
    'Item':
        'అంశం',
    'Value':
        'విలువ',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'మొత్తం ఆదాయం $2 వరకు అయితే $1, లేకపోతే $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'స్టేట్\u200cమెంట్ ఆలస్యమైన ప్రతి రోజుకు $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'నెల కంటే ఎక్కువ ఆలస్యమైతే లేదా అసలు దాఖలు చేయకపోతే $1 నుంచి $2 వరకు జరిమానా కూడా పడవచ్చు (సెక్షన్ 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ఒక నెల వరకు ఆలస్యానికి $1, ఆ తర్వాత $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'నోటీసు గడువు ముగిశాక రోజుకు $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'స్థిరంగా $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ప్రతి తప్పుకు $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'తక్కువ చూపిన ఆదాయంపై పన్నులో $1, తప్పు సమాచారమైతే $2'),
    ('^(\\d+) days?$',
     '$1 రోజులు'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
