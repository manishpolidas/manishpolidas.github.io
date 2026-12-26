"""or page or/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ସମ୍ପତ୍ତି କ୍ରେତାଙ୍କ ଟିକସ ଚେକଲିଷ୍ଟ',
    title='ଘର କିଣିବା ବେଳେ ଟିକସ ଚେକଲିଷ୍ଟ: TDS, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଓ ନଗଦ' + " | " + C.SITE_NAME,
    desc='ଘର, ଫ୍ଲାଟ କିମ୍ବା ପ୍ଲଟ କିଣୁଛନ୍ତି? କାଟିବାକୁ ଥିବା TDS ଓ ଜମା ତାରିଖ, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟର ଫରକ, ନଗଦର ସୀମା ଓ NRI ବିକ୍ରେତାଙ୍କ ନିୟମ ଦେଖନ୍ତୁ।',
    blurb='ଘର କିମ୍ବା ପ୍ଲଟ କିଣୁଛନ୍ତି: କାଟିବାକୁ ଥିବା TDS ଓ ଜମା ତାରିଖ, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟର ଫରକ, ନଗଦର ସୀମା ଓ NRI ବିକ୍ରେତାଙ୍କ ନିୟମ।',
    h1='ସମ୍ପତ୍ତି କ୍ରେତାଙ୍କ ଟିକସ ଚେକଲିଷ୍ଟ',
    lede='ଘର, ଫ୍ଲାଟ କିମ୍ବା ପ୍ଲଟ କିଣୁଛନ୍ତି? ଦାମ, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଓ ଦେୟ ତାରିଖ ଦିଅନ୍ତୁ। କେତେ TDS କାଟିବେ ଓ କେବେ ସୁଦ୍ଧା ଜମା କରିବେ, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟର ଫରକ ଆପଣଙ୍କ ଆୟ କି ନା, ନଗଦ ଚଳିବ କି ନା, ଓ ବିକ୍ରେତା ଅଣ-ବାସିନ୍ଦା ହେଲେ କ’ଣ ବଦଳେ, ଦେଖିବେ।',
    small='1 ଏପ୍ରିଲ 2026 ରୁ ଅନ୍ୟ ଜଣେ ବ୍ୟକ୍ତିଙ୍କଠାରୁ ଜମି ବା କୋଠା (କୃଷି ଜମି ନୁହେଁ) କିଣୁଥିବା ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ। TDS, ଫରକ ଓ ନଗଦ ନିୟମ ଏହି ସାଇଟର ସମ୍ପତ୍ତି TDS, NRI ସମ୍ପତ୍ତି TDS, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଫରକ ଓ ନଗଦ ନିୟମ କାଲକୁଲେଟରରୁ ହିସାବ ହୁଏ।' + ' ' + SHORT,
    secs=[
        ('ଚେକଲିଷ୍ଟ କିପରି ତିଆରି ହୁଏ', [
            'ପ୍ରଥମେ ବିକ୍ରେତାଙ୍କ PAN ନିଅନ୍ତୁ। PAN ନଥିଲେ TDS ଅତି କମରେ 20% (ଧାରା 397(2))। ବାସିନ୍ଦା ବିକ୍ରେତା: ଦାମ କିମ୍ବା ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ମଧ୍ୟରୁ ଯାହା ଅଧିକ ତାହାର 1%, ଯେତେବେଳେ ଏଥିରୁ କୌଣସି ଗୋଟିଏ ₹50 ଲକ୍ଷ ବା ଅଧିକ (ଧାରା 393(1), ସାରଣୀ କ୍ରମ 3(i), ପୁରୁଣା 194-IA; Note 3, ଅର୍ଥ ଅଧିନିୟମ, 2026 ଅନୁସାରେ ବଦଳିଥିବା)।',
            'କାଟିବା ମାସ ଶେଷ ହେବାର ତିରିଶ ଦିନ ଭିତରେ ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 ଦ୍ୱାରା TDS ଜମା କରନ୍ତୁ (ନିୟମ 218(3)), ଓ ତା’ପରେ ପନ୍ଦର ଦିନ ଭିତରେ ବିକ୍ରେତାଙ୍କୁ Form 132 ଦିଅନ୍ତୁ। TAN ଦରକାର ନାହିଁ। ଅଣ-ବାସିନ୍ଦା ବିକ୍ରେତା: ପୂରା ଦାମ ଉପରେ ପୁଞ୍ଜି ଲାଭ ହାର, ସରଚାର୍ଜ ଓ ସେସ ସହ, ₹50 ଲକ୍ଷର ସୀମା ନାହିଁ (ଧାରା 393(2), ପୁରୁଣା 195)।',
        ]),
        ('ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟର ଫରକ ଓ ନଗଦ', [
            'ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଦାମଠାରୁ, ₹50,000 ଓ ଦାମର 10% ମଧ୍ୟରୁ ଯାହା ଅଧିକ ତାଠାରୁ ବି ଅଧିକ ହେଲେ, ପୂରା ଫରକ ଆପଣଙ୍କ ଅନ୍ୟ ଉତ୍ସରୁ ଆୟ (ଧାରା 92(2)(m), ପୁରୁଣା 56(2)(x))। ସମ୍ପର୍କୀୟଙ୍କଠାରୁ କିଣିଲେ ଏହି ନିୟମ ଲାଗୁ ନୁହେଁ।',
            'ବିକ୍ରେତା ସମ୍ପତ୍ତି ପାଇଁ ₹20,000 ବା ଅଧିକ ନଗଦ ନେଇପାରିବେ ନାହିଁ, ଅଗ୍ରିମ ମଧ୍ୟ (ଧାରା 185; ଧାରା 189(c) ରେ “specified sum”), ନଚେତ୍ ତାଙ୍କ ଉପରେ ସେତିକି ଜରିମାନା ହୋଇପାରେ (ଧାରା 450)। ଆକାଉଣ୍ଟ ପେୟୀ ଚେକ, ଡ୍ରାଫ୍ଟ କିମ୍ବା ବ୍ୟାଙ୍କ ଟ୍ରାନ୍ସଫରରେ ଦିଅନ୍ତୁ।',
        ]),
        ('ଉଦାହରଣ', [
            'ଆଶା ଜଣେ ବାସିନ୍ଦାଙ୍କଠାରୁ ₹80,00,000 ରେ ଫ୍ଲାଟ କିଣନ୍ତି ଓ 20 ଅଗଷ୍ଟ 2026 ରେ ରେଜିଷ୍ଟ୍ରି କରନ୍ତି। ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ₹92,00,000। TDS ଅଧିକ ଅଙ୍କର 1%: ₹92,000; ବିକ୍ରେତା ପାଆନ୍ତି ₹79,08,000। Form 141 ରେ 30 ସେପ୍ଟେମ୍ବର 2026 ସୁଦ୍ଧା ଜମା, Form 132 15 ଅକ୍ଟୋବର 2026 ସୁଦ୍ଧା। ଫରକ ₹12,00,000, ₹8,00,000 ରୁ ଅଧିକ: ଏହା 2026-27 ରେ ତାଙ୍କ ଆୟ।',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'ଚୁକ୍ତି',
    'The seller is':
        'ବିକ୍ରେତା ହେଉଛନ୍ତି',
    'Resident in India':
        'ଭାରତର ବାସିନ୍ଦା',
    'Non-resident (NRI)':
        'ଅଣ-ବାସିନ୍ଦା (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ଟିକସ ଦୃଷ୍ଟିରୁ, ନାଗରିକତା ନୁହେଁ। ବିକ୍ରେତା ଅଣ-ବାସିନ୍ଦା ହେଲେ TDS ଅଲଗା',
    'Price you pay':
        'ଆପଣ ଦେଉଥିବା ଦାମ',
    'All of it: the token, the advances and the rest':
        'ପୂରା: ଟୋକେନ, ଅଗ୍ରିମ ଓ ବାକି',
    'Stamp duty value':
        'ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'ରେଜିଷ୍ଟ୍ରାର ଧରୁଥିବା ବେଞ୍ଚମାର୍କ ମୂଲ୍ୟ। ଦାମ ସହ ସମାନ ହେଲେ ଖାଲି ଛାଡନ୍ତୁ',
    'Date you pay':
        'ଦେୟ ତାରିଖ',
    'The registration date, or the day you pay most of the price':
        'ରେଜିଷ୍ଟ୍ରି ତାରିଖ, କିମ୍ବା ଯେଉଁ ଦିନ ଦାମର ଅଧିକାଂଶ ଦିଅନ୍ତି',
    'The seller has not given me a PAN':
        'ବିକ୍ରେତା ମୋତେ PAN ଦେଇନାହାନ୍ତି',
    'Paid in cash':
        'ନଗଦରେ ଦେଇଥିବା',
    'Any part of the price, the token or an advance, in cash':
        'ଦାମ, ଟୋକେନ କିମ୍ବା ଅଗ୍ରିମର ଯେକୌଣସି ଅଂଶ, ନଗଦରେ',
    'Agreement signed before registration':
        'ରେଜିଷ୍ଟ୍ରି ପୂର୍ବରୁ ହୋଇଥିବା ଚୁକ୍ତିନାମା',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'ଦାମ ସ୍ଥିର କରିଥିବା ଚୁକ୍ତିନାମା ରେଜିଷ୍ଟ୍ରିର ପୂର୍ବ ତାରିଖରେ ସ୍ୱାକ୍ଷର ହୋଇଥିଲା',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'ଦାମର କିଛି ଅଂଶ ଚୁକ୍ତି ତାରିଖରେ ବା ତା’ ପୂର୍ବରୁ ଆକାଉଣ୍ଟ ପେୟୀ ଚେକ, ଡ୍ରାଫ୍ଟ କିମ୍ବା ବ୍ୟାଙ୍କ ଟ୍ରାନ୍ସଫରରେ ଦିଆଯାଇଥିଲା',
    'Stamp duty value on the agreement date':
        'ଚୁକ୍ତି ତାରିଖରେ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ',
    'Used instead of the value above when both boxes are ticked':
        'ଦୁଇଟି ବାକ୍ସରେ ଟିକ ଥିଲେ ଉପର ମୂଲ୍ୟ ବଦଳରେ ଏହା ନିଆଯାଏ',
    'You and the seller':
        'ଆପଣ ଓ ବିକ୍ରେତା',
    'I am buying from a relative':
        'ମୁଁ ଜଣେ ସମ୍ପର୍କୀୟଙ୍କଠାରୁ କିଣୁଛି',
    'Your other taxable income this year':
        'ଏହି ବର୍ଷ ଆପଣଙ୍କ ଅନ୍ୟ କରଯୋଗ୍ୟ ଆୟ',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'ରିହାତି ପରେ। କେବଳ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଫରକ ଉପରେ ଟିକସର ଆକଳନ ପାଇଁ',
    'A non-resident seller has owned it':
        'ଅଣ-ବାସିନ୍ଦା ବିକ୍ରେତାଙ୍କ ପାଖରେ ଏହା କେତେ ଦିନରୁ ଅଛି',
    'More than 24 months':
        '24 ମାସରୁ ଅଧିକ',
    '24 months or less':
        '24 ମାସ ବା କମ',
    'Your purchase':
        'ଆପଣଙ୍କ କିଣା',
    'Enter the price you pay to see your checklist.':
        'ଆପଣଙ୍କ ଚେକଲିଷ୍ଟ ଦେଖିବାକୁ ଆପଣ ଦେଉଥିବା ଦାମ ଦିଅନ୍ତୁ।',
    'TDS on each payment, with joint buyers or sellers':
        'ପ୍ରତି ଦେୟ ଉପରେ TDS, ଯୁଗ୍ମ କ୍ରେତା ବା ବିକ୍ରେତାଙ୍କ ସହ',
    'Check the date you pay.':
        'ଦେୟ ତାରିଖ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Seller':
        'ବିକ୍ରେତା',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'ବିକ୍ରେତା PAN ଦେଇନାହାନ୍ତି: ନିୟମ 217 ର ବିବରଣୀ ନ ଦେଲେ ଅଧିକ ହାର ଲାଗିପାରେ। ଲିଖିତ ଭାବେ ମାଗନ୍ତୁ।',
    'Check the seller’s PAN before the first payment.':
        'ପ୍ରଥମ ଦେୟ ପୂର୍ବରୁ ବିକ୍ରେତାଙ୍କ PAN ଯାଞ୍ଚ କରନ୍ତୁ।',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଉପରେ, କାରଣ ତାହା ଦାମଠାରୁ ଅଧିକ।',
    'TDS rate':
        'TDS ହାର',
    'TDS to deduct':
        'କାଟିବାକୁ ଥିବା TDS',
    'You pay the seller':
        'ଆପଣ ବିକ୍ରେତାଙ୍କୁ ଦିଅନ୍ତି',
    'Deposit the TDS by':
        'TDS ଜମାର ଶେଷ ତାରିଖ',
    'Give the seller Form 132 by':
        'ବିକ୍ରେତାଙ୍କୁ Form 132 ଦେବାର ଶେଷ ତାରିଖ',
    'File Form 144 by':
        'Form 144 ଦାଖଲର ଶେଷ ତାରିଖ',
    'Give the seller Form 131 by':
        'ବିକ୍ରେତାଙ୍କୁ Form 131 ଦେବାର ଶେଷ ତାରିଖ',
    'Enter the date you pay to see the deposit dates.':
        'ଜମା ତାରିଖ ଦେଖିବାକୁ ଦେୟ ତାରିଖ ଦିଅନ୍ତୁ।',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'ସମ୍ପର୍କୀୟଙ୍କଠାରୁ କିଣା: ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟର ଫରକ ଆପଣଙ୍କ ଆୟ ନୁହେଁ (ଧାରା 92(3))।',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'ରେଜିଷ୍ଟ୍ରାରଙ୍କଠାରୁ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଜାଣନ୍ତୁ: ତାହା ଦାମଠାରୁ ସୀମାଠୁ ଅଧିକ ହେଲେ ଫରକଟି ଆପଣଙ୍କ ଆୟ।',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'ଚୁକ୍ତି ତାରିଖର ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ନିଆଯାଇଛି: ଚୁକ୍ତି ପୂର୍ବରୁ ହୋଇଥିଲା ଓ କିଛି ଅଂଶ ବ୍ୟାଙ୍କ ମାଧ୍ୟମରେ ଦିଆଯାଇଥିଲା।',
    'The stamp duty value is not above the price: no income to declare.':
        'ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଦାମଠାରୁ ଅଧିକ ନୁହେଁ: ଦେଖାଇବାକୁ କୌଣସି ଆୟ ନାହିଁ।',
    'Stamp duty value above the price':
        'ଦାମଠାରୁ ଅଧିକ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ',
    'Limit for the gap':
        'ଫରକର ସୀମା',
    'Income to declare':
        'ଦେଖାଇବାକୁ ଥିବା ଆୟ',
    'Estimated extra tax, with cess':
        'ଆନୁମାନିକ ଅତିରିକ୍ତ ଟିକସ, ସେସ ସହ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'ଅତିରିକ୍ତ ଟିକସ ଆପଣ ଦେଇଥିବା ଅନ୍ୟ ଆୟରୁ ସ୍ଲାବ ହାରରେ ଏକ ଆକଳନ।',
    'Cash limit (section 185)':
        'ନଗଦର ସୀମା (ଧାରା 185)',
    'The cash is more than the price: check the figures.':
        'ନଗଦ ଦାମଠାରୁ ଅଧିକ: ଅଙ୍କଗୁଡ଼ିକ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'ପ୍ରତି ଦେୟରୁ TDS କଟାଯାଏ। ଉପର ତାରିଖଗୁଡ଼ିକ ଆପଣ ଦେଇଥିବା ତାରିଖର ଦେୟ ପାଇଁ; ଅନ୍ୟ ମାସରେ ଦିଆଯାଇଥିବା ଟୋକେନ ବା କିସ୍ତିର ନିଜସ୍ୱ ତାରିଖ ଅଛି।',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'ବିକ୍ରେତା ବିକ୍ରି ପୂର୍ବରୁ କମ କଟାଣର ପ୍ରମାଣପତ୍ର (Form 128) ନେଲେ ଏହି TDS କମିପାରେ।',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'ଅଙ୍କଗୁଡ଼ିକ ଏହି ସାଇଟର TDS, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଓ ନଗଦ ନିୟମ କାଲକୁଲେଟରରୁ ହିସାବ ହୋଇଛି। ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ।',
    'Your checklist':
        'ଆପଣଙ୍କ ଚେକଲିଷ୍ଟ',
    'Download calendar file (.ics)':
        'କ୍ୟାଲେଣ୍ଡର ଫାଇଲ (.ics) ଡାଉନଲୋଡ କରନ୍ତୁ',
    'No TDS to deduct':
        'କୌଣସି TDS କାଟିବାକୁ ନାହିଁ',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'କାଟିବାକୁ ଥିବା TDS: $1$2$3, $4 ସୁଦ୍ଧା ଜମା କରନ୍ତୁ'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'କାଟିବାକୁ ଥିବା TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'ଆପଣ ବିକ୍ରେତାଙ୍କୁ $1 ଦିଅନ୍ତି।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'ଆପଣ ବିକ୍ରେତାଙ୍କୁ $1 ଦିଅନ୍ତି। ଆଉ ଗୋଟିଏ ବିଷୟରେ ପଦକ୍ଷେପ ଦରକାର: ଚେକଲିଷ୍ଟ ଦେଖନ୍ତୁ।'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'ଆପଣ ବିକ୍ରେତାଙ୍କୁ $1 ଦିଅନ୍ତି। ଆଉ ଦୁଇଟି ବିଷୟରେ ପଦକ୍ଷେପ ଦରକାର: ଚେକଲିଷ୍ଟ ଦେଖନ୍ତୁ।'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ଏହି ଚେକଲିଷ୍ଟ ଆୟକର ଅଧିନିୟମ, 2025 ଅନୁସାରେ $1 ରୁ ହେଉଥିବା ଦେୟ ପାଇଁ।'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'ବିକ୍ରେତା PAN ଦେଇନାହାନ୍ତି, ତେଣୁ TDS $1 (ଧାରା 397(2))। ଦେବା ପୂର୍ବରୁ PAN ମାଗନ୍ତୁ।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'ଆପଣ ଦେଉଥିବା ଅର୍ଥରୁ $1 TDS କାଟନ୍ତୁ, ଟୋକେନ ଓ ଅଗ୍ରିମ ସହିତ।'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS ନାହିଁ: ଦାମ ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଦୁଇଟି $1 ରୁ କମ।'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS କାଟନ୍ତୁ (ପୂରା ଦାମର $2): ବିକ୍ରେତା ଅଣ-ବାସିନ୍ଦା, ତେଣୁ $3 ନୁହେଁ, ପୁଞ୍ଜି ଲାଭ ହାର ଲାଗେ।'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 (Schedule E) ଦ୍ୱାରା $1 ସୁଦ୍ଧା TDS ଜମା କରନ୍ତୁ।'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 141 ଦ୍ୱାରା $1 ସୁଦ୍ଧା TDS ଜମା କରନ୍ତୁ। TAN ଦରକାର ନାହିଁ।'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ସୁଦ୍ଧା ବିକ୍ରେତାଙ୍କୁ Form 132 ଦିଅନ୍ତୁ।'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN ନିଅନ୍ତୁ, $1 ସୁଦ୍ଧା TDS ଜମା କରନ୍ତୁ ଓ $2 ସୁଦ୍ଧା Form 144 ଦାଖଲ କରନ୍ତୁ।'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 ସୁଦ୍ଧା ବିକ୍ରେତାଙ୍କୁ Form 131 ଦିଅନ୍ତୁ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଦାମଠାରୁ $1 ଅଧିକ, $2 ସୀମାଠାରୁ ଅଧିକ: $4 ରିଟର୍ନରେ $3 ଅନ୍ୟ ଉତ୍ସରୁ ଆୟ ଭାବେ ଦେଖାନ୍ତୁ (ଧାରା 92(2)(m))।'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'ବିକିଲା ବେଳେ ଆପଣଙ୍କ ଖର୍ଚ୍ଚ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ହେବ, $1।'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ରିଟର୍ନର ଶେଷ ତାରିଖ $1: ଫରକକୁ ଅନ୍ୟ ଉତ୍ସରୁ ଆୟ ଭାବେ ଦେଖାନ୍ତୁ।'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟ ଦାମଠାରୁ $1 ଅଧିକ, $2 ସୀମା ଭିତରେ: ଦେଖାଇବାକୁ କୌଣସି ଆୟ ନାହିଁ।'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 ନଗଦ, $2 ରୁ କମ (ଧାରା 185)। ବାକି ଆକାଉଣ୍ଟ ପେୟୀ ଚେକ, ଡ୍ରାଫ୍ଟ କିମ୍ବା ବ୍ୟାଙ୍କ ଟ୍ରାନ୍ସଫରରେ ଦିଅନ୍ତୁ।'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 ନଗଦ ଚଳିବ ନାହିଁ: ବିକ୍ରେତା ସମ୍ପତ୍ତି ପାଇଁ $2 ବା ଅଧିକ ନଗଦ ନେଇପାରିବେ ନାହିଁ, ଅଗ୍ରିମ ମଧ୍ୟ (ଧାରା 185)। ଆକାଉଣ୍ଟ ପେୟୀ ଚେକ, ଡ୍ରାଫ୍ଟ କିମ୍ବା ବ୍ୟାଙ୍କ ଟ୍ରାନ୍ସଫରରେ ଦିଅନ୍ତୁ।'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'ଆକାଉଣ୍ଟ ପେୟୀ ଚେକ, ଡ୍ରାଫ୍ଟ କିମ୍ବା ବ୍ୟାଙ୍କ ଟ୍ରାନ୍ସଫରରେ ଦିଅନ୍ତୁ: ବିକ୍ରେତା ସମ୍ପତ୍ତି ପାଇଁ $1 ବା ଅଧିକ ନଗଦ ନେଇପାରିବେ ନାହିଁ (ଧାରା 185)।'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
