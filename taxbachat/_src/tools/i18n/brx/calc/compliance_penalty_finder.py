"""brx page brx/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='आयदा मानथि जरिमाना नागिरग्रा',
    title='गोग्लैनाय फाइलिंगनि थाखाय आय खाजना फि आरो जरिमाना: रां आरो बांसिनसिन सीमा' + " | " + C.SITE_NAME,
    desc='रिटार्न, TDS स्टेटमेन्ट, ट्याक्स अडिट, SFT एबा नोटिस गोग्लैबाय? आय खाजना आइन, 2025 बादि फि एबा जरिमाना, बेनि बांसिनसिन सीमा आरो दफा।',
    blurb='रिटार्न, TDS स्टेटमेन्ट, ट्याक्स अडिट एबा नोटिस गोग्लैबाय? फि एबा जरिमाना, आरो बेयो बांसिनसिन बिसिमबो जाथारो।',
    h1='आयदा मानथि जरिमाना नागिरग्रा',
    lede='मा गोग्लैबाय आरो बिसिमबो देरि जाबाय बासिख। बेयो फि नामा जरिमाना, रां, बांसिनसिन सीमा आरो दफा नुगोन। जेराव गुबुन कैलकुलेटरा आबुं हिसाब खालामो, बेराव बेनि लिंक मोनगोन।',
    small='ट्याक्स अडिट आरो दफा 172 रिपर्टनि फियाव 30 सान सिम देरिखौ “मोनसे दान सिम” होनना लानाय जादों। बेयो आइननि रांफोरखौ दिन्थियो; खायसे जरिमानायाव मावखुंगिरिया खमसि लाखिनो हायो, एबा गेबें जाहोन थाब्ला जेबो नङा। ' + SHORT,
    secs=[
        ('फि आरो जरिमाना मोनसे नायनायाव', [
            'देरिखौ रिटार्न: गासै आय ₹5,00,000 सिम जाब्ला फि ₹1,000, नङाब्ला ₹5,000 (दफा 428(a), गोजाम 234F); गुबा दान उनाव सुजुनाय रिटार्नआवबो बेनो फि (दफा 428(b))। देरिखौ TDS एबा TCS स्टेटमेन्ट: सानफ्रोम ₹200, स्टेटमेन्टनि TDS सिम (दफा 427(1), गोजाम 234E); मोनसे दाननिख्रुइ बांसिन देरि जाब्ला ₹10,000 निफ्राय ₹1,00,000 सिम जरिमानाबो (दफा 461)।',
            'ट्याक्स अडिट रिपर्ट: मोनसे दान सिम देरि जाब्ला ₹75,000, उनाव ₹1,50,000 (दफा 428(c), गोजाम 271B)। दफा 172 रिपर्ट: ₹50,000 आरो ₹1,00,000 (दफा 428(d))। SFT: सानफ्रोम ₹200, बांसिनसिन ₹1,00,000 (दफा 427(3)); नोटिसनि उनावबो होदोंआब्ला सानफ्रोम ₹1,000, बांसिनसिन ₹1,00,000 (दफा 454)।',
            'आधार-PAN देरिखौ लोगो खालामनाय: ₹1,000 (दफा 430, नियम 158(10))। हिसाबनि बहि दोनथियाब्ला: ₹25,000 (दफा 441)। दफा 268(1) नि नोटिसनि फिननाय होआब्ला: गोनांथि गोग्लैनाय फ्रायथिआव ₹10,000 (दफा 465(1)(d))। TDS दाथियाब्ला: बै खाजनानि समान (दफा 448)। सीमानिख्रुइ बांसिन नगद लेनदेन: बै रांनि समान (दफा 450, 451, 453)। खमसि आय दिन्थिनाय: बेनि खाजनानि 50%, गोरोन्थि गैयि फोरमायथिआव 200% (दफा 439)।',
        ]),
        ('फि नामा जरिमाना?', [
            'फि (दफा 427 निफ्राय 430) देरि जायोब्लाबो आइन बादि जायो, आरो होदोंनायनि सिगाङावनो होनांगौ। दफा 470 नि गेबें जाहोननि रेहाइया जरिमानानि थाखाय, फिनि थाखाय नङा, आइन फरायनानै जों बेखौ बुजिगासिनो। जरिमाना सुनानायनि उनाव हुकुमजों लाखिनाय जायो (दफा 471)। बिथाय आइन, 2026 आ ट्याक्स अडिट, दफा 172 रिपर्ट आरो देरिखौ SFT नि गोजाम जरिमानाफोरखौ खाजना बोसोर 2026-27 निफ्राय थाखो फि खालामबाय।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'मा जाबाय',
    'What did you miss?':
        'मा गोग्लैबाय?',
    'Income tax return filed after the due date':
        'थाखो तारिखनि उनाव आय खाजना रिटार्न होदोंबाय',
    'Revised return filed more than nine months after the tax year':
        'खाजना बोसोरनि गुबा दाननिख्रुइ बांसिन उनाव सुजुनाय रिटार्न',
    'TDS or TCS statement filed late':
        'TDS एबा TCS स्टेटमेन्ट देरिखौ होदोंबाय',
    'TDS not deducted or not paid':
        'TDS दाथाखै एबा जमा खालामाखै',
    'Tax audit report late or not filed':
        'ट्याक्स अडिट रिपर्ट देरि एबा होदोंआखै',
    'Section 172 accountant’s report late (transfer pricing)':
        'दफा 172 नि एकाउन्टेन्ट रिपर्ट देरि (ट्रान्सफार प्राइसिं)',
    'Statement of financial transactions (SFT) filed late':
        'बिथाय लेनदेननि स्टेटमेन्ट (SFT) देरिखौ होदोंबाय',
    'SFT still not filed after a notice':
        'नोटिसनि उनावबो SFT होदोंआखै',
    'Aadhaar not linked to PAN in time':
        'आधारखौ समाव PAN जों लोगो खालामाखै',
    'Books of account not kept':
        'हिसाबनि बहि दोनथाखै',
    'Notice under section 268(1) not answered':
        'दफा 268(1) नि नोटिसनि फिननाय होआखै',
    'Cash loan, receipt or repayment over the limit':
        'सीमानिख्रुइ बांसिन नगद दाहार, मोननाय एबा फिन होनाय',
    'Income under-reported in the return':
        'रिटार्नआव खमसि आय दिन्थिबाय',
    'Days late':
        'देरि जानाय सान',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ट्याक्स अडिट रिपर्ट, दफा 172 रिपर्ट आरो SFT नि थाखाय: थाखो तारिखनिफ्राय (एबा नोटिसनि सम जोबनायनिफ्राय) होदोंनाय सान सिमनि सानफोर',
    'Amount involved':
        'सोमोन्दो गोनां रां',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'देरि सुजुनाय रिटार्ननि थाखाय गासै आय; TDS नि थाखाय दाथाखै एबा जमा खालामाखै खाजना; नगद दाहार, मोननाय एबा फिन होनायनि थाखाय नगद रां',
    'Fee or penalty':
        'फि एबा जरिमाना',
    'Pick what you missed.':
        'मा गोग्लैबाय बासिख।',
    'Days and amounts can’t be below zero.':
        'सान आरो रांफोरा लाओनि खिथि गाहायाव जाया।',
    'Enter the number of days late.':
        'देरि जानाय साननि अनजिमा हो।',
    'Enter your total income for the year.':
        'बोसोरनि गासै आय हो।',
    'Enter the tax not deducted or not paid.':
        'दाथाखै एबा जमा खालामाखै खाजना हो।',
    'Enter the cash amount.':
        'नगद रां हो।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'मोनसे दान खाथि: बे बिलाइया 30 सान सिमखौ मोनसे दान होनना लायो। 28 निफ्राय 31 साननि देरिया दान बादि जायखिजाया आरिमाव गोग्लैनो हायो।',
    'Fixed amount':
        'थाखो रां',
    'The TDS or TCS in the statement':
        'स्टेटमेन्टनि TDS एबा TCS',
    'The tax not deducted or not paid':
        'दाथाखै एबा जमा खालामाखै खाजना',
    'Fixed amount for each default':
        'गोग्लैनाय फ्रायथिआव थाखो रां',
    'The amount in cash':
        'नगद रां',
    'Set by the tax on the under-reported income':
        'खमसि दिन्थिनाय आयनि खाजना बादि',
    'Equal to the tax not deducted or not paid':
        'दाथाखै एबा जमा खालामाखै खाजनानि समान',
    'Equal to the amount taken, received or repaid in cash':
        'नगदआव लानाय, मोननाय एबा फिन होनाय रांनि समान',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'नोंथांनि थाखाय रिटार्न होदोंनाया नांगौनो नङा जाब्ला फि गैया। बाकि खाजनायाव दानफ्रोम 1% सुद गुबुन (दफा 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'खाजना बोसोर जोबनायनि गुबा दाननिख्रुइ बांसिन उनाव होदोंनाय सुजुनाय रिटार्नआव लायो। दफा 263(5) आ जिनैस दान सिम सुजुनाय रिटार्न होदोंनो होयो।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'दाथाखै एबा देरिखौ जमा खालामनाय TDS आव सुदबो लायो (दफा 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'बिथाय आइन, 2026 आ बे जरिमानाखौ खाजना बोसोर 2026-27 निफ्राय थाखो फि खालामबाय।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'दफा 508(7) नि नोटिसनि उनावबो होदोंआब्ला दफा 454 नि जरिमानाबो लायनो हायो: बेखौ नायनो बै बासिखांथिखौ बासिख।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आय खाजना नियम, 2026 नि नियम 158(10) आ बे फिखौ थाखो खालामो। फि होनानै आधार लोगो खालामनाय सिम नोंथांनि PAN आ खामानि मावा (नियम 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'देरि जाब्लाबो नोटिसनि फिननाय हो, आरो फिननायनि सान्दुं दोन।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'नगद सीमा लायो नामा नङा, बेयो रां, सुबुं आरो रांनि रोखोमनि सायाव नेसेन: सिगाङाव थांनायनि सिगां नायसं।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'खाजना, सुद आरो गोबां आय खाजना होनानै आपिल खालामाब्ला निमाहानि लामा खेवसिन (दफा 440)।',
    'Fee':
        'फि',
    'Penalty':
        'जरिमाना',
    'Penalty that can be imposed':
        'लाखिनो हानाय जरिमाना',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'गाहायाव लिंक खालामनाय कैलकुलेटरा आबुं हिसाब खालामो, लायनाय जायगायाव सुदजों लोगो।',
    'A fee is due by law once you are late, and is paid before you file.':
        'देरि जायोब्लाबो फि आइन बादि जायो, आरो होदोंनायनि सिगाङावनो होनांगौ।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'जरिमाना सुनानायनि उनाव हुकुमजों लाखिनाय जायो (दफा 471)। गेबें जाहोन दिन्थिब्ला लाखिया (दफा 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'जरिमाना सुनानायनि उनाव हुकुमजों लाखिनाय जायो (दफा 471)। दफा 470 नि गेबें जाहोननि रेहाइया बेयाव लाया।',
    'Section (Income-tax Act, 2025)':
        'दफा (आय खाजना आइन, 2025)',
    'Old section (1961 Act)':
        'गोजाम दफा (1961 आइन)',
    'Rule':
        'नियम',
    'Most it can be':
        'बांसिनसिन',
    'Total income':
        'गासै आय',
    'Amount':
        'रां',
    'Worked out on another calculator':
        'हिसाब गुबुन कैलकुलेटराव',
    'Work out the full sum:':
        'आबुं हिसाब खालाम:',
    'Late filing fee and interest calculator':
        'देरि रिटार्ननि फि आरो सुद कैलकुलेटर',
    'Revised return checker':
        'सुजुनाय रिटार्न नायसंनाय',
    'TDS late interest and fee calculator':
        'TDS देरिनि सुद आरो फि कैलकुलेटर',
    'Tax audit checker':
        'ट्याक्स अडिट नायसंनाय',
    'Books of account checker':
        'हिसाबनि बहि नायसंनाय',
    'Cash rules checker':
        'नगद नियम नायसंनाय',
    'Penalty and waiver calculator':
        'जरिमाना आरो निमाहा कैलकुलेटर',
    'Item':
        'मुवा',
    'Value':
        'बेसेन',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'गासै आय $2 सिम जाब्ला $1, नङाब्ला $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेन्ट देरि जानाय सानफ्रोम $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'मोनसे दाननिख्रुइ बांसिन देरि जाब्ला एबा होदोंआब्ला $1 निफ्राय $2 सिम जरिमानाबो लायनो हायो (दफा 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'मोनसे दान सिम देरि जाब्ला $1, उनाव $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'नोटिसनि सम जोबनायनि उनाव सानफ्रोम $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'थाखो $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'गोग्लैनाय फ्रायथिआव $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'खमसि दिन्थिनाय आयनि खाजनानि $1, गोरोन्थि गैयि फोरमायथि जाब्ला $2'),
    ('^(\\d+) days?$',
     '$1 सान'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
