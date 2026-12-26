"""or page or/amt-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/amt.py (the form) and static/t/amt.js (the result). Figures come from
TB.tax.AMT in static/tax.js through tools.amt."""
import config as C

from tools.amt import amt as _amt, pc as _pc
from tools.i18n.engine import inr as _inr
from ..ui import SHORT

_A = _amt()["A"]
R = dict(rate=_pc(_A["rate"]), coop=_pc(_A["coop"]), ifsc=_pc(_A["ifsc"]), free=_inr(_A["freeUpto"]), yrs=_A["carryYears"])

PAGE = dict(
    name='ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର (AMT) କାଲକୁଲେଟର',
    title='ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର (AMT) କାଲକୁଲେଟର: ଫର୍ମ, LLP ଓ ଅନ୍ୟମାନଙ୍କ ପାଇଁ' + " | " + C.SITE_NAME,
    desc='ଧାରା 206(2) ଅନୁସାରେ 2026-27ର ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର: ସମନ୍ୱିତ ମୋଟ ଆୟ, ସାଧାରଣ କର ସହ ତୁଳନା, ଓ ଆଗକୁ ନିଆଯାଉଥିବା କ୍ରେଡିଟ।',
    blurb='ଲାଭ ଉପରେ ରିହାତି ନେଉଥିବା ଫର୍ମ, LLP, ସମବାୟ ସମିତି ବା ବ୍ୟକ୍ତି ପାଇଁ: ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର, ତାହା ସାଧାରଣ କରଠାରୁ ଅଧିକ କି ନାହିଁ, ଓ ଆଗକୁ ଯାଉଥିବା କ୍ରେଡିଟ।',
    h1='ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର (AMT) କାଲକୁଲେଟର',
    lede='ଲାଭ ଉପରେ ରିହାତି ନେଉଥିବା ଫର୍ମ, LLP, ସମବାୟ ସମିତି ବା ବ୍ୟକ୍ତିଙ୍କୁ ସମନ୍ୱିତ ମୋଟ ଆୟର ଅତି କମରେ {rate} କର ଦେବାକୁ ପଡ଼େ। ବର୍ଷର ହିସାବ ଦିଅନ୍ତୁ ଓ ଦେଖନ୍ତୁ AMT ଆପଣଙ୍କ ସାଧାରଣ କରଠାରୁ ଅଧିକ କି ନାହିଁ, ଓ କେତେ କ୍ରେଡିଟ ବଳେ।'.format(**R),
    small='କର ବର୍ଷ 2026-27, ବାସିନ୍ଦା, ସବୁ ଆୟ ସାଧାରଣ ହାରରେ (ବିଶେଷ ହାରର ପୁଞ୍ଜି ଲାଭ ନାହିଁ), ଓ କୌଣସି ବିଦେଶୀ କର କ୍ରେଡିଟ ନାହିଁ। ସାଧାରଣ କର ଓ AMT ଦୁହିଁରେ ସରଚାର୍ଜ (ସୀମାନ୍ତ ରିହାତି ସହ) ଓ ସେସ ଧରାଯାଇଛି, ଯେପରି ରିଟର୍ନ ଫର୍ମରେ ଧରାଯାଇ ଆସିଛି; ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ସହ ନିଶ୍ଚିତ କରନ୍ତୁ।' + ' ' + SHORT,
    secs=[
        ('ଏହା କିପରି କାମ କରେ', [
            'ସମନ୍ୱିତ ମୋଟ ଆୟ: ମୋଟ ଆୟ, ସେଥିରେ ଧାରା 138 ରୁ 152 (149 ନୁହେଁ)ର ରିହାତି ଯୋଡ଼ି, ଓ ଧାରା 46ର ରିହାତିରୁ ସେହି ସମ୍ପତ୍ତି ପାଉଥିବା ଅବକ୍ଷୟ ବାଦ ଦେଇ (ଧାରା 206(2)(b)(i))।',
            'AMT: ସମନ୍ୱିତ ମୋଟ ଆୟର {rate}; ସମବାୟ ସମିତି ପାଇଁ {coop}, ଓ କେବଳ ପରିବର୍ତ୍ତନୀୟ ବିଦେଶୀ ମୁଦ୍ରାରେ ରୋଜଗାର କରୁଥିବା IFSC ୟୁନିଟ ପାଇଁ {ifsc}। ସାଧାରଣ କର ପରି ସରଚାର୍ଜ ଓ ସେସ ଯୋଡ଼ାଯାଏ।'.format(**R),
            'କେଉଁଟି ଦେବେ: ସାଧାରଣ କର AMTଠାରୁ କମ ହେଲେ ଆପଣ AMT ଦିଅନ୍ତି (ଧାରା 206(2)(a))।',
            'କ୍ରେଡିଟ: ସାଧାରଣ କରଠାରୁ ଅଧିକ ଦିଆଯାଇଥିବା AMT କ୍ରେଡିଟ ହୁଏ। ପରବର୍ତ୍ତୀ କୌଣସି ବର୍ଷରେ ସାଧାରଣ କର AMTଠାରୁ ଅଧିକ ହେଲେ, ସେହି ପାର୍ଥକ୍ୟ ପର୍ଯ୍ୟନ୍ତ ଏହା ସମନ୍ୱୟ ହୁଏ, ସର୍ବାଧିକ {yrs} କର ବର୍ଷ। ଏଥିରେ ସୁଧ ମିଳେ ନାହିଁ।'.format(**R),
        ]),
        ('ଏହା କାହା ଉପରେ ଲାଗୁ ହୁଏ ନାହିଁ', [
            'ଯିଏ ଧାରା 138 ରୁ 152 (149 ବ୍ୟତୀତ) ବା ଧାରା 46 ଅଧୀନରେ କୌଣସି ରିହାତି ନିଅନ୍ତି ନାହିଁ।',
            'ନୂଆ କର ବ୍ୟବସ୍ଥା (ଧାରା 202), ଓ ଧାରା 203 ବା 204ର ହାର ବାଛିଥିବା ସମବାୟ ସମିତି (ଏହି କାଲକୁଲେଟର ସମିତିକୁ ସାଧାରଣ ହାରରେ ଧରେ)।',
            'ଯେଉଁ ବ୍ୟକ୍ତି ବା HUFର ସମନ୍ୱିତ ମୋଟ ଆୟ {free} ପର୍ଯ୍ୟନ୍ତ।'.format(**R),
            'କମ୍ପାନୀ: ସେମାନଙ୍କ ପାଇଁ ଏହା ବଦଳରେ ବୁକ ପ୍ରଫିଟ ଉପରେ ସର୍ବନିମ୍ନ ବିକଳ୍ପ କର (MAT) ଅଛି (ଧାରା 206(1))।',
        ]),
        ('ପ୍ରଶ୍ନ', [
            'LLP କାହିଁକି AMT ଦେବ? ଷ୍ଟାର୍ଟଅପ ରିହାତି (ଧାରା 140) ନେଉଥିବା LLPର ସାଧାରଣ କର AMTଠାରୁ ବହୁତ ତଳକୁ ଯାଇପାରେ। ସେତେବେଳେ ଏହା AMT ଦିଏ, ଓ ଅଧିକ ଦିଆଯାଇଥିବା ଟଙ୍କା ପରେ କ୍ରେଡିଟ ଭାବେ ଫେରି କାମରେ ଆସେ।',
            'ରିପୋର୍ଟ ଦରକାର କି? ହଁ: ଧାର୍ଯ୍ୟ ତାରିଖ ପୂର୍ବରୁ Form No. 67 (ନିୟମ 138)ରେ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ରିପୋର୍ଟ (ଧାରା 206(2)(j))।',
            'ଯେଉଁ ବର୍ଷ AMT ଲାଗୁ ନୁହେଁ, ସେ ବର୍ଷ ପୁରୁଣା କ୍ରେଡିଟ ବ୍ୟବହାର କରିହେବ କି? ହଁ, ସାଧାରଣ କରରୁ AMT ବାଦ ଦେଲେ ଯାହା ବଳେ ସେତିକି ପର୍ଯ୍ୟନ୍ତ (ଧାରା 206(2)(i))।',
        ]),
    ],
)

