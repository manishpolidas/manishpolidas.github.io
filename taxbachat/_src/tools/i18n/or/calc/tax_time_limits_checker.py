"""or page or/tax-time-limits-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/tax_time_limits.py (the form) and static/t/tax-time-limits.js (the result).
Drafted from the Hindi module (tools/i18n/hi/calc/tax_time_limits_checker.py); the words of the appeal page are reused."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2

PAGE = dict(
    name='ଟିକସ ନୋଟିସର ସମୟସୀମା ଯାଞ୍ଚ',
    title='ଆୟକର ନୋଟିସ ସମୟରେ ଆସିଲା କି? 2025 ଆଇନର ସମୟସୀମା' + " | " + C.SITE_NAME,
    desc='ସୂଚନା, ଯାଞ୍ଚ (scrutiny) ନୋଟିସ, ପୁନଃନିର୍ଦ୍ଧାରଣ ନୋଟିସ ବା ସଂଶୋଧନ ସମୟରେ ଆସିଲା କି ନାହିଁ ଦେଖନ୍ତୁ: ଆୟକର ଆଇନ, 2025ର ଧାରା 270, 282 ଓ 287।',
    blurb='ନୋଟିସ ସମୟରେ ଅଛି କି? ସୂଚନା, ଯାଞ୍ଚ ନୋଟିସ, ପୁନଃନିର୍ଦ୍ଧାରଣ ନୋଟିସ ଓ ସଂଶୋଧନର ଶେଷ ତାରିଖ।',
    h1='ଟିକସ ନୋଟିସର ସମୟସୀମା ଯାଞ୍ଚ',
    lede='ସୂଚନା (intimation), ଯାଞ୍ଚ (scrutiny) ନୋଟିସ, ଛାଡ଼ିଯାଇଥିବା ଆୟର (escaped income) ନୋଟିସ ବା ସଂଶୋଧନ ଆଦେଶ ପାଇଛନ୍ତି କି? ଟିକସ ବର୍ଷ, ରିଟର୍ଣ୍ଣ ଦାଖଲ ତାରିଖ ଓ ନୋଟିସରେ ଥିବା ତାରିଖ ଦିଅନ୍ତୁ। ପ୍ରତି ପଦକ୍ଷେପ ପାଇଁ ଆଇନ ଦେଉଥିବା ଶେଷ ତାରିଖ, ଓ ଆପଣଙ୍କ ନୋଟିସ ତା ଭିତରେ ଆସିଲା କି ନାହିଁ ଦେଖିବେ।',
    small='ଟିକସ ବର୍ଷ 2026-27ରୁ ଆୟକର ଆଇନ, 2025ର ସମୟସୀମା ହିସାବ କରେ। କୌଣସି ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ 31 ମାର୍ଚ୍ଚରେ, ଓ ଚାରି ବର୍ଷ ତିନି ମାସ 30 ଜୁନରେ ଶେଷ ହୁଏ ବୋଲି ଧରାଯାଇଛି। ଏହା ଆଇନର ଆମ ବୁଝାମଣା, ଆପଣଙ୍କ ମାମଲାର ରାୟ ନୁହେଁ। ' + SHORT,
    secs=[
        ('ସମୟସୀମା', [
            'ପ୍ରକ୍ରିୟାକରଣ ପରେ ସୂଚନା: ଯେଉଁ ଆର୍ଥିକ ବର୍ଷରେ ରିଟର୍ଣ୍ଣ ଦାଖଲ କଲେ ତାର ଶେଷରୁ ନଅ ମାସ (ଧାରା 270(4); ପୁରୁଣା 143(1))। ଯାଞ୍ଚ (scrutiny) ନୋଟିସ: ସେହି ଆର୍ଥିକ ବର୍ଷ ଶେଷରୁ ତିନି ମାସ (ଧାରା 270(9); ପୁରୁଣା 143(2))।',
            'କାରଣ ଦର୍ଶାଅ ନୋଟିସ: ଟିକସ ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ; ଛାଡ଼ିଯାଇଥିବା ଆୟ ₹50 ଲକ୍ଷ ବା ଅଧିକ ହେଲେ ଛଅ ବର୍ଷ (ଧାରା 282(2); ପୁରୁଣା 148A)। ଛାଡ଼ିଯାଇଥିବା ଆୟର ନୋଟିସ: ଚାରି ବର୍ଷ ତିନି ମାସ, ବା ₹50 ଲକ୍ଷ ବା ଅଧିକରେ ଛଅ ବର୍ଷ ତିନି ମାସ (ଧାରା 282(1); ପୁରୁଣା 148)। ଟିକସ ବର୍ଷ ଶେଷରୁ ଏକ ବର୍ଷ ଭିତରେ ଏଥିରୁ କୌଣସି ନୋଟିସ ନାହିଁ (ଧାରା 282(3))।',
            'ସଂଶୋଧନ (rectification): ଯେଉଁ ଆର୍ଥିକ ବର୍ଷରେ ଆଦେଶ ବା ସୂଚନା ପାସ ହେଲା ତାର ଶେଷରୁ ଚାରି ବର୍ଷ (ଧାରା 287(8); ପୁରୁଣା 154)।',
        ]),
        ('ଭରସା କରିବା ଆଗରୁ', [
            'ଏହି ପୃଷ୍ଠା ଟିକସ ବର୍ଷ 2026-27ରୁ ଆଗକୁ ପାଇଁ। ପୂର୍ବ ବର୍ଷ ପାଇଁ ଆୟକର ଆଇନ, 1961 ଓ 2025 ଆଇନର ପରିବର୍ତ୍ତନ ନିୟମ (ଧାରା 536) ସ୍ଥିର କରେ: ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ଦ୍ୱାରା ଯାଞ୍ଚ କରାନ୍ତୁ।',
            'ଅପିଲ ବା ଅଦାଲତର ଆଦେଶ, ବା ଅନୁମୋଦନ ପ୍ୟାନେଲର (Approving Panel) ନିର୍ଦ୍ଦେଶ କାର୍ଯ୍ୟକାରୀ କରିବାକୁ ନୋଟିସ ଯେକୌଣସି ସମୟରେ ଆସିପାରେ (ଧାରା 283, ଅର୍ଥ ଆଇନ, 2026 ଦ୍ୱାରା ବଦଳାଯାଇଛି)।',
            'ଶେଷ ଦିନ କିପରି ଗଣାଯିବ, ନୋଟିସର କେଉଁ ତାରିଖ ଧରାଯିବ, ଓ ବିଳମ୍ବରେ ଆସିଥିବା ନୋଟିସ ଅବୈଧ କି ନାହିଁ, ତାହା ଅଦାଲତ ସ୍ଥିର କରେ। ତାରିଖ ପାଖରେ ଥିଲେ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କୁ ଭେଟନ୍ତୁ, ଓ ଉତ୍ତର ତଥାପି ସମୟରେ ଦିଅନ୍ତୁ।',
        ]),
    ],
)

W = {}

E = {
    'The tax year and your return':
        'ଟିକସ ବର୍ଷ ଓ ଆପଣଙ୍କ ରିଟର୍ଣ୍ଣ',
    'Before 2026-27':
        '2026-27 ପୂର୍ବରୁ',
    'The year the income was earned':
        'ଯେଉଁ ବର୍ଷରେ ଆୟ ହେଲା',
    'Date you filed the return':
        'ରିଟର୍ଣ୍ଣ ଦାଖଲ ତାରିଖ',
    'Blank if you have not filed':
        'ଦାଖଲ କରିନଥିଲେ ଖାଲି ରଖନ୍ତୁ',
    'The notice or order':
        'ନୋଟିସ ବା ଆଦେଶ',
    'What did you get?':
        'ଆପଣ କ’ଣ ପାଇଲେ?',
    'Nothing yet: show the dates':
        'ଏଯାଏଁ କିଛି ନାହିଁ: ତାରିଖଗୁଡ଼ିକ ଦେଖାନ୍ତୁ',
    'Intimation after processing (section 270(1))':
        'ପ୍ରକ୍ରିୟାକରଣ ପରେ ସୂଚନା (ଧାରା 270(1))',
    'Scrutiny notice (section 270(8))':
        'ଯାଞ୍ଚ (scrutiny) ନୋଟିସ (ଧାରା 270(8))',
    'Notice to show cause (section 281)':
        'କାରଣ ଦର୍ଶାଅ ନୋଟିସ (ଧାରା 281)',
    'Notice about escaped income (section 280)':
        'ଛାଡ଼ିଯାଇଥିବା ଆୟର ନୋଟିସ (ଧାରା 280)',
    'Rectification order (section 287)':
        'ସଂଶୋଧନ (rectification) ଆଦେଶ (ଧାରା 287)',
    'Date on the notice or order':
        'ନୋଟିସ ବା ଆଦେଶର ତାରିଖ',
    'For a scrutiny notice, the date it was served on you':
        'ଯାଞ୍ଚ ନୋଟିସ ପାଇଁ, ଏହା ଆପଣଙ୍କ ପାଖରେ ପହଞ୍ଚିବା ତାରିଖ',
    'Escaped income named in the notice':
        'ନୋଟିସରେ ଲେଖାଥିବା ଛାଡ଼ିଯାଇଥିବା ଆୟ',
    'Blank if the notice does not say':
        'ନୋଟିସରେ ନଥିଲେ ଖାଲି ରଖନ୍ତୁ',
    'Rectification':
        'ସଂଶୋଧନ (rectification)',
    'Date of the order or intimation being corrected':
        'ଯେଉଁ ଆଦେଶ ବା ସୂଚନା ସଂଶୋଧନ ହେଉଛି ତାର ତାରିଖ',
    'Only for a rectification order':
        'କେବଳ ସଂଶୋଧନ ଆଦେଶ ପାଇଁ',
    'Time limits':
        'ସମୟସୀମା',
    'Pick the tax year to see the time limits.':
        'ସମୟସୀମା ଦେଖିବାକୁ ଟିକସ ବର୍ଷ ବାଛନ୍ତୁ।',
    'This page works out the limits of the Income-tax Act, 2025 for tax year 2026-27 onward. For an earlier year, the old Act’s limits and the 2025 Act’s transition rules (section 536) decide: verify them with a chartered accountant.':
        'ଏହି ପୃଷ୍ଠା ଟିକସ ବର୍ଷ 2026-27ରୁ ଆୟକର ଆଇନ, 2025ର ସମୟସୀମା ହିସାବ କରେ। ପୂର୍ବ ବର୍ଷ ପାଇଁ ପୁରୁଣା ଆଇନର ସମୟସୀମା ଓ 2025 ଆଇନର ପରିବର୍ତ୍ତନ ନିୟମ (ଧାରା 536) ସ୍ଥିର କରେ: ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ ଦ୍ୱାରା ଯାଞ୍ଚ କରାନ୍ତୁ।',
    'Pick the tax year.':
        'ଟିକସ ବର୍ଷ ବାଛନ୍ତୁ।',
    'Check the dates.':
        'ତାରିଖଗୁଡ଼ିକ ଯାଞ୍ଚ କରନ୍ତୁ।',
    'Amounts can’t be below zero.':
        'ରାଶି ଶୂନ୍ୟରୁ କମ ହୋଇପାରିବ ନାହିଁ।',
    'Check the filing date: a return is filed after its tax year ends.':
        'ରିଟର୍ଣ୍ଣ ଦାଖଲ ତାରିଖ ଯାଞ୍ଚ କରନ୍ତୁ: ଟିକସ ବର୍ଷ ଶେଷ ହେବା ପରେ ରିଟର୍ଣ୍ଣ ଦାଖଲ ହୁଏ।',
    'Enter the date on the notice or order.':
        'ନୋଟିସ ବା ଆଦେଶର ତାରିଖ ଦିଅନ୍ତୁ।',
    'Enter the date you filed the return: the limits for an intimation and a scrutiny notice run from it.':
        'ରିଟର୍ଣ୍ଣ ଦାଖଲ ତାରିଖ ଦିଅନ୍ତୁ: ସୂଚନା ଓ ଯାଞ୍ଚ ନୋଟିସର ସମୟସୀମା ସେଠାରୁ ଗଣାଯାଏ।',
    'Enter the date of the order or intimation being corrected.':
        'ଯେଉଁ ଆଦେଶ ବା ସୂଚନା ସଂଶୋଧନ ହେଉଛି ତାର ତାରିଖ ଦିଅନ୍ତୁ।',
    'Check the dates: a notice comes after the return, and a rectification after the order it corrects.':
        'ତାରିଖଗୁଡ଼ିକ ଯାଞ୍ଚ କରନ୍ତୁ: ନୋଟିସ ରିଟର୍ଣ୍ଣ ପରେ ଆସେ, ଓ ସଂଶୋଧନ ଯେଉଁ ଆଦେଶକୁ ସଂଶୋଧନ କରେ ତା ପରେ।',
    'Section 270(4): no intimation after nine months from the end of the financial year in which the return was filed.':
        'ଧାରା 270(4): ଯେଉଁ ଆର୍ଥିକ ବର୍ଷରେ ରିଟର୍ଣ୍ଣ ଦାଖଲ ହେଲା ତାର ଶେଷରୁ ନଅ ମାସ ପରେ କୌଣସି ସୂଚନା ନାହିଁ।',
    'Section 270(9): no scrutiny notice after three months from the end of the financial year in which the return was filed.':
        'ଧାରା 270(9): ଯେଉଁ ଆର୍ଥିକ ବର୍ଷରେ ରିଟର୍ଣ୍ଣ ଦାଖଲ ହେଲା ତାର ଶେଷରୁ ତିନି ମାସ ପରେ କୌଣସି ଯାଞ୍ଚ ନୋଟିସ ନାହିଁ।',
    'Section 287(8): no rectification after four years from the end of the financial year in which the order or intimation being corrected was passed.':
        'ଧାରା 287(8): ସଂଶୋଧନ ହେଉଥିବା ଆଦେଶ ବା ସୂଚନାର ଆର୍ଥିକ ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ ପରେ କୌଣସି ସଂଶୋଧନ ନାହିଁ।',
    'The last date for each step, as the Income-tax Act, 2025 sets it.':
        'ପ୍ରତି ପଦକ୍ଷେପର ଶେଷ ତାରିଖ, ଆୟକର ଆଇନ, 2025 ଯେପରି ସ୍ଥିର କରେ।',
    'Days to spare':
        'ବାକି ଦିନ',
    'Days after the last date':
        'ଶେଷ ତାରିଖ ପରର ଦିନ',
    'Earliest due date the notice may set for your return (section 280(1)(c))':
        'ନୋଟିସ ଆପଣଙ୍କ ରିଟର୍ଣ୍ଣ ପାଇଁ ଦେଇପାରୁଥିବା ସବୁଠାରୁ ଆଗ ତାରିଖ (ଧାରା 280(1)(c))',
    'Latest due date the notice may set for your return (section 280(1)(c))':
        'ନୋଟିସ ଆପଣଙ୍କ ରିଟର୍ଣ୍ଣ ପାଇଁ ଦେଇପାରୁଥିବା ସବୁଠାରୁ ଶେଷ ତାରିଖ (ଧାରା 280(1)(c))',
    'Needs the filing date':
        'ରିଟର୍ଣ୍ଣ ଦାଖଲ ତାରିଖ ଦରକାର',
    'Intimation after processing, last date (section 270(4))':
        'ପ୍ରକ୍ରିୟାକରଣ ପରେ ସୂଚନା, ଶେଷ ତାରିଖ (ଧାରା 270(4))',
    'Scrutiny notice, last date (section 270(9))':
        'ଯାଞ୍ଚ ନୋଟିସ, ଶେଷ ତାରିଖ (ଧାରା 270(9))',
    'Notice to show cause or for escaped income, not before (section 282(3))':
        'କାରଣ ଦର୍ଶାଅ ବା ଛାଡ଼ିଯାଇଥିବା ଆୟର ନୋଟିସ, ଏହା ପୂର୍ବରୁ ନୁହେଁ (ଧାରା 282(3))',
    'Notice to show cause, last date (section 282(2)(a))':
        'କାରଣ ଦର୍ଶାଅ ନୋଟିସ, ଶେଷ ତାରିଖ (ଧାରା 282(2)(a))',
    'Notice to show cause, large escaped income (section 282(2)(b))':
        'କାରଣ ଦର୍ଶାଅ ନୋଟିସ, ବଡ଼ ଛାଡ଼ିଯାଇଥିବା ଆୟ (ଧାରା 282(2)(b))',
    'Notice for escaped income, last date (section 282(1)(a))':
        'ଛାଡ଼ିଯାଇଥିବା ଆୟର ନୋଟିସ, ଶେଷ ତାରିଖ (ଧାରା 282(1)(a))',
    'Notice for escaped income, large escaped income (section 282(1)(b))':
        'ଛାଡ଼ିଯାଇଥିବା ଆୟର ନୋଟିସ, ବଡ଼ ଛାଡ଼ିଯାଇଥିବା ଆୟ (ଧାରା 282(1)(b))',
    'Rectification, last date (section 287(8))':
        'ସଂଶୋଧନ, ଶେଷ ତାରିଖ (ଧାରା 287(8))',
    'Without the filing date, the limits for an intimation and a scrutiny notice can’t be worked out.':
        'ରିଟର୍ଣ୍ଣ ଦାଖଲ ତାରିଖ ବିନା ସୂଚନା ଓ ଯାଞ୍ଚ ନୋଟିସର ସମୟସୀମା ହିସାବ କରାଯାଇପାରିବ ନାହିଁ।',
    'A notice to give effect to an order in an appeal or of a court, or to directions of the Approving Panel, can come later (section 283, as replaced by the Finance Act, 2026).':
        'ଅପିଲ ବା ଅଦାଲତର ଆଦେଶ, ବା ଅନୁମୋଦନ ପ୍ୟାନେଲର (Approving Panel) ନିର୍ଦ୍ଦେଶ କାର୍ଯ୍ୟକାରୀ କରିବାକୁ ନୋଟିସ ପରେ ମଧ୍ୟ ଆସିପାରେ (ଧାରା 283, ଅର୍ଥ ଆଇନ, 2026 ଦ୍ୱାରା ବଦଳାଯାଇଛି)।',
    'If a notice or order came outside the time limit, say so in your reply, and take it to a chartered accountant: this page is a reading of the Act, not a ruling on your case.':
        'ନୋଟିସ ବା ଆଦେଶ ସମୟସୀମା ବାହାରେ ଆସିଥିଲେ, ଉତ୍ତରରେ ତାହା ଲେଖନ୍ତୁ, ଓ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କୁ ଦେଖାନ୍ତୁ: ଏହି ପୃଷ୍ଠା ଆଇନର ବୁଝାମଣା, ଆପଣଙ୍କ ମାମଲାର ରାୟ ନୁହେଁ।',
    'Counted as we read the Act: four years from the end of the tax year end on 31 March, four years and three months on 30 June. For a scrutiny notice the Act counts the day it was served on you; for the others, the day it was issued or passed.':
        'ଆଇନର ଆମ ବୁଝାମଣା ଅନୁସାରେ ଗଣାଯାଇଛି: ଟିକସ ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ 31 ମାର୍ଚ୍ଚରେ, ଚାରି ବର୍ଷ ତିନି ମାସ 30 ଜୁନରେ ଶେଷ ହୁଏ। ଯାଞ୍ଚ ନୋଟିସରେ ଆଇନ ନୋଟିସ ଆପଣଙ୍କ ପାଖରେ ପହଞ୍ଚିବା ଦିନ ଗଣେ; ଅନ୍ୟଗୁଡ଼ିକରେ ଜାରି ବା ପାସ ହେବା ଦିନ।',
    'Value':
        'ମୂଲ୍ୟ',
    'Notice explainer':
        'ନୋଟିସ ବୁଝନ୍ତୁ',
    'Appeal deadline and fee calculator':
        'ଅପିଲର ଶେଷ ତାରିଖ ଓ ଫି',
    'Intimation checker':
        'ସୂଚନା (intimation) ଯାଞ୍ଚ',
}

P = [
    ('^Time limits for tax year ' + EM + '(\\d{4}-\\d{2})' + EM2 + '$',
     'ଟିକସ ବର୍ଷ $1$2$3ର ସମୟସୀମା'),
    ('^Within the time limit, which runs to ' + EM + D + EM2 + '$',
     'ସମୟସୀମା ଭିତରେ, ଯାହା $1$2$3 ପର୍ଯ୍ୟନ୍ତ'),
    ('^After the time limit, which ended on ' + EM + D + EM2 + '$',
     'ସମୟସୀମା ପରେ, ଯାହା $1$2$3ରେ ଶେଷ ହେଲା'),
    ('^In time only if the escaped income is ' + EM + A + EM2 + ' or more$',
     'ସମୟରେ, କେବଳ ଯଦି ଛାଡ଼ିଯାଇଥିବା ଆୟ $1$2$3 ବା ଅଧିକ'),
    ('^Earlier than the Act allows: not before ' + EM + D + EM2 + '$',
     'ଆଇନ ଅନୁମତି ଦେବା ଆଗରୁ: $1$2$3 ପୂର୍ବରୁ ନୁହେଁ'),
    ('^Section 282\\(2\\): four years from the end of the tax year, or six years where the escaped income is ' + A + ' or more\\.$',
     'ଧାରା 282(2): ଟିକସ ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ, ବା ଛାଡ଼ିଯାଇଥିବା ଆୟ $1 ବା ଅଧିକ ହେଲେ ଛଅ ବର୍ଷ।'),
    ('^Section 282\\(1\\): four years and three months from the end of the tax year, or six years and three months where the escaped income is ' + A + ' or more\\.$',
     'ଧାରା 282(1): ଟିକସ ବର୍ଷ ଶେଷରୁ ଚାରି ବର୍ଷ ତିନି ମାସ, ବା ଛାଡ଼ିଯାଇଥିବା ଆୟ $1 ବା ଅଧିକ ହେଲେ ଛଅ ବର୍ଷ ତିନି ମାସ।'),
    ('^A large escaped income means ' + A + ' or more \\(section 282\\(1\\)\\(b\\) and \\(2\\)\\(b\\)\\)\\. For a notice under section 280 the officer must also hold books, documents or evidence that show it\\.$',
     'ବଡ଼ ଛାଡ଼ିଯାଇଥିବା ଆୟ ଅର୍ଥ $1 ବା ଅଧିକ (ଧାରା 282(1)(b) ଓ (2)(b))। ଧାରା 280 ନୋଟିସ ପାଇଁ ଅଧିକାରୀଙ୍କ ପାଖରେ ତାହା ଦେଖାଉଥିବା ହିସାବ ଖାତା, ଦଲିଲ ବା ପ୍ରମାଣ ମଧ୍ୟ ଥିବା ଦରକାର।'),
    ('^(\\d+) days?$',
     '$1 ଦିନ'),
    ('^(Tax year|Date on the notice or order|Days to spare|Days after the last date|Earliest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Latest due date the notice may set for your return \\(section 280\\(1\\)\\(c\\)\\)|Intimation after processing, last date \\(section 270\\(4\\)\\)|Scrutiny notice, last date \\(section 270\\(9\\)\\)|Notice to show cause or for escaped income, not before \\(section 282\\(3\\)\\)|Notice to show cause, last date \\(section 282\\(2\\)\\(a\\)\\)|Notice to show cause, large escaped income \\(section 282\\(2\\)\\(b\\)\\)|Notice for escaped income, last date \\(section 282\\(1\\)\\(a\\)\\)|Notice for escaped income, large escaped income \\(section 282\\(1\\)\\(b\\)\\)|Rectification, last date \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
