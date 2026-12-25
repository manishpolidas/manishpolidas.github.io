"""Odia page or/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ବ୍ୟବସାୟ ସୀମା ମିଟର',
    title=f'ବ୍ୟବସାୟ ସୀମା ମିଟର: ଅଡିଟ୍, ହିସାବ ଖାତା, GST, ଅନୁମାନିତ ଟିକସ, ଓଡ଼ିଆରେ, {Y}' + f" | {C.SITE_NAME}",
    desc='ଏପର୍ଯ୍ୟନ୍ତ ଓ ଆଶା କରୁଥିବା ପ୍ରାପ୍ତି ଲେଖନ୍ତୁ: ଅନୁମାନିତ ଟିକସ ଯୋଜନା, ଟିକସ ଅଡିଟ୍, ହିସାବ ଖାତା ଓ GST ପଞ୍ଜୀକରଣ ସୀମା ଆଗରୁ କେତେ ସୁଯୋଗ ବାକି ଅଛି।',
    blurb='ଏ ବର୍ଷ ଆପଣଙ୍କ ବ୍ୟବସାୟ କେଉଁ ସୀମା ପାର କଲା, ଓ କେତେ ସୁଯୋଗ ବାକି ଅଛି।',
    h1='ବ୍ୟବସାୟ ସୀମା ମିଟର',
    lede='ଏ ବର୍ଷ ଏପର୍ଯ୍ୟନ୍ତ ପ୍ରାପ୍ତି ଓ ବର୍ଷର ବାକି ସମୟରେ ଆଶା କରୁଥିବା ପ୍ରାପ୍ତି ଲେଖନ୍ତୁ। ଦେଖନ୍ତୁ ଅନୁମାନିତ ଟିକସ ଯୋଜନା, ଟିକସ ଅଡିଟ୍, ହିସାବ ଖାତା ଓ GST ପଞ୍ଜୀକରଣ ସୀମା ଆଗରୁ କେତେ ସୁଯୋଗ ବାକି ଅଛି, ଓ କେଉଁ ସୀମା ଆପଣ ପାର କରିସାରିଛନ୍ତି।',
    small=f'ନିବାସୀ ବ୍ୟକ୍ତି ବା HUF ପାଇଁ, ଟିକସ ବର୍ଷ {Y}, ନୂଆ ବ୍ୟବସ୍ଥାର ମୂଳ ଛାଡ଼ ସହ। ଅଙ୍କ କେବଳ ବ୍ୟବସାୟ ବା ବୃତ୍ତିର।' + " " + SHORT,
    secs=[('ସୀମାଗୁଡ଼ିକ', [
        'ଅନୁମାନିତ ଟିକସ ଯୋଜନା (ଧାରା 58): ଟର୍ନଓଭର ₹2 କୋଟି ପର୍ଯ୍ୟନ୍ତ, ବା ନଗଦ ପ୍ରାପ୍ତିର 5% ବା କମ୍ ହେଲେ ₹3 କୋଟି; ଧାରା 62(4) ତାଲିକାର ବୃତ୍ତି ପାଇଁ ₹50 ଲକ୍ଷ ବା ₹75 ଲକ୍ଷ।',
        'ଟିକସ ଅଡିଟ୍ (ଧାରା 63): ଟର୍ନଓଭର ₹1 କୋଟିରୁ ଅଧିକ, ବା ନଗଦ ପ୍ରାପ୍ତି ଓ ନଗଦ ପେମେଣ୍ଟ ଉଭୟ 5% ବା କମ୍ ହେଲେ ₹10 କୋଟି; ବୃତ୍ତିରେ ₹50 ଲକ୍ଷରୁ ଅଧିକ। ଯୋଜନାର ସୀମା ଭିତରେ ଧରାଯାଇଥିବା ଲାଭ ଘୋଷଣା କଲେ ଅଡିଟ୍ ନାହିଁ।',
        'ହିସାବ ଖାତା (ଧାରା 62): ପୂର୍ବ ତିନି ବର୍ଷର କୌଣସି ବର୍ଷରେ ଆୟ ₹2,50,000 ରୁ ବା ଟର୍ନଓଭର ₹25 ଲକ୍ଷରୁ ଅଧିକ ହେଲେ; ଧାରା 62(4) ତାଲିକାର ବୃତ୍ତି ପାଇଁ ସବୁବେଳେ।',
        'GST ପଞ୍ଜୀକରଣ: ସାମଗ୍ରୀରେ ₹40 ଲକ୍ଷରୁ, ସେବାରେ ₹20 ଲକ୍ଷରୁ ଅଧିକ ଟର୍ନଓଭର, କିଛି ରାଜ୍ୟରେ କମ୍। ପାର ହେବାର 30 ଦିନ ଭିତରେ ପଞ୍ଜୀକରଣ କରନ୍ତୁ।',
    ]), ('ମିଟର କିପରି କାମ କରେ', [
        'ବର୍ଷର ଆପଣଙ୍କ ଅଙ୍କ = ଏପର୍ଯ୍ୟନ୍ତ ମିଳିଥିବା ଟଙ୍କା ଓ 31 ମାର୍ଚ୍ଚ 2027 ପର୍ଯ୍ୟନ୍ତ ଆଶା କରୁଥିବା ଟଙ୍କା; ବାକି ସୁଯୋଗ ହେଉଛି ପ୍ରତ୍ୟେକ ସୀମା ପର୍ଯ୍ୟନ୍ତ ବ୍ୟବଧାନ।',
        'ମୂଳ ଛାଡ଼ଠାରୁ ଅଧିକ ଆୟ ସହ ଧରାଯାଇଥିବା ଲାଭଠାରୁ କମ୍ ଘୋଷଣା କଲେ ଏହି ବର୍ଷ ହିଁ ହିସାବ ଖାତା ଓ ଅଡିଟ୍ ଦରକାର (ଧାରା 58(3) ଓ 62(2)(c))।',
        'ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ। ନିୟମଗୁଡ଼ିକ ଟିକସ ଅଡିଟ୍, ହିସାବ ଖାତା ଓ GST ପଞ୍ଜୀକରଣ ଚେକରରେ ଥିବା ପରି।',
    ])])

W = {}

E = {
    'Your business':
        'ଆପଣଙ୍କ ବ୍ୟବସାୟ',
    'Your work':
        'ଆପଣଙ୍କ କାମ',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'ଧାରା 62(4) ର ତାଲିକା: ଆଇନ, ଚିକିତ୍ସା, ଇଞ୍ଜିନିୟରିଂ, ସ୍ଥାପତ୍ୟ, ଆକାଉଣ୍ଟାନ୍ସି, ବୈଷୟିକ ପରାମର୍ଶ, ଇଣ୍ଟେରିୟର ଡେକୋରେସନ, ସୂଚନା ପ୍ରଯୁକ୍ତି (IT), କମ୍ପାନୀ ସେକ୍ରେଟାରୀ',
    'A business selling goods':
        'ସାମଗ୍ରୀ ବିକ୍ରି କରୁଥିବା ବ୍ୟବସାୟ',
    'A business selling services':
        'ସେବା ଦେଉଥିବା ବ୍ୟବସାୟ',
    'A business selling goods and services':
        'ସାମଗ୍ରୀ ଓ ସେବା, ଦୁଇଟିର ବ୍ୟବସାୟ',
    'A profession on the section 62(4) list':
        'ଧାରା 62(4) ତାଲିକାର ବୃତ୍ତି',
    'Another profession or freelancing':
        'ଅନ୍ୟ ବୃତ୍ତି ବା ଫ୍ରିଲାନ୍ସିଂ',
    'Pick your state':
        'ଆପଣଙ୍କ ରାଜ୍ୟ ବାଛନ୍ତୁ',
    'Your state or union territory':
        'ଆପଣଙ୍କ ରାଜ୍ୟ ବା କେନ୍ଦ୍ରଶାସିତ ଅଞ୍ଚଳ',
    'For the GST limit, which is lower in some states':
        'GST ସୀମା ପାଇଁ, ଯାହା କିଛି ରାଜ୍ୟରେ କମ୍',
    'Receipts for 2026-27':
        '2026-27 ର ପ୍ରାପ୍ତି',
    'Receipts so far':
        'ଏପର୍ଯ୍ୟନ୍ତ ପ୍ରାପ୍ତି',
    'Sales or fees since 1 April 2026':
        '1 ଏପ୍ରିଲ 2026 ଠାରୁ ବିକ୍ରି ବା ଫି',
    'Expected for the rest of the year':
        'ବର୍ଷର ବାକି ସମୟରେ ଆଶା',
    'Up to 31 March 2027':
        '31 ମାର୍ଚ୍ଚ 2027 ପର୍ଯ୍ୟନ୍ତ',
    'Share received in cash (%)':
        'ନଗଦରେ ମିଳିଥିବା ଅଂଶ (%)',
    'Cash, and cheques or drafts that are not account payee':
        'ନଗଦ, ଓ ଏପରି ଚେକ୍ ବା ଡ୍ରାଫ୍ଟ ଯାହା ଆକାଉଣ୍ଟ-ପେୟୀ ନୁହେଁ',
    'More than 5% of my payments are in cash':
        'ମୋର 5% ରୁ ଅଧିକ ପେମେଣ୍ଟ ନଗଦରେ ହୁଏ',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'ତେବେ ଅଡିଟ୍ ସୀମା ₹10 କୋଟି ନୁହେଁ, ₹1 କୋଟି',
    'Profit and other income':
        'ଲାଭ ଓ ଅନ୍ୟ ଆୟ',
    'Profit you will declare for the year':
        'ବର୍ଷର ଯେଉଁ ଲାଭ ଆପଣ ଘୋଷଣା କରିବେ',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'ଖାଲି: ଧରାଯାଇଥିବା ଲାଭ (6% ବା 8%, ବା 50%)',
    'Other income':
        'ଅନ୍ୟ ଆୟ',
    'Salary after the standard deduction, interest, rent and the rest':
        'ଷ୍ଟାଣ୍ଡାର୍ଡ ଡିଡକ୍ସନ ପରେ ଦରମା, ସୁଧ, ଭଡ଼ା ଇତ୍ୟାଦି',
    'I used the presumptive scheme in any of the last five years':
        'ଗତ ପାଞ୍ଚ ବର୍ଷର କୌଣସି ବର୍ଷରେ ମୁଁ ଅନୁମାନିତ ଟିକସ ଯୋଜନା ନେଇଥିଲି',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'ଏବେ କମ୍ ଘୋଷଣା କଲେ ହିସାବ ଖାତା ଓ ଅଡିଟ୍ ଦରକାର (ଧାରା 58(7) ଓ (8))',
    'Do you need a tax audit?':
        'ଆପଣଙ୍କୁ ଟିକସ ଅଡିଟ୍ (tax audit) ଦରକାର କି?',
    'Do you need books of account?':
        'ଆପଣଙ୍କୁ ହିସାବ ଖାତା ରଖିବାକୁ ପଡ଼ିବ କି?',
    'Do you need GST registration?':
        'ଆପଣଙ୍କୁ GST ପଞ୍ଜୀକରଣ ଦରକାର କି?',
    'Presumptive tax':
        'ଅନୁମାନିତ ଟିକସ',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'ଧରାଯାଇଛି ଯେ ଆପଣ ନିବାସୀ ବ୍ୟକ୍ତି ବା HUF, ଅଙ୍କଗୁଡ଼ିକ କେବଳ ବ୍ୟବସାୟ ବା ବୃତ୍ତିର, ଓ ମୂଳ ଛାଡ଼ ନୂଆ ବ୍ୟବସ୍ଥାର।',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'ଏ ବର୍ଷ ଏପର୍ଯ୍ୟନ୍ତ ପ୍ରାପ୍ତି ଓ ବର୍ଷର ବାକି ସମୟରେ ଆଶା କରୁଥିବା ପ୍ରାପ୍ତି ଲେଖନ୍ତୁ।',
    'Within':
        'ସୀମା ଭିତରେ',
    'Close: within 10%':
        'ପାଖାପାଖି: 10% ଭିତରେ',
    'Crossed already: out of the scheme':
        'ପାର ହୋଇସାରିଛି: ଯୋଜନା ବାହାରେ',
    'Expected to cross: out of the scheme':
        'ପାର ହେବାର ଆଶା: ଯୋଜନା ବାହାରେ',
    'Audit needed':
        'ଅଡିଟ୍ ଦରକାର',
    'Audit probably needed':
        'ଅଡିଟ୍ ବୋଧହୁଏ ଦରକାର',
    'Over, but excused while you declare the presumptive profit':
        'ପାର, କିନ୍ତୁ ଧରାଯାଇଥିବା ଲାଭ ଘୋଷଣା କରୁଥିବା ଯାଏଁ ଛାଡ଼',
    'Always needed for a profession on the section 62(4) list':
        'ଧାରା 62(4) ତାଲିକାର ବୃତ୍ତି ପାଇଁ ସବୁବେଳେ ଦରକାର',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'ବୋଧହୁଏ ଦରକାର: ଆଇନ ଅନୁମାନିତ ଟିକସ ଯୋଜନାକୁ ସ୍ପଷ୍ଟ ଛାଡ଼ ଦିଏ ନାହିଁ',
    'Crossed: books from 2027-28':
        'ପାର: 2027-28 ରୁ ହିସାବ ଖାତା',
    'Crossed: books probably needed from 2027-28':
        'ପାର: 2027-28 ରୁ ହିସାବ ଖାତା ବୋଧହୁଏ ଦରକାର',
    'Enter your profit to check':
        'ଯାଞ୍ଚ ପାଇଁ ଆପଣଙ୍କ ଲାଭ ଲେଖନ୍ତୁ',
    'Needed: you declare less than the presumptive profit':
        'ଦରକାର: ଆପଣ ଧରାଯାଇଥିବା ଲାଭଠାରୁ କମ୍ ଘୋଷଣା କରୁଛନ୍ତି',
    'Crossed already: register within 30 days':
        'ପାର ହୋଇସାରିଛି: 30 ଦିନ ଭିତରେ ପଞ୍ଜୀକରଣ କରନ୍ତୁ',
    'Expected to cross: register within 30 days of crossing':
        'ପାର ହେବାର ଆଶା: ପାର ହେବାର 30 ଦିନ ଭିତରେ ପଞ୍ଜୀକରଣ କରନ୍ତୁ',
    'Not open to this work':
        'ଏହି କାମ ପାଇଁ ଉପଲବ୍ଧ ନୁହେଁ',
    'Presumptive scheme (section 58)':
        'ଅନୁମାନିତ ଟିକସ ଯୋଜନା (ଧାରା 58)',
    'Tax audit (section 63)':
        'ଟିକସ ଅଡିଟ୍ (ଧାରା 63)',
    'Books of account (section 62)':
        'ହିସାବ ଖାତା (ଧାରା 62)',
    'Books: turnover (section 62)':
        'ହିସାବ ଖାତା: ଟର୍ନଓଭର (ଧାରା 62)',
    'Books: income (section 62)':
        'ହିସାବ ଖାତା: ଆୟ (ଧାରା 62)',
    'Books this year (section 62(2)(c))':
        'ଏ ବର୍ଷ ହିସାବ ଖାତା (ଧାରା 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST ପଞ୍ଜୀକରଣ (CGST ଅଧିନିୟମର ଧାରା 22)',
    '<em>No</em> limit crossed':
        '<em>କୌଣସି</em> ସୀମା ପାର ହୋଇନାହିଁ',
    'Receipts for the year':
        'ବର୍ଷର ପ୍ରାପ୍ତି',
    'Next limit':
        'ପରବର୍ତ୍ତୀ ସୀମା',
    'Room left before it':
        'ତା ଆଗରୁ ବାକି ସୁଯୋଗ',
    'Limit':
        'ସୀମା',
    'Limit amount':
        'ସୀମାର ରାଶି',
    'Room left':
        'ବାକି ସୁଯୋଗ',
    'Your figure':
        'ଆପଣଙ୍କ ଅଙ୍କ',
    'Status':
        'ସ୍ଥିତି',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>ଦୁଇ ପ୍ରକାରେ ପଢ଼ାଯାଏ।</b> ମୂଳ ଛାଡ଼ଠାରୁ ଅଧିକ ଆୟ ସହ ଧରାଯାଇଥିବା ଲାଭଠାରୁ କମ୍ ଘୋଷଣା କଲେ, ସିଧା ପଢ଼ିଲେ ଧାରା 58(3) ରେ ହିସାବ ଖାତା ଓ ଅଡିଟ୍ ଦରକାର; କିଛି ଲୋକ ଏହାକୁ କେବଳ ଗତ ପାଞ୍ଚ ବର୍ଷରେ ଯୋଜନା ନେଇଥିବା ଲୋକଙ୍କ ପାଇଁ ମାନନ୍ତି। ଜଣେ CA ଙ୍କୁ ପଚାରନ୍ତୁ।',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>ଆପଣଙ୍କ ରାଜ୍ୟରେ GST ସୀମା କମ୍।</b> ଏଠାରେ କମ୍ ରାଶି ନିଆଯାଇଛି; ଆପଣଙ୍କ ରାଜ୍ୟର GST କାର୍ଯ୍ୟାଳୟରୁ ନିଶ୍ଚିତ କରନ୍ତୁ।',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>ଆପଣଙ୍କ ରାଜ୍ୟ ବାଛନ୍ତୁ।</b> କିଛି ରାଜ୍ୟରେ GST ସୀମା କମ୍; ସେ ପର୍ଯ୍ୟନ୍ତ ସାଧାରଣ ସୀମା ନିଆଯାଇଛି।',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'ବାକି ସୁଯୋଗ = ସୀମା ବିୟୋଗ ଏ ବର୍ଷର ଅଙ୍କ (ଏପର୍ଯ୍ୟନ୍ତ ପ୍ରାପ୍ତି ଓ ଆଶା କରୁଥିବା ପ୍ରାପ୍ତି); ମାଇନସ ଅଙ୍କର ଅର୍ଥ ଆପଣ ସୀମା ପାର କରିସାରିଛନ୍ତି।',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'ଏ ବର୍ଷ ହିସାବ ଖାତାର କୌଣସି ସୀମା ପାର ହେଲେ ପରବର୍ତ୍ତୀ ତିନି ବର୍ଷ ଖାତା ରଖିବାକୁ ପଡ଼ିବ (ଧାରା 62(2)(a)); ଧରାଯାଇଥିବା ଲାଭଠାରୁ କମ୍ ଘୋଷଣା କଲେ ଏହି ବର୍ଷ ହିଁ (ଧାରା 62(2)(c))।',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST ଟର୍ନଓଭରରେ ଆପଣଙ୍କ PAN ଅଧୀନରେ ସାରା ଭାରତର ପ୍ରତ୍ୟେକ ଯୋଗାଣ ଗଣାଯାଏ, ଛାଡ଼ ଥିବା ଓ ରପ୍ତାନି ମଧ୍ୟ; କିଛି କ୍ଷେତ୍ରରେ ପ୍ରଥମ ଟଙ୍କାରୁ ପଞ୍ଜୀକରଣ ଦରକାର, ଯେପରି ଅନ୍ୟ ରାଜ୍ୟକୁ ସାମଗ୍ରୀ ବିକ୍ରି।',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'ଯେଉଁ ଚେକ୍ ବା ଡ୍ରାଫ୍ଟ ଆକାଉଣ୍ଟ-ପେୟୀ ନୁହେଁ, ତାହା ନଗଦ ଗଣାଯାଏ (ଧାରା 58(9) ଓ 63(5)(b))।',
    'So far plus expected':
        'ଏପର୍ଯ୍ୟନ୍ତ ଓ ଆଶା କରୁଥିବା',
    'Received in cash':
        'ନଗଦରେ ମିଳିଥିବା',
    'Presumptive profit':
        'ଧରାଯାଇଥିବା ଲାଭ',
    '6% of receipts by bank or UPI, 8% of cash':
        'ବ୍ୟାଙ୍କ ବା UPI ରେ ମିଳିଥିବା ପ୍ରାପ୍ତିର 6%, ନଗଦର 8%',
    'Profit for the year':
        'ବର୍ଷର ଲାଭ',
    'As you entered':
        'ଆପଣ ଯେପରି ଲେଖିଲେ',
    'Taken as the presumptive profit':
        'ଧରାଯାଇଥିବା ଲାଭ ନିଆଗଲା',
    'Total income':
        'ମୋଟ ଆୟ',
    'Profit plus other income':
        'ଲାଭ ଓ ଅନ୍ୟ ଆୟ',
    'Basic exemption':
        'ମୂଳ ଛାଡ଼',
    'New regime':
        'ନୂଆ ବ୍ୟବସ୍ଥା',
    'Result':
        'ଫଳାଫଳ',
    'No limit crossed':
        'କୌଣସି ସୀମା ପାର ହୋଇନାହିଁ',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 ଟି ମଧ୍ୟରୁ $1$2 ଟି$4 ସୀମା ପାର'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 ର ପ୍ରାପ୍ତି: $1 (ଏପର୍ଯ୍ୟନ୍ତ $2 ଓ ଆଶା $3), $4 ନଗଦରେ।'),
    (r"^" + RATE + r" of receipts$",
     'ପ୍ରାପ୍ତିର $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 ରେ ବ୍ୟବସାୟର ସୀମା: $2 ଟି ମଧ୍ୟରୁ $1 ଟି ପାର।'),
]
