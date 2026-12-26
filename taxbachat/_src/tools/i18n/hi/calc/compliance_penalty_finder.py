"""hi page hi/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अनुपालन जुर्माना खोजक',
    title='छूटी फ़ाइलिंग पर आयकर फ़ीस और जुर्माने: रक़म और अधिकतम सीमा' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS स्टेटमेंट, टैक्स ऑडिट, SFT या नोटिस छूट गया? आयकर अधिनियम, 2025 के तहत फ़ीस या जुर्माना, उसकी अधिकतम सीमा और धारा।',
    blurb='रिटर्न, TDS स्टेटमेंट, टैक्स ऑडिट या नोटिस छूट गया? फ़ीस या जुर्माना, और वह ज़्यादा से ज़्यादा कितना हो सकता है।',
    h1='अनुपालन जुर्माना खोजक',
    lede='चुनें कि क्या छूटा और कितनी देर हुई। आपको दिखेगा कि यह फ़ीस है या जुर्माना, रक़म, अधिकतम सीमा और धारा। जहाँ कोई दूसरा कैलकुलेटर पूरा हिसाब करता है, वहाँ उसका लिंक मिलेगा।',
    small='टैक्स ऑडिट और धारा 172 रिपोर्ट की फ़ीस में 30 दिन तक की देरी को “एक महीने तक” माना गया है। यह क़ानून की रक़में दिखाता है; कुछ जुर्मानों में अधिकारी कम लगा सकते हैं, या ठोस वजह होने पर कुछ नहीं। ' + SHORT,
    secs=[
        ('फ़ीस और जुर्माने एक नज़र में', [
            'देर से रिटर्न: फ़ीस ₹1,000 अगर कुल आय ₹5,00,000 तक, वरना ₹5,000 (धारा 428(a), पुरानी 234F)। नौ महीने बाद संशोधित रिटर्न पर भी यही फ़ीस (धारा 428(b))।',
            'देर से TDS या TCS स्टेटमेंट: ₹200 रोज़, स्टेटमेंट के TDS तक (धारा 427(1), पुरानी 234E); एक महीने से ज़्यादा देर पर ₹10,000 से ₹1,00,000 तक जुर्माना भी (धारा 461)।',
            'टैक्स ऑडिट रिपोर्ट: एक महीने तक की देरी पर ₹75,000, उसके बाद ₹1,50,000 (धारा 428(c), पुरानी 271B)। धारा 172 की रिपोर्ट: ₹50,000 और ₹1,00,000 (धारा 428(d))। SFT: ₹200 रोज़, अधिकतम ₹1,00,000 (धारा 427(3)); नोटिस के बाद भी न भरा हो तो ₹1,000 रोज़, अधिकतम ₹1,00,000 (धारा 454)।',
            'आधार-PAN देर से जोड़ना: ₹1,000 (धारा 430, नियम 158(10))। खाते न रखना: ₹25,000 (धारा 441)। धारा 268(1) के नोटिस का जवाब न देना: हर चूक पर ₹10,000 (धारा 465(1)(d))। TDS न काटना: उस कर के बराबर (धारा 448)। सीमा से ज़्यादा नक़द लेन-देन: उस रक़म के बराबर (धारा 450, 451, 453)। कम आय दिखाना: उस पर बने कर का 50%, ग़लत जानकारी पर 200% (धारा 439)।',
        ]),
        ('फ़ीस या जुर्माना?', [
            'फ़ीस (धारा 427 से 430) देर होते ही क़ानून से बनती है और फ़ाइल करने से पहले भरी जाती है। धारा 470 की ठोस वजह वाली राहत जुर्मानों के लिए है, फ़ीस के लिए नहीं, ऐसा हम अधिनियम को पढ़कर समझते हैं।',
            'जुर्माना सुनवाई के बाद आदेश से लगता है (धारा 471)। ऊपर के ज़्यादातर जुर्माने ठोस वजह साबित करने पर नहीं लगते (धारा 470)। वित्त अधिनियम, 2026 ने टैक्स ऑडिट, धारा 172 रिपोर्ट और देर से SFT के पुराने जुर्मानों को कर वर्ष 2026-27 से तय फ़ीस बना दिया।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'क्या हुआ',
    'What did you miss?':
        'क्या छूट गया?',
    'Income tax return filed after the due date':
        'आयकर रिटर्न नियत तारीख़ के बाद भरा',
    'Revised return filed more than nine months after the tax year':
        'कर वर्ष के नौ महीने से ज़्यादा बाद संशोधित रिटर्न भरा',
    'TDS or TCS statement filed late':
        'TDS या TCS स्टेटमेंट देर से भरा',
    'TDS not deducted or not paid':
        'TDS नहीं काटा या जमा नहीं किया',
    'Tax audit report late or not filed':
        'टैक्स ऑडिट रिपोर्ट देर से या नहीं भरी',
    'Section 172 accountant’s report late (transfer pricing)':
        'धारा 172 की अकाउंटेंट रिपोर्ट देर से (ट्रांसफ़र प्राइसिंग)',
    'Statement of financial transactions (SFT) filed late':
        'वित्तीय लेन-देन का स्टेटमेंट (SFT) देर से भरा',
    'SFT still not filed after a notice':
        'नोटिस के बाद भी SFT नहीं भरा',
    'Aadhaar not linked to PAN in time':
        'आधार समय पर PAN से नहीं जोड़ा',
    'Books of account not kept':
        'खाते (books of account) नहीं रखे',
    'Notice under section 268(1) not answered':
        'धारा 268(1) के नोटिस का जवाब नहीं दिया',
    'Cash loan, receipt or repayment over the limit':
        'सीमा से ज़्यादा नक़द क़र्ज़, प्राप्ति या वापसी',
    'Income under-reported in the return':
        'रिटर्न में आय कम दिखाई',
    'Days late':
        'देर के दिन',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'टैक्स ऑडिट रिपोर्ट, धारा 172 रिपोर्ट और SFT के लिए: नियत तारीख़ से (या नोटिस का समय ख़त्म होने से) फ़ाइल करने के दिन तक के दिन',
    'Amount involved':
        'संबंधित रक़म',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'देर से संशोधित रिटर्न के लिए कुल आय; TDS के लिए न काटा या न जमा किया कर; नक़द क़र्ज़, प्राप्ति या वापसी के लिए नक़द रक़म',
    'Fee or penalty':
        'फ़ीस या जुर्माना',
    'Pick what you missed.':
        'चुनें कि क्या छूटा।',
    'Days and amounts can’t be below zero.':
        'दिन और रक़में शून्य से कम नहीं हो सकतीं।',
    'Enter the number of days late.':
        'देर के दिन डालें।',
    'Enter your total income for the year.':
        'साल की अपनी कुल आय डालें।',
    'Enter the tax not deducted or not paid.':
        'न काटा या न जमा किया कर डालें।',
    'Enter the cash amount.':
        'नक़द रक़म डालें।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'लगभग एक महीना: यह पेज 30 दिन तक को एक महीना मानता है। 28 से 31 दिन की देरी महीने के हिसाब से किसी भी तरफ़ पड़ सकती है।',
    'Fixed amount':
        'तय रक़म',
    'The TDS or TCS in the statement':
        'स्टेटमेंट का TDS या TCS',
    'The tax not deducted or not paid':
        'न काटा या न जमा किया कर',
    'Fixed amount for each default':
        'हर चूक पर तय रक़म',
    'The amount in cash':
        'नक़द रक़म',
    'Set by the tax on the under-reported income':
        'कम दिखाई आय पर बने कर से तय',
    'Equal to the tax not deducted or not paid':
        'न काटे या न जमा किए कर के बराबर',
    'Equal to the amount taken, received or repaid in cash':
        'नक़द में ली, पाई या लौटाई रक़म के बराबर',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'अगर आपको रिटर्न भरना ज़रूरी ही नहीं था, तो कोई फ़ीस नहीं। बकाया कर पर 1% महीना ब्याज अलग से (धारा 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'यह कर वर्ष ख़त्म होने के नौ महीने से ज़्यादा बाद भरे संशोधित रिटर्न पर लगती है। धारा 263(5) संशोधित रिटर्न बारह महीने तक भरने देती है।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'न काटे या देर से जमा TDS पर ब्याज भी लगता है (धारा 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त अधिनियम, 2026 ने इस जुर्माने को कर वर्ष 2026-27 से तय फ़ीस बना दिया।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'धारा 508(7) के नोटिस के बाद भी न भरा हो, तो धारा 454 का जुर्माना भी लग सकता है: उसे देखने के लिए वह विकल्प चुनें।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर नियम, 2026 का नियम 158(10) यह फ़ीस तय करता है। फ़ीस भरकर आधार जोड़ने तक आपका PAN निष्क्रिय रहता है (नियम 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'देर हो गई हो तब भी नोटिस का जवाब दें, और जवाब का सबूत रखें।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'नक़द सीमा लागू होती है या नहीं, यह रक़म, व्यक्ति और पैसे की तरह पर निर्भर है: आगे बढ़ने से पहले जाँच लें।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'अगर आप कर, ब्याज और अतिरिक्त आयकर भर दें और अपील न करें, तो माफ़ी का रास्ता खुला है (धारा 440)।',
    'Fee':
        'फ़ीस',
    'Penalty':
        'जुर्माना',
    'Penalty that can be imposed':
        'लग सकने वाला जुर्माना',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'नीचे लिंक किया कैलकुलेटर पूरा हिसाब करता है, जहाँ लागू हो वहाँ ब्याज समेत।',
    'A fee is due by law once you are late, and is paid before you file.':
        'देर होते ही फ़ीस क़ानून से बनती है, और फ़ाइल करने से पहले भरी जाती है।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'जुर्माना सुनवाई के बाद आदेश से लगता है (धारा 471)। ठोस वजह दिखाने पर नहीं लगता (धारा 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'जुर्माना सुनवाई के बाद आदेश से लगता है (धारा 471)। धारा 470 की ठोस वजह वाली राहत इस पर लागू नहीं होती।',
    'Section (Income-tax Act, 2025)':
        'धारा (आयकर अधिनियम, 2025)',
    'Old section (1961 Act)':
        'पुरानी धारा (1961 अधिनियम)',
    'Rule':
        'नियम',
    'Most it can be':
        'ज़्यादा से ज़्यादा',
    'Total income':
        'कुल आय',
    'Amount':
        'रक़म',
    'Worked out on another calculator':
        'हिसाब दूसरे कैलकुलेटर पर',
    'Work out the full sum:':
        'पूरा हिसाब करें:',
    'Late filing fee and interest calculator':
        'देर से रिटर्न की फ़ीस और ब्याज कैलकुलेटर',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'TDS late interest and fee calculator':
        'TDS देरी ब्याज और फ़ीस कैलकुलेटर',
    'Tax audit checker':
        'टैक्स ऑडिट जाँच',
    'Books of account checker':
        'खाते (books of account) जाँच',
    'Cash rules checker':
        'नक़द नियम जाँच',
    'Penalty and waiver calculator':
        'जुर्माना और माफ़ी कैलकुलेटर',
    'Item':
        'मद',
    'Value':
        'मान',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'कुल आय $2 तक हो तो $1, वरना $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेंट की देरी में रोज़ $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'एक महीने से ज़्यादा देर हो या स्टेटमेंट भरा ही न हो, तो $1 से $2 तक जुर्माना भी लग सकता है (धारा 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'एक महीने तक की देरी पर $1, उसके बाद $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'नोटिस का समय ख़त्म होने के बाद रोज़ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'तय $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'हर चूक पर $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'कम दिखाई आय पर बने कर का $1, ग़लत जानकारी हो तो $2'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
