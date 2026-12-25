"""Bodo page brx/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='बेपारनि सिमा मिटार',
    title=f'बेपारनि सिमा मिटार: अडिट, हिसाब बहि, GST, प्रेजाम्पटिभ खाजना, बड़ो रावआव, {Y}' + f" | {C.SITE_NAME}",
    desc='दा सिम आरो मिजिंनाय मोननाय रां लिर: प्रेजाम्पटिभ खाजना आसोन, खाजना अडिट, हिसाब बहि आरो GST रेजिस्ट्रेसननि सिमानि सिगां बेसेबां जायगा थादों।',
    blurb='बे बोसोराव नोंथांनि बेपारआ माबे सिमाफोरखौ गाबाग्लांबाय, आरो बेसेबां जायगा थादों।',
    h1='बेपारनि सिमा मिटार',
    lede='बे बोसोराव दा सिम मोननाय रां आरो बोसोरनि गोबाव मिजिंनाय रां लिर। नाय, प्रेजाम्पटिभ खाजना आसोन, खाजना अडिट, हिसाब बहि आरो GST रेजिस्ट्रेसननि सिमानि सिगां बेसेबां जायगा थादों, आरो माबे सिमाफोरखौ नोंथां गाबाग्लांबाय।',
    small=f"थाखावनाय सुबुं एबा HUF नि थाखाय, खाजना बोसोर {Y}, गोदान आसोननि गुबै सुनायजों। अनजिमाफोरा बेपार एबा पेसानिल'।" + " " + SHORT,
    secs=[('सिमाफोर', [
        "प्रेजाम्पटिभ खाजना आसोन (दफा 58): टार्नअभार ₹2 क'टि सिम, एबा नगद मोननाय रांनि 5% एबा खम जायोब्ला ₹3 क'टि; दफा 62(4) नि लिस्टनि पेसानि थाखाय ₹50 लाख एबा ₹75 लाख।",
        "खाजना अडिट (दफा 63): टार्नअभार ₹1 क'टिनिख्रुइ बांसिन, एबा नगद मोननाय आरो नगद होनाय मोननैबो 5% एबा खम जायोब्ला ₹10 क'टि; पेसायाव ₹50 लाखनिख्रुइ बांसिन। आसोननि सिमानि गेजेराव गनायनाय मुनाफा घोसना खालामोब्ला अडिट गैया।",
        'हिसाब बहि (दफा 62): सिगांनि बोसोर थामनि मोनसेआव आय ₹2,50,000 निख्रुइ एबा टार्नअभार ₹25 लाखनिख्रुइ बांसिन जायोब्ला; दफा 62(4) नि लिस्टनि पेसानि थाखाय सबसिन।',
        "GST रेजिस्ट्रेसन: मुवानि थाखाय ₹40 लाख, सेवानि थाखाय ₹20 लाखनिख्रुइ बांसिन टार्नअभार, खायसे राइज'आव खम। गाबाग्लांनायनि 30 सानसिम रेजिस्ट्रेसन खालाम।",
    ]), ('मिटारआ माबोरै हाबा मावो', [
        'बोसोरनि नोंथांनि अनजिमा = दा सिम मोननाय रां आरो 31 मार्च 2027 सिम मिजिंनाय रां; थानाय जायगा बुङ्नाया सिमा फ्रोमबोसिम गोजान।',
        'गुबै सुनायनिख्रुइ बांसिन आयजों गनायनाय मुनाफानिख्रुइ खम घोसना खालामोब्ला बे बोसोरनोसो हिसाब बहि आरो अडिट नांगौ (दफा 58(3) आरो 62(2)(c))।',
        'बेयो सोदोब, बुद्धि नङा। आइनफोरा खाजना अडिट, हिसाब बहि आरो GST रेजिस्ट्रेसन चेकारआव थानाय बादिनो।',
    ])])

W = {}

E = {
    'Your business':
        'नोंथांनि बेपार',
    'Your work':
        'नोंथांनि हाबा',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        "दफा 62(4) नि लिस्ट: आइन, फाहामथाय, इन्जिनियारिं, आर्किटेक्चार, एकाउन्टेन्सि, टेकनिकेल बुद्धि, इन्टेरियर डेक'रेसन, सोदोब टेकन'लजि (IT), कम्पानि सेक्रेटारि",
    'A business selling goods':
        'मुवा फान्नाय बेपार',
    'A business selling services':
        'सेवा होनाय बेपार',
    'A business selling goods and services':
        'मुवा आरो सेवा, मोननैबो थानाय बेपार',
    'A profession on the section 62(4) list':
        'दफा 62(4) नि लिस्टनि पेसा',
    'Another profession or freelancing':
        'गुबुन पेसा एबा फ्रिलान्सिं',
    'Pick your state':
        "नोंथांनि राइज' सायख",
    'Your state or union territory':
        "नोंथांनि राइज' एबा मिरु सासनि बिहुं",
    'For the GST limit, which is lower in some states':
        "GST नि सिमानि थाखाय, जेंखौ खायसे राइज'आव खम",
    'Receipts for 2026-27':
        '2026-27 नि मोननाय रां',
    'Receipts so far':
        'दा सिम मोननाय रां',
    'Sales or fees since 1 April 2026':
        '1 एप्रिल 2026 निफ्राय फान्नाय एबा फि',
    'Expected for the rest of the year':
        'बोसोरनि गोबाव मोनगोन होनना मिजिंनाय',
    'Up to 31 March 2027':
        '31 मार्च 2027 सिम',
    'Share received in cash (%)':
        'नगदआव मोननाय बाहागो (%)',
    'Cash, and cheques or drafts that are not account payee':
        'नगद, आरो एकाउन्ट-पेयि नङै चेक एबा ड्राफ्ट',
    'More than 5% of my payments are in cash':
        'आंनि 5% निख्रुइ बांसिन होनाय रां नगदआव जायो',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        "बेब्ला अडिटनि सिमा ₹10 क'टि नङा, ₹1 क'टि",
    'Profit and other income':
        'मुनाफा आरो गुबुन आय',
    'Profit you will declare for the year':
        'बोसोरनि मुनाफा जेंखौ नोंथां घोसना खालामगोन',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'लांदां: गनायनाय मुनाफा (6% एबा 8%, एबा 50%)',
    'Other income':
        'गुबुन आय',
    'Salary after the standard deduction, interest, rent and the rest':
        'स्टेन्डार्ड डिडाकसननि उनाव दरमाहा, सुद, भारा बायदि',
    'I used the presumptive scheme in any of the last five years':
        'सिगां बोसोर बाथ्रानि मोनसे बोसोराव आं प्रेजाम्पटिभ खाजना आसोनखौ लाखोमाखिं',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'दानो खम घोसना खालामोब्ला हिसाब बहि आरो अडिट नांगौ (दफा 58(7) आरो (8))',
    'Do you need a tax audit?':
        'नोंथांहा खाजना अडिट (tax audit) नांगौमा?',
    'Do you need books of account?':
        'नोंथांहा हिसाब बहि दोनथाव नांगौमा?',
    'Do you need GST registration?':
        'नोंथांहा GST रेजिस्ट्रेसन नांगौमा?',
    'Presumptive tax':
        'प्रेजाम्पटिभ खाजना',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'नोंथां थाखावनाय सुबुं एबा HUF, अनजिमाफोरा बेपार एबा पेसानि थादों, आरो गुबै सुनायखौ गोदान आसोननि होनना गनायनाय जादों।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'बे बोसोराव दा सिम मोननाय रां आरो बोसोरनि गोबाव मिजिंनाय रां लिर।',
    'Within':
        'सिमानि गेजेराव',
    'Close: within 10%':
        'खाथियाव: 10% नि गेजेराव',
    'Crossed already: out of the scheme':
        'सिगांनोसो गाबाग्लांबाय: आसोननिफ्राय बाहेराव',
    'Expected to cross: out of the scheme':
        'गाबाग्लांनो हाथाव: आसोननिफ्राय बाहेराव',
    'Audit needed':
        'अडिट नांगौ',
    'Audit probably needed':
        'अडिट जायखमाबा नांगौ',
    'Over, but excused while you declare the presumptive profit':
        'गाबाग्लांबाय, नाथाय गनायनाय मुनाफा घोसना खालामब्ला सुनाय',
    'Always needed for a profession on the section 62(4) list':
        'दफा 62(4) नि लिस्टनि पेसानि थाखाय सबसिन नांगौ',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'जायखमाबा नांगौ: आइनआ प्रेजाम्पटिभ खाजना आसोनखौ गोरोनै सुनाय होआ',
    'Crossed: books from 2027-28':
        'गाबाग्लांबाय: 2027-28 निफ्राय हिसाब बहि',
    'Crossed: books probably needed from 2027-28':
        'गाबाग्लांबाय: 2027-28 निफ्राय हिसाब बहि जायखमाबा नांगौ',
    'Enter your profit to check':
        'नायनो थाखाय नोंथांनि मुनाफा लिर',
    'Needed: you declare less than the presumptive profit':
        'नांगौ: नोंथां गनायनाय मुनाफानिख्रुइ खम घोसना खालामो',
    'Crossed already: register within 30 days':
        'सिगांनोसो गाबाग्लांबाय: 30 सानसिम रेजिस्ट्रेसन खालाम',
    'Expected to cross: register within 30 days of crossing':
        'गाबाग्लांनो हाथाव: गाबाग्लांनायनि 30 सानसिम रेजिस्ट्रेसन खालाम',
    'Not open to this work':
        'बे हाबानि थाखाय गैया',
    'Presumptive scheme (section 58)':
        'प्रेजाम्पटिभ खाजना आसोन (दफा 58)',
    'Tax audit (section 63)':
        'खाजना अडिट (दफा 63)',
    'Books of account (section 62)':
        'हिसाब बहि (दफा 62)',
    'Books: turnover (section 62)':
        'हिसाब बहि: टार्नअभार (दफा 62)',
    'Books: income (section 62)':
        'हिसाब बहि: आय (दफा 62)',
    'Books this year (section 62(2)(c))':
        'बे बोसोराव हिसाब बहि (दफा 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST रेजिस्ट्रेसन (CGST आइननि दफा 22)',
    '<em>No</em> limit crossed':
        '<em>जायखिजाया</em> सिमा गाबाग्लांखाङा',
    'Receipts for the year':
        'बोसोरनि मोननाय रां',
    'Next limit':
        'उननि सिमा',
    'Room left before it':
        'बेनि सिगां थानाय जायगा',
    'Limit':
        'सिमा',
    'Limit amount':
        'सिमानि रां',
    'Room left':
        'थानाय जायगा',
    'Your figure':
        'नोंथांनि अनजिमा',
    'Status':
        'थासारि',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        "<b>नै रोखोमै फरायनाय जायो।</b> गुबै सुनायनिख्रुइ बांसिन आयजों गनायनाय मुनाफानिख्रुइ खम घोसना खालामोब्ला, सोजा फरायोब्ला दफा 58(3) बादि हिसाब बहि आरो अडिट नांगौ; माखासे सुबुंआ बेखौ सिगां बोसोर बाथ्राव आसोन लानायफोरनि थाखायल' होनना मोनदांथि होयो। मोनसे CA आव सोंनाय।",
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        "<b>नोंथांनि राइज'आव GST नि सिमा खम।</b> बेयाव खम रांखौ लानाय जादों; नोंथांनि राइज'नि GST अफिसनिफ्राय थारथि खालाम।",
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        "<b>नोंथांनि राइज' सायख।</b> खायसे राइज'आव GST नि सिमा खम; बे सिम सरासनस्रा सिमाखौ लानाय जादों।",
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'थानाय जायगा = सिमा खावनाय बे बोसोरनि अनजिमा (दा सिम आरो मिजिंनाय मोननाय रां); माइनास अनजिमा बुङ्नाया नोंथां सिमाखौ गाबाग्लांबाय।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'बे बोसोराव हिसाब बहिनि जायखिजाया सिमा गाबाग्लांब्ला उननि बोसोर थामथाम हिसाब बहि दोनथाव नांगौ (दफा 62(2)(a)); गनायनाय मुनाफानिख्रुइ खम घोसना खालामोब्ला बे बोसोरनोसो (दफा 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        "GST नि टार्नअभाराव नोंथांनि PAN नि सिङाव गोटै भारतनि गासै जगाननाय सानो, सुनाय मोननाय आरो दैथाय होनायबो; खायसे जायगायाव गिबि रांनिफ्रायनो रेजिस्ट्रेसन नांगौ, बिदिन्थि गुबुन राइज'आव मुवा फान्नाय।",
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'एकाउन्ट-पेयि नङै चेक एबा ड्राफ्टखौ नगद होनना सानो (दफा 58(9) आरो 63(5)(b))।',
    'So far plus expected':
        'दा सिम आरो मिजिंनाय',
    'Received in cash':
        'नगद मोननाय',
    'Presumptive profit':
        'गनायनाय मुनाफा',
    '6% of receipts by bank or UPI, 8% of cash':
        'बेंक एबा UPI जों मोननाय रांनि 6%, नगदनि 8%',
    'Profit for the year':
        'बोसोरनि मुनाफा',
    'As you entered':
        'नोंथां लिरनाय बादि',
    'Taken as the presumptive profit':
        'गनायनाय मुनाफाखौ लानाय जादों',
    'Total income':
        'गासै आय',
    'Profit plus other income':
        'मुनाफा आरो गुबुन आय',
    'Basic exemption':
        'गुबै सुनाय',
    'New regime':
        'गोदान आसोन',
    'Result':
        'फिथाइ',
    'No limit crossed':
        'जायखिजाया सिमा गाबाग्लांखाङा',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 नि गेजेराव $1$2$4 सिमा गाबाग्लांबाय'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 नि मोननाय रां: $1 (दा सिम $2 आरो मिजिंनाय $3), $4 नगदआव।'),
    (r"^" + RATE + r" of receipts$",
     'मोननाय रांनि $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 आव बेपारनि सिमाफोर: $2 नि गेजेराव $1 गाबाग्लांबाय।'),
]
