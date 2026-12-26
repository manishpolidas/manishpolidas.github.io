"""or page or/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ବୋନସ, ରାଇଟ୍ସ ଓ ଡିମର୍ଜର ଖର୍ଚ୍ଚ କାଲକୁଲେଟର',
    title='ବୋନସ ସେୟାର, ରାଇଟ୍ସ ଇସ୍ୟୁ ଓ ଡିମର୍ଜର: ଖର୍ଚ୍ଚ ଓ ଧାରଣ ତାରିଖ' + " | " + C.SITE_NAME,
    desc='ବୋନସ ଇସ୍ୟୁ, ରାଇଟ୍ସ ଇସ୍ୟୁ ବା ଡିମର୍ଜର ପରେ ପ୍ରତ୍ୟେକ ଲଟର ଖର୍ଚ୍ଚ ଓ ଧାରଣ ତାରିଖ, 2025 ଆଇନର ଧାରା 90(6), 73 ଓ 2(101) ଅନୁସାରେ।',
    blurb='ବୋନସ ସେୟାର, ରାଇଟ୍ସ ସେୟାର ବା ଡିମର୍ଜରରୁ ସେୟାର ପାଇଛନ୍ତି? ପ୍ରତ୍ୟେକ ଲଟର ଖର୍ଚ୍ଚ ଓ ଧାରଣ ତାରିଖ ଦେଖନ୍ତୁ।',
    h1='ବୋନସ, ରାଇଟ୍ସ ଓ ଡିମର୍ଜର ଖର୍ଚ୍ଚ କାଲକୁଲେଟର',
    lede='ବୋନସ ଇସ୍ୟୁ, ରାଇଟ୍ସ ଇସ୍ୟୁ ବା ଡିମର୍ଜର ଆପଣଙ୍କ ସେୟାରକୁ ଅଲଗା ଅଲଗା ଲଟରେ ଭାଗ କରେ, ପ୍ରତ୍ୟେକର ନିଜ ଖର୍ଚ୍ଚ ଓ ତାରିଖ। ଆପଣଙ୍କ ପାଖରେ ଥିବା ସେୟାର ଓ କମ୍ପାନୀର ସର୍ତ୍ତ ଦିଅନ୍ତୁ। ପ୍ରତ୍ୟେକ ଲଟର ଖର୍ଚ୍ଚ, ସେୟାର ପିଛା ଖର୍ଚ୍ଚ, କେଉଁ ତାରିଖରୁ ଗଣାଯିବ ଓ କେବେ ଦୀର୍ଘମିଆଦି ହେବ, ଦେଖିବେ।',
    small='ସେୟାରର ଭଗ୍ନାଂଶ ଛାଡ଼ି ଦିଆଯାଏ। ଦେଖାଯାଇଥିବା ତାରିଖରୁ 12 ମାସ (ତାଲିକାଭୁକ୍ତ) ବା 24 ମାସ ପୂରଣ ହେବାର ପରଦିନଠାରୁ ଲଟ ଦୀର୍ଘମିଆଦି ହୁଏ, ତେଣୁ ଠିକ ବର୍ଷପୂର୍ତ୍ତି ଦିନ ବିକ୍ରି ଏବେ ବି ସ୍ୱଳ୍ପମିଆଦି। ପ୍ରକୃତ ସଂଖ୍ୟା ଆପଣଙ୍କ କଣ୍ଟ୍ରାକ୍ଟ ନୋଟ ଓ କମ୍ପାନୀର ସୂଚନା ସ୍ଥିର କରେ। ' + SHORT,
    secs=[
        ('ପ୍ରତ୍ୟେକ କର୍ପୋରେଟ ଆକ୍ସନର ନିୟମ', [
            'ବୋନସ ସେୟାରର ଖର୍ଚ୍ଚ ଶୂନ, ଏବଂ ସେଗୁଡ଼ିକ ଆବଣ୍ଟନ (allotment) ତାରିଖରୁ ଗଣାଯାଏ (ଧାରା 90(6)(d), ପୁରୁଣା 55(2)(aa); ଧାରା 2(101))। ମୂଳ ସେୟାର ନିଜ ଖର୍ଚ୍ଚ ଓ ତାରିଖ ରଖେ। ନିଆଯାଇଥିବା ରାଇଟ୍ସ ସେୟାରର ଖର୍ଚ୍ଚ ଆପଣ ଯାହା ଦେଇଛନ୍ତି (ଧାରା 90(6)(c)), ଏବଂ ଆବଣ୍ଟନ ତାରିଖରୁ ଗଣାଯାଏ। ବିକ୍ରି କରିଥିବା ବା ଛାଡ଼ିଥିବା ରାଇଟ୍ସ ଅଧିକାରର ଖର୍ଚ୍ଚ ଶୂନ, ଅଫର ତାରିଖରୁ ଗଣାଯାଏ (ଧାରା 90(6)(b))।',
            'ଡିମର୍ଜରରେ ନୂଆ କମ୍ପାନୀର ସେୟାରର ଖର୍ଚ୍ଚ ଆପଣଙ୍କ ମୂଳ ଖର୍ଚ୍ଚର A × B ÷ C, ବାକି ମୂଳ ସେୟାର ପାଖରେ ରହେ (ଧାରା 73, ସାରଣୀ: କ୍ରମ 14 ଓ 15, ପୁରୁଣା 49(2C) ଓ (2D))। B ହେଉଛି ଡିମର୍ଜରରେ ଯାଇଥିବା ସମ୍ପତ୍ତିର ନିଟ ବୁକ ଭାଲ୍ୟୁ, C ହେଉଛି ଡିମର୍ଜର ଠିକ ଆଗରୁ କମ୍ପାନୀର ନେଟୱର୍ଥ: ପରିଶୋଧିତ ସେୟାର ପୁଞ୍ଜି ଓ ସାଧାରଣ ସଞ୍ଚିତି (ଧାରା 73(2)(c))। ନୂଆ କମ୍ପାନୀ ଭାରତୀୟ ହେଲେ ତାର ସେୟାର ମୂଳ ସେୟାର କିଣିବା ତାରିଖରୁ ଗଣାଯାଏ (ଧାରା 2(101))।',
        ]),
        ('ସ୍ୱଳ୍ପମିଆଦି ନା ଦୀର୍ଘମିଆଦି', [
            'ଭାରତର ଷ୍ଟକ ଏକ୍ସଚେଞ୍ଜରେ ତାଲିକାଭୁକ୍ତ ସେୟାର 12 ମାସରୁ ଅଧିକ ରଖିଲେ ଦୀର୍ଘମିଆଦି; ତାଲିକାଭୁକ୍ତ ନଥିବା ବା ବିଦେଶୀ ସେୟାର 24 ମାସରୁ ଅଧିକ ରଖିଲେ (ଧାରା 2(101), ପୁରୁଣା 2(42A))। ବୋନସ ଓ ରାଇଟ୍ସ ସେୟାରର ଗଣନା ଆବଣ୍ଟନ ତାରିଖରୁ ଅଲଗା ଆରମ୍ଭ ହୁଏ, ତେଣୁ ମୂଳ ସେୟାର ଦୀର୍ଘମିଆଦି ହେଲେ ବି ଏଗୁଡ଼ିକ ସ୍ୱଳ୍ପମିଆଦି ହୋଇପାରେ।',
            'ସେୟାର ପାଇବା ବିକ୍ରି ନୁହେଁ। ଆମ ବୁଝାମଣାରେ କର କେବଳ ବିକ୍ରି ବେଳେ ଲାଗେ, ଏବଂ ସେତେବେଳେ ଏହି ଖର୍ଚ୍ଚ ଓ ତାରିଖ କାମରେ ଆସେ।',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'କର୍ପୋରେଟ ଆକ୍ସନ',
    'What did the company do?':
        'କମ୍ପାନୀ କଣ କଲା?',
    'Bonus issue':
        'ବୋନସ ଇସ୍ୟୁ',
    'Rights issue':
        'ରାଇଟ୍ସ ଇସ୍ୟୁ',
    'Demerger':
        'ଡିମର୍ଜର',
    'Are the shares listed on a stock exchange in India?':
        'ସେୟାରଗୁଡ଼ିକ ଭାରତର କୌଣସି ଷ୍ଟକ ଏକ୍ସଚେଞ୍ଜରେ ତାଲିକାଭୁକ୍ତ କି?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'ତାଲିକାଭୁକ୍ତ: 12 ମାସ ପରେ ଦୀର୍ଘମିଆଦି। ନହେଲେ 24 ମାସ ପରେ (ଧାରା 2(101))',
    'Your shares before it':
        'ତା ଆଗରୁ ଆପଣଙ୍କ ସେୟାର',
    'Number of shares you held':
        'ଆପଣଙ୍କ ପାଖରେ କେତୋଟି ସେୟାର ଥିଲା',
    'Before the bonus, rights or demerger':
        'ବୋନସ, ରାଇଟ୍ସ ବା ଡିମର୍ଜର ଆଗରୁ',
    'What you paid for them, in all':
        'ସେଗୁଡ଼ିକ ପାଇଁ ମୋଟ କେତେ ଦେଇଥିଲେ',
    '₹, with the charges of buying':
        '₹, କିଣିବା ଖର୍ଚ୍ଚ ସହିତ',
    'Date you bought them':
        'ଆପଣ ସେଗୁଡ଼ିକ କେବେ କିଣିଥିଲେ',
    'Shares bought on different days: one purchase at a time':
        'ଅଲଗା ଦିନରେ କିଣିଥିବା ସେୟାର: ଥରକେ ଗୋଟିଏ କିଣା',
    'The company’s terms':
        'କମ୍ପାନୀର ସର୍ତ୍ତ',
    'New shares in the ratio':
        'ଅନୁପାତରେ ନୂଆ ସେୟାର',
    'The first number: 1 in a 1:2 ratio':
        'ପ୍ରଥମ ସଂଖ୍ୟା: 1:2 ଅନୁପାତରେ 1',
    'For every this many shares held':
        'ପ୍ରତି ଏତିକି ସେୟାରରେ',
    'The second number: 2 in a 1:2 ratio':
        'ଦ୍ୱିତୀୟ ସଂଖ୍ୟା: 1:2 ଅନୁପାତରେ 2',
    'Date of allotment':
        'ଆବଣ୍ଟନ (allotment) ତାରିଖ',
    'For rights you sold, the date of the offer':
        'ବିକ୍ରି କରିଥିବା ରାଇଟ୍ସ ପାଇଁ ଅଫର ତାରିଖ',
    'Did you take the rights shares?':
        'ଆପଣ ରାଇଟ୍ସ ସେୟାର ନେଇଥିଲେ କି?',
    'Yes, I paid for them':
        'ହଁ, ମୁଁ ଟଙ୍କା ଦେଇଥିଲି',
    'No, I sold or gave up the right':
        'ନା, ମୁଁ ଅଧିକାର ବିକ୍ରି କଲି ବା ଛାଡ଼ିଦେଲି',
    'Price paid per rights share':
        'ପ୍ରତି ରାଇଟ୍ସ ସେୟାରରେ ଦେଇଥିବା ଦାମ',
    '₹, as in the offer':
        '₹, ଅଫରରେ ଯେପରି ଥିଲା',
    'What did the company publish?':
        'କମ୍ପାନୀ କଣ ପ୍ରକାଶ କଲା?',
    'Net book value and net worth':
        'ନିଟ ବୁକ ଭାଲ୍ୟୁ ଓ ନେଟୱର୍ଥ',
    'A cost split percentage':
        'ଖର୍ଚ୍ଚ ବଣ୍ଟନର ପ୍ରତିଶତ',
    'Net book value of the assets transferred':
        'ଡିମର୍ଜରରେ ଯାଇଥିବା ସମ୍ପତ୍ତିର ନିଟ ବୁକ ଭାଲ୍ୟୁ (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'କମ୍ପାନୀ ଯେପରି ପ୍ରକାଶ କଲା, ଯେକୌଣସି ଏକକରେ, ଯେପରି ₹ କୋଟି',
    'Net worth of the company before the demerger':
        'ଡିମର୍ଜର ଆଗରୁ କମ୍ପାନୀର ନେଟୱର୍ଥ',
    'Paid-up capital plus general reserves, in the same unit':
        'ପରିଶୋଧିତ ପୁଞ୍ଜି ଓ ସାଧାରଣ ସଞ୍ଚିତି, ସେହି ଏକକରେ',
    'Share of the cost for the new company, in %':
        'ନୂଆ କମ୍ପାନୀ ଭାଗର ଖର୍ଚ୍ଚ, %ରେ',
    'From the company’s note to shareholders':
        'ସେୟାରଧାରୀଙ୍କ ପାଇଁ କମ୍ପାନୀର ନୋଟରୁ',
    'Enter your shares and the company’s terms to see each lot.':
        'ପ୍ରତ୍ୟେକ ଲଟ ଦେଖିବାକୁ ଆପଣଙ୍କ ସେୟାର ଓ କମ୍ପାନୀର ସର୍ତ୍ତ ଦିଅନ୍ତୁ।',
    'Your lots':
        'ଆପଣଙ୍କ ଲଟ',
    'Short-term or long-term on the sale date':
        'ବିକ୍ରି ତାରିଖରେ ସ୍ୱଳ୍ପମିଆଦି ନା ଦୀର୍ଘମିଆଦି',
    'Tax on the shares you sell':
        'ବିକ୍ରି କରୁଥିବା ସେୟାର ଉପରେ କର',
    'Check the dates.':
        'ତାରିଖଗୁଡ଼ିକ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Enter the number of shares you held and the date you bought them.':
        'ଆପଣଙ୍କ ପାଖରେ କେତୋଟି ସେୟାର ଥିଲା ଓ କେବେ କିଣିଥିଲେ, ଦିଅନ୍ତୁ।',
    'Enter what you paid for the shares.':
        'ସେୟାର ପାଇଁ ଆପଣ ଯାହା ଦେଇଥିଲେ, ଦିଅନ୍ତୁ।',
    'Enter the ratio: new shares for every so many shares held.':
        'ଅନୁପାତ ଦିଅନ୍ତୁ: ପ୍ରତି ଏତିକି ସେୟାରରେ କେତୋଟି ନୂଆ ସେୟାର।',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'ଏହି ଅନୁପାତରେ ଆପଣ ଗୋଟିଏ ବି ନୂଆ ସେୟାର ପାଉନାହାନ୍ତି। ଅନୁପାତ ଓ ସେୟାର ସଂଖ୍ୟା ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Enter the date of the offer.':
        'ଅଫର ତାରିଖ ଦିଅନ୍ତୁ।',
    'Enter the date of allotment.':
        'ଆବଣ୍ଟନ ତାରିଖ ଦିଅନ୍ତୁ।',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ଆବଣ୍ଟନ ତାରିଖ ସେୟାର କିଣିବା ତାରିଖ ଆଗରୁ। ଦୁଇଟି ତାରିଖ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Enter the price you paid per rights share.':
        'ପ୍ରତି ରାଇଟ୍ସ ସେୟାରରେ ଦେଇଥିବା ଦାମ ଦିଅନ୍ତୁ।',
    'Enter the net book value and the net worth the company published.':
        'କମ୍ପାନୀ ପ୍ରକାଶ କରିଥିବା ନିଟ ବୁକ ଭାଲ୍ୟୁ ଓ ନେଟୱର୍ଥ ଦିଅନ୍ତୁ।',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'ନିଟ ବୁକ ଭାଲ୍ୟୁ ନେଟୱର୍ଥଠାରୁ ଅଧିକ: ଏଥିରେ ନୂଆ ସେୟାର ଉପରେ ଆପଣଙ୍କ ସମୁଦାୟ ଖର୍ଚ୍ଚଠାରୁ ବି ଅଧିକ ଯିବ। କମ୍ପାନୀର ସଂଖ୍ୟା ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Lot':
        'ଲଟ',
    'Shares':
        'ସେୟାର',
    'Cost per share':
        'ସେୟାର ପିଛା ଖର୍ଚ୍ଚ',
    'Held from':
        'କେଉଁ ତାରିଖରୁ',
    'Long-term if sold from':
        'ଏହି ତାରିଖରୁ ବିକ୍ରି କଲେ ଦୀର୍ଘମିଆଦି',
    'Original shares':
        'ମୂଳ ସେୟାର',
    'Original shares, after the demerger':
        'ମୂଳ ସେୟାର, ଡିମର୍ଜର ପରେ',
    'Bonus shares':
        'ବୋନସ ସେୟାର',
    'Rights shares':
        'ରାଇଟ୍ସ ସେୟାର',
    'Rights entitlement sold':
        'ବିକ୍ରି କରିଥିବା ରାଇଟ୍ସ ଅଧିକାର',
    'New company’s shares':
        'ନୂଆ କମ୍ପାନୀର ସେୟାର',
    'New shares':
        'ନୂଆ ସେୟାର',
    'Cost of the bonus shares':
        'ବୋନସ ସେୟାରର ଖର୍ଚ୍ଚ',
    'Nil (section 90(6)(d))':
        'ଶୂନ (ଧାରା 90(6)(d))',
    'Cost of the rights shares':
        'ରାଇଟ୍ସ ସେୟାରର ଖର୍ଚ୍ଚ',
    'Cost of the rights entitlement':
        'ରାଇଟ୍ସ ଅଧିକାରର ଖର୍ଚ୍ଚ',
    'Nil (section 90(6)(b))':
        'ଶୂନ (ଧାରା 90(6)(b))',
    'New company’s share of the cost':
        'ନୂଆ କମ୍ପାନୀ ଭାଗର ଖର୍ଚ୍ଚ',
    'Left with the original shares':
        'ମୂଳ ସେୟାର ପାଖରେ ବାକି ଖର୍ଚ୍ଚ',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ରାଇଟ୍ସ ଅଧିକାର 12 ମାସ ନିୟମ ପାଇଁ ତାଲିକାଭୁକ୍ତ ଧରାଯାଏ କି ନାହିଁ, ତାହା ଏଠାରେ ସ୍ଥିର ହୋଇନାହିଁ। ଅଧିକାଂଶ ଅଧିକାର ଅଫରର କିଛି ସପ୍ତାହ ଭିତରେ ବିକ୍ରି ହୁଏ, ଯାହା ଦୁଇ ପ୍ରକାରେ ସ୍ୱଳ୍ପମିଆଦି।',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ଆମ ବୁଝାମଣାରେ ନୂଆ କମ୍ପାନୀର ସେୟାର ଆପଣଙ୍କ କିଣିବା ତାରିଖ କେବଳ ସେତେବେଳେ ରଖେ ଯେତେବେଳେ ତାହା ଭାରତୀୟ କମ୍ପାନୀ (ଧାରା 2(101))। ନେଟୱର୍ଥ ଅର୍ଥ ଡିମର୍ଜର ଠିକ ଆଗରୁ କମ୍ପାନୀ ଖାତାରେ ପରିଶୋଧିତ ସେୟାର ପୁଞ୍ଜି ଓ ସାଧାରଣ ସଞ୍ଚିତି (ଧାରା 73(2)(c))। କମ୍ପାନୀ ପ୍ରକାଶ କରିଥିବା ସଂଖ୍ୟା ହିଁ ନିଅନ୍ତୁ।',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'ସେୟାରର ଭଗ୍ନାଂଶ ଛାଡ଼ି ଦିଆଯାଇଛି; କମ୍ପାନୀ ସାଧାରଣତଃ ତା ବଦଳରେ ନଗଦ ଦିଏ। ଆପଣଙ୍କ ଡିମାଟ ଆକାଉଣ୍ଟରେ ସେୟାର ସଂଖ୍ୟା ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 ଫେବୃଆରୀ 2018 ଆଗରୁ କିଣିଥିବା ତାଲିକାଭୁକ୍ତ ସେୟାର, ବା ତା ଆଗରୁ ଆବଣ୍ଟିତ ବୋନସ ସେୟାର, ଅଧିକ ଖର୍ଚ୍ଚ ନେଇପାରେ: 31 ଜାନୁଆରୀ 2018ର ଦାମ (ଧାରା 90(7))। ସେୟାର କ୍ୟାପିଟାଲ ଗେନ୍ସ କାଲକୁଲେଟର ତାହା ହିସାବ କରେ।',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ଏପ୍ରିଲ 2001 ଆଗରୁ ରଖିଥିବା ସେୟାର ପାଇଁ ଖର୍ଚ୍ଚ ବଦଳରେ 1 ଏପ୍ରିଲ 2001ର ମୂଲ୍ୟ ନେଇପାରନ୍ତି (ଧାରା 90(9)(a))।',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ। ପ୍ରକୃତ ଖର୍ଚ୍ଚ ଓ ତାରିଖ କମ୍ପାନୀର ସୂଚନା ଓ ଆପଣଙ୍କ କଣ୍ଟ୍ରାକ୍ଟ ନୋଟ ସ୍ଥିର କରେ। ସେୟାର ପାଇବା ବିକ୍ରି ନୁହେଁ: ଖର୍ଚ୍ଚ ଓ ତାରିଖ ବିକ୍ରି ବେଳେ କାମରେ ଆସେ।',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3ଟି ବୋନସ ସେୟାର, $4ଶୂନ$5 ଖର୍ଚ୍ଚରେ'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3ଟି ରାଇଟ୍ସ ସେୟାର, ଖର୍ଚ୍ଚ $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'ବିକ୍ରି କରିଥିବା ରାଇଟ୍ସ ଅଧିକାର: ଖର୍ଚ୍ଚ $1ଶୂନ$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'ଆପଣଙ୍କ ଖର୍ଚ୍ଚରୁ $1$2$3 ନୂଆ କମ୍ପାନୀର ସେୟାରକୁ ଯାଏ'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ଆପଣଙ୍କ ବୋନସ ସେୟାର $1ରୁ ଗଣାଯାଏ, ଯାହା ଆବଣ୍ଟନ ତାରିଖ (ଧାରା 2(101))। ମୂଳ ସେୟାର ନିଜ ଖର୍ଚ୍ଚ ଓ ତାରିଖ ରଖେ।'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'ଆପଣଙ୍କ ରାଇଟ୍ସ ସେୟାର $1ରୁ ଗଣାଯାଏ, ଯାହା ଆବଣ୍ଟନ ତାରିଖ (ଧାରା 2(101))। ମୂଳ ସେୟାର ନିଜ ଖର୍ଚ୍ଚ ଓ ତାରିଖ ରଖେ।'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'ଅଧିକାର ପାଇଁ ମିଳିଥିବା ପୂରା ଦାମ, ବିକ୍ରି ଖର୍ଚ୍ଚ ବାଦ ଦେଇ, ଲାଭ। ଏହା $1ରୁ ଗଣାଯାଏ, ଯାହା ଅଫର ତାରିଖ (ଧାରା 2(101))।'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'ଦୁଇଟି ଲଟ $1ରୁ ଗଣାଯାଏ, ଯେଉଁଦିନ ଆପଣ ମୂଳ ସେୟାର କିଣିଥିଲେ (ଧାରା 2(101))। ଦୁଇଟିର ଖର୍ଚ୍ଚ ମିଶି ଆପଣ ଦେଇଥିବା $2।'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, କେବଳ ପୂରା ସେୟାର'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (ଧାରା 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (ଧାରା 73, ସାରଣୀ: କ୍ରମ 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (ଧାରା 73, ସାରଣୀ: କ୍ରମ 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (କ୍ରମ 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'କମ୍ପାନୀ ଦେଇଥିବା ପ୍ରତିଶତ ଦିଅନ୍ତୁ, $1ରୁ ଅଧିକ ଓ $2 ପର୍ଯ୍ୟନ୍ତ।'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1ଟି ସେୟାର, ଖର୍ଚ୍ଚ $2, $3ରୁ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
