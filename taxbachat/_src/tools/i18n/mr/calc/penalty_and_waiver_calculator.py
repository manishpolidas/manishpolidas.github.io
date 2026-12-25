"""Marathi page mr/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'दंड आणि त्याची माफी',
    title=f'कमी किंवा चुकीचे उत्पन्न दाखवल्याचा दंड आणि त्याची माफी, दोन्ही कायद्यांत' + ' | ' + C.SITE_NAME,
    desc=f'कर निर्धारण आदेशात उत्पन्न वाढले? कमी किंवा चुकीचे उत्पन्न दाखवल्याचा दंड किती, माफीचा मार्ग खुला आहे का, त्याचा खर्च आणि अर्जाची शेवटची तारीख पाहा.',
    blurb=f'कमी किंवा चुकीचे उत्पन्न दाखवल्याचा दंड, आणि अपीलऐवजी कर भरून त्याची माफी, दोन्ही कायद्यांत.',
    h1=f'दंड आणि त्याची माफी',
    lede=f'कर निर्धारण आदेशाने उत्पन्न वाढवले आहे आणि दंडाची नोटीस येऊ शकते. तुमचे रिटर्न आणि आदेशाचे आकडे भरा: कमी किंवा चुकीचे उत्पन्न दाखवल्याचा दंड, माफीचा मार्ग खुला आहे का, त्यात किती लागेल आणि अर्जाची शेवटची तारीख.',
    small=f'ज्येष्ठ नागरिक नसलेल्या निवासी व्यक्तीसाठी, स्लॅब दरांच्या उत्पन्नावर (कलम 195 चे उत्पन्न त्याच्या स्वतःच्या दराने). दंड संपूर्ण फरकावर काढला आहे; किती उत्पन्न कमी दाखवले ते आदेश ठरवतो. व्याज धरलेले नाही.' + ' ' + SHORT,
    secs=[
        (f'हे कसे काढले जाते', [
            f'कर निर्धारणात रिटर्नपेक्षा जास्त उत्पन्न आढळले तर फरक म्हणजे कमी दाखवलेले उत्पन्न. दंड त्यावरील कराच्या {p50} असतो, आणि चुकीची माहिती (misreporting) असेल तर {p200}: तथ्ये लपवणे, गुंतवणूक किंवा जमा न नोंदवणे, खोट्या नोंदी, पुराव्याविना खर्च, आणि कर वर्ष 2026-27 पासून रिटर्नमध्ये नसलेले कलम 195 चे उत्पन्न (आयकर कायदा, 2025 चे कलम 439; पूर्वी 1961 च्या कायद्याचे कलम 270A).',
            f'दंडाऐवजी तुम्ही कर निर्धारण अधिकाऱ्याकडे अर्ज करू शकता, जर आदेशातील कर आणि व्याज मागणी नोटिशीच्या तारखेपर्यंत भरले आणि अपील केले नाही. चुकीच्या माहितीच्या प्रकरणात दंडाऐवजी कमी दाखवलेल्या उत्पन्नावरील कराच्या {p100} अतिरिक्त आयकरही भरावा लागतो (कलम 195 च्या उत्पन्नावर {p120}). वित्त कायदा, 2026 ने हा मार्ग चुकीच्या माहितीच्या प्रकरणांसाठीही खुला केला: 2025 च्या कायद्याचे कलम 440, आणि 1961 च्या कायद्याचे कलम 270AA.',
            f'ज्या महिन्यात आदेश मिळाला तो महिना संपल्यापासून एका महिन्याच्या आत अर्ज करावा लागतो. अर्ज मिळालेला महिना संपल्यापासून तीन महिन्यांत अधिकारी निर्णय घेतो.',
        ]),
        (f'निर्णय घेण्यापूर्वी', [
            f'माफीचा मार्ग म्हणजे अपील सोडणे. तथ्ये किंवा कायद्याच्या दृष्टीने उत्पन्न चुकीचे जोडले असेल तर वाचलेल्या दंडापेक्षा अपील जास्त उपयोगी ठरू शकते. एखाद्या चार्टर्ड अकाउंटंट किंवा कर वकिलासोबत आदेश वाचा.',
            f'प्रकरण XXII अंतर्गत खटल्याची (prosecution) कार्यवाही सुरू झाली असेल तर माफी मिळत नाही (कलम 440(4); 1961 च्या कायद्यात कलम 270AA(3A)).',
            f'अर्ज फेटाळला गेला तर त्यात गेलेला वेळ अपीलच्या मुदतीत मोजला जात नाही (कलम 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Tax year of the order':
        'आदेशाचे कर वर्ष',
    'What the order says':
        'आदेशात काय म्हटले आहे',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'चुकीची माहिती (misreporting) हे कलम 439(11) मधील प्रकरणांपैकी एक आहे, जसे तथ्ये लपवणे किंवा हिशोबात खोट्या नोंदी.',
    'Under-reporting':
        'कमी उत्पन्न दाखवणे',
    'Misreporting':
        'चुकीची माहिती देणे',
    'Unexplained income (section 195)':
        'स्रोत नसलेले उत्पन्न (कलम 195)',
    'Date you received the order':
        'आदेश मिळाल्याची तारीख',
    'The assessment or reassessment order with its demand notice':
        'कर निर्धारण किंवा पुनर्निर्धारण आदेश, मागणी नोटिशीसह',
    'Tax and interest in the order':
        'आदेशातील कर आणि व्याज',
    'Paid in time, or still in time':
        'वेळेत भरले, किंवा अजून वेळ आहे',
    'Not paid in time':
        'वेळेत भरले नाही',
    'Appeal against the order':
        'आदेशाविरुद्ध अपील',
    'No appeal':
        'अपील केले नाही',
    'Appeal filed':
        'अपील केले आहे',
    'Income':
        'उत्पन्न',
    'Did you file a return?':
        'तुम्ही रिटर्न भरले होते का?',
    'Answer No also if you filed only after a reassessment notice.':
        'फक्त पुनर्निर्धारणाच्या नोटिशीनंतरच रिटर्न भरले असेल तरीही नाही निवडा.',
    'Income in your return':
        'तुमच्या रिटर्नमधील उत्पन्न',
    'Total income as processed, in the intimation':
        'सूचनेत (intimation) प्रक्रिया केलेले एकूण उत्पन्न',
    'Income in the order':
        'आदेशातील उत्पन्न',
    'Total income assessed or reassessed':
        'निर्धारित किंवा पुनर्निर्धारित एकूण उत्पन्न',
    'Tax regime':
        'कर प्रणाली',
    'Penalty and waiver':
        'दंड आणि माफी',
    'Enter the income in the order to see the penalty.':
        'दंड पाहण्यासाठी आदेशातील उत्पन्न भरा.',
    'No under-reported income on these figures':
        'या आकड्यांवर कमी दाखवलेले उत्पन्न नाही',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेशातील उत्पन्न तुमच्या रिटर्नमधील उत्पन्नापेक्षा जास्त नाही (रिटर्न नसेल तर मूळ सवलत मर्यादेपेक्षा).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ही माहिती आहे, सल्ला नाही. कर भरून अर्ज करायचा की अपील करायचे, हे आदेशाच्या गुणदोषांवर अवलंबून आहे: एखादा चार्टर्ड अकाउंटंट किंवा कर वकील तो तुमच्यासोबत वाचू शकतो.',
    'An appeal has been filed; the waiver needs no appeal.':
        'अपील केले गेले आहे; माफीसाठी अपील नसणे आवश्यक आहे.',
    'The tax and interest were not paid in time.':
        'कर आणि व्याज वेळेत भरले नाहीत.',
    'Enter the date you received the order to see the last day to apply.':
        'अर्जाची शेवटची तारीख पाहण्यासाठी आदेश मिळाल्याची तारीख भरा.',
    'Under-reported income':
        'कमी दाखवलेले उत्पन्न',
    'Tax on under-reported income':
        'कमी दाखवलेल्या उत्पन्नावरील कर',
    'Additional income-tax in lieu':
        'दंडाऐवजी अतिरिक्त आयकर',
    'Saved by the waiver route':
        'माफीच्या मार्गाने बचत',
    'Last day to apply':
        'अर्जाची शेवटची तारीख',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'हे आकडे अंदाज आहेत; खरी रक्कम दंड आदेश आणि मागणी नोटीस ठरवतात.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'कलम 440, वित्त कायदा, 2026 ने बदललेले: कर आणि व्याज मागणी नोटिशीच्या तारखेपर्यंत भरा, दंडाऐवजी लागणारा अतिरिक्त आयकरही त्याच मुदतीत भरा, अपील करू नका, आणि आदेश मिळालेला महिना संपल्यापासून एका महिन्याच्या आत अर्ज करा.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'हे कलम 270(10) च्या कर निर्धारणाला किंवा कलम 279 च्या पुनर्निर्धारणाला लागू आहे. कलम 271 चे सर्वोत्तम निर्णय (best judgment) निर्धारण यात नमूद नाही.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'हे कलम 143(3) च्या कर निर्धारणाला किंवा कलम 147 च्या पुनर्निर्धारणाला लागू आहे. कलम 144 चे सर्वोत्तम निर्णय (best judgment) निर्धारण यात नमूद नाही.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'खंड (g) फक्त 2025 च्या कायद्यात आहे, म्हणून 1961 च्या कायद्याच्या वर्षासाठी हे चुकीच्या माहितीचे प्रकरण मानून काढले आहे.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'प्रकरण XXII अंतर्गत खटल्याची कार्यवाही सुरू झाली असेल तर माफी मिळत नाही (कलम 440(4); 1961 च्या कायद्यात कलम 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'कमी दाखवलेल्या उत्पन्नावरील कर कलम 439(12) नुसार: रिटर्नमधील उत्पन्न आणि कमी दाखवलेले उत्पन्न मिळून कर, वजा रिटर्नमधील उत्पन्नावरील कर; रिटर्न नसेल तर रिटर्नच्या उत्पन्नाऐवजी मूळ सवलत मर्यादा. वर्षाच्या स्लॅब दरांनी आणि उपकरासह (cess), ज्येष्ठ नागरिक नसलेल्या निवासी व्यक्तीसाठी.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'अधिकारी ज्या रकमा प्रामाणिकपणे स्पष्ट केल्या असे मानतो, काही अंदाज आणि ट्रान्सफर प्रायसिंगमधील काही भर यात धरल्या जात नाहीत (कलम 439(8)). हे पान संपूर्ण फरक घेते; खरी रक्कम आदेश ठरवतो.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर कायदा, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'कर वर्ष $1 पासून आयकर कायदा, 2025 लागू आहे; त्याआधीची वर्षे आयकर कायदा, 1961 अंतर्गतच राहतात.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'दंड: $1$2$3. माफीचा मार्ग: त्याऐवजी $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'दंड: $1$2$3. माफीचा मार्ग: अतिरिक्त कर नाही'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'दंड: $1$2$3. माफीचा मार्ग बंद'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 पर्यंत कर निर्धारण अधिकाऱ्याकडे अर्ज करा (आयकर कायदा, $3 चे कलम $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'अर्जाची शेवटची तारीख $1 होती.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'दंड, त्या कराच्या $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'दंडाऐवजी अतिरिक्त आयकर, त्या कराच्या $1'),
    (r"^Last day to apply: " + D + r"$",
     'अर्जाची शेवटची तारीख: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर कायदा, 2025 चे कलम 439: दंड कमी दाखवलेल्या उत्पन्नावरील देय कराच्या $1 आहे (उपकलम (9)), आणि चुकीची माहिती असेल तर $2 (उपकलम (10) आणि (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'कलम 195(1)(b) चे उत्पन्न कलम 439(11)(g) नुसार चुकीची माहिती आहे, जे वित्त कायदा, 2026 ने जोडले: अतिरिक्त आयकर $1 आहे. येथे त्याचा कर कलम 195 च्या दराने, त्याच्या अधिभार आणि उपकरासह आहे.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर कायदा, 1961 च्या कलम 270A मध्येही हेच $1 आणि $2 दर आहेत. हे पान तो मजकूर तपासू शकले नाही; दर तुमच्या दंड नोटिशीशी जुळवून पाहा.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'कलम 270AA, वित्त कायदा, 2026 ने $1 पासून बदललेले: त्याच अटी, आणि कलम 270A(9) च्या चुकीच्या माहितीवर $2 अतिरिक्त आयकर.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नवे कलम 270AA $1 पासून लागू आहे. त्याआधी मिळालेल्या आदेशाला कोणता मजकूर लागू होईल, हे एखाद्या कर तज्ज्ञाला विचारा.'),
]
