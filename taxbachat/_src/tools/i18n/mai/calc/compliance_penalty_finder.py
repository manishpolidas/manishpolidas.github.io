"""mai page mai/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अनुपालन जुर्माना खोजक',
    title='छूटल फाइलिंग पर आयकर फीस आ जुर्माना: रकम आ अधिकतम सीमा' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS स्टेटमेंट, टैक्स ऑडिट, SFT वा नोटिस छूटि गेल? आयकर अधिनियम, 2025 क अन्तर्गत फीस वा जुर्माना, ओकर अधिकतम सीमा आ धारा।',
    blurb='रिटर्न, TDS स्टेटमेंट, टैक्स ऑडिट वा नोटिस छूटि गेल? फीस वा जुर्माना, आ ओ बेसी सँ बेसी कतेक भ’ सकैत अछि।',
    h1='अनुपालन जुर्माना खोजक',
    lede='चुनू जे की छूटल आ कतेक देरी भेल। अहाँ देखब जे ई फीस अछि वा जुर्माना, रकम, अधिकतम सीमा आ धारा। जतय कोनो दोसर कैलकुलेटर पूरा हिसाब करैत अछि, ओतय ओकर लिंक भेटत।',
    small='टैक्स ऑडिट आ धारा 172 रिपोर्टक फीसमे 30 दिन धरिक देरीकेँ “एक मास धरि” मानल गेल अछि। ई कानूनक रकम देखबैत अछि; किछु जुर्मानामे अधिकारी कम लगा सकैत छथि, वा ठोस कारण हो तँ किछु नहि। ' + SHORT,
    secs=[
        ('फीस आ जुर्माना एक नजरिमे', [
            'देरीसँ रिटर्न: कुल आय ₹5,00,000 धरि हो तँ फीस ₹1,000, नहि तँ ₹5,000 (धारा 428(a), पुरान 234F); नौ मास बाद संशोधित रिटर्न पर सेहो यैह फीस (धारा 428(b))। देरीसँ TDS वा TCS स्टेटमेंट: रोज ₹200, स्टेटमेंटक TDS धरि (धारा 427(1), पुरान 234E); एक माससँ बेसी देरी पर ₹10,000 सँ ₹1,00,000 धरि जुर्माना सेहो (धारा 461)।',
            'टैक्स ऑडिट रिपोर्ट: एक मास धरि देरी पर ₹75,000, ओकर बाद ₹1,50,000 (धारा 428(c), पुरान 271B)। धारा 172 रिपोर्ट: ₹50,000 आ ₹1,00,000 (धारा 428(d))। SFT: रोज ₹200, अधिकतम ₹1,00,000 (धारा 427(3)); नोटिसक बादो नहि भरल तँ रोज ₹1,000, अधिकतम ₹1,00,000 (धारा 454)।',
            'आधार-PAN देरीसँ जोड़ब: ₹1,000 (धारा 430, नियम 158(10))। हिसाबक बही नहि राखब: ₹25,000 (धारा 441)। धारा 268(1) क नोटिसक जवाब नहि देब: हर चूक पर ₹10,000 (धारा 465(1)(d))। TDS नहि काटब: ओहि करक बराबर (धारा 448)। सीमासँ बेसी नगद लेन-देन: ओहि रकमक बराबर (धारा 450, 451, 453)। कम आय देखाएब: ओहि पर करक 50%, गलत जानकारी पर 200% (धारा 439)।',
        ]),
        ('फीस वा जुर्माना?', [
            'फीस (धारा 427 सँ 430) देरी होइते कानूनसँ बनैत अछि आ फाइल करबासँ पहिने भरय पड़ैत अछि। धारा 470 क ठोस कारण बला राहत जुर्मानाक लेल अछि, फीसक लेल नहि, से हम अधिनियम पढ़ि बुझैत छी। जुर्माना सुनवाइक बाद आदेशसँ लगैत अछि (धारा 471)। वित्त अधिनियम, 2026 टैक्स ऑडिट, धारा 172 रिपोर्ट आ देरीसँ SFT क पुरान जुर्मानाकेँ कर वर्ष 2026-27 सँ तय फीस बना देलक।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'की भेल',
    'What did you miss?':
        'की छूटि गेल?',
    'Income tax return filed after the due date':
        'नियत तारीखक बाद आयकर रिटर्न भरल',
    'Revised return filed more than nine months after the tax year':
        'कर वर्षक नौ माससँ बेसी बाद संशोधित रिटर्न',
    'TDS or TCS statement filed late':
        'TDS वा TCS स्टेटमेंट देरीसँ भरल',
    'TDS not deducted or not paid':
        'TDS नहि काटल वा जमा नहि कयल',
    'Tax audit report late or not filed':
        'टैक्स ऑडिट रिपोर्ट देरीसँ वा नहि भरल',
    'Section 172 accountant’s report late (transfer pricing)':
        'धारा 172 क अकाउंटेंट रिपोर्ट देरीसँ (ट्रांसफर प्राइसिंग)',
    'Statement of financial transactions (SFT) filed late':
        'वित्तीय लेन-देनक स्टेटमेंट (SFT) देरीसँ भरल',
    'SFT still not filed after a notice':
        'नोटिसक बादो SFT नहि भरल',
    'Aadhaar not linked to PAN in time':
        'आधार समय पर PAN सँ नहि जोड़ल',
    'Books of account not kept':
        'हिसाबक बही नहि राखल',
    'Notice under section 268(1) not answered':
        'धारा 268(1) क नोटिसक जवाब नहि देल',
    'Cash loan, receipt or repayment over the limit':
        'सीमासँ बेसी नगद कर्ज, प्राप्ति वा वापसी',
    'Income under-reported in the return':
        'रिटर्नमे आय कम देखाओल',
    'Days late':
        'देरीक दिन',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'टैक्स ऑडिट रिपोर्ट, धारा 172 रिपोर्ट आ SFT क लेल: नियत तारीखसँ (वा नोटिसक समय खतम भेलासँ) फाइल करबाक दिन धरिक दिन',
    'Amount involved':
        'संबंधित रकम',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'देरीसँ संशोधित रिटर्नक लेल कुल आय; TDS क लेल नहि काटल वा जमा नहि कयल कर; नगद कर्ज, प्राप्ति वा वापसीक लेल नगद रकम',
    'Fee or penalty':
        'फीस वा जुर्माना',
    'Pick what you missed.':
        'चुनू जे की छूटल।',
    'Days and amounts can’t be below zero.':
        'दिन आ रकम शून्यसँ कम नहि भ’ सकैत अछि।',
    'Enter the number of days late.':
        'देरीक दिन भरू।',
    'Enter your total income for the year.':
        'सालक कुल आय भरू।',
    'Enter the tax not deducted or not paid.':
        'नहि काटल वा जमा नहि कयल कर भरू।',
    'Enter the cash amount.':
        'नगद रकम भरू।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'लगभग एक मास: ई पन्ना 30 दिन धरिकेँ एक मास मानैत अछि। 28 सँ 31 दिनक देरी मासक हिसाबसँ कोनो दिस पड़ि सकैत अछि।',
    'Fixed amount':
        'तय रकम',
    'The TDS or TCS in the statement':
        'स्टेटमेंटक TDS वा TCS',
    'The tax not deducted or not paid':
        'नहि काटल वा जमा नहि कयल कर',
    'Fixed amount for each default':
        'हर चूक पर तय रकम',
    'The amount in cash':
        'नगद रकम',
    'Set by the tax on the under-reported income':
        'कम देखाओल आय पर करसँ तय',
    'Equal to the tax not deducted or not paid':
        'नहि काटल वा जमा नहि कयल करक बराबर',
    'Equal to the amount taken, received or repaid in cash':
        'नगदमे लेल, पाओल वा लौटाओल रकमक बराबर',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'जँ अहाँक लेल रिटर्न भरब जरूरिए नहि छल, तँ कोनो फीस नहि। बकाया कर पर 1% मासिक ब्याज अलग (धारा 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'ई कर वर्ष खतम भेलाक नौ माससँ बेसी बाद भरल संशोधित रिटर्न पर लगैत अछि। धारा 263(5) संशोधित रिटर्न बारह मास धरि भरय दैत अछि।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'नहि काटल वा देरीसँ जमा TDS पर ब्याज सेहो लगैत अछि (धारा 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त अधिनियम, 2026 एहि जुर्मानाकेँ कर वर्ष 2026-27 सँ तय फीस बना देलक।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'धारा 508(7) क नोटिसक बादो नहि भरल हो तँ धारा 454 क जुर्माना सेहो लागि सकैत अछि: ओ देखबाक लेल ओ विकल्प चुनू।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर नियम, 2026 क नियम 158(10) ई फीस तय करैत अछि। फीस भरि आधार जोड़बा धरि अहाँक PAN निष्क्रिय रहैत अछि (नियम 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'देरी भ’ गेल हो तखनो नोटिसक जवाब दिअ, आ जवाबक सबूत राखू।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'नगद सीमा लागू होइत अछि वा नहि, ई रकम, व्यक्ति आ पाइक प्रकार पर निर्भर अछि: आगाँ बढ़बासँ पहिने जाँचि लिअ।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'जँ अहाँ कर, ब्याज आ अतिरिक्त आयकर भरि दी आ अपील नहि करी, तँ माफीक रस्ता खुजल अछि (धारा 440)।',
    'Fee':
        'फीस',
    'Penalty':
        'जुर्माना',
    'Penalty that can be imposed':
        'लागि सकय बला जुर्माना',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'नीचाँ लिंक कयल कैलकुलेटर पूरा हिसाब करैत अछि, जतय लागू हो ओतय ब्याज सहित।',
    'A fee is due by law once you are late, and is paid before you file.':
        'देरी होइते फीस कानूनसँ बनैत अछि, आ फाइल करबासँ पहिने भरय पड़ैत अछि।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'जुर्माना सुनवाइक बाद आदेशसँ लगैत अछि (धारा 471)। ठोस कारण देखौला पर नहि लगैत अछि (धारा 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'जुर्माना सुनवाइक बाद आदेशसँ लगैत अछि (धारा 471)। धारा 470 क ठोस कारण बला राहत एहि पर लागू नहि।',
    'Section (Income-tax Act, 2025)':
        'धारा (आयकर अधिनियम, 2025)',
    'Old section (1961 Act)':
        'पुरान धारा (1961 अधिनियम)',
    'Rule':
        'नियम',
    'Most it can be':
        'बेसी सँ बेसी',
    'Total income':
        'कुल आय',
    'Amount':
        'रकम',
    'Worked out on another calculator':
        'हिसाब दोसर कैलकुलेटर पर',
    'Work out the full sum:':
        'पूरा हिसाब करू:',
    'Late filing fee and interest calculator':
        'देरीसँ रिटर्नक फीस आ ब्याज कैलकुलेटर',
    'Revised return checker':
        'संशोधित रिटर्न जाँच',
    'TDS late interest and fee calculator':
        'TDS देरी ब्याज आ फीस कैलकुलेटर',
    'Tax audit checker':
        'टैक्स ऑडिट जाँच',
    'Books of account checker':
        'हिसाबक बही जाँच',
    'Cash rules checker':
        'नगद नियम जाँच',
    'Penalty and waiver calculator':
        'जुर्माना आ माफी कैलकुलेटर',
    'Item':
        'मद',
    'Value':
        'मान',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'कुल आय $2 धरि हो तँ $1, नहि तँ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेंटक देरीक हर दिन $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'एक माससँ बेसी देरी हो वा भरले नहि हो, तँ $1 सँ $2 धरि जुर्माना सेहो लागि सकैत अछि (धारा 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'एक मास धरि देरी पर $1, ओकर बाद $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'नोटिसक समय खतम भेलाक बाद रोज $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'तय $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'हर चूक पर $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'कम देखाओल आय पर करक $1, गलत जानकारी हो तँ $2'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
