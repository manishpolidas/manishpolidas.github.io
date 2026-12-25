"""Sanskrit page sa/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='व्यापारसीमामापकम्',
    title=f'व्यापारसीमामापकम्: लेखापरीक्षा, लेखपुस्तकानि, GST, अनुमितकरः, संस्कृते, {Y}' + f" | {C.SITE_NAME}",
    desc='इदानीं यावत् अपेक्षिताः च प्राप्तीः लिखतु: अनुमितकरयोजना, करलेखापरीक्षा, लेखपुस्तकानि, GST-पञ्जीकरणं च इत्येतासां सीमानां पूर्वं कियान् अवकाशः अवशिष्टः।',
    blurb='अस्मिन् वर्षे भवतः व्यापारः काः सीमाः अतिक्रान्तवान्, कियान् अवकाशः अवशिष्टः च।',
    h1='व्यापारसीमामापकम्',
    lede='अस्मिन् वर्षे इदानीं यावत् प्राप्तीः वर्षस्य शेषकाले अपेक्षिताः प्राप्तीः च लिखतु। अनुमितकरयोजना, करलेखापरीक्षा, लेखपुस्तकानि, GST-पञ्जीकरणं च इत्येतासां सीमानां पूर्वं कियान् अवकाशः अवशिष्टः, काः सीमाः भवता पूर्वमेव अतिक्रान्ताः इति पश्यतु।',
    small=f'निवासिने व्यक्तये HUF वा, करवर्षम् {Y}, नूतनव्यवस्थायाः मूलछूटेन सह। अङ्काः केवलं व्यापारस्य वृत्तेः वा।' + " " + SHORT,
    secs=[('सीमाः', [
        'अनुमितकरयोजना (धारा 58): आवर्तः ₹2 कोटिपर्यन्तम्, अथवा ₹3 कोटिः यदि नगदं प्राप्तीनां 5% न्यूनं वा; धारा 62(4) सूच्यां स्थितायै वृत्तये ₹50 लक्षाणि ₹75 लक्षाणि वा।',
        'करलेखापरीक्षा (धारा 63): आवर्तः ₹1 कोटितः अधिकः, अथवा ₹10 कोटिः यदि नगदप्राप्तयः नगददेयानि च प्रत्येकं 5% न्यूनानि वा; वृत्तौ ₹50 लक्षेभ्यः अधिकम्। योजनासीमायाः अन्तः मतलाभघोषणायां लेखापरीक्षा नास्ति।',
        'लेखपुस्तकानि (धारा 62): पूर्वेषु त्रिषु वर्षेषु कस्मिंश्चित् आयः ₹2,50,000 तः आवर्तः ₹25 लक्षेभ्यः वा अधिकः चेत्; धारा 62(4) सूच्यां स्थितायै वृत्तये सर्वदा।',
        'GST-पञ्जीकरणम्: वस्तुभ्यः ₹40 लक्षेभ्यः, सेवाभ्यः ₹20 लक्षेभ्यः अधिकः आवर्तः, केषुचित् राज्येषु न्यूनम्। अतिक्रमणात् 30 दिनेषु पञ्जीकरणं करोतु।',
    ]), ('मापकं कथं कार्यं करोति', [
        'वर्षस्य भवतः अङ्कः = इदानीं यावत् प्राप्तं धनं 31 मार्च 2027 पर्यन्तम् अपेक्षितं धनं च; अवशिष्टः अवकाशः प्रत्येकसीमापर्यन्तम् अन्तरम्।',
        'मूलछूटात् अधिकायाम् आये मतलाभात् न्यूनघोषणायाम् अस्मिन्नेव वर्षे लेखपुस्तकानि लेखापरीक्षा च आवश्यके (धारा 58(3) 62(2)(c) च)।',
        'इदं सूचनामात्रम्, न परामर्शः। नियमाः ते एव ये करलेखापरीक्षा-लेखपुस्तक-GST-पञ्जीकरणपरीक्षकेषु सन्ति।',
    ])])

W = {}

E = {
    'Your business':
        'भवतः व्यापारः',
    'Your work':
        'भवतः कार्यम्',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'धारा 62(4) इत्यस्याः सूची: विधिः, चिकित्सा, अभियान्त्रिकी, वास्तुकला, लेखाकर्म, तान्त्रिकपरामर्शः, आन्तरिकसज्जा, सूचनाप्रौद्योगिकी (IT), कम्पनीसचिवः',
    'A business selling goods':
        'वस्तुविक्रयव्यापारः',
    'A business selling services':
        'सेवाप्रदानव्यापारः',
    'A business selling goods and services':
        'वस्तूनां सेवानां च व्यापारः',
    'A profession on the section 62(4) list':
        'धारा 62(4) सूच्यां स्थिता वृत्तिः',
    'Another profession or freelancing':
        'अन्या वृत्तिः स्वतन्त्रकार्यं (freelancing) वा',
    'Pick your state':
        'स्वराज्यं चिनोतु',
    'Your state or union territory':
        'भवतः राज्यं केन्द्रशासितप्रदेशः वा',
    'For the GST limit, which is lower in some states':
        'GST-सीमायै, या केषुचित् राज्येषु न्यूना',
    'Receipts for 2026-27':
        '2026-27 वर्षस्य प्राप्तयः',
    'Receipts so far':
        'इदानीं यावत् प्राप्तयः',
    'Sales or fees since 1 April 2026':
        '1 एप्रिल 2026 तः विक्रयः शुल्कं वा',
    'Expected for the rest of the year':
        'वर्षस्य शेषकाले अपेक्षिताः',
    'Up to 31 March 2027':
        '31 मार्च 2027 पर्यन्तम्',
    'Share received in cash (%)':
        'नगदरूपेण प्राप्तः भागः (%)',
    'Cash, and cheques or drafts that are not account payee':
        'नगदं, ये धनादेशाः ड्राफ्ट वा खातादेयाः न सन्ति ते च',
    'More than 5% of my payments are in cash':
        'मम 5% तः अधिकानि देयानि नगदरूपेण भवन्ति',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'तदा लेखापरीक्षासीमा ₹10 कोटिः न, ₹1 कोटिः',
    'Profit and other income':
        'लाभः अन्या आयः च',
    'Profit you will declare for the year':
        'वर्षस्य यं लाभं भवान् घोषयिष्यति',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'रिक्तम्: मतः लाभः (6% 8% वा, 50% वा)',
    'Other income':
        'अन्या आयः',
    'Salary after the standard deduction, interest, rent and the rest':
        'मानककर्तनात् परं वेतनं, कुसीदं, भाटकम् इत्यादि',
    'I used the presumptive scheme in any of the last five years':
        'गतेषु पञ्चसु वर्षेषु कस्मिंश्चित् वर्षे अहम् अनुमितकरयोजनां स्वीकृतवान्',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'इदानीं न्यूनघोषणायां लेखपुस्तकानि लेखापरीक्षा च आवश्यके (धारा 58(7) (8) च)',
    'Do you need a tax audit?':
        'किं भवते करलेखापरीक्षा (tax audit) आवश्यकी?',
    'Do you need books of account?':
        'किं भवता लेखपुस्तकानि रक्षणीयानि?',
    'Do you need GST registration?':
        'किं भवते GST-पञ्जीकरणम् आवश्यकम्?',
    'Presumptive tax':
        'अनुमितकरः',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'भवान् निवासी व्यक्तिः HUF वा, अङ्काः केवलं व्यापारस्य वृत्तेः वा, मूलछूटः नूतनव्यवस्थायाः इति मन्यते।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'अस्मिन् वर्षे इदानीं यावत् प्राप्तीः वर्षस्य शेषकाले अपेक्षिताः प्राप्तीः च लिखतु।',
    'Within':
        'सीमायाः अन्तः',
    'Close: within 10%':
        'समीपे: 10% अन्तः',
    'Crossed already: out of the scheme':
        'पूर्वमेव अतिक्रान्ता: योजनायाः बहिः',
    'Expected to cross: out of the scheme':
        'अतिक्रमणस्य सम्भावना: योजनायाः बहिः',
    'Audit needed':
        'लेखापरीक्षा आवश्यकी',
    'Audit probably needed':
        'लेखापरीक्षा सम्भवतः आवश्यकी',
    'Over, but excused while you declare the presumptive profit':
        'अतिक्रान्ता, किन्तु मतलाभघोषणापर्यन्तं छूटः',
    'Always needed for a profession on the section 62(4) list':
        'धारा 62(4) सूच्यां स्थितायै वृत्तये सर्वदा आवश्यकानि',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'सम्भवतः आवश्यकानि: अधिनियमः अनुमितकरयोजनायै स्पष्टं छूटं न ददाति',
    'Crossed: books from 2027-28':
        'अतिक्रान्ता: 2027-28 तः लेखपुस्तकानि',
    'Crossed: books probably needed from 2027-28':
        'अतिक्रान्ता: 2027-28 तः लेखपुस्तकानि सम्भवतः आवश्यकानि',
    'Enter your profit to check':
        'परीक्षणाय स्वलाभं लिखतु',
    'Needed: you declare less than the presumptive profit':
        'आवश्यकानि: भवान् मतलाभात् न्यूनं घोषयति',
    'Crossed already: register within 30 days':
        'पूर्वमेव अतिक्रान्ता: 30 दिनेषु पञ्जीकरणं करोतु',
    'Expected to cross: register within 30 days of crossing':
        'अतिक्रमणस्य सम्भावना: अतिक्रमणात् 30 दिनेषु पञ्जीकरणं करोतु',
    'Not open to this work':
        'अस्मै कार्याय न उपलभ्यते',
    'Presumptive scheme (section 58)':
        'अनुमितकरयोजना (धारा 58)',
    'Tax audit (section 63)':
        'करलेखापरीक्षा (धारा 63)',
    'Books of account (section 62)':
        'लेखपुस्तकानि (धारा 62)',
    'Books: turnover (section 62)':
        'लेखपुस्तकानि: आवर्तः (धारा 62)',
    'Books: income (section 62)':
        'लेखपुस्तकानि: आयः (धारा 62)',
    'Books this year (section 62(2)(c))':
        'अस्मिन् वर्षे लेखपुस्तकानि (धारा 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST-पञ्जीकरणम् (CGST-अधिनियमस्य धारा 22)',
    '<em>No</em> limit crossed':
        '<em>काऽपि</em> सीमा न अतिक्रान्ता',
    'Receipts for the year':
        'वर्षस्य प्राप्तयः',
    'Next limit':
        'अग्रिमा सीमा',
    'Room left before it':
        'ततः पूर्वम् अवशिष्टः अवकाशः',
    'Limit':
        'सीमा',
    'Limit amount':
        'सीमाराशिः',
    'Room left':
        'अवशिष्टः अवकाशः',
    'Your figure':
        'भवतः अङ्कः',
    'Status':
        'स्थितिः',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>द्विधा पठ्यते।</b> मूलछूटात् अधिकायाम् आये मतलाभात् न्यूनघोषणायां, ऋजुपाठे धारा 58(3) अनुसारं लेखपुस्तकानि लेखापरीक्षा च आवश्यके; केचन इदं केवलं गतेषु पञ्चसु वर्षेषु योजनां स्वीकृतवद्भ्यः इति मन्यन्ते। CA पृच्छतु।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>भवतः राज्ये GST-सीमा न्यूना।</b> अत्र न्यूनः राशिः स्वीकृतः; स्वराज्यस्य GST-कार्यालयात् निश्चिनोतु।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>स्वराज्यं चिनोतु।</b> केषुचित् राज्येषु GST-सीमा न्यूना; तावत् सामान्या सीमा स्वीकृता।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'अवशिष्टः अवकाशः = सीमा ऋणं अस्य वर्षस्य अङ्कः (इदानीं यावत् अपेक्षिताः च प्राप्तयः); ऋणाङ्कः इत्यस्य अर्थः भवान् सीमाम् अतिक्रान्तवान्।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'अस्मिन् वर्षे लेखपुस्तकानां काचित् सीमा अतिक्रान्ता चेत् अग्रिमेषु त्रिषु वर्षेषु लेखपुस्तकानि रक्षणीयानि (धारा 62(2)(a)); मतलाभात् न्यूनघोषणायाम् अस्मिन्नेव वर्षे (धारा 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST-आवर्ते भवतः PAN अन्तर्गतं समग्रभारतस्य प्रत्येकः प्रदायः गण्यते, छूटयुक्तः निर्यातः अपि; केषुचित् प्रसङ्गेषु प्रथमरूप्यकात् एव पञ्जीकरणम् आवश्यकम्, यथा अन्यराज्ये वस्तुविक्रयः।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'यः धनादेशः ड्राफ्ट वा खातादेयः न, सः नगदं गण्यते (धारा 58(9) 63(5)(b) च)।',
    'So far plus expected':
        'इदानीं यावत् अपेक्षिताः च',
    'Received in cash':
        'नगदं प्राप्तम्',
    'Presumptive profit':
        'मतः लाभः',
    '6% of receipts by bank or UPI, 8% of cash':
        'वित्तकोषेण UPI-द्वारा वा प्राप्तानां प्राप्तीनां 6%, नगदस्य 8%',
    'Profit for the year':
        'वर्षस्य लाभः',
    'As you entered':
        'यथा भवता लिखितम्',
    'Taken as the presumptive profit':
        'मतः लाभः स्वीकृतः',
    'Total income':
        'कुलायः',
    'Profit plus other income':
        'लाभः अन्या आयः च',
    'Basic exemption':
        'मूलछूटः',
    'New regime':
        'नूतनव्यवस्था',
    'Result':
        'परिणामः',
    'No limit crossed':
        'काऽपि सीमा न अतिक्रान्ता',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 मध्ये $1$2$4 सीमाः अतिक्रान्ताः'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 वर्षस्य प्राप्तयः: $1 (इदानीं यावत् $2 अपेक्षिताः $3 च), $4 नगदरूपेण।'),
    (r"^" + RATE + r" of receipts$",
     'प्राप्तीनां $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 वर्षे व्यापारसीमाः: $2 मध्ये $1 अतिक्रान्ताः।'),
]
