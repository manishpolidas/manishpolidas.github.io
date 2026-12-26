"""doi page doi/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='पालना जुरमाना खोजक',
    title='छुट्टी दी फाइलिंग पर आयकर फीस ते जुरमाने: रकम ते बद्ध शा बद्ध हद' + " | " + C.SITE_NAME,
    desc='रिटर्न, TDS स्टेटमेंट, टैक्स ऑडिट, SFT जां नोटिस छुट्टी गेआ? आयकर अधिनियम, 2025 तैह्त फीस जां जुरमाना, उसदी बद्ध शा बद्ध हद ते धारा।',
    blurb='रिटर्न, TDS स्टेटमेंट, टैक्स ऑडिट जां नोटिस छुट्टी गेआ? फीस जां जुरमाना, ते ओह् बद्ध शा बद्ध किन्ना होई सकदा ऐ।',
    h1='पालना जुरमाना खोजक',
    lede='चुनो जे केह् छुट्टेआ ते किन्नी देरी होई। तुसेंगी दिक्खग जे एह् फीस ऐ जां जुरमाना, रकम, बद्ध शा बद्ध हद ते धारा। जित्थें कोई होर कैलकुलेटर पूरा हिसाब करदा ऐ, उत्थें उसदा लिंक थ्होग।',
    small='टैक्स ऑडिट ते धारा 172 रिपोर्ट दी फीस च 30 दिनें तगर दी देरी गी “इक म्हीने तगर” मन्नेआ गेदा ऐ। एह् कनून दियां रकमां दस्सदा ऐ; किश जुरमानें च अफसर घट्ट लाई सकदा ऐ, जां ठोस बजह होऐ तां किश नेईं। ' + SHORT,
    secs=[
        ('फीस ते जुरमाने इक नजरी च', [
            'देरी कन्नै रिटर्न: कुल आमदनी ₹5,00,000 तगर होऐ तां फीस ₹1,000, नेईं तां ₹5,000 (धारा 428(a), पराना 234F); नौं म्हीनें बाद सोधी दी रिटर्न पर बी एह्ई फीस (धारा 428(b))। देरी कन्नै TDS जां TCS स्टेटमेंट: रोज ₹200, स्टेटमेंट दे TDS तगर (धारा 427(1), पराना 234E); इक म्हीने शा मती देरी पर ₹10,000 शा ₹1,00,000 तगर जुरमाना बी (धारा 461)।',
            'टैक्स ऑडिट रिपोर्ट: इक म्हीने तगर देरी पर ₹75,000, उसदे बाद ₹1,50,000 (धारा 428(c), पराना 271B)। धारा 172 रिपोर्ट: ₹50,000 ते ₹1,00,000 (धारा 428(d))। SFT: रोज ₹200, बद्ध शा बद्ध ₹1,00,000 (धारा 427(3)); नोटिस दे बाद बी नेईं भरेआ तां रोज ₹1,000, बद्ध शा बद्ध ₹1,00,000 (धारा 454)।',
            'आधार-PAN देरी कन्नै जोड़ना: ₹1,000 (धारा 430, नियम 158(10))। हिसाब दियां कताबां नेईं रक्खना: ₹25,000 (धारा 441)। धारा 268(1) दे नोटिस दा जवाब नेईं देना: हर चूक पर ₹10,000 (धारा 465(1)(d))। TDS नेईं कट्टना: उस टैक्स दे बराबर (धारा 448)। हद शा मता नकद लैन-देन: उस रकम दे बराबर (धारा 450, 451, 453)। घट्ट आमदनी दस्सना: उस पर बने टैक्स दा 50%, गलत जानकारी पर 200% (धारा 439)।',
        ]),
        ('फीस जां जुरमाना?', [
            'फीस (धारा 427 शा 430) देरी होंदे गै कनून कन्नै बनदी ऐ ते भरने शा पैह्लें देनी पौंदी ऐ। धारा 470 दी ठोस बजह आह्ली राहत जुरमानें आस्तै ऐ, फीस आस्तै नेईं, एह् अस अधिनियम पढ़ियै समझने आं। जुरमाना सुनवाई दे बाद हुकम कन्नै लगदा ऐ (धारा 471)। वित्त अधिनियम, 2026 नै टैक्स ऑडिट, धारा 172 रिपोर्ट ते देरी कन्नै SFT दे पराने जुरमानें गी टैक्स साल 2026-27 शा तैह् फीस बनाई दित्ता।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'केह् होआ',
    'What did you miss?':
        'केह् छुट्टी गेआ?',
    'Income tax return filed after the due date':
        'मुकर्रर तरीक दे बाद आयकर रिटर्न भरी',
    'Revised return filed more than nine months after the tax year':
        'टैक्स साल दे नौं म्हीनें शा मते बाद सोधी दी रिटर्न',
    'TDS or TCS statement filed late':
        'TDS जां TCS स्टेटमेंट देरी कन्नै भरी',
    'TDS not deducted or not paid':
        'TDS नेईं कट्टेआ जां जमा नेईं कीता',
    'Tax audit report late or not filed':
        'टैक्स ऑडिट रिपोर्ट देरी कन्नै जां नेईं भरी',
    'Section 172 accountant’s report late (transfer pricing)':
        'धारा 172 दी अकाउंटेंट रिपोर्ट देरी कन्नै (ट्रांसफर प्राइसिंग)',
    'Statement of financial transactions (SFT) filed late':
        'माली लैन-देन दी स्टेटमेंट (SFT) देरी कन्नै भरी',
    'SFT still not filed after a notice':
        'नोटिस दे बाद बी SFT नेईं भरी',
    'Aadhaar not linked to PAN in time':
        'आधार बेल्ले सिर PAN कन्नै नेईं जोड़ेआ',
    'Books of account not kept':
        'हिसाब दियां कताबां नेईं रक्खियां',
    'Notice under section 268(1) not answered':
        'धारा 268(1) दे नोटिस दा जवाब नेईं दित्ता',
    'Cash loan, receipt or repayment over the limit':
        'हद शा मता नकद करजा, प्राप्ति जां वापसी',
    'Income under-reported in the return':
        'रिटर्न च घट्ट आमदनी दस्सी',
    'Days late':
        'देरी दे दिन',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'टैक्स ऑडिट रिपोर्ट, धारा 172 रिपोर्ट ते SFT आस्तै: मुकर्रर तरीक शा (जां नोटिस दा समां मुक्कने शा) भरने आह्ले दिन तगर दे दिन',
    'Amount involved':
        'सरबंधत रकम',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'देरी कन्नै सोधी दी रिटर्न आस्तै कुल आमदनी; TDS आस्तै नेईं कट्टेआ जां नेईं जमा कीता टैक्स; नकद करजे, प्राप्ति जां वापसी आस्तै नकद रकम',
    'Fee or penalty':
        'फीस जां जुरमाना',
    'Pick what you missed.':
        'चुनो जे केह् छुट्टेआ।',
    'Days and amounts can’t be below zero.':
        'दिन ते रकमां सिफर शा घट्ट नेईं होई सकदियां।',
    'Enter the number of days late.':
        'देरी दे दिन पाओ।',
    'Enter your total income for the year.':
        'साल दी कुल आमदनी पाओ।',
    'Enter the tax not deducted or not paid.':
        'नेईं कट्टेआ जां नेईं जमा कीता टैक्स पाओ।',
    'Enter the cash amount.':
        'नकद रकम पाओ।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'लगभग इक म्हीना: एह् सफा 30 दिनें तगर गी इक म्हीना मनदा ऐ। 28 शा 31 दिनें दी देरी म्हीने मताबक कुसै बी पास्सै पेई सकदी ऐ।',
    'Fixed amount':
        'तैह् रकम',
    'The TDS or TCS in the statement':
        'स्टेटमेंट दा TDS जां TCS',
    'The tax not deducted or not paid':
        'नेईं कट्टेआ जां नेईं जमा कीता टैक्स',
    'Fixed amount for each default':
        'हर चूक पर तैह् रकम',
    'The amount in cash':
        'नकद रकम',
    'Set by the tax on the under-reported income':
        'घट्ट दस्सी दी आमदनी पर टैक्स शा तैह्',
    'Equal to the tax not deducted or not paid':
        'नेईं कट्टे जां नेईं जमा कीते टैक्स दे बराबर',
    'Equal to the amount taken, received or repaid in cash':
        'नकद च लैती, थ्होई जां मोड़ी दी रकम दे बराबर',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'जेकर तुसेंगी रिटर्न भरना जरूरी गै नेईं हा, तां कोई फीस नेईं। बकाया टैक्स पर 1% म्हीनावार ब्याज बक्खरा (धारा 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'एह् टैक्स साल मुक्कने दे नौं म्हीनें शा मते बाद भरी दी सोधी दी रिटर्न पर लगदी ऐ। धारा 263(5) सोधी दी रिटर्न बारां म्हीनें तगर भरन दिंदी ऐ।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'नेईं कट्टे जां देरी कन्नै जमा TDS पर ब्याज बी लगदा ऐ (धारा 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'वित्त अधिनियम, 2026 नै इस जुरमाने गी टैक्स साल 2026-27 शा तैह् फीस बनाई दित्ता।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'धारा 508(7) दे नोटिस दे बाद बी नेईं भरी तां धारा 454 दा जुरमाना बी लग्गी सकदा ऐ: उसी दिक्खने आस्तै ओह् विकल्प चुनो।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'आयकर नियम, 2026 दा नियम 158(10) एह् फीस तैह् करदा ऐ। फीस भरियै आधार जोड़ने तगर तुंदा PAN निष्क्रिय रौंह्दा ऐ (नियम 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'देरी होई गेदी होऐ तां बी नोटिस दा जवाब देओ, ते जवाब दा सबूत रक्खो।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'नकद हद लागू होंदी ऐ जां नेईं, एह् रकम, माह्नू ते पैसे दी किस्म पर निर्भर ऐ: अग्गें बधने शा पैह्लें जांची लैओ।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        "जेकर तुस टैक्स, ब्याज ते बाद्धू आयकर भरी देओ ते अपील नेईं करो, तां माफी दा रस्ता खु'ल्ला ऐ (धारा 440)।",
    'Fee':
        'फीस',
    'Penalty':
        'जुरमाना',
    'Penalty that can be imposed':
        'लग्गी सकने आह्ला जुरमाना',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'थल्लै लिंक कीता कैलकुलेटर पूरा हिसाब करदा ऐ, जित्थें लागू होऐ उत्थें ब्याज समेत।',
    'A fee is due by law once you are late, and is paid before you file.':
        'देरी होंदे गै फीस कनून कन्नै बनदी ऐ, ते भरने शा पैह्लें देनी पौंदी ऐ।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'जुरमाना सुनवाई दे बाद हुकम कन्नै लगदा ऐ (धारा 471)। ठोस बजह दस्सने पर नेईं लगदा (धारा 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'जुरमाना सुनवाई दे बाद हुकम कन्नै लगदा ऐ (धारा 471)। धारा 470 दी ठोस बजह आह्ली राहत इस पर लागू नेईं।',
    'Section (Income-tax Act, 2025)':
        'धारा (आयकर अधिनियम, 2025)',
    'Old section (1961 Act)':
        'पुरानी धारा (1961 अधिनियम)',
    'Rule':
        'नियम',
    'Most it can be':
        'बद्ध शा बद्ध',
    'Total income':
        'कुल आमदनी',
    'Amount':
        'रकम',
    'Worked out on another calculator':
        'हिसाब होर कैलकुलेटर पर',
    'Work out the full sum:':
        'पूरा हिसाब करो:',
    'Late filing fee and interest calculator':
        'देरी कन्नै रिटर्न दी फीस ते ब्याज कैलकुलेटर',
    'Revised return checker':
        'सोधी दी रिटर्न जांच',
    'TDS late interest and fee calculator':
        'TDS देरी ब्याज ते फीस कैलकुलेटर',
    'Tax audit checker':
        'टैक्स ऑडिट जांच',
    'Books of account checker':
        'हिसाब दियें कताबें दी जांच',
    'Cash rules checker':
        'नकद नियम जांच',
    'Penalty and waiver calculator':
        'जुरमाना ते माफी कैलकुलेटर',
    'Item':
        'मद',
    'Value':
        'मुल्ल',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'कुल आमदनी $2 तगर होऐ तां $1, नेईं तां $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'स्टेटमेंट दी देरी दे हर दिन $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'इक म्हीने शा मती देरी होऐ जां भरी गै नेईं होऐ, तां $1 शा $2 तगर जुरमाना बी लग्गी सकदा ऐ (धारा 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'इक म्हीने तगर देरी पर $1, उसदे बाद $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'नोटिस दा समां मुक्कने दे बाद रोज $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'तैह् $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'हर चूक पर $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'घट्ट दस्सी दी आमदनी पर बने टैक्स दा $1, गलत जानकारी होऐ तां $2'),
    ('^(\\d+) days?$',
     '$1 दिन'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
