"""mai page mai/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 क रिटर्न: रस्ता, फीस आ सूद',
    title='2026-27 क रिटर्न छूटल वा गलत? रस्ता, फीस आ सूद' + " | " + C.SITE_NAME,
    desc='2026-27 क रिटर्न छूटि गेल वा गलत अछि? कोनो तारीख पर देखू: अंतिम तारीख, विलंबित, संशोधित आ अद्यतन रिटर्नक समय, लेट फीस आ सूद।',
    blurb='2026-27 क रिटर्न भरब छूटि गेल वा ओहिमे गलती भेटल? अप्रैल 2027 सँ कोनो तारीख पर खुजल रस्ता: विलंबित, संशोधित वा अद्यतन रिटर्न, फीस आ सूद।',
    h1='2026-27 क रिटर्न छूटल वा गलत? अहाँक रस्ता, फीस आ सूद',
    lede='कर वर्ष 2026-27 आयकर अधिनियम, 2025 क तहत पहिल साल अछि, आ एकर रिटर्न अप्रैल 2027 सँ भरल जा सकत। कहू जे अहाँक आय कोन तरहक अछि, रिटर्न भरलहुँ वा नहि, आ ओहिमे बदलाव चाही वा नहि। अहाँकेँ ओहि तारीख पर खुजल रस्ता, ओकर अंतिम तारीख, फीस आ नहि चुकाओल करक सूद देखाएत।',
    small='मात्र कर वर्ष 2026-27 आ सामान्य मामला लेल: एहन साल नहि जकर निर्धारण (assessment), तलाशी वा सर्वे चलि रहल हो, आ ट्रांसफर प्राइसिंग रिपोर्ट बला मामला नहि। ' + SHORT,
    secs=[
        ('2026-27 क रस्ता आ तारीख', [
            'मूल रिटर्न (धारा 263(1)): 31 जुलाई 2027 धरि; बिना ऑडिट बला कारोबारी आय हो तँ 31 अगस्त 2027, ऑडिट हो तँ 31 अक्टूबर 2027। कोनो फीस नहि।',
            'विलंबित रिटर्न (धारा 263(4)): 31 दिसम्बर 2027 धरि, माने कर वर्ष खतम भेलाक नौ मास भीतर। लेट फीस: कुल आय ₹5 लाख धरि हो तँ ₹1,000, ओहिसँ बेसी ₹5,000 (धारा 428(a)), संगहि नहि चुकाओल कर पर मासिक 1% सूद (धारा 423)।',
            'संशोधित रिटर्न (धारा 263(5), वित्त अधिनियम, 2026 सँ बदलल): 31 मार्च 2028 धरि, माने कर वर्ष खतम भेलाक बारह मास भीतर। 31 दिसम्बर 2027 क बाद वैह फीस लगैत अछि (धारा 428(b))।',
            'अद्यतन रिटर्न (धारा 263(6)): 31 मार्च 2032 धरि, अगिला वित्त वर्षक अंत सँ 48 मास, कर आ सूदक 25% सँ 70% धरि अतिरिक्त करक संग।',
        ]),
        ('केना उपयोग करी', [
            'अपन आयक प्रकार चुनू, कहू जे रिटर्न भरलहुँ वा नहि आ ओहिमे बदलाव चाही वा नहि।',
            'चाही तँ कुल आय आ नहि चुकाओल कर लिखू: आय सँ फीस तय होइत अछि, बकाया कर सँ सूद।',
            'तारीख खाली छोड़ू तँ भारतक आजुक तारीख लेल जाइत अछि; 31 मार्च 2027 क बादक कोनो तारीख चुनि देखू जे तखन की खुजल रहत।',
        ]),
        ('ध्यान राखू', [
            '2026-27 क रिटर्न कर वर्ष खतम भेलाक (31 मार्च 2027) बादे भरल जा सकैत अछि। 25 दिसम्बर 2026 धरि पोर्टल पर 2026-27 क फॉर्म नहि आएल छल: भरबा सँ पहिने तारीख आ फीस ओतहि जाँचि लिअ।',
            "ई तारीख आ रकम अधिनियमकेँ हमर बुझबा सँ पढ़ि क' देल गेल अछि। कोनो रिटर्न 30 दिनक भीतर ई-वेरिफाई भेले पर गानल जाइत अछि।",
            'ई पन्ना किछु फाइल नहि करैत अछि, देरीक माफी पर निर्णय नहि करैत अछि, आ 30 नवंबर बला ट्रांसफर प्राइसिंग मामला नहि देखैत अछि।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'अहाँक 2026-27 क रिटर्न',
    'Your income':
        'अहाँक आय',
    'Salary, pension or other income':
        'वेतन, पेंशन वा आन आय',
    'Business, no audit':
        'कारोबार, बिना ऑडिट',
    'Accounts audited':
        'खाताक ऑडिट होइत अछि',
    'Filed your 2026-27 return?':
        '2026-27 क रिटर्न भरलहुँ?',
    'Not yet':
        'एखन नहि',
    'If filed: need to change something?':
        'भरलहुँ तँ: किछु बदलबाक अछि?',
    'Correct a mistake or add income':
        'गलती सुधारबाक अछि वा आय जोड़बाक अछि',
    'Fee and interest':
        'फीस आ सूद',
    'Total income for 2026-27':
        '2026-27 क कुल आय',
    'Tax unpaid at the due date':
        'अंतिम तारीख पर नहि चुकाओल कर',
    'Your tax less TDS and advance tax':
        "अहाँक कर, TDS आ अग्रिम कर घटा क'",
    'Check another date':
        'कोनो आन तारीख जाँचू',
    'Blank is today; pick a date to plan ahead':
        'खाली छोड़ू तँ आजुक तारीख; आगाँक योजना लेल तारीख चुनू',
    'Your routes':
        'अहाँक रस्ता',
    'Choose whether you filed your 2026-27 return.':
        'चुनू जे अहाँ 2026-27 क रिटर्न भरलहुँ वा नहि।',
    'Work out the late fee and interest':
        'लेट फीस आ सूद निकालू',
    'Work out the tax on an updated return':
        'अद्यतन रिटर्न पर कर निकालू',
    '1 day left':
        '1 दिन बाँचल',
    'today is the last day':
        'आइ अंतिम दिन अछि',
    'Every window for 2026-27 has closed.':
        "2026-27 क सभ रस्ता बंद भ' गेल अछि।",
    'Enter the tax unpaid at the due date to see the interest.':
        'सूद देखबा लेल अंतिम तारीख पर नहि चुकाओल कर लिखू।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्यतन रिटर्न मात्र आय वा कर जोड़ि सकैत अछि। जाहि गलती सँ अहाँक कर घटैत, से एहि तरहेँ नहि सुधरि सकैत अछि।',
    'Route':
        'रस्ता',
    'On this date':
        'एहि तारीख पर',
    'Cost':
        'खर्च',
    'Original return':
        'मूल रिटर्न',
    'Belated return (not filed)':
        'विलंबित रिटर्न (नहि भरल)',
    'Revised return (filed)':
        'संशोधित रिटर्न (भरल)',
    'Updated return':
        'अद्यतन रिटर्न',
    'No fee':
        'कोनो फीस नहि',
    'Fee by income':
        'आयक हिसाबेँ फीस',
    'Fee by income, plus interest':
        'आयक हिसाबेँ फीस, संगहि सूद',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'एहि सँ तय होइत अछि जे फीस $1 होएत वा $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 धरिक आय पर $1 आ ओहिसँ बेसी पर $3 (रिटर्न भरब जरूरी नहि छल तँ कोनो फीस नहि)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 धरिक आय पर $1 आ ओहिसँ बेसी पर $3'),
    ('^(\\d+) days left$',
     '$1 दिन बाँचल'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'किछु भरबाक नहि: $1अहाँक रिटर्न जहिना अछि तहिना रहत$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     "2026-27 क सभ रस्ता बंद भ' गेल अछि: $1चार्टर्ड अकाउंटेंट सँ बात करू$2"),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'कर वर्ष 2026-27 $1 केँ खतम होइत अछि: $2अहाँक रिटर्न $3 धरि भरबाक अछि$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'अहाँक रिटर्न $1 धरि भरबाक अछि: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'विलंबित रिटर्न $1 धरि खुजल अछि: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'विलंबित रिटर्नक समय $1 केँ खतम भेल: $2अद्यतन रिटर्न वा देरीक माफी$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपन रिटर्न संशोधित करू: $1$2 धरि खुजल$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'संशोधनक समय $1 केँ खतम भेल: $2अद्यतन रिटर्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 क रिटर्न कर वर्ष खतम भेलाक बादे, ई-फाइलिंग पोर्टल पर ओकर फॉर्म अएला पर भरल जा सकैत अछि। $1 धरि भरब तँ ने लेट फीस लागत, ने देरीक सूद।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 धरि भरब तँ ने लेट फीस लागत, ने देरीक सूद।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'अंतिम तारीख $1 छल। आब भरल रिटर्न पर $2 लेट फीस (धारा 428(a)) लगैत अछि, आ अंतिम तारीख पर नहि चुकाओल कर पर प्रत्येक मास वा ओकर भाग लेल $3 सूद (धारा 423)। $4लेट फाइलिंग फीस कैलकुलेटर$5 देखू।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 क अद्यतन रिटर्न (धारा 263(6)) $1 धरि खुजल अछि। एहिमे कर बढ़बाक चाही: ई अहाँक कर नहि घटा सकैत अछि, रिफंड नहि बढ़ा सकैत अछि, आ सालमे एकेटा होइत अछि। $2 धरि भरब तँ कर आ सूदक $3 अतिरिक्त कर लगैत अछि (धारा 267(5))। $4अद्यतन रिटर्न कैलकुलेटर$5 देखू।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     "देरीक माफीक बाद रिटर्न: रिफंड लेबाक हो वा घाटा आगाँ ल' जेबाक हो, आ सच्चा मजबूरी हो, तँ अहाँ देरीक माफी (condonation) माँगि सकैत छी आ मंजूरी भेटलाक बादे रिटर्न भरि सकैत छी। रिटर्न फाइलिंग गाइडमे $1देरीक माफीक बाद फाइलिंग$2 देखू।"),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 धरि संशोधित करब तँ कोनो फीस नहि; ई कर वर्ष खतम भेलाक नौ मास बादक तारीख अछि। ओकर बाद फीस $2 अछि (धारा 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 क बाद, माने कर वर्ष खतम भेलाक नौ मास बाद, संशोधित रिटर्न पर $2 फीस लगैत अछि (धारा 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'संशोधित रिटर्न अहाँक भरल रिटर्नक जगह लैत अछि: आय, कटौती, TDS क्रेडिट वा विवरण। $1संशोधित रिटर्न जाँच$2 देखू।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'कोनो गलती भेटय तँ संशोधित रिटर्न $1 धरि खुजल अछि। $2संशोधित रिटर्न जाँच$3 देखू।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'संशोधनक समय $1 केँ खतम भेल। कोनो छूटल आय भेटय तँ अद्यतन रिटर्न $2 धरि खुजल अछि।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     "अद्यतन रिटर्नक समय $1 धरि छल। ओकर बादो विभाग फेर सँ निर्धारण क' सकैत अछि।"),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तारीख छूटल तँ विलंबित रिटर्न $1 धरि खुजल अछि, $2 लेट फीस (धारा 428(a)) आ नहि चुकाओल कर पर मासिक $3 सूद (धारा 423) क संग।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 बकाया कर पर सूद: $4 धरि $3 मासक $2, आ $6 केँ भरब तँ $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 धरि खुजल (भरल रिटर्नक बाद शायद $2 क अगिला दिन सँ: पोर्टल पर जाँचू)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 धरि खुजल'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सँ बंद'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 क अगिला दिन सँ'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 फीस, संगहि सूद'),
    ('^(₹[\\d,]+) fee$',
     '$1 फीस'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 धरि कोनो फीस नहि'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 सँ $2 धरि अतिरिक्त कर'),
    ('^(\\d+%) more tax$',
     '$1 अतिरिक्त कर'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 क तारीख पर जाँचल गेल। कोनो रिटर्न $2 दिनक भीतर ई-वेरिफाई करू, नहि तँ ओ नहि भरल मानल जाइत अछि। ई जानकारी अछि, सलाह नहि: जाहि सालक निर्धारण चलि रहल हो, ओकरा लेल चार्टर्ड अकाउंटेंट सँ पुछू।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 क रिटर्न लेल हमर रस्ता: $1'),
]
