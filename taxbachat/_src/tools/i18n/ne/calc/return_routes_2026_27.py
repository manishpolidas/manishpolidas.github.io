"""ne page ne/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 को रिटर्न: बाटो, शुल्क र ब्याज',
    title='2026-27 को रिटर्न छुट्यो वा गलत? बाटो, शुल्क र ब्याज' + " | " + C.SITE_NAME,
    desc='2026-27 को रिटर्न छुट्यो वा गलत छ? कुनै मितिमा हेर्नुहोस्: अन्तिम मिति, विलम्बित, संशोधित र अद्यावधिक रिटर्नको समय, ढिला शुल्क र ब्याज।',
    blurb='2026-27 को रिटर्न भर्न छुट्यो वा त्यसमा गल्ती भेटियो? अप्रिल 2027 देखि कुनै मितिमा खुला बाटो: विलम्बित, संशोधित वा अद्यावधिक रिटर्न, शुल्क र ब्याज।',
    h1='2026-27 को रिटर्न छुट्यो वा गलत? तपाईंका बाटो, शुल्क र ब्याज',
    lede='कर वर्ष 2026-27 आयकर ऐन, 2025 अन्तर्गतको पहिलो वर्ष हो, र यसको रिटर्न अप्रिल 2027 देखि भर्न सकिन्छ। तपाईंको आय कस्तो प्रकारको हो, रिटर्न भर्नुभयो कि भएन, र त्यसमा परिवर्तन चाहिन्छ कि चाहिँदैन भन्नुहोस्। त्यस मितिमा खुला बाटो, त्यसको अन्तिम मिति, शुल्क र नतिरेको करमा ब्याज देखिन्छ।',
    small='कर वर्ष 2026-27 र सामान्य मामिलाका लागि मात्र: निर्धारण (assessment), खानतलासी वा सर्वेक्षण चलिरहेको वर्ष होइन, र ट्रान्सफर प्राइसिङ प्रतिवेदन भएको मामिला होइन। ' + SHORT,
    secs=[
        ('2026-27 का बाटो र मितिहरू', [
            'मूल रिटर्न (दफा 263(1)): 31 जुलाई 2027 सम्म; अडिट नभएको व्यवसायको आय भए 31 अगस्ट 2027, अडिट भए 31 अक्टोबर 2027। कुनै शुल्क छैन।',
            'विलम्बित रिटर्न (दफा 263(4)): 31 डिसेम्बर 2027 सम्म, अर्थात् कर वर्ष सकिएको नौ महिनाभित्र। ढिला शुल्क: कुल आय ₹5 लाख सम्म भए ₹1,000, त्यसभन्दा बढी भए ₹5,000 (दफा 428(a)), साथै नतिरेको करमा मासिक 1% ब्याज (दफा 423)।',
            'संशोधित रिटर्न (दफा 263(5), वित्त ऐन, 2026 ले बदलेको): 31 मार्च 2028 सम्म, अर्थात् कर वर्ष सकिएको बाह्र महिनाभित्र। 31 डिसेम्बर 2027 पछि उही शुल्क लाग्छ (दफा 428(b))।',
            'अद्यावधिक रिटर्न (दफा 263(6)): 31 मार्च 2032 सम्म, अर्को आर्थिक वर्षको अन्त्यदेखि 48 महिना, कर र ब्याजको 25% देखि 70% सम्म थप करसहित।',
        ]),
        ('कसरी प्रयोग गर्ने', [
            'आफ्नो आयको प्रकार छान्नुहोस्, रिटर्न भर्नुभयो कि भएन र त्यसमा परिवर्तन चाहिन्छ कि चाहिँदैन भन्नुहोस्।',
            'चाहे कुल आय र नतिरेको कर राख्नुहोस्: आयले शुल्क तय गर्छ, बाँकी करले ब्याज।',
            'मिति खाली छाडे भारतको आजको मिति लिइन्छ; 31 मार्च 2027 पछिको कुनै मिति छानेर त्यतिबेला के खुला रहन्छ हेर्नुहोस्।',
        ]),
        ('ध्यान दिनुहोस्', [
            '2026-27 को रिटर्न कर वर्ष सकिएपछि (31 मार्च 2027) मात्र भर्न सकिन्छ। 25 डिसेम्बर 2026 सम्म पोर्टलमा 2026-27 का फारम आएका थिएनन्: भर्नुअघि मिति र शुल्क त्यहीँ जाँच्नुहोस्।',
            'यी मिति र रकम ऐनलाई हाम्रो बुझाइअनुसार पढेर दिइएका हुन्। जुनसुकै रिटर्न 30 दिनभित्र ई-भेरिफाई भए मात्र गनिन्छ।',
            'यो पृष्ठले केही भर्दैन, ढिलाइ माफीबारे निर्णय गर्दैन, र 30 नोभेम्बरका ट्रान्सफर प्राइसिङ मामिला हेर्दैन।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'तपाईंको 2026-27 को रिटर्न',
    'Your income':
        'तपाईंको आय',
    'Salary, pension or other income':
        'तलब, निवृत्तिभरण वा अन्य आय',
    'Business, no audit':
        'व्यवसाय, अडिट छैन',
    'Accounts audited':
        'हिसाबको अडिट हुन्छ',
    'Filed your 2026-27 return?':
        '2026-27 को रिटर्न भर्नुभयो?',
    'Not yet':
        'अहिलेसम्म छैन',
    'If filed: need to change something?':
        'भर्नुभएको भए: केही बदल्नुपर्छ?',
    'Correct a mistake or add income':
        'गल्ती सच्याउनु वा आय थप्नु छ',
    'Fee and interest':
        'शुल्क र ब्याज',
    'Total income for 2026-27':
        '2026-27 को कुल आय',
    'Tax unpaid at the due date':
        'अन्तिम मितिमा नतिरेको कर',
    'Your tax less TDS and advance tax':
        'तपाईंको करबाट TDS र अग्रिम कर घटाएर',
    'Check another date':
        'अर्को मिति जाँच्नुहोस्',
    'Blank is today; pick a date to plan ahead':
        'खाली छाडे आजको मिति; अगाडिको योजनाका लागि मिति छान्नुहोस्',
    'Your routes':
        'तपाईंका बाटो',
    'Choose whether you filed your 2026-27 return.':
        'तपाईंले 2026-27 को रिटर्न भर्नुभयो कि भएन छान्नुहोस्।',
    'Work out the late fee and interest':
        'ढिला शुल्क र ब्याज निकाल्नुहोस्',
    'Work out the tax on an updated return':
        'अद्यावधिक रिटर्नमा कर निकाल्नुहोस्',
    '1 day left':
        '1 दिन बाँकी',
    'today is the last day':
        'आज अन्तिम दिन हो',
    'Every window for 2026-27 has closed.':
        '2026-27 का सबै बाटो बन्द भइसके।',
    'Enter the tax unpaid at the due date to see the interest.':
        'ब्याज हेर्न अन्तिम मितिमा नतिरेको कर राख्नुहोस्।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्यावधिक रिटर्नले आय वा कर मात्र थप्न सक्छ। जुन गल्तीले तपाईंको कर घट्थ्यो, त्यो यसरी सच्याउन सकिँदैन।',
    'Route':
        'बाटो',
    'On this date':
        'यस मितिमा',
    'Cost':
        'खर्च',
    'Original return':
        'मूल रिटर्न',
    'Belated return (not filed)':
        'विलम्बित रिटर्न (नभरेको)',
    'Revised return (filed)':
        'संशोधित रिटर्न (भरेको)',
    'Updated return':
        'अद्यावधिक रिटर्न',
    'No fee':
        'कुनै शुल्क छैन',
    'Fee by income':
        'आयअनुसार शुल्क',
    'Fee by income, plus interest':
        'आयअनुसार शुल्क, साथै ब्याज',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'यसले शुल्क $1 हुन्छ कि $2 भन्ने तय गर्छ'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 सम्मको आयमा $1 र त्यसभन्दा बढीमा $3 (रिटर्न भर्न अनिवार्य नभए कुनै शुल्क छैन)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 सम्मको आयमा $1 र त्यसभन्दा बढीमा $3'),
    ('^(\\d+) days left$',
     '$1 दिन बाँकी'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'केही भर्नु छैन: $1तपाईंको रिटर्न जस्तो छ त्यस्तै रहन्छ$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 का सबै बाटो बन्द भइसके: $1चार्टर्ड एकाउन्टेन्टसँग कुरा गर्नुहोस्$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'कर वर्ष 2026-27 $1 मा सकिन्छ: $2तपाईंको रिटर्न $3 सम्म भर्नुपर्छ$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'तपाईंको रिटर्न $1 सम्म भर्नुपर्छ: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'विलम्बित रिटर्न $1 सम्म खुला छ: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'विलम्बित रिटर्नको समय $1 मा सकियो: $2अद्यावधिक रिटर्न वा ढिलाइ माफी$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'आफ्नो रिटर्न संशोधन गर्नुहोस्: $1$2 सम्म खुला$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'संशोधनको समय $1 मा सकियो: $2अद्यावधिक रिटर्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 को रिटर्न कर वर्ष सकिएपछि, ई-फाइलिङ पोर्टलमा यसका फारम आएपछि मात्र भर्न सकिन्छ। $1 सम्म भरे न ढिला शुल्क लाग्छ, न ढिलाइको ब्याज।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 सम्म भरे न ढिला शुल्क लाग्छ, न ढिलाइको ब्याज।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'अन्तिम मिति $1 थियो। अहिले भरिने रिटर्नमा $2 ढिला शुल्क (दफा 428(a)) लाग्छ, र अन्तिम मितिमा नतिरेको करमा हरेक महिना वा त्यसको भागका लागि $3 ब्याज (दफा 423)। $4ढिला फाइलिङ शुल्क क्याल्कुलेटर$5 हेर्नुहोस्।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 को अद्यावधिक रिटर्न (दफा 263(6)) $1 सम्म खुला छ। यसमा कर बढ्नुपर्छ: यसले तपाईंको कर घटाउन वा फिर्ता बढाउन सक्दैन, र वर्षमा एउटा मात्र हुन्छ। $2 सम्म भरे कर र ब्याजको $3 थप कर लाग्छ (दफा 267(5))। $4अद्यावधिक रिटर्न क्याल्कुलेटर$5 हेर्नुहोस्।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'ढिलाइ माफीपछि रिटर्न: फिर्ता लिनु छ वा नोक्सानी अगाडि सार्नु छ, र साँच्चिकै बाध्यता छ भने, तपाईं ढिलाइ माफी (condonation) माग्न सक्नुहुन्छ र स्वीकृति पाएपछि मात्र रिटर्न भर्न सक्नुहुन्छ। रिटर्न फाइलिङ गाइडमा $1ढिलाइ माफीपछि फाइलिङ$2 हेर्नुहोस्।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 सम्म संशोधन गरे कुनै शुल्क छैन; यो कर वर्ष सकिएको नौ महिनाको मिति हो। त्यसपछि शुल्क $2 हो (दफा 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 पछि, अर्थात् कर वर्ष सकिएको नौ महिनापछि, संशोधित रिटर्नमा $2 शुल्क लाग्छ (दफा 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'संशोधित रिटर्नले तपाईंले भरेको रिटर्नको ठाउँ लिन्छ: आय, कट्टी, TDS क्रेडिट वा विवरण। $1संशोधित रिटर्न जाँच$2 हेर्नुहोस्।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'कुनै गल्ती भेटिए संशोधित रिटर्न $1 सम्म खुला छ। $2संशोधित रिटर्न जाँच$3 हेर्नुहोस्।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'संशोधनको समय $1 मा सकियो। छुटेको आय भेटिए अद्यावधिक रिटर्न $2 सम्म खुला छ।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'अद्यावधिक रिटर्नको समय $1 सम्म थियो। त्यसपछि पनि विभागले फेरि निर्धारण गर्न सक्छ।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'मिति छुटे विलम्बित रिटर्न $1 सम्म खुला छ, $2 ढिला शुल्क (दफा 428(a)) र नतिरेको करमा मासिक $3 ब्याजसहित (दफा 423)।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 बाँकी करमा ब्याज: $4 सम्म $3 महिनाको $2, र $6 मा भरे $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 सम्म खुला (भरेको रिटर्नपछि सायद $2 को भोलिपल्टदेखि मात्र: पोर्टलमा जाँच्नुहोस्)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सम्म खुला'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 देखि बन्द'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 को भोलिपल्टदेखि'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 शुल्क, साथै ब्याज'),
    ('^(₹[\\d,]+) fee$',
     '$1 शुल्क'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सम्म कुनै शुल्क छैन'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 देखि $2 सम्म थप कर'),
    ('^(\\d+%) more tax$',
     '$1 थप कर'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 को मितिमा जाँचिएको। जुनसुकै रिटर्न $2 दिनभित्र ई-भेरिफाई गर्नुहोस्, नत्र त्यो नभरेको मानिन्छ। यो जानकारी हो, सल्लाह होइन: निर्धारण चलिरहेको वर्षका लागि चार्टर्ड एकाउन्टेन्टलाई सोध्नुहोस्।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 को रिटर्नका लागि मेरा बाटो: $1'),
]
