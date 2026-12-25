"""Hindi page hi/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='दोबारा निवेश की तारीख़ें',
    title='दोबारा निवेश की अंतिम तारीख़ें: धारा 82, 85, 86, हिन्दी में' + " | " + C.SITE_NAME,
    desc='मकान, ज़मीन या शेयर बेचने के बाद नया मकान ख़रीदने या बनवाने, धारा 85 के बॉन्ड लेने और कैपिटल गेन्स अकाउंट में जमा करने की अंतिम तारीख़ें, कैलेंडर फ़ाइल के साथ।',
    blurb='बिक्री के बाद मकान ख़रीदने या बनवाने, बॉन्ड लेने और कैपिटल गेन्स अकाउंट की अंतिम तारीख़ें।',
    h1='दीर्घकालिक लाभ को दोबारा निवेश करने की अंतिम तारीख़ें',
    lede='बिक्री की तारीख़ और अब तक क्या किया, यह डालें। आपको हर अंतिम तारीख़ दिखेगी, कौन-सी पूरी हुई, नया मकान या बॉन्ड कब तक रखने हैं, जमा इस्तेमाल न हुआ तो कितना कर लगेगा, और एक कैलेंडर फ़ाइल।',
    small='दीर्घकालिक लाभ वाले व्यक्ति या HUF के लिए। तारीख़ें आपकी डाली बिक्री की तारीख़ से गिनी जाती हैं। यह सिर्फ़ तारीख़ें देखता है: छूट की रकम कैपिटल गेन्स छूट कैलकुलेटर (अंग्रेज़ी पन्ना) पर निकलती है। ' + SHORT,
    empty='अपनी अंतिम तारीख़ें देखने के लिए बिक्री की तारीख़ डालें।',
    secs=[
        ('अंतिम तारीख़ें', [
            '<b>मकान ख़रीदें:</b> बिक्री से एक साल पहले से दो साल बाद तक। <b>मकान बनवाएँ:</b> बिक्री के तीन साल के भीतर (धारा 82, पुरानी 54; धारा 86, पुरानी 54F)।',
            '<b>धारा 85 (पुरानी 54EC) के बॉन्ड:</b> ज़मीन या इमारत की बिक्री के छह महीने के भीतर। कैपिटल गेन्स अकाउंट में जमा से यह समय नहीं बढ़ता।',
            '<b>कैपिटल गेन्स अकाउंट स्कीम:</b> रिटर्न भरने तक जो रकम मकान पर ख़र्च न हुई हो, वह रिटर्न भरने से पहले और उसकी अंतिम तारीख़ तक इसमें जमा करें, और जमा का सबूत रिटर्न के साथ दें (धारा 82(2), 86(2))।',
            '<b>रखें:</b> नया मकान तीन साल, बॉन्ड पाँच साल। बॉन्ड पर क़र्ज़ लेना भी बिक्री माना जाता है (धारा 85(4))।',
        ]),
        ('भरोसा करने से पहले', [
            'बिक्री के एक साल बाद का मतलब अगले साल की वही तारीख़; जहाँ वह तारीख़ नहीं होती, वहाँ महीने का आख़िरी दिन दिखाया जाता है। अंतिम तारीख़ से काफ़ी पहले काम कर लें।',
            'बिना इस्तेमाल हुई जमा रकम पर उस कर वर्ष में कर लगता है जिसमें बिक्री के तीन साल पूरे होते हैं: मकान बेचा हो तो बची रकम पर, दूसरी संपत्ति पर लाभ के उतने हिस्से पर जितना वह रकम दर्शाती है (धारा 82(4), 86(4))। अनुमान इस साल की नई व्यवस्था की दरों पर है।',
            'धारा 86: बिक्री के दिन नए मकान के अलावा एक से ज़्यादा मकान आपके पास नहीं होना चाहिए; दो साल के भीतर दूसरा मकान ख़रीदने या तीन साल के भीतर बनवाने पर लाभ पर फिर कर लगता है।',
            'आपकी तारीख़ें इसी ब्राउज़र में रहती हैं; कैलेंडर फ़ाइल इसी डिवाइस पर बनती है।',
        ]),
    ])

W = {}

E = {
    'The sale':
        'बिक्री',
    'What you sold':
        'आपने क्या बेचा',
    'A residential house':
        'रहने का मकान',
    'Land or a building, not a house':
        'ज़मीन या इमारत, जो मकान नहीं',
    'Shares, gold or another long-term asset':
        'शेयर, सोना या कोई और दीर्घकालिक संपत्ति',
    'Date of the sale':
        'बिक्री की तारीख़',
    'The day the sale was registered':
        'जिस दिन बिक्री की रजिस्ट्री हुई',
    'Long-term capital gain':
        'दीर्घकालिक पूँजीगत लाभ',
    'Optional. For the tax on an unused deposit':
        'वैकल्पिक। बिना इस्तेमाल हुए जमा पर कर के लिए',
    'Net sale price':
        'शुद्ध बिक्री मूल्य',
    'The price less selling costs. Not needed for a house':
        'कीमत में से बिक्री के ख़र्च घटाकर। मकान के लिए ज़रूरी नहीं',
    'What you have done':
        'आपने अब तक क्या किया',
    'New house bought on':
        'नया मकान ख़रीदा',
    'Leave dates blank if not done yet':
        'जो अभी नहीं किया, उसकी तारीख़ ख़ाली छोड़ें',
    'New house built by':
        'नया मकान बनकर तैयार',
    'The day construction finished':
        'जिस दिन निर्माण पूरा हुआ',
    'Section 85 bonds bought on':
        'धारा 85 के बॉन्ड ख़रीदे',
    'Land or building sales only':
        'सिर्फ़ ज़मीन या इमारत की बिक्री पर',
    'Capital Gains Account Scheme':
        'कैपिटल गेन्स अकाउंट स्कीम',
    'Your return’s due date':
        'आपके रिटर्न की अंतिम तारीख़',
    'Return filed on':
        'रिटर्न भरा',
    'Amount deposited':
        'जमा की गई रकम',
    'Deposited on':
        'जमा करने की तारीख़',
    'Spent from it so far':
        'उसमें से अब तक ख़र्च',
    'If you sold the new house or the bonds':
        'अगर आपने नया मकान या बॉन्ड बेच दिए',
    'New house sold on':
        'नया मकान बेचा',
    'Bonds sold, redeemed or pledged on':
        'बॉन्ड बेचे, भुनाए या गिरवी रखे',
    'Other income in the year the deposit runs out':
        'जिस साल जमा की अवधि ख़त्म होती है, उस साल की बाक़ी आय',
    'For the tax estimate':
        'कर के अनुमान के लिए',
    'Work out how much is exempt':
        'देखें कितनी रकम पर छूट मिलती है',
    'What you keep from the sale':
        'बिक्री से आपके हाथ में कितना आता है',
    'Your last dates':
        'आपकी अंतिम तारीख़ें',
    'Buy a new house (from a year before the sale)':
        'नया मकान ख़रीदें (बिक्री से एक साल पहले से)',
    'Build a new house':
        'नया मकान बनवाएँ',
    'Buy section 85 bonds (old 54EC)':
        'धारा 85 के बॉन्ड ख़रीदें (पुरानी 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'कैपिटल गेन्स अकाउंट स्कीम में जमा करें',
    'Use the deposit to buy a house':
        'जमा रकम से मकान ख़रीदें',
    'Use the deposit to build a house':
        'जमा रकम से मकान बनवाएँ',
    'Keep the new house until':
        'नया मकान इस तारीख़ तक रखें',
    'Keep the bonds until':
        'बॉन्ड इस तारीख़ तक रखें',
    'Don’t buy another house before':
        'इस तारीख़ से पहले दूसरा मकान न ख़रीदें',
    'Don’t build another house before':
        'इस तारीख़ से पहले दूसरा मकान न बनवाएँ',
    'Done in time':
        'समय पर हुआ',
    'Too early: doesn’t count':
        'बहुत पहले: नहीं गिना जाएगा',
    'Too late: doesn’t count':
        'बहुत देर से: नहीं गिना जाएगा',
    'Missed':
        'छूट गया',
    'Last day today':
        'आज आख़िरी दिन है',
    'Not used':
        'इस्तेमाल नहीं किया',
    'Used in full':
        'पूरा इस्तेमाल हुआ',
    'Lock-in over':
        'लॉक-इन ख़त्म',
    'Sold too soon: the exempt gain is taxed':
        'बहुत जल्दी बेचा: छूट वाले लाभ पर कर लगेगा',
    'Period over':
        'अवधि ख़त्म',
    'Enter the date of the sale to start.':
        'शुरू करने के लिए बिक्री की तारीख़ डालें।',
    'No reinvestment dates still open':
        'दोबारा निवेश की कोई तारीख़ अब खुली नहीं है',
    'The table shows what was done in time and what was missed.':
        'तालिका दिखाती है कि क्या समय पर हुआ और क्या छूट गया।',
    'What to do':
        'क्या करना है',
    'Last date':
        'अंतिम तारीख़',
    'Your date':
        'आपकी तारीख़',
    'Status':
        'स्थिति',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'आपने नया मकान तीन साल के भीतर बेच दिया। छूट मिला लाभ उसकी लागत से घट जाता है (लाभ ज़्यादा था तो लागत शून्य), इसलिए इस बिक्री के लाभ में उस पर कर लगता है (धारा 82(1))।',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'आपने नया मकान तीन साल के भीतर बेच दिया। पुरानी बिक्री का जो लाभ कर से बचा था, उस पर इस बिक्री के साल में दीर्घकालिक पूँजीगत लाभ की तरह कर लगता है (धारा 86(7))।',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'आपने बॉन्ड पाँच साल के भीतर बेचे, भुनाए या उन पर क़र्ज़ लिया। जो लाभ कर से बचा था, उस पर उसी साल दीर्घकालिक पूँजीगत लाभ की तरह कर लगता है (धारा 85(3) और (4))।',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'जमा अंतिम तारीख़ के बाद हुआ, इसलिए यह नए मकान की लागत में नहीं गिना जाता (धारा 82(2) या 86(2))।',
    'Enter the date of the deposit to check it was made in time.':
        'जमा समय पर हुआ या नहीं, यह देखने के लिए जमा की तारीख़ डालें।',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'बिना इस्तेमाल हुए जमा पर कर देखने के लिए लाभ और शुद्ध बिक्री मूल्य डालें।',
    'Deposit not yet used':
        'जमा जो अभी इस्तेमाल नहीं हुआ',
    'Taxed as long-term capital gain if left unused':
        'इस्तेमाल न हुआ तो दीर्घकालिक पूँजीगत लाभ के रूप में कर योग्य',
    'Extra tax at this year’s rates (new regime)':
        'इस साल की दरों पर अतिरिक्त कर (नई व्यवस्था)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'तारीख़ें आपकी डाली बिक्री की तारीख़ से गिनी गई हैं। अंतिम तारीख़ से काफ़ी पहले काम कर लें।',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'धारा 82 (पुरानी 54): बिक्री से एक साल पहले से दो साल बाद तक मकान ख़रीदें, या तीन साल के भीतर बनवाएँ।',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'धारा 86 (पुरानी 54F): मकान की बिक्री वाली ही तारीख़ें। बिक्री के दिन आपके पास नए मकान के अलावा एक से ज़्यादा मकान नहीं होना चाहिए।',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'धारा 85 (पुरानी 54EC) के बॉन्ड: बिक्री के छह महीने के भीतर। कैपिटल गेन्स अकाउंट में जमा से यह समय नहीं बढ़ता।',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'यह पन्ना सिर्फ़ तारीख़ें देखता है। कितनी रकम पर छूट मिलती है, यह कैपिटल गेन्स छूट कैलकुलेटर पर निकलता है।',
    'Download calendar file (.ics)':
        'कैलेंडर फ़ाइल डाउनलोड करें (.ics)',
    'No dates are left to put in a calendar.':
        'कैलेंडर में डालने को कोई तारीख़ बाक़ी नहीं है।',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'खुला: $1 दिन बाक़ी'),
    (r"^Locked: (\d+) days? to go$",
     'रोककर रखें: $1 दिन बाक़ी'),
    (r"^Avoid: (\d+) days? to go$",
     'बचें: $1 दिन बाक़ी'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'अगली अंतिम तारीख़: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: $2 दिन बाक़ी।'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: आज आख़िरी दिन है।'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'जमा का जो हिस्सा $1 तक इस्तेमाल नहीं होगा, उस पर कर वर्ष $2 में दीर्घकालिक पूँजीगत लाभ की तरह कर लगेगा।'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: ज़्यादातर लोग'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: कारोबार की आय, ऑडिट नहीं'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: खातों का ऑडिट होता है'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ट्रांसफ़र प्राइसिंग रिपोर्ट'),
]
