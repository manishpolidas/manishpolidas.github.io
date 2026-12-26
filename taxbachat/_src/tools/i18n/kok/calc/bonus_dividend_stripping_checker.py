"""Konkani page kok/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='बोनस आनी डिव्हिडंड स्ट्रिपिंग तपासणी',
    title='बोनस आनी डिव्हिडंड स्ट्रिपिंग: तुमचें लुकसाण धरचें ना? (कलम 175), कोंकणींत' + " | " + C.SITE_NAME,
    desc='रेकॉर्ड तारखेच्या बरोबर आदीं शेअर वा युनिट घेवन लुकसाणांत विकले? कलम 175 लुकसाण सोडटा काय आनी बोनस युनिटाक कितलो खर्च मेळटा तें पळयात.',
    blurb='रेकॉर्ड तारखेआदीं घेतलें, लुकसाणांत विकलें? लुकसाण धरतात काय आनी बोनस युनिटाचो खर्च पळयात.',
    h1='बोनस आनी डिव्हिडंड स्ट्रिपिंग तपासणी',
    lede='वर्स सोंपचे आदीं लुकसाण बुक करतात? रेकॉर्ड तारखेच्या बरोबर आदीं घेतिल्ल्या आनी उपरांत बेगीन विकिल्ल्या शेअर वा युनिटाचें लुकसाण सोडूं येता. तारखो आनी रकमो भरात आनी पळयात कलम 175 लागू जाता काय, लुकसाणाचो कितलो वांटो सोडटात, कितलो धरतात, आनी बोनस शेअर वा युनिटाक कितलो खर्च मेळटा.',
    small='उत्पन्न कर कायदो, 2025 च्या कलम 175(8) ते (10) प्रमाण, कर वर्स 2026-27 वा उपरांतच्या विक्रये खातीर. डिव्हिडंड वा उत्पन्न तुमचे खातीर करमुक्त आशिल्लें काय, हें तुमचें उत्तर; हें पान ताची तपासणी करिना.' + " " + SHORT,
    secs=[
        ('हिशोब कसो जाता', [
            'घेवपाची मुदत: रेकॉर्ड तारखेच्या {P} म्हयने आदीं सावन रेकॉर्ड तारखेमेरेन. विकपाची मुदत: रेकॉर्ड तारखेसावन, डिव्हिडंड वा उत्पन्नांत शेअर आनी हेर सिक्युरिटी खातीर {S} म्हयने, युनिटा खातीर {U} म्हयने, आनी बोनसांत {B} म्हयने मेरेन. खंयच्याय मुदती भायर नेम लागू जायना आनी तुमचें लुकसाण धरतात.'.format(**_F),
            'डिव्हिडंड वा उत्पन्न: उत्पन्न कर कायदो, 2025 च्या कलम 175(8) लुकसाण तेन्नाच सोडटा जेन्ना तें डिव्हिडंड वा उत्पन्न तुमचे खातीर करमुक्त आशिल्लें, आनी फकत त्या रकमेमेरेन. उरिल्लें लुकसाण धरतात.',
            'बोनस: विक्रयेच्या दिसा तुमचे कडेन थोडे बोनस शेअर वा युनिट उरल्यात जाल्यार कलम 175(9) पुराय लुकसाण सोडटा. कलम 175(10) हें लुकसाण त्या बोनस शेअर वा युनिटाचो खर्च करता, देखून ते विकतना तें परत मेळटा.',
        ]),
        ('हें पळोवन घेयात', [
            'रेकॉर्ड तारखेर वा खंयच्याय मुदतीच्या निमाण्या दिसा केल्ली खरेदी वा विक्री हांगा मुदती भितर धरल्या; दीस कशे मेजचे तें कायदो सांगना, देखून एका दिसाचें अंतर दुबाव पयस करता. खर्च सगळ्या बोनस शेअर वा युनिटांचेर सारको वांटला.',
            'डिव्हिडंड आनी म्युच्युअल फंडाच्या उत्पन्नाचेर सादारणपणान तुमच्या हातांत कर लागता; तेन्ना कलम 175(8) लागू जायना. 1 एप्रील 2026 आदल्या विक्रये खातीर उत्पन्न कर कायदो, 1961 च्या कलम 94(7) आनी (8) त अशेच नेम आशिल्ले.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'तुमी कितें घेतलें आनी विकलें',
    'What came on the record date?':
        'रेकॉर्ड तारखेर कितें मेळ्ळें?',
    'A dividend or income':
        'डिव्हिडंड वा उत्पन्न',
    'Bonus shares or units':
        'बोनस शेअर वा युनिट',
    'What did you buy?':
        'तुमी कितें घेतलें?',
    'Shares or other securities':
        'शेअर वा हेर सिक्युरिटी',
    'Units':
        'युनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'युनिट: म्युच्युअल फंड, REIT वा InvIT, वा AIF चे',
    'Date you bought':
        'घेतिल्ली तारीख',
    'Record date':
        'रेकॉर्ड तारीख',
    'The date the company or fund fixed for the dividend, income or bonus':
        'कंपनी वा फंडान डिव्हिडंड, उत्पन्न वा बोनसा खातीर थारायिल्ली तारीख',
    'Date you sold':
        'विकिल्ली तारीख',
    'Leave it blank to see what happens if you sell today.':
        'रिकामें दवरल्यार आयज विकल्यार कितें जातलें तें दिसतलें.',
    'The amounts':
        'रकमो',
    'Loss on the sale':
        'विक्रयेचेर लुकसाण',
    'What you paid for the shares or units you sold, minus what you got for them':
        'विकिल्ल्या शेअर वा युनिटां खातीर तुमी दिल्ल्या रकमेंतल्यान विक्रयेंत मेळिल्ली रक्कम वजा करून',
    'Dividend or income received on them':
        'तांचेर मेळिल्लें डिव्हिडंड वा उत्पन्न',
    'Dividend: what was paid on the shares or units you sold':
        'डिव्हिडंड: विकिल्ल्या शेअर वा युनिटांचेर जें दिलें',
    'Was that dividend or income exempt from tax for you?':
        'तें डिव्हिडंड वा उत्पन्न तुमचे खातीर करमुक्त आशिल्लें काय?',
    'No, it is taxed':
        'ना, ताचेर कर लागता',
    'Yes, it is exempt':
        'हय, करमुक्त',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिव्हिडंड आनी म्युच्युअल फंडाचें उत्पन्न सादारणपणान तुमच्या उत्पन्नांत जोडटात आनी ताचेर कर लागता',
    'Bonus shares or units you still hold on the sale day':
        'विक्रयेच्या दिसा तुमचे कडेन उरिल्ले बोनस शेअर वा युनिट',
    'Bonus: how many of the free ones you kept':
        'बोनस: फुकट मेळिल्ल्यां पयकी कितले तुमी दवरले',
    'Enter the date you bought, the record date and the date you sold.':
        'घेतिल्ली तारीख, रेकॉर्ड तारीख आनी विकिल्ली तारीख भरात.',
    'Is the loss ignored?':
        'लुकसाण सोडटात काय?',
    'Plan your tax-loss harvesting':
        'टॅक्स-लॉस हार्वेस्टिंगाची येवजण करात',
    'Tax on your dividends':
        'तुमच्या डिव्हिडंडाचेर कर',
    'The rules did not load. Reload the page.':
        'नेम लोड जाले नात. पान परत उगडात.',
    'The sale date is before the date you bought.':
        'विकिल्ली तारीख घेतिल्ल्या तारखे आदली.',
    'The amount can’t be below zero.':
        'रक्कम शुन्या परस उणी जावंक शकना.',
    'Enter your loss on the sale.':
        'विक्रयेचेर तुमचें लुकसाण भरात.',
    'No sale date entered, so today’s date is used.':
        'विकिल्ली तारीख भरूंक ना, देखून आयची तारीख घेतल्या.',
    'You bought after the record date, so this record date does not touch the sale.':
        'तुमी रेकॉर्ड तारखे उपरांत घेतलें, देखून ही रेकॉर्ड तारीख ह्या विक्रयेक लागना.',
    'You sold before the record date.':
        'तुमी रेकॉर्ड तारखे आदीं विकलें.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिव्हिडंड वा उत्पन्नाचेर तुमच्या हातांत कर लागता, देखून कलम 175(8) लागू जायना.',
    'No dividend or income was received on these, so nothing is ignored.':
        'हांचेर खंयचेंच डिव्हिडंड वा उत्पन्न मेळूंक ना, देखून कांयच सोडना.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'तुमचे कडेन आतां एकूय बोनस शेअर वा युनिट ना, देखून कलम 175(9) लागू जायना.',
    'Exempt dividend or income':
        'करमुक्त डिव्हिडंड वा उत्पन्न',
    'Dividend or income (taxed)':
        'डिव्हिडंड वा उत्पन्न (करपात्र)',
    'Loss ignored':
        'सोडिल्लें लुकसाण',
    'Loss you can still set off':
        'तुमी अजून समायोजीत (set off) करूंक शकतात तें लुकसाण',
    'Cost of the bonus shares or units you hold':
        'तुमचे कडेन आशिल्ल्या बोनस शेअर वा युनिटांचो खर्च',
    'Cost per bonus share or unit':
        'दर एका बोनस शेअर वा युनिटाचो खर्च',
    'Buying window':
        'घेवपाची मुदत',
    'Selling window':
        'विकपाची मुदत',
    'Safe to sell from':
        'ह्या तारखेसावन विकप सुरक्षीत',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'कलम 175(9) लागू जाता: पुराय लुकसाण सोडटात आनी तें तुमच्या बोनस शेअर वा युनिटांचो खर्च जाता.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'कलम 175(8) लागू जाता: करमुक्त डिव्हिडंड वा उत्पन्नाच्या रकमेमेरेन लुकसाण सोडटात.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'लुकसाणाचो फकत करमुक्त डिव्हिडंड वा उत्पन्नामेरेनचो वांटो सोडटात; उरिल्लें भांडवली लुकसाण म्हूण धरतात.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'बोनस शेअर वा युनिट विकतना हो खर्च विक्रयेच्या मोलांतल्यान वजा जातलो, देखून सोडिल्लें लुकसाण तेन्ना परत मेळटा.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'खर्च बोनस शेअर वा युनिटांचेर कसो वांटचो तें कायदो सांगना; हांगा तो सारको वांटला.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'रेकॉर्ड तारखेर, वा खंयच्याय मुदतीच्या निमाण्या दिसा केल्ली खरेदी वा विक्री हांगा मुदती भितर धरल्या; दीस कशे मेजचे तें कायदो सांगना.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 दिसा घेतलें, घेवपाच्या मुदती आदीं, जी $2 दिसा सुरू जाता.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 दिसा विकलें, विकपाच्या मुदती उपरांत, जी $2 दिसा सोंपता.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'तुमचें लुकसाण धरतात: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'सोडिल्लें लुकसाण: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'कर वर्स $1 त हें लुकसाण बुक करून फायदो ना: तें सोडटात. $2 सावन विक्री नेमा भायर, कर वर्स $3 त.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 सावन विक्री नेमा भायर आनी तरी कर वर्स $2 तच येता.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 आदल्या विक्रये खातीर उत्पन्न कर कायदो, $2 च्या कलम 94(7) आनी (8) त अशेच नेम आशिल्ले.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 ते $2'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'घेवपाची मुदत: $1 ते $2'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'विकपाची मुदत: $1 ते $2'),
    (r"^Safe to sell from: " + D + r"$",
     'ह्या तारखेसावन विकप सुरक्षीत: $1'),
]
