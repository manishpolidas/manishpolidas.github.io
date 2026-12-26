"""kok page kok/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 चो रिटर्न: वाटो, फी आनी व्याज',
    title='2026-27 चो रिटर्न चुकलो वा चुकीचो? वाटो, फी आनी व्याज' + " | " + C.SITE_NAME,
    desc='2026-27 चो रिटर्न चुकलो वा चुकीचो आसा? खंयच्याय तारखेक पळयात: निमणी तारीक, उशिराच्या, सुदारिल्ल्या आनी अद्ययावत रिटर्नाचो तेंप, लेट फी आनी व्याज.',
    blurb='2026-27 चो रिटर्न भरपाचो रावलो वा तातूंत चूक मेळ्ळी? एप्रील 2027 सावन खंयच्याय तारखेक उगडे वाटो: उशिराचो, सुदारिल्लो वा अद्ययावत रिटर्न, फी आनी व्याज.',
    h1='2026-27 चो रिटर्न चुकलो वा चुकीचो? तुमचे वाटो, फी आनी व्याज',
    lede='कर वर्स 2026-27 हें आयकर कायदो, 2025 खाला पयलें वर्स, आनी ताचो रिटर्न एप्रील 2027 सावन भरूं येतलो. तुमचें उत्पन्न कसलें, रिटर्न भरला काय ना, आनी तातूंत बदल जाय काय ना तें सांगात. त्या तारखेक उगडो वाटो, ताची निमणी तारीक, फी आनी भरूंक नाशिल्ल्या कराचेर व्याज दिसतलें.',
    small='फकत कर वर्स 2026-27 आनी सादारण प्रकरणां खातीर: जाचें मुल्यांकन (assessment), झडती वा सर्वे चालू आसा तें वर्स न्हय, आनी ट्रान्सफर प्रायसिंग अहवालाचें प्रकरण न्हय. ' + SHORT,
    secs=[
        ('2026-27 चे वाटो आनी तारखो', [
            'मूळ रिटर्न (कलम 263(1)): 31 जुलय 2027 मेरेन; ऑडिट नाशिल्लें वेवसायाचें उत्पन्न आसल्यार 31 ऑगस्ट 2027, ऑडिट आसल्यार 31 ऑक्टोबर 2027. फी ना.',
            'उशिराचो रिटर्न (कलम 263(4)): 31 डिसेंबर 2027 मेरेन, म्हळ्यार कर वर्स सोंपल्या उपरांत णव म्हयन्यांभितर. लेट फी: एकूण उत्पन्न ₹5 लाख मेरेन आसल्यार ₹1,000, ताचे वयर ₹5,000 (कलम 428(a)), सांगाताक भरूंक नाशिल्ल्या कराचेर म्हयन्याक 1% व्याज (कलम 423).',
            'सुदारिल्लो रिटर्न (कलम 263(5), वित्त कायदो, 2026 न बदल्लां): 31 मार्च 2028 मेरेन, म्हळ्यार कर वर्स सोंपल्या उपरांत बारा म्हयन्यांभितर. 31 डिसेंबर 2027 उपरांत तीच फी लागता (कलम 428(b)).',
            'अद्ययावत रिटर्न (कलम 263(6)): 31 मार्च 2032 मेरेन, फुडल्या आर्थीक वर्साच्या शेवटा सावन 48 म्हयने, कर आनी व्याजाच्या 25% ते 70% चड करा सयत.',
        ]),
        ('कशें वापरप', [
            'तुमच्या उत्पन्नाचो प्रकार वेंचात, रिटर्न भरला काय ना आनी तातूंत बदल जाय काय ना तें सांगात.',
            'जाय जाल्यार एकूण उत्पन्न आनी भरूंक नाशिल्लो कर दियात: उत्पन्ना वयल्यान फी थारता, उरिल्ल्या करा वयल्यान व्याज.',
            'तारीक रिकामी दवरल्यार भारताची आयची तारीक घेतात; 31 मार्च 2027 उपरांतची तारीक वेंचून तेन्ना कितें उगडें आसतलें तें पळयात.',
        ]),
        ('उगडास दवरात', [
            '2026-27 चो रिटर्न कर वर्स सोंपल्या (31 मार्च 2027) उपरांतूच भरूं येता. 25 डिसेंबर 2026 मेरेन पोर्टलार 2026-27 चे फॉर्म आयिल्ले नाशिल्ले: भरचे आदीं तारखो आनी फी थंयच तपासात.',
            'ह्यो तारखो आनी रकमो कायदो आमच्या समजणे प्रमाण वाचून दिल्यात. खंयचोय रिटर्न 30 दिसांभितर ई-व्हेरिफाय जालो जाल्यारूच मेजतात.',
            'हें पान कांयच भरना, उशिराच्या माफीचो निर्णय घेना, आनी 30 नोव्हेंबराचीं ट्रान्सफर प्रायसिंग प्रकरणां पळयना.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'तुमचो 2026-27 चो रिटर्न',
    'Your income':
        'तुमचें उत्पन्न',
    'Salary, pension or other income':
        'पगार, पेन्शन वा हेर उत्पन्न',
    'Business, no audit':
        'वेवसाय, ऑडिट ना',
    'Accounts audited':
        'हिशेबांचें ऑडिट जाता',
    'Filed your 2026-27 return?':
        '2026-27 चो रिटर्न भरला?',
    'Not yet':
        'अजून ना',
    'If filed: need to change something?':
        'भरला जाल्यार: कितें बदलपाचें आसा?',
    'Correct a mistake or add income':
        'चूक सुदारपाची वा उत्पन्न जोडपाचें',
    'Fee and interest':
        'फी आनी व्याज',
    'Total income for 2026-27':
        '2026-27 चें एकूण उत्पन्न',
    'Tax unpaid at the due date':
        'निमण्या तारखेक भरूंक नाशिल्लो कर',
    'Your tax less TDS and advance tax':
        'तुमचो कर, TDS आनी आगाव कर वजा करून',
    'Check another date':
        'दुसरी तारीक तपासात',
    'Blank is today; pick a date to plan ahead':
        'रिकामें दवरल्यार आयची तारीक; फुडलें नियोजन करपाक तारीक वेंचात',
    'Your routes':
        'तुमचे वाटो',
    'Choose whether you filed your 2026-27 return.':
        'तुमी 2026-27 चो रिटर्न भरला काय ना तें वेंचात.',
    'Work out the late fee and interest':
        'लेट फी आनी व्याज काडात',
    'Work out the tax on an updated return':
        'अद्ययावत रिटर्नाचेर कर काडात',
    '1 day left':
        '1 दीस उरला',
    'today is the last day':
        'आयज निमणो दीस',
    'Every window for 2026-27 has closed.':
        '2026-27 चे सगळे वाटो बंद जाल्यात.',
    'Enter the tax unpaid at the due date to see the interest.':
        'व्याज पळोवपाक निमण्या तारखेक भरूंक नाशिल्लो कर दियात.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्ययावत रिटर्न फकत उत्पन्न वा कर जोडूं शकता. जे चुकीक लागून तुमचो कर उणो जातलो, ती अशी सुदारूंक जायना.',
    'Route':
        'वाट',
    'On this date':
        'ह्या तारखेक',
    'Cost':
        'खर्च',
    'Original return':
        'मूळ रिटर्न',
    'Belated return (not filed)':
        'उशिराचो रिटर्न (भरूंक ना)',
    'Revised return (filed)':
        'सुदारिल्लो रिटर्न (भरिल्लो)',
    'Updated return':
        'अद्ययावत रिटर्न',
    'No fee':
        'फी ना',
    'Fee by income':
        'उत्पन्ना प्रमाण फी',
    'Fee by income, plus interest':
        'उत्पन्ना प्रमाण फी, सांगाताक व्याज',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'हाचे वयल्यान फी $1 वा $2 तें थारता'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 मेरेनच्या उत्पन्नाचेर $1 आनी ताचे वयर $3 (रिटर्न भरप गरजेचें नाशिल्लें जाल्यार फी ना)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 मेरेनच्या उत्पन्नाचेर $1 आनी ताचे वयर $3'),
    ('^(\\d+) days left$',
     '$1 दीस उरल्यात'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'कांय भरपाचें ना: $1तुमचो रिटर्न आसा तसोच उरतलो$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 चे सगळे वाटो बंद जाल्यात: $1चार्टर्ड अकाउंटंटा कडेन उलयात$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'कर वर्स 2026-27 $1 दिसा सोंपता: $2तुमचो रिटर्न $3 मेरेन भरपाचो आसा$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'तुमचो रिटर्न $1 मेरेन भरपाचो आसा: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'उशिराचो रिटर्न $1 मेरेन उगडो आसा: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'उशिराच्या रिटर्नाचो तेंप $1 दिसा सोंपलो: $2अद्ययावत रिटर्न वा उशिराची माफी$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'तुमचो रिटर्न सुदारात: $1$2 मेरेन उगडो$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'सुदारणेचो तेंप $1 दिसा सोंपलो: $2अद्ययावत रिटर्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 चो रिटर्न कर वर्स सोंपल्या उपरांतूच, ई-फायलिंग पोर्टलार ताचे फॉर्म आयल्यार भरूं येता. $1 मेरेन भरल्यार लेट फी ना आनी उशिराचें व्याजूय ना.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 मेरेन भरल्यार लेट फी ना आनी उशिराचें व्याजूय ना.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'निमणी तारीक $1 आशिल्ली. आतां भरिल्ल्या रिटर्नाचेर $2 लेट फी (कलम 428(a)) लागता, आनी निमण्या तारखेक भरूंक नाशिल्ल्या कराचेर दर म्हयन्याक वा ताच्या भागाक $3 व्याज (कलम 423). $4लेट फायलिंग फी कॅल्क्युलेटर$5 पळयात.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 चो अद्ययावत रिटर्न (कलम 263(6)) $1 मेरेन उगडो आसा. तातूंत कर वाडूंक जाय: तो तुमचो कर उणो करूंक वा परतावो वाडोवंक शकना, आनी वर्साक एकूच आसता. $2 मेरेन भरल्यार कर आनी व्याजाचो $3 चड कर लागता (कलम 267(5)). $4अद्ययावत रिटर्न कॅल्क्युलेटर$5 पळयात.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'उशिराच्या माफी उपरांत रिटर्न: परतावो घेवपाचो आसल्यार वा लुकसाण फुडें व्हरपाचें आसल्यार, आनी खरी अडचण आसल्यार, तुमी उशिराची माफी (condonation) मागूं येता आनी मान्यताय मेळ्ळ्या उपरांतूच रिटर्न भरूं येता. रिटर्न फायलिंग मार्गदर्शनांत $1उशिराच्या माफी उपरांत फायलिंग$2 पळयात.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 मेरेन सुदारल्यार फी ना; ही कर वर्स सोंपल्या उपरांत णव म्हयन्यांची तारीक. उपरांत फी $2 (कलम 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 उपरांत, म्हळ्यार कर वर्स सोंपल्या उपरांत णव म्हयन्यांनी, सुदारिल्ल्या रिटर्नाचेर $2 फी लागता (कलम 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'सुदारिल्लो रिटर्न तुमी भरिल्ल्या रिटर्नाची जागा घेता: उत्पन्न, कपाती, TDS क्रेडिट वा तपशील. $1सुदारिल्लो रिटर्न तपासणी$2 पळयात.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'खंयचीय चूक मेळ्ळी जाल्यार सुदारिल्लो रिटर्न $1 मेरेन उगडो आसा. $2सुदारिल्लो रिटर्न तपासणी$3 पळयात.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'सुदारणेचो तेंप $1 दिसा सोंपलो. सुटिल्लें उत्पन्न मेळ्ळें जाल्यार अद्ययावत रिटर्न $2 मेरेन उगडो आसा.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'अद्ययावत रिटर्नाचो तेंप $1 मेरेन आशिल्लो. उपरांतूय खातें परत मुल्यांकन करूं शकता.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तारीक चुकल्यार उशिराचो रिटर्न $1 मेरेन उगडो आसा, $2 लेट फी (कलम 428(a)) आनी भरूंक नाशिल्ल्या कराचेर म्हयन्याक $3 व्याजा सयत (कलम 423).'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 उरिल्ल्या कराचेर व्याज: $4 मेरेन $3 म्हयन्यांचें $2, आनी $6 दिसा भरल्यार $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 मेरेन उगडो (भरिल्ल्या रिटर्ना उपरांत कदाचित $2 च्या दुसऱ्या दिसा सावनूच: पोर्टलार तपासात)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 मेरेन उगडो'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सावन बंद'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 च्या दुसऱ्या दिसा सावन'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 फी, सांगाताक व्याज'),
    ('^(₹[\\d,]+) fee$',
     '$1 फी'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 मेरेन फी ना'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 ते $2 चड कर'),
    ('^(\\d+%) more tax$',
     '$1 चड कर'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 ह्या तारखेक तपासलां. खंयचोय रिटर्न $2 दिसांभितर ई-व्हेरिफाय करात, ना जाल्यार तो भरूंक ना अशें मानतात. ही म्हायती, सल्लो न्हय: जाचें मुल्यांकन चालू आसा त्या वर्सा खातीर चार्टर्ड अकाउंटंटाक विचारात.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 च्या रिटर्ना खातीर म्हजे वाटो: $1'),
]
