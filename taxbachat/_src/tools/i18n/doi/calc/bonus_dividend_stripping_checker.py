"""Dogri page doi/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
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
    name='बोनस ते डिविडेंड स्ट्रिपिंग जांच',
    title='बोनस ते डिविडेंड स्ट्रिपिंग: केह् तुंदा घाटा नेईं गिनेआ जाग? (धारा 175), डोगरी च' + " | " + C.SITE_NAME,
    desc='रिकॉर्ड तरीक थमां ऐन पैह्\u200cलें शेयर जां यूनिट खरीदियै घाटे च बेचे? दिक्खो केह् धारा 175 घाटा छोड़ी दिंदी ऐ ते बोनस यूनिट गी कित्ती लागत मिलदी ऐ।',
    blurb='रिकॉर्ड तरीक थमां पैह्\u200cलें खरीदेआ, घाटे च बेचेआ? दिक्खो घाटा गिनेआ जाग जां नेईं, ते बोनस यूनिट दी लागत।',
    h1='बोनस ते डिविडेंड स्ट्रिपिंग जांच',
    lede="ब'रा मुक्कने थमां पैह्\u200cलें घाटा बुक करा करदे ओ? रिकॉर्ड तरीक थमां ऐन पैह्\u200cलें खरीदे ते उसदे फौरन बाद बेचे गेदे शेयर जां यूनिट दा घाटा छोड़ेआ जाई सकदा ऐ। तरीकां ते रकमां भरो ते दिक्खो जे धारा 175 लागू होंदी ऐ जां नेईं, घाटे दा कित्ता हिस्सा छोड़ेआ जंदा ऐ, कित्ता गिनेआ जंदा ऐ, ते बोनस शेयर जां यूनिट गी कित्ती लागत मिलदी ऐ।",
    small="आमदनी कर अधिनियम, 2025 दी धारा 175(8) थमां (10) मताबक, टैक्स ब'रा 2026-27 जां उसदे बाद दी बिक्री आस्तै। डिविडेंड जां आमदनी तुंदे आस्तै टैक्स-मुक्त ही जां नेईं, एह् तुंदा जवाब ऐ; एह् सफा इसदी जांच नेईं करदा।" + " " + SHORT,
    secs=[
        ("हिसाब कि'यां होंदा ऐ", [
            'खरीद दी मुद्दत: रिकॉर्ड तरीक थमां {P} म्हीने पैह्\u200cलें थमां रिकॉर्ड तरीक तगर। बिक्री दी मुद्दत: रिकॉर्ड तरीक थमां, डिविडेंड जां आमदनी च शेयर ते होर सिक्योरिटियें आस्तै {S} म्हीने, यूनिटें आस्तै {U} म्हीने, ते बोनस च {B} म्हीने तगर। कुसै बी मुद्दत थमां बाह्\u200cर नियम लागू नेईं होंदा ते तुंदा घाटा गिनेआ जंदा ऐ।'.format(**_F),
            'डिविडेंड जां आमदनी: आमदनी कर अधिनियम, 2025 दी धारा 175(8) घाटा तां गै छोड़दी ऐ जेकर ओह् डिविडेंड जां आमदनी तुंदे आस्तै टैक्स-मुक्त ही, ते सिर्फ उस रकम तगर। बाकी घाटा गिनेआ जंदा ऐ।',
            'बोनस: जेकर बिक्री आह्\u200cले दिन तुंदे कोल किश बोनस शेयर जां यूनिट बचे दे न, तां धारा 175(9) पूरा घाटा छोड़ी दिंदी ऐ। धारा 175(10) इस घाटे गी उनें बोनस शेयरें जां यूनिटें दी लागत बनाई दिंदी ऐ, इस करी उनेंगी बेचने पर एह् परतोई औंदा ऐ।',
        ]),
        ('एह् दिक्खी लैओ', [
            "रिकॉर्ड तरीक पर जां कुसै मुद्दत दे आखरी दिन दी खरीद जां बिक्री इत्थें मुद्दत दे अंदर गिनी गेदी ऐ; अधिनियम एह् नेईं दसदा जे दिन कि'यां गिने जान, इस करी इक दिन दा फर्क शक्क दूर करदा ऐ। लागत सारे बोनस शेयरें जां यूनिटें पर बराबर बंडी गेदी ऐ।",
            'डिविडेंड ते म्यूचुअल फंड दी आमदनी पर आम तौर पर तुंदे हत्थ च टैक्स लगदा ऐ; तां धारा 175(8) लागू नेईं होंदी। 1 अप्रैल 2026 थमां पैह्\u200cलें दी बिक्री आस्तै आमदनी कर अधिनियम, 1961 दी धारा 94(7) ते (8) च इस्सै चाल्ली दे नियम हे।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'तुसें केह् खरीदेआ ते बेचेआ',
    'What came on the record date?':
        'रिकॉर्ड तरीक पर केह् मिलेआ?',
    'A dividend or income':
        'डिविडेंड जां आमदनी',
    'Bonus shares or units':
        'बोनस शेयर जां यूनिट',
    'What did you buy?':
        'तुसें केह् खरीदेआ?',
    'Shares or other securities':
        'शेयर जां होर सिक्योरिटियां',
    'Units':
        'यूनिट',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'यूनिट: म्यूचुअल फंड, REIT जां InvIT, जां AIF दे',
    'Date you bought':
        'खरीदने दी तरीक',
    'Record date':
        'रिकॉर्ड तरीक',
    'The date the company or fund fixed for the dividend, income or bonus':
        'ओह् तरीक जेह्\u200cड़ी कंपनी जां फंड ने डिविडेंड, आमदनी जां बोनस आस्तै तैऽ कीती',
    'Date you sold':
        'बेचने दी तरीक',
    'Leave it blank to see what happens if you sell today.':
        'खाल्ली छोड़ो तां दिक्खग जे अज्ज बेचो तां केह् होग।',
    'The amounts':
        'रकमां',
    'Loss on the sale':
        'बिक्री पर घाटा',
    'What you paid for the shares or units you sold, minus what you got for them':
        'बेचे गेदे शेयरें जां यूनिटें आस्तै तुसें जो दित्ता, उस चा बिक्री च मिली दी रकम घटाइयै',
    'Dividend or income received on them':
        'उंदे पर मिलेआ डिविडेंड जां आमदनी',
    'Dividend: what was paid on the shares or units you sold':
        'डिविडेंड: बेचे गेदे शेयरें जां यूनिटें पर जो दित्ता गेआ',
    'Was that dividend or income exempt from tax for you?':
        'केह् ओह् डिविडेंड जां आमदनी तुंदे आस्तै टैक्स-मुक्त ही?',
    'No, it is taxed':
        'नेईं, उस पर टैक्स लगदा ऐ',
    'Yes, it is exempt':
        'हां, टैक्स-मुक्त ऐ',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'डिविडेंड ते म्यूचुअल फंड दी आमदनी आम तौर पर तुंदी आमदनी च जुड़दी ऐ ते उस पर टैक्स लगदा ऐ',
    'Bonus shares or units you still hold on the sale day':
        'बिक्री आह्\u200cले दिन तुंदे कोल बचे दे बोनस शेयर जां यूनिट',
    'Bonus: how many of the free ones you kept':
        'बोनस: मुफ्त मिले दे चा कित्ते तुसें रक्खे',
    'Enter the date you bought, the record date and the date you sold.':
        'खरीदने दी तरीक, रिकॉर्ड तरीक ते बेचने दी तरीक भरो।',
    'Is the loss ignored?':
        'केह् घाटा छोड़ेआ जंदा ऐ?',
    'Plan your tax-loss harvesting':
        'टैक्स-लॉस हार्वेस्टिंग दी योजना बनाओ',
    'Tax on your dividends':
        'तुंदे डिविडेंड पर टैक्स',
    'The rules did not load. Reload the page.':
        'नियम लोड नेईं होए। सफा फ्ही खोह्\u200cल्लो।',
    'The sale date is before the date you bought.':
        'बेचने दी तरीक खरीदने दी तरीक थमां पैह्\u200cलें दी ऐ।',
    'The amount can’t be below zero.':
        'रकम सिफर थमां घट्ट नेईं होई सकदी।',
    'Enter your loss on the sale.':
        'बिक्री पर अपना घाटा भरो।',
    'No sale date entered, so today’s date is used.':
        'बेचने दी तरीक नेईं भरी, इस करी अज्ज दी तरीक लैती गेदी ऐ।',
    'You bought after the record date, so this record date does not touch the sale.':
        'तुसें रिकॉर्ड तरीक दे बाद खरीदेआ, इस करी एह् रिकॉर्ड तरीक इस बिक्री पर असर नेईं पांदी।',
    'You sold before the record date.':
        'तुसें रिकॉर्ड तरीक थमां पैह्\u200cलें बेचेआ।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'डिविडेंड जां आमदनी पर तुंदे हत्थ च टैक्स लगदा ऐ, इस करी धारा 175(8) लागू नेईं होंदी।',
    'No dividend or income was received on these, so nothing is ignored.':
        'इंदे पर कोई डिविडेंड जां आमदनी नेईं मिली, इस करी किश बी नेईं छोड़ेआ जंदा।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'तुंदे कोल हून कोई बोनस शेयर जां यूनिट नेईं बचेआ, इस करी धारा 175(9) लागू नेईं होंदी।',
    'Exempt dividend or income':
        'टैक्स-मुक्त डिविडेंड जां आमदनी',
    'Dividend or income (taxed)':
        'डिविडेंड जां आमदनी (टैक्स जोग)',
    'Loss ignored':
        'छोड़ेआ गेदा घाटा',
    'Loss you can still set off':
        'घाटा जिसी तुस अजें बी सैट ऑफ (set off) करी सकदे ओ',
    'Cost of the bonus shares or units you hold':
        'तुंदे कोल पेदे बोनस शेयरें जां यूनिटें दी लागत',
    'Cost per bonus share or unit':
        'हर बोनस शेयर जां यूनिट दी लागत',
    'Buying window':
        'खरीद दी मुद्दत',
    'Selling window':
        'बिक्री दी मुद्दत',
    'Safe to sell from':
        'इस तरीक थमां बेचना सुरक्षत',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'धारा 175(9) लागू होंदी ऐ: पूरा घाटा छोड़ेआ जंदा ऐ ते तुंदे बोनस शेयरें जां यूनिटें दी लागत बनी जंदा ऐ।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'धारा 175(8) लागू होंदी ऐ: टैक्स-मुक्त डिविडेंड जां आमदनी दी रकम तगर घाटा छोड़ेआ जंदा ऐ।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'घाटे दा सिर्फ टैक्स-मुक्त डिविडेंड जां आमदनी तगर दा हिस्सा छोड़ेआ जंदा ऐ; बाकी पूंजीगत घाटे दे रूप च गिनेआ जंदा ऐ।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'जदूं तुस बोनस शेयर जां यूनिट बेचगे ओ, एह् लागत बिक्री मुल्ल चा घटग, इस करी छोड़ेआ गेदा घाटा उसलै परतोई औंदा ऐ।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        "अधिनियम एह् नेईं दसदा जे लागत बोनस शेयरें जां यूनिटें पर कि'यां बंडी जा; इत्थें बराबर बंडी गेदी ऐ।",
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        "रिकॉर्ड तरीक पर, जां कुसै मुद्दत दे आखरी दिन दी खरीद जां बिक्री इत्थें मुद्दत दे अंदर गिनी गेदी ऐ; अधिनियम एह् नेईं दसदा जे दिन कि'यां गिने जान।",
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 गी खरीदेआ, खरीद दी मुद्दत थमां पैह्\u200cलें, जेह्\u200cड़ी $2 गी शुरू होंदी ऐ।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 गी बेचेआ, बिक्री दी मुद्दत दे बाद, जेह्\u200cड़ी $2 गी मुक्कदी ऐ।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'तुंदा घाटा गिनेआ जंदा ऐ: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'छोड़ेआ गेदा घाटा: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     "टैक्स ब'रा $1 च एह् घाटा बुक करने कन्नै कम्म नेईं बनदा: एह् छोड़ेआ जंदा ऐ। $2 थमां बिक्री नियम थमां बाह्\u200cर ऐ, टैक्स ब'रा $3 च।"),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     "$1 थमां बिक्री नियम थमां बाह्\u200cर ऐ ते फ्ही बी टैक्स ब'रा $2 च गै औंदी ऐ।"),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 थमां पैह्\u200cलें दी बिक्री आस्तै आमदनी कर अधिनियम, $2 दी धारा 94(7) ते (8) च इस्सै चाल्ली दे नियम हे।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 थमां $2 तगर'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'खरीद दी मुद्दत: $1 थमां $2 तगर'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'बिक्री दी मुद्दत: $1 थमां $2 तगर'),
    (r"^Safe to sell from: " + D + r"$",
     'इस तरीक थमां बेचना सुरक्षत: $1'),
]
