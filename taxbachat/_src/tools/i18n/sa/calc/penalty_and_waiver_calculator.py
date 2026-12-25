"""Sanskrit page sa/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'दण्डः तस्य क्षमा च',
    title=f'न्यूनस्य मिथ्यायाः वा आयस्य प्रदर्शने दण्डः तस्य क्षमा च, उभयोः अधिनियमयोः' + ' | ' + C.SITE_NAME,
    desc=f'करनिर्धारण-आदेशे आयः वर्धितः? न्यूनस्य मिथ्यायाः वा आयस्य प्रदर्शने कियान् दण्डः, क्षमामार्गः उद्घाटितः वा न वा, तस्य व्ययः, आवेदनस्य अन्तिमदिनाङ्कः च पश्यतु।',
    blurb=f'न्यूनस्य मिथ्यायाः वा आयस्य प्रदर्शने दण्डः, अपीलस्य स्थाने करं दत्त्वा तस्य क्षमा च, उभयोः अधिनियमयोः।',
    h1=f'दण्डः तस्य क्षमा च',
    lede=f'करनिर्धारण-आदेशेन भवतः आयः वर्धितः, दण्डसूचना अपि आगन्तुं शक्नोति। स्वस्य विवरणी-पत्रस्य (return) आदेशस्य च अङ्कान् लिखतु: न्यूनस्य मिथ्यायाः वा आयस्य दण्डः, क्षमामार्गः उद्घाटितः वा न वा, तत्र कियत् लगिष्यति, आवेदनस्य अन्तिमदिनाङ्कः च।',
    small=f'वरिष्ठनागरिकः न यः, तादृशस्य निवासि-व्यक्तेः कृते, स्लैब-दरयुक्ते आये (धारा 195 इत्यस्याः आयः स्वदरेण)। दण्डः सम्पूर्णे अन्तरे गणितः; कियान् आयः न्यूनः प्रदर्शितः इति आदेशः निश्चिनोति। कुसीदं न गणितम्।' + ' ' + SHORT,
    secs=[
        (f'एतत् कथं गण्यते', [
            f'करनिर्धारणे विवरणीपत्रात् अधिकः आयः लभ्यते चेत् तत् अन्तरम् एव न्यूनप्रदर्शितः आयः। दण्डः तस्य करस्य {p50}, मिथ्यासूचना (misreporting) चेत् {p200}: तथ्यगोपनम्, निवेशस्य प्राप्तेः वा अलेखनम्, मिथ्याप्रविष्टयः, प्रमाणरहितः व्ययः, करवर्षात् 2026-27 आरभ्य विवरणीपत्रे अविद्यमानः धारा 195 इत्यस्याः आयः च (आयकर-अधिनियम, 2025 इत्यस्य धारा 439; पूर्वं 1961 अधिनियमस्य धारा 270A)।',
            f'दण्डस्य स्थाने भवान् निर्धारण-अधिकारिणे आवेदनं दातुं शक्नोति, यदि आदेशस्य करं कुसीदं च माँगसूचनायाः दिनाङ्कपर्यन्तं ददाति अपीलं च न करोति। मिथ्यासूचनायाः विषये दण्डस्य स्थाने न्यूनप्रदर्शितस्य आयस्य करस्य {p100} अतिरिक्त-आयकरः अपि देयः (धारा 195 इत्यस्याः आये {p120})। वित्त-अधिनियम, 2026 इत्यनेन अयं मार्गः मिथ्यासूचनायाः विषयेभ्यः अपि उद्घाटितः: 2025 अधिनियमस्य धारा 440, 1961 अधिनियमस्य धारा 270AA च।',
            f'यस्मिन् मासे आदेशः प्राप्तः तस्य मासस्य समाप्तेः अनन्तरम् एकमासाभ्यन्तरे आवेदनं देयम्। आवेदनप्राप्तेः मासस्य समाप्तेः अनन्तरं त्रिमासाभ्यन्तरे अधिकारी निर्णयं करोति।',
        ]),
        (f'निर्णयात् पूर्वम्', [
            f'क्षमामार्गः नाम अपीलस्य त्यागः। यदि तथ्यानुसारं विध्यनुसारं वा आयः अशुद्धं योजितः, तर्हि रक्षितात् दण्डात् अपीलः अधिकः उपयोगी भवितुम् अर्हति। कस्यचित् चार्टर्ड-लेखाकारस्य कर-अधिवक्तुः वा सह आदेशं पठतु।',
            f'अध्याय XXII अन्तर्गतं अभियोजन (prosecution) कार्यवाही आरब्धा चेत् क्षमा न लभ्यते (धारा 440(4); 1961 अधिनियमे धारा 270AA(3A))।',
            f'आवेदनं निरस्तं चेत् तत्र व्ययितः कालः अपीलस्य कालसीमायां न गण्यते (धारा 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेशः',
    'Tax year of the order':
        'आदेशस्य करवर्षम्',
    'What the order says':
        'आदेशे किम् उक्तम्',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'मिथ्यासूचना (misreporting) धारा 439(11) इत्यस्याः विषयेषु एकः, यथा तथ्यगोपनं लेखपुस्तके मिथ्याप्रविष्टयः वा।',
    'Under-reporting':
        'न्यूनाय-प्रदर्शनम्',
    'Misreporting':
        'मिथ्यासूचना-दानम्',
    'Unexplained income (section 195)':
        'स्रोतरहितः आयः (धारा 195)',
    'Date you received the order':
        'आदेशप्राप्तेः दिनाङ्कः',
    'The assessment or reassessment order with its demand notice':
        'करनिर्धारण-पुनर्निर्धारण-आदेशः, माँगसूचनया सह',
    'Tax and interest in the order':
        'आदेशस्य करः कुसीदं च',
    'Paid in time, or still in time':
        'समये दत्तम्, अथवा अद्यापि समयः अस्ति',
    'Not paid in time':
        'समये न दत्तम्',
    'Appeal against the order':
        'आदेशस्य विरुद्धम् अपीलः',
    'No appeal':
        'अपीलः न कृतः',
    'Appeal filed':
        'अपीलः कृतः',
    'Income':
        'आयः',
    'Did you file a return?':
        'किं भवान् विवरणीपत्रं (return) दत्तवान्?',
    'Answer No also if you filed only after a reassessment notice.':
        'यदि पुनर्निर्धारणसूचनायाः अनन्तरम् एव विवरणीपत्रं दत्तं, तदापि न इति चिनोतु।',
    'Income in your return':
        'भवतः विवरणीपत्रे आयः',
    'Total income as processed, in the intimation':
        'सूचनायां (intimation) संसाधितः सकलः आयः',
    'Income in the order':
        'आदेशे आयः',
    'Total income assessed or reassessed':
        'निर्धारितः पुनर्निर्धारितः वा सकलः आयः',
    'Tax regime':
        'करव्यवस्था',
    'Penalty and waiver':
        'दण्डः क्षमा च',
    'Enter the income in the order to see the penalty.':
        'दण्डं द्रष्टुम् आदेशे आयं लिखतु।',
    'No under-reported income on these figures':
        'एषु अङ्केषु न्यूनप्रदर्शितः आयः नास्ति',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेशे आयः भवतः विवरणीपत्रस्य आयात् अधिकः नास्ति (विवरणीपत्रं नास्ति चेत् मूलछूटसीमायाः)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'एषा सूचना, परामर्शः न। करं दत्त्वा आवेदनं करणीयम् अपीलः वा, इति आदेशस्य गुणदोषेषु निर्भरम्: कश्चित् चार्टर्ड-लेखाकारः कर-अधिवक्ता वा भवता सह तत् पठितुं शक्नोति।',
    'An appeal has been filed; the waiver needs no appeal.':
        'अपीलः कृतः; क्षमायै अपीलस्य अभावः आवश्यकः।',
    'The tax and interest were not paid in time.':
        'करः कुसीदं च समये न दत्ते।',
    'Enter the date you received the order to see the last day to apply.':
        'आवेदनस्य अन्तिमदिनाङ्कं द्रष्टुम् आदेशप्राप्तेः दिनाङ्कं लिखतु।',
    'Under-reported income':
        'न्यूनप्रदर्शितः आयः',
    'Tax on under-reported income':
        'न्यूनप्रदर्शितस्य आयस्य करः',
    'Additional income-tax in lieu':
        'दण्डस्य स्थाने अतिरिक्त-आयकरः',
    'Saved by the waiver route':
        'क्षमामार्गेण रक्षितम्',
    'Last day to apply':
        'आवेदनस्य अन्तिमदिनाङ्कः',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'एते अङ्काः अनुमानाः; वास्तविकराशिं दण्डादेशः माँगसूचना च निश्चिनुतः।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'धारा 440, वित्त-अधिनियम, 2026 इत्यनेन परिवर्तिता: करं कुसीदं च माँगसूचनायाः दिनाङ्कपर्यन्तं ददातु, दण्डस्य स्थाने अतिरिक्त-आयकरः अस्ति चेत् तम् अपि तस्मिन् एव काले ददातु, अपीलं मा करोतु, आदेशप्राप्तेः मासस्य समाप्तेः अनन्तरम् एकमासाभ्यन्तरे आवेदनं ददातु।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'एतत् धारा 270(10) इत्यस्याः करनिर्धारणे धारा 279 इत्यस्याः पुनर्निर्धारणे वा प्रवर्तते। धारा 271 इत्यस्याः सर्वोत्तमविवेक (best judgment) निर्धारणम् अत्र न उल्लिखितम्।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'एतत् धारा 143(3) इत्यस्याः करनिर्धारणे धारा 147 इत्यस्याः पुनर्निर्धारणे वा प्रवर्तते। धारा 144 इत्यस्याः सर्वोत्तमविवेक (best judgment) निर्धारणम् अत्र न उल्लिखितम्।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'खण्डः (g) केवलं 2025 अधिनियमे अस्ति, अतः 1961 अधिनियमस्य वर्षाय एषः मिथ्यासूचनायाः विषयः इति मत्वा गणितः।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'अध्याय XXII अन्तर्गतं अभियोजन-कार्यवाही आरब्धा चेत् क्षमा न लभ्यते (धारा 440(4); 1961 अधिनियमे धारा 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'न्यूनप्रदर्शितस्य आयस्य करः धारा 439(12) अनुसारम्: विवरणीपत्रस्य आयः न्यूनप्रदर्शितः आयः च मिलित्वा करः, ऋणं विवरणीपत्रस्य आयस्य करः; विवरणीपत्रं नास्ति चेत् तस्य आयस्य स्थाने मूलछूटसीमा। वर्षस्य स्लैब-दरैः उपकरेण (cess) च सह, वरिष्ठनागरिकः न यः तादृशस्य निवासि-व्यक्तेः कृते।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'याः राशीः अधिकारी सद्भावेन व्याख्याताः मन्यते, केचन अनुमानाः, ट्रान्सफर-प्राइसिंग इत्यस्य केचन योगाः च अत्र न गण्यन्ते (धारा 439(8))। एतत् पृष्ठं सम्पूर्णम् अन्तरं गृह्णाति; वास्तविकराशिं आदेशः निश्चिनोति।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर-अधिनियम, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'करवर्षात् $1 आरभ्य आयकर-अधिनियम, 2025 प्रवर्तते; ततः पूर्वाणि वर्षाणि आयकर-अधिनियम, 1961 अन्तर्गतम् एव तिष्ठन्ति।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'दण्डः: $1$2$3। क्षमामार्गः: तस्य स्थाने $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'दण्डः: $1$2$3। क्षमामार्गः: अतिरिक्तः करः नास्ति'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'दण्डः: $1$2$3। क्षमामार्गः पिहितः'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 पर्यन्तं निर्धारण-अधिकारिणे आवेदनं ददातु (आयकर-अधिनियम, $3 इत्यस्य धारा $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'आवेदनस्य अन्तिमदिनाङ्कः $1 आसीत्।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'दण्डः, तस्य करस्य $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'दण्डस्य स्थाने अतिरिक्त-आयकरः, तस्य करस्य $1'),
    (r"^Last day to apply: " + D + r"$",
     'आवेदनस्य अन्तिमदिनाङ्कः: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर-अधिनियम, 2025 इत्यस्य धारा 439: दण्डः न्यूनप्रदर्शितस्य आयस्य देयकरस्य $1 (उपधारा (9)), मिथ्यासूचना चेत् $2 (उपधारे (10), (11) च)।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'धारा 195(1)(b) इत्यस्याः आयः धारा 439(11)(g) अनुसारं मिथ्यासूचना, यां वित्त-अधिनियम, 2026 अयोजयत्: अतिरिक्त-आयकरः $1। अत्र तस्य करः धारा 195 इत्यस्याः दरेण, तस्य अधिभारेण (surcharge) उपकरेण च सह।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर-अधिनियम, 1961 इत्यस्य धारा 270A इत्यस्याम् अपि एते एव $1, $2 दराः। एतत् पृष्ठं तं पाठं परीक्षितुं न अशक्नोत्; दरं स्वस्य दण्डसूचनया सह मेलयतु।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'धारा 270AA, वित्त-अधिनियम, 2026 इत्यनेन $1 तः परिवर्तिता: ताः एव प्रतिबन्धाः, धारा 270A(9) इत्यस्याः मिथ्यासूचनायां $2 अतिरिक्त-आयकरः च।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नूतना धारा 270AA $1 तः प्रवर्तते। ततः पूर्वं प्राप्ते आदेशे कः पाठः प्रवर्तते इति कञ्चित् कर-विशेषज्ञं पृच्छतु।'),
]
