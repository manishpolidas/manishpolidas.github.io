"""Odia page or/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'ଜରିମାନା ଓ ତାହାର ଛାଡ଼',
    title=f'କମ୍ କିମ୍ବା ଭୁଲ ଆୟ ଦେଖାଇବାର ଜରିମାନା ଓ ତାହାର ଛାଡ଼, ଦୁଇଟି ଅଧିନିୟମରେ' + ' | ' + C.SITE_NAME,
    desc=f'କର ନିର୍ଧାରଣ ଆଦେଶରେ ଆୟ ବଢ଼ିଲା? କମ୍ କିମ୍ବା ଭୁଲ ଆୟ ଦେଖାଇବାର ଜରିମାନା କେତେ, ଛାଡ଼ର ରାସ୍ତା ଖୋଲା କି ନାହିଁ, ତାହାର ଖର୍ଚ୍ଚ ଓ ଆବେଦନର ଶେଷ ତାରିଖ ଦେଖନ୍ତୁ।',
    blurb=f'କମ୍ କିମ୍ବା ଭୁଲ ଆୟ ଦେଖାଇବାର ଜରିମାନା, ଓ ଅପିଲ୍ ବଦଳରେ କର ଦେଇ ତାହାର ଛାଡ଼, ଦୁଇଟି ଅଧିନିୟମରେ।',
    h1=f'ଜରିମାନା ଓ ତାହାର ଛାଡ଼',
    lede=f'କର ନିର୍ଧାରଣ ଆଦେଶ ଆପଣଙ୍କ ଆୟ ବଢ଼ାଇଛି ଏବଂ ଜରିମାନା ନୋଟିସ୍ ଆସିପାରେ। ଆପଣଙ୍କ ରିଟର୍ନ ଓ ଆଦେଶର ଅଙ୍କ ଦିଅନ୍ତୁ: କମ୍ କିମ୍ବା ଭୁଲ ଆୟର ଜରିମାନା, ଛାଡ଼ର ରାସ୍ତା ଖୋଲା କି ନାହିଁ, ସେଥିରେ କେତେ ଲାଗିବ ଓ ଆବେଦନର ଶେଷ ତାରିଖ।',
    small=f'ବରିଷ୍ଠ ନାଗରିକ ନଥିବା ଜଣେ ବାସିନ୍ଦା ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ, ସ୍ଲାବ୍ ହାରର ଆୟ ଉପରେ (ଧାରା 195ର ଆୟ ନିଜ ହାରରେ)। ଜରିମାନା ପୂରା ପାର୍ଥକ୍ୟ ଉପରେ ହିସାବ କରାଯାଇଛି; କେତେ ଆୟ କମ୍ ଦେଖାଯାଇଛି ତାହା ଆଦେଶ ସ୍ଥିର କରେ। ସୁଧ ହିସାବ କରାଯାଇନାହିଁ।' + ' ' + SHORT,
    secs=[
        (f'ଏହା କିପରି ହିସାବ ହୁଏ', [
            f'କର ନିର୍ଧାରଣରେ ରିଟର୍ନଠାରୁ ଅଧିକ ଆୟ ମିଳିଲେ ସେହି ପାର୍ଥକ୍ୟ ହିଁ କମ୍ ଦେଖାଯାଇଥିବା ଆୟ। ଜରିମାନା ତାହା ଉପରେ କରର {p50}, ଆଉ ଭୁଲ ତଥ୍ୟ (misreporting) ହେଲେ {p200}: ତଥ୍ୟ ଲୁଚାଇବା, ନିବେଶ କିମ୍ବା ପ୍ରାପ୍ତି ଲେଖି ନ ରଖିବା, ମିଛ ଏଣ୍ଟ୍ରି, ପ୍ରମାଣ ବିନା ଖର୍ଚ୍ଚ, ଏବଂ କର ବର୍ଷ 2026-27ରୁ ରିଟର୍ନରେ ନଥିବା ଧାରା 195ର ଆୟ (ଆୟକର ଅଧିନିୟମ, 2025ର ଧାରା 439; ପୂର୍ବରୁ 1961 ଅଧିନିୟମର ଧାରା 270A)।',
            f'ଜରିମାନା ବଦଳରେ ଆପଣ ନିର୍ଧାରଣ ଅଧିକାରୀଙ୍କ ପାଖରେ ଆବେଦନ କରିପାରିବେ, ଯଦି ଆଦେଶର କର ଓ ସୁଧ ଦାବି ନୋଟିସର ତାରିଖ ମଧ୍ୟରେ ଦିଅନ୍ତି ଓ ଅପିଲ୍ ନ କରନ୍ତି। ଭୁଲ ତଥ୍ୟ ମାମଲାରେ ଜରିମାନା ବଦଳରେ କମ୍ ଦେଖାଯାଇଥିବା ଆୟର କରର {p100} ଅତିରିକ୍ତ ଆୟକର ମଧ୍ୟ ଦେବାକୁ ପଡ଼େ (ଧାରା 195ର ଆୟରେ {p120})। ଅର୍ଥ ଅଧିନିୟମ, 2026 ଏହି ରାସ୍ତା ଭୁଲ ତଥ୍ୟ ମାମଲା ପାଇଁ ମଧ୍ୟ ଖୋଲିଲା: 2025 ଅଧିନିୟମର ଧାରା 440, ଓ 1961 ଅଧିନିୟମର ଧାରା 270AA।',
            f'ଯେଉଁ ମାସରେ ଆଦେଶ ପାଇଲେ ସେହି ମାସ ଶେଷ ହେବାର ଏକ ମାସ ମଧ୍ୟରେ ଆବେଦନ କରିବାକୁ ପଡ଼େ। ଆବେଦନ ପାଇଥିବା ମାସ ଶେଷ ହେବାର ତିନି ମାସ ମଧ୍ୟରେ ଅଧିକାରୀ ନିଷ୍ପତ୍ତି ନିଅନ୍ତି।',
        ]),
        (f'ନିଷ୍ପତ୍ତି ନେବା ପୂର୍ବରୁ', [
            f'ଛାଡ଼ର ରାସ୍ତା ମାନେ ଅପିଲ୍ ଛାଡ଼ିଦେବା। ତଥ୍ୟ କିମ୍ବା ଆଇନ ଅନୁସାରେ ଆୟ ଭୁଲରେ ଯୋଡ଼ାଯାଇଥିଲେ, ବଞ୍ଚିଥିବା ଜରିମାନାଠାରୁ ଅପିଲ୍ ଅଧିକ କାମର ହୋଇପାରେ। ଜଣେ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟ କିମ୍ବା କର ଓକିଲଙ୍କ ସହ ଆଦେଶଟି ପଢ଼ନ୍ତୁ।',
            f'ଅଧ୍ୟାୟ XXII ଅଧୀନରେ ଅଭିଯୋଗ (prosecution) କାର୍ଯ୍ୟବାହୀ ଆରମ୍ଭ ହୋଇଗଲେ ଛାଡ଼ ମିଳେ ନାହିଁ (ଧାରା 440(4); 1961 ଅଧିନିୟମରେ ଧାରା 270AA(3A))।',
            f'ଆବେଦନ ନାମଞ୍ଜୁର ହେଲେ, ସେଥିରେ ଲାଗିଥିବା ସମୟ ଅପିଲ୍ ସମୟସୀମାରେ ଗଣାଯାଏ ନାହିଁ (ଧାରା 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'ଆଦେଶ',
    'Tax year of the order':
        'ଆଦେଶର କର ବର୍ଷ',
    'What the order says':
        "ଆଦେଶରେ କ'ଣ କୁହାଯାଇଛି",
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'ଭୁଲ ତଥ୍ୟ (misreporting) ଧାରା 439(11)ର ମାମଲାଗୁଡ଼ିକ ମଧ୍ୟରୁ ଗୋଟିଏ, ଯେପରି ତଥ୍ୟ ଲୁଚାଇବା କିମ୍ବା ଖାତାରେ ମିଛ ଏଣ୍ଟ୍ରି।',
    'Under-reporting':
        'କମ୍ ଆୟ ଦେଖାଇବା',
    'Misreporting':
        'ଭୁଲ ତଥ୍ୟ ଦେବା',
    'Unexplained income (section 195)':
        'ଉତ୍ସ ନଥିବା ଆୟ (ଧାରା 195)',
    'Date you received the order':
        'ଆଦେଶ ପାଇବା ତାରିଖ',
    'The assessment or reassessment order with its demand notice':
        'କର ନିର୍ଧାରଣ କିମ୍ବା ପୁନଃନିର୍ଧାରଣ ଆଦେଶ, ଦାବି ନୋଟିସ୍ ସହ',
    'Tax and interest in the order':
        'ଆଦେଶର କର ଓ ସୁଧ',
    'Paid in time, or still in time':
        'ସମୟରେ ଦିଆଯାଇଛି, କିମ୍ବା ଏବେ ବି ସମୟ ଅଛି',
    'Not paid in time':
        'ସମୟରେ ଦିଆଯାଇନାହିଁ',
    'Appeal against the order':
        'ଆଦେଶ ବିରୁଦ୍ଧରେ ଅପିଲ୍',
    'No appeal':
        'ଅପିଲ୍ କରାଯାଇନାହିଁ',
    'Appeal filed':
        'ଅପିଲ୍ କରାଯାଇଛି',
    'Income':
        'ଆୟ',
    'Did you file a return?':
        'ଆପଣ ରିଟର୍ନ ଦାଖଲ କରିଥିଲେ କି?',
    'Answer No also if you filed only after a reassessment notice.':
        'କେବଳ ପୁନଃନିର୍ଧାରଣ ନୋଟିସ୍ ପରେ ରିଟର୍ନ ଦେଇଥିଲେ ମଧ୍ୟ ନା ବାଛନ୍ତୁ।',
    'Income in your return':
        'ଆପଣଙ୍କ ରିଟର୍ନରେ ଆୟ',
    'Total income as processed, in the intimation':
        'ସୂଚନାରେ (intimation) ପ୍ରୋସେସ୍ ହୋଇଥିବା ମୋଟ ଆୟ',
    'Income in the order':
        'ଆଦେଶରେ ଆୟ',
    'Total income assessed or reassessed':
        'ନିର୍ଧାରିତ କିମ୍ବା ପୁନଃନିର୍ଧାରିତ ମୋଟ ଆୟ',
    'Tax regime':
        'କର ବ୍ୟବସ୍ଥା',
    'Penalty and waiver':
        'ଜରିମାନା ଓ ଛାଡ଼',
    'Enter the income in the order to see the penalty.':
        'ଜରିମାନା ଦେଖିବାକୁ ଆଦେଶର ଆୟ ଦିଅନ୍ତୁ।',
    'No under-reported income on these figures':
        'ଏହି ଅଙ୍କରେ କମ୍ ଦେଖାଯାଇଥିବା ଆୟ ନାହିଁ',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'ଆଦେଶର ଆୟ ଆପଣଙ୍କ ରିଟର୍ନର ଆୟଠାରୁ ଅଧିକ ନୁହେଁ (ରିଟର୍ନ ନଥିଲେ ମୂଳ ଛାଡ଼ ସୀମାଠାରୁ)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ। କର ଦେଇ ଆବେଦନ କରିବେ ନା ଅପିଲ୍ କରିବେ, ତାହା ଆଦେଶର ଗୁଣଦୋଷ ଉପରେ ନିର୍ଭର କରେ: ଜଣେ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟ କିମ୍ବା କର ଓକିଲ ଆପଣଙ୍କ ସହ ତାହା ପଢ଼ିପାରିବେ।',
    'An appeal has been filed; the waiver needs no appeal.':
        'ଅପିଲ୍ କରାଯାଇସାରିଛି; ଛାଡ଼ ପାଇଁ ଅପିଲ୍ ନଥିବା ଜରୁରୀ।',
    'The tax and interest were not paid in time.':
        'କର ଓ ସୁଧ ସମୟରେ ଦିଆଯାଇନାହିଁ।',
    'Enter the date you received the order to see the last day to apply.':
        'ଆବେଦନର ଶେଷ ତାରିଖ ଦେଖିବାକୁ ଆଦେଶ ପାଇବା ତାରିଖ ଦିଅନ୍ତୁ।',
    'Under-reported income':
        'କମ୍ ଦେଖାଯାଇଥିବା ଆୟ',
    'Tax on under-reported income':
        'କମ୍ ଦେଖାଯାଇଥିବା ଆୟ ଉପରେ କର',
    'Additional income-tax in lieu':
        'ଜରିମାନା ବଦଳରେ ଅତିରିକ୍ତ ଆୟକର',
    'Saved by the waiver route':
        'ଛାଡ଼ ରାସ୍ତାରେ ସଞ୍ଚୟ',
    'Last day to apply':
        'ଆବେଦନର ଶେଷ ତାରିଖ',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ଏହି ଅଙ୍କଗୁଡ଼ିକ ଆନୁମାନିକ; ପ୍ରକୃତ ପରିମାଣ ଜରିମାନା ଆଦେଶ ଓ ଦାବି ନୋଟିସ୍ ସ୍ଥିର କରେ।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'ଧାରା 440, ଅର୍ଥ ଅଧିନିୟମ, 2026 ଦ୍ୱାରା ବଦଳାଯାଇଥିବା: ଦାବି ନୋଟିସର ତାରିଖ ମଧ୍ୟରେ କର ଓ ସୁଧ ଦିଅନ୍ତୁ, ଜରିମାନା ବଦଳରେ ଅତିରିକ୍ତ ଆୟକର ଥିଲେ ତାହା ମଧ୍ୟ ସେହି ଅବଧିରେ ଦିଅନ୍ତୁ, ଅପିଲ୍ କରନ୍ତୁ ନାହିଁ, ଓ ଆଦେଶ ପାଇଥିବା ମାସ ଶେଷ ହେବାର ଏକ ମାସ ମଧ୍ୟରେ ଆବେଦନ କରନ୍ତୁ।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ଏହା ଧାରା 270(10)ର କର ନିର୍ଧାରଣ କିମ୍ବା ଧାରା 279ର ପୁନଃନିର୍ଧାରଣରେ ଲାଗୁ। ଧାରା 271ର ସର୍ବୋତ୍ତମ ବିଚାର (best judgment) ନିର୍ଧାରଣର ନାମ ଏଥିରେ ନାହିଁ।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ଏହା ଧାରା 143(3)ର କର ନିର୍ଧାରଣ କିମ୍ବା ଧାରା 147ର ପୁନଃନିର୍ଧାରଣରେ ଲାଗୁ। ଧାରା 144ର ସର୍ବୋତ୍ତମ ବିଚାର (best judgment) ନିର୍ଧାରଣର ନାମ ଏଥିରେ ନାହିଁ।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'ଦଫା (g) କେବଳ 2025 ଅଧିନିୟମରେ ଅଛି, ତେଣୁ 1961 ଅଧିନିୟମ ବର୍ଷ ପାଇଁ ଏହାକୁ ଭୁଲ ତଥ୍ୟ ମାମଲା ଭାବି ହିସାବ କରାଯାଇଛି।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'ଅଧ୍ୟାୟ XXII ଅଧୀନରେ ଅଭିଯୋଗ କାର୍ଯ୍ୟବାହୀ ଆରମ୍ଭ ହୋଇଗଲେ ଛାଡ଼ ମିଳେ ନାହିଁ (ଧାରା 440(4); 1961 ଅଧିନିୟମରେ ଧାରା 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'କମ୍ ଦେଖାଯାଇଥିବା ଆୟର କର ଧାରା 439(12) ଅନୁସାରେ: ରିଟର୍ନର ଆୟ ଓ କମ୍ ଦେଖାଯାଇଥିବା ଆୟ ମିଶାଇ କର, ବାଦ୍ ରିଟର୍ନର ଆୟ ଉପରେ କର; ରିଟର୍ନ ନଥିଲେ ରିଟର୍ନ ଆୟ ସ୍ଥାନରେ ମୂଳ ଛାଡ଼ ସୀମା। ବର୍ଷର ସ୍ଲାବ୍ ହାର ଓ ସେସ୍ ସହ, ବରିଷ୍ଠ ନାଗରିକ ନଥିବା ବାସିନ୍ଦା ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'ଯେଉଁ ଅଙ୍କକୁ ଅଧିକାରୀ ସଦ୍\u200cଭାବରେ ବୁଝାଯାଇଛି ବୋଲି ମାନନ୍ତି, କିଛି ଅନୁମାନ ଓ କିଛି ଟ୍ରାନ୍ସଫର୍ ପ୍ରାଇସିଂ ଯୋଗ ଏଥିରେ ଗଣାଯାଏ ନାହିଁ (ଧାରା 439(8))। ଏହି ପୃଷ୍ଠା ପୂରା ପାର୍ଥକ୍ୟ ନିଏ; ପ୍ରକୃତ ଅଙ୍କ ଆଦେଶ ସ୍ଥିର କରେ।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (ଆୟକର ଅଧିନିୟମ, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     "କର ବର୍ଷ $1ରୁ ଆୟକର ଅଧିନିୟମ, 2025 ଲାଗୁ; ତା' ପୂର୍ବ ବର୍ଷଗୁଡ଼ିକ ଆୟକର ଅଧିନିୟମ, 1961 ଅଧୀନରେ ହିଁ ରହେ।"),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     "ଜରିମାନା: $1$2$3। ଛାଡ଼ର ରାସ୍ତା: ତା' ବଦଳରେ $4$5$6"),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'ଜରିମାନା: $1$2$3। ଛାଡ଼ର ରାସ୍ତା: କୌଣସି ଅତିରିକ୍ତ କର ନାହିଁ'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'ଜରିମାନା: $1$2$3। ଛାଡ଼ର ରାସ୍ତା ବନ୍ଦ'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 ମଧ୍ୟରେ ନିର୍ଧାରଣ ଅଧିକାରୀଙ୍କ ପାଖରେ ଆବେଦନ କରନ୍ତୁ (ଆୟକର ଅଧିନିୟମ, $3ର ଧାରା $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'ଆବେଦନର ଶେଷ ତାରିଖ $1 ଥିଲା।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'ଜରିମାନା, ସେହି କରର $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'ଜରିମାନା ବଦଳରେ ଅତିରିକ୍ତ ଆୟକର, ସେହି କରର $1'),
    (r"^Last day to apply: " + D + r"$",
     'ଆବେଦନର ଶେଷ ତାରିଖ: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'ଆୟକର ଅଧିନିୟମ, 2025ର ଧାରା 439: ଜରିମାନା କମ୍ ଦେଖାଯାଇଥିବା ଆୟ ଉପରେ ଦେୟ କରର $1 (ଉପଧାରା (9)), ଆଉ ଭୁଲ ତଥ୍ୟ ହେଲେ $2 (ଉପଧାରା (10) ଓ (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'ଧାରା 195(1)(b)ର ଆୟ ଧାରା 439(11)(g) ଅନୁସାରେ ଭୁଲ ତଥ୍ୟ, ଯାହା ଅର୍ଥ ଅଧିନିୟମ, 2026 ଯୋଡ଼ିଛି: ଅତିରିକ୍ତ ଆୟକର $1। ଏଠାରେ ଏହାର କର ଧାରା 195ର ହାରରେ, ତାହାର ସରଚାର୍ଜ ଓ ସେସ୍ ସହ।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'ଆୟକର ଅଧିନିୟମ, 1961ର ଧାରା 270Aରେ ମଧ୍ୟ ସେହି $1 ଓ $2 ହାର। ଏହି ପୃଷ୍ଠା ସେହି ପାଠ ଯାଞ୍ଚ କରିପାରିଲା ନାହିଁ; ଆପଣଙ୍କ ଜରିମାନା ନୋଟିସ୍ ସହ ହାର ମିଳାଇ ନିଅନ୍ତୁ।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'ଧାରା 270AA, ଅର୍ଥ ଅଧିନିୟମ, 2026 ଦ୍ୱାରା $1ରୁ ବଦଳାଯାଇଥିବା: ସେହି ସର୍ତ୍ତ, ଓ ଧାରା 270A(9)ର ଭୁଲ ତଥ୍ୟରେ $2 ଅତିରିକ୍ତ ଆୟକର।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     "ନୂଆ ଧାରା 270AA $1ରୁ ଲାଗୁ। ତା' ପୂର୍ବରୁ ପାଇଥିବା ଆଦେଶରେ କେଉଁ ପାଠ ଲାଗୁ ହେବ, ତାହା ଜଣେ କର ବିଶେଷଜ୍ଞଙ୍କୁ ପଚାରନ୍ତୁ।"),
]
