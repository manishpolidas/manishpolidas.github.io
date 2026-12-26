"""mr page mr/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' लाख')

PAGE = dict(
    name='शेअर्स आणि म्युच्युअल फंडांवर NRI चा कर',
    title='भारतीय शेअर्स आणि म्युच्युअल फंडांवर NRI चा कर: कर, TDS आणि परतावा' + " | " + C.SITE_NAME,
    desc='NRI म्हणून भारतीय शेअर्स किंवा म्युच्युअल फंड विकले? अनिवासी म्हणून कर, मूळ सूट किंवा सवलत का नाही, आणि TDS चा परतावा किंवा उरलेला कर पाहा.',
    blurb='भारतीय शेअर्स आणि म्युच्युअल फंडांच्या नफ्यावर अनिवासीचा कर, नफ्यावर मूळ सूट मर्यादा आणि सवलत न देता, TDS शी जुळवून: तुमचा परतावा किंवा उरलेला कर.',
    h1='भारतीय शेअर्स आणि म्युच्युअल फंडांवर NRI चा कर: कर, TDS आणि परतावा',
    lede='वर्षभर तुम्ही अनिवासी (non-resident) होता आणि भारतीय शेअर्स किंवा म्युच्युअल फंडाची युनिट्स विकली असतील, तर प्रकारानुसार तुमचा नफा, इतर भारतीय उत्पन्न आणि TDS भरा. तुम्हाला अनिवासी म्हणून कर, तितकेच उत्पन्न असलेल्या निवासीचा कर, आणि परतावा मिळणार की कर बाकी आहे हे दिसेल.',
    small=('कर वर्ष {ty}, वर्षभर अनिवासी असलेली व्यक्ती, नफा आधीच रुपयांत काढलेला, आणि कर कराराची (treaty) कोणतीही सवलत नाही. अधिभार (surcharge) आणि 4% उपकर (cess) धरलेले आहेत. निवासीचा आकडा 60 वर्षांखालील निवासीचा आहे.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('अनिवासीसाठी कर कसा काढला जातो', [
            ('दर निवासीसारखेच: सूचीबद्ध शेअर्स आणि इक्विटी फंडांचा अल्पकालीन नफा {st} (कलम 196); दीर्घकालीन नफ्यावर वर्षाला {ex} पेक्षा जास्त भागावर {lt} (कलम 198); इतर दीर्घकालीन नफा {lt} (कलम 197); बाकी अल्पकालीन नफा स्लॅब दराने.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'नफ्यावर मूळ सूट नाही: कलम 196(2), 197(2) आणि 198(3) न वापरलेल्या मूळ सूट मर्यादेने हा नफा कमी करण्याची सोय फक्त “निवासी व्यक्ती किंवा हिंदू अविभक्त कुटुंब” यांना देतात.',
            'सवलत नाही: कलम 156 “भारतात निवासी असलेल्या व्यक्ती”साठी आहे, म्हणून अनिवासीला कोणत्याही करप्रणालीत ती मिळत नाही.',
            'मोठ्या उत्पन्नावर अधिभार (surcharge), या नफ्यावर कधीही 15% पेक्षा जास्त नाही, मग 4% आरोग्य आणि शिक्षण उपकर (cess).',
            'TDS करातून वजा होतो. तुमच्या करापेक्षा जास्त TDS कापला गेला तर जास्तीची रक्कम फक्त विवरणपत्र (ITR-2) भरल्यावरच परत मिळते.',
        ]),
        ('अनिवासीवरील TDS', [
            ('वित्त अधिनियम, 2026, पहिली अनुसूची, भाग II: कलम 196 च्या अल्पकालीन नफ्यावर {st}, दीर्घकालीन नफ्यावर {lt} (कलम 198 च्या नफ्यावर फक्त {ex} पेक्षा जास्त भागावर), NRO व्याजासारख्या इतर उत्पन्नावर {top}, आणि अधिभार व उपकर.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'प्रत्येक देणारा फक्त स्वतःच्या पेमेंटवर TDS काढतो, म्हणून Form 168 (जुना Form 26AS) मधील एकूण रक्कम तुमच्या वर्षभराच्या करापेक्षा वेगळी असू शकते.',
        ]),
        ('हे पान काय करत नाही', [
            'हे प्रत्येक नफा स्वतंत्रपणे काढत नाही: शेअर किंवा म्युच्युअल फंड कॅल्क्युलेटर, किंवा तुमच्या ब्रोकरचे स्टेटमेंट वापरा, आणि इथे एकूण रकमा भरा.',
            'हे नफा परकीय चलनात बदलत नाही. अनिवासीसाठी भारतीय कंपनीच्या शेअर्सवरील नफा, सूचीबद्ध इक्विटी शेअर्स सोडून, ज्या परकीय चलनात शेअर्स घेतले त्याच चलनात काढला जातो (कलम 72(6)). त्यासाठी एक कॅल्क्युलेटर येत आहे.',
            'हे कोणताही कर करार (treaty) लागू करत नाही; तुमच्या देशाशी असलेला करार काही नफ्यावरचा कर कमी करू शकतो.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'या वर्षासाठी तुमची करप्रणाली',
    'Non-residents can choose either. The new regime is the default':
        'अनिवासी कोणतीही निवडू शकतात. नवीन करप्रणाली आपोआप लागू होते',
    'Your gains in the year, after costs':
        'वर्षातील तुमचा नफा, खर्च वजा करून',
    'Short-term gains: listed shares and equity funds':
        'अल्पकालीन नफा: सूचीबद्ध शेअर्स आणि इक्विटी फंड',
    'Long-term gains: listed shares and equity funds':
        'दीर्घकालीन नफा: सूचीबद्ध शेअर्स आणि इक्विटी फंड',
    'Short-term gains taxed at slab rates':
        'स्लॅब दराने कर लागणारा अल्पकालीन नफा',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'तोटा वजा चिन्हासह भरा. नफ्याचे आकडे तुमच्या ब्रोकर किंवा फंड हाऊसच्या भांडवली नफा स्टेटमेंटमधून घ्या.',
    'Your other Indian income and TDS':
        'तुमचे इतर भारतीय उत्पन्न आणि TDS',
    'Other Indian income':
        'इतर भारतीय उत्पन्न',
    'TDS deducted in the year':
        'वर्षात कापलेला TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'संपूर्ण, Form 168 (जुना Form 26AS) किंवा तुमच्या AIS मधून',
    'Advance or self-assessment tax paid':
        'भरलेला आगाऊ कर किंवा स्व-मूल्यांकन कर',
    'Losses from earlier years':
        'मागील वर्षांचे तोटे',
    'Short-term loss brought forward':
        'पुढे आणलेला अल्पकालीन तोटा',
    'Long-term loss brought forward':
        'पुढे आणलेला दीर्घकालीन तोटा',
    'Enter your gains to see the tax and the refund.':
        'कर आणि परतावा पाहण्यासाठी तुमचा नफा भरा.',
    'Your tax and TDS':
        'तुमचा कर आणि TDS',
    'Work out the gain on each share sale':
        'प्रत्येक शेअर विक्रीचा नफा काढा',
    'Work out the gain on each fund redemption':
        'प्रत्येक फंड रिडेम्प्शनचा नफा काढा',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'परतावा किंवा उरलेला कर पाहण्यासाठी Form 168 (जुना Form 26AS) किंवा AIS मधून TDS भरा.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>तुमचा TDS तुमच्या कराइतकाच आहे</em>',
    'Your TDS covers your tax exactly':
        'तुमचा TDS तुमच्या कराइतकाच आहे',
    'Short-term gains, listed shares and equity funds':
        'अल्पकालीन नफा, सूचीबद्ध शेअर्स आणि इक्विटी फंड',
    'Short-term gains at slab rates':
        'स्लॅब दराचा अल्पकालीन नफा',
    'Long-term gains, listed shares and equity funds':
        'दीर्घकालीन नफा, सूचीबद्ध शेअर्स आणि इक्विटी फंड',
    'Of which tax-free':
        'त्यापैकी करमुक्त',
    'Tax as a non-resident':
        'अनिवासी म्हणून कर',
    'TDS and tax paid':
        'TDS आणि भरलेला कर',
    'Balance to pay':
        'भरायचा बाकी',
    'A resident with the same income would pay':
        'तितकेच उत्पन्न असलेला निवासी इतका कर भरेल',
    'TDS on these gains at the Part II rates (estimate)':
        'भाग II च्या दराने या नफ्यावर TDS (अंदाज)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'परतावा फक्त विवरणपत्रातूनच मिळतो: वर्षाचे ITR-2 भरा आणि सर्व TDS Form 168 (जुना Form 26AS) मध्ये दिसतो का ते तपासा.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'उरलेला कर विवरणपत्र भरण्याआधी स्व-मूल्यांकन कर म्हणून, किंवा वर्षादरम्यान आगाऊ कर म्हणून भरा: उशिरा भरलेल्या करावर व्याज लागू शकते.',
    'Losses set off':
        'तोटा समायोजन',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्पकालीन तोटा कोणत्याही नफ्यातून वजा होतो, दीर्घकालीन तोटा फक्त दीर्घकालीन नफ्यातून',
    'Other Indian income and short-term gains at slab rates':
        'इतर भारतीय उत्पन्न आणि स्लॅब दराचा अल्पकालीन नफा',
    'No rebate for a non-resident':
        'अनिवासीला सवलत नाही',
    'Tax-free long-term gains':
        'करमुक्त दीर्घकालीन नफा',
    'Tax at special rates':
        'विशेष दराने कर',
    'On a larger income, capped on these gains':
        'मोठ्या उत्पन्नावर, या नफ्यावर मर्यादेसह',
    'Health and education cess':
        'आरोग्य आणि शिक्षण उपकर (cess)',
    'On the tax and surcharge':
        'कर आणि अधिभारावर',
    'Less TDS and tax paid':
        'वजा: TDS आणि भरलेला कर',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'नफा तुम्ही भरता तसाच रुपयांत घेतला जातो. भारतीय कंपनीच्या शेअर्सवरील अनिवासीचा नफा, सूचीबद्ध इक्विटी शेअर्स सोडून, आधी ज्या परकीय चलनात ते घेतले त्यात काढला जातो (कलम 72(6)); त्यासाठी एक कॅल्क्युलेटर येत आहे.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 महिने किंवा कमी ठेवलेले, विक्रीवर STT भरलेला. कर $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 महिन्यांपेक्षा जास्त ठेवलेले, STT भरलेला. $3 पेक्षा जास्त भागावर $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'असूचीबद्ध शेअर्स, आणि इक्विटी फंडाशिवाय इतर फंड, $1 महिन्यांपेक्षा जास्त ठेवलेले. कर $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 महिने किंवा कमी ठेवलेले असूचीबद्ध शेअर्स, आणि $2 पासून घेतलेले डेट फंड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO व्याज, $1 वजावटीनंतरचे भाडे, लाभांश'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अनिवासी म्हणून तुमचा कर: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS चा परतावा मिळणार: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अजून भरायचा कर: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'अनिवासी म्हणून कर: $1. TDS आणि भरलेला कर: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'नफ्यावर मूळ सूट नाही: तितकेच उत्पन्न असलेल्या निवासीच्या या नफ्यातून $1 न वापरलेली मूळ सूट वजा झाली असती (कलम 196(2), 197(2) आणि 198(3) फक्त “निवासी व्यक्ती किंवा हिंदू अविभक्त कुटुंब” यांच्यासाठी आहेत).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'सवलत नाही: निवासीला कलम 156 नुसार $1 ची सवलत मिळाली असती, जी फक्त “भारतात निवासी असलेल्या व्यक्ती”साठी आहे.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भाग II च्या दराने ब्रोकर किंवा फंड हाऊस या नफ्यावर साधारणपणे सुमारे $1 TDS कापेल. प्रत्यक्षात किती कापला ते Form 168 (जुना Form 26AS) मध्ये दिसते.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'उरलेला तोटा: $1, विवरणपत्र देय तारखेपर्यंत भरल्यास पुढे नेता येतो.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'सूचीबद्ध शेअर्स आणि इक्विटी फंडांच्या दीर्घकालीन नफ्याचे पहिले $1 (कलम 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्पकालीन नफा $1, दीर्घकालीन $2, त्यांच्यावर मूळ सूट वजा न करता'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 साठी भारतीय शेअर्स आणि फंडांवर अनिवासी म्हणून माझा कर: $2. TDS आणि भरलेला कर: $3.'),
]
