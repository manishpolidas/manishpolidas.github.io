"""kok page kok/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='दोशी रिटर्न (defective return) तपासणी',
    title='दोशी रिटर्न तपासणी: कलम 263(7) आनी नियम 166, तो कसो सारको करचो' + " | " + C.SITE_NAME,
    desc='नियम 166 चे चार दोशां मदलो खंयचो तुमच्या रिटर्नाक लागू जाता, तो कसो सारको करचो, नोटिशीक जाप दिवपाक 15 दीस आनी अवैध रिटर्नाचो अर्थ.',
    blurb='दोशी रिटर्नाची नोटीस आयल्या? चार अटीं मदली खंयची लागू जाता, ती कशी सारकी करची आनी खंयच्या तारखे मेरेन तें पळयात.',
    h1='दोशी रिटर्न (defective return) तपासणी',
    lede='तुमचो आयकर रिटर्न दोशी आसा अशी नोटीस आयल्या, वा ती टाळपाची आसा? थोड्या प्रस्नांक जापो दियात. नियम 166 ची खंयची अट लागू जाता, ती कशी सारकी करची, नोटिशीक जाप दिवपाची निमणी तारीख आनी सारको करूंक ना जाल्यार कितें जाता, तें दिसतलें.',
    small='पंदरा दीस नोटिशीच्या तारखेच्या फाटल्या दिसा सावन मेजतात, आनी सुटयेच्या दिसा येवपी निमणो दीस फुडें धुकलायना. तुमची तारीख नोटीसूच थारायता. हें मार्गदर्शन, तुमच्या रिटर्नाचेर निर्णय न्हय. ' + SHORT,
    secs=[
        ('नियम 166 च्यो चार अटी', [
            'आयकर नियम, 2026 च्या नियम 166(1) प्रमाणें रिटर्न दोशी जेन्ना: (a) तुमकां लागू जावपी खंयचोय भाग, अनुसूची वा स्तंभ रितो आसता, दर शीर्षकाखाला उत्पन्न, एकूण ढोबळ उत्पन्न आनी एकूण उत्पन्न धरून; (b) खात्यांचें टॅक्स ऑडिट गरजेचें आसता (कलम 63, पोरनें 44AB) पूण ऑडिट अहवाल रिटर्नाआदीं भरूंक ना; (c) अपडेटेड रिटर्नांत (कलम 263(6)) कलम 267 खाला भरिल्ल्या कराचो तपशील ना; (d) फुडें हाडिल्लें MAT वा AMT क्रेडिट तुमच्या फाटल्या रिटर्नांत फुडें व्हेल्ल्या आनी मान्य क्रेडिटा कडेन जुळना.',
            'केंद्रीय प्रत्यक्ष कर मंडळ कांय लोकां खातीर एखादी अट काडूंक वा बदलूंक शकता (नियम 166(2)). हें पान अशीं अधिसूचना तपासना.',
        ]),
        ('कलम 263(7) कितें सांगता', [
            'कर निर्धारण अधिकारी दोश कळोवन तो सारको करपाक नोटिशीच्या तारखे सावन पंदरा दीस दिवंक शकता, आनी अर्ज केल्यार चड वेळ (कलम 263(7)(a), पोरनें 139(9)). वेळार सारको जाले ना जाल्यार रिटर्न अवैध मानतात, जसो भरूंकूच ना (कलम 263(7)(b)). आमच्या समजणे प्रमाणें तेन्ना उशीरा वा भरूंक नाशिल्ल्या रिटर्नाचें व्याज (कलम 423, पोरनें 234A) लागूं येता आनी त्या रिटर्नांतलो लुकसाण फुडें व्हरूंक मेळना (कलम 121, पोरनें 80).',
            'उशीरा पूण कर निर्धारणा आदीं सारको केल्यार अधिकारी उशीर माफ करून रिटर्न वैध मानूंक शकता (कलम 263(7)(c)). पोर्टलाच्या e-Proceedings FAQ त नोटीस मेळटा थावन 15 दीस बरयलां; नोटिशींतली तारीख माना आनी बेगीन जाप दियात.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'तुमचो रिटर्न',
    'Which return is it?':
        'हो खंयचो रिटर्न?',
    'Original, late or revised':
        'मूळ, उशीरा भरिल्लो वा सुदारिल्लो',
    'Updated return':
        'अपडेटेड रिटर्न',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'अपडेटेड रिटर्न म्हळ्यार चड कर भरून कलम 263(6) (पोरनें 139(8A)) खाला भरिल्लो रिटर्न',
    'Is any part of the return that applies to you left blank?':
        'तुमकां लागू जावपी रिटर्नाचो खंयचोय भाग रितो उरला?',
    'Not sure':
        'खात्री ना',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'खंयचीय अनुसूची, भाग, विवरण वा स्तंभ, दर शीर्षकाखाला उत्पन्न, एकूण ढोबळ उत्पन्न आनी एकूण उत्पन्न धरून',
    'Audit, tax paid and MAT credit':
        'ऑडिट, भरिल्लो कर आनी MAT क्रेडिट',
    'Do your accounts need a tax audit under section 63?':
        'तुमच्या खात्यांक कलम 63 खाला टॅक्स ऑडिट गरजेचें आसा?',
    'Old section 44AB':
        'पोरनें कलम 44AB',
    'Was the audit report filed before the return?':
        'ऑडिट अहवाल रिटर्नाआदीं भरिल्लो?',
    'Only if your accounts are audited':
        'फकत तुमच्या खात्यांचें ऑडिट जाता जाल्यार',
    'Are the details of the tax you paid filled in?':
        'तुमी भरिल्ल्या कराचो तपशील रिटर्नांत भरला?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'फकत अपडेटेड रिटर्नाखातीर: कलम 267 (पोरनें 140B) खाला भरिल्लो कर, व्याज, शुल्क आनी चड कर',
    'Do you claim MAT or AMT credit brought forward?':
        'तुमी फाटल्या वर्सांचें MAT वा AMT क्रेडिट घेतात?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'फाटल्या वर्सांनी भरिल्लो किमान पर्यायी कर (MAT) वा पर्यायी किमान कर (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'तें तुमच्या फाटल्या रिटर्नांत फुडें व्हेल्ल्या आनी मान्य क्रेडिटा कडेन जुळटा?',
    'Only if you claim MAT or AMT credit':
        'फकत तुमी MAT वा AMT क्रेडिट घेतात जाल्यार',
    'The defect notice':
        'दोशाची नोटीस',
    'Date of the defect notice':
        'दोशाच्या नोटिशीची तारीख',
    'Blank if you have not had one':
        'नोटीस आयल्या ना जाल्यार रितें दवरात',
    'Check as on':
        'ह्या तारखेक तपासात',
    'Blank is today':
        'रितें दवरल्यार आयची तारीख',
    'Answer the questions to see the result.':
        'निकाल पळोवपाक प्रस्नांक जापो दियात.',
    'Check the dates.':
        'तारखो तपासात.',
    'Parts left blank (rule 166(1)(a))':
        'रिते भाग (नियम 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'रिटर्ना उपरांत ऑडिट अहवाल (नियम 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'भरिल्ल्या कराच्या तपशिला बगर अपडेटेड रिटर्न (नियम 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT वा AMT क्रेडिट जुळना (नियम 166(1)(d))',
    'Parts of the return left blank':
        'रिटर्नाचे रिते उरिल्ले भाग',
    'Audit report not filed before the return':
        'ऑडिट अहवाल रिटर्नाआदीं भरूंक ना',
    'Tax paid details missing in the updated return':
        'अपडेटेड रिटर्नांत भरिल्ल्या कराचो तपशील ना',
    'MAT or AMT credit does not match':
        'MAT वा AMT क्रेडिट जुळना',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'फॉर्मांत तुमच्या उत्पन्ना खातीर दिसपी दर एक अनुसूची, भाग आनी स्तंभ भरात, दर शीर्षकाखाला उत्पन्न, एकूण ढोबळ उत्पन्न आनी एकूण उत्पन्न धरून. मागीर सुदारिल्लो रिटर्न अपलोड करात.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'पयलीं तुमच्या चार्टर्ड अकाउंटंटा कडल्यान पोर्टलार टॅक्स ऑडिट अहवाल भरून घेयात. मागीर सुदारिल्लो रिटर्न अपलोड करात, जाका लागून तो अहवाला उपरांत येतलो.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'अपडेटेड रिटर्नांत कर, व्याज, शुल्क आनी चड कराचें दर एक चलन भरात. हें अपडेटेड रिटर्न भरचे आदींच भरूंक जाय (कलम 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'फकत तुमच्या फाटल्या रिटर्नांत फुडें व्हेल्लें आनी खात्याच्या खंयच्याय बदला उपरांत मान्य आशिल्लें क्रेडिटूच घेयात, आनी रक्कम सारकी करात.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'खात्री ना: फॉर्मांत तुमच्या उत्पन्ना खातीर दिसपी दर एक अनुसूची पळयात, आनी एकूण ढोबळ उत्पन्न आनी एकूण उत्पन्न भरलां काय तें तपासात.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'खात्री ना: तुमी घेतात तें क्रेडिट फाटल्या रिटर्नांत फुडें व्हेल्ल्या क्रेडिटा कडेन जुळोवन पळयात, खात्याच्या खंयच्याय बदला उपरांत.',
    'Applies':
        'लागू जाता',
    'Does not apply':
        'लागू जायना',
    'Not relevant':
        'लागू ना',
    'Last date to fix (15 days, section 263(7)(a))':
        'सारको करपाची निमणी तारीख (15 दीस, कलम 263(7)(a))',
    'Days left':
        'उरिल्ले दीस',
    'Days late':
        'उशीराचे दीस',
    'If not fixed in time':
        'वेळार सारको जाले ना जाल्यार',
    'Invalid return':
        'अवैध रिटर्न',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'सुदारिल्ल्या रिटर्नाचो वेळ अजून आसा जाल्यार आतांच ताचे वरवीं सारको करात, नाजाल्यार दोशाची नोटीस आयल्या उपरांत पंदरा दिसांभितर (कलम 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'रिटर्न फकत नियम 166(1) च्या चार अटीं वरवींच दोशी जाता. सकयल खूण केल्ल्यो तपासात.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'तरी नोटीस आयल्या जाल्यार तातूंत बरयल्लो दोश वाचात आनी रिटर्नाचो तो भाग तपासात: नियम 166(1) त फकत ह्योच चार अटी आसात.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'वेळार दोश सारको जालो ना जाल्यार रिटर्न अवैध मानतात, जसो तुमी भरूंकूच ना (कलम 263(7)(b)). आमच्या समजणे प्रमाणें तेन्ना उशीरा वा भरूंक नाशिल्ल्या रिटर्नाचें व्याज लागूं येता (कलम 423), आनी त्या रिटर्नांतलो लुकसाण फुडें व्हरूंक मेळना (कलम 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'पंदरा दिसां उपरांत पूण कर निर्धारणा आदीं सारको केल्यार कर निर्धारण अधिकारी उशीर माफ करूंक शकता (कलम 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'पंदरा दीस नोटिशीच्या तारखेच्या फाटल्या दिसा सावन मेजल्यात. पोर्टलाचें FAQ ते नोटीस मेळिल्ल्या दिसा सावन मेजता: तुमच्या नोटिशींतली तारीख माना, आनी गरज आसल्यार वेळ सोंपचे आदीं चड वेळ मागात.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'मंडळ कांय लोकां खातीर एखादी अट काडूंक वा बदलूंक शकता (नियम 166(2)). हें पान अशीं अधिसूचना तपासना.',
    'How to answer the notice':
        'नोटिशीक जाप कशी दिवची',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ई-फायलिंग पोर्टलार: Pending Actions, मागीर e-Proceedings, मागीर View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree वेंचून सुदारिल्लो रिटर्न अपलोड करात, वा Disagree वेंचून रिटर्न दोशी कित्याक ना तें बरयात.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID सांबाळून दवरात, आनी सुदारिल्ल्या रिटर्नाचें ई-व्हेरिफिकेशन करात.',
    'Value':
        'मोल',
    'Notice explainer':
        'नोटीस समजून घेयात',
    'Revised return checker':
        'सुदारिल्लें रिटर्न तपासणी',
    'Tax audit checker':
        'टॅक्स ऑडिट तपासणी',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'तुमचो रिटर्न $1दोशी$2 दिसता'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'तुमचो रिटर्न $3 कारणांक लागून $1दोशी$2 दिसता'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'जांच्या विशीं $1खात्री ना$2 ते भाग तपासात'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'चार अटीं मदली एकूय अट $1लागू जायना$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 मेरेन सारको करात: ई-फायलिंग पोर्टलार सुदारिल्ल्या रिटर्ना वांगडा नोटिशीक जाप दियात.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'पंदरा दीस $1 दिसा सोंपले. तरी सारको करात: कर निर्धारणा आदीं कर निर्धारण अधिकारी रिटर्न वैध मानूंक शकता (कलम 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 दीस'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
