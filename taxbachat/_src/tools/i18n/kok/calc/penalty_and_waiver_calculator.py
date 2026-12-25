"""Konkani page kok/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name=f'दंड आनी ताची माफी',
    title=f'उणें वा चुकीचें उत्पन्न दाखयल्ल्याचो दंड आनी ताची माफी, दोनूय कायद्यांनी' + ' | ' + C.SITE_NAME,
    desc=f'कर निर्धारण आदेशांत उत्पन्न वाडलें? उणें वा चुकीचें उत्पन्न दाखयल्ल्याचो दंड कितलो, माफीची वाट उगडी आसा काय ना, ताचो खर्च आनी अर्जाची निमणी तारीख पळयात.',
    blurb=f'उणें वा चुकीचें उत्पन्न दाखयल्ल्याचो दंड, आनी अपीलाबदला कर भरून ताची माफी, दोनूय कायद्यांनी.',
    h1=f'दंड आनी ताची माफी',
    lede=f'कर निर्धारण आदेशान तुमचें उत्पन्न वाडयलां आनी दंडाची नोटीस येवंक शकता. तुमच्या रिटर्नाचे आनी आदेशाचे आंकडे घालात: उणें वा चुकीच्या उत्पन्नाचो दंड, माफीची वाट उगडी आसा काय ना, तातूंत कितलें लागतलें आनी अर्जाची निमणी तारीख.',
    small=f'ज्येष्ठ नागरीक नाशिल्ल्या निवासी व्यक्तीखातीर, स्लॅब दरांच्या उत्पन्नाचेर (कलम 195 चें उत्पन्न ताच्याच दरान). दंड पुराय फरकाचेर काडला; कितलें उत्पन्न उणें दाखयलें तें आदेश थारायता. व्याज धरूंक ना.' + ' ' + SHORT,
    secs=[
        (f'हें कशें काडटात', [
            f'कर निर्धारणांत रिटर्नापरस चड उत्पन्न मेळ्ळें जाल्यार तो फरकूच उणें दाखयल्लें उत्पन्न. दंड ताचेर जाल्ल्या कराचो {p50} आसता, आनी चुकीची म्हायती (misreporting) आसल्यार {p200}: सत्य लिपोवप, गुंतवणूक वा जमो नोंद करिनासप, फटींग नोंदी, पुराव्या बगर खर्च, आनी कर वर्स 2026-27 सावन रिटर्नांत नाशिल्लें कलम 195 चें उत्पन्न (आयकर कायदो, 2025 चें कलम 439; आदीं 1961 च्या कायद्याचें कलम 270A).',
            f'दंडाबदला तुमी कर निर्धारण अधिकाऱ्याकडेन अर्ज करूंक शकतात, जर आदेशांतलो कर आनी व्याज मागणी नोटिशीच्या तारखेमेरेन भरलें आनी अपील करूंक ना जाल्यार. चुकीच्या म्हायतीच्या प्रकरणांत दंडाबदला उण्या दाखयल्ल्या उत्पन्नाच्या कराचो {p100} अतिरिक्त आयकरूय भरचो पडटा (कलम 195 च्या उत्पन्नाचेर {p120}). वित्त कायदो, 2026 हाणें ही वाट चुकीच्या म्हायतीच्या प्रकरणांखातीरूय उगडली: 2025 च्या कायद्याचें कलम 440, आनी 1961 च्या कायद्याचें कलम 270AA.',
            f'जे म्हयन्यांत आदेश मेळ्ळो तो म्हयनो सोंपल्या उपरांत एका म्हयन्या भितर अर्ज करचो पडटा. अर्ज मेळ्ळ्लो म्हयनो सोंपल्या उपरांत तीन म्हयन्यांनी अधिकारी निर्णय घेता.',
        ]),
        (f'निर्णय घेवचे आदीं', [
            f'माफीची वाट म्हळ्यार अपील सोडप. सत्य वा कायद्याच्या नदरेन उत्पन्न चुकीचें जोडलां जाल्यार वांचिल्ल्या दंडापरस अपील चड उपयोगाचें जावंक शकता. कोणाय चार्टर्ड अकाउंटंट वा कर वकिला वांगडा आदेश वाचात.',
            f'प्रकरण XXII खाला खटल्याची (prosecution) कारवाय सुरू जाल्या जाल्यार माफी मेळना (कलम 440(4); 1961 च्या कायद्यांत कलम 270AA(3A)).',
            f'अर्ज फेटाळ्ळो जाल्यार ताका लागिल्लो वेळ अपीलाच्या मुदतींत मेजूंक ना (कलम 358(4)).',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Tax year of the order':
        'आदेशाचें कर वर्स',
    'What the order says':
        'आदेशांत कितें म्हळां',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'चुकीची म्हायती (misreporting) ही कलम 439(11) तल्या प्रकरणांतली एक, जशें सत्य लिपोवप वा हिशोबांत फटींग नोंदी.',
    'Under-reporting':
        'उणें उत्पन्न दाखोवप',
    'Misreporting':
        'चुकीची म्हायती दिवप',
    'Unexplained income (section 195)':
        'स्रोत नाशिल्लें उत्पन्न (कलम 195)',
    'Date you received the order':
        'आदेश मेळ्ळ्ली तारीख',
    'The assessment or reassessment order with its demand notice':
        'कर निर्धारण वा पुनर्निर्धारण आदेश, मागणी नोटिशी वांगडा',
    'Tax and interest in the order':
        'आदेशांतलो कर आनी व्याज',
    'Paid in time, or still in time':
        'वेळार भरलां, वा अजून वेळ आसा',
    'Not paid in time':
        'वेळार भरूंक ना',
    'Appeal against the order':
        'आदेशा आड अपील',
    'No appeal':
        'अपील करूंक ना',
    'Appeal filed':
        'अपील केलां',
    'Income':
        'उत्पन्न',
    'Did you file a return?':
        'तुमी रिटर्न भरिल्लें काय?',
    'Answer No also if you filed only after a reassessment notice.':
        'फकत पुनर्निर्धारणाच्या नोटिशी उपरांतूच रिटर्न भरलें जाल्यारूय ना वेंचात.',
    'Income in your return':
        'तुमच्या रिटर्नांतलें उत्पन्न',
    'Total income as processed, in the intimation':
        'सुचोवणेंत (intimation) प्रक्रिया केल्लें एकूण उत्पन्न',
    'Income in the order':
        'आदेशांतलें उत्पन्न',
    'Total income assessed or reassessed':
        'निर्धारीत वा पुनर्निर्धारीत एकूण उत्पन्न',
    'Tax regime':
        'कर पद्दत',
    'Penalty and waiver':
        'दंड आनी माफी',
    'Enter the income in the order to see the penalty.':
        'दंड पळोवंक आदेशांतलें उत्पन्न घालात.',
    'No under-reported income on these figures':
        'ह्या आंकड्यांचेर उणें दाखयल्लें उत्पन्न ना',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेशांतलें उत्पन्न तुमच्या रिटर्नांतल्या उत्पन्नापरस चड ना (रिटर्न ना जाल्यार मूळ सवलत मर्यादेपरस).',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ही म्हायती, सल्लो न्हय. कर भरून अर्ज करचो काय अपील करचें, तें आदेशाच्या गुणदोशांचेर आदारून आसा: कोणूय चार्टर्ड अकाउंटंट वा कर वकील तुमचे वांगडा तें वाचूंक शकता.',
    'An appeal has been filed; the waiver needs no appeal.':
        'अपील जालां; माफीखातीर अपील नासप गरजेचें.',
    'The tax and interest were not paid in time.':
        'कर आनी व्याज वेळार भरूंक ना.',
    'Enter the date you received the order to see the last day to apply.':
        'अर्जाची निमणी तारीख पळोवंक आदेश मेळ्ळ्ली तारीख घालात.',
    'Under-reported income':
        'उणें दाखयल्लें उत्पन्न',
    'Tax on under-reported income':
        'उण्या दाखयल्ल्या उत्पन्नाचेर कर',
    'Additional income-tax in lieu':
        'दंडाबदला अतिरिक्त आयकर',
    'Saved by the waiver route':
        'माफीच्या वाटेन वांचणूक',
    'Last day to apply':
        'अर्जाची निमणी तारीख',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'हे आंकडे अदमास; खरी रक्कम दंड आदेश आनी मागणी नोटीस थारायतात.',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'कलम 440, वित्त कायदो, 2026 हाणें बदल्लें: कर आनी व्याज मागणी नोटिशीच्या तारखेमेरेन भरात, दंडाबदला लागपी अतिरिक्त आयकरूय त्याच मुदतींत भरात, अपील करूंक नाकात, आनी आदेश मेळ्ळ्लो म्हयनो सोंपल्या उपरांत एका म्हयन्या भितर अर्ज करात.',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'हें कलम 270(10) च्या कर निर्धारणाक वा कलम 279 च्या पुनर्निर्धारणाक लागू जाता. कलम 271 चें सगळ्यांत बरें निर्णय (best judgment) निर्धारण हातूंत नोंद ना.',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'हें कलम 143(3) च्या कर निर्धारणाक वा कलम 147 च्या पुनर्निर्धारणाक लागू जाता. कलम 144 चें सगळ्यांत बरें निर्णय (best judgment) निर्धारण हातूंत नोंद ना.',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'खंड (g) फकत 2025 च्या कायद्यांत आसा, देखून 1961 च्या कायद्याच्या वर्साखातीर हें चुकीच्या म्हायतीचें प्रकरण मानून काडलां.',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'प्रकरण XXII खाला खटल्याची कारवाय सुरू जाल्या जाल्यार माफी मेळना (कलम 440(4); 1961 च्या कायद्यांत कलम 270AA(3A)).',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'उण्या दाखयल्ल्या उत्पन्नाचेर कर कलम 439(12) प्रमाण: रिटर्नांतलें उत्पन्न आनी उणें दाखयल्लें उत्पन्न मेळून कर, वजा रिटर्नांतल्या उत्पन्नाचेर कर; रिटर्न ना जाल्यार रिटर्नाच्या उत्पन्नाच्या सुवातेर मूळ सवलत मर्यादा. वर्साच्या स्लॅब दरांनी आनी उपकरा (cess) सयत, ज्येष्ठ नागरीक नाशिल्ल्या निवासी व्यक्तीखातीर.',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'अधिकारी ज्यो रकमो प्रामाणीकपणान स्पश्ट केल्ल्यो मानता, कांय अदमास आनी ट्रान्सफर प्रायसिंगांतल्यो कांय भरसाणी हातूंत धरिनात (कलम 439(8)). हें पान पुराय फरक घेता; खरी रक्कम आदेश थारायता.',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर कायदो, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'कर वर्स $1 सावन आयकर कायदो, 2025 लागू जाता; ताचे आदलीं वर्सां आयकर कायदो, 1961 खालाच उरतात.'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'दंड: $1$2$3. माफीची वाट: ताचे बदला $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'दंड: $1$2$3. माफीची वाट: अतिरिक्त कर ना'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'दंड: $1$2$3. माफीची वाट बंद'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 मेरेन कर निर्धारण अधिकाऱ्याकडेन अर्ज करात (आयकर कायदो, $3 चें कलम $2).'),
    (r"^The last day to apply was " + D + r"\.$",
     'अर्जाची निमणी तारीख $1 आशिल्ली.'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'दंड, त्या कराचो $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'दंडाबदला अतिरिक्त आयकर, त्या कराचो $1'),
    (r"^Last day to apply: " + D + r"$",
     'अर्जाची निमणी तारीख: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर कायदो, 2025 चें कलम 439: दंड उण्या दाखयल्ल्या उत्पन्नाचेर भरपाच्या कराचो $1 (उपकलम (9)), आनी चुकीची म्हायती आसल्यार $2 (उपकलम (10) आनी (11)).'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'कलम 195(1)(b) चें उत्पन्न कलम 439(11)(g) प्रमाण चुकीची म्हायती, जें वित्त कायदो, 2026 हाणें जोडलें: अतिरिक्त आयकर $1. हांगा ताचो कर कलम 195 च्या दरान, ताच्या अधिभार आनी उपकरा सयत.'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर कायदो, 1961 च्या कलम 270A तूय हेच $1 आनी $2 दर आसात. हें पान तो मजकूर तपासूंक शकलें ना; दर तुमच्या दंड नोटिशी कडेन जुळोवन पळयात.'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'कलम 270AA, वित्त कायदो, 2026 हाणें $1 सावन बदल्लें: त्योच अटी, आनी कलम 270A(9) च्या चुकीच्या म्हायतीचेर $2 अतिरिक्त आयकर.'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नवें कलम 270AA $1 सावन लागू जाता. ताचे आदीं मेळ्ळ्ल्या आदेशाक कोणतो मजकूर लागू जातलो, तें कोणाय कर तज्ञाक विचारात.'),
]
