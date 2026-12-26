"""doi page doi/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 दा रिटर्न: रस्ते, फीस ते ब्याज',
    title='2026-27 दा रिटर्न रेई गेआ जां गलत? रस्ते, फीस ते ब्याज' + " | " + C.SITE_NAME,
    desc='2026-27 दा रिटर्न रेई गेआ जां गलत ऐ? कुसै तरीक पर दिक्खो: आखरी तरीक, विलंबित, संशोधित ते अद्यतन रिटर्न दा समां, लेट फीस ते ब्याज।',
    blurb='2026-27 दा रिटर्न भरना रेई गेआ जां उस च गलती लब्भी? अप्रैल 2027 थमां कुसै तरीक पर खुल्ले रस्ते: विलंबित, संशोधित जां अद्यतन रिटर्न, फीस ते ब्याज।',
    h1='2026-27 दा रिटर्न रेई गेआ जां गलत? तुंदे रस्ते, फीस ते ब्याज',
    lede="टैक्स ब'रा 2026-27 आयकर अधिनियम, 2025 हेठ पैहला ब'रा ऐ, ते इसदा रिटर्न अप्रैल 2027 थमां भरेआ जाई सकग। दस्सो जे तुंदी आमदनी कुस किस्म दी ऐ, रिटर्न भरेआ ऐ जां नेईं, ते उस च बदलाऽ चाहीदा ऐ जां नेईं। तुसेंगी उस तरीक पर खुल्ला रस्ता, उसदी आखरी तरीक, फीस ते नेईं चुकाए दे टैक्स पर ब्याज लब्भग।",
    small="सिर्फ टैक्स ब'रा 2026-27 ते आम मामलें आस्तै: ऐसा ब'रा नेईं जिसदा निर्धारण (assessment), तलाशी जां सर्वे चला दा होऐ, ते ट्रांसफर प्राइसिंग रिपोर्ट आह्ला मामला नेईं। " + SHORT,
    secs=[
        ('2026-27 दे रस्ते ते तरीकां', [
            'मूल रिटर्न (धारा 263(1)): 31 जुलाई 2027 तगर; बिना ऑडिट आह्ली कारोबारी आमदनी होऐ तां 31 अगस्त 2027, ऑडिट होऐ तां 31 अक्टूबर 2027। कोई फीस नेईं।',
            "विलंबित रिटर्न (धारा 263(4)): 31 दिसंबर 2027 तगर, यानी टैक्स ब'रा मुक्कने दे नौ म्हीनें अंदर। लेट फीस: कुल आमदनी ₹5 लाख तगर होऐ तां ₹1,000, उस शा मती ₹5,000 (धारा 428(a)), कन्नै नेईं चुकाए दे टैक्स पर म्हीने दा 1% ब्याज (धारा 423)।",
            "संशोधित रिटर्न (धारा 263(5), वित्त अधिनियम, 2026 कन्नै बदली दी): 31 मार्च 2028 तगर, यानी टैक्स ब'रा मुक्कने दे बारां म्हीनें अंदर। 31 दिसंबर 2027 दे बाद ऊऐ फीस लगदी ऐ (धारा 428(b))।",
            "अद्यतन रिटर्न (धारा 263(6)): 31 मार्च 2032 तगर, अगले वित्त ब'रे दे अंत थमां 48 म्हीने, टैक्स ते ब्याज दे 25% थमां 70% तगर अतिरिक्त टैक्स कन्नै।",
        ]),
        ('किस चाल्ली बरतो', [
            'अपनी आमदनी दी किस्म चुनो, दस्सो जे रिटर्न भरेआ ऐ जां नेईं ते उस च बदलाऽ चाहीदा ऐ जां नेईं।',
            'चाहो तां कुल आमदनी ते नेईं चुकाया टैक्स पाओ: आमदनी कन्नै फीस तैह होंदी ऐ, बकाया टैक्स कन्नै ब्याज।',
            'तरीक खाल्ली छोड़ो तां भारत दी अज्जै दी तरीक लैती जंदी ऐ; 31 मार्च 2027 दे बाद दी कोई तरीक चुनियै दिक्खो जे उसलै केह् खुल्ला रौह्ग।',
        ]),
        ('ध्यान रक्खो', [
            "2026-27 दा रिटर्न टैक्स ब'रा मुक्कने (31 मार्च 2027) दे बाद गै भरेआ जाई सकदा ऐ। 25 दिसंबर 2026 तगर पोर्टल पर 2026-27 दे फार्म नेईं आए हे: भरने शा पैह्लें तरीकां ते फीस उत्थें जांची लैओ।",
            'एह् तरीकां ते रकमां अधिनियम गी साढ़ी समझ मताबक पढ़ियै दित्तियां गेदियां न। कोई बी रिटर्न 30 दिनें अंदर ई-वेरिफाई होने पर गै गिनेआ जंदा ऐ।',
            'एह् सफा किश बी फाइल नेईं करदा, देरी दी माफी पर फैसला नेईं करदा, ते 30 नवंबर आह्ले ट्रांसफर प्राइसिंग मामले नेईं दिखदा।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'तुंदा 2026-27 दा रिटर्न',
    'Your income':
        'तुंदी आमदनी',
    'Salary, pension or other income':
        'तनखाह्, पेंशन जां होर आमदनी',
    'Business, no audit':
        'कारोबार, बिना ऑडिट',
    'Accounts audited':
        'खातें दा ऑडिट होंदा ऐ',
    'Filed your 2026-27 return?':
        '2026-27 दा रिटर्न भरेआ ऐ?',
    'Not yet':
        'अजें नेईं',
    'If filed: need to change something?':
        'भरेआ ऐ तां: किश बदलना ऐ?',
    'Correct a mistake or add income':
        'गलती ठीक करनी ऐ जां आमदनी जोड़नी ऐ',
    'Fee and interest':
        'फीस ते ब्याज',
    'Total income for 2026-27':
        '2026-27 दी कुल आमदनी',
    'Tax unpaid at the due date':
        'आखरी तरीक पर नेईं चुकाया टैक्स',
    'Your tax less TDS and advance tax':
        'तुंदा टैक्स, TDS ते पेशगी टैक्स घटाइयै',
    'Check another date':
        'कोई होर तरीक जांचो',
    'Blank is today; pick a date to plan ahead':
        'खाल्ली छोड़ो तां अज्जै दी तरीक; अग्गें दी योजना आस्तै तरीक चुनो',
    'Your routes':
        'तुंदे रस्ते',
    'Choose whether you filed your 2026-27 return.':
        'चुनो जे तुसें 2026-27 दा रिटर्न भरेआ ऐ जां नेईं।',
    'Work out the late fee and interest':
        'लेट फीस ते ब्याज कड्ढो',
    'Work out the tax on an updated return':
        'अद्यतन रिटर्न पर टैक्स कड्ढो',
    '1 day left':
        '1 दिन बाकी',
    'today is the last day':
        'अज्ज आखरी दिन ऐ',
    'Every window for 2026-27 has closed.':
        '2026-27 दे सारे रस्ते बंद होई चुके न।',
    'Enter the tax unpaid at the due date to see the interest.':
        'ब्याज दिक्खने आस्तै आखरी तरीक पर नेईं चुकाया टैक्स पाओ।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्यतन रिटर्न सिर्फ आमदनी जां टैक्स जोड़ी सकदा ऐ। जिस गलती कन्नै तुंदा टैक्स घटदा, ओह् इस चाल्ली ठीक नेईं होई सकदी।',
    'Route':
        'रस्ता',
    'On this date':
        'इस तरीक पर',
    'Cost':
        'खर्चा',
    'Original return':
        'मूल रिटर्न',
    'Belated return (not filed)':
        'विलंबित रिटर्न (नेईं भरेआ)',
    'Revised return (filed)':
        'संशोधित रिटर्न (भरे दा)',
    'Updated return':
        'अद्यतन रिटर्न',
    'No fee':
        'कोई फीस नेईं',
    'Fee by income':
        'आमदनी मताबक फीस',
    'Fee by income, plus interest':
        'आमदनी मताबक फीस, कन्नै ब्याज',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'इस कन्नै तैह होंदा ऐ जे फीस $1 होग जां $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 तगर दी आमदनी पर $1 ते उस शा मती पर $3 (जेकर रिटर्न भरना जरूरी नेईं हा तां कोई फीस नेईं)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 तगर दी आमदनी पर $1 ते उस शा मती पर $3'),
    ('^(\\d+) days left$',
     '$1 दिन बाकी'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     "किश भरना नेईं: $1तुंदा रिटर्न जि'यां ऐ उ'आं गै रौह्ग$2"),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 दे सारे रस्ते बंद होई चुके न: $1चार्टर्ड अकाउंटेंट कन्नै गल्ल करो$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     "टैक्स ब'रा 2026-27 $1 गी मुकदा ऐ: $2तुंदा रिटर्न $3 तगर भरना ऐ$4"),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'तुंदा रिटर्न $1 तगर भरना ऐ: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'विलंबित रिटर्न $1 तगर खुल्ला ऐ: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'विलंबित रिटर्न दा समां $1 गी मुक्की गेआ: $2अद्यतन रिटर्न जां देरी दी माफी$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपना रिटर्न संशोधित करो: $1$2 तगर खुल्ला$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'संशोधन दा समां $1 गी मुक्की गेआ: $2अद्यतन रिटर्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     "2026-27 दा रिटर्न टैक्स ब'रा मुक्कने दे बाद गै, ई-फाइलिंग पोर्टल पर उसदे फार्म औने पर भरेआ जाई सकदा ऐ। $1 तगर भरो तां नां लेट फीस लग्गग, नां देरी दा ब्याज।"),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 तगर भरो तां नां लेट फीस लग्गग, नां देरी दा ब्याज।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'आखरी तरीक $1 ही। हून भरे दे रिटर्न पर $2 लेट फीस (धारा 428(a)) लगदी ऐ, ते आखरी तरीक पर नेईं चुकाए दे टैक्स पर हर म्हीने जां उसदे हिस्से आस्तै $3 ब्याज (धारा 423)। $4लेट फाइलिंग फीस कैलकुलेटर$5 दिक्खो।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     "2026-27 दा अद्यतन रिटर्न (धारा 263(6)) $1 तगर खुल्ला ऐ। इस च टैक्स बधना चाहीदा: एह् तुंदा टैक्स नेईं घटाई सकदा, रिफंड नेईं बधाई सकदा, ते ब'रे च इक्कै होंदा ऐ। $2 तगर भरो तां टैक्स ते ब्याज दा $3 अतिरिक्त टैक्स लगदा ऐ (धारा 267(5))। $4अद्यतन रिटर्न कैलकुलेटर$5 दिक्खो।"),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'देरी दी माफी दे बाद रिटर्न: रिफंड लैना होऐ जां घाटा अग्गें लेई जाना होऐ, ते असली मजबूरी होऐ, तां तुस देरी दी माफी (condonation) मंगी सकदे ओ ते मंजूरी दे बाद गै रिटर्न भरी सकदे ओ। रिटर्न फाइलिंग गाइड च $1देरी दी माफी दे बाद फाइलिंग$2 दिक्खो।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     "$1 तगर संशोधित करो तां कोई फीस नेईं; एह् टैक्स ब'रा मुक्कने दे नौ म्हीने बाद दी तरीक ऐ। उसदे बाद फीस $2 ऐ (धारा 428(b))।"),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     "$1 दे बाद, यानी टैक्स ब'रा मुक्कने दे नौ म्हीने बाद, संशोधित रिटर्न पर $2 फीस लगदी ऐ (धारा 428(b))।"),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'संशोधित रिटर्न तुंदे भरे दे रिटर्न दी थाह्र लैंदा ऐ: आमदनी, कटौतियां, TDS क्रेडिट जां ब्यौरा। $1संशोधित रिटर्न जांच$2 दिक्खो।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'कोई गलती लब्भै तां संशोधित रिटर्न $1 तगर खुल्ला ऐ। $2संशोधित रिटर्न जांच$3 दिक्खो।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'संशोधन दा समां $1 गी मुक्की गेआ। कोई छुट्टी दी आमदनी लब्भै तां अद्यतन रिटर्न $2 तगर खुल्ला ऐ।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'अद्यतन रिटर्न दा समां $1 तगर हा। उसदे बाद बी विभाग दबारा निर्धारण करी सकदा ऐ।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तरीक निकली गेई तां विलंबित रिटर्न $1 तगर खुल्ला ऐ, $2 लेट फीस (धारा 428(a)) ते नेईं चुकाए दे टैक्स पर म्हीने दे $3 ब्याज (धारा 423) कन्नै।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 बकाया टैक्स पर ब्याज: $4 तगर $3 म्हीनें दा $2, ते $6 गी भरो तां $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 तगर खुल्ला (भरे दे रिटर्न दे बाद शायद $2 दे अगले दिन थमां गै: पोर्टल पर जांचो)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 तगर खुल्ला'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 थमां बंद'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 दे अगले दिन थमां'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 फीस, कन्नै ब्याज'),
    ('^(₹[\\d,]+) fee$',
     '$1 फीस'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 तगर कोई फीस नेईं'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 थमां $2 तगर अतिरिक्त टैक्स'),
    ('^(\\d+%) more tax$',
     '$1 अतिरिक्त टैक्स'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     "$1 दी तरीक पर जांचेआ। कोई बी रिटर्न $2 दिनें अंदर ई-वेरिफाई करो, नेईं तां ओह् नेईं भरे दा मन्नेआ जंदा ऐ। एह् जानकारी ऐ, सलाह् नेईं: जिस ब'रे दा निर्धारण चला दा होऐ, उस आस्तै चार्टर्ड अकाउंटेंट कोला पुच्छो।"),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 दे रिटर्न आस्तै मेरे रस्ते: $1'),
]
