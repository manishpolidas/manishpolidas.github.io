"""mr page mr/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='सदोष रिटर्न (defective return) तपासणी',
    title='सदोष रिटर्न तपासणी: कलम 263(7) आणि नियम 166, तो कसा दुरुस्त करायचा' + " | " + C.SITE_NAME,
    desc='नियम 166 मधील चार दोषांपैकी कोणता तुमच्या रिटर्नला लागू होतो, तो कसा दुरुस्त करायचा, नोटिशीच्या उत्तराचे 15 दिवस आणि अवैध रिटर्नचा अर्थ.',
    blurb='सदोष रिटर्नची नोटीस आली? चार अटींपैकी कोणती लागू होते, ती कशी दुरुस्त करायची आणि कोणत्या तारखेपर्यंत ते पाहा.',
    h1='सदोष रिटर्न (defective return) तपासणी',
    lede='तुमचा आयकर रिटर्न सदोष असल्याची नोटीस आली आहे, किंवा ती टाळायची आहे? काही प्रश्नांची उत्तरे द्या. नियम 166 ची कोणती अट लागू होते, ती कशी दुरुस्त करायची, नोटिशीला उत्तर देण्याची शेवटची तारीख आणि दुरुस्त न केल्यास काय होते, हे दिसेल.',
    small='पंधरा दिवस नोटिशीच्या तारखेच्या दुसऱ्या दिवसापासून मोजले जातात, आणि सुट्टीच्या दिवशी येणारा शेवटचा दिवस पुढे ढकलला जात नाही. तुमची तारीख नोटीसच ठरवते. हे मार्गदर्शन आहे, तुमच्या रिटर्नवरचा निर्णय नाही. ' + SHORT,
    secs=[
        ('नियम 166 च्या चार अटी', [
            'आयकर नियम, 2026 च्या नियम 166(1) नुसार रिटर्न सदोष असतो जेव्हा: (a) तुम्हाला लागू असलेला एखादा भाग, अनुसूची किंवा स्तंभ रिकामा असतो, ज्यात प्रत्येक शीर्षाखालील उत्पन्न, एकूण ढोबळ उत्पन्न आणि एकूण उत्पन्न येते; (b) खात्यांचे टॅक्स ऑडिट आवश्यक असते (कलम 63, जुने 44AB) पण ऑडिट अहवाल रिटर्नआधी भरलेला नसतो; (c) अपडेटेड रिटर्नमध्ये (कलम 263(6)) कलम 267 नुसार भरलेल्या कराचा तपशील नसतो; (d) पुढे आणलेले MAT किंवा AMT क्रेडिट तुमच्या मागील रिटर्नमध्ये पुढे नेलेल्या आणि मंजूर क्रेडिटशी जुळत नाही.',
            'केंद्रीय प्रत्यक्ष कर मंडळ काही लोकांसाठी एखादी अट वगळू किंवा बदलू शकते (नियम 166(2)). हे पान अशा अधिसूचना तपासत नाही.',
        ]),
        ('कलम 263(7) काय सांगते', [
            'करनिर्धारण अधिकारी दोष कळवून तो दुरुस्त करण्यासाठी नोटिशीच्या तारखेपासून पंधरा दिवस देऊ शकतो, आणि अर्ज केल्यास अधिक वेळ (कलम 263(7)(a), जुने 139(9)). वेळेत दुरुस्त न झाल्यास रिटर्न अवैध मानला जातो, जणू भरलाच नाही (कलम 263(7)(b)). आमच्या समजुतीनुसार मग उशिरा किंवा न भरलेल्या रिटर्नचे व्याज (कलम 423, जुने 234A) लागू शकते आणि त्या रिटर्नमधील तोटा पुढे नेता येत नाही (कलम 121, जुने 80).',
            'उशिरा पण करनिर्धारणाआधी दुरुस्त केल्यास अधिकारी विलंब माफ करून रिटर्न वैध मानू शकतो (कलम 263(7)(c)). पोर्टलच्या e-Proceedings FAQ मध्ये नोटीस मिळाल्यापासून 15 दिवस असे लिहिले आहे; नोटिशीतली तारीख माना आणि लवकर उत्तर द्या.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'तुमचा रिटर्न',
    'Which return is it?':
        'हा कोणता रिटर्न आहे?',
    'Original, late or revised':
        'मूळ, उशिरा भरलेला किंवा सुधारित',
    'Updated return':
        'अपडेटेड रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अपडेटेड रिटर्न म्हणजे जादा कर भरून कलम 263(6) (जुने 139(8A)) नुसार भरलेला रिटर्न',
    'Is any part of the return that applies to you left blank?':
        'तुम्हाला लागू असलेला रिटर्नचा एखादा भाग रिकामा राहिला आहे का?',
    'Not sure':
        'खात्री नाही',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'एखादी अनुसूची, भाग, विवरण किंवा स्तंभ, ज्यात प्रत्येक शीर्षाखालील उत्पन्न, एकूण ढोबळ उत्पन्न आणि एकूण उत्पन्न येते',
    'Audit, tax paid and MAT credit':
        'ऑडिट, भरलेला कर आणि MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'तुमच्या खात्यांचे कलम 63 नुसार टॅक्स ऑडिट आवश्यक आहे का?',
    'Old section 44AB':
        'जुने कलम 44AB',
    'Was the audit report filed before the return?':
        'ऑडिट अहवाल रिटर्नआधी भरला होता का?',
    'Only if your accounts are audited':
        'फक्त तुमच्या खात्यांचे ऑडिट होत असेल तर',
    'Are the details of the tax you paid filled in?':
        'तुम्ही भरलेल्या कराचा तपशील रिटर्नमध्ये भरला आहे का?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'फक्त अपडेटेड रिटर्नसाठी: कलम 267 (जुने 140B) नुसार भरलेला कर, व्याज, शुल्क आणि जादा कर',
    'Do you claim MAT or AMT credit brought forward?':
        'तुम्ही मागील वर्षांचे MAT किंवा AMT क्रेडिट घेत आहात का?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'मागील वर्षांत भरलेला किमान पर्यायी कर (MAT) किंवा पर्यायी किमान कर (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'ते तुमच्या मागील रिटर्नमध्ये पुढे नेलेल्या आणि मंजूर क्रेडिटशी जुळते का?',
    'Only if you claim MAT or AMT credit':
        'फक्त तुम्ही MAT किंवा AMT क्रेडिट घेत असाल तर',
    'The defect notice':
        'दोषाची नोटीस',
    'Date of the defect notice':
        'दोषाच्या नोटिशीची तारीख',
    'Blank if you have not had one':
        'नोटीस आली नसेल तर रिकामे ठेवा',
    'Check as on':
        'या तारखेला तपासा',
    'Blank is today':
        'रिकामे ठेवल्यास आजची तारीख',
    'Answer the questions to see the result.':
        'निकाल पाहण्यासाठी प्रश्नांची उत्तरे द्या.',
    'Check the dates.':
        'तारखा तपासा.',
    'Parts left blank (rule 166(1)(a))':
        'रिकामे भाग (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ऑडिट अहवाल रिटर्ननंतर (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'अपडेटेड रिटर्नमध्ये भरलेल्या कराचा तपशील नाही (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT किंवा AMT क्रेडिट जुळत नाही (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्नचे रिकामे राहिलेले भाग',
    'Audit report not filed before the return':
        'ऑडिट अहवाल रिटर्नआधी भरलेला नाही',
    'Tax paid details missing in the updated return':
        'अपडेटेड रिटर्नमध्ये भरलेल्या कराचा तपशील नाही',
    'MAT or AMT credit does not match':
        'MAT किंवा AMT क्रेडिट जुळत नाही',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'फॉर्ममध्ये तुमच्या उत्पन्नासाठी दिसणारी प्रत्येक अनुसूची, भाग आणि स्तंभ भरा, प्रत्येक शीर्षाखालील उत्पन्न, एकूण ढोबळ उत्पन्न आणि एकूण उत्पन्नासह. मग दुरुस्त रिटर्न अपलोड करा.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'आधी तुमच्या चार्टर्ड अकाउंटंटकडून पोर्टलवर टॅक्स ऑडिट अहवाल भरून घ्या. मग दुरुस्त रिटर्न अपलोड करा, म्हणजे तो अहवालानंतर येईल.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अपडेटेड रिटर्नवर कर, व्याज, शुल्क आणि जादा कराचे प्रत्येक चलन भरा. हे अपडेटेड रिटर्न भरण्याआधीच भरावे लागतात (कलम 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'फक्त तुमच्या मागील रिटर्नमध्ये पुढे नेलेले आणि विभागाच्या कोणत्याही बदलानंतर मंजूर असलेले क्रेडिटच घ्या, आणि रक्कम दुरुस्त करा.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'खात्री नाही: फॉर्ममध्ये तुमच्या उत्पन्नासाठी दिसणारी प्रत्येक अनुसूची पाहा, आणि एकूण ढोबळ उत्पन्न व एकूण उत्पन्न भरले आहे का ते तपासा.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'खात्री नाही: तुम्ही घेत असलेले क्रेडिट मागील रिटर्नमध्ये पुढे नेलेल्या क्रेडिटशी जुळवा, विभागाच्या कोणत्याही बदलानंतर.',
    'Applies':
        'लागू',
    'Does not apply':
        'लागू नाही',
    'Not relevant':
        'संबंधित नाही',
    'Last date to fix (15 days, section 263(7)(a))':
        'दुरुस्तीची शेवटची तारीख (15 दिवस, कलम 263(7)(a))',
    'Days left':
        'उरलेले दिवस',
    'Days late':
        'उशिराचे दिवस',
    'If not fixed in time':
        'वेळेत दुरुस्त न केल्यास',
    'Invalid return':
        'अवैध रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'सुधारित रिटर्नची मुदत अजून असेल तर आत्ताच त्याने दुरुस्त करा, नाहीतर दोषाची नोटीस आल्यावर पंधरा दिवसांत (कलम 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न फक्त नियम 166(1) च्या चार अटींमुळेच सदोष ठरतो. खाली खूण केलेल्या तपासा.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'तरीही नोटीस आली तर त्यातील दोष वाचा आणि रिटर्नचा तो भाग तपासा: नियम 166(1) मध्ये फक्त याच चार अटी आहेत.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'वेळेत दोष दुरुस्त न झाल्यास रिटर्न अवैध मानला जातो, जणू तुम्ही भरलाच नाही (कलम 263(7)(b)). आमच्या समजुतीनुसार मग उशिरा किंवा न भरलेल्या रिटर्नचे व्याज लागू शकते (कलम 423), आणि त्या रिटर्नमधील तोटा पुढे नेता येत नाही (कलम 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पंधरा दिवसांनंतर पण करनिर्धारणाआधी दुरुस्त केल्यास करनिर्धारण अधिकारी विलंब माफ करू शकतो (कलम 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पंधरा दिवस नोटिशीच्या तारखेच्या दुसऱ्या दिवसापासून मोजले आहेत. पोर्टलचे FAQ ते नोटीस मिळाल्याच्या दिवसापासून मोजते: तुमच्या नोटिशीतली तारीख माना, आणि गरज असल्यास मुदत संपण्याआधी अधिक वेळ मागा.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'मंडळ काही लोकांसाठी एखादी अट वगळू किंवा बदलू शकते (नियम 166(2)). हे पान अशा अधिसूचना तपासत नाही.',
    'How to answer the notice':
        'नोटिशीला उत्तर कसे द्यायचे',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फायलिंग पोर्टलवर: Pending Actions, मग e-Proceedings, मग View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree निवडून दुरुस्त रिटर्न अपलोड करा, किंवा Disagree निवडून रिटर्न सदोष का नाही ते लिहा.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID जपून ठेवा, आणि दुरुस्त रिटर्न ई-व्हेरिफाय करा.',
    'Value':
        'मूल्य',
    'Notice explainer':
        'नोटीस समजून घ्या',
    'Revised return checker':
        'सुधारित रिटर्न तपासणी',
    'Tax audit checker':
        'टॅक्स ऑडिट तपासणी',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'तुमचा रिटर्न $1सदोष$2 दिसतो'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'तुमचा रिटर्न $3 कारणांनी $1सदोष$2 दिसतो'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'ज्या भागांबद्दल $1खात्री नाही$2, ते तपासा'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चारपैकी कोणतीही अट $1लागू नाही$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 पर्यंत दुरुस्त करा: ई-फायलिंग पोर्टलवर दुरुस्त रिटर्नसह नोटिशीला उत्तर द्या.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पंधरा दिवस $1 रोजी संपले. तरीही दुरुस्त करा: करनिर्धारणाआधी करनिर्धारण अधिकारी रिटर्न वैध मानू शकतो (कलम 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 दिवस'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
