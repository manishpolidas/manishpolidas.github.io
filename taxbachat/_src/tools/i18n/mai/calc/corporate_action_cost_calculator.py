"""mai page mai/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='बोनस, राइट्स आ डीमर्जर लागत कैलकुलेटर',
    title='बोनस शेयर, राइट्स इश्यू आ डीमर्जर: लागत आ रखबाक तारीख' + " | " + C.SITE_NAME,
    desc='बोनस इश्यू, राइट्स इश्यू वा डीमर्जरक बाद प्रत्येक लॉटक लागत आ रखबाक तारीख, 2025 क अधिनियमक धारा 90(6), 73 आ 2(101) क अनुसार।',
    blurb='बोनस शेयर, राइट्स शेयर वा डीमर्जर सँ शेयर भेटल? प्रत्येक लॉटक लागत आ रखबाक तारीख देखू।',
    h1='बोनस, राइट्स आ डीमर्जर लागत कैलकुलेटर',
    lede='बोनस इश्यू, राइट्स इश्यू वा डीमर्जर अहाँक शेयर केँ अलग-अलग लॉट मे बाँटि दैत अछि, सभक अपन लागत आ तारीख। अहाँ लग जे शेयर छल आ कंपनीक शर्त भरू। प्रत्येक लॉटक लागत, प्रति शेयर लागत, कोन तारीख सँ गनल जाएत आ कहिया दीर्घकालिक होएत, देखाएत।',
    small='शेयरक टुकड़ी छोड़ि देल जाइत अछि। देखाओल तारीख सँ 12 मास (सूचीबद्ध) वा 24 मास पूरा भेलाक अगिला दिन सँ लॉट दीर्घकालिक होइत अछि, तेँ ठीक बरखी दिन बेचब एखनो अल्पकालिक अछि। असली आँकड़ा अहाँक कॉन्ट्रैक्ट नोट आ कंपनीक सूचना सँ तय होइत अछि। ' + SHORT,
    secs=[
        ('प्रत्येक कॉर्पोरेट एक्शनक नियम', [
            'बोनस शेयरक लागत शून्य अछि आ ओ आवंटन (allotment) क तारीख सँ गनल जाइत अछि (धारा 90(6)(d), पुरान 55(2)(aa); धारा 2(101))। मूल शेयर अपन लागत आ तारीख रखैत अछि। लेल गेल राइट्स शेयरक लागत ओतबे जतेक अहाँ देलहुँ (धारा 90(6)(c)), आ ओ आवंटनक तारीख सँ गनल जाइत अछि। बेचल वा छोड़ल राइट्सक हक शून्य लागतक अछि आ ऑफरक तारीख सँ गनल जाइत अछि (धारा 90(6)(b))।',
            'डीमर्जर मे नव कंपनीक शेयरक लागत अहाँक मूल लागतक A × B ÷ C अछि, बाँकी मूल शेयर लग रहैत अछि (धारा 73, तालिका: क्रम 14 आ 15, पुरान 49(2C) आ (2D))। B डीमर्जर मे गेल संपत्तिक शुद्ध बही मूल्य अछि आ C डीमर्जर सँ ठीक पहिने कंपनीक नेटवर्थ: चुकता शेयर पूँजी आ सामान्य रिजर्व (धारा 73(2)(c))। नव कंपनी भारतीय हो तँ ओकर शेयर मूल शेयर कीनबाक तारीख सँ गनल जाइत अछि (धारा 2(101))।',
        ]),
        ('अल्पकालिक वा दीर्घकालिक', [
            'भारतक स्टॉक एक्सचेंज पर सूचीबद्ध शेयर 12 मास सँ बेसी रखला पर दीर्घकालिक; असूचीबद्ध वा विदेशी शेयर 24 मास सँ बेसी पर (धारा 2(101), पुरान 2(42A))। बोनस आ राइट्स शेयरक गिनती आवंटनक तारीख सँ अलग शुरू होइत अछि, तेँ मूल शेयर दीर्घकालिक रहितो ई अल्पकालिक भऽ सकैत अछि।',
            'शेयर भेटब बिक्री नहि अछि। हमरा सभक बुझबा मे कर तखने लगैत अछि जखन अहाँ बेचैत छी, आ तखन यैह लागत आ तारीख काज अबैत अछि।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'कॉर्पोरेट एक्शन',
    'What did the company do?':
        'कंपनी की केलक?',
    'Bonus issue':
        'बोनस इश्यू',
    'Rights issue':
        'राइट्स इश्यू',
    'Demerger':
        'डीमर्जर',
    'Are the shares listed on a stock exchange in India?':
        'की शेयर भारतक कोनो स्टॉक एक्सचेंज पर सूचीबद्ध अछि?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'सूचीबद्ध: 12 मासक बाद दीर्घकालिक। नहि तँ 24 मासक बाद (धारा 2(101))',
    'Your shares before it':
        'ओहि सँ पहिनेक अहाँक शेयर',
    'Number of shares you held':
        'अहाँ लग कतेक शेयर छल',
    'Before the bonus, rights or demerger':
        'बोनस, राइट्स वा डीमर्जर सँ पहिने',
    'What you paid for them, in all':
        'ओकरा लेल कुल कतेक देलहुँ',
    '₹, with the charges of buying':
        '₹, कीनबाक खर्च सहित',
    'Date you bought them':
        'अहाँ ओकरा कहिया कीनलहुँ',
    'Shares bought on different days: one purchase at a time':
        'अलग-अलग दिन कीनल शेयर: एक बेर मे एक खरीद',
    'The company’s terms':
        'कंपनीक शर्त',
    'New shares in the ratio':
        'अनुपात मे नव शेयर',
    'The first number: 1 in a 1:2 ratio':
        'पहिल संख्या: 1:2 अनुपात मे 1',
    'For every this many shares held':
        'प्रत्येक एतेक शेयर पर',
    'The second number: 2 in a 1:2 ratio':
        'दोसर संख्या: 1:2 अनुपात मे 2',
    'Date of allotment':
        'आवंटन (allotment) क तारीख',
    'For rights you sold, the date of the offer':
        'बेचल राइट्सक लेल ऑफरक तारीख',
    'Did you take the rights shares?':
        'की अहाँ राइट्स शेयर लेलहुँ?',
    'Yes, I paid for them':
        'हँ, हम ओकर पाइ देलहुँ',
    'No, I sold or gave up the right':
        'नहि, हम हक बेचि देलहुँ वा छोड़ि देलहुँ',
    'Price paid per rights share':
        'प्रत्येक राइट्स शेयर पर देल दाम',
    '₹, as in the offer':
        '₹, जेना ऑफर मे छल',
    'What did the company publish?':
        'कंपनी की प्रकाशित केलक?',
    'Net book value and net worth':
        'शुद्ध बही मूल्य आ नेटवर्थ',
    'A cost split percentage':
        'लागत बँटवाराक प्रतिशत',
    'Net book value of the assets transferred':
        'डीमर्जर मे गेल संपत्तिक शुद्ध बही मूल्य (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'जेना कंपनी प्रकाशित केलक, कोनो इकाई मे, जेना ₹ करोड़',
    'Net worth of the company before the demerger':
        'डीमर्जर सँ पहिने कंपनीक नेटवर्थ',
    'Paid-up capital plus general reserves, in the same unit':
        'चुकता पूँजी आ सामान्य रिजर्व, ओही इकाई मे',
    'Share of the cost for the new company, in %':
        'नव कंपनीक हिस्साक लागत, % मे',
    'From the company’s note to shareholders':
        'शेयरधारकक लेल कंपनीक नोट सँ',
    'Enter your shares and the company’s terms to see each lot.':
        'प्रत्येक लॉट देखबाक लेल अपन शेयर आ कंपनीक शर्त भरू।',
    'Your lots':
        'अहाँक लॉट',
    'Short-term or long-term on the sale date':
        'बिक्रीक तारीख पर अल्पकालिक वा दीर्घकालिक',
    'Tax on the shares you sell':
        'बेचल शेयर पर कर',
    'Check the dates.':
        'तारीख सभ जाँचू।',
    'Enter the number of shares you held and the date you bought them.':
        'अहाँ लग कतेक शेयर छल आ ओकरा कहिया कीनलहुँ, भरू।',
    'Enter what you paid for the shares.':
        'शेयरक लेल अहाँ जे देलहुँ, भरू।',
    'Enter the ratio: new shares for every so many shares held.':
        'अनुपात भरू: प्रत्येक एतेक शेयर पर कतेक नव शेयर।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'एहि अनुपात पर अहाँ केँ एकोटा नव शेयर नहि भेटैत अछि। अनुपात आ शेयरक संख्या जाँचू।',
    'Enter the date of the offer.':
        'ऑफरक तारीख भरू।',
    'Enter the date of allotment.':
        'आवंटनक तारीख भरू।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'आवंटनक तारीख शेयर कीनबाक तारीख सँ पहिने अछि। दुनू तारीख जाँचू।',
    'Enter the price you paid per rights share.':
        'प्रत्येक राइट्स शेयर पर देल दाम भरू।',
    'Enter the net book value and the net worth the company published.':
        'कंपनीक प्रकाशित शुद्ध बही मूल्य आ नेटवर्थ भरू।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'शुद्ध बही मूल्य नेटवर्थ सँ बेसी अछि: एहि सँ नव शेयर पर अहाँक पूरा लागत सँ बेसी चलि जाएत। कंपनीक आँकड़ा जाँचू।',
    'Lot':
        'लॉट',
    'Shares':
        'शेयर',
    'Cost per share':
        'प्रति शेयर लागत',
    'Held from':
        'कोन तारीख सँ',
    'Long-term if sold from':
        'एहि तारीख सँ बेचला पर दीर्घकालिक',
    'Original shares':
        'मूल शेयर',
    'Original shares, after the demerger':
        'मूल शेयर, डीमर्जरक बाद',
    'Bonus shares':
        'बोनस शेयर',
    'Rights shares':
        'राइट्स शेयर',
    'Rights entitlement sold':
        'बेचल राइट्सक हक',
    'New company’s shares':
        'नव कंपनीक शेयर',
    'New shares':
        'नव शेयर',
    'Cost of the bonus shares':
        'बोनस शेयरक लागत',
    'Nil (section 90(6)(d))':
        'शून्य (धारा 90(6)(d))',
    'Cost of the rights shares':
        'राइट्स शेयरक लागत',
    'Cost of the rights entitlement':
        'राइट्सक हकक लागत',
    'Nil (section 90(6)(b))':
        'शून्य (धारा 90(6)(b))',
    'New company’s share of the cost':
        'नव कंपनीक हिस्साक लागत',
    'Left with the original shares':
        'मूल शेयर लग बाँचल लागत',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'राइट्सक हक 12 मासक नियमक लेल सूचीबद्ध मानल जाइत अछि वा नहि, से एतय तय नहि अछि। बेसी हक ऑफरक किछु सप्ताह मे बिका जाइत अछि, जे दुनू हालत मे अल्पकालिक अछि।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'हमरा सभक बुझबा मे नव कंपनीक शेयर अहाँक कीनबाक तारीख तखने रखैत अछि जखन ओ भारतीय कंपनी हो (धारा 2(101))। नेटवर्थक मतलब डीमर्जर सँ ठीक पहिने कंपनीक बही मे चुकता शेयर पूँजी आ सामान्य रिजर्व (धारा 73(2)(c))। कंपनीक प्रकाशित आँकड़ा टा लिअ।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'शेयरक टुकड़ी छोड़ि देल गेल अछि; कंपनी सभ सामान्यतः ओकर बदला मे नकद दैत अछि। अपन डीमैट खाता मे शेयरक संख्या जाँचू।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 फरवरी 2018 सँ पहिने कीनल सूचीबद्ध शेयर, वा ओहि सँ पहिने आवंटित बोनस शेयर, बेसी लागत लऽ सकैत अछि: 31 जनवरी 2018 क दाम (धारा 90(7))। शेयर पूँजीगत लाभ कैलकुलेटर ई निकालैत अछि।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 अप्रैल 2001 सँ पहिने सँ राखल शेयरक लेल अहाँ लागतक बदला 1 अप्रैल 2001 क मूल्य लऽ सकैत छी (धारा 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'जानकारी, सलाह नहि। असली लागत आ तारीख कंपनीक सूचना आ अहाँक कॉन्ट्रैक्ट नोट सँ तय होइत अछि। शेयर भेटब बिक्री नहि: लागत आ तारीख बेचबा काल काज अबैत अछि।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 बोनस शेयर, $4शून्य$5 लागत पर'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 राइट्स शेयर, लागत $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'बेचल राइट्सक हक: लागत $1शून्य$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'अहाँक लागत मे सँ $1$2$3 नव कंपनीक शेयर पर जाइत अछि'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'अहाँक बोनस शेयर $1 सँ गनल जाइत अछि, जे आवंटनक तारीख अछि (धारा 2(101))। मूल शेयर अपन लागत आ तारीख रखैत अछि।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'अहाँक राइट्स शेयर $1 सँ गनल जाइत अछि, जे आवंटनक तारीख अछि (धारा 2(101))। मूल शेयर अपन लागत आ तारीख रखैत अछि।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'हकक बदला भेटल पूरा दाम, बेचबाक खर्च घटा कऽ, लाभ अछि। ई $1 सँ गनल जाइत अछि, जे ऑफरक तारीख अछि (धारा 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'दुनू लॉट $1 सँ गनल जाइत अछि, जहिया अहाँ मूल शेयर कीनलहुँ (धारा 2(101))। दुनूक लागत मिला कऽ अहाँक देल $2 होइत अछि।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, मात्र पूरा शेयर'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (धारा 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (धारा 73, तालिका: क्रम 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (क्रम 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'कंपनीक देल प्रतिशत भरू, $1 सँ बेसी आ $2 धरि।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 शेयर, लागत $2, $3 सँ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