W = {}

E = {
    'Who pays':
        'କିଏ ଦିଅନ୍ତି',
    'You are':
        'ଆପଣ',
    'An individual':
        'ବ୍ୟକ୍ତି',
    'An HUF':
        'HUF',
    'A firm or LLP':
        'ଫର୍ମ ବା LLP',
    'A co-operative society':
        'ସମବାୟ ସମିତି',
    'Tax regime':
        'କର ବ୍ୟବସ୍ଥା',
    'Old regime':
        'ପୁରୁଣା ବ୍ୟବସ୍ଥା',
    'New regime':
        'ନୂଆ ବ୍ୟବସ୍ଥା',
    'Individuals and HUFs only':
        'କେବଳ ବ୍ୟକ୍ତି ଓ HUF',
    'Age on 31 March 2027':
        '31 ମାର୍ଚ୍ଚ 2027ରେ ବୟସ',
    'Individuals only':
        'କେବଳ ବ୍ୟକ୍ତି',
    'A unit in an IFSC, earning only in convertible foreign exchange?':
        "ଆପଣ କ'ଣ IFSCରେ ଏପରି ୟୁନିଟ ଯାହା କେବଳ ପରିବର୍ତ୍ତନୀୟ ବିଦେଶୀ ମୁଦ୍ରାରେ ରୋଜଗାର କରେ?",
    'Tax year 2026-27':
        'କର ବର୍ଷ 2026-27',
    'Total income':
        'ମୋଟ ଆୟ',
    'After all deductions':
        'ସବୁ ରିହାତି ପରେ',
    'Deductions under sections 138 to 152':
        'ଧାରା 138 ରୁ 152 ଅଧୀନରେ ରିହାତି',
    'Startup, infrastructure and other profit deductions (old 80-IA to 80RRB), not section 149':
        'ଷ୍ଟାର୍ଟଅପ, ଭିତ୍ତିଭୂମି ଓ ଲାଭ ଉପରେ ଅନ୍ୟ ରିହାତି (ପୁରୁଣା 80-IA ରୁ 80RRB), ଧାରା 149 ନୁହେଁ',
    'Section 46 deduction':
        'ଧାରା 46ର ରିହାତି',
    'Capital spending of a specified business (old 35AD)':
        'ନିର୍ଦ୍ଦିଷ୍ଟ ବ୍ୟବସାୟର ପୁଞ୍ଜି ଖର୍ଚ୍ଚ (ପୁରୁଣା 35AD)',
    'Depreciation those assets would have got':
        'ସେହି ସମ୍ପତ୍ତି ପାଉଥିବା ଅବକ୍ଷୟ',
    'Under section 33':
        'ଧାରା 33 ଅନୁସାରେ',
    'AMT credit from earlier years':
        'ପୂର୍ବ ବର୍ଷଗୁଡ଼ିକର AMT କ୍ରେଡିଟ',
    'AMT credit brought forward':
        'ଆଗକୁ ଅଣାଯାଇଥିବା AMT କ୍ରେଡିଟ',
    'Your alternate minimum tax':
        'ଆପଣଙ୍କ ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର',
    'Enter your total income and the deductions you claimed.':
        'ଆପଣଙ୍କ ମୋଟ ଆୟ ଓ ନେଇଥିବା ରିହାତି ଦିଅନ୍ତୁ।',
    'Firm, company or sole proprietor: tax compared':
        'ଫର୍ମ, କମ୍ପାନୀ ନା ଏକକ ମାଲିକାନା: କର ତୁଳନା',
    'Tax saved by the section 46 write-off':
        'ଧାରା 46ର ପୂରା ରିହାତିରେ କର ସଞ୍ଚୟ',
    'Work out your advance tax':
        'ଆପଣଙ୍କ ଅଗ୍ରିମ କର ହିସାବ କରନ୍ତୁ',
    'AMT applies only if you claim a deduction under sections 138 to 152 (other than 149) or section 46 (section 206(2)(c)).':
        'ଆପଣ ଧାରା 138 ରୁ 152 (149 ବ୍ୟତୀତ) ବା ଧାରା 46 ଅଧୀନରେ ରିହାତି ନେଲେ ହିଁ AMT ଲାଗୁ ହୁଏ (ଧାରା 206(2)(c))।',
    'AMT doesn’t apply in the new regime (section 206(2)(d)(ii)).':
        'ନୂଆ କର ବ୍ୟବସ୍ଥାରେ AMT ଲାଗୁ ହୁଏ ନାହିଁ (ଧାରା 206(2)(d)(ii))।',
    'Adjusted total income':
        'ସମନ୍ୱିତ ମୋଟ ଆୟ',
    'Regular tax':
        'ସାଧାରଣ କର',
    'Tax payable':
        'ଦେୟ କର',
    'AMT credit made this year':
        'ଏ ବର୍ଷ ହୋଇଥିବା AMT କ୍ରେଡିଟ',
    'AMT credit set off this year':
        'ଏ ବର୍ଷ ସମନ୍ୱୟ ହୋଇଥିବା AMT କ୍ରେଡିଟ',
    'AMT credit carried forward':
        'ଆଗକୁ ନିଆଯାଉଥିବା AMT କ୍ରେଡିଟ',
    'As you entered':
        'ଆପଣ ଯେପରି ଦେଇଛନ୍ତି',
    'Add: deductions under sections 138 to 152':
        'ଯୋଡ଼ନ୍ତୁ: ଧାରା 138 ରୁ 152ର ରିହାତି',
    'Section 206(2)(b)(i)(I)':
        'ଧାରା 206(2)(b)(i)(I)',
    'Add: section 46 deduction less depreciation':
        'ଯୋଡ଼ନ୍ତୁ: ଧାରା 46ର ରିହାତି, ଅବକ୍ଷୟ ବାଦ ଦେଇ',
    'Section 206(2)(b)(i)':
        'ଧାରା 206(2)(b)(i)',
    'Regular tax, with surcharge and cess':
        'ସାଧାରଣ କର, ସରଚାର୍ଜ ଓ ସେସ ସହ',
    'On total income':
        'ମୋଟ ଆୟ ଉପରେ',
    'AMT, with surcharge and cess':
        'AMT, ସରଚାର୍ଜ ଓ ସେସ ସହ',
    'Less: AMT credit set off':
        'ବାଦ: ସମନ୍ୱୟ ହୋଇଥିବା AMT କ୍ରେଡିଟ',
    'Up to regular tax less AMT, section 206(2)(g)':
        'ସାଧାରଣ କରରୁ AMT ବାଦ ଦେଲେ ଯାହା ବଳେ ସେତିକି ପର୍ଯ୍ୟନ୍ତ, ଧାରା 206(2)(g)',
    'AMT, section 206(2)(a)':
        'AMT, ଧାରା 206(2)(a)',
    'You need an accountant’s report in Form No. 67 (rule 138) before the due date (section 206(2)(j)).':
        'ଧାର୍ଯ୍ୟ ତାରିଖ ପୂର୍ବରୁ Form No. 67 (ନିୟମ 138)ରେ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ରିପୋର୍ଟ ଦରକାର (ଧାରା 206(2)(j))।',
    'No credit can be set off this year: regular tax is not more than AMT.':
        'ଏ ବର୍ଷ କୌଣସି କ୍ରେଡିଟ ସମନ୍ୱୟ ହୋଇପାରିବ ନାହିଁ: ସାଧାରଣ କର AMTଠାରୁ ଅଧିକ ନୁହେଁ।',
    'Regular tax is worked out in the old regime, at slab rates.':
        'ସାଧାରଣ କର ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ, ସ୍ଲାବ ହାରରେ ହିସାବ କରାଯାଇଛି।',
    'No interest is paid on AMT credit (section 206(2)(f)).':
        'AMT କ୍ରେଡିଟ ଉପରେ ସୁଧ ମିଳେ ନାହିଁ (ଧାରା 206(2)(f))।',
}

