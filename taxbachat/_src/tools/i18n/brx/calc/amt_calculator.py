"""brx page brx/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='गुबुन गोसोम खाजना (AMT) केलकुलेटर',
    title='गुबुन गोसोम खाजना (AMT) केलकुलेटर: फार्म, LLP आरो गुबुनफोरनि थाखाय' + " | " + C.SITE_NAME,
    desc='दफा 206(2) बादि 2026-27 नि गुबुन गोसोम खाजना: फोसावनाय गासै आयखौ, सरासनस्रा खाजनाजों रुजुनाय, आरो सिगांथि लांनाय क्रेडिट।',
    blurb='मुनाफायाव खमायनाय लानाय फार्म, LLP, गोरोबथि हादान एबा मानसिनि थाखाय: गुबुन गोसोम खाजना, बेयो सरासनस्रा खाजनाखायसे बांसिन नामा, आरो सिगांथि थांनाय क्रेडिट।',
    h1='गुबुन गोसोम खाजना (AMT) केलकुलेटर',
    lede='मुनाफायाव खमायनाय लानाय फार्म, LLP, गोरोबथि हादान एबा मानसिया फोसावनाय गासै आयखौनि खमसेयाव {rate} खाजना होनांगौ। बोसोरनि अनजिमाफोर हो आरो नाय AMT नोंथांनि सरासनस्रा खाजनाखायसे बांसिन नामा, आरो बेसेबां क्रेडिट थादों।'.format(**R),
    small='खाजना बोसोर 2026-27, थानाय सुबुं, गासै आयखौ सरासनस्रा रेटआव (जुनिया रेटनि मूलधन मुनाफा गैया), आरो जायखिजाया हादोरनि खाजना क्रेडिट गैया। सरासनस्रा खाजना आरो AMT मोननैआवबो सारचार्ज (सिमा रिलिफजों) आरो सेस लाखिनो, रिटार्न फर्माव लाखिनाय बादि; चार्टार्ड एकाउन्टेन्टनिफ्राय थारथि खालाम।' + ' ' + SHORT,
    secs=[
        ('बेयो माबोरै खामानि मावो', [
            'फोसावनाय गासै आयखौ: गासै आयखौ, बेयाव दफा 138 निफ्राय 152 (149 नङा) नि खमायनायफोर दाजाबनानै, आरो दफा 46 नि खमायनायनिफ्राय बे सम्पत्तिफोरा मोननो हानाय बेसेन खमनायखौ खमायनानै (दफा 206(2)(b)(i))।',
            "AMT: फोसावनाय गासै आयखौनि {rate}; गोरोबथि हादाननि थाखाय {coop}, आरो सोलायनो हानाय हादोरनि रांआव ल' मोननाय IFSC युनिटनि थाखाय {ifsc}। सरासनस्रा खाजनानि बादिनो सारचार्ज आरो सेस दाजाबनाय जायो।".format(**R),
            'बबेखौ होगोन: सरासनस्रा खाजना AMT खायसे खम जायोब्ला नोंथाङा AMT होयो (दफा 206(2)(a))।',
            'क्रेडिट: सरासनस्रा खाजनाखायसे बांसिन होनाय AMT आ क्रेडिट जायो। उननि जायखिजाया बोसोराव, जेब्ला सरासनस्रा खाजना AMT खायसे बांसिन, बे गुबुन्थिसिम बेखौ फोसावनाय जायो, बांसिनाव {yrs} खाजना बोसोर। बेयाव सुद मोनाया।'.format(**R),
        ]),
        ('बेयो सोरनि थाखाय नङा', [
            'जाय दफा 138 निफ्राय 152 (149 बाद) एबा दफा 46 नि सिङाव जायखिजाया खमायनाय लाया।',
            'गोदान खाजना राहा (दफा 202), आरो दफा 203 एबा 204 नि रेट सायखनाय गोरोबथि हादान (बे केलकुलेटरआ हादानखौ सरासनस्रा रेटआव लायो)।',
            'जाय मानसि एबा HUF नि फोसावनाय गासै आयखौ {free} सिम।'.format(**R),
            'कम्पानिफोर: बिसोरनि थाखाय बेनि सोलायाव बुक प्रफिटआव गोसोम गुबुन खाजना (MAT) दं (दफा 206(1))।',
        ]),
        ('सोंथिफोर', [
            'LLP आ मानो AMT होगोन? स्टार्टआप खमायनाय (दफा 140) लानाय LLP नि सरासनस्रा खाजनाया AMT खायसे गोबां गाहायाव थांनो हायो। बेब्ला बेयो AMT होयो, आरो बांसिन होनाय रांआ उनाव क्रेडिट महराव फिरायनानै खामानिआव फैयो।',
            "रिपर्ट नांगौ नामा? नांगौ: थि खालामनाय अक्ट'नि सिगाङाव Form No. 67 (आइन 138) आव एकाउन्टेन्टनि रिपर्ट (दफा 206(2)(j))।",
            'जाय बोसोराव AMT खामानि मावाया, बेयाव गोजाम क्रेडिट बाहायनो हागोन नामा? हागोन, सरासनस्रा खाजनानिफ्राय AMT खमायनायाव जाय थायो बेसिम (दफा 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'सोर होयो',
    'You are':
        'नोंथाङा',
    'An individual':
        'मानसि',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'फार्म एबा LLP',
    'A co-operative society':
        'गोरोबथि हादान',
    'Tax regime':
        'खाजना राहा',
    'Old regime':
        'गोजाम राहा',
    'New regime':
        'गोदान राहा',
    'Individuals and HUFs only':
        "मानसि आरो HUF ल'",
    'Age on 31 March 2027':
        '31 मार्च 2027 आव बैसो',
    'Individuals only':
        "मानसिल'",
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        "नोंथाङा IFSC आव सोलायनो हानाय हादोरनि रांआव ल' मोननाय युनिट नामा?",
    'Tax year 2026-27':
        'खाजना बोसोर 2026-27',
    'Total income':
        'गासै आयखौ',
    'After all deductions':
        'गासै खमायनायनि उनाव',
    'Deductions under sections 138 to 152':
        'दफा 138 निफ्राय 152 नि सिङाव खमायनायफोर',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'स्टार्टआप, बुनियादि आरो मुनाफायाव गुबुन खमायनायफोर (गोजाम 80-IA निफ्राय 80RRB), दफा 149 नङा',
    'Section 46 deduction':
        'दफा 46 नि खमायनाय',
    'Capital spending of a specified business (old 35AD)':
        'थि खालामनाय बेपारनि मूलधन खरच (गोजाम 35AD)',
    'Depreciation those assets would have got':
        'बे सम्पत्तिफोरा मोननो हानाय बेसेन खमनाय',
    'Under section 33':
        'दफा 33 नि सिङाव',
    'AMT credit from earlier years':
        'सिगांनि बोसोरफोरनि AMT क्रेडिट',
    'AMT credit brought forward':
        'सिगांथि लाबोनाय AMT क्रेडिट',
    'Your alternate minimum tax':
        'नोंथांनि गुबुन गोसोम खाजना',
    'Enter your total income and the deductions you claimed.':
        'नोंथांनि गासै आयखौ आरो लानाय खमायनायफोर हो।',
    'Firm, company or sole proprietor: tax compared':
        'फार्म, कम्पानि एबा मोनसे मालिक: खाजना रुजुनाय',
    'Tax saved by the section 46 write-off':
        'दफा 46 नि आबुं खमायनायजों खाजना रैखानाय',
    'Work out your advance tax':
        'नोंथांनि एडभान्स खाजना दिहुन',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'नोंथाङा दफा 138 निफ्राय 152 (149 बाद) एबा दफा 46 नि सिङाव खमायनाय लायोब्लासो AMT खामानि मावो (दफा 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'गोदान खाजना राहाआव AMT खामानि मावा (दफा 206(2)(d)(ii))।',
    'Adjusted total income':
        'फोसावनाय गासै आयखौ',
    'Regular tax':
        'सरासनस्रा खाजना',
    'Tax payable':
        'होनांगौ खाजना',
    'AMT credit made this year':
        'बे बोसोराव जानाय AMT क्रेडिट',
    'AMT credit set off this year':
        'बे बोसोराव फोसावनाय AMT क्रेडिट',
    'AMT credit carried forward':
        'सिगांथि लांनाय AMT क्रेडिट',
    'As you entered':
        'नोंथाङो होनाय बादि',
    'Add: deductions under sections 138 to 152':
        'दाजाब: दफा 138 निफ्राय 152 नि खमायनायफोर',
    'Section 206(2)(b)(i)(I)':
        'दफा 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'दाजाब: दफा 46 नि खमायनाय, बेसेन खमनाय खमायनानै',
    'Section 206(2)(b)(i)':
        'दफा 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'सरासनस्रा खाजना, सारचार्ज आरो सेसजों',
    'On total income':
        'गासै आयखौआव',
    'AMT, with surcharge and cess':
        'AMT, सारचार्ज आरो सेसजों',
    'Less: AMT credit set off':
        'खमाय: फोसावनाय AMT क्रेडिट',
    'Up to regular tax less AMT, section 206(2)(g)':
        'सरासनस्रा खाजनानिफ्राय AMT खमायनायाव जाय थायो बेसिम, दफा 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, दफा 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        "थि खालामनाय अक्ट'नि सिगाङाव Form No. 67 (आइन 138) आव एकाउन्टेन्टनि रिपर्ट नांगोन (दफा 206(2)(j))।",
    'No credit can be set off this year: regular tax is not more than AMT.':
        'बे बोसोराव जायखिजाया क्रेडिट फोसावनो हाया: सरासनस्रा खाजना AMT खायसे बांसिन नङा।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'सरासनस्रा खाजनाखौ गोजाम राहाआव, स्लेब रेटआव दिहुननाय जादों।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT क्रेडिटआव जायखिजाया सुद मोनाया (दफा 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'नोंथाङा गुबुन गोसोम खाजना होगोन: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'नोंथाङा सरासनस्रा खाजना होगोन: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'बेयो नोंथांनि $2 नि सरासनस्रा खाजनाखायसे $1 बांसिन। बे $3 आ उननि बोसोरफोरनि थाखाय क्रेडिट, जेब्ला सरासनस्रा खाजना AMT खायसे बांसिन जायो, बांसिनाव $4 खाजना बोसोर।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT खामानि मावा: नोंथांनि फोसावनाय गासै आयखौ $1 खायसे बांसिन नङा (दफा 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 नि सरासनस्रा खाजना $2 नि AMT खायसे खम नङा, बेनिखाय AMT होनांगौ नङा।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 रेटआव AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'फोसावनाय गासै आयखौनि $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
