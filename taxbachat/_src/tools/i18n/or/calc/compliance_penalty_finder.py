"""or page or/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ଅନୁପାଳନ ଜରିମାନା ସନ୍ଧାନୀ',
    title='ଛାଡ଼ିଯାଇଥିବା ଫାଇଲିଂ ପାଇଁ ଆୟକର ଫି ଓ ଜରିମାନା: ରାଶି ଓ ସର୍ବାଧିକ ସୀମା' + " | " + C.SITE_NAME,
    desc='ରିଟର୍ଣ୍ଣ, TDS ଷ୍ଟେଟମେଣ୍ଟ, ଟ୍ୟାକ୍ସ ଅଡିଟ, SFT ବା ନୋଟିସ ଛାଡ଼ିଗଲା? ଆୟକର ଅଧିନିୟମ, 2025 ଅନୁସାରେ ଫି ବା ଜରିମାନା, ତାହାର ସର୍ବାଧିକ ସୀମା ଓ ଧାରା।',
    blurb='ରିଟର୍ଣ୍ଣ, TDS ଷ୍ଟେଟମେଣ୍ଟ, ଟ୍ୟାକ୍ସ ଅଡିଟ ବା ନୋଟିସ ଛାଡ଼ିଗଲା? ଫି ବା ଜରିମାନା, ଏବଂ ତାହା ସର୍ବାଧିକ କେତେ ହୋଇପାରେ।',
    h1='ଅନୁପାଳନ ଜରିମାନା ସନ୍ଧାନୀ',
    lede='କ’ଣ ଛାଡ଼ିଗଲା ଓ କେତେ ବିଳମ୍ବ ହେଲା ବାଛନ୍ତୁ। ଏହା ଫି ନା ଜରିମାନା, ରାଶି, ସର୍ବାଧିକ ସୀମା ଓ ଧାରା ଦେଖିବେ। ଯେଉଁଠି ଅନ୍ୟ କାଲକୁଲେଟର ପୂରା ହିସାବ କରେ, ସେଠି ତାହାର ଲିଙ୍କ ମିଳିବ।',
    small='ଟ୍ୟାକ୍ସ ଅଡିଟ ଓ ଧାରା 172 ରିପୋର୍ଟ ଫିରେ 30 ଦିନ ପର୍ଯ୍ୟନ୍ତ ବିଳମ୍ବକୁ “ଏକ ମାସ ପର୍ଯ୍ୟନ୍ତ” ଧରାଯାଇଛି। ଏହା ଆଇନର ରାଶି ଦେଖାଏ; କିଛି ଜରିମାନାରେ ଅଧିକାରୀ କମ୍ ଲଗାଇପାରନ୍ତି, ବା ଯୁକ୍ତିସଙ୍ଗତ କାରଣ ଥିଲେ କିଛି ନୁହେଁ। ' + SHORT,
    secs=[
        ('ଏକ ନଜରରେ ଫି ଓ ଜରିମାନା', [
            'ବିଳମ୍ବିତ ରିଟର୍ଣ୍ଣ: ମୋଟ ଆୟ ₹5,00,000 ପର୍ଯ୍ୟନ୍ତ ହେଲେ ଫି ₹1,000, ନଚେତ୍ ₹5,000 (ଧାରା 428(a), ପୁରୁଣା 234F); ନଅ ମାସ ପରେ ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣରେ ମଧ୍ୟ ସେହି ଫି (ଧାରା 428(b))। ବିଳମ୍ବିତ TDS ବା TCS ଷ୍ଟେଟମେଣ୍ଟ: ଦିନକୁ ₹200, ଷ୍ଟେଟମେଣ୍ଟର TDS ପର୍ଯ୍ୟନ୍ତ (ଧାରା 427(1), ପୁରୁଣା 234E); ଏକ ମାସରୁ ଅଧିକ ବିଳମ୍ବରେ ₹10,000 ରୁ ₹1,00,000 ଜରିମାନା ମଧ୍ୟ (ଧାରା 461)।',
            'ଟ୍ୟାକ୍ସ ଅଡିଟ ରିପୋର୍ଟ: ଏକ ମାସ ପର୍ଯ୍ୟନ୍ତ ବିଳମ୍ବରେ ₹75,000, ତା’ପରେ ₹1,50,000 (ଧାରା 428(c), ପୁରୁଣା 271B)। ଧାରା 172 ରିପୋର୍ଟ: ₹50,000 ଓ ₹1,00,000 (ଧାରା 428(d))। SFT: ଦିନକୁ ₹200, ସର୍ବାଧିକ ₹1,00,000 (ଧାରା 427(3)); ନୋଟିସ ପରେ ମଧ୍ୟ ଦାଖଲ ନ କଲେ ଦିନକୁ ₹1,000, ସର୍ବାଧିକ ₹1,00,000 (ଧାରା 454)।',
            'ଆଧାର-PAN ବିଳମ୍ବରେ ଯୋଡ଼ିବା: ₹1,000 (ଧାରା 430, ନିୟମ 158(10))। ହିସାବ ଖାତା ନ ରଖିବା: ₹25,000 (ଧାରା 441)। ଧାରା 268(1) ନୋଟିସର ଉତ୍ତର ନ ଦେବା: ପ୍ରତି ତ୍ରୁଟିରେ ₹10,000 (ଧାରା 465(1)(d))। TDS ନ କାଟିବା: ସେହି କର ସହ ସମାନ (ଧାରା 448)। ସୀମାଠାରୁ ଅଧିକ ନଗଦ କାରବାର: ସେହି ରାଶି ସହ ସମାନ (ଧାରା 450, 451, 453)। କମ୍ ଆୟ ଦେଖାଇବା: ତାହା ଉପରେ କରର 50%, ଭୁଲ ତଥ୍ୟରେ 200% (ଧାରା 439)।',
        ]),
        ('ଫି ନା ଜରିମାନା?', [
            'ଫି (ଧାରା 427 ରୁ 430) ବିଳମ୍ବ ହେବା ମାତ୍ରେ ଆଇନରୁ ଲାଗେ, ଏବଂ ଦାଖଲ ପୂର୍ବରୁ ଦେବାକୁ ପଡ଼େ। ଧାରା 470 ର ଯୁକ୍ତିସଙ୍ଗତ କାରଣ ଛାଡ଼ ଜରିମାନା ପାଇଁ, ଫି ପାଇଁ ନୁହେଁ, ଏହା ଆମେ ଅଧିନିୟମ ପଢ଼ି ବୁଝୁଛୁ। ଜରିମାନା ଶୁଣାଣି ପରେ ଆଦେଶରେ ଲାଗେ (ଧାରା 471)। ଅର୍ଥ ଅଧିନିୟମ, 2026 ଟ୍ୟାକ୍ସ ଅଡିଟ, ଧାରା 172 ରିପୋର୍ଟ ଓ ବିଳମ୍ବିତ SFT ର ପୁରୁଣା ଜରିମାନାକୁ କର ବର୍ଷ 2026-27 ରୁ ସ୍ଥିର ଫି କରିଛି।',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'କ’ଣ ହେଲା',
    'What did you miss?':
        'କ’ଣ ଛାଡ଼ିଗଲା?',
    'Income tax return filed after the due date':
        'ଶେଷ ତାରିଖ ପରେ ଆୟକର ରିଟର୍ଣ୍ଣ ଦାଖଲ',
    'Revised return filed more than nine months after the tax year':
        'କର ବର୍ଷ ପରେ ନଅ ମାସରୁ ଅଧିକ ସମୟରେ ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣ',
    'TDS or TCS statement filed late':
        'TDS ବା TCS ଷ୍ଟେଟମେଣ୍ଟ ବିଳମ୍ବରେ ଦାଖଲ',
    'TDS not deducted or not paid':
        'TDS କଟାଯାଇନି ବା ଜମା ହୋଇନି',
    'Tax audit report late or not filed':
        'ଟ୍ୟାକ୍ସ ଅଡିଟ ରିପୋର୍ଟ ବିଳମ୍ବ ବା ଦାଖଲ ହୋଇନି',
    'Section 172 accountant’s report late (transfer pricing)':
        'ଧାରା 172 ର ଆକାଉଣ୍ଟାଣ୍ଟ ରିପୋର୍ଟ ବିଳମ୍ବ (ଟ୍ରାନ୍ସଫର ପ୍ରାଇସିଂ)',
    'Statement of financial transactions (SFT) filed late':
        'ଆର୍ଥିକ କାରବାର ଷ୍ଟେଟମେଣ୍ଟ (SFT) ବିଳମ୍ବରେ ଦାଖଲ',
    'SFT still not filed after a notice':
        'ନୋଟିସ ପରେ ମଧ୍ୟ SFT ଦାଖଲ ହୋଇନି',
    'Aadhaar not linked to PAN in time':
        'ଆଧାର ସମୟରେ PAN ସହ ଯୋଡ଼ା ହୋଇନି',
    'Books of account not kept':
        'ହିସାବ ଖାତା ରଖାଯାଇନି',
    'Notice under section 268(1) not answered':
        'ଧାରା 268(1) ନୋଟିସର ଉତ୍ତର ଦିଆଯାଇନି',
    'Cash loan, receipt or repayment over the limit':
        'ସୀମାଠାରୁ ଅଧିକ ନଗଦ ଋଣ, ପ୍ରାପ୍ତି ବା ପରିଶୋଧ',
    'Income under-reported in the return':
        'ରିଟର୍ଣ୍ଣରେ କମ୍ ଆୟ ଦେଖାଯାଇଛି',
    'Days late':
        'ବିଳମ୍ବର ଦିନ',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ଟ୍ୟାକ୍ସ ଅଡିଟ ରିପୋର୍ଟ, ଧାରା 172 ରିପୋର୍ଟ ଓ SFT ପାଇଁ: ଶେଷ ତାରିଖଠାରୁ (ବା ନୋଟିସର ସମୟ ଶେଷ ହେବାଠାରୁ) ଦାଖଲ ଦିନ ପର୍ଯ୍ୟନ୍ତ ଦିନ',
    'Amount involved':
        'ସମ୍ପୃକ୍ତ ରାଶି',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'ବିଳମ୍ବିତ ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣ ପାଇଁ ମୋଟ ଆୟ; TDS ପାଇଁ ନ କଟା ବା ଜମା ନ ହୋଇଥିବା କର; ନଗଦ ଋଣ, ପ୍ରାପ୍ତି ବା ପରିଶୋଧ ପାଇଁ ନଗଦ ରାଶି',
    'Fee or penalty':
        'ଫି ବା ଜରିମାନା',
    'Pick what you missed.':
        'କ’ଣ ଛାଡ଼ିଗଲା ବାଛନ୍ତୁ।',
    'Days and amounts can’t be below zero.':
        'ଦିନ ଓ ରାଶି ଶୂନ୍ୟରୁ କମ୍ ହୋଇପାରିବ ନାହିଁ।',
    'Enter the number of days late.':
        'ବିଳମ୍ବର ଦିନ ସଂଖ୍ୟା ଦିଅନ୍ତୁ।',
    'Enter your total income for the year.':
        'ବର୍ଷର ମୋଟ ଆୟ ଦିଅନ୍ତୁ।',
    'Enter the tax not deducted or not paid.':
        'ନ କଟା ବା ଜମା ନ ହୋଇଥିବା କର ଦିଅନ୍ତୁ।',
    'Enter the cash amount.':
        'ନଗଦ ରାଶି ଦିଅନ୍ତୁ।',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ପ୍ରାୟ ଏକ ମାସ: ଏହି ପୃଷ୍ଠା 30 ଦିନ ପର୍ଯ୍ୟନ୍ତ ଏକ ମାସ ଧରେ। 28 ରୁ 31 ଦିନର ବିଳମ୍ବ ମାସ ଅନୁସାରେ ଯେକୌଣସି ପଟେ ପଡ଼ିପାରେ।',
    'Fixed amount':
        'ସ୍ଥିର ରାଶି',
    'The TDS or TCS in the statement':
        'ଷ୍ଟେଟମେଣ୍ଟର TDS ବା TCS',
    'The tax not deducted or not paid':
        'ନ କଟା ବା ଜମା ନ ହୋଇଥିବା କର',
    'Fixed amount for each default':
        'ପ୍ରତି ତ୍ରୁଟିରେ ସ୍ଥିର ରାଶି',
    'The amount in cash':
        'ନଗଦ ରାଶି',
    'Set by the tax on the under-reported income':
        'କମ୍ ଦେଖାଯାଇଥିବା ଆୟ ଉପରେ କର ଅନୁସାରେ',
    'Equal to the tax not deducted or not paid':
        'ନ କଟା ବା ଜମା ନ ହୋଇଥିବା କର ସହ ସମାନ',
    'Equal to the amount taken, received or repaid in cash':
        'ନଗଦରେ ନିଆଯାଇଥିବା, ପାଇଥିବା ବା ଫେରାଇଥିବା ରାଶି ସହ ସମାନ',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'ଆପଣଙ୍କୁ ରିଟର୍ଣ୍ଣ ଦାଖଲ କରିବା ବାଧ୍ୟତାମୂଳକ ନ ଥିଲେ କୌଣସି ଫି ନାହିଁ। ବକେୟା କର ଉପରେ ମାସିକ 1% ସୁଧ ଅଲଗା (ଧାରା 423)।',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'କର ବର୍ଷ ଶେଷ ହେବାର ନଅ ମାସରୁ ଅଧିକ ପରେ ଦାଖଲ ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣରେ ଲାଗେ। ଧାରା 263(5) ବାର ମାସ ପର୍ଯ୍ୟନ୍ତ ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣ ଅନୁମତି ଦିଏ।',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'ନ କଟା ବା ବିଳମ୍ବରେ ଜମା TDS ଉପରେ ସୁଧ ମଧ୍ୟ ଲାଗେ (ଧାରା 398(3))।',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'ଅର୍ଥ ଅଧିନିୟମ, 2026 ଏହି ଜରିମାନାକୁ କର ବର୍ଷ 2026-27 ରୁ ସ୍ଥିର ଫି କରିଛି।',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'ଧାରା 508(7) ନୋଟିସ ପରେ ମଧ୍ୟ ଦାଖଲ ନ ହେଲେ ଧାରା 454 ଜରିମାନା ମଧ୍ୟ ଲାଗିପାରେ: ତାହା ଦେଖିବାକୁ ସେହି ବିକଳ୍ପ ବାଛନ୍ତୁ।',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'ଆୟକର ନିୟମାବଳୀ, 2026 ର ନିୟମ 158(10) ଏହି ଫି ସ୍ଥିର କରେ। ଫି ଦେଇ ଆଧାର ଯୋଡ଼ିବା ପର୍ଯ୍ୟନ୍ତ ଆପଣଙ୍କ PAN ନିଷ୍କ୍ରିୟ ରହେ (ନିୟମ 162)।',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'ବିଳମ୍ବ ହେଲେ ମଧ୍ୟ ନୋଟିସର ଉତ୍ତର ଦିଅନ୍ତୁ, ଏବଂ ଉତ୍ତରର ପ୍ରମାଣ ରଖନ୍ତୁ।',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'ନଗଦ ସୀମା ଲାଗୁ ହୁଏ କି ନାହିଁ ତାହା ରାଶି, ବ୍ୟକ୍ତି ଓ ଟଙ୍କାର ପ୍ରକାର ଉପରେ ନିର୍ଭର କରେ: ଆଗକୁ ଯିବା ପୂର୍ବରୁ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'କର, ସୁଧ ଓ ଅତିରିକ୍ତ ଆୟକର ଦେଇ ଅପିଲ ନ କଲେ ଛାଡ଼ର ରାସ୍ତା ଖୋଲା (ଧାରା 440)।',
    'Fee':
        'ଫି',
    'Penalty':
        'ଜରିମାନା',
    'Penalty that can be imposed':
        'ଲାଗିପାରୁଥିବା ଜରିମାନା',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'ତଳେ ଲିଙ୍କ କରାଯାଇଥିବା କାଲକୁଲେଟର ପୂରା ହିସାବ କରେ, ଯେଉଁଠି ଲାଗୁ ସେଠି ସୁଧ ସହ।',
    'A fee is due by law once you are late, and is paid before you file.':
        'ବିଳମ୍ବ ହେବା ମାତ୍ରେ ଫି ଆଇନରୁ ଲାଗେ, ଏବଂ ଦାଖଲ ପୂର୍ବରୁ ଦେବାକୁ ପଡ଼େ।',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'ଜରିମାନା ଶୁଣାଣି ପରେ ଆଦେଶରେ ଲାଗେ (ଧାରା 471)। ଯୁକ୍ତିସଙ୍ଗତ କାରଣ ଦେଖାଇଲେ ଲାଗେ ନାହିଁ (ଧାରା 470)।',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'ଜରିମାନା ଶୁଣାଣି ପରେ ଆଦେଶରେ ଲାଗେ (ଧାରା 471)। ଧାରା 470 ର ଯୁକ୍ତିସଙ୍ଗତ କାରଣ ଛାଡ଼ ଏଥିରେ ଲାଗୁ ନୁହେଁ।',
    'Section (Income-tax Act, 2025)':
        'ଧାରା (ଆୟକର ଅଧିନିୟମ, 2025)',
    'Old section (1961 Act)':
        'ପୁରୁଣା ଧାରା (1961 ଅଧିନିୟମ)',
    'Rule':
        'ନିୟମ',
    'Most it can be':
        'ସର୍ବାଧିକ',
    'Total income':
        'ମୋଟ ଆୟ',
    'Amount':
        'ରାଶି',
    'Worked out on another calculator':
        'ହିସାବ ଅନ୍ୟ କାଲକୁଲେଟରରେ',
    'Work out the full sum:':
        'ପୂରା ହିସାବ କରନ୍ତୁ:',
    'Late filing fee and interest calculator':
        'ବିଳମ୍ବିତ ରିଟର୍ଣ୍ଣ ଫି ଓ ସୁଧ କାଲକୁଲେଟର',
    'Revised return checker':
        'ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣ ଯାଞ୍ଚ',
    'TDS late interest and fee calculator':
        'TDS ବିଳମ୍ବ ସୁଧ ଓ ଫି କାଲକୁଲେଟର',
    'Tax audit checker':
        'ଟ୍ୟାକ୍ସ ଅଡିଟ ଯାଞ୍ଚ',
    'Books of account checker':
        'ହିସାବ ଖାତା ଯାଞ୍ଚ',
    'Cash rules checker':
        'ନଗଦ ନିୟମ ଯାଞ୍ଚ',
    'Penalty and waiver calculator':
        'ଜରିମାନା ଓ ଛାଡ଼ କାଲକୁଲେଟର',
    'Item':
        'ବିବରଣୀ',
    'Value':
        'ମୂଲ୍ୟ',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'ମୋଟ ଆୟ $2 ପର୍ଯ୍ୟନ୍ତ ହେଲେ $1, ନଚେତ୍ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ଷ୍ଟେଟମେଣ୍ଟ ବିଳମ୍ବର ପ୍ରତି ଦିନ $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ଏକ ମାସରୁ ଅଧିକ ବିଳମ୍ବ ହେଲେ ବା ଦାଖଲ ହିଁ ନ ହେଲେ $1 ରୁ $2 ପର୍ଯ୍ୟନ୍ତ ଜରିମାନା ମଧ୍ୟ ଲାଗିପାରେ (ଧାରା 461)।'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ଏକ ମାସ ପର୍ଯ୍ୟନ୍ତ ବିଳମ୍ବରେ $1, ତା’ପରେ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'ନୋଟିସର ସମୟ ଶେଷ ହେବା ପରେ ଦିନକୁ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'ସ୍ଥିର $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ପ୍ରତି ତ୍ରୁଟିରେ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'କମ୍ ଦେଖାଯାଇଥିବା ଆୟ ଉପରେ କରର $1, ଭୁଲ ତଥ୍ୟ ହେଲେ $2'),
    ('^(\\d+) days?$',
     '$1 ଦିନ'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
