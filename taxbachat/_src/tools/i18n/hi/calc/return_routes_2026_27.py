"""hi page hi/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 का रिटर्न: रास्ते, फ़ीस और ब्याज',
    title='2026-27 का रिटर्न छूटा या ग़लत? रास्ते, फ़ीस और ब्याज' + " | " + C.SITE_NAME,
    desc='2026-27 का रिटर्न छूटा या ग़लत है? किसी तारीख़ पर देखें: आख़िरी तारीख़, विलंबित, संशोधित और अद्यतन रिटर्न का समय, लेट फ़ीस और ब्याज।',
    blurb='2026-27 का रिटर्न छूट गया या उसमें ग़लती मिली? अप्रैल 2027 से किसी तारीख़ पर खुले रास्ते: विलंबित, संशोधित या अद्यतन रिटर्न, फ़ीस और ब्याज।',
    h1='2026-27 का रिटर्न छूटा या ग़लत? आपके रास्ते, फ़ीस और ब्याज',
    lede='कर वर्ष 2026-27 आयकर अधिनियम, 2025 के तहत पहला साल है, और इसका रिटर्न अप्रैल 2027 से भरा जा सकता है। बताएँ कि आपकी आय किस तरह की है, रिटर्न भरा है या नहीं, और उसमें बदलाव चाहिए या नहीं। आपको उस तारीख़ पर खुला रास्ता, उसकी आख़िरी तारीख़, फ़ीस और बिना चुकाए कर पर ब्याज दिखेगा।',
    small='सिर्फ़ कर वर्ष 2026-27 और आम मामलों के लिए: ऐसा साल नहीं जिसका निर्धारण (assessment), तलाशी या सर्वे चल रहा हो, और ट्रांसफ़र प्राइसिंग रिपोर्ट वाला मामला नहीं। ' + SHORT,
    secs=[
        ('2026-27 के रास्ते और तारीख़ें', [
            'मूल रिटर्न (धारा 263(1)): 31 जुलाई 2027 तक; बिना ऑडिट वाली कारोबारी आय हो तो 31 अगस्त 2027, ऑडिट हो तो 31 अक्टूबर 2027। कोई फ़ीस नहीं।',
            'विलंबित रिटर्न (धारा 263(4)): 31 दिसंबर 2027 तक, यानी कर वर्ष ख़त्म होने के नौ महीने के अंदर। लेट फ़ीस: कुल आय ₹5 लाख तक हो तो ₹1,000, उससे ऊपर ₹5,000 (धारा 428(a)), साथ में बिना चुकाए कर पर 1% महीने का ब्याज (धारा 423)।',
            'संशोधित रिटर्न (धारा 263(5), वित्त अधिनियम, 2026 से बदली): 31 मार्च 2028 तक, यानी कर वर्ष ख़त्म होने के बारह महीने के अंदर। 31 दिसंबर 2027 के बाद वही फ़ीस लगती है (धारा 428(b))।',
            'अद्यतन रिटर्न (धारा 263(6)): 31 मार्च 2032 तक, अगले वित्त वर्ष के अंत से 48 महीने, कर और ब्याज के 25% से 70% तक अतिरिक्त कर के साथ।',
        ]),
        ('कैसे इस्तेमाल करें', [
            'अपनी आय का प्रकार चुनें, बताएँ कि रिटर्न भरा है या नहीं, और उसमें बदलाव चाहिए या नहीं।',
            'चाहें तो कुल आय और बिना चुकाया कर डालें: आय से फ़ीस तय होती है, बकाया कर से ब्याज।',
            'तारीख़ खाली छोड़ें तो भारत की आज की तारीख़ ली जाती है; 31 मार्च 2027 के बाद की कोई तारीख़ चुनकर देखें कि तब क्या खुला रहेगा।',
        ]),
        ('ध्यान रखें', [
            '2026-27 का रिटर्न कर वर्ष ख़त्म होने (31 मार्च 2027) के बाद ही भरा जा सकता है। 25 दिसंबर 2026 तक पोर्टल पर 2026-27 के फ़ॉर्म नहीं आए थे: भरने से पहले तारीख़ें और फ़ीस वहाँ जाँच लें।',
            'ये तारीख़ें और रक़में अधिनियम को हमारी समझ से पढ़कर दी गई हैं। कोई भी रिटर्न 30 दिन के अंदर ई-वेरिफ़ाई होने पर ही गिना जाता है।',
            'यह पन्ना कुछ फ़ाइल नहीं करता, देरी माफ़ी पर फ़ैसला नहीं करता, और 30 नवंबर वाले ट्रांसफ़र प्राइसिंग मामलों को नहीं देखता।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'आपका 2026-27 का रिटर्न',
    'Your income':
        'आपकी आय',
    'Salary, pension or other income':
        'वेतन, पेंशन या दूसरी आय',
    'Business, no audit':
        'कारोबार, बिना ऑडिट',
    'Accounts audited':
        'खातों का ऑडिट होता है',
    'Filed your 2026-27 return?':
        '2026-27 का रिटर्न भरा है?',
    'Not yet':
        'अभी नहीं',
    'If filed: need to change something?':
        'भरा है तो: कुछ बदलना है?',
    'Correct a mistake or add income':
        'ग़लती सुधारनी है या आय जोड़नी है',
    'Fee and interest':
        'फ़ीस और ब्याज',
    'Total income for 2026-27':
        '2026-27 की कुल आय',
    'Tax unpaid at the due date':
        'तय तारीख़ पर बिना चुकाया कर',
    'Your tax less TDS and advance tax':
        'आपका कर, TDS और अग्रिम कर घटाकर',
    'Check another date':
        'कोई और तारीख़ जाँचें',
    'Blank is today; pick a date to plan ahead':
        'खाली छोड़ें तो आज की तारीख़; आगे की योजना के लिए तारीख़ चुनें',
    'Your routes':
        'आपके रास्ते',
    'Choose whether you filed your 2026-27 return.':
        'चुनें कि आपने 2026-27 का रिटर्न भरा है या नहीं।',
    'Work out the late fee and interest':
        'लेट फ़ीस और ब्याज निकालें',
    'Work out the tax on an updated return':
        'अद्यतन रिटर्न पर कर निकालें',
    '1 day left':
        '1 दिन बचा',
    'today is the last day':
        'आज आख़िरी दिन है',
    'Every window for 2026-27 has closed.':
        '2026-27 के सारे रास्ते बंद हो चुके हैं।',
    'Enter the tax unpaid at the due date to see the interest.':
        'ब्याज देखने के लिए तय तारीख़ पर बिना चुकाया कर डालें।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्यतन रिटर्न सिर्फ़ आय या कर जोड़ सकता है। जिस ग़लती से आपका कर घटता, वह इस तरह नहीं सुधर सकती।',
    'Route':
        'रास्ता',
    'On this date':
        'इस तारीख़ पर',
    'Cost':
        'ख़र्च',
    'Original return':
        'मूल रिटर्न',
    'Belated return (not filed)':
        'विलंबित रिटर्न (नहीं भरा)',
    'Revised return (filed)':
        'संशोधित रिटर्न (भरा हुआ)',
    'Updated return':
        'अद्यतन रिटर्न',
    'No fee':
        'कोई फ़ीस नहीं',
    'Fee by income':
        'फ़ीस आय के हिसाब से',
    'Fee by income, plus interest':
        'फ़ीस आय के हिसाब से, साथ में ब्याज',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'इससे तय होता है कि फ़ीस $1 होगी या $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 तक की आय पर $1 और उससे ऊपर $3 (अगर रिटर्न भरना ज़रूरी नहीं था तो कोई फ़ीस नहीं)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 तक की आय पर $1 और उससे ऊपर $3'),
    ('^(\\d+) days left$',
     '$1 दिन बचे'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'कुछ भरना नहीं है: $1आपका रिटर्न सही रहेगा$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 के सारे रास्ते बंद हो चुके हैं: $1चार्टर्ड अकाउंटेंट से बात करें$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'कर वर्ष 2026-27 $1 को ख़त्म होता है: $2आपका रिटर्न $3 तक भरना है$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'आपका रिटर्न $1 तक भरना है: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'विलंबित रिटर्न $1 तक खुला है: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'विलंबित रिटर्न का समय $1 को ख़त्म हुआ: $2अद्यतन रिटर्न या देरी माफ़ी$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपना रिटर्न संशोधित करें: $1$2 तक खुला$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'संशोधन $1 को बंद हुआ: $2अद्यतन रिटर्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 का रिटर्न कर वर्ष ख़त्म होने के बाद ही भरा जा सकता है, जब ई-फ़ाइलिंग पोर्टल पर उसके फ़ॉर्म आ जाएँ। $1 तक भरें तो न लेट फ़ीस लगेगी, न देर से भरने का ब्याज।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 तक भरें तो न लेट फ़ीस लगेगी, न देर से भरने का ब्याज।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'तय तारीख़ $1 थी। अब भरे रिटर्न पर $2 की लेट फ़ीस (धारा 428(a)) लगती है, और तय तारीख़ पर बिना चुकाए कर पर हर महीने या उसके हिस्से के लिए $3 ब्याज (धारा 423)। $4लेट फ़ाइलिंग फ़ीस कैलकुलेटर$5 देखें।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 का अद्यतन रिटर्न (धारा 263(6)) $1 तक खुला है। इसमें कर जुड़ना चाहिए: यह आपका कर नहीं घटा सकता, रिफ़ंड नहीं बढ़ा सकता, और साल में एक ही होता है। $2 तक भरें तो कर और ब्याज का $3 अतिरिक्त कर लगता है (धारा 267(5))। $4अद्यतन रिटर्न कैलकुलेटर$5 देखें।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'देरी माफ़ी के बाद रिटर्न: रिफ़ंड लेना हो या घाटा आगे ले जाना हो, और असली मजबूरी हो, तो आप देरी माफ़ी (condonation) माँग सकते हैं और मंज़ूरी मिलने के बाद ही रिटर्न भर सकते हैं। रिटर्न फ़ाइलिंग गाइड में $1देरी माफ़ी के बाद फ़ाइलिंग$2 देखें।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 तक संशोधित करें तो कोई फ़ीस नहीं; यह कर वर्ष ख़त्म होने के नौ महीने बाद की तारीख़ है। उसके बाद फ़ीस $2 है (धारा 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 के बाद, यानी कर वर्ष ख़त्म होने के नौ महीने बाद, संशोधित रिटर्न पर $2 की फ़ीस लगती है (धारा 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'संशोधित रिटर्न आपके भरे रिटर्न की जगह लेता है: आय, कटौतियाँ, TDS क्रेडिट या विवरण। $1संशोधित रिटर्न जाँच$2 देखें।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'कोई ग़लती मिले तो संशोधित रिटर्न $1 तक खुला है। $2संशोधित रिटर्न जाँच$3 देखें।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'संशोधन $1 को बंद हुआ। कोई छूटी आय मिले तो अद्यतन रिटर्न $2 तक खुला है।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'अद्यतन रिटर्न का समय $1 तक था। उसके बाद भी विभाग दोबारा निर्धारण कर सकता है।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तारीख़ छूटी तो विलंबित रिटर्न $1 तक खुला है, $2 की लेट फ़ीस (धारा 428(a)) और बिना चुकाए कर पर $3 महीने के ब्याज (धारा 423) के साथ।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 बकाया कर पर ब्याज: $4 तक $3 महीने का $2, और $6 को भरें तो $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 तक खुला (भरे हुए रिटर्न के बाद शायद $2 के अगले दिन से ही: पोर्टल पर जाँचें)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 तक खुला'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 से बंद'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 के अगले दिन से'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 फ़ीस, साथ में ब्याज'),
    ('^(₹[\\d,]+) fee$',
     '$1 फ़ीस'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 तक कोई फ़ीस नहीं'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 से $2 तक अतिरिक्त कर'),
    ('^(\\d+%) more tax$',
     '$1 अतिरिक्त कर'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 की तारीख़ पर जाँचा गया। कोई भी रिटर्न $2 दिन के अंदर ई-वेरिफ़ाई करें, वरना वह न भरा माना जाता है। यह जानकारी है, सलाह नहीं: जिस साल का निर्धारण चल रहा हो, उसके लिए चार्टर्ड अकाउंटेंट से पूछें।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 के मेरे रिटर्न के रास्ते: $1'),
]
