"""Marathi page mr/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='बोनस आणि डिव्हिडंड स्ट्रिपिंग तपासणी',
    title='बोनस आणि डिव्हिडंड स्ट्रिपिंग: तुमचा तोटा दुर्लक्षित होईल का? (कलम 175), मराठीत' + " | " + C.SITE_NAME,
    desc='रेकॉर्ड तारखेच्या अगदी आधी शेअर किंवा युनिट घेऊन तोट्यात विकले? कलम 175 तोटा दुर्लक्षित करते का आणि बोनस युनिटला किती खर्च मिळतो ते पाहा.',
    blurb='रेकॉर्ड तारखेआधी घेतले, तोट्यात विकले? तोटा धरला जाईल का आणि बोनस युनिटचा खर्च पाहा.',
    h1='बोनस आणि डिव्हिडंड स्ट्रिपिंग तपासणी',
    lede='वर्ष संपण्याआधी तोटा बुक करताय? रेकॉर्ड तारखेच्या अगदी आधी घेतलेल्या आणि लगेच नंतर विकलेल्या शेअर किंवा युनिटचा तोटा दुर्लक्षित होऊ शकतो. तारखा आणि रकमा भरा आणि पाहा कलम 175 लागू होते का, तोट्याचा किती भाग दुर्लक्षित होतो, किती धरला जातो, आणि बोनस शेअर किंवा युनिटला किती खर्च मिळतो.',
    small='आयकर कायदा, 2025 च्या कलम 175(8) ते (10) नुसार, कर वर्ष 2026-27 किंवा नंतरच्या विक्रीसाठी. डिव्हिडंड किंवा उत्पन्न तुमच्यासाठी करमुक्त होते का, हे तुमचे उत्तर आहे; हे पान ते तपासत नाही.' + " " + SHORT,
    secs=[
        ('हिशोब कसा होतो', [
            'खरेदीची मुदत: रेकॉर्ड तारखेच्या {P} महिने आधीपासून रेकॉर्ड तारखेपर्यंत. विक्रीची मुदत: रेकॉर्ड तारखेपासून, डिव्हिडंड किंवा उत्पन्नात शेअर आणि इतर सिक्युरिटीसाठी {S} महिने, युनिटसाठी {U} महिने, आणि बोनसमध्ये {B} महिने. यापैकी कोणत्याही मुदतीबाहेर नियम लागू होत नाही आणि तुमचा तोटा धरला जातो.'.format(**_F),
            'डिव्हिडंड किंवा उत्पन्न: आयकर कायदा, 2025 चे कलम 175(8) तोटा तेव्हाच दुर्लक्षित करते जेव्हा ते डिव्हिडंड किंवा उत्पन्न तुमच्यासाठी करमुक्त होते, आणि फक्त त्या रकमेपर्यंत. उरलेला तोटा धरला जातो.',
            'बोनस: विक्रीच्या दिवशी तुमच्याकडे काही बोनस शेअर किंवा युनिट शिल्लक असतील, तर कलम 175(9) संपूर्ण तोटा दुर्लक्षित करते. कलम 175(10) हा तोटा त्या बोनस शेअर किंवा युनिटचा खर्च बनवते, म्हणून ते विकताना तो परत मिळतो.',
        ]),
        ('हे तपासा', [
            'रेकॉर्ड तारखेला किंवा एखाद्या मुदतीच्या शेवटच्या दिवशी केलेली खरेदी किंवा विक्री इथे मुदतीच्या आत धरली आहे; दिवस कसे मोजायचे हे कायदा सांगत नाही, म्हणून एका दिवसाचे अंतर शंका दूर करते. खर्च सर्व बोनस शेअर किंवा युनिटवर समान वाटला आहे.',
            'डिव्हिडंड आणि म्युच्युअल फंडाच्या उत्पन्नावर सहसा तुमच्या हातात कर लागतो; तेव्हा कलम 175(8) लागू होत नाही. 1 एप्रिल 2026 पूर्वीच्या विक्रीसाठी आयकर कायदा, 1961 च्या कलम 94(7) आणि (8) मध्ये असेच नियम होते.',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'तुम्ही काय घेतले आणि विकले',
    'What came on the record date?':
        'रेकॉर्ड तारखेला काय मिळाले?',
    'A dividend or income':
        'डिव्हिडंड किंवा उत्पन्न',
    'Bonus shares or units':
        'बोनस शेअर किंवा युनिट',
    'What did you buy?':
        'तुम्ही काय घेतले?',
    'Shares or other securities':
        'शेअर किंवा इतर सिक्युरिटी',
    'Units':
        'युनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'युनिट: म्युच्युअल फंड, REIT किंवा InvIT, किंवा AIF चे',
    'Date you bought':
        'खरेदीची तारीख',
    'Record date':
        'रेकॉर्ड तारीख',
    'The date the company or fund fixed for the dividend, income or bonus':
        'कंपनी किंवा फंडाने डिव्हिडंड, उत्पन्न किंवा बोनससाठी ठरवलेली तारीख',
    'Date you sold':
        'विक्रीची तारीख',
    'Leave it blank to see what happens if you sell today.':
        'रिकामे ठेवल्यास आज विकले तर काय होईल ते दिसेल.',
    'The amounts':
        'रकमा',
    'Loss on the sale':
        'विक्रीवरील तोटा',
    'What you paid for the shares or units you sold, minus what you got for them':
        'विकलेल्या शेअर किंवा युनिटसाठी तुम्ही दिलेल्या रकमेतून विक्रीत मिळालेली रक्कम वजा करून',
    'Dividend or income received on them':
        'त्यांच्यावर मिळालेला डिव्हिडंड किंवा उत्पन्न',
    'Dividend: what was paid on the shares or units you sold':
        'डिव्हिडंड: विकलेल्या शेअर किंवा युनिटवर जे मिळाले',
    'Was that dividend or income exempt from tax for you?':
        'तो डिव्हिडंड किंवा उत्पन्न तुमच्यासाठी करमुक्त होता का?',
    'No, it is taxed':
        'नाही, त्यावर कर लागतो',
    'Yes, it is exempt':
        'हो, करमुक्त आहे',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिव्हिडंड आणि म्युच्युअल फंडाचे उत्पन्न सहसा तुमच्या उत्पन्नात जोडले जाते आणि त्यावर कर लागतो',
    'Bonus shares or units you still hold on the sale day':
        'विक्रीच्या दिवशी तुमच्याकडे शिल्लक बोनस शेअर किंवा युनिट',
    'Bonus: how many of the free ones you kept':
        'बोनस: मोफत मिळालेल्यांपैकी किती तुम्ही ठेवले',
    'Enter the date you bought, the record date and the date you sold.':
        'खरेदीची तारीख, रेकॉर्ड तारीख आणि विक्रीची तारीख भरा.',
    'Is the loss ignored?':
        'तोटा दुर्लक्षित होतो का?',
    'Plan your tax-loss harvesting':
        'टॅक्स-लॉस हार्वेस्टिंगचे नियोजन करा',
    'Tax on your dividends':
        'तुमच्या डिव्हिडंडवरील कर',
    'The rules did not load. Reload the page.':
        'नियम लोड झाले नाहीत. पान पुन्हा उघडा.',
    'The sale date is before the date you bought.':
        'विक्रीची तारीख खरेदीच्या तारखेच्या आधीची आहे.',
    'The amount can’t be below zero.':
        'रक्कम शून्यापेक्षा कमी असू शकत नाही.',
    'Enter your loss on the sale.':
        'विक्रीवरील तुमचा तोटा भरा.',
    'No sale date entered, so today’s date is used.':
        'विक्रीची तारीख भरली नाही, म्हणून आजची तारीख घेतली आहे.',
    'You bought after the record date, so this record date does not touch the sale.':
        'तुम्ही रेकॉर्ड तारखेनंतर घेतले, म्हणून ही रेकॉर्ड तारीख या विक्रीला लागू होत नाही.',
    'You sold before the record date.':
        'तुम्ही रेकॉर्ड तारखेआधी विकले.',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिव्हिडंड किंवा उत्पन्नावर तुमच्या हातात कर लागतो, म्हणून कलम 175(8) लागू होत नाही.',
    'No dividend or income was received on these, so nothing is ignored.':
        'यांच्यावर कोणताही डिव्हिडंड किंवा उत्पन्न मिळाले नाही, म्हणून काहीही दुर्लक्षित होत नाही.',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'तुमच्याकडे आता एकही बोनस शेअर किंवा युनिट नाही, म्हणून कलम 175(9) लागू होत नाही.',
    'Exempt dividend or income':
        'करमुक्त डिव्हिडंड किंवा उत्पन्न',
    'Dividend or income (taxed)':
        'डिव्हिडंड किंवा उत्पन्न (करपात्र)',
    'Loss ignored':
        'दुर्लक्षित तोटा',
    'Loss you can still set off':
        'तुम्ही अजूनही समायोजित (set off) करू शकता असा तोटा',
    'Cost of the bonus shares or units you hold':
        'तुमच्याकडील बोनस शेअर किंवा युनिटचा खर्च',
    'Cost per bonus share or unit':
        'प्रत्येक बोनस शेअर किंवा युनिटचा खर्च',
    'Buying window':
        'खरेदीची मुदत',
    'Selling window':
        'विक्रीची मुदत',
    'Safe to sell from':
        'या तारखेपासून विकणे सुरक्षित',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'कलम 175(9) लागू होते: संपूर्ण तोटा दुर्लक्षित होतो आणि तुमच्या बोनस शेअर किंवा युनिटचा खर्च बनतो.',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'कलम 175(8) लागू होते: करमुक्त डिव्हिडंड किंवा उत्पन्नाच्या रकमेपर्यंत तोटा दुर्लक्षित होतो.',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'तोट्याचा फक्त करमुक्त डिव्हिडंड किंवा उत्पन्नापर्यंतचा भाग दुर्लक्षित होतो; उरलेला भांडवली तोटा म्हणून धरला जातो.',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'बोनस शेअर किंवा युनिट विकताना हा खर्च विक्री किमतीतून वजा होईल, म्हणून दुर्लक्षित तोटा तेव्हा परत मिळतो.',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'खर्च बोनस शेअर किंवा युनिटवर कसा वाटायचा हे कायदा सांगत नाही; इथे तो समान वाटला आहे.',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'रेकॉर्ड तारखेला, किंवा एखाद्या मुदतीच्या शेवटच्या दिवशी केलेली खरेदी किंवा विक्री इथे मुदतीच्या आत धरली आहे; दिवस कसे मोजायचे हे कायदा सांगत नाही.',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 रोजी घेतले, खरेदीच्या मुदतीआधी, जी $2 रोजी सुरू होते.'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 रोजी विकले, विक्रीच्या मुदतीनंतर, जी $2 रोजी संपते.'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'तुमचा तोटा धरला जातो: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'दुर्लक्षित तोटा: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'कर वर्ष $1 मध्ये हा तोटा बुक करून उपयोग नाही: तो दुर्लक्षित होतो. $2 पासूनची विक्री नियमाबाहेर आहे, कर वर्ष $3 मध्ये.'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 पासूनची विक्री नियमाबाहेर आहे आणि तरीही कर वर्ष $2 मध्येच येते.'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 पूर्वीच्या विक्रीसाठी आयकर कायदा, $2 च्या कलम 94(7) आणि (8) मध्ये असेच नियम होते.'),
    (r"^" + D + r" to " + D + r"$",
     '$1 ते $2'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'खरेदीची मुदत: $1 ते $2'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'विक्रीची मुदत: $1 ते $2'),
    (r"^Safe to sell from: " + D + r"$",
     'या तारखेपासून विकणे सुरक्षित: $1'),
]
