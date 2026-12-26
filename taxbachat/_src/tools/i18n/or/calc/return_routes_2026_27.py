"""or page or/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 ରିଟର୍ନ: ବାଟ, ଫି ଓ ସୁଧ',
    title='2026-27 ରିଟର୍ନ ଛୁଟିଗଲା ବା ଭୁଲ? ବାଟ, ଫି ଓ ସୁଧ' + " | " + C.SITE_NAME,
    desc='2026-27 ରିଟର୍ନ ଛୁଟିଗଲା ବା ଭୁଲ ଅଛି? କୌଣସି ତାରିଖରେ ଦେଖନ୍ତୁ: ଶେଷ ତାରିଖ, ବିଳମ୍ବିତ, ସଂଶୋଧିତ ଓ ଅଦ୍ୟତନ ରିଟର୍ନର ସମୟ, ବିଳମ୍ବ ଫି ଓ ସୁଧ।',
    blurb='2026-27 ରିଟର୍ନ ଦାଖଲ ହୋଇନି ବା ଭୁଲ ମିଳିଲା? ଏପ୍ରିଲ 2027 ରୁ କୌଣସି ତାରିଖରେ ଖୋଲା ବାଟ: ବିଳମ୍ବିତ, ସଂଶୋଧିତ ବା ଅଦ୍ୟତନ ରିଟର୍ନ, ଫି ଓ ସୁଧ।',
    h1='2026-27 ରିଟର୍ନ ଛୁଟିଗଲା ବା ଭୁଲ? ଆପଣଙ୍କ ବାଟ, ଫି ଓ ସୁଧ',
    lede='କର ବର୍ଷ 2026-27 ଆୟକର ଅଧିନିୟମ, 2025 ଅଧୀନରେ ପ୍ରଥମ ବର୍ଷ, ଆଉ ଏହାର ରିଟର୍ନ ଏପ୍ରିଲ 2027 ରୁ ଦାଖଲ କରାଯାଇପାରିବ। ଆପଣଙ୍କ ଆୟ କେଉଁ ପ୍ରକାରର, ରିଟର୍ନ ଦାଖଲ କରିଛନ୍ତି କି ନାହିଁ, ଓ ସେଥିରେ ବଦଳ ଦରକାର କି ନାହିଁ କୁହନ୍ତୁ। ସେହି ତାରିଖରେ ଖୋଲା ବାଟ, ତାର ଶେଷ ଦିନ, ଫି ଓ ନ ଦିଆଯାଇଥିବା କର ଉପରେ ସୁଧ ଦେଖିବେ।',
    small='କେବଳ କର ବର୍ଷ 2026-27 ଓ ସାଧାରଣ ମାମଲା ପାଇଁ: ଯେଉଁ ବର୍ଷର ନିର୍ଦ୍ଧାରଣ (assessment), ଚଢ଼ାଉ ବା ସର୍ଭେ ଚାଲିଛି ତାହା ନୁହେଁ, ଓ ଟ୍ରାନ୍ସଫର ପ୍ରାଇସିଂ ରିପୋର୍ଟ ଥିବା ମାମଲା ନୁହେଁ। ' + SHORT,
    secs=[
        ('2026-27 ର ବାଟ ଓ ତାରିଖ', [
            'ମୂଳ ରିଟର୍ନ (ଧାରା 263(1)): 31 ଜୁଲାଇ 2027 ସୁଦ୍ଧା; ଅଡିଟ ବିନା ବ୍ୟବସାୟ ଆୟ ଥିଲେ 31 ଅଗଷ୍ଟ 2027, ଅଡିଟ ଥିଲେ 31 ଅକ୍ଟୋବର 2027। କୌଣସି ଫି ନାହିଁ।',
            'ବିଳମ୍ବିତ ରିଟର୍ନ (ଧାରା 263(4)): 31 ଡିସେମ୍ବର 2027 ସୁଦ୍ଧା, ଅର୍ଥାତ କର ବର୍ଷ ଶେଷ ହେବାର ନଅ ମାସ ଭିତରେ। ବିଳମ୍ବ ଫି: ମୋଟ ଆୟ ₹5 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ହେଲେ ₹1,000, ତାଠାରୁ ଅଧିକ ହେଲେ ₹5,000 (ଧାରା 428(a)), ସାଙ୍ଗରେ ନ ଦିଆଯାଇଥିବା କର ଉପରେ ମାସିକ 1% ସୁଧ (ଧାରା 423)।',
            'ସଂଶୋଧିତ ରିଟର୍ନ (ଧାରା 263(5), ଅର୍ଥ ଅଧିନିୟମ, 2026 ଦ୍ୱାରା ବଦଳିଥିବା): 31 ମାର୍ଚ୍ଚ 2028 ସୁଦ୍ଧା, ଅର୍ଥାତ କର ବର୍ଷ ଶେଷ ହେବାର ବାର ମାସ ଭିତରେ। 31 ଡିସେମ୍ବର 2027 ପରେ ସେହି ଫି ଲାଗେ (ଧାରା 428(b))।',
            'ଅଦ୍ୟତନ ରିଟର୍ନ (ଧାରା 263(6)): 31 ମାର୍ଚ୍ଚ 2032 ସୁଦ୍ଧା, ପରବର୍ତ୍ତୀ ଆର୍ଥିକ ବର୍ଷ ଶେଷରୁ 48 ମାସ, କର ଓ ସୁଧର 25% ରୁ 70% ଅତିରିକ୍ତ କର ସହ।',
        ]),
        ('କିପରି ବ୍ୟବହାର କରିବେ', [
            'ଆପଣଙ୍କ ଆୟର ପ୍ରକାର ବାଛନ୍ତୁ, ରିଟର୍ନ ଦାଖଲ କରିଛନ୍ତି କି ନାହିଁ ଓ ସେଥିରେ ବଦଳ ଦରକାର କି ନାହିଁ କୁହନ୍ତୁ।',
            'ଚାହିଁଲେ ମୋଟ ଆୟ ଓ ନ ଦିଆଯାଇଥିବା କର ଦିଅନ୍ତୁ: ଆୟରୁ ଫି ସ୍ଥିର ହୁଏ, ବାକି କରରୁ ସୁଧ।',
            "ତାରିଖ ଖାଲି ରଖିଲେ ଭାରତର ଆଜିର ତାରିଖ ନିଆଯାଏ; 31 ମାର୍ଚ୍ଚ 2027 ପରର କୌଣସି ତାରିଖ ବାଛି ଦେଖନ୍ତୁ ସେତେବେଳେ କ'ଣ ଖୋଲା ରହିବ।",
        ]),
        ('ମନେ ରଖନ୍ତୁ', [
            '2026-27 ରିଟର୍ନ କର ବର୍ଷ ଶେଷ ହେବା (31 ମାର୍ଚ୍ଚ 2027) ପରେ ହିଁ ଦାଖଲ କରାଯାଇପାରିବ। 25 ଡିସେମ୍ବର 2026 ସୁଦ୍ଧା ପୋର୍ଟାଲରେ 2026-27 ର ଫର୍ମ ଆସିନଥିଲା: ଦାଖଲ ପୂର୍ବରୁ ତାରିଖ ଓ ଫି ସେଠାରେ ଯାଞ୍ଚ କରନ୍ତୁ।',
            'ଏହି ତାରିଖ ଓ ରାଶି ଅଧିନିୟମକୁ ଆମ ବୁଝାମଣା ଅନୁସାରେ ପଢ଼ି ଦିଆଯାଇଛି। ଯେକୌଣସି ରିଟର୍ନ 30 ଦିନ ଭିତରେ ଇ-ଭେରିଫାଇ ହେଲେ ହିଁ ଗଣାଯାଏ।',
            'ଏହି ପୃଷ୍ଠା କିଛି ଦାଖଲ କରେନାହିଁ, ବିଳମ୍ବ କ୍ଷମା ବିଷୟରେ ନିଷ୍ପତ୍ତି ନିଏନାହିଁ, ଓ 30 ନଭେମ୍ବରର ଟ୍ରାନ୍ସଫର ପ୍ରାଇସିଂ ମାମଲା ଦେଖେନାହିଁ।',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'ଆପଣଙ୍କ 2026-27 ରିଟର୍ନ',
    'Your income':
        'ଆପଣଙ୍କ ଆୟ',
    'Salary, pension or other income':
        'ଦରମା, ପେନସନ ବା ଅନ୍ୟ ଆୟ',
    'Business, no audit':
        'ବ୍ୟବସାୟ, ଅଡିଟ ନାହିଁ',
    'Accounts audited':
        'ହିସାବର ଅଡିଟ ହୁଏ',
    'Filed your 2026-27 return?':
        '2026-27 ରିଟର୍ନ ଦାଖଲ କରିଛନ୍ତି?',
    'Not yet':
        'ଏପର୍ଯ୍ୟନ୍ତ ନାହିଁ',
    'If filed: need to change something?':
        'ଦାଖଲ କରିଥିଲେ: କିଛି ବଦଳାଇବାକୁ ଅଛି କି?',
    'Correct a mistake or add income':
        'ଭୁଲ ସୁଧାରିବା ବା ଆୟ ଯୋଡ଼ିବା',
    'Fee and interest':
        'ଫି ଓ ସୁଧ',
    'Total income for 2026-27':
        '2026-27 ର ମୋଟ ଆୟ',
    'Tax unpaid at the due date':
        'ଶେଷ ତାରିଖରେ ନ ଦିଆଯାଇଥିବା କର',
    'Your tax less TDS and advance tax':
        'ଆପଣଙ୍କ କରରୁ TDS ଓ ଅଗ୍ରିମ କର ବାଦ ଦେଇ',
    'Check another date':
        'ଅନ୍ୟ ତାରିଖ ଯାଞ୍ଚ କରନ୍ତୁ',
    'Blank is today; pick a date to plan ahead':
        'ଖାଲି ରଖିଲେ ଆଜି; ଆଗୁଆ ଯୋଜନା ପାଇଁ ତାରିଖ ବାଛନ୍ତୁ',
    'Your routes':
        'ଆପଣଙ୍କ ବାଟ',
    'Choose whether you filed your 2026-27 return.':
        'ଆପଣ 2026-27 ରିଟର୍ନ ଦାଖଲ କରିଛନ୍ତି କି ନାହିଁ ବାଛନ୍ତୁ।',
    'Work out the late fee and interest':
        'ବିଳମ୍ବ ଫି ଓ ସୁଧ ହିସାବ କରନ୍ତୁ',
    'Work out the tax on an updated return':
        'ଅଦ୍ୟତନ ରିଟର୍ନ ଉପରେ କର ହିସାବ କରନ୍ତୁ',
    '1 day left':
        '1 ଦିନ ବାକି',
    'today is the last day':
        'ଆଜି ଶେଷ ଦିନ',
    'Every window for 2026-27 has closed.':
        '2026-27 ର ସବୁ ବାଟ ବନ୍ଦ ହୋଇଯାଇଛି।',
    'Enter the tax unpaid at the due date to see the interest.':
        'ସୁଧ ଦେଖିବାକୁ ଶେଷ ତାରିଖରେ ନ ଦିଆଯାଇଥିବା କର ଦିଅନ୍ତୁ।',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'ଅଦ୍ୟତନ ରିଟର୍ନ କେବଳ ଆୟ ବା କର ଯୋଡ଼ିପାରେ। ଯେଉଁ ଭୁଲରେ ଆପଣଙ୍କ କର କମିଥାନ୍ତା, ତାହା ଏପରି ସୁଧାରି ହୁଏନାହିଁ।',
    'Route':
        'ବାଟ',
    'On this date':
        'ଏହି ତାରିଖରେ',
    'Cost':
        'ଖର୍ଚ୍ଚ',
    'Original return':
        'ମୂଳ ରିଟର୍ନ',
    'Belated return (not filed)':
        'ବିଳମ୍ବିତ ରିଟର୍ନ (ଦାଖଲ ହୋଇନି)',
    'Revised return (filed)':
        'ସଂଶୋଧିତ ରିଟର୍ନ (ଦାଖଲ ହୋଇଛି)',
    'Updated return':
        'ଅଦ୍ୟତନ ରିଟର୍ନ',
    'No fee':
        'କୌଣସି ଫି ନାହିଁ',
    'Fee by income':
        'ଆୟ ଅନୁସାରେ ଫି',
    'Fee by income, plus interest':
        'ଆୟ ଅନୁସାରେ ଫି, ସାଙ୍ଗରେ ସୁଧ',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ଏହାରୁ ସ୍ଥିର ହୁଏ ଫି $1 ହେବ ନା $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 ପର୍ଯ୍ୟନ୍ତ ଆୟରେ $1 ଓ ତାଠାରୁ ଅଧିକରେ $3 (ରିଟର୍ନ ବାଧ୍ୟତାମୂଳକ ନ ଥିଲେ କୌଣସି ଫି ନାହିଁ)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 ପର୍ଯ୍ୟନ୍ତ ଆୟରେ $1 ଓ ତାଠାରୁ ଅଧିକରେ $3'),
    ('^(\\d+) days left$',
     '$1 ଦିନ ବାକି'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'କିଛି ଦାଖଲ କରିବାକୁ ନାହିଁ: $1ଆପଣଙ୍କ ରିଟର୍ନ ଯେମିତି ଅଛି ସେମିତି ରହିବ$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 ର ସବୁ ବାଟ ବନ୍ଦ ହୋଇଯାଇଛି: $1ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ସହ କଥା ହୁଅନ୍ତୁ$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'କର ବର୍ଷ 2026-27 $1 ରେ ଶେଷ ହୁଏ: $2ଆପଣଙ୍କ ରିଟର୍ନ $3 ସୁଦ୍ଧା ଦାଖଲ କରିବାକୁ ହେବ$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ଆପଣଙ୍କ ରିଟର୍ନ $1 ସୁଦ୍ଧା ଦାଖଲ କରିବାକୁ ହେବ: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'ବିଳମ୍ବିତ ରିଟର୍ନ $1 ସୁଦ୍ଧା ଖୋଲା: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'ବିଳମ୍ବିତ ରିଟର୍ନର ସମୟ $1 ରେ ଶେଷ ହେଲା: $2ଅଦ୍ୟତନ ରିଟର୍ନ ବା ବିଳମ୍ବ କ୍ଷମା$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ଆପଣଙ୍କ ରିଟର୍ନ ସଂଶୋଧନ କରନ୍ତୁ: $1$2 ସୁଦ୍ଧା ଖୋଲା$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'ସଂଶୋଧନର ସମୟ $1 ରେ ଶେଷ ହେଲା: $2ଅଦ୍ୟତନ ରିଟର୍ନ$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 ରିଟର୍ନ କର ବର୍ଷ ଶେଷ ହେବା ପରେ, ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ ତାର ଫର୍ମ ଆସିଲେ ହିଁ ଦାଖଲ କରାଯାଇପାରିବ। $1 ସୁଦ୍ଧା ଦାଖଲ କଲେ ବିଳମ୍ବ ଫି ନାହିଁ, ବିଳମ୍ବର ସୁଧ ମଧ୍ୟ ନାହିଁ।'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 ସୁଦ୍ଧା ଦାଖଲ କଲେ ବିଳମ୍ବ ଫି ନାହିଁ, ବିଳମ୍ବର ସୁଧ ମଧ୍ୟ ନାହିଁ।'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'ଶେଷ ତାରିଖ $1 ଥିଲା। ଏବେ ଦାଖଲ ହେଉଥିବା ରିଟର୍ନରେ $2 ବିଳମ୍ବ ଫି (ଧାରା 428(a)) ଲାଗେ, ଆଉ ଶେଷ ତାରିଖରେ ନ ଦିଆଯାଇଥିବା କର ଉପରେ ପ୍ରତି ମାସ ବା ମାସର ଅଂଶ ପାଇଁ $3 ସୁଧ (ଧାରା 423)। $4ବିଳମ୍ବ ଦାଖଲ ଫି କାଲକୁଲେଟର$5 ଦେଖନ୍ତୁ।'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 ର ଅଦ୍ୟତନ ରିଟର୍ନ (ଧାରା 263(6)) $1 ସୁଦ୍ଧା ଖୋଲା। ଏଥିରେ କର ବଢ଼ିବା ଦରକାର: ଏହା ଆପଣଙ୍କ କର କମାଇ ବା ରିଫଣ୍ଡ ବଢ଼ାଇ ପାରିବ ନାହିଁ, ଆଉ ବର୍ଷରେ ଗୋଟିଏ ହିଁ ହୁଏ। $2 ସୁଦ୍ଧା ଦାଖଲ କଲେ କର ଓ ସୁଧର $3 ଅତିରିକ୍ତ କର ଲାଗେ (ଧାରା 267(5))। $4ଅଦ୍ୟତନ ରିଟର୍ନ କାଲକୁଲେଟର$5 ଦେଖନ୍ତୁ।'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'ବିଳମ୍ବ କ୍ଷମା ପରେ ରିଟର୍ନ: ରିଫଣ୍ଡ ନେବାର ଥିଲେ ବା କ୍ଷତି ଆଗକୁ ନେବାର ଥିଲେ, ଓ ପ୍ରକୃତ ଅସୁବିଧା ଥିଲେ, ଆପଣ ବିଳମ୍ବ କ୍ଷମା (condonation) ମାଗିପାରିବେ ଓ ଅନୁମୋଦନ ପରେ ହିଁ ଦାଖଲ କରିପାରିବେ। ରିଟର୍ନ ଦାଖଲ ଗାଇଡରେ $1ବିଳମ୍ବ କ୍ଷମା ପରେ ଦାଖଲ$2 ଦେଖନ୍ତୁ।'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ସୁଦ୍ଧା ସଂଶୋଧନ କଲେ କୌଣସି ଫି ନାହିଁ; ଏହା କର ବର୍ଷ ଶେଷ ହେବାର ନଅ ମାସର ତାରିଖ। ତା ପରେ ଫି $2 (ଧାରା 428(b))।'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 ପରେ, ଅର୍ଥାତ କର ବର୍ଷ ଶେଷ ହେବାର ନଅ ମାସ ପରେ, ସଂଶୋଧିତ ରିଟର୍ନରେ $2 ଫି ଲାଗେ (ଧାରା 428(b))।'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ସଂଶୋଧିତ ରିଟର୍ନ ଆପଣ ଦାଖଲ କରିଥିବା ରିଟର୍ନର ସ୍ଥାନ ନିଏ: ଆୟ, ରିହାତି, TDS କ୍ରେଡିଟ ବା ବିବରଣୀ। $1ସଂଶୋଧିତ ରିଟର୍ନ ଯାଞ୍ଚ$2 ଦେଖନ୍ତୁ।'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'କୌଣସି ଭୁଲ ମିଳିଲେ ସଂଶୋଧିତ ରିଟର୍ନ $1 ସୁଦ୍ଧା ଖୋଲା। $2ସଂଶୋଧିତ ରିଟର୍ନ ଯାଞ୍ଚ$3 ଦେଖନ୍ତୁ।'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ସଂଶୋଧନର ସମୟ $1 ରେ ଶେଷ ହେଲା। ଛୁଟିଯାଇଥିବା ଆୟ ମିଳିଲେ ଅଦ୍ୟତନ ରିଟର୍ନ $2 ସୁଦ୍ଧା ଖୋଲା।'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'ଅଦ୍ୟତନ ରିଟର୍ନର ସମୟ $1 ସୁଦ୍ଧା ଥିଲା। ତା ପରେ ମଧ୍ୟ ବିଭାଗ ପୁଣି ନିର୍ଦ୍ଧାରଣ କରିପାରେ।'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'ତାରିଖ ଛୁଟିଲେ ବିଳମ୍ବିତ ରିଟର୍ନ $1 ସୁଦ୍ଧା ଖୋଲା, $2 ବିଳମ୍ବ ଫି (ଧାରା 428(a)) ଓ ନ ଦିଆଯାଇଥିବା କର ଉପରେ ମାସିକ $3 ସୁଧ (ଧାରା 423) ସହ।'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ବକେୟା କର ଉପରେ ସୁଧ: $4 ସୁଦ୍ଧା $3 ମାସ ପାଇଁ $2, ଆଉ $6 ରେ ଦାଖଲ କଲେ $5।'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 ସୁଦ୍ଧା ଖୋଲା (ଦାଖଲ ହୋଇଥିବା ରିଟର୍ନ ପରେ ହୁଏତ $2 ର ପରଦିନଠାରୁ ହିଁ: ପୋର୍ଟାଲରେ ଦେଖନ୍ତୁ)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ସୁଦ୍ଧା ଖୋଲା'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ଠାରୁ ବନ୍ଦ'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ର ପରଦିନଠାରୁ'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 ଫି, ସାଙ୍ଗରେ ସୁଧ'),
    ('^(₹[\\d,]+) fee$',
     '$1 ଫି'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 ସୁଦ୍ଧା କୌଣସି ଫି ନାହିଁ'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 ରୁ $2 ଅତିରିକ୍ତ କର'),
    ('^(\\d+%) more tax$',
     '$1 ଅତିରିକ୍ତ କର'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 ତାରିଖରେ ଯାଞ୍ଚ କରାଗଲା। ଯେକୌଣସି ରିଟର୍ନ $2 ଦିନ ଭିତରେ ଇ-ଭେରିଫାଇ କରନ୍ତୁ, ନହେଲେ ତାହା ଦାଖଲ ହୋଇନଥିବା ବୋଲି ଧରାଯାଏ। ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ: ଯେଉଁ ବର୍ଷର ନିର୍ଦ୍ଧାରଣ ଚାଲିଛି, ତାହା ପାଇଁ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କୁ ପଚାରନ୍ତୁ।'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 ରିଟର୍ନ ପାଇଁ ମୋର ବାଟ: $1'),
]
