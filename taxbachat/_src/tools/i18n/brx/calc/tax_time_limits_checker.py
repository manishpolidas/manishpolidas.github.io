"""brx page brx/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='खाजना नटिसनि सम सीमा नायसंनाय',
    title='आयखर नटिसआ समाव फैदोंना? 2025 आइननि सम सीमाफोर' + " | " + C.SITE_NAME,
    desc='नायसं फोरमायनाय, नायसंनाय (scrutiny) नटिस, फिन थि खालामनाय नटिस एबा सुजुनाया समाव फैदोंना: आयखर आइन, 2025 नि दफा 270, 282 आरो 287 जों।',
    blurb='नटिसआ समाव दङ्ना? फोरमायनाय, नायसंनाय नटिस, फिन थि खालामनाय नटिस आरो सुजुनायनि जोबथा तारिख।',
    h1='खाजना नटिसनि सम सीमा नायसंनाय',
    lede='फोरमायनाय (intimation), नायसंनाय (scrutiny) नटिस, गोग्लैनाय आयनि (escaped income) नटिस एबा सुजुनायनि हुकुम मोनदोंना? खाजना बोसोर, रिटार्न होनाय तारिख आरो नटिसआव लिरनाय तारिख हो। गासै आगान्थिनि थाखाय आइनआ होनाय जोबथा तारिख, आरो नोंथांनि नटिसआ बेनि सिंआव फैदोंना नङा मुसुखां नुथाङो।',
    small='खाजना बोसोर 2026-27 निफ्राय आयखर आइन, 2025 नि सम सीमाफोरखौ हिसाब खालामो। मोनसे बोसोरनि जोबनायनिफ्राय ब्रै बोसोरआ 31 मार्चआव, आरो ब्रै बोसोर थामदानआ 30 जुनआव जोबो होन्ना लादों। बेयो आइननि जोंनि बुजिनाय, नोंथांनि गोजाथाइनि फैसला नङा। ' + SHORT,
    secs=[
        ('सम सीमाफोर', [
            'प्रसेसिं उनाव फोरमायनाय: रिटार्न होनाय रां बोसोरनि जोबनायनिफ्राय गुदान (दफा 270(4); गोजाम 143(1))। नायसंनाय (scrutiny) नटिस: बै रां बोसोरनि जोबनायनिफ्राय थामदान (दफा 270(9); गोजाम 143(2))।',
            'जाहोन दिन्थिनो नटिस: खाजना बोसोरनि जोबनायनिफ्राय ब्रै बोसोर; गोग्लैनाय आयआ ₹50 लाख एबा बांसिन जायोब्ला दो बोसोर (दफा 282(2); गोजाम 148A)। गोग्लैनाय आयनि नटिस: ब्रै बोसोर थामदान, एबा ₹50 लाख एबा बांसिन जायोब्ला दो बोसोर थामदान (दफा 282(1); गोजाम 148)। खाजना बोसोरनि जोबनायनिफ्राय मोनसे बोसोरनि सिंआव बेफोरनि मोनसेबो नटिस गैया (दफा 282(3))।',
            'सुजुनाय (rectification): हुकुम एबा फोरमायनाय होनाय रां बोसोरनि जोबनायनिफ्राय ब्रै बोसोर (दफा 287(8); गोजाम 154)।',
        ]),
        ('थारथि मोनथारनायनि सिगां', [
            'बे बिलाइया खाजना बोसोर 2026-27 निफ्राय सिगांथिं। सिगांनि बोसोरफोरनि थाखाय आयखर आइन, 1961 आरो 2025 आइननि सोलायनाय आइन (दफा 536) फैसला खालामो: चार्टार्ड एकाउन्टेन्टजों नायसं।',
            'आपिल एबा कोर्टनि हुकुम, एबा गनायथि पेनेलनि (Approving Panel) बिथोन मावनो नटिसआ जायखि जाया समाव फैनो हायो (दफा 283, रां आइन, 2026 सोलायदों)।',
            'जोबथा सानखौ माबोरै सान खालामनो, नटिसनि माबे तारिख लानो, आरो देरिजाना फैनाय नटिसआ गोरोन्थि गैया नामा, बेखौ कोर्टआ फैसला खालामो। तारिखआ खाथियाव थायोब्ला चार्टार्ड एकाउन्टेन्टजों लोगो जा, आरो फिननायखौ समाव हो।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'खाजना बोसोर आरो नोंथांनि रिटार्न',
    'Before 2026-27':
        '2026-27 नि सिगां',
    'The year the income was earned':
        'आय जानाय बोसोर',
    'Date you filed the return':
        'रिटार्न होनाय तारिख',
    'Blank if you have not filed':
        'होयाखैब्ला लांदां दोन',
    'The notice or order':
        'नटिस एबा हुकुम',
    'What did you get?':
        'नोंथाङो मा मोनदों?',
    'Nothing yet: show the dates':
        'दासिमबो जेबो गैया: तारिखफोर दिन्थि',
    'Intimation after processing (section 270(1))':
        'प्रसेसिं उनाव फोरमायनाय (दफा 270(1))',
    'Scrutiny notice (section 270(8))':
        'नायसंनाय (scrutiny) नटिस (दफा 270(8))',
    'Notice to show cause (section 281)':
        'जाहोन दिन्थिनो नटिस (दफा 281)',
    'Notice about escaped income (section 280)':
        'गोग्लैनाय आयनि नटिस (दफा 280)',
    'Rectification order (section 287)':
        'सुजुनायनि (rectification) हुकुम (दफा 287)',
    'Date on the notice or order':
        'नटिस एबा हुकुमनि तारिख',
    'For a scrutiny notice, the date it was served on you':
        'नायसंनाय नटिसनि थाखाय, नोंथाङो मोननाय तारिख',
    'Escaped income named in the notice':
        'नटिसआव बुंनाय गोग्लैनाय आय',
    'Blank if the notice does not say':
        'नटिसआव लिरा गैयाब्ला लांदां दोन',
    'Rectification':
        'सुजुनाय (rectification)',
    'Date of the order or intimation being corrected':
        'सुजुगासिनो थानाय हुकुम एबा फोरमायनायनि तारिख',
    'Only for a rectification order':
        'सुजुनायनि हुकुमनि थाखाय थाखोमाना',
    'Time limits':
        'सम सीमाफोर',
    'Pick the tax year to see the time limits.':
        'सम सीमाफोर नायनो खाजना बोसोर सायख।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'बे बिलाइया खाजना बोसोर 2026-27 निफ्राय आयखर आइन, 2025 नि सम सीमाफोरखौ हिसाब खालामो। सिगांनि बोसोरनि थाखाय गोजाम आइननि सम सीमा आरो 2025 आइननि सोलायनाय आइन (दफा 536) फैसला खालामो: चार्टार्ड एकाउन्टेन्टजों नायसं।',
    'Pick the tax year.':
        'खाजना बोसोर सायख।',
    'Check the dates.':
        'तारिखफोरखौ नायसं।',
    'Amounts can’t be below zero.':
        'रां बिबांआ लाओनि खिथि गाहायाव जाया।',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटार्न होनाय तारिख नायसं: रिटार्नखौ खाजना बोसोर जोबनाय उनावल’ होयो।',
    'Enter the date on the notice or order.':
        'नटिस एबा हुकुमनि तारिख हो।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटार्न होनाय तारिख हो: फोरमायनाय आरो नायसंनाय नटिसनि सम सीमाखौ बेनिफ्रायनो सान खालामो।',
    'Enter the date of the order or intimation being corrected.':
        'सुजुगासिनो थानाय हुकुम एबा फोरमायनायनि तारिख हो।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तारिखफोरखौ नायसं: नटिसआ रिटार्न उनाव फैयो, आरो सुजुनाया बेयो सुजुनाय हुकुमनि उनाव।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'दफा 270(4): रिटार्न होनाय रां बोसोरनि जोबनायनिफ्राय गुदान उनाव मोनसेबो फोरमायनाय गैया।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'दफा 270(9): रिटार्न होनाय रां बोसोरनि जोबनायनिफ्राय थामदान उनाव मोनसेबो नायसंनाय नटिस गैया।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'दफा 287(8): सुजुगासिनो थानाय हुकुम एबा फोरमायनायनि रां बोसोरनि जोबनायनिफ्राय ब्रै बोसोर उनाव मोनसेबो सुजुनाय गैया।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'गासै आगान्थिनि जोबथा तारिख, आयखर आइन, 2025 बादि।',
    'Days to spare':
        'थां सान',
    'Days after the last date':
        'जोबथा तारिखनि उनावनि सान',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'नटिसआ नोंथांनि रिटार्ननि थाखाय होनो हानाय गासैबो सिगांनि तारिख (दफा 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'नटिसआ नोंथांनि रिटार्ननि थाखाय होनो हानाय गासैबो उनावनि तारिख (दफा 280(1)(c))',
    'Needs the filing date':
        'रिटार्न होनाय तारिख नांगौ',
    'Intimation after processing, last date (section 270(4))':
        'प्रसेसिं उनाव फोरमायनाय, जोबथा तारिख (दफा 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'नायसंनाय नटिस, जोबथा तारिख (दफा 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'जाहोन दिन्थिनो एबा गोग्लैनाय आयनि नटिस, बेनि सिगां नङा (दफा 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'जाहोन दिन्थिनो नटिस, जोबथा तारिख (दफा 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'जाहोन दिन्थिनो नटिस, गेदेर गोग्लैनाय आय (दफा 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'गोग्लैनाय आयनि नटिस, जोबथा तारिख (दफा 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'गोग्लैनाय आयनि नटिस, गेदेर गोग्लैनाय आय (दफा 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'सुजुनाय, जोबथा तारिख (दफा 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटार्न होनाय तारिख गैयाब्ला फोरमायनाय आरो नायसंनाय नटिसनि सम सीमा हिसाब खालामनो हाया।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'आपिल एबा कोर्टनि हुकुम, एबा गनायथि पेनेलनि (Approving Panel) बिथोन मावनो नटिसआ उनावबो फैनो हायो (दफा 283, रां आइन, 2026 सोलायदों)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'नटिस एबा हुकुमआ सम सीमानि बायजोआव फैदोंब्ला, फिननायआव बेखौ लिर, आरो चार्टार्ड एकाउन्टेन्टखौ दिन्थि: बे बिलाइया आइननि बुजिनाय, नोंथांनि गोजाथाइनि फैसला नङा।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'आइननि जोंनि बुजिनाय बादि सान खालामनाय: खाजना बोसोरनि जोबनायनिफ्राय ब्रै बोसोरआ 31 मार्चआव, आरो ब्रै बोसोर थामदानआ 30 जुनआव जोबो। नायसंनाय नटिसआव आइनआ नटिस नोंथाङो मोननाय सानखौ सान खालामो; गुबुनफोराव बेखौ होनाय सान।',
    'Value':
        'बेसेन',
    'Notice explainer':
        'नटिस बुजि',
    'Appeal deadline and fee calculator':
        'आपिलनि जोबथा तारिख आरो फि',
    'Intimation checker':
        'फोरमायनाय (intimation) नायसंनाय',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'खाजना बोसोर $1$2$3 नि सम सीमाफोर'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'सम सीमानि सिंआव, जेरै $1$2$3 सिम'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'सम सीमानि उनाव, जेरै $1$2$3 आव जोबदों'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'समाव, गोग्लैनाय आयआ $1$2$3 एबा बांसिन जायोब्लासो'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'आइनआ होनाय सिगां: $1$2$3 नि सिगां नङा'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'दफा 282(2): खाजना बोसोरनि जोबनायनिफ्राय ब्रै बोसोर, एबा गोग्लैनाय आयआ $1 एबा बांसिन जायोब्ला दो बोसोर।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'दफा 282(1): खाजना बोसोरनि जोबनायनिफ्राय ब्रै बोसोर थामदान, एबा गोग्लैनाय आयआ $1 एबा बांसिन जायोब्ला दो बोसोर थामदान।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'गेदेर गोग्लैनाय आय बुंब्ला $1 एबा बांसिन (दफा 282(1)(b) आरो (2)(b))। दफा 280 नि नटिसनि थाखाय आफिसारनि खाथियाव बेखौ दिन्थिनाय हिसाब बिजाब, कागज एबा सावगारिबो थानांगौ।'),
    ('^(\\d+) days?$',
     '$1 सान'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
