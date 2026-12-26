"""brx page brx/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 नि रिटार्न: लामा, मासुल आरो सुद',
    title='2026-27 नि रिटार्न गोग्लैनाय एबा गोरोन्थि? लामा, मासुल आरो सुद' + " | " + C.SITE_NAME,
    desc='2026-27 नि रिटार्न गोग्लैबाय एबा गोरोन्थि? मोनसे तारिखआव नाय: जोबथा तारिख, देरि, सुदेरनाय आरो गोदान खालामनाय रिटार्ननि सम, देरि मासुल आरो सुद।',
    blurb='2026-27 नि रिटार्न फाइल खालामा गोग्लैबाय एबा गोरोन्थि मोनबाय? एप्रिल 2027 निफ्राय मोनसे तारिखआव खेवनाय लामा: देरि, सुदेरनाय एबा गोदान खालामनाय रिटार्न, मासुल आरो सुद।',
    h1='2026-27 नि रिटार्न गोग्लैनाय एबा गोरोन्थि? नोंथांनि लामा, मासुल आरो सुद',
    lede='खाजना बोसोर 2026-27 आ आयकर आइन, 2025 नि सिङाव गिबि बोसोर, आरो बेनि रिटार्नखौ एप्रिल 2027 निफ्राय फाइल खालामनो हायगोन। नोंथांनि आयआ माबादि, रिटार्न फाइल खालामबाय नामा नङा, आरो बेयाव सोलायनाय नांगौ नामा नङा बुङो। बे तारिखआव खेवनाय लामा, बेनि जोबथा सान, मासुल आरो होनाय नङै खाजनानि सुद नुथाङोन।',
    small="खाजना बोसोर 2026-27 आरो गोबां जायगानि थाखायल': जाय बोसोरनि बिजिरनाय (assessment), नागिरनाय एबा सार्भे जागासिनो दं बेयो नङा, आरो ट्रान्सफार प्राइसिं फोरमायनाय गोनां जायगा नङा। " + SHORT,
    secs=[
        ('2026-27 नि लामा आरो तारिख', [
            'गुबुन रिटार्न (दफा 263(1)): 31 जुलाइ 2027 सिम; अडिट गैयि बेपार आय थायोब्ला 31 आगस्ट 2027, अडिट थायोब्ला 31 अक्टोबर 2027। मासुल गैया।',
            'देरि रिटार्न (दफा 263(4)): 31 डिसेम्बर 2027 सिम, बेनि मानि खाजना बोसोर जोबनायनि गुबां दानफ्रोमनि सिङाव। देरि मासुल: गासै आय ₹5 लाख सिम थायोब्ला ₹1,000, बेनिखुइ बांसिन थायोब्ला ₹5,000 (दफा 428(a)), बेनि लोगोसे होनाय नङै खाजनायाव दानफ्रोमाव 1% सुद (दफा 423)।',
            'सुदेरनाय रिटार्न (दफा 263(5), रांखान्थि आइन, 2026 जों सोलायनाय): 31 मार्स 2028 सिम, बेनि मानि खाजना बोसोर जोबनायनि जिनै दानफ्रोमनि सिङाव। 31 डिसेम्बर 2027 नि उनाव बेबादिनो मासुल लागोन (दफा 428(b))।',
            'गोदान खालामनाय रिटार्न (दफा 263(6)): 31 मार्स 2032 सिम, उननि रांखान्थि बोसोर जोबनाय निफ्राय 48 दान, खाजना आरो सुदनि 25% निफ्राय 70% सिम गुबुन खाजनाजों।',
        ]),
        ('माबोरै बाहायनो', [
            'नोंथांनि आयनि रोखोम सायख, रिटार्न फाइल खालामबाय नामा नङा आरो बेयाव सोलायनाय नांगौ नामा नङा बुङो।',
            'लुबैयोब्ला गासै आय आरो होनाय नङै खाजना हो: आयजों मासुल थि जायो, गोनां खाजनाजों सुद।',
            'तारिख लांदां नागारोब्ला भारतनि दिनैनि तारिख लायो; 31 मार्स 2027 नि उनावनि मोनसे तारिख सायखनानै नाय बे सम मा खेवनाय थागोन।',
        ]),
        ('गोसोआव लाखि', [
            "2026-27 नि रिटार्नखौ खाजना बोसोर जोबनाय (31 मार्स 2027) नि उनावल' फाइल खालामनो हायो। 25 डिसेम्बर 2026 सिम पोर्टालाव 2026-27 नि फर्म फैखिसै: फाइल खालामनायनि सिगाङाव तारिख आरो मासुलखौ बेयाव नायसंनानै ला।",
            "बे तारिख आरो रांफोरखौ आइनखौ जोंनि बुजिनायबादि फरायनानै होनाय। जायखिजाया रिटार्नआ 30 साननि सिङाव इ-भेरिफाइ जाब्लाल' सानजायो।",
            'बे बिलाइया जायखिजाखौ फाइल खालामा, देरि निमाहानि बागै थि खालामा, आरो 30 नभेम्बरनि ट्रान्सफार प्राइसिं जायगाफोरखौ नाया।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'नोंथांनि 2026-27 नि रिटार्न',
    'Your income':
        'नोंथांनि आय',
    'Salary, pension or other income':
        'दरमाहा, पेन्सन एबा गुबुन आय',
    'Business, no audit':
        'बेपार, अडिट गैया',
    'Accounts audited':
        'हिसाबनि अडिट जायो',
    'Filed your 2026-27 return?':
        '2026-27 नि रिटार्न फाइल खालामबाय नामा?',
    'Not yet':
        'दासिमबो नङा',
    'If filed: need to change something?':
        'फाइल खालामबाय जायोब्ला: जायखिजाया सोलायनो नांगौ नामा?',
    'Correct a mistake or add income':
        'गोरोन्थि सुदेरनो एबा आय दाजाबनो',
    'Fee and interest':
        'मासुल आरो सुद',
    'Total income for 2026-27':
        '2026-27 नि गासै आय',
    'Tax unpaid at the due date':
        'जोबथा तारिखआव होनाय नङै खाजना',
    'Your tax less TDS and advance tax':
        'नोंथांनि खाजनानिफ्राय TDS आरो सिगाङाव होनाय खाजना होखारनानै',
    'Check another date':
        'गुबुन तारिख नायसं',
    'Blank is today; pick a date to plan ahead':
        'लांदां थायोब्ला दिनै; सिगाङाव फारि खालामनो तारिख सायख',
    'Your routes':
        'नोंथांनि लामा',
    'Choose whether you filed your 2026-27 return.':
        'नोंथाङा 2026-27 नि रिटार्न फाइल खालामबाय नामा नङा सायख।',
    'Work out the late fee and interest':
        'देरि मासुल आरो सुद हिसाब खालाम',
    'Work out the tax on an updated return':
        'गोदान खालामनाय रिटार्नाव खाजना हिसाब खालाम',
    '1 day left':
        '1 सान थादों',
    'today is the last day':
        'दिनैनो जोबथा सान',
    'Every window for 2026-27 has closed.':
        '2026-27 नि गासै लामाफोर बन्द जाबाय।',
    'Enter the tax unpaid at the due date to see the interest.':
        'सुद नायनो जोबथा तारिखआव होनाय नङै खाजना हो।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        "गोदान खालामनाय रिटार्नआ आय एबा खाजनाखौल' दाजाबनो हायो। जाय गोरोन्थिजों नोंथांनि खाजना खमनायगोन, बेखौ बेबादि सुदेरनो हाया।",
    'Route':
        'लामा',
    'On this date':
        'बे तारिखआव',
    'Cost':
        'खरसा',
    'Original return':
        'गुबुन रिटार्न',
    'Belated return (not filed)':
        'देरि रिटार्न (फाइल खालामै)',
    'Revised return (filed)':
        'सुदेरनाय रिटार्न (फाइल खालामनाय)',
    'Updated return':
        'गोदान खालामनाय रिटार्न',
    'No fee':
        'मासुल गैया',
    'Fee by income':
        'आयबादि मासुल',
    'Fee by income, plus interest':
        'आयबादि मासुल, लोगोसे सुद',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'बेजों मासुलआ $1 जागोन नामा $2 जागोन थि जायो'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 सिम आयआव $1 आरो बेनिखुइ बांसिनाव $3 (रिटार्न फाइल खालामनो नांगौ नङा जायोब्ला मासुल गैया)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 सिम आयआव $1 आरो बेनिखुइ बांसिनाव $3'),
    ('^(\\d+) days left$',
     '$1 सान थादों'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'फाइल खालामनो जायखिजाया गैया: $1नोंथांनि रिटार्नआ बेबादिनो थागोन$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 नि गासै लामाफोर बन्द जाबाय: $1चार्टार्ड एकाउन्टेन्टजों सोलो$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'खाजना बोसोर 2026-27 आ $1 आव जोबो: $2नोंथांनि रिटार्नखौ $3 सिम फाइल खालामनो नांगौ$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'नोंथांनि रिटार्नखौ $1 सिम फाइल खालामनो नांगौ: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'देरि रिटार्नआ $1 सिम खेवनाय दं: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'देरि रिटार्ननि समआ $1 आव जोबबाय: $2गोदान खालामनाय रिटार्न एबा देरि निमाहा$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'नोंथांनि रिटार्नखौ सुदेर: $1$2 सिम खेवनाय$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'सुदेरनायनि समआ $1 आव जोबबाय: $2गोदान खालामनाय रिटार्न$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     "2026-27 नि रिटार्नखौ खाजना बोसोर जोबनायनि उनाव, इ-फाइलिं पोर्टालाव बेनि फर्मफोर फैब्लाल' फाइल खालामनो हायो। $1 सिम फाइल खालामोब्ला देरि मासुल गैया, देरिनि सुदबो गैया।"),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 सिम फाइल खालामोब्ला देरि मासुल गैया, देरिनि सुदबो गैया।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'जोबथा तारिखआ $1 जादोंमोन। दानो फाइल खालामनाय रिटार्नाव $2 देरि मासुल (दफा 428(a)) लागो, आरो जोबथा तारिखआव होनाय नङै खाजनायाव दानफ्रोमाव एबा बेनि बाहागोनि थाखाय $3 सुद (दफा 423)। $4देरि फाइलिं मासुल केलकुलेटर$5 नाय।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     "2026-27 नि गोदान खालामनाय रिटार्न (दफा 263(6)) आ $1 सिम खेवनाय दं। बेयाव खाजना बांनांगोन: बेयो नोंथांनि खाजना खमनो एबा रिफान्ड बांहोनो हाया, आरो बोसोरआव मोनसेल'। $2 सिम फाइल खालामोब्ला खाजना आरो सुदनि $3 गुबुन खाजना लागो (दफा 267(5))। $4गोदान खालामनाय रिटार्न केलकुलेटर$5 नाय।"),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     "देरि निमाहानि उनाव रिटार्न: रिफान्ड लानो नांगौब्ला एबा खहा सिगाङाव लाबोनो नांगौब्ला, आरो थार जाथाय थायोब्ला, नोंथाङा देरि निमाहा (condonation) बिनो हायो आरो गनायथि मोनब्लाल' रिटार्न फाइल खालामनो हायो। रिटार्न फाइलिं लामा दिन्थिग्राआव $1देरि निमाहानि उनाव फाइलिं$2 नाय।"),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 सिम सुदेरोब्ला मासुल गैया; बेयो खाजना बोसोर जोबनायनि गुबां दाननि तारिख। बेनि उनाव मासुलआ $2 (दफा 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 नि उनाव, बेनि मानि खाजना बोसोर जोबनायनि गुबां दाननि उनाव, सुदेरनाय रिटार्नाव $2 मासुल लागो (दफा 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'सुदेरनाय रिटार्नआ नोंथाङा फाइल खालामनाय रिटार्ननि जायगा लायो: आय, खावखारनाय, TDS क्रेडिट एबा बिबुंथि। $1सुदेरनाय रिटार्न नायसंनाय$2 नाय।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'जायखिजाया गोरोन्थि मोनोब्ला सुदेरनाय रिटार्नआ $1 सिम खेवनाय दं। $2सुदेरनाय रिटार्न नायसंनाय$3 नाय।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'सुदेरनायनि समआ $1 आव जोबबाय। गोग्लैनाय आय मोनोब्ला गोदान खालामनाय रिटार्नआ $2 सिम खेवनाय दं।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'गोदान खालामनाय रिटार्ननि समआ $1 सिम जादोंमोन। बेनि उनावबो बिफाना फिन बिजिरनो हायो।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'तारिख गोग्लैयोब्ला देरि रिटार्नआ $1 सिम खेवनाय दं, $2 देरि मासुल (दफा 428(a)) आरो होनाय नङै खाजनायाव दानफ्रोमाव $3 सुदजों (दफा 423)।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 गोनां खाजनायाव सुद: $4 सिम $3 दाननि $2, आरो $6 आव फाइल खालामोब्ला $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     "$1 सिम खेवनाय (फाइल खालामनाय रिटार्ननि उनाव माथो $2 नि गाबोन सान निफ्रायल': पोर्टालाव नायसं)"),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सिम खेवनाय'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 निफ्राय बन्द'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 नि गाबोन सान निफ्राय'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 मासुल, लोगोसे सुद'),
    ('^(₹[\\d,]+) fee$',
     '$1 मासुल'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 सिम मासुल गैया'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 निफ्राय $2 सिम गुबुन खाजना'),
    ('^(\\d+%) more tax$',
     '$1 गुबुन खाजना'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 नि तारिखआव नायसंनाय। जायखिजाया रिटार्नखौ $2 साननि सिङाव इ-भेरिफाइ खालाम, नङाब्ला बेखौ फाइल खालामै होन्नानै मानो। बेयो मोनथाइ, बुद्धि नङा: जाय बोसोरनि बिजिरनाय जागासिनो दं, बेनि थाखाय चार्टार्ड एकाउन्टेन्टनिफ्राय सोंङो।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 नि रिटार्ननि थाखाय आंनि लामा: $1'),
]
