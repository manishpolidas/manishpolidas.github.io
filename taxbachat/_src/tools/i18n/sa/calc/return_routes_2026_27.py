"""sa page sa/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 विवरणपत्रम्: मार्गाः, शुल्कं, कुसीदं च',
    title='2026-27 विवरणपत्रं त्यक्तं वा अशुद्धम्? मार्गाः, शुल्कं, कुसीदं च' + " | " + C.SITE_NAME,
    desc='2026-27 विवरणपत्रं त्यक्तम् अशुद्धं वा? कस्मिंश्चित् दिनाङ्के पश्यतु: अन्तिमतिथिः, विलम्बित-संशोधित-अद्यतनविवरणपत्राणां कालः, विलम्बशुल्कं कुसीदं च।',
    blurb='2026-27 विवरणपत्रं न पूरितं वा तस्मिन् दोषः दृष्टः? अप्रैल 2027 तः कस्मिंश्चित् दिनाङ्के उद्घाटिताः मार्गाः: विलम्बितं, संशोधितम् अद्यतनं वा विवरणपत्रं, शुल्कं कुसीदं च।',
    h1='2026-27 विवरणपत्रं त्यक्तम् अशुद्धं वा? भवतः मार्गाः, शुल्कं, कुसीदं च',
    lede='करवर्षं 2026-27 आयकर-अधिनियमस्य, 2025 अन्तर्गतं प्रथमं वर्षम्, अस्य विवरणपत्रम् अप्रैल 2027 तः पूरयितुं शक्यते। भवतः आयः कीदृशः, विवरणपत्रं पूरितं वा न वा, तस्मिन् परिवर्तनम् आवश्यकं वा इति वदतु। तस्मिन् दिनाङ्के उद्घाटितः मार्गः, तस्य अन्तिमदिनं, शुल्कम्, अदत्तकरे कुसीदं च दृश्यते।',
    small='केवलं करवर्षाय 2026-27 सामान्यप्रसङ्गेभ्यः च: यस्य वर्षस्य निर्धारणं (assessment), अन्वेषणं सर्वेक्षणं वा प्रचलति तत् न, ट्रान्सफर्-प्राइसिङ्-प्रतिवेदनयुक्तः प्रसङ्गः अपि न। ' + SHORT,
    secs=[
        ('2026-27 मार्गाः दिनाङ्काः च', [
            'मूलविवरणपत्रम् (धारा 263(1)): 31 जुलाई 2027 पर्यन्तम्; अङ्केक्षणरहितः व्यापार-आयः अस्ति चेत् 31 अगस्त 2027, अङ्केक्षणम् अस्ति चेत् 31 अक्टूबर 2027। शुल्कं नास्ति।',
            'विलम्बितविवरणपत्रम् (धारा 263(4)): 31 दिसंबर 2027 पर्यन्तम्, अर्थात् करवर्षसमाप्तेः नवमासाभ्यन्तरे। विलम्बशुल्कम्: सकल-आयः ₹5 लक्षम् पर्यन्तं चेत् ₹1,000, ततः अधिकः चेत् ₹5,000 (धारा 428(a)), सह अदत्तकरे मासे 1% कुसीदम् (धारा 423)।',
            'संशोधितविवरणपत्रम् (धारा 263(5), वित्त-अधिनियमेन, 2026 परिवर्तिता): 31 मार्च 2028 पर्यन्तम्, अर्थात् करवर्षसमाप्तेः द्वादशमासाभ्यन्तरे। 31 दिसंबर 2027 अनन्तरं तदेव शुल्कम् (धारा 428(b))।',
            'अद्यतनविवरणपत्रम् (धारा 263(6)): 31 मार्च 2032 पर्यन्तम्, अग्रिमवित्तवर्षस्य अन्तात् 48 मासाः, करस्य कुसीदस्य च 25% तः 70% पर्यन्तम् अतिरिक्तकरेण सह।',
        ]),
        ('कथम् उपयोक्तव्यम्', [
            'स्वस्य आयस्य प्रकारं चिनोतु, विवरणपत्रं पूरितं वा न वा, तस्मिन् परिवर्तनम् आवश्यकं वा इति वदतु।',
            'इच्छति चेत् सकल-आयम् अदत्तकरं च लिखतु: आयेन शुल्कं निश्चीयते, शेषकरेण कुसीदम्।',
            'दिनाङ्कः रिक्तः चेत् भारतस्य अद्यतनदिनाङ्कः गृह्यते; 31 मार्च 2027 अनन्तरं कञ्चित् दिनाङ्कं चित्वा तदा किम् उद्घाटितं भविष्यति इति पश्यतु।',
        ]),
        ('स्मरतु', [
            '2026-27 विवरणपत्रं करवर्षसमाप्तेः (31 मार्च 2027) अनन्तरम् एव पूरयितुं शक्यते। 25 दिसंबर 2026 पर्यन्तं पोर्टले 2026-27 प्रपत्राणि न आगतानि: पूरणात् पूर्वं दिनाङ्कान् शुल्कं च तत्र परीक्षताम्।',
            'एते दिनाङ्काः राशयः च अधिनियमम् अस्माकं बोधानुसारं पठित्वा दत्ताः। किमपि विवरणपत्रं 30 दिनाभ्यन्तरे ई-सत्यापितं चेत् एव गण्यते।',
            'इदं पृष्ठं किमपि न पूरयति, विलम्बक्षमाविषये निर्णयं न करोति, नवम्बर 30 ट्रान्सफर्-प्राइसिङ्-प्रसङ्गान् च न पश्यति।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'भवतः 2026-27 विवरणपत्रम्',
    'Your income':
        'भवतः आयः',
    'Salary, pension or other income':
        'वेतनं, निवृत्तिवेतनम् अन्यः आयः वा',
    'Business, no audit':
        'व्यापारः, अङ्केक्षणं नास्ति',
    'Accounts audited':
        'लेखानाम् अङ्केक्षणं भवति',
    'Filed your 2026-27 return?':
        '2026-27 विवरणपत्रं पूरितम्?',
    'Not yet':
        'अद्यापि न',
    'If filed: need to change something?':
        'पूरितं चेत्: किमपि परिवर्तनीयम्?',
    'Correct a mistake or add income':
        'दोषः शोधनीयः आयः योजनीयः वा',
    'Fee and interest':
        'शुल्कं कुसीदं च',
    'Total income for 2026-27':
        '2026-27 सकल-आयः',
    'Tax unpaid at the due date':
        'अन्तिमतिथौ अदत्तः करः',
    'Your tax less TDS and advance tax':
        'भवतः करात् TDS अग्रिमकरं च व्यवकल्य',
    'Check another date':
        'अन्यं दिनाङ्कं परीक्षताम्',
    'Blank is today; pick a date to plan ahead':
        'रिक्तः चेत् अद्य; अग्रिमयोजनायै दिनाङ्कं चिनोतु',
    'Your routes':
        'भवतः मार्गाः',
    'Choose whether you filed your 2026-27 return.':
        'भवता 2026-27 विवरणपत्रं पूरितं वा न वा इति चिनोतु।',
    'Work out the late fee and interest':
        'विलम्बशुल्कं कुसीदं च गणयतु',
    'Work out the tax on an updated return':
        'अद्यतनविवरणपत्रे करं गणयतु',
    '1 day left':
        '1 दिनम् अवशिष्टम्',
    'today is the last day':
        'अद्य एव अन्तिमदिनम्',
    'Every window for 2026-27 has closed.':
        '2026-27 सर्वे मार्गाः पिहिताः।',
    'Enter the tax unpaid at the due date to see the interest.':
        'कुसीदं द्रष्टुम् अन्तिमतिथौ अदत्तं करं लिखतु।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'अद्यतनविवरणपत्रं केवलम् आयं करं वा योजयितुं शक्नोति। येन दोषेण भवतः करः न्यूनः भवेत्, सः अनेन प्रकारेण शोधयितुं न शक्यते।',
    'Route':
        'मार्गः',
    'On this date':
        'अस्मिन् दिनाङ्के',
    'Cost':
        'व्ययः',
    'Original return':
        'मूलविवरणपत्रम्',
    'Belated return (not filed)':
        'विलम्बितविवरणपत्रम् (अपूरितम्)',
    'Revised return (filed)':
        'संशोधितविवरणपत्रम् (पूरितम्)',
    'Updated return':
        'अद्यतनविवरणपत्रम्',
    'No fee':
        'शुल्कं नास्ति',
    'Fee by income':
        'आयानुसारं शुल्कम्',
    'Fee by income, plus interest':
        'आयानुसारं शुल्कं, सह कुसीदम्',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'अनेन शुल्कं $1 वा $2 वा इति निश्चीयते'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 पर्यन्तम् आये $1, ततः अधिके $3 (विवरणपत्रपूरणम् अनिवार्यं नासीत् चेत् शुल्कं नास्ति)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 पर्यन्तम् आये $1, ततः अधिके $3'),
    ('^(\\d+) days left$',
     '$1 दिनानि अवशिष्टानि'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'पूरणीयं किमपि नास्ति: $1भवतः विवरणपत्रं यथावत् तिष्ठति$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 सर्वे मार्गाः पिहिताः: $1सनदी-लेखाकारेण सह वदतु$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'करवर्षं 2026-27 $1 दिनाङ्के समाप्यते: $2भवतः विवरणपत्रं $3 पर्यन्तं पूरणीयम्$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'भवतः विवरणपत्रं $1 पर्यन्तं पूरणीयम्: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'विलम्बितविवरणपत्रं $1 पर्यन्तम् उद्घाटितम्: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'विलम्बितविवरणपत्रस्य कालः $1 दिनाङ्के समाप्तः: $2अद्यतनविवरणपत्रं विलम्बक्षमा वा$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'स्वविवरणपत्रं संशोधयतु: $1$2 पर्यन्तम् उद्घाटितम्$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'संशोधनकालः $1 दिनाङ्के समाप्तः: $2अद्यतनविवरणपत्रम्$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 विवरणपत्रं करवर्षसमाप्तेः अनन्तरम् एव, ई-फाइलिङ्-पोर्टले तस्य प्रपत्रेषु आगतेषु पूरयितुं शक्यते। $1 पर्यन्तं पूरयति चेत् विलम्बशुल्कं नास्ति, विलम्बकुसीदम् अपि नास्ति।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 पर्यन्तं पूरयति चेत् विलम्बशुल्कं नास्ति, विलम्बकुसीदम् अपि नास्ति।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'अन्तिमतिथिः $1 आसीत्। इदानीं पूरिते विवरणपत्रे $2 विलम्बशुल्कम् (धारा 428(a)) भवति, अन्तिमतिथौ अदत्तकरे प्रतिमासं मासांशं वा $3 कुसीदं च (धारा 423)। $4विलम्बपूरणशुल्क-गणकम्$5 पश्यतु।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 अद्यतनविवरणपत्रम् (धारा 263(6)) $1 पर्यन्तम् उद्घाटितम्। तेन करः वर्धनीयः: तत् भवतः करं न्यूनीकर्तुं प्रतिदेयं वर्धयितुं वा न शक्नोति, वर्षे एकम् एव भवति। $2 पर्यन्तं पूरयति चेत् करस्य कुसीदस्य च $3 अतिरिक्तकरः (धारा 267(5))। $4अद्यतनविवरणपत्र-गणकम्$5 पश्यतु।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'विलम्बक्षमानन्तरं विवरणपत्रम्: प्रतिदेयं प्राप्तव्यं हानिः अग्रे नेतव्या वा, वास्तविकी कठिनता च अस्ति चेत्, भवान् विलम्बक्षमां (condonation) याचितुं शक्नोति, अनुमोदनानन्तरम् एव पूरयितुं शक्नोति। विवरणपत्रपूरण-मार्गदर्शिकायां $1विलम्बक्षमानन्तरं पूरणम्$2 पश्यतु।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 पर्यन्तं संशोधयति चेत् शुल्कं नास्ति; एषः करवर्षसमाप्तेः नवमासानन्तरं दिनाङ्कः। तदनन्तरं शुल्कं $2 (धारा 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 अनन्तरम्, अर्थात् करवर्षसमाप्तेः नवमासानन्तरं, संशोधितविवरणपत्रे $2 शुल्कं भवति (धारा 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'संशोधितविवरणपत्रं भवता पूरितस्य स्थाने भवति: आयः, कटौतयः, TDS प्रत्ययः विवरणानि वा। $1संशोधितविवरणपत्र-परीक्षणम्$2 पश्यतु।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'कश्चित् दोषः दृष्टः चेत् संशोधितविवरणपत्रं $1 पर्यन्तम् उद्घाटितम्। $2संशोधितविवरणपत्र-परीक्षणम्$3 पश्यतु।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'संशोधनकालः $1 दिनाङ्के समाप्तः। त्यक्तः आयः दृष्टः चेत् अद्यतनविवरणपत्रं $2 पर्यन्तम् उद्घाटितम्।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'अद्यतनविवरणपत्रस्य कालः $1 पर्यन्तम् आसीत्। तदनन्तरम् अपि विभागः पुनर्निर्धारणं कर्तुं शक्नोति।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तिथिः अतीता चेत् विलम्बितविवरणपत्रं $1 पर्यन्तम् उद्घाटितं, $2 विलम्बशुल्केन (धारा 428(a)) अदत्तकरे मासे $3 कुसीदेन च (धारा 423) सह।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 अवशिष्टकरे कुसीदम्: $4 पर्यन्तं $3 मासानां $2, $6 दिनाङ्के पूरयति चेत् $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 पर्यन्तम् उद्घाटितम् (पूरितविवरणपत्रानन्तरं कदाचित् $2 अनन्तरदिनात् एव: पोर्टले परीक्षताम्)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 पर्यन्तम् उद्घाटितम्'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 तः पिहितम्'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 अनन्तरदिनात्'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 शुल्कं, सह कुसीदम्'),
    ('^(₹[\\d,]+) fee$',
     '$1 शुल्कम्'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 पर्यन्तं शुल्कं नास्ति'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 तः $2 पर्यन्तम् अतिरिक्तकरः'),
    ('^(\\d+%) more tax$',
     '$1 अतिरिक्तकरः'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 दिनाङ्के परीक्षितम्। किमपि विवरणपत्रं $2 दिनाभ्यन्तरे ई-सत्यापयतु, अन्यथा तत् अपूरितम् इति मन्यते। इदं सूचनामात्रं, न परामर्शः: यस्य वर्षस्य निर्धारणं प्रचलति, तदर्थं सनदी-लेखाकारं पृच्छतु।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 विवरणपत्राय मम मार्गाः: $1'),
]
