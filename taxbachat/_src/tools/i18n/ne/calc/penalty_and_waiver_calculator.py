"""Nepali page ne/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'जरिवाना र त्यसको मिनाहा',
    title=f'कम वा गलत आय देखाएकोमा जरिवाना र त्यसको मिनाहा, दुवै ऐनमा' + ' | ' + C.SITE_NAME,
    desc=f'कर निर्धारण आदेशमा आय बढ्यो? कम वा गलत आय देखाएकोमा जरिवाना कति, मिनाहाको बाटो खुला छ कि छैन, त्यसको खर्च र निवेदनको अन्तिम मिति हेर्नुहोस्।',
    blurb=f'कम वा गलत आय देखाएकोमा जरिवाना, र पुनरावेदनको सट्टा कर तिरेर त्यसको मिनाहा, दुवै ऐनमा।',
    h1=f'जरिवाना र त्यसको मिनाहा',
    lede=f'कर निर्धारण आदेशले तपाईंको आय बढाएको छ र जरिवानाको सूचना आउन सक्छ। आफ्नो रिटर्न र आदेशका अङ्क हाल्नुहोस्: कम वा गलत आयको जरिवाना, मिनाहाको बाटो खुला छ कि छैन, त्यसमा कति लाग्छ र निवेदनको अन्तिम मिति।',
    small=f'ज्येष्ठ नागरिक नभएका बासिन्दा व्यक्तिका लागि, स्ल्याब दरको आयमा (धारा 195 को आय आफ्नै दरमा)। जरिवाना पूरा फरकमा निकालिएको छ; कति आय कम देखाइयो, त्यो आदेशले तय गर्छ। ब्याज जोडिएको छैन।' + ' ' + SHORT,
    secs=[
        (f'यो कसरी निकालिन्छ', [
            f'कर निर्धारणमा रिटर्नभन्दा बढी आय भेटिए त्यही फरक कम देखाइएको आय हो। जरिवाना त्यसमा लाग्ने करको {p50} हुन्छ, र गलत जानकारी (misreporting) भए {p200}: तथ्य लुकाउनु, लगानी वा प्राप्ति दर्ता नगर्नु, झूटा प्रविष्टि, प्रमाणबिनाको खर्च, र कर वर्ष 2026-27 देखि रिटर्नमा नभएको धारा 195 को आय (आयकर ऐन, 2025 को धारा 439; पहिले 1961 को ऐनको धारा 270A)।',
            f'जरिवानाको सट्टा तपाईं कर निर्धारण अधिकारीलाई निवेदन दिन सक्नुहुन्छ, यदि आदेशको कर र ब्याज माग सूचनाको मितिसम्म तिर्नुभयो र पुनरावेदन गर्नुभएन भने। गलत जानकारीको मामलामा जरिवानाको सट्टा कम देखाइएको आयको करको {p100} थप आयकर पनि तिर्नुपर्छ (धारा 195 को आयमा {p120})। आर्थिक ऐन, 2026 ले यो बाटो गलत जानकारीका मामलाका लागि पनि खोल्यो: 2025 को ऐनको धारा 440, र 1961 को ऐनको धारा 270AA।',
            f'जुन महिनामा आदेश पाइयो त्यो महिना सकिएपछि एक महिनाभित्र निवेदन दिनुपर्छ। निवेदन पाएको महिना सकिएपछि तीन महिनाभित्र अधिकारीले निर्णय गर्छन्।',
        ]),
        (f'निर्णय गर्नुअघि', [
            f'मिनाहाको बाटो लिनु भनेको पुनरावेदन छोड्नु हो। आय तथ्य वा कानुनका हिसाबले गलत जोडिएको हो भने बचेको जरिवानाभन्दा पुनरावेदन बढी कामको हुन सक्छ। कुनै चार्टर्ड एकाउन्टेन्ट वा कर वकिलसँग आदेश पढ्नुहोस्।',
            f'अध्याय XXII अन्तर्गत अभियोजन (prosecution) को कारबाही सुरु भइसकेको छ भने मिनाहा पाइँदैन (धारा 440(4); 1961 को ऐनमा धारा 270AA(3A))।',
            f'निवेदन अस्वीकृत भए त्यसमा लागेको समय पुनरावेदनको समयसीमामा गनिँदैन (धारा 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Tax year of the order':
        'आदेशको कर वर्ष',
    'What the order says':
        'आदेशमा के लेखिएको छ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'गलत जानकारी (misreporting) धारा 439(11) का मामलामध्ये एक हो, जस्तै तथ्य लुकाउनु वा खातामा झूटा प्रविष्टि।',
    'Under-reporting':
        'कम आय देखाउनु',
    'Misreporting':
        'गलत जानकारी दिनु',
    'Unexplained income (section 195)':
        'स्रोत नभएको आय (धारा 195)',
    'Date you received the order':
        'आदेश पाएको मिति',
    'The assessment or reassessment order with its demand notice':
        'कर निर्धारण वा पुनर्निर्धारण आदेश, माग सूचनासहित',
    'Tax and interest in the order':
        'आदेशको कर र ब्याज',
    'Paid in time, or still in time':
        'समयमै तिरियो, वा अझै समय छ',
    'Not paid in time':
        'समयमै तिरिएन',
    'Appeal against the order':
        'आदेशविरुद्ध पुनरावेदन',
    'No appeal':
        'पुनरावेदन गरिएको छैन',
    'Appeal filed':
        'पुनरावेदन गरिएको छ',
    'Income':
        'आय',
    'Did you file a return?':
        'के तपाईंले रिटर्न भर्नुभएको थियो?',
    'Answer No also if you filed only after a reassessment notice.':
        'रिटर्न पुनर्निर्धारणको सूचनापछि मात्र भर्नुभएको हो भने पनि होइन छान्नुहोस्।',
    'Income in your return':
        'तपाईंको रिटर्नमा आय',
    'Total income as processed, in the intimation':
        'सूचना (intimation) मा प्रशोधन गरिएको कुल आय',
    'Income in the order':
        'आदेशमा आय',
    'Total income assessed or reassessed':
        'निर्धारित वा पुनर्निर्धारित कुल आय',
    'Tax regime':
        'कर प्रणाली',
    'Penalty and waiver':
        'जरिवाना र मिनाहा',
    'Enter the income in the order to see the penalty.':
        'जरिवाना हेर्न आदेशमा आय हाल्नुहोस्।',
    'No under-reported income on these figures':
        'यी अङ्कमा कम देखाइएको आय छैन',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेशमा आय तपाईंको रिटर्नको आयभन्दा बढी छैन (रिटर्न नभए आधारभूत छुट सीमाभन्दा)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'यो जानकारी हो, सल्लाह होइन। कर तिरेर निवेदन दिने कि पुनरावेदन गर्ने, यो आदेशको गुण-दोषमा भर पर्छ: कुनै चार्टर्ड एकाउन्टेन्ट वा कर वकिलले तपाईंसँग यो पढ्न सक्छन्।',
    'An appeal has been filed; the waiver needs no appeal.':
        'पुनरावेदन भइसकेको छ; मिनाहाका लागि पुनरावेदन नहुनु आवश्यक छ।',
    'The tax and interest were not paid in time.':
        'कर र ब्याज समयमै तिरिएन।',
    'Enter the date you received the order to see the last day to apply.':
        'निवेदनको अन्तिम मिति हेर्न आदेश पाएको मिति हाल्नुहोस्।',
    'Under-reported income':
        'कम देखाइएको आय',
    'Tax on under-reported income':
        'कम देखाइएको आयमा कर',
    'Additional income-tax in lieu':
        'जरिवानाको सट्टा थप आयकर',
    'Saved by the waiver route':
        'मिनाहाको बाटोबाट बचत',
    'Last day to apply':
        'निवेदनको अन्तिम मिति',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'यी अङ्क अनुमान हुन्; वास्तविक रकम जरिवाना आदेश र माग सूचनाले तय गर्छन्।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'धारा 440, आर्थिक ऐन, 2026 ले बदलेको: कर र ब्याज माग सूचनाको मितिसम्म तिर्नुहोस्, जरिवानाको सट्टा लाग्ने थप आयकर पनि सोही अवधिमा तिर्नुहोस्, पुनरावेदन नगर्नुहोस्, र आदेश पाएको महिना सकिएपछि एक महिनाभित्र निवेदन दिनुहोस्।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'यो धारा 270(10) को कर निर्धारण वा धारा 279 को पुनर्निर्धारणमा लागू हुन्छ। धारा 271 को सर्वोत्तम विवेक (best judgment) निर्धारण यसमा उल्लेख छैन।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'यो धारा 143(3) को कर निर्धारण वा धारा 147 को पुनर्निर्धारणमा लागू हुन्छ। धारा 144 को सर्वोत्तम विवेक (best judgment) निर्धारण यसमा उल्लेख छैन।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'खण्ड (g) 2025 को ऐनमा मात्र छ, त्यसैले 1961 को ऐनको वर्षका लागि यसलाई गलत जानकारीको मामला मानेर निकालिएको छ।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'अध्याय XXII अन्तर्गत अभियोजनको कारबाही सुरु भइसकेको छ भने मिनाहा पाइँदैन (धारा 440(4); 1961 को ऐनमा धारा 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'कम देखाइएको आयमा कर धारा 439(12) अनुसार: रिटर्नको आय र कम देखाइएको आय मिलाएर कर, घटाउ रिटर्नको आयमा कर; रिटर्न नभए रिटर्नको आयको ठाउँमा आधारभूत छुट सीमा। वर्षका स्ल्याब दर र उपकर (cess) सहित, ज्येष्ठ नागरिक नभएका बासिन्दा व्यक्तिका लागि।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'अधिकारीले असल नियतले बुझाइएको मान्ने रकम, केही अनुमान र ट्रान्सफर प्राइसिङका केही थप यसमा गनिँदैनन् (धारा 439(8))। यो पृष्ठले पूरा फरक लिन्छ; वास्तविक रकम आदेशले तय गर्छ।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर ऐन, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'कर वर्ष $1 देखि आयकर ऐन, 2025 लागू हुन्छ; त्योभन्दा अघिका वर्ष आयकर ऐन, 1961 अन्तर्गत नै रहन्छन्।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'जरिवाना: $1$2$3। मिनाहाको बाटो: यसको सट्टा $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'जरिवाना: $1$2$3। मिनाहाको बाटो: कुनै थप कर छैन'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'जरिवाना: $1$2$3। मिनाहाको बाटो बन्द'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 सम्म कर निर्धारण अधिकारीलाई निवेदन दिनुहोस् (आयकर ऐन, $3 को धारा $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'निवेदनको अन्तिम मिति $1 थियो।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'जरिवाना, त्यो करको $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'जरिवानाको सट्टा थप आयकर, त्यो करको $1'),
    (r"^Last day to apply: " + D + r"$",
     'निवेदनको अन्तिम मिति: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर ऐन, 2025 को धारा 439: जरिवाना कम देखाइएको आयमा तिर्नुपर्ने करको $1 हो (उपधारा (9)), र गलत जानकारी भए $2 (उपधारा (10) र (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'धारा 195(1)(b) को आय धारा 439(11)(g) अन्तर्गत गलत जानकारी हो, जसलाई आर्थिक ऐन, 2026 ले थप्यो: थप आयकर $1 हो। यहाँ यसको कर धारा 195 को दरमा, त्यसको सरचार्ज र उपकरसहित छ।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर ऐन, 1961 को धारा 270A मा पनि यिनै $1 र $2 का दर छन्। यो पृष्ठले त्यो पाठ जाँच्न सकेन; दर आफ्नो जरिवाना सूचनासँग मिलाउनुहोस्।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'धारा 270AA, आर्थिक ऐन, 2026 ले $1 देखि बदलेको: उही सर्त, र धारा 270A(9) को गलत जानकारीमा $2 थप आयकर।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नयाँ धारा 270AA $1 देखि लागू छ। त्योभन्दा अघि पाएको आदेशमा कुन पाठ लागू हुन्छ, यो कुनै कर विज्ञलाई सोध्नुहोस्।'),
]
