"""Dogri page doi/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'जुरमाना ते उसदी माफी',
    title=f'घट्ट जां गलत आमदनी दस्सने पर जुरमाना ते उसदी माफी, दौनें अधिनियमें च' + ' | ' + C.SITE_NAME,
    desc=f"कर निर्धारण आदेश च आमदनी बधी? घट्ट जां गलत आमदनी दस्सने पर जुरमाना किन्ना, माफी दा रस्ता खु'ल्ला ऐ जां नेईं, उसदा खर्च ते अर्जी दी आखरी तरीक दिक्खो।",
    blurb=f'घट्ट जां गलत आमदनी दस्सने पर जुरमाना, ते अपील दी थाह्\u200cर टैक्स भरियै उसदी माफी, दौनें अधिनियमें च।',
    h1=f'जुरमाना ते उसदी माफी',
    lede=f"कर निर्धारण आदेश ने तुंदी आमदनी बधाई ऐ ते जुरमाने दा नोटिस आई सकदा ऐ। अपनी रिटर्न ते आदेश दे अंकड़े पाओ: घट्ट जां गलत आमदनी दा जुरमाना, माफी दा रस्ता खु'ल्ला ऐ जां नेईं, उस च किन्ना लग्गग ते अर्जी दी आखरी तरीक।",
    small=f'ऐसे निवासी व्यक्ति आस्तै जेह्\u200cड़ा वरिष्ठ नागरिक नेईं, स्लैब दरें आह्\u200cली आमदनी पर (धारा 195 दी आमदनी अपनी दर पर)। जुरमाना पूरे फर्क पर कड्ढेआ गेआ ऐ; किन्नी आमदनी घट्ट दस्सी गेई, एह् आदेश तैह् करदा ऐ। ब्याज नेईं जोड़ेआ गेआ।' + ' ' + SHORT,
    secs=[
        (f"एह् कि'यां कड्ढेआ जंदा ऐ", [
            f"कर निर्धारण च रिटर्न शा मती आमदनी लब्भै तां फर्क गै घट्ट दस्सी गेदी आमदनी ऐ। जुरमाना उस पर बने टैक्स दा {p50} ऐ, ते गलत जानकारी (misreporting) होऐ तां {p200}: तथ्य छपालना, निवेश जां प्राप्ति दर्ज नेईं करना, झूठियां एंट्रियां, बिना सबूत खर्च, ते टैक्स ब'रे 2026-27 थमां रिटर्न च नेईं होने आह्\u200cली धारा 195 दी आमदनी (आयकर अधिनियम, 2025 दी धारा 439; पैह्\u200cलें 1961 दे अधिनियम दी धारा 270A)।",
            f'जुरमाने दी थाह्\u200cर तुस कर निर्धारण अधिकारी गी अर्जी देई सकदे ओ, जेकर आदेश दा टैक्स ते ब्याज मंग नोटिस दी तरीक तगर भरी देओ ते अपील नेईं करो। गलत जानकारी दे मामले च जुरमाने दे बदले घट्ट दस्सी गेदी आमदनी दे टैक्स दा {p100} बाद्धू आयकर बी भरना पौंदा ऐ (धारा 195 दी आमदनी पर {p120})। वित्त अधिनियम, 2026 ने एह् रस्ता गलत जानकारी दे मामलें आस्तै बी खोह्\u200cलेआ: 2025 दे अधिनियम दी धारा 440, ते 1961 दे अधिनियम दी धारा 270AA।',
            f'जिस म्हीने आदेश थ्होआ ओह् म्हीना मुक्कने परैंत इक म्हीने दे अंदर अर्जी देनी पौंदी ऐ। अर्जी थ्होने आह्\u200cला म्हीना मुक्कने परैंत त्रै म्हीनें च अधिकारी फैसला करदा ऐ।',
        ]),
        (f'फैसला करने शा पैह्\u200cलें', [
            f'माफी दा रस्ता लैने दा मतलब ऐ अपील छोड़ना। जेकर आमदनी तथ्यें जां कनून मताबक गलत जोड़ी गेदी ऐ तां बचाए दे जुरमाने शा मती अपील कम्मै दी होई सकदी ऐ। कुसै चार्टर्ड अकाउंटेंट जां टैक्स वकील कन्नै आदेश पढ़ो।',
            f'अध्याय XXII हेठ मुकद्दमे (prosecution) दी कारवाई शुरू होई चुकी दी होऐ तां माफी नेईं मिलदी (धारा 440(4); 1961 दे अधिनियम च धारा 270AA(3A))।',
            f'अर्जी रद्द होई जा तां उस च लग्गे दा समां अपील दी मियाद च नेईं गिनेआ जंदा (धारा 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Tax year of the order':
        "आदेश दा टैक्स ब'रा",
    'What the order says':
        'आदेश च केह् लिखे दा ऐ',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        "गलत जानकारी (misreporting) धारा 439(11) दे मामलें चा इक ऐ, जि'यां तथ्य छपालना जां खातें च झूठियां एंट्रियां।",
    'Under-reporting':
        'घट्ट आमदनी दस्सना',
    'Misreporting':
        'गलत जानकारी देना',
    'Unexplained income (section 195)':
        'बिना स्रोत दी आमदनी (धारा 195)',
    'Date you received the order':
        'आदेश थ्होने दी तरीक',
    'The assessment or reassessment order with its demand notice':
        'कर निर्धारण जां पुनर्निर्धारण आदेश, मंग नोटिस समेत',
    'Tax and interest in the order':
        'आदेश दा टैक्स ते ब्याज',
    'Paid in time, or still in time':
        'बेल्ले सिर भरेआ, जां अजें समां ऐ',
    'Not paid in time':
        'बेल्ले सिर नेईं भरेआ',
    'Appeal against the order':
        'आदेश दे खलाफ अपील',
    'No appeal':
        'अपील नेईं कीती',
    'Appeal filed':
        'अपील कीती गेदी ऐ',
    'Income':
        'आमदनी',
    'Did you file a return?':
        'केह् तुसें रिटर्न भरी ही?',
    'Answer No also if you filed only after a reassessment notice.':
        'जेकर रिटर्न सिर्फ पुनर्निर्धारण दे नोटिस परैंत भरी, तां बी नेईं चुनो।',
    'Income in your return':
        'तुंदी रिटर्न च आमदनी',
    'Total income as processed, in the intimation':
        'सूचना (intimation) च प्रोसेस कीती गेदी कुल आमदनी',
    'Income in the order':
        'आदेश च आमदनी',
    'Total income assessed or reassessed':
        'निर्धारत जां पुनर्निर्धारत कुल आमदनी',
    'Tax regime':
        'टैक्स व्यवस्था',
    'Penalty and waiver':
        'जुरमाना ते माफी',
    'Enter the income in the order to see the penalty.':
        'जुरमाना दिक्खने आस्तै आदेश च आमदनी पाओ।',
    'No under-reported income on these figures':
        'इनें अंकड़ें पर कोई घट्ट दस्सी गेदी आमदनी नेईं',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेश च आमदनी तुंदी रिटर्न दी आमदनी शा मती नेईं (रिटर्न नेईं होऐ तां मूल छूट सीमा शा)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'एह् जानकारी ऐ, सलाह् नेईं। टैक्स भरियै अर्जी देओ जां अपील करो, एह् आदेश दे गुण-दोष पर निर्भर ऐ: कोई चार्टर्ड अकाउंटेंट जां टैक्स वकील इसगी तुंदे कन्नै पढ़ी सकदा ऐ।',
    'An appeal has been filed; the waiver needs no appeal.':
        'अपील होई चुकी दी ऐ; माफी आस्तै अपील नेईं होना जरूरी ऐ।',
    'The tax and interest were not paid in time.':
        'टैक्स ते ब्याज बेल्ले सिर नेईं भरे गे।',
    'Enter the date you received the order to see the last day to apply.':
        'अर्जी दी आखरी तरीक दिक्खने आस्तै आदेश थ्होने दी तरीक पाओ।',
    'Under-reported income':
        'घट्ट दस्सी गेदी आमदनी',
    'Tax on under-reported income':
        'घट्ट दस्सी गेदी आमदनी पर टैक्स',
    'Additional income-tax in lieu':
        'जुरमाने दे बदले बाद्धू आयकर',
    'Saved by the waiver route':
        'माफी दे रस्ते कन्नै बचत',
    'Last day to apply':
        'अर्जी दी आखरी तरीक',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'एह् अंकड़े अंदाजा न; असल रकम जुरमाना आदेश ते मंग नोटिस तैह् करदे न।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'धारा 440, वित्त अधिनियम, 2026 कन्नै बदली दी: टैक्स ते ब्याज मंग नोटिस दी तरीक तगर भरो, जुरमाने दे बदले लग्गने आह्\u200cला बाद्धू आयकर बी उस्सै मियाद च भरो, अपील नेईं करो, ते आदेश थ्होने आह्\u200cला म्हीना मुक्कने परैंत इक म्हीने दे अंदर अर्जी देओ।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'एह् धारा 270(10) दे कर निर्धारण जां धारा 279 दे पुनर्निर्धारण पर लागू ऐ। धारा 271 दा सर्वोत्तम विवेक (best judgment) निर्धारण इस च नेईं गिनाया गेआ।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'एह् धारा 143(3) दे कर निर्धारण जां धारा 147 दे पुनर्निर्धारण पर लागू ऐ। धारा 144 दा सर्वोत्तम विवेक (best judgment) निर्धारण इस च नेईं गिनाया गेआ।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        "खंड (g) सिर्फ 2025 दे अधिनियम च ऐ, इस आस्तै 1961 दे अधिनियम आह्\u200cले ब'रे आस्तै इसगी गलत जानकारी दा मामला मन्नियै कड्ढेआ गेआ ऐ।",
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'अध्याय XXII हेठ मुकद्दमे दी कारवाई शुरू होई चुकी दी होऐ तां माफी नेईं मिलदी (धारा 440(4); 1961 दे अधिनियम च धारा 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        "घट्ट दस्सी गेदी आमदनी पर टैक्स धारा 439(12) मताबक: रिटर्न दी आमदनी ते घट्ट दस्सी गेदी आमदनी मलाइयै टैक्स, घटाओ रिटर्न दी आमदनी पर टैक्स; रिटर्न नेईं होऐ तां रिटर्न दी आमदनी दी थाह्\u200cर मूल छूट सीमा। ब'रे दियें स्लैब दरें ते उपकर (cess) समेत, ऐसे निवासी व्यक्ति आस्तै जेह्\u200cड़ा वरिष्ठ नागरिक नेईं।",
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'जिनें रकमें गी अधिकारी नेक नीयत कन्नै समझाई गेदी मनदा ऐ, किश अंदाजे ते ट्रांसफर प्राइसिंग दे किश जोड़ इस च नेईं गिने जंदे (धारा 439(8))। एह् सफा पूरा फर्क लैंदा ऐ; असल रकम आदेश तैह् करदा ऐ।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर अधिनियम, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     "टैक्स ब'रे $1 थमां आयकर अधिनियम, 2025 लागू ऐ; उस शा पैह्\u200cलें दे ब'रे आयकर अधिनियम, 1961 हेठ गै रौंह्\u200cदे न।"),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'जुरमाना: $1$2$3। माफी दा रस्ता: इसदी थाह्\u200cर $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'जुरमाना: $1$2$3। माफी दा रस्ता: कोई बाद्धू टैक्स नेईं'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'जुरमाना: $1$2$3। माफी दा रस्ता बंद'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 तगर कर निर्धारण अधिकारी गी अर्जी देओ (आयकर अधिनियम, $3 दी धारा $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'अर्जी दी आखरी तरीक $1 ही।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'जुरमाना, उस टैक्स दा $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'जुरमाने दे बदले बाद्धू आयकर, उस टैक्स दा $1'),
    (r"^Last day to apply: " + D + r"$",
     'अर्जी दी आखरी तरीक: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर अधिनियम, 2025 दी धारा 439: जुरमाना घट्ट दस्सी गेदी आमदनी पर देय टैक्स दा $1 ऐ (उपधारा (9)), ते गलत जानकारी होऐ तां $2 (उपधारा (10) ते (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'धारा 195(1)(b) दी आमदनी धारा 439(11)(g) हेठ गलत जानकारी ऐ, जिसी वित्त अधिनियम, 2026 ने जोड़ेआ: बाद्धू आयकर $1 ऐ। इत्थें इसदा टैक्स धारा 195 दी दर पर, उसदे सरचार्ज ते उपकर समेत ऐ।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर अधिनियम, 1961 दी धारा 270A च बी एह्\u200cये $1 ते $2 दियां दरां न। एह् सफा ओह् पाठ जांची नेईं सकेआ; दर अपने जुरमाना नोटिस कन्नै मलाई लैओ।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'धारा 270AA, वित्त अधिनियम, 2026 कन्नै $1 थमां बदली दी: ओह्\u200cये शर्तां, ते धारा 270A(9) दी गलत जानकारी पर $2 बाद्धू आयकर।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नमीं धारा 270AA $1 थमां लागू ऐ। उस शा पैह्\u200cलें थ्होए दे आदेश पर केह्\u200cड़ा पाठ लागू होग, एह् कुसै टैक्स माह्\u200cर शा पुच्छो।'),
]
