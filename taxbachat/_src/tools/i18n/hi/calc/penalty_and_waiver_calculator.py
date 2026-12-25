"""Hindi page hi/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'जुर्माना और उसकी माफ़ी',
    title=f'कम या ग़लत आय दिखाने पर जुर्माना और उसकी माफ़ी, दोनों अधिनियमों में' + ' | ' + C.SITE_NAME,
    desc=f'कर निर्धारण आदेश में आय बढ़ी? कम या ग़लत आय दिखाने पर कितना जुर्माना बनता है, माफ़ी का रास्ता खुला है या नहीं, उसका ख़र्च और आवेदन की आख़िरी तारीख़ देखें।',
    blurb=f'कम या ग़लत आय दिखाने पर जुर्माना, और अपील के बजाय कर भरकर उसकी माफ़ी, दोनों अधिनियमों में।',
    h1=f'जुर्माना और उसकी माफ़ी',
    lede=f'कर निर्धारण आदेश ने आय बढ़ाई है और जुर्माने का नोटिस आ सकता है। अपना रिटर्न और आदेश के आँकड़े डालें: कम या ग़लत आय दिखाने का जुर्माना, माफ़ी का रास्ता खुला है या नहीं, उसमें कितना लगेगा और आवेदन की आख़िरी तारीख़।',
    small=f'एक निवासी व्यक्ति के लिए जो वरिष्ठ नागरिक नहीं है, स्लैब दरों वाली आय पर (धारा 195 की आय अपनी दर पर)। जुर्माना पूरे अंतर पर निकाला गया है; कितनी आय कम दिखाई गई, यह आदेश तय करता है। ब्याज नहीं जोड़ा गया।' + ' ' + SHORT,
    secs=[
        (f'यह कैसे निकाला जाता है', [
            f'कर निर्धारण में रिटर्न से ज़्यादा आय मिले तो अंतर कम दिखाई गई आय है। जुर्माना उस पर बने कर का {p50} है, और ग़लत जानकारी (misreporting) हो तो {p200}: तथ्य छिपाना, निवेश या प्राप्ति दर्ज न करना, झूठी प्रविष्टि, बिना सबूत का ख़र्च, और कर वर्ष 2026-27 से धारा 195 की आय जो रिटर्न में नहीं थी (आयकर अधिनियम, 2025 की धारा 439; पहले 1961 के अधिनियम की धारा 270A)।',
            f'जुर्माने के बजाय आप कर निर्धारण अधिकारी को आवेदन दे सकते हैं, अगर आदेश का कर और ब्याज माँग नोटिस की तारीख़ तक भर दें और अपील न करें। ग़लत जानकारी के मामले में जुर्माने के बदले कम दिखाई गई आय पर बने कर का {p100} अतिरिक्त आयकर भी भरना होता है (धारा 195 की आय पर {p120})। वित्त अधिनियम, 2026 ने यह रास्ता ग़लत जानकारी के मामलों के लिए भी खोला: 2025 के अधिनियम की धारा 440, और 1961 के अधिनियम की धारा 270AA।',
            f'आवेदन उस महीने के ख़त्म होने से एक महीने के भीतर देना होता है जिसमें आदेश मिला। अधिकारी आवेदन मिलने वाले महीने के ख़त्म होने से तीन महीने में फ़ैसला करता है।',
        ]),
        (f'फ़ैसला करने से पहले', [
            f'माफ़ी का रास्ता लेने का मतलब है अपील छोड़ना। अगर आय तथ्यों या क़ानून के हिसाब से ग़लत जोड़ी गई है तो अपील बचाए गए जुर्माने से ज़्यादा काम की हो सकती है। किसी चार्टर्ड अकाउंटेंट या कर वकील के साथ आदेश पढ़ें।',
            f'अध्याय XXII के तहत अभियोजन (prosecution) की कार्यवाही शुरू हो चुकी हो तो माफ़ी नहीं मिलती (धारा 440(4); 1961 के अधिनियम में धारा 270AA(3A))।',
            f'आवेदन ख़ारिज हो जाए तो उसमें लगा समय अपील की समय-सीमा में नहीं गिना जाता (धारा 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Tax year of the order':
        'आदेश का कर वर्ष',
    'What the order says':
        'आदेश में क्या लिखा है',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ग़लत जानकारी (misreporting) धारा 439(11) के मामलों में से एक है, जैसे तथ्य छिपाना या खातों में झूठी प्रविष्टि।',
    'Under-reporting':
        'कम आय दिखाना',
    'Misreporting':
        'ग़लत जानकारी देना',
    'Unexplained income (section 195)':
        'बिना स्रोत की आय (धारा 195)',
    'Date you received the order':
        'आदेश मिलने की तारीख़',
    'The assessment or reassessment order with its demand notice':
        'कर निर्धारण या पुनर्निर्धारण आदेश, माँग नोटिस के साथ',
    'Tax and interest in the order':
        'आदेश का कर और ब्याज',
    'Paid in time, or still in time':
        'समय पर भरा, या अभी समय है',
    'Not paid in time':
        'समय पर नहीं भरा',
    'Appeal against the order':
        'आदेश के ख़िलाफ़ अपील',
    'No appeal':
        'अपील नहीं की',
    'Appeal filed':
        'अपील कर दी है',
    'Income':
        'आय',
    'Did you file a return?':
        'क्या आपने रिटर्न भरा था?',
    'Answer No also if you filed only after a reassessment notice.':
        'अगर रिटर्न सिर्फ़ पुनर्निर्धारण के नोटिस के बाद भरा, तो भी नहीं चुनें।',
    'Income in your return':
        'आपके रिटर्न में आय',
    'Total income as processed, in the intimation':
        'सूचना (intimation) में प्रोसेस की गई कुल आय',
    'Income in the order':
        'आदेश में आय',
    'Total income assessed or reassessed':
        'निर्धारित या पुनर्निर्धारित कुल आय',
    'Tax regime':
        'कर व्यवस्था',
    'Penalty and waiver':
        'जुर्माना और माफ़ी',
    'Enter the income in the order to see the penalty.':
        'जुर्माना देखने के लिए आदेश में आय डालें।',
    'No under-reported income on these figures':
        'इन आँकड़ों पर कोई कम दिखाई गई आय नहीं',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेश में आय आपके रिटर्न की आय से ज़्यादा नहीं है (रिटर्न न हो तो मूल छूट सीमा से)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'यह जानकारी है, सलाह नहीं। कर भरकर आवेदन करें या अपील करें, यह आदेश के गुण-दोष पर निर्भर है: कोई चार्टर्ड अकाउंटेंट या कर वकील इसे आपके साथ पढ़ सकता है।',
    'An appeal has been filed; the waiver needs no appeal.':
        'अपील की जा चुकी है; माफ़ी के लिए अपील न होना ज़रूरी है।',
    'The tax and interest were not paid in time.':
        'कर और ब्याज समय पर नहीं भरे गए।',
    'Enter the date you received the order to see the last day to apply.':
        'आवेदन की आख़िरी तारीख़ देखने के लिए आदेश मिलने की तारीख़ डालें।',
    'Under-reported income':
        'कम दिखाई गई आय',
    'Tax on under-reported income':
        'कम दिखाई गई आय पर कर',
    'Additional income-tax in lieu':
        'जुर्माने के बदले अतिरिक्त आयकर',
    'Saved by the waiver route':
        'माफ़ी के रास्ते से बचत',
    'Last day to apply':
        'आवेदन की आख़िरी तारीख़',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ये आँकड़े अनुमान हैं; असली रक़म जुर्माना आदेश और माँग नोटिस तय करते हैं।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'धारा 440, वित्त अधिनियम, 2026 से बदली हुई: कर और ब्याज माँग नोटिस की तारीख़ तक भरें, जुर्माने के बदले लगने वाला अतिरिक्त आयकर भी उसी अवधि में भरें, अपील न करें, और आदेश मिलने वाले महीने के ख़त्म होने से एक महीने के भीतर आवेदन दें।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'यह धारा 270(10) के कर निर्धारण या धारा 279 के पुनर्निर्धारण पर लागू है। धारा 271 का सर्वोत्तम विवेक (best judgment) निर्धारण इसमें नहीं गिनाया गया है।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'यह धारा 143(3) के कर निर्धारण या धारा 147 के पुनर्निर्धारण पर लागू है। धारा 144 का सर्वोत्तम विवेक (best judgment) निर्धारण इसमें नहीं गिनाया गया है।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'खंड (g) सिर्फ़ 2025 के अधिनियम में है, इसलिए 1961 के अधिनियम वाले वर्ष के लिए इसे ग़लत जानकारी का मामला मानकर निकाला गया है।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'अध्याय XXII के तहत अभियोजन की कार्यवाही शुरू हो चुकी हो तो माफ़ी नहीं मिलती (धारा 440(4); 1961 के अधिनियम में धारा 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'कम दिखाई गई आय पर कर धारा 439(12) से: रिटर्न की आय और कम दिखाई गई आय को मिलाकर बना कर, घटा रिटर्न की आय पर कर; रिटर्न न हो तो रिटर्न की आय की जगह मूल छूट सीमा। साल की स्लैब दरों और उपकर (cess) के साथ, ऐसे निवासी व्यक्ति के लिए जो वरिष्ठ नागरिक नहीं है।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'जिन रक़मों को अधिकारी नेकनीयती से समझाई गई मानता है, कुछ अनुमान और ट्रांसफ़र प्राइसिंग के कुछ जोड़ इसमें नहीं गिने जाते (धारा 439(8))। यह पन्ना पूरा अंतर लेता है; असली रक़म आदेश तय करता है।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर अधिनियम, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'कर वर्ष $1 से आयकर अधिनियम, 2025 लागू है; उससे पहले के वर्ष आयकर अधिनियम, 1961 के तहत ही रहते हैं।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'जुर्माना: $1$2$3। माफ़ी का रास्ता: इसके बजाय $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'जुर्माना: $1$2$3। माफ़ी का रास्ता: कोई अतिरिक्त कर नहीं'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'जुर्माना: $1$2$3। माफ़ी का रास्ता बंद'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     'कर निर्धारण अधिकारी को $1 तक आवेदन दें (आयकर अधिनियम, $3 की धारा $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'आवेदन की आख़िरी तारीख़ $1 थी।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'जुर्माना, उस कर का $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'जुर्माने के बदले अतिरिक्त आयकर, उस कर का $1'),
    (r"^Last day to apply: " + D + r"$",
     'आवेदन की आख़िरी तारीख़: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर अधिनियम, 2025 की धारा 439: जुर्माना कम दिखाई गई आय पर देय कर का $1 है (उपधारा (9)), और ग़लत जानकारी हो तो $2 (उपधारा (10) और (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'धारा 195(1)(b) की आय धारा 439(11)(g) के तहत ग़लत जानकारी है, जिसे वित्त अधिनियम, 2026 ने जोड़ा: अतिरिक्त आयकर $1 है। यहाँ इसका कर धारा 195 की दर पर, उसके सरचार्ज और उपकर के साथ है।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर अधिनियम, 1961 की धारा 270A में भी यही $1 और $2 की दरें हैं। यह पन्ना वह पाठ जाँच नहीं सका; दर अपने जुर्माना नोटिस से मिला लें।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'धारा 270AA, वित्त अधिनियम, 2026 से $1 से बदली हुई: वही शर्तें, और धारा 270A(9) की ग़लत जानकारी पर $2 अतिरिक्त आयकर।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नई धारा 270AA $1 से लागू है। उससे पहले मिले आदेश पर कौन सा पाठ लागू होगा, यह किसी कर विशेषज्ञ से पूछें।'),
]