P = [
    ('^You pay alternate minimum tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ଆପଣ ବିକଳ୍ପ ସର୍ବନିମ୍ନ କର ଦେବେ: $1$2$3'),
    ('^You pay regular tax: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'ଆପଣ ସାଧାରଣ କର ଦେବେ: $1$2$3'),
    ('^That is (−?₹[\\d,.]+) more than your regular tax of (−?₹[\\d,.]+)\\. The (−?₹[\\d,.]+) is a credit for later years, when regular tax is more than AMT, for up to (\\d+) tax years\\.$',
     'ଏହା ଆପଣଙ୍କ $2 ସାଧାରଣ କରଠାରୁ $1 ଅଧିକ। ଏହି $3 ପରବର୍ତ୍ତୀ ବର୍ଷ ପାଇଁ କ୍ରେଡିଟ, ଯେତେବେଳେ ସାଧାରଣ କର AMTଠାରୁ ଅଧିକ ହେବ, ସର୍ବାଧିକ $4 କର ବର୍ଷ।'),
    ('^AMT doesn’t apply: your adjusted total income is not more than (−?₹[\\d,.]+) \\(section 206\\(2\\)\\(d\\)\\(iii\\)\\)\\.$',
     'AMT ଲାଗୁ ହୁଏ ନାହିଁ: ଆପଣଙ୍କ ସମନ୍ୱିତ ମୋଟ ଆୟ $1ଠାରୁ ଅଧିକ ନୁହେଁ (ଧାରା 206(2)(d)(iii))।'),
    ('^Regular tax of (−?₹[\\d,.]+) is not less than AMT of (−?₹[\\d,.]+), so AMT is not due\\.$',
     '$1 ସାଧାରଣ କର $2 AMTଠାରୁ କମ ନୁହେଁ, ତେଣୁ AMT ଦେବାକୁ ପଡ଼ିବ ନାହିଁ।'),
    ('^AMT at ([\\d.]+%)$',
     '$1 ହାରରେ AMT'),
    ('^([\\d.]+%) of adjusted total income$',
     'ସମନ୍ୱିତ ମୋଟ ଆୟର $1'),
    ('^(Adjusted total income|Regular tax|AMT at [\\d.]+%|Tax payable|AMT credit made this year|AMT credit set off this year|AMT credit carried forward): (.+)$',
     '$1: $2'),
]
