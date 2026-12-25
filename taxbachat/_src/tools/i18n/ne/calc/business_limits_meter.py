"""Nepali page ne/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='व्यवसायका सीमाको मिटर',
    title=f'व्यवसायका सीमाको मिटर: अडिट, हिसाबकिताब, GST, अनुमानित कर, नेपालीमा, {Y}' + f" | {C.SITE_NAME}",
    desc='अहिलेसम्मका र अपेक्षित प्राप्ति लेख्नुहोस्: अनुमानित कर योजना, कर अडिट, हिसाबकिताब र GST दर्ताका सीमाअघि कति ठाउँ बाँकी छ।',
    blurb='यो वर्ष तपाईंको व्यवसायले कुन सीमा पार गर्\u200dयो, र कति ठाउँ बाँकी छ।',
    h1='व्यवसायका सीमाको मिटर',
    lede='यो वर्ष अहिलेसम्मका प्राप्ति र वर्षको बाँकी समयमा अपेक्षित प्राप्ति लेख्नुहोस्। अनुमानित कर योजना, कर अडिट, हिसाबकिताब र GST दर्ताका सीमाअघि कति ठाउँ बाँकी छ, र कुन सीमा तपाईंले पार गरिसक्नुभयो, हेर्नुहोस्।',
    small=f'बासिन्दा व्यक्ति वा HUF का लागि, कर वर्ष {Y}, नयाँ व्यवस्थाको आधारभूत छुटसहित। अङ्क व्यवसाय वा पेसाका मात्र।' + " " + SHORT,
    secs=[('सीमाहरू', [
        'अनुमानित कर योजना (धारा 58): कारोबार ₹2 करोडसम्म, वा नगद प्राप्तिको 5% वा कम भए ₹3 करोड; धारा 62(4) को सूचीको पेसाका लागि ₹50 लाख वा ₹75 लाख।',
        'कर अडिट (धारा 63): कारोबार ₹1 करोडभन्दा बढी, वा नगद प्राप्ति र नगद भुक्तानी दुवै 5% वा कम भए ₹10 करोड; पेसामा ₹50 लाखभन्दा बढी। योजनाको सीमाभित्र मानिएको नाफा घोषणा गरे अडिट चाहिँदैन।',
        'हिसाबकिताब (धारा 62): अघिल्ला तीनमध्ये कुनै वर्ष आय ₹2,50,000 भन्दा वा कारोबार ₹25 लाखभन्दा बढी भए; धारा 62(4) को सूचीको पेसाका लागि सधैं।',
        'GST दर्ता: सामानका लागि ₹40 लाख, सेवाका लागि ₹20 लाखभन्दा बढी कारोबार, केही राज्यमा कम। पार भएको 30 दिनभित्र दर्ता गर्नुहोस्।',
    ]), ('मिटरले कसरी काम गर्छ', [
        'वर्षको तपाईंको अङ्क = अहिलेसम्म पाएको रकम र 31 मार्च 2027 सम्म अपेक्षित रकम; बाँकी ठाउँ भनेको हरेक सीमासम्मको फरक हो।',
        'आधारभूत छुटभन्दा बढी आयसहित मानिएको नाफाभन्दा कम घोषणा गरे यही वर्ष हिसाबकिताब र अडिट चाहिन्छ (धारा 58(3) र 62(2)(c))।',
        'यो जानकारी हो, सल्लाह होइन। नियम उही हुन् जुन कर अडिट, हिसाबकिताब र GST दर्ता जाँचकमा छन्।',
    ])])

W = {}

E = {
    'Your business':
        'तपाईंको व्यवसाय',
    'Your work':
        'तपाईंको काम',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'धारा 62(4) को सूची: कानुनी, चिकित्सा, इन्जिनियरिङ, वास्तुकला, लेखा, प्राविधिक परामर्श, भित्री सजावट, सूचना प्रविधि (IT), कम्पनी सचिव',
    'A business selling goods':
        'सामान बेच्ने व्यवसाय',
    'A business selling services':
        'सेवा दिने व्यवसाय',
    'A business selling goods and services':
        'सामान र सेवा, दुवैको व्यवसाय',
    'A profession on the section 62(4) list':
        'धारा 62(4) को सूचीको पेसा',
    'Another profession or freelancing':
        'अर्को पेसा वा फ्रिल्यान्सिङ',
    'Pick your state':
        'आफ्नो राज्य छान्नुहोस्',
    'Your state or union territory':
        'तपाईंको राज्य वा केन्द्रशासित प्रदेश',
    'For the GST limit, which is lower in some states':
        'GST सीमाका लागि, जुन केही राज्यमा कम छ',
    'Receipts for 2026-27':
        '2026-27 का प्राप्ति',
    'Receipts so far':
        'अहिलेसम्मका प्राप्ति',
    'Sales or fees since 1 April 2026':
        '1 अप्रिल 2026 देखिको बिक्री वा शुल्क',
    'Expected for the rest of the year':
        'वर्षको बाँकी समयमा अपेक्षित',
    'Up to 31 March 2027':
        '31 मार्च 2027 सम्म',
    'Share received in cash (%)':
        'नगदमा पाएको अंश (%)',
    'Cash, and cheques or drafts that are not account payee':
        'नगद, र अकाउन्ट-पेयी नभएका चेक वा ड्राफ्ट',
    'More than 5% of my payments are in cash':
        'मेरा 5% भन्दा बढी भुक्तानी नगदमा हुन्छन्',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'त्यसो भए अडिटको सीमा ₹10 करोड होइन, ₹1 करोड',
    'Profit and other income':
        'नाफा र अन्य आय',
    'Profit you will declare for the year':
        'वर्षको नाफा जुन तपाईं घोषणा गर्नुहुनेछ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'खाली: मानिएको नाफा (6% वा 8%, वा 50%)',
    'Other income':
        'अन्य आय',
    'Salary after the standard deduction, interest, rent and the rest':
        'स्ट्यान्डर्ड कटौतीपछिको तलब, ब्याज, भाडा आदि',
    'I used the presumptive scheme in any of the last five years':
        'पछिल्ला पाँच वर्षमध्ये कुनै वर्ष मैले अनुमानित कर योजना लिएको थिएँ',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'अब कम घोषणा गरे हिसाबकिताब र अडिट चाहिन्छ (धारा 58(7) र (8))',
    'Do you need a tax audit?':
        'के तपाईंलाई कर अडिट (tax audit) चाहिन्छ?',
    'Do you need books of account?':
        'के तपाईंले हिसाबकिताब राख्नुपर्छ?',
    'Do you need GST registration?':
        'के तपाईंलाई GST दर्ता चाहिन्छ?',
    'Presumptive tax':
        'अनुमानित कर',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'तपाईं बासिन्दा व्यक्ति वा HUF हुनुहुन्छ, अङ्क व्यवसाय वा पेसाका मात्र हुन्, र आधारभूत छुट नयाँ व्यवस्थाको हो भनी मानिएको छ।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'यो वर्ष अहिलेसम्मका प्राप्ति र वर्षको बाँकी समयमा अपेक्षित प्राप्ति लेख्नुहोस्।',
    'Within':
        'सीमाभित्र',
    'Close: within 10%':
        'नजिक: 10% भित्र',
    'Crossed already: out of the scheme':
        'पार भइसक्यो: योजनाबाहिर',
    'Expected to cross: out of the scheme':
        'पार हुने सम्भावना: योजनाबाहिर',
    'Audit needed':
        'अडिट चाहिन्छ',
    'Audit probably needed':
        'अडिट सम्भवतः चाहिन्छ',
    'Over, but excused while you declare the presumptive profit':
        'पार, तर मानिएको नाफा घोषणा गरिरहँदासम्म छुट',
    'Always needed for a profession on the section 62(4) list':
        'धारा 62(4) को सूचीको पेसाका लागि सधैं चाहिन्छ',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'सम्भवतः चाहिन्छ: ऐनले अनुमानित कर योजनालाई स्पष्ट छुट दिँदैन',
    'Crossed: books from 2027-28':
        'पार: 2027-28 देखि हिसाबकिताब',
    'Crossed: books probably needed from 2027-28':
        'पार: 2027-28 देखि हिसाबकिताब सम्भवतः चाहिन्छ',
    'Enter your profit to check':
        'जाँच्न आफ्नो नाफा लेख्नुहोस्',
    'Needed: you declare less than the presumptive profit':
        'चाहिन्छ: तपाईं मानिएको नाफाभन्दा कम घोषणा गर्नुहुन्छ',
    'Crossed already: register within 30 days':
        'पार भइसक्यो: 30 दिनभित्र दर्ता गर्नुहोस्',
    'Expected to cross: register within 30 days of crossing':
        'पार हुने सम्भावना: पार भएको 30 दिनभित्र दर्ता गर्नुहोस्',
    'Not open to this work':
        'यो कामका लागि उपलब्ध छैन',
    'Presumptive scheme (section 58)':
        'अनुमानित कर योजना (धारा 58)',
    'Tax audit (section 63)':
        'कर अडिट (धारा 63)',
    'Books of account (section 62)':
        'हिसाबकिताब (धारा 62)',
    'Books: turnover (section 62)':
        'हिसाबकिताब: कारोबार (धारा 62)',
    'Books: income (section 62)':
        'हिसाबकिताब: आय (धारा 62)',
    'Books this year (section 62(2)(c))':
        'यो वर्ष हिसाबकिताब (धारा 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST दर्ता (CGST ऐनको धारा 22)',
    '<em>No</em> limit crossed':
        '<em>कुनै</em> सीमा पार भएको छैन',
    'Receipts for the year':
        'वर्षका प्राप्ति',
    'Next limit':
        'अर्को सीमा',
    'Room left before it':
        'त्यसअघि बाँकी ठाउँ',
    'Limit':
        'सीमा',
    'Limit amount':
        'सीमाको रकम',
    'Room left':
        'बाँकी ठाउँ',
    'Your figure':
        'तपाईंको अङ्क',
    'Status':
        'स्थिति',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>दुई तरिकाले पढिन्छ।</b> आधारभूत छुटभन्दा बढी आयसहित मानिएको नाफाभन्दा कम घोषणा गरे, सिधा पढ्दा धारा 58(3) अनुसार हिसाबकिताब र अडिट चाहिन्छ; कसैकसैले यसलाई पछिल्ला पाँच वर्षमा योजना लिनेहरूका लागि मात्र मान्छन्। कुनै CA सँग सोध्नुहोस्।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>तपाईंको राज्यमा GST सीमा कम छ।</b> यहाँ कम रकम लिइएको छ; आफ्नो राज्यको GST कार्यालयबाट पुष्टि गर्नुहोस्।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>आफ्नो राज्य छान्नुहोस्।</b> केही राज्यमा GST सीमा कम छ; त्यतिन्जेल सामान्य सीमा लिइएको छ।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'बाँकी ठाउँ = सीमा घटाउ यो वर्षको अङ्क (अहिलेसम्मका र अपेक्षित प्राप्ति); माइनस अङ्कको अर्थ तपाईंले सीमा पार गरिसक्नुभयो।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'यो वर्ष हिसाबकिताबको कुनै सीमा पार भए अर्को तीन वर्ष हिसाबकिताब राख्नुपर्छ (धारा 62(2)(a)); मानिएको नाफाभन्दा कम घोषणा गरे यही वर्ष (धारा 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST कारोबारमा तपाईंको PAN अन्तर्गत सारा भारतका हरेक आपूर्ति गनिन्छ, छुट पाएका र निर्यात पनि; केही अवस्थामा पहिलो रुपैयाँदेखि नै दर्ता चाहिन्छ, जस्तै अर्को राज्यमा सामान बेच्नु।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'अकाउन्ट-पेयी नभएको चेक वा ड्राफ्ट नगद मानिन्छ (धारा 58(9) र 63(5)(b))।',
    'So far plus expected':
        'अहिलेसम्म र अपेक्षित',
    'Received in cash':
        'नगद पाएको',
    'Presumptive profit':
        'मानिएको नाफा',
    '6% of receipts by bank or UPI, 8% of cash':
        'बैंक वा UPI बाट पाएको प्राप्तिको 6%, नगदको 8%',
    'Profit for the year':
        'वर्षको नाफा',
    'As you entered':
        'तपाईंले लेखेजस्तै',
    'Taken as the presumptive profit':
        'मानिएको नाफा लिइयो',
    'Total income':
        'कुल आय',
    'Profit plus other income':
        'नाफा र अन्य आय',
    'Basic exemption':
        'आधारभूत छुट',
    'New regime':
        'नयाँ व्यवस्था',
    'Result':
        'नतिजा',
    'No limit crossed':
        'कुनै सीमा पार भएको छैन',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 मध्ये $1$2$4 सीमा पार'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 का प्राप्ति: $1 (अहिलेसम्म $2 र अपेक्षित $3), $4 नगदमा।'),
    (r"^" + RATE + r" of receipts$",
     'प्राप्तिको $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 मा व्यवसायका सीमा: $2 मध्ये $1 पार।'),
]
