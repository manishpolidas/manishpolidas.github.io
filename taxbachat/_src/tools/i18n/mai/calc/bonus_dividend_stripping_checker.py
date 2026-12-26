"""Maithili page mai/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='बोनस आ डिविडेंड स्ट्रिपिंग जाँच',
    title='बोनस आ डिविडेंड स्ट्रिपिंग: की अहाँक घाटा नहि गनल जायत? (धारा 175), मैथिलीमे' + " | " + C.SITE_NAME,
    desc='रिकॉर्ड तारीखसँ ठीक पहिने शेयर वा यूनिट किनि घाटामे बेचलहुँ? देखू जे धारा 175 घाटा छोड़ि दैत अछि की नहि, आ बोनस यूनिटकेँ कतेक लागत भेटैत अछि।',
    blurb='रिकॉर्ड तारीखसँ पहिने किनलहुँ, घाटामे बेचलहुँ? देखू घाटा गनल जायत की नहि, आ बोनस यूनिटक लागत।',
    h1='बोनस आ डिविडेंड स्ट्रिपिंग जाँच',
    lede='बरख खतम होबयसँ पहिने घाटा बुक कऽ रहल छी? रिकॉर्ड तारीखसँ ठीक पहिने किनल आ ओकर तुरंत बाद बेचल शेयर वा यूनिटक घाटा छोड़ल जा सकैत अछि। तारीख आ रकम भरू आ देखू जे धारा 175 लागू होइत अछि की नहि, घाटाक कतेक भाग छोड़ल जाइत अछि, कतेक गनल जाइत अछि, आ बोनस शेयर वा यूनिटकेँ कतेक लागत भेटैत अछि।',
    small='आयकर अधिनियम, 2025क धारा 175(8) सँ (10) अनुसार, कर वर्ष 2026-27 वा ओकर बादक बिक्रीक लेल। डिविडेंड वा आय अहाँक लेल कर-मुक्त छल की नहि, ई अहाँक उत्तर अछि; ई पन्ना एकर जाँच नहि करैत अछि।' + " " + SHORT,
    secs=[
        ('हिसाब कोना होइत अछि', [
            'किनबाक अवधि: रिकॉर्ड तारीखसँ {P} मास पहिनेसँ रिकॉर्ड तारीख धरि। बेचबाक अवधि: रिकॉर्ड तारीखसँ, डिविडेंड वा आयमे शेयर आ आन सिक्योरिटीक लेल {S} मास, यूनिटक लेल {U} मास, आ बोनसमे {B} मास धरि। कोनो अवधिसँ बाहर नियम लागू नहि होइत अछि आ अहाँक घाटा गनल जाइत अछि।'.format(**_F),
            'डिविडेंड वा आय: आयकर अधिनियम, 2025क धारा 175(8) घाटा तखने छोड़ैत अछि जखन ओ डिविडेंड वा आय अहाँक लेल कर-मुक्त छल, आ मात्र ओहि रकम धरि। बाँकी घाटा गनल जाइत अछि।',
            'बोनस: जँ बिक्रीक दिन अहाँ लग किछु बोनस शेयर वा यूनिट बचल अछि, तँ धारा 175(9) पूरा घाटा छोड़ि दैत अछि। धारा 175(10) एहि घाटाकेँ ओहि बोनस शेयर वा यूनिटक लागत बना दैत अछि, तेँ ओकरा बेचलापर ई घुरि अबैत अछि।',
        ]),
        ('ई देखि लिअ', [
            'रिकॉर्ड तारीखपर वा कोनो अवधिक अंतिम दिनक किनब वा बेचब एतय अवधिक भीतर गनल गेल अछि; अधिनियम ई नहि कहैत अछि जे दिन कोना गनल जाय, तेँ एक दिनक अंतर शंका दूर करैत अछि। लागत सभ बोनस शेयर वा यूनिटपर बराबर बाँटल गेल अछि।',
            'डिविडेंड आ म्यूचुअल फंडक आयपर सामान्यतः अहाँक हाथमे कर लगैत अछि; तखन धारा 175(8) लागू नहि होइत अछि। 1 अप्रैल 2026 सँ पहिनेक बिक्रीक लेल आयकर अधिनियम, 1961क धारा 94(7) आ (8) मे एहने नियम छल।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'अहाँ की किनलहुँ आ बेचलहुँ',
    'What came on the record date?':
        'रिकॉर्ड तारीखपर की भेटल?',
    'A dividend or income':
        'डिविडेंड वा आय',
    'Bonus shares or units':
        'बोनस शेयर वा यूनिट',
    'What did you buy?':
        'अहाँ की किनलहुँ?',
    'Shares or other securities':
        'शेयर वा आन सिक्योरिटी',
    'Units':
        'यूनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'यूनिट: म्यूचुअल फंड, REIT वा InvIT, वा AIF क',
    'Date you bought':
        'किनबाक तारीख',
    'Record date':
        'रिकॉर्ड तारीख',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ओ तारीख जे कंपनी वा फंड डिविडेंड, आय वा बोनसक लेल तय कयलक',
    'Date you sold':
        'बेचबाक तारीख',
    'Leave it blank to see what happens if you sell today.':
        'खाली छोड़ू तँ देखाओत जे आइ बेची तँ की होयत।',
    'The amounts':
        'रकम',
    'Loss on the sale':
        'बिक्रीपर घाटा',
    'What you paid for the shares or units you sold, minus what you got for them':
        'बेचल शेयर वा यूनिटक लेल अहाँ जे देलहुँ, ओहिमेसँ बिक्रीमे भेटल रकम घटा कऽ',
    'Dividend or income received on them':
        'ओहिपर भेटल डिविडेंड वा आय',
    'Dividend: what was paid on the shares or units you sold':
        'डिविडेंड: बेचल शेयर वा यूनिटपर जे देल गेल',
    'Was that dividend or income exempt from tax for you?':
        'की ओ डिविडेंड वा आय अहाँक लेल कर-मुक्त छल?',
    'No, it is taxed':
        'नहि, ओहिपर कर लगैत अछि',
    'Yes, it is exempt':
        'हँ, कर-मुक्त अछि',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिविडेंड आ म्यूचुअल फंडक आय सामान्यतः अहाँक आयमे जुड़ैत अछि आ ओहिपर कर लगैत अछि',
    'Bonus shares or units you still hold on the sale day':
        'बिक्रीक दिन अहाँ लग बचल बोनस शेयर वा यूनिट',
    'Bonus: how many of the free ones you kept':
        'बोनस: मुफ्त भेटलमेसँ कतेक अहाँ रखलहुँ',
    'Enter the date you bought, the record date and the date you sold.':
        'किनबाक तारीख, रिकॉर्ड तारीख आ बेचबाक तारीख भरू।',
    'Is the loss ignored?':
        'की घाटा छोड़ल जाइत अछि?',
    'Plan your tax-loss harvesting':
        'टैक्स-लॉस हार्वेस्टिंगक योजना बनाउ',
    'Tax on your dividends':
        'अहाँक डिविडेंडपर कर',
    'The rules did not load. Reload the page.':
        'नियम लोड नहि भेल। पन्ना फेरसँ खोलू।',
    'The sale date is before the date you bought.':
        'बेचबाक तारीख किनबाक तारीखसँ पहिनेक अछि।',
    'The amount can’t be below zero.':
        'रकम शून्यसँ कम नहि भऽ सकैत अछि।',
    'Enter your loss on the sale.':
        'बिक्रीपर अपन घाटा भरू।',
    'No sale date entered, so today’s date is used.':
        'बेचबाक तारीख नहि भरल, तेँ आजुक तारीख लेल गेल अछि।',
    'You bought after the record date, so this record date does not touch the sale.':
        'अहाँ रिकॉर्ड तारीखक बाद किनलहुँ, तेँ ई रिकॉर्ड तारीख एहि बिक्रीपर असर नहि करैत अछि।',
    'You sold before the record date.':
        'अहाँ रिकॉर्ड तारीखसँ पहिने बेचलहुँ।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिविडेंड वा आयपर अहाँक हाथमे कर लगैत अछि, तेँ धारा 175(8) लागू नहि होइत अछि।',
    'No dividend or income was received on these, so nothing is ignored.':
        'एहिपर कोनो डिविडेंड वा आय नहि भेटल, तेँ किछु नहि छोड़ल जाइत अछि।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'अहाँ लग आब कोनो बोनस शेयर वा यूनिट नहि बचल, तेँ धारा 175(9) लागू नहि होइत अछि।',
    'Exempt dividend or income':
        'कर-मुक्त डिविडेंड वा आय',
    'Dividend or income (taxed)':
        'डिविडेंड वा आय (करयोग्य)',
    'Loss ignored':
        'छोड़ल गेल घाटा',
    'Loss you can still set off':
        'घाटा जकरा अहाँ एखनो समायोजित (set off) कऽ सकैत छी',
    'Cost of the bonus shares or units you hold':
        'अहाँ लग बचल बोनस शेयर वा यूनिटक लागत',
    'Cost per bonus share or unit':
        'प्रति बोनस शेयर वा यूनिटक लागत',
    'Buying window':
        'किनबाक अवधि',
    'Selling window':
        'बेचबाक अवधि',
    'Safe to sell from':
        'एहि तारीखसँ बेचब सुरक्षित',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'धारा 175(9) लागू होइत अछि: पूरा घाटा छोड़ल जाइत अछि आ अहाँक बोनस शेयर वा यूनिटक लागत बनि जाइत अछि।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'धारा 175(8) लागू होइत अछि: कर-मुक्त डिविडेंड वा आयक रकम धरि घाटा छोड़ल जाइत अछि।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'घाटाक मात्र ओ भाग छोड़ल जाइत अछि जे कर-मुक्त डिविडेंड वा आय धरि अछि; बाँकी पूँजीगत घाटाक रूपमे गनल जाइत अछि।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'जखन अहाँ बोनस शेयर वा यूनिट बेचब, ई लागत बिक्री मूल्यसँ घटत, तेँ छोड़ल घाटा तखन घुरि अबैत अछि।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'अधिनियम ई नहि कहैत अछि जे लागत बोनस शेयर वा यूनिटपर कोना बाँटल जाय; एतय बराबर बाँटल गेल अछि।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'रिकॉर्ड तारीखपर, वा कोनो अवधिक अंतिम दिनक किनब वा बेचब एतय अवधिक भीतर गनल गेल अछि; अधिनियम ई नहि कहैत अछि जे दिन कोना गनल जाय।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 केँ किनल, किनबाक अवधिसँ पहिने, जे $2 सँ शुरू होइत अछि।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 केँ बेचल, बेचबाक अवधिक बाद, जे $2 केँ खतम होइत अछि।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'अहाँक घाटा गनल जाइत अछि: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'छोड़ल गेल घाटा: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'कर वर्ष $1 मे ई घाटा बुक केलासँ काज नहि बनत: ई छोड़ल जाइत अछि। $2 सँ बिक्री नियमसँ बाहर अछि, कर वर्ष $3 मे।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 सँ बिक्री नियमसँ बाहर अछि आ तैयो कर वर्ष $2 मे अबैत अछि।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 सँ पहिनेक बिक्रीक लेल आयकर अधिनियम, $2 क धारा 94(7) आ (8) मे एहने नियम छल।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 सँ $2 धरि'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'किनबाक अवधि: $1 सँ $2 धरि'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'बेचबाक अवधि: $1 सँ $2 धरि'),
    (r"^Safe to sell from: " + D + r"$",
     'एहि तारीखसँ बेचब सुरक्षित: $1'),
]
