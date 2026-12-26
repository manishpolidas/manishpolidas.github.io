"""sa page sa/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='करसूचनायाः समयसीमापरीक्षा',
    title='किम् आयकरसूचना समये आगता? 2025 अधिनियमस्य समयसीमाः' + " | " + C.SITE_NAME,
    desc='सूचना, संवीक्षा (scrutiny) सूचना, पुनर्निर्धारणसूचना संशोधनं वा समये आगतम् इति परीक्षताम्: आयकर-अधिनियमः, 2025, धाराः 270, 282, 287 च।',
    blurb='किं सूचना समये अस्ति? सूचनायाः, संवीक्षासूचनायाः, पुनर्निर्धारणसूचनायाः संशोधनस्य च अन्तिमतिथिः।',
    h1='करसूचनायाः समयसीमापरीक्षा',
    lede='सूचना (intimation), संवीक्षासूचना (scrutiny), त्यक्तायस्य (escaped income) सूचना संशोधनादेशः वा प्राप्तः किम्? करवर्षं, रिटर्न-प्रेषणतिथिं, सूचनायां लिखितां तिथिं च लिखतु। प्रत्येकपदस्य कृते अधिनियमेन दत्ता अन्तिमतिथिः, भवतः सूचना तस्याः अन्तः आगता न वा इति च दृश्यते।',
    small='करवर्षात् 2026-27 आरभ्य आयकर-अधिनियमस्य, 2025 समयसीमाः गणयति। कस्यचित् वर्षस्य अन्तात् चत्वारि वर्षाणि 31 मार्च-दिने, चत्वारि वर्षाणि त्रयः मासाः च 30 जून-दिने समाप्यन्ते इति स्वीकृतम्। एषा अधिनियमस्य अस्माकं अवगतिः, भवतः विषये निर्णयः न। ' + SHORT,
    secs=[
        ('समयसीमाः', [
            'प्रक्रियानन्तरं सूचना: यस्मिन् वित्तवर्षे रिटर्न प्रेषितं तस्य अन्तात् नव मासाः (धारा 270(4); पुरातनी 143(1))। संवीक्षासूचना (scrutiny): तस्यैव वित्तवर्षस्य अन्तात् त्रयः मासाः (धारा 270(9); पुरातनी 143(2))।',
            'कारणप्रदर्शनसूचना: करवर्षस्य अन्तात् चत्वारि वर्षाणि; त्यक्तायः ₹50 लक्षाणि अधिकः वा चेत् षट् वर्षाणि (धारा 282(2); पुरातनी 148A)। त्यक्तायस्य सूचना: चत्वारि वर्षाणि त्रयः मासाः, ₹50 लक्षाणि अधिकः वा चेत् षट् वर्षाणि त्रयः मासाः (धारा 282(1); पुरातनी 148)। करवर्षस्य अन्तात् एकवर्षाभ्यन्तरे एतासु काचित् सूचना न (धारा 282(3))।',
            'संशोधनम् (rectification): यस्मिन् वित्तवर्षे आदेशः सूचना वा पारिता तस्य अन्तात् चत्वारि वर्षाणि (धारा 287(8); पुरातनी 154)।',
        ]),
        ('विश्वासात् पूर्वम्', [
            'इदं पृष्ठं करवर्षात् 2026-27 आरभ्य। पूर्ववर्षाणां कृते आयकर-अधिनियमः, 1961, 2025 अधिनियमस्य संक्रमणनियमाः (धारा 536) च निर्णयन्ति: चार्टर्ड-लेखाकारेण परीक्षयतु।',
            'अपीलस्य न्यायालयस्य वा आदेशं, अनुमोदनसमितेः (Approving Panel) निर्देशान् वा कार्यान्वितुं सूचना कदापि आगन्तुं शक्नोति (धारा 283, वित्त-अधिनियमेन, 2026 परिवर्तिता)।',
            'अन्तिमदिनं कथं गण्यते, सूचनायाः का तिथिः गण्यते, विलम्बेन आगता सूचना अमान्या वा इति न्यायालयाः निर्णयन्ति। तिथिः समीपे चेत् चार्टर्ड-लेखाकारं मिलतु, उत्तरं तु समये एव ददातु।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'करवर्षं भवतः रिटर्न च',
    'Before 2026-27':
        '2026-27 तः पूर्वम्',
    'The year the income was earned':
        'यस्मिन् वर्षे आयः अभवत्',
    'Date you filed the return':
        'रिटर्न-प्रेषणतिथिः',
    'Blank if you have not filed':
        'न प्रेषितं चेत् रिक्तं त्यजतु',
    'The notice or order':
        'सूचना आदेशः वा',
    'What did you get?':
        'भवता किं प्राप्तम्?',
    'Nothing yet: show the dates':
        'अद्यापि किमपि न: तिथीः दर्शयतु',
    'Intimation after processing (section 270(1))':
        'प्रक्रियानन्तरं सूचना (धारा 270(1))',
    'Scrutiny notice (section 270(8))':
        'संवीक्षासूचना (scrutiny) (धारा 270(8))',
    'Notice to show cause (section 281)':
        'कारणप्रदर्शनसूचना (धारा 281)',
    'Notice about escaped income (section 280)':
        'त्यक्तायस्य सूचना (धारा 280)',
    'Rectification order (section 287)':
        'संशोधनस्य (rectification) आदेशः (धारा 287)',
    'Date on the notice or order':
        'सूचनायाः आदेशस्य वा तिथिः',
    'For a scrutiny notice, the date it was served on you':
        'संवीक्षासूचनायाः कृते, यस्यां तिथौ सा भवता प्राप्ता',
    'Escaped income named in the notice':
        'सूचनायाम् उक्तः त्यक्तायः',
    'Blank if the notice does not say':
        'सूचनायां न लिखितं चेत् रिक्तं त्यजतु',
    'Rectification':
        'संशोधनम् (rectification)',
    'Date of the order or intimation being corrected':
        'संशोध्यमानस्य आदेशस्य सूचनायाः वा तिथिः',
    'Only for a rectification order':
        'केवलं संशोधनादेशस्य कृते',
    'Time limits':
        'समयसीमाः',
    'Pick the tax year to see the time limits.':
        'समयसीमाः द्रष्टुं करवर्षं चिनोतु।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'इदं पृष्ठं करवर्षात् 2026-27 आरभ्य आयकर-अधिनियमस्य, 2025 समयसीमाः गणयति। पूर्ववर्षस्य कृते पुरातनाधिनियमस्य सीमाः 2025 अधिनियमस्य संक्रमणनियमाः (धारा 536) च निर्णयन्ति: चार्टर्ड-लेखाकारेण परीक्षयतु।',
    'Pick the tax year.':
        'करवर्षं चिनोतु।',
    'Check the dates.':
        'तिथीः परीक्षताम्।',
    'Amounts can’t be below zero.':
        'राशयः शून्यात् न्यूनाः न भवितुम् अर्हन्ति।',
    'Check the filing date: a return is filed after its tax year ends.':
        'रिटर्न-प्रेषणतिथिं परीक्षताम्: करवर्षस्य समाप्तेः अनन्तरम् एव रिटर्न प्रेष्यते।',
    'Enter the date on the notice or order.':
        'सूचनायाः आदेशस्य वा तिथिं लिखतु।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'रिटर्न-प्रेषणतिथिं लिखतु: सूचनायाः संवीक्षासूचनायाः च समयसीमा ततः एव गण्यते।',
    'Enter the date of the order or intimation being corrected.':
        'संशोध्यमानस्य आदेशस्य सूचनायाः वा तिथिं लिखतु।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'तिथीः परीक्षताम्: सूचना रिटर्न-अनन्तरम् आगच्छति, संशोधनं च यं आदेशं संशोधयति तदनन्तरम्।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'धारा 270(4): यस्मिन् वित्तवर्षे रिटर्न प्रेषितं तस्य अन्तात् नवमासानन्तरं काचित् सूचना न।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'धारा 270(9): यस्मिन् वित्तवर्षे रिटर्न प्रेषितं तस्य अन्तात् त्रिमासानन्तरं काचित् संवीक्षासूचना न।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'धारा 287(8): संशोध्यमानस्य आदेशस्य सूचनायाः वा वित्तवर्षस्य अन्तात् चतुर्वर्षानन्तरं किमपि संशोधनं न।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'प्रत्येकपदस्य अन्तिमतिथिः, यथा आयकर-अधिनियमः, 2025 निर्धारयति।',
    'Days to spare':
        'अवशिष्टदिनानि',
    'Days after the last date':
        'अन्तिमतिथेः अनन्तरं दिनानि',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'सूचना भवतः रिटर्न-कृते दातुं शक्नोति इति सर्वपूर्वा तिथिः (धारा 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'सूचना भवतः रिटर्न-कृते दातुं शक्नोति इति सर्वान्तिमा तिथिः (धारा 280(1)(c))',
    'Needs the filing date':
        'रिटर्न-प्रेषणतिथिः आवश्यकी',
    'Intimation after processing, last date (section 270(4))':
        'प्रक्रियानन्तरं सूचना, अन्तिमतिथिः (धारा 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'संवीक्षासूचना, अन्तिमतिथिः (धारा 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'कारणप्रदर्शनसूचना त्यक्तायसूचना वा, ततः पूर्वं न (धारा 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'कारणप्रदर्शनसूचना, अन्तिमतिथिः (धारा 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'कारणप्रदर्शनसूचना, महान् त्यक्तायः (धारा 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'त्यक्तायस्य सूचना, अन्तिमतिथिः (धारा 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'त्यक्तायस्य सूचना, महान् त्यक्तायः (धारा 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'संशोधनम्, अन्तिमतिथिः (धारा 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'रिटर्न-प्रेषणतिथिं विना सूचनायाः संवीक्षासूचनायाः च समयसीमा गणयितुं न शक्यते।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'अपीलस्य न्यायालयस्य वा आदेशं, अनुमोदनसमितेः (Approving Panel) निर्देशान् वा कार्यान्वितुं सूचना पश्चात् अपि आगन्तुं शक्नोति (धारा 283, वित्त-अधिनियमेन, 2026 परिवर्तिता)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'सूचना आदेशः वा समयसीमायाः बहिः आगतः चेत्, उत्तरे तत् लिखतु, चार्टर्ड-लेखाकाराय च दर्शयतु: इदं पृष्ठम् अधिनियमस्य अवगतिः, भवतः विषये निर्णयः न।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'अधिनियमस्य अस्माकम् अवगत्या गणितम्: करवर्षस्य अन्तात् चत्वारि वर्षाणि 31 मार्च-दिने, चत्वारि वर्षाणि त्रयः मासाः च 30 जून-दिने समाप्यन्ते। संवीक्षासूचनायां अधिनियमः यस्मिन् दिने सा भवता प्राप्ता तत् गणयति; अन्यासु यस्मिन् दिने सा निर्गता पारिता वा।',
    'Value':
        'मूल्यम्',
    'Notice explainer':
        'सूचनाबोधः',
    'Appeal deadline and fee calculator':
        'अपीलस्य अन्तिमतिथिः शुल्कं च',
    'Intimation checker':
        'सूचना (intimation) परीक्षा',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'करवर्षस्य $1$2$3 समयसीमाः'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'समयसीमायाः अन्तः, या $1$2$3 पर्यन्तम्'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'समयसीमायाः अनन्तरम्, या $1$2$3 दिने समाप्ता'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'समये, केवलं यदि त्यक्तायः $1$2$3 अधिकः वा'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'अधिनियमस्य अनुमतेः पूर्वम्: $1$2$3 तः पूर्वं न'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(2): करवर्षस्य अन्तात् चत्वारि वर्षाणि, त्यक्तायः $1 अधिकः वा चेत् षट् वर्षाणि।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'धारा 282(1): करवर्षस्य अन्तात् चत्वारि वर्षाणि त्रयः मासाः, त्यक्तायः $1 अधिकः वा चेत् षट् वर्षाणि त्रयः मासाः।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'महान् त्यक्तायः नाम $1 अधिकः वा (धारा 282(1)(b), (2)(b) च)। धारा 280 सूचनायाः कृते अधिकारिणः समीपे तत् दर्शयन्ति लेखपुस्तकानि, पत्राणि, प्रमाणानि वा अपि भवेयुः।'),
    ('^(\\d+) days?$',
     '$1 दिनानि'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
