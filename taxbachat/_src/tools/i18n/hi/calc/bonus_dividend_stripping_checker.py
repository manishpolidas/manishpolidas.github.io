"""Hindi page hi/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='बोनस और डिविडेंड स्ट्रिपिंग जाँच',
    title='बोनस और डिविडेंड स्ट्रिपिंग: क्या आपका घाटा नज़रअंदाज़ होगा? (धारा 175), हिन्दी में' + " | " + C.SITE_NAME,
    desc='रिकॉर्ड तारीख से ठीक पहले शेयर या यूनिट खरीदे और घाटे में बेचे? देखें क्या धारा 175 घाटा नज़रअंदाज़ करती है और बोनस यूनिट को कितनी लागत मिलती है।',
    blurb='रिकॉर्ड तारीख से पहले खरीदा, घाटे में बेचा? देखें घाटा गिना जाएगा या नहीं, और बोनस यूनिट की लागत।',
    h1='बोनस और डिविडेंड स्ट्रिपिंग जाँच',
    lede='साल ख़त्म होने से पहले घाटा बुक कर रहे हैं? रिकॉर्ड तारीख से ठीक पहले खरीदे और उसके जल्द बाद बेचे गए शेयर या यूनिट का घाटा नज़रअंदाज़ हो सकता है। तारीखें और रकम डालें और देखें कि धारा 175 लागू होती है या नहीं, घाटे का कितना हिस्सा नज़रअंदाज़ होता है, कितना गिना जाता है, और बोनस शेयर या यूनिट को कितनी लागत मिलती है।',
    small='आयकर अधिनियम, 2025 की धारा 175(8) से (10) के अनुसार, कर वर्ष 2026-27 या उसके बाद की बिक्री के लिए। डिविडेंड या आय आपके लिए कर-मुक्त थी या नहीं, यह आपका जवाब है; यह पेज इसकी जाँच नहीं करता।' + " " + SHORT,
    secs=[
        ('हिसाब कैसे होता है', [
            'खरीद की अवधि: रिकॉर्ड तारीख से {P} महीने पहले से रिकॉर्ड तारीख तक। बिक्री की अवधि: रिकॉर्ड तारीख से, डिविडेंड या आय में शेयर और दूसरी प्रतिभूतियों के लिए {S} महीने तक, यूनिट के लिए {U} महीने तक, और बोनस में {B} महीने तक। इनमें से किसी भी अवधि के बाहर नियम लागू नहीं होता और आपका घाटा गिना जाता है।'.format(**_F),
            'डिविडेंड या आय: आयकर अधिनियम, 2025 की धारा 175(8) घाटे को तभी नज़रअंदाज़ करती है जब वह डिविडेंड या आय आपके लिए कर-मुक्त थी, और सिर्फ़ उसकी रकम तक। बाकी घाटा गिना जाता है।',
            'बोनस: अगर बिक्री के दिन आपके पास कुछ बोनस शेयर या यूनिट बचे हैं, तो धारा 175(9) पूरा घाटा नज़रअंदाज़ करती है। धारा 175(10) इस घाटे को उन बोनस शेयर या यूनिट की लागत बना देती है, इसलिए उन्हें बेचते समय यह वापस मिलता है।',
        ]),
        ('ध्यान रखें', [
            'रिकॉर्ड तारीख पर या किसी अवधि के आख़िरी दिन की खरीद या बिक्री यहाँ अवधि के अंदर गिनी गई है; अधिनियम यह नहीं बताता कि दिन कैसे गिने जाएँ, इसलिए एक दिन का फ़ासला शक दूर करता है। लागत सभी बोनस शेयर या यूनिट पर बराबर बाँटी गई है।',
            'डिविडेंड और म्यूचुअल फ़ंड की आय पर आमतौर पर आपके हाथ में कर लगता है; तब धारा 175(8) लागू नहीं होती। 1 अप्रैल 2026 से पहले की बिक्री के लिए आयकर अधिनियम, 1961 की धारा 94(7) और (8) में मिलते-जुलते नियम थे।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'आपने क्या खरीदा और बेचा',
    'What came on the record date?':
        'रिकॉर्ड तारीख पर क्या मिला?',
    'A dividend or income':
        'डिविडेंड या आय',
    'Bonus shares or units':
        'बोनस शेयर या यूनिट',
    'What did you buy?':
        'आपने क्या खरीदा?',
    'Shares or other securities':
        'शेयर या दूसरी प्रतिभूतियाँ',
    'Units':
        'यूनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'यूनिट: म्यूचुअल फ़ंड, REIT या InvIT, या AIF की',
    'Date you bought':
        'खरीदने की तारीख',
    'Record date':
        'रिकॉर्ड तारीख',
    'The date the company or fund fixed for the dividend, income or bonus':
        'वह तारीख जो कंपनी या फ़ंड ने डिविडेंड, आय या बोनस के लिए तय की',
    'Date you sold':
        'बेचने की तारीख',
    'Leave it blank to see what happens if you sell today.':
        'ख़ाली छोड़ें तो दिखेगा कि आज बेचें तो क्या होगा।',
    'The amounts':
        'रकम',
    'Loss on the sale':
        'बिक्री पर घाटा',
    'What you paid for the shares or units you sold, minus what you got for them':
        'बेचे गए शेयर या यूनिट के लिए आपने जो चुकाया, उसमें से बिक्री पर मिली रकम घटाकर',
    'Dividend or income received on them':
        'उन पर मिला डिविडेंड या आय',
    'Dividend: what was paid on the shares or units you sold':
        'डिविडेंड: बेचे गए शेयर या यूनिट पर जो मिला',
    'Was that dividend or income exempt from tax for you?':
        'क्या वह डिविडेंड या आय आपके लिए कर-मुक्त थी?',
    'No, it is taxed':
        'नहीं, उस पर कर लगता है',
    'Yes, it is exempt':
        'हाँ, कर-मुक्त है',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिविडेंड और म्यूचुअल फ़ंड की आय आमतौर पर आपकी आय में जुड़ती है और उस पर कर लगता है',
    'Bonus shares or units you still hold on the sale day':
        'बिक्री के दिन आपके पास बचे बोनस शेयर या यूनिट',
    'Bonus: how many of the free ones you kept':
        'बोनस: मुफ़्त मिले शेयर या यूनिट में से कितने आपने रखे',
    'Enter the date you bought, the record date and the date you sold.':
        'खरीदने की तारीख, रिकॉर्ड तारीख और बेचने की तारीख डालें।',
    'Is the loss ignored?':
        'क्या घाटा नज़रअंदाज़ होता है?',
    'Plan your tax-loss harvesting':
        'टैक्स-लॉस हार्वेस्टिंग की योजना बनाएँ',
    'Tax on your dividends':
        'आपके डिविडेंड पर कर',
    'The rules did not load. Reload the page.':
        'नियम लोड नहीं हुए। पेज दोबारा खोलें।',
    'The sale date is before the date you bought.':
        'बेचने की तारीख खरीदने की तारीख से पहले की है।',
    'The amount can’t be below zero.':
        'रकम शून्य से कम नहीं हो सकती।',
    'Enter your loss on the sale.':
        'बिक्री पर अपना घाटा डालें।',
    'No sale date entered, so today’s date is used.':
        'बेचने की तारीख नहीं डाली, इसलिए आज की तारीख ली गई है।',
    'You bought after the record date, so this record date does not touch the sale.':
        'आपने रिकॉर्ड तारीख के बाद खरीदा, इसलिए यह रिकॉर्ड तारीख इस बिक्री पर असर नहीं डालती।',
    'You sold before the record date.':
        'आपने रिकॉर्ड तारीख से पहले बेचा।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिविडेंड या आय पर आपके हाथ में कर लगता है, इसलिए धारा 175(8) लागू नहीं होती।',
    'No dividend or income was received on these, so nothing is ignored.':
        'इन पर कोई डिविडेंड या आय नहीं मिली, इसलिए कुछ भी नज़रअंदाज़ नहीं होता।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'आपके पास अब कोई बोनस शेयर या यूनिट नहीं बचा, इसलिए धारा 175(9) लागू नहीं होती।',
    'Exempt dividend or income':
        'कर-मुक्त डिविडेंड या आय',
    'Dividend or income (taxed)':
        'डिविडेंड या आय (कर योग्य)',
    'Loss ignored':
        'नज़रअंदाज़ घाटा',
    'Loss you can still set off':
        'घाटा जिसे आप अब भी समायोजित (set off) कर सकते हैं',
    'Cost of the bonus shares or units you hold':
        'आपके बोनस शेयर या यूनिट की लागत',
    'Cost per bonus share or unit':
        'हर बोनस शेयर या यूनिट की लागत',
    'Buying window':
        'खरीद की अवधि',
    'Selling window':
        'बिक्री की अवधि',
    'Safe to sell from':
        'इस तारीख से बेचना सुरक्षित',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'धारा 175(9) लागू होती है: पूरा घाटा नज़रअंदाज़ होता है और आपके बोनस शेयर या यूनिट की लागत बन जाता है।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'धारा 175(8) लागू होती है: कर-मुक्त डिविडेंड या आय की रकम तक घाटा नज़रअंदाज़ होता है।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'घाटे का सिर्फ़ वह हिस्सा नज़रअंदाज़ होता है जो कर-मुक्त डिविडेंड या आय तक है; बाकी पूँजीगत घाटे के रूप में गिना जाता है।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'जब आप बोनस शेयर या यूनिट बेचेंगे, यह लागत बिक्री मूल्य से घटेगी, इसलिए नज़रअंदाज़ घाटा तब वापस मिलता है।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'अधिनियम यह नहीं बताता कि लागत बोनस शेयर या यूनिट पर कैसे बाँटी जाए; यहाँ इसे बराबर बाँटा गया है।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'रिकॉर्ड तारीख पर, या किसी अवधि के आख़िरी दिन की खरीद या बिक्री यहाँ अवधि के अंदर गिनी गई है; अधिनियम यह नहीं बताता कि दिन कैसे गिने जाएँ।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 को खरीदा, खरीद की अवधि से पहले, जो $2 से शुरू होती है।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 को बेचा, बिक्री की अवधि के बाद, जो $2 को ख़त्म होती है।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'आपका घाटा गिना जाता है: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'नज़रअंदाज़ घाटा: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'कर वर्ष $1 में यह घाटा बुक करने से काम नहीं बनता: यह नज़रअंदाज़ होता है। $2 से बिक्री नियम के बाहर है, कर वर्ष $3 में।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 से बिक्री नियम के बाहर है और फिर भी कर वर्ष $2 में आती है।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 से पहले की बिक्री के लिए आयकर अधिनियम, $2 की धारा 94(7) और (8) में मिलते-जुलते नियम थे।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 से $2 तक'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'खरीद की अवधि: $1 से $2 तक'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'बिक्री की अवधि: $1 से $2 तक'),
    (r"^Safe to sell from: " + D + r"$",
     'इस तारीख से बेचना सुरक्षित: $1'),
]
