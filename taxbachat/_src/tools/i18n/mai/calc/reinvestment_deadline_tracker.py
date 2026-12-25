"""Maithili page mai/reinvestment-deadline-tracker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reinvest_deadline.py (the form and the page), static/t/reinvest-deadline.js (the results).
Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import D, EM, EM2

PAGE = dict(
    name='फेरसँ निवेशक अंतिम तारीख',
    title='फेरसँ निवेशक अंतिम तारीख: धारा 82, 85, 86, मैथिलीमे' + " | " + C.SITE_NAME,
    desc='घर, जमीन वा शेयर बेचलाक बाद नव घर किनबाक वा बनेबाक, धारा 85क बॉन्ड लेबाक आ कैपिटल गेन्स अकाउंटमे जमा करबाक अंतिम तारीख, कैलेंडर फाइलक संग।',
    blurb='बिक्रीक बाद घर किनबाक वा बनेबाक, बॉन्ड आ कैपिटल गेन्स अकाउंटक अंतिम तारीख।',
    h1='दीर्घकालीन लाभकेँ फेरसँ निवेश करबाक अंतिम तारीख',
    lede='बिक्रीक तारीख आ एखन धरि की केलहुँ से भरू। अहाँकेँ हर अंतिम तारीख, कोन पूरा भेल, नव घर वा बॉन्ड कहिया धरि राखब अछि, जमा उपयोग नहि भेल तँ कतेक कर, आ एकटा कैलेंडर फाइल देखाएत।',
    small='दीर्घकालीन लाभ बला व्यक्ति वा HUF क लेल। तारीख सभ अहाँक भरल बिक्रीक तारीखसँ गानल जाइत अछि। ई केवल तारीख देखैत अछि: छूटक रकम कैपिटल गेन्स छूट कैलकुलेटर (अंग्रेजी पन्ना) पर निकलैत अछि। ' + SHORT,
    empty='अपन अंतिम तारीख देखबाक लेल बिक्रीक तारीख भरू।',
    secs=[
        ('अंतिम तारीख सभ', [
            '<b>घर किनू:</b> बिक्रीसँ एक साल पहिनेसँ दू साल बाद धरि। <b>घर बनबाउ:</b> बिक्रीक तीन सालक भीतर (धारा 82, पुरान 54; धारा 86, पुरान 54F)।',
            '<b>धारा 85 (पुरान 54EC)क बॉन्ड:</b> जमीन वा भवनक बिक्रीक छह मासक भीतर। कैपिटल गेन्स अकाउंटमे जमासँ ई समय नहि बढ़ैत अछि।',
            '<b>कैपिटल गेन्स अकाउंट स्कीम:</b> रिटर्न भरबा धरि जे रकम घर पर खर्च नहि भेल, से रिटर्न भरबासँ पहिने आ ओकर अंतिम तारीख धरि एहिमे जमा करू, आ जमाक प्रमाण रिटर्नक संग दिअ (धारा 82(2), 86(2))।',
            '<b>राखू:</b> नव घर तीन साल, बॉन्ड पाँच साल। बॉन्ड पर कर्ज लेब सेहो बिक्री मानल जाइत अछि (धारा 85(4))।',
        ]),
        ('भरोसा करबासँ पहिने', [
            'बिक्रीक एक साल बादक अर्थ अगिला सालक वैह तारीख; जतऽ ओ तारीख नहि होइत अछि, ओतऽ मासक अंतिम दिन देखाओल जाइत अछि। अंतिम तारीखसँ बहुत पहिने काज कऽ लिअ।',
            'बिना उपयोग भेल जमा पर ओहि कर वर्षमे कर लगैत अछि जाहिमे बिक्रीक तीन साल पूरा होइत अछि: घर बेचने छी तँ बाँचल रकम पर, आन संपत्तिमे लाभक ओतबे भाग पर जतेक ओ रकम दर्शबैत अछि (धारा 82(4), 86(4))। अनुमान एहि सालक नव व्यवस्थाक दर पर अछि।',
            'धारा 86: बिक्रीक दिन नव घरक अतिरिक्त एकसँ बेसी घर नहि हेबाक चाही; दू सालक भीतर दोसर घर किनला वा तीन सालक भीतर बनौला पर लाभ पर फेर कर लगैत अछि।',
            'अहाँक तारीख एही ब्राउज़रमे रहैत अछि; कैलेंडर फाइल एही डिवाइस पर बनैत अछि।',
        ]),
    ])

W = {}

E = {
    'The sale':
        'बिक्री',
    'What you sold':
        'अहाँ की बेचलहुँ',
    'A residential house':
        'रहबाक घर',
    'Land or a building, not a house':
        'जमीन वा भवन, जे घर नहि अछि',
    'Shares, gold or another long-term asset':
        'शेयर, सोना वा आन कोनो दीर्घकालीन संपत्ति',
    'Date of the sale':
        'बिक्रीक तारीख',
    'The day the sale was registered':
        'जाहि दिन बिक्रीक रजिस्ट्री भेल',
    'Long-term capital gain':
        'दीर्घकालीन पूँजीगत लाभ',
    'Optional. For the tax on an unused deposit':
        'वैकल्पिक। बिना उपयोग भेल जमा पर करक लेल',
    'Net sale price':
        'शुद्ध बिक्री मूल्य',
    'The price less selling costs. Not needed for a house':
        'दामसँ बिक्रीक खर्च घटा कऽ। घरक लेल आवश्यक नहि',
    'What you have done':
        'अहाँ एखन धरि की केलहुँ',
    'New house bought on':
        'नव घर किनलहुँ',
    'Leave dates blank if not done yet':
        'जे एखन नहि केलहुँ, ओकर तारीख खाली छोड़ू',
    'New house built by':
        'नव घर बनि कऽ तैयार',
    'The day construction finished':
        'जाहि दिन निर्माण पूरा भेल',
    'Section 85 bonds bought on':
        'धारा 85क बॉन्ड किनलहुँ',
    'Land or building sales only':
        'केवल जमीन वा भवनक बिक्री पर',
    'Capital Gains Account Scheme':
        'कैपिटल गेन्स अकाउंट स्कीम',
    'Your return’s due date':
        'अहाँक रिटर्नक अंतिम तारीख',
    'Return filed on':
        'रिटर्न भरलहुँ',
    'Amount deposited':
        'जमा कएल रकम',
    'Deposited on':
        'जमा करबाक तारीख',
    'Spent from it so far':
        'ओहिमेसँ एखन धरि खर्च',
    'If you sold the new house or the bonds':
        'जँ अहाँ नव घर वा बॉन्ड बेचि देलहुँ',
    'New house sold on':
        'नव घर बेचलहुँ',
    'Bonds sold, redeemed or pledged on':
        'बॉन्ड बेचलहुँ, भुनेलहुँ वा गिरवी रखलहुँ',
    'Other income in the year the deposit runs out':
        'जाहि साल जमाक अवधि समाप्त होइत अछि, ओहि सालक आन आय',
    'For the tax estimate':
        'करक अनुमानक लेल',
    'Work out how much is exempt':
        'देखू कतेक रकम पर छूट भेटैत अछि',
    'What you keep from the sale':
        'बिक्रीसँ अहाँक हाथमे कतेक अबैत अछि',
    'Your last dates':
        'अहाँक अंतिम तारीख सभ',
    'Buy a new house (from a year before the sale)':
        'नव घर किनू (बिक्रीसँ एक साल पहिनेसँ)',
    'Build a new house':
        'नव घर बनबाउ',
    'Buy section 85 bonds (old 54EC)':
        'धारा 85क बॉन्ड किनू (पुरान 54EC)',
    'Deposit in the Capital Gains Account Scheme':
        'कैपिटल गेन्स अकाउंट स्कीममे जमा करू',
    'Use the deposit to buy a house':
        'जमा रकमसँ घर किनू',
    'Use the deposit to build a house':
        'जमा रकमसँ घर बनबाउ',
    'Keep the new house until':
        'नव घर एहि तारीख धरि राखू',
    'Keep the bonds until':
        'बॉन्ड एहि तारीख धरि राखू',
    'Don’t buy another house before':
        'एहि तारीखसँ पहिने दोसर घर नहि किनू',
    'Don’t build another house before':
        'एहि तारीखसँ पहिने दोसर घर नहि बनबाउ',
    'Done in time':
        'समय पर भेल',
    'Too early: doesn’t count':
        'बहुत पहिने: नहि गानल जाएत',
    'Too late: doesn’t count':
        'बहुत देरीसँ: नहि गानल जाएत',
    'Missed':
        'समय निकलि गेल',
    'Last day today':
        'आइ अंतिम दिन अछि',
    'Not used':
        'उपयोग नहि भेल',
    'Used in full':
        'पूरा उपयोग भेल',
    'Lock-in over':
        'लॉक-इन समाप्त',
    'Sold too soon: the exempt gain is taxed':
        'बहुत जल्दी बेचलहुँ: छूट बला लाभ पर कर लागत',
    'Period over':
        'अवधि समाप्त',
    'Enter the date of the sale to start.':
        'शुरू करबाक लेल बिक्रीक तारीख भरू।',
    'No reinvestment dates still open':
        'फेरसँ निवेशक कोनो तारीख आब खुजल नहि अछि',
    'The table shows what was done in time and what was missed.':
        'तालिकामे देखू जे की समय पर भेल आ की छुटि गेल।',
    'What to do':
        'की करबाक अछि',
    'Last date':
        'अंतिम तारीख',
    'Your date':
        'अहाँक तारीख',
    'Status':
        'स्थिति',
    'You sold the new house within three years. The exempt gain comes off its cost (to nil if the gain was more), so it is taxed in the gain on this sale (section 82(1)).':
        'अहाँ नव घर तीन सालक भीतर बेचि देलहुँ। छूट भेटल लाभ ओकर लागतसँ घटि जाइत अछि (लाभ बेसी छल तँ लागत शून्य), तेँ एहि बिक्रीक लाभमे ओहि पर कर लगैत अछि (धारा 82(1))।',
    'You sold the new house within three years. The gain left untaxed on the old sale is taxed as long-term capital gain in the year of this sale (section 86(7)).':
        'अहाँ नव घर तीन सालक भीतर बेचि देलहुँ। पुरान बिक्रीक जे लाभ करसँ बचल छल, ओहि पर एहि बिक्रीक साल दीर्घकालीन पूँजीगत लाभ जकाँ कर लगैत अछि (धारा 86(7))।',
    'You sold, redeemed or borrowed against the bonds within five years. The gain left untaxed is taxed as long-term capital gain in that year (section 85(3) and (4)).':
        'अहाँ पाँच सालक भीतर बॉन्ड बेचलहुँ, भुनेलहुँ वा ओहि पर कर्ज लेलहुँ। जे लाभ करसँ बचल छल, ओहि पर ओही साल दीर्घकालीन पूँजीगत लाभ जकाँ कर लगैत अछि (धारा 85(3) आ (4))।',
    'The deposit was made after its last date, so it doesn’t count towards the cost of the new house (section 82(2) or 86(2)).':
        'जमा अंतिम तारीखक बाद भेल, तेँ ई नव घरक लागतमे नहि गानल जाइत अछि (धारा 82(2) वा 86(2))।',
    'Enter the date of the deposit to check it was made in time.':
        'जमा समय पर भेल कि नहि, से देखबाक लेल जमाक तारीख भरू।',
    'Enter the gain and the net sale price to see the tax on an unused deposit.':
        'बिना उपयोग भेल जमा पर कर देखबाक लेल लाभ आ शुद्ध बिक्री मूल्य भरू।',
    'Deposit not yet used':
        'जमा जे एखन धरि उपयोग नहि भेल',
    'Taxed as long-term capital gain if left unused':
        'उपयोग नहि भेल तँ दीर्घकालीन पूँजीगत लाभ जकाँ करयोग्य',
    'Extra tax at this year’s rates (new regime)':
        'एहि सालक दर पर अतिरिक्त कर (नव व्यवस्था)',
    'Dates are counted from the sale date you entered. Act well before a last date.':
        'तारीख सभ अहाँक भरल बिक्रीक तारीखसँ गानल गेल अछि। अंतिम तारीखसँ बहुत पहिने काज कऽ लिअ।',
    'Section 82 (old 54): buy a house one year before to two years after the sale, or build one within three years.':
        'धारा 82 (पुरान 54): बिक्रीसँ एक साल पहिनेसँ दू साल बाद धरि घर किनू, वा तीन सालक भीतर बनबाउ।',
    'Section 86 (old 54F): the same dates as for a house sold. On the day of the sale you must not own more than one other house.':
        'धारा 86 (पुरान 54F): घरक बिक्री बला तारीख। बिक्रीक दिन नव घरक अतिरिक्त अहाँ लग एकसँ बेसी घर नहि हेबाक चाही।',
    'Section 85 (old 54EC) bonds: within six months of the sale. A Capital Gains Account deposit doesn’t extend this.':
        'धारा 85 (पुरान 54EC)क बॉन्ड: बिक्रीक छह मासक भीतर। कैपिटल गेन्स अकाउंटमे जमासँ ई समय नहि बढ़ैत अछि।',
    'This page tracks dates only. How much is exempt is worked out on the capital gains exemption calculator.':
        'ई पन्ना केवल तारीख देखैत अछि। कतेक रकम पर छूट भेटैत अछि, से कैपिटल गेन्स छूट कैलकुलेटर पर निकलैत अछि।',
    'Download calendar file (.ics)':
        'कैलेंडर फाइल डाउनलोड करू (.ics)',
    'No dates are left to put in a calendar.':
        'कैलेंडरमे रखबाक लेल कोनो तारीख बाँचल नहि अछि।',
}

# the row labels a result line starts with (the next last date, the days left)
_L = "(" + "|".join(['Buy a new house \\(from a year before the sale\\)', 'Build a new house', 'Buy section 85 bonds \\(old 54EC\\)', 'Deposit in the Capital Gains Account Scheme', 'Use the deposit to buy a house', 'Use the deposit to build a house']) + ")"

P = [
    (r"^Open: (\d+) days? left$",
     'खुजल: $1 दिन बाँकी'),
    (r"^Locked: (\d+) days? to go$",
     'राखू: $1 दिन बाँकी'),
    (r"^Avoid: (\d+) days? to go$",
     'बचू: $1 दिन बाँकी'),
    (r"^Next last date: " + EM + D + EM2 + r"$",
     'अगिला अंतिम तारीख: $1$2$3'),
    (r"^" + _L + r": (\d+) days? left\.$",
     '$1: $2 दिन बाँकी।'),
    (r"^" + _L + r": today is the last day\.$",
     '$1: आइ अंतिम दिन अछि।'),
    (r"^Any part of the deposit still unused on " + D + r" is taxed as long-term capital gain in tax year (\d{4}-\d{2})\.$",
     'जमाक जे भाग $1 धरि उपयोग नहि होएत, ओहि पर कर वर्ष $2 मे दीर्घकालीन पूँजीगत लाभ जकाँ कर लागत।'),
    (r"^(\d{1,2}) (July): most people$",
     '$1 $2: बेसी लोक'),
    (r"^(\d{1,2}) (August): business income, no audit$",
     '$1 $2: व्यापारक आय, ऑडिट नहि'),
    (r"^(\d{1,2}) (October): accounts audited$",
     '$1 $2: खाताक ऑडिट होइत अछि'),
    (r"^(\d{1,2}) (November): transfer pricing report$",
     '$1 $2: ट्रांसफर प्राइसिंग रिपोर्ट'),
]
