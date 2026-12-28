"""or page or/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='ଅପିଲର ଶେଷ ତାରିଖ ଓ ଫି',
    title='ଆୟକର ଅପିଲର ଶେଷ ତାରିଖ ଓ ଫି: କମିଶନର (ଅପିଲ) ଓ ଟ୍ରିବ୍ୟୁନାଲ' + " | " + C.SITE_NAME,
    desc='ଆୟକର ଆଦେଶ ବିରୋଧରେ ଅପିଲର ଶେଷ ତାରିଖ, ଫି, ଫର୍ମ (Form 35 / 99 ବା Form 36 / 115) ଓ ପୂର୍ବରୁ ଦେବାକୁ ଥିବା କର, ଧାରା 358 ଓ 362 ଅନୁସାରେ।',
    blurb='ଆୟକର ଆଦେଶ ବିରୋଧରେ ଅପିଲର ଶେଷ ତାରିଖ, ଫି, ଫର୍ମ, ଓ ଅପିଲ ପୂର୍ବରୁ ଦେବାକୁ ଥିବା କର।',
    h1='ଅପିଲର ଶେଷ ତାରିଖ ଓ ଫି',
    lede='କର ନିର୍ଦ୍ଧାରଣ, ଜରିମାନା ବା ଅନ୍ୟ ଆଦେଶ ଭୁଲ ଲାଗୁଛି? ତାହା ପାଇଥିବା ତାରିଖ ଦିଅନ୍ତୁ। ଅପିଲର ଶେଷ ତାରିଖ, ଫି, ଫର୍ମ, ପ୍ରଥମ ଅପିଲ ପୂର୍ବରୁ ଦେବାକୁ ଥିବା କର, ଓ ସଂଶୋଧନ (rectification) ସହଜ ହେବ କି ନାହିଁ ଦେଖିବେ।',
    small='ତିରିଶ ଦିନ ଆଦେଶ ପାଇବାର ପରଦିନଠାରୁ ଗଣାଯାଏ, ସାଧାରଣତଃ ଯେପରି ହୁଏ; ଛୁଟି ଦିନରେ ପଡ଼ୁଥିବା ଶେଷ ଦିନ ଘୁଞ୍ଚାଯାଏ ନାହିଁ। ଏହା ସମୟସୀମାର ଗାଇଡ, ଆପଣଙ୍କ ମାମଲାର ରାୟ ନୁହେଁ। ' + SHORT,
    secs=[
        ('ସମୟସୀମା, ଫି ଓ ଫର୍ମ', [
            'ପ୍ରଥମ ଅପିଲ: କମିଶନର (ଅପିଲ) ବା ଯୁଗ୍ମ କମିଶନର (ଅପିଲ)ଙ୍କ ପାଖରେ Form 35 / 99 (ନିୟମ 167), ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ, ଦାବି ନୋଟିସ ବା ଆଦେଶ ପାଇବାର 30 ଦିନ ଭିତରେ (ଆୟକର ଆଇନ, 2025ର ଧାରା 358(3); ପୁରୁଣା 249)। ଫି (ଧାରା 358(2)): ମୋଟ ଆୟ ₹1,00,000 ପର୍ଯ୍ୟନ୍ତ ₹250, ₹2,00,000 ପର୍ଯ୍ୟନ୍ତ ₹500, ତା’ଠାରୁ ଅଧିକ ₹1,000; ମୋଟ ଆୟ ବିଷୟରେ ନ ହେଲେ ₹250।',
            'ଅପିଲେଟ ଟ୍ରିବ୍ୟୁନାଲ: Form 36 / 115 (ନିୟମ 193), ଆଦେଶ ପାଇଥିବା ମାସର ଶେଷରୁ ଦୁଇ ମାସ ଭିତରେ (ଧାରା 362(3); ପୁରୁଣା 253)। ଫି (ଧାରା 362(6)): ₹500, ₹1,500, ବା ନିର୍ଦ୍ଧାରିତ ଆୟର 1%, ସର୍ବାଧିକ ₹10,000; ଅନ୍ୟ କ୍ଷେତ୍ରରେ ₹500। ବିଳମ୍ବିତ ଅପିଲ ଯଥେଷ୍ଟ କାରଣ ଥିଲେ ହିଁ ଗ୍ରହଣ ହୁଏ (ଧାରା 358(5), 362(5))।',
        ]),
        ('ପ୍ରଥମେ କର ଦିଅନ୍ତୁ, ଓ ଛାଡ଼ ଆବେଦନ', [
            'ନିଜ ରିଟର୍ଣ୍ଣର ଆୟ ଉପରେ କର ଦେଇଥିଲେ ହିଁ ପ୍ରଥମ ଅପିଲ ଗ୍ରହଣ ହୁଏ (ଧାରା 358(6)(a)); ରିଟର୍ଣ୍ଣ ନ ଥିଲେ ବକେୟା ଅଗ୍ରିମ କର ସମାନ ରାଶି, ଯେଉଁଥିରୁ କମିଶନର (ଅପିଲ) ଛାଡ଼ ଦେଇପାରନ୍ତି (ଧାରା 358(7))।',
            'ଧାରା 440 ଅଧୀନରେ ଅପିଲ ବଦଳରେ ଜରିମାନା ଛାଡ଼ ମାଗିହେବ (ଅର୍ଥ ଆଇନ, 2026 ଧାରା 440 ବଦଳାଇଛି)। ପ୍ରତ୍ୟାଖ୍ୟାତ ହେଲେ ଆବେଦନରୁ ପ୍ରତ୍ୟାଖ୍ୟାନ ପର୍ଯ୍ୟନ୍ତ ଦିନ ତିରିଶ ଦିନରେ ଗଣାଯାଏ ନାହିଁ (ଧାରା 358(4)); ମଞ୍ଜୁର ହେଲେ ଅପିଲ ହୋଇପାରିବ ନାହିଁ। ଏହି ନିଷ୍ପତ୍ତି ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ସହ ନିଅନ୍ତୁ।',
        ]),
        ('ସଂଶୋଧନ ନା ଅପିଲ?', [
            'ସଂଶୋଧନ (rectification) (ଧାରା 287, ପୁରୁଣା 154) ରେକର୍ଡର ସ୍ପଷ୍ଟ ଭୁଲ ଠିକ କରେ, ଯେପରି ବାଦ ପଡ଼ିଥିବା TDS କ୍ରେଡିଟ। ଫି ନାହିଁ; ଆଦେଶର ଆର୍ଥିକ ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ମାଗିହେବ (ଧାରା 287(8))।',
            'ଅପିଲ ମତଭେଦ ପାଇଁ। ଆମ ବୁଝାମଣାରେ ସଂଶୋଧନ ମାଗିଲେ ଅପିଲର ସମୟ ଅଟକେ ନାହିଁ, ତେଣୁ ଦରକାର ହେଲେ ସମୟରେ ଅପିଲ ମଧ୍ୟ କରନ୍ତୁ।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ଆଦେଶ',
    'Where does the appeal go?':
        'ଅପିଲ କେଉଁଠି ଯିବ?',
    'Commissioner (Appeals)':
        'କମିଶନର (ଅପିଲ)',
    'Appellate Tribunal':
        'ଅପିଲେଟ ଟ୍ରିବ୍ୟୁନାଲ',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'ଆସେସିଂ ଅଫିସରଙ୍କ ଆଦେଶ ବିରୋଧରେ ପ୍ରଥମ ଅପିଲ କମିଶନର (ଅପିଲ) ବା ଯୁଗ୍ମ କମିଶନର (ଅପିଲ)ଙ୍କ ପାଖକୁ ଯାଏ। ସେମାନଙ୍କ ଆଦେଶ ବିରୋଧରେ ଅପିଲ ଅପିଲେଟ ଟ୍ରିବ୍ୟୁନାଲକୁ ଯାଏ।',
    'What is the order?':
        'ଆଦେଶଟି କେଉଁ ପ୍ରକାରର?',
    'Assessment or reassessment':
        'କର ନିର୍ଦ୍ଧାରଣ ବା ପୁନଃନିର୍ଦ୍ଧାରଣ',
    'Penalty order':
        'ଜରିମାନା ଆଦେଶ',
    'Intimation that changed your return':
        'ଆପଣଙ୍କ ରିଟର୍ଣ୍ଣ ବଦଳାଇଥିବା ସୂଚନା',
    'Rectification order':
        'ସଂଶୋଧନ (rectification) ଆଦେଶ',
    'TDS or TCS order':
        'TDS ବା TCS ଆଦେଶ',
    'Other order':
        'ଅନ୍ୟ ଆଦେଶ',
    'Used for an appeal to the Commissioner (Appeals)':
        'କମିଶନର (ଅପିଲ)ଙ୍କ ପାଖରେ ଅପିଲ ପାଇଁ ବ୍ୟବହୃତ',
    'Date you received it':
        'ଆପଣ ପାଇଥିବା ତାରିଖ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'ନିର୍ଦ୍ଧାରଣ ବା ଜରିମାନା ପାଇଁ, ଦାବି ନୋଟିସ (notice of demand) ପାଇଥିବା ତାରିଖ; ଅନ୍ୟ ଆଦେଶ ପାଇଁ, ଆଦେଶ ପାଇଥିବା ତାରିଖ',
    'Check as on':
        'ଏହି ତାରିଖରେ ଯାଞ୍ଚ କରନ୍ତୁ',
    'Blank is today':
        'ଖାଲି ରଖିଲେ ଆଜି',
    'Fee':
        'ଫି',
    'Total income in the order':
        'ଆଦେଶରେ ମୋଟ ଆୟ',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'ଆସେସିଂ ଅଫିସର ଯେପରି ହିସାବ କରିଛନ୍ତି। ଅପିଲ ମୋଟ ଆୟ ବିଷୟରେ ନ ହେଲେ ଖାଲି ରଖନ୍ତୁ',
    'Tax to pay before a first appeal':
        'ପ୍ରଥମ ଅପିଲ ପୂର୍ବରୁ ଦେବାକୁ ଥିବା କର',
    'Did you file a return for that year?':
        'ସେହି ବର୍ଷର ରିଟର୍ଣ୍ଣ ଦାଖଲ କରିଥିଲେ କି?',
    'Tax due on the income in your return':
        'ଆପଣଙ୍କ ରିଟର୍ଣ୍ଣର ଆୟ ଉପରେ ଦେୟ କର',
    'Tax on the income you returned, before TDS and other payments':
        'ଆପଣ ଦେଖାଇଥିବା ଆୟ ଉପରେ କର, TDS ଓ ଅନ୍ୟ ପୈଠ ପୂର୍ବରୁ',
    'Tax already paid for that year':
        'ସେହି ବର୍ଷ ପାଇଁ ପୂର୍ବରୁ ଦେଇଥିବା କର',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, ଅଗ୍ରିମ କର ଓ ସ୍ୱ-ନିର୍ଦ୍ଧାରଣ କର',
    'Waiver application (section 440)':
        'ଛାଡ଼ ଆବେଦନ (ଧାରା 440)',
    'Date you applied for the waiver':
        'ଛାଡ଼ ପାଇଁ ଆବେଦନ ତାରିଖ',
    'Date the rejection reached you':
        'ପ୍ରତ୍ୟାଖ୍ୟାନ ପାଇଥିବା ତାରିଖ',
    'Blank if there is no decision yet':
        'ଏପର୍ଯ୍ୟନ୍ତ ନିଷ୍ପତ୍ତି ନ ହୋଇଥିଲେ ଖାଲି ରଖନ୍ତୁ',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'କେବଳ ଯଦି ଆସେସିଂ ଅଫିସରଙ୍କ ପାଖରେ ଜରିମାନା ଛାଡ଼ ମାଗିଥିବେ',
    'Your appeal':
        'ଆପଣଙ୍କ ଅପିଲ',
    'Enter the date you received the order.':
        'ଆଦେଶ ପାଇଥିବା ତାରିଖ ଦିଅନ୍ତୁ।',
    'Check the dates.':
        'ତାରିଖଗୁଡ଼ିକ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Enter the date you applied for the waiver as well.':
        'ଛାଡ଼ ଆବେଦନର ତାରିଖ ମଧ୍ୟ ଦିଅନ୍ତୁ।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'ତାରିଖଗୁଡ଼ିକ ଯାଞ୍ଚ କରନ୍ତୁ: ଛାଡ଼ ଆବେଦନ ଆଦେଶ ପରେ, ଆଉ ପ୍ରତ୍ୟାଖ୍ୟାନ ଆବେଦନ ପରେ ଆସେ।',
    'Amounts can’t be below zero.':
        'ରାଶି ଶୂନ୍ୟରୁ କମ ହୋଇପାରିବ ନାହିଁ।',
    'Appeal not about total income':
        'ଅପିଲ ମୋଟ ଆୟ ବିଷୟରେ ନୁହେଁ',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'ଆପଣଙ୍କ ଛାଡ଼ ଆବେଦନ ତିରିଶ ଦିନ ସରିବା ପରେ ହୋଇଛି, ତେଣୁ କୌଣସି ସମୟ ବାଦ ପଡ଼େ ନାହିଁ।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'ଧାରା 440ର ଛାଡ଼ ଆବେଦନ କେବଳ ନିର୍ଦ୍ଧାରଣ ବା ଜରିମାନା ଆଦେଶରେ ସମୟ ରୋକେ, ତେଣୁ ତାହାର ତାରିଖ ଏଠାରେ ନିଆଯାଇନାହିଁ।',
    'Time paused while your waiver application is pending':
        'ଛାଡ଼ ଆବେଦନ ବିଚାରାଧୀନ ଥିବା ପର୍ଯ୍ୟନ୍ତ ସମୟ ଅଟକିଛି',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'ଆବେଦନ ପ୍ରତ୍ୟାଖ୍ୟାତ ହେଲେ, ପ୍ରତ୍ୟାଖ୍ୟାନ ପାଇବାର ପରଦିନଠାରୁ ବାକି ଦିନ ପୁଣି ଗଣାଯିବ (ଧାରା 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ କମିଶନର (ଅପିଲ)ଙ୍କ ପାଖରେ Form 35 / 99 ଦାଖଲ କରନ୍ତୁ।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'ଅପିଲେଟ ଟ୍ରିବ୍ୟୁନାଲରେ Form 36 / 115 ଦାଖଲ କରନ୍ତୁ।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'ବିଳମ୍ବ କ୍ଷମା ଅନୁରୋଧ ସହ ଏବେ ବି ଅପିଲ କରିପାରିବେ। ଯଥେଷ୍ଟ କାରଣ ଥିଲେ ହିଁ ଗ୍ରହଣ ହୁଏ (ଧାରା 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'ବିଳମ୍ବ କ୍ଷମା ଅନୁରୋଧ ସହ ଏବେ ବି ଅପିଲ କରିପାରିବେ। ଯଥେଷ୍ଟ କାରଣ ଥିଲେ ହିଁ ଗ୍ରହଣ ହୁଏ (ଧାରା 362(5))।',
    'Appeal to':
        'ଅପିଲ କାହା ପାଖକୁ',
    'Form':
        'ଫର୍ମ',
    'Time limit':
        'ସମୟସୀମା',
    '30 days, section 358(3)':
        '30 ଦିନ, ଧାରା 358(3)',
    'Two months, section 362(3)':
        'ଦୁଇ ମାସ, ଧାରା 362(3)',
    'Days left once the rejection reaches you':
        'ପ୍ରତ୍ୟାଖ୍ୟାନ ପାଇବା ପରେ ବାକି ଦିନ',
    'Last date':
        'ଶେଷ ତାରିଖ',
    'Days left':
        'ବାକି ଦିନ',
    'Days late':
        'ବିଳମ୍ବର ଦିନ',
    'Waiver application days left out (section 358(4))':
        'ଛାଡ଼ ଆବେଦନ ଯୋଗୁଁ ବାଦ ଦିନ (ଧାରା 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'ଛାଡ଼ ଆବେଦନର ଶେଷ ତାରିଖ (ଧାରା 440(2))',
    'Appeal fee':
        'ଅପିଲ ଫି',
    'Pay before filing (section 358(6))':
        'ଅପିଲ ପୂର୍ବରୁ ଦିଅନ୍ତୁ (ଧାରା 358(6))',
    'Advance tax due':
        'ବକେୟା ଅଗ୍ରିମ କର',
    'Rectification open until (section 287(8))':
        'ସଂଶୋଧନ ଏହି ତାରିଖ ପର୍ଯ୍ୟନ୍ତ (ଧାରା 287(8))',
    'Form 35 / 99':
        'ଫର୍ମ 35 / 99',
    'Form 36 / 115':
        'ଫର୍ମ 36 / 115',
    'As you entered':
        'ଆପଣ ଯେପରି ଦେଇଛନ୍ତି',
    'Less tax already paid':
        'ବାଦ: ପୂର୍ବରୁ ଦେଇଥିବା କର',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, ଅଗ୍ରିମ ଓ ସ୍ୱ-ନିର୍ଦ୍ଧାରଣ କର',
    'Pay before filing':
        'ଅପିଲ ପୂର୍ବରୁ ଦିଅନ୍ତୁ',
    'Not less than zero':
        'ଶୂନ୍ୟରୁ କମ ନୁହେଁ',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'ଆପଣ ରିଟର୍ଣ୍ଣ ଦାଖଲ କରିନାହାନ୍ତି, ତେଣୁ ଅପିଲ ପୂର୍ବରୁ ସେହି ବର୍ଷର ବକେୟା ଅଗ୍ରିମ କର ସମାନ ରାଶି ଦିଅନ୍ତୁ, ବା କମିଶନର (ଅପିଲ)ଙ୍କ ପାଖରେ ଛାଡ଼ ମାଗନ୍ତୁ (ଧାରା 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'ସଂଶୋଧନ ରେକର୍ଡରେ ସ୍ପଷ୍ଟ ଦେଖାଯାଉଥିବା ଭୁଲ ପାଇଁ; ଚାରି ବର୍ଷ ଆଦେଶ ପାରିତ ହୋଇଥିବା ଆର୍ଥିକ ବର୍ଷର ଶେଷରୁ ଗଣାଯାଏ: ଉପର ତାରିଖ ତାହାକୁ ଆଦେଶ ପାଇଥିବା ବର୍ଷ ଧରିଛି।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ତିରିଶ ଦିନ ବା ଦୁଇ ମାସ ଆଦେଶ ପାଇବାର ପରଦିନଠାରୁ ଗଣାଯାଇଛି। ଶେଷ ଦିନ ରବିବାର ବା ଛୁଟି ହେଲେ, ତା’ ପୂର୍ବରୁ ଦାଖଲ କରନ୍ତୁ।',
    'Before you file':
        'ଦାଖଲ ପୂର୍ବରୁ',
    'Keep the order, the notice of demand and the date each reached you.':
        'ଆଦେଶ, ଦାବି ନୋଟିସ ଓ ପ୍ରତ୍ୟେକ ପାଇଥିବା ତାରିଖ ସାଇତି ରଖନ୍ତୁ।',
    'Pay the tax on your own return first, and keep the challan.':
        'ପ୍ରଥମେ ନିଜ ରିଟର୍ଣ୍ଣର କର ଦିଅନ୍ତୁ, ଚାଲାନ ରଖନ୍ତୁ।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'କମିଶନର (ଅପିଲ)ଙ୍କ ଆଦେଶ ଓ ଆପଣଙ୍କ Form 35 / 99 ଅପିଲ ରଖନ୍ତୁ।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'ଅପିଲର କାରଣ (grounds of appeal) ଲେଖନ୍ତୁ: ଯେଉଁ କଥାରେ ଅସହମତ, ପ୍ରତ୍ୟେକ ଅଲଗା ଧାଡ଼ିରେ।',
    'Value':
        'ମୂଲ୍ୟ',
    'Notice explainer':
        'ନୋଟିସ ବୁଝନ୍ତୁ',
    'Revised return checker':
        'ସଂଶୋଧିତ ରିଟର୍ଣ୍ଣ ଯାଞ୍ଚ',
    'Intimation checker':
        'ସୂଚନା (intimation) ଯାଞ୍ଚ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ଅପିଲର ଶେଷ ତାରିଖ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ଅପିଲର ସମୟ $1$2$3ରେ ସରିଗଲା'),
    ('^(\\d+) days?$',
     '$1 ଦିନ'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'ମୋଟ ଆୟ $1 ପର୍ଯ୍ୟନ୍ତ'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'ମୋଟ ଆୟ $1ରୁ ଅଧିକ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'ମୋଟ ଆୟର $1, ସର୍ବାଧିକ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'ମୋଟ ଆୟର $1, ପରବର୍ତ୍ତୀ ପୂରା ଟଙ୍କାକୁ'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ଟ୍ରିବ୍ୟୁନାଲରେ ଦାବି ସ୍ଥଗିତ (stay of demand) ମାଗିବା ପାଇଁ ଆଉ $1 (ଧାରା 362(8))। ଧାରା 358(6) ଅନୁସାରେ ଅପିଲ ପୂର୍ବରୁ ନିଜ ରିଟର୍ଣ୍ଣର କର ଦେବାକୁ ହୁଏ: ତାହା ପ୍ରଥମ ଅପିଲରେ ହୋଇସାରିଛି।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 ଫି ଦିଅନ୍ତୁ ଓ ଇ-ଫାଇଲିଂ ପୋର୍ଟାଲରେ Form 35 / 99 ଦାଖଲ କରନ୍ତୁ।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 ଫି ଦିଅନ୍ତୁ ଓ ଟ୍ରିବ୍ୟୁନାଲରେ Form 36 / 115 ଦାଖଲ କରନ୍ତୁ।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'ନୋଟିସ ସମୟରେ ଆସିଲା କି?'})
# ---- END round-64 tax-time-limits-checker
