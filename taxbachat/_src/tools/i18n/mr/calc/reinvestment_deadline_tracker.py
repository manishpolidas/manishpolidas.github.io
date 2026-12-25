"""Marathi page mr/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='पुनर्गुंतवणुकीच्या अंतिम तारखा',
    title='पुनर्गुंतवणुकीच्या अंतिम तारखा: कलम 82, 85, 86, मराठीत' + " | " + C.SITE_NAME,
    desc='घर, जमीन किंवा शेअर विकल्यानंतर नवे घर घेणे किंवा बांधणे, कलम 85 चे बाँड घेणे आणि कॅपिटल गेन्स अकाउंटमध्ये जमा करण्याच्या अंतिम तारखा, कॅलेंडर फाइलसह.',
    blurb='विक्रीनंतर घर घेणे किंवा बांधणे, बाँड घेणे आणि कॅपिटल गेन्स अकाउंटच्या अंतिम तारखा.',
    h1='दीर्घकालीन नफ्याच्या पुनर्गुंतवणुकीच्या अंतिम तारखा',
    lede='विक्रीची तारीख आणि आतापर्यंत काय केले ते टाका. तुम्हाला प्रत्येक अंतिम तारीख, कोणत्या पाळल्या, नवे घर किंवा बाँड किती काळ ठेवायचे, ठेव न वापरल्यास किती कर लागेल, आणि एक कॅलेंडर फाइल दिसेल.',
    small='दीर्घकालीन नफा असलेल्या व्यक्ती किंवा HUF साठी. तारखा तुम्ही टाकलेल्या विक्रीच्या तारखेपासून मोजल्या जातात. हे फक्त तारखा पाहते: सवलतीची रक्कम कॅपिटल गेन्स सवलत कॅल्क्युलेटरवर (इंग्रजी पान) काढली जाते. ' + SHORT,
    empty='तुमच्या अंतिम तारखा पाहण्यासाठी विक्रीची तारीख टाका.',
    secs=[
        ('अंतिम तारखा', [
            '<b>घर घ्या:</b> विक्रीच्या एक वर्ष आधीपासून दोन वर्षांनंतरपर्यंत. <b>घर बांधा:</b> विक्रीनंतर तीन वर्षांच्या आत (कलम 82, जुने 54; कलम 86, जुने 54F).',
            '<b>कलम 85 (जुने 54EC) चे बाँड:</b> जमीन किंवा इमारतीच्या विक्रीनंतर सहा महिन्यांच्या आत. कॅपिटल गेन्स अकाउंटमधील ठेवीने ही मुदत वाढत नाही.',
            '<b>कॅपिटल गेन्स अकाउंट स्कीम:</b> रिटर्न भरेपर्यंत घरावर खर्च न झालेली रक्कम रिटर्न भरण्यापूर्वी आणि त्याच्या अंतिम तारखेपर्यंत यात जमा करा, आणि ठेवीचा पुरावा रिटर्नसोबत द्या (कलम 82(2), 86(2)).',
            '<b>ठेवा:</b> नवे घर तीन वर्षे, बाँड पाच वर्षे. बाँडवर कर्ज घेणेही विक्री मानले जाते (कलम 85(4)).',
        ]),
        ('विसंबण्यापूर्वी', [
            'विक्रीनंतर एक वर्ष म्हणजे पुढच्या वर्षीची तीच तारीख; जिथे ती तारीख नसते तिथे महिन्याचा शेवटचा दिवस दाखवला जातो. अंतिम तारखेच्या बऱ्याच आधी काम करा.',
            'न वापरलेल्या ठेवीवर त्या कर वर्षी कर लागतो ज्या वर्षी विक्रीला तीन वर्षे पूर्ण होतात: घर विकले असल्यास उरलेल्या रकमेवर, इतर मालमत्तेत ती रक्कम नफ्याचा जितका भाग दर्शवते त्यावर (कलम 82(4), 86(4)). अंदाज या वर्षीच्या नव्या करप्रणालीच्या दरांनी आहे.',
            'कलम 86: विक्रीच्या दिवशी नव्या घराशिवाय तुमच्याकडे एकापेक्षा जास्त घर नसावे; दोन वर्षांत दुसरे घर घेतल्यास किंवा तीन वर्षांत बांधल्यास नफ्यावर पुन्हा कर लागतो.',
            'तुमच्या तारखा याच ब्राउझरमध्ये राहतात; कॅलेंडर फाइल याच डिव्हाइसवर तयार होते.',
        ]),
    ])

W = {}

E = {
    'The sale':
        'विक्री',
    'What you sold':
        'तुम्ही काय विकले',
    'A residential house':
        'राहते घर',
    'Land or a building, not a house':
        'जमीन किंवा इमारत, जी घर नाही',
    'Shares, gold or another long-term asset':
        'शेअर, सोने किंवा इतर दीर्घकालीन मालमत्ता',
    'Date of the sale':
        'विक्रीची तारीख',
    'The day the sale was registered':
        'ज्या दिवशी विक्रीची नोंदणी झाली',
    'Long-term capital gain':
        'दीर्घकालीन भांडवली नफा',
    'Optional. For the tax on an unused deposit':
        'ऐच्छिक. न वापरलेल्या ठेवीवरील करासाठी',
    'Net sale price':
        'निव्वळ विक्री किंमत',
    'The price less selling costs. Not needed for a house':
        'किंमतीतून विक्रीचा खर्च वजा करून. घरासाठी लागत नाही',
    'What you have done':
        'तुम्ही आतापर्यंत काय केले',
    'New house bought on':
        'नवे घर विकत घेतले',
    'Leave dates blank if not done yet':
        'जे अजून केले नाही त्याची तारीख रिकामी ठेवा',
    'New house built by':
        'नवे घर बांधून पूर्ण',
    'The day construction finished':
        'ज्या दिवशी बांधकाम पूर्ण झाले',
    'Section 85 bonds bought on':
        'कलम 85 चे बाँड घेतले',
    'Land or building sales only':
        'फक्त जमीन किंवा इमारतीच्या विक्रीवर',
    'Capital Gains Account Scheme':
        'कॅपिटल गेन्स अकाउंट स्कीम',
    'Your return’s due date':
        'तुमच्या रिटर्नची अंतिम तारीख',
    'Return filed on':
        'रिटर्न भरले',
    'Amount deposited':
        'जमा केलेली रक्कम',
    'Deposited on':
        'जमा केल्याची तारीख',
    'Spent from it so far':
        'त्यातून आतापर्यंत खर्च',
    'If you sold the new house or the bonds':
        'तुम्ही नवे घर किंवा बाँड विकले असल्यास',
    'New house sold on':
        'नवे घर विकले',
    'Bonds sold, redeemed or pledged on':
        'बाँड विकले, मोडले किंवा तारण ठेवले',
    'Other income in the year the deposit runs out':
        'ज्या वर्षी ठेवीची मुदत संपते त्या वर्षीचे इतर उत्पन्न',
    'For the tax estimate':
        'कराच्या अंदाजासाठी',
    'Work out how much is exempt':
        'किती रकमेवर सवलत मिळते ते पाहा',
    'What you keep from the sale':
        'विक्रीतून तुमच्या हातात किती येते',
    'Your last dates':
        'तुमच्या अंतिम तारखा',
    'Buy a new house (from a year before the sale)':
        'नवे घर घ्या (विक्रीच्या एक वर्ष आधीपासून)',
    'Build a new house':
        'नवे घर बांधा',
    'Buy section 85 bonds (old 54EC)':
        'कलम 85 चे बाँड घ्या (जुने 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'कॅपिटल गेन्स अकाउंट स्कीममध्ये जमा करा',
    'Use the deposit to buy a house':
        'जमा रकमेतून घर घ्या',
    'Use the deposit to build a house':
        'जमा रकमेतून घर बांधा',
    'Keep the new house until':
        'नवे घर या तारखेपर्यंत ठेवा',
    'Keep the bonds until':
        'बाँड या तारखेपर्यंत ठेवा',
    'Don’t buy another house before':
        'या तारखेपूर्वी दुसरे घर घेऊ नका',
    'Don’t build another house before':
        'या तारखेपूर्वी दुसरे घर बांधू नका',
    'Done in time':
        'वेळेत झाले',
    'Too early: doesn’t count':
        'खूप आधी: धरले जाणार नाही',
    'Too late: doesn’t count':
        'खूप उशिरा: धरले जाणार नाही',
    'Missed':
        'मुदत चुकली',
    'Last day today':
        'आज शेवटचा दिवस',
    'Not used':
        'वापरले नाही',
    'Used in full':
        'पूर्ण वापरले',
    'Lock-in over':
        'लॉक-इन संपले',
    'Sold too soon: the exempt gain is taxed':
        'खूप लवकर विकले: सवलत मिळालेल्या नफ्यावर कर लागेल',
    'Period over':
        'मुदत संपली',
    'Enter the date of the sale to start.':
        'सुरू करण्यासाठी विक्रीची तारीख टाका.',
    'No reinvestment dates still open':
        'पुनर्गुंतवणुकीची कोणतीही तारीख आता खुली नाही',
    'The table shows what was done in time and what was missed.':
        'काय वेळेत झाले आणि काय चुकले ते तक्त्यात दिसते.',
    'What to do':
        'काय करायचे',
    'Last date':
        'अंतिम तारीख',
    'Your date':
        'तुमची तारीख',
    'Status':
        'स्थिती',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'तुम्ही नवे घर तीन वर्षांच्या आत विकले. सवलत मिळालेला नफा त्याच्या खर्चातून वजा होतो (नफा जास्त असल्यास खर्च शून्य), म्हणून या विक्रीच्या नफ्यात त्यावर कर लागतो (कलम 82(1)).',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'तुम्ही नवे घर तीन वर्षांच्या आत विकले. जुन्या विक्रीचा जो नफा करमुक्त राहिला, त्यावर या विक्रीच्या वर्षी दीर्घकालीन भांडवली नफा म्हणून कर लागतो (कलम 86(7)).',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'तुम्ही पाच वर्षांच्या आत बाँड विकले, मोडले किंवा त्यांवर कर्ज घेतले. जो नफा करमुक्त राहिला, त्यावर त्याच वर्षी दीर्घकालीन भांडवली नफा म्हणून कर लागतो (कलम 85(3) आणि (4)).',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'ठेव अंतिम तारखेनंतर केली, म्हणून ती नव्या घराच्या खर्चात धरली जात नाही (कलम 82(2) किंवा 86(2)).',
    'Enter the date of the deposit to check it was made in time.':
        'ठेव वेळेत झाली का ते पाहण्यासाठी ठेवीची तारीख टाका.',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'न वापरलेल्या ठेवीवरील कर पाहण्यासाठी नफा आणि निव्वळ विक्री किंमत टाका.',
    'Deposit not yet used':
        'अजून न वापरलेली ठेव',
    'Taxed as long-term capital gain if left unused':
        'न वापरल्यास दीर्घकालीन भांडवली नफा म्हणून करपात्र',
    'Extra tax at this year’s rates (new regime)':
        'या वर्षाच्या दरांनी जादा कर (नवी करप्रणाली)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'तारखा तुम्ही टाकलेल्या विक्रीच्या तारखेपासून मोजल्या आहेत. अंतिम तारखेच्या बऱ्याच आधी काम करा.',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'कलम 82 (जुने 54): विक्रीच्या एक वर्ष आधीपासून दोन वर्षांनंतरपर्यंत घर घ्या, किंवा तीन वर्षांच्या आत बांधा.',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'कलम 86 (जुने 54F): घर विकल्यासारख्याच तारखा. विक्रीच्या दिवशी नव्या घराशिवाय तुमच्याकडे एकापेक्षा जास्त घर नसावे.',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'कलम 85 (जुने 54EC) चे बाँड: विक्रीच्या सहा महिन्यांच्या आत. कॅपिटल गेन्स अकाउंटमधील ठेवीने ही मुदत वाढत नाही.',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'हे पान फक्त तारखा पाहते. किती रकमेवर सवलत मिळते ते कॅपिटल गेन्स सवलत कॅल्क्युलेटरवर काढले जाते.',
    'Download calendar file (.ics)':
        'कॅलेंडर फाइल डाउनलोड करा (.ics)',
    'No dates are left to put in a calendar.':
        'कॅलेंडरमध्ये टाकण्यासाठी कोणतीही तारीख उरलेली नाही.',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'खुली: $1 दिवस बाकी'),
    (r"^Locked: (\d+) days? to go$",
     'ठेवून ठेवा: $1 दिवस बाकी'),
    (r"^Avoid: (\d+) days? to go$",
     'टाळा: $1 दिवस बाकी'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'पुढची अंतिम तारीख: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: $2 दिवस बाकी.'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: आज शेवटचा दिवस.'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'ठेवीचा जो भाग $1 रोजी न वापरलेला राहील, त्यावर कर वर्ष $2 मध्ये दीर्घकालीन भांडवली नफा म्हणून कर लागेल.'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: बहुतेक लोक'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: व्यवसायाचे उत्पन्न, ऑडिट नाही'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: हिशेबांचे ऑडिट होते'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ट्रान्सफर प्रायसिंग अहवाल'),
]
