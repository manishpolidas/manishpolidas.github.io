"""Odia page or/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ବରିଷ୍ଠ ନାଗରିକ ଟିକସ କାଲକୁଲେଟର",
    title=f"ବରିଷ୍ଠ ନାଗରିକ ଟିକସ କାଲକୁଲେଟର ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="60 ବର୍ଷ ବା ଅଧିକ ବୟସର ଲୋକଙ୍କ ପାଇଁ: ପେନସନ, ସୁଧ, SCSS ଓ ଭଡ଼ା ଉପରେ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଟିକସ, 80TTB, TDS, ଅଗ୍ରିମ ଟିକସ ଓ 75 ବର୍ଷରେ ରିଟର୍ନ ନ ଭରିବା ନିୟମ।",
    blurb="60 ବର୍ଷ ଓ ଅଧିକ: ପେନସନ, ସୁଧ ଓ ଭଡ଼ା ଉପରେ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଟିକସ, 80TTB ସହ।",
    h1="ବରିଷ୍ଠ ନାଗରିକ ଟିକସ କାଲକୁଲେଟର",
    lede="ଆପଣଙ୍କ ପେନସନ, ସୁଧ, SCSS ଓ ଭଡ଼ା ଲେଖନ୍ତୁ। ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଟିକସ ଦେଖନ୍ତୁ, ପୁରୁଣାରେ 80TTB ରୁ କ’ଣ ବଞ୍ଚେ, TDS କେବେ କଟେ, "
         "ଏବଂ 75 ବର୍ଷରେ ଆପଣଙ୍କୁ ରିଟର୍ନ ଭରିବା ଦରକାର ନାହିଁ କି।",
    small=f"ଧରାଯାଇଛି ଯେ {Y} ରେ କୌଣସି ବି ସମୟରେ ଆପଣଙ୍କ ବୟସ 60 ବର୍ଷ ବା ଅଧିକ। ଭଡ଼ା 30% କଟାଣ ପରେ ଦେଖାଯାଇଛି, ପୌର କର ବିନା। "
          "SCSS ସୁଧ ଟିକସଯୋଗ୍ୟ ଏବଂ 80TTB ରେ ଆପଣଙ୍କ ଅନ୍ୟ ଜମାର ସୁଧ ସହ, ସେହି ₹50,000 ର ଗୋଟିଏ ସୀମାରେ ଗଣାଯାଏ। " + SHORT,
    secs=[("ଏହା କିପରି କାମ କରେ", [
        "ପୁରୁଣା ନିଯୁକ୍ତିଦାତାଙ୍କଠାରୁ ମିଳିଥିବା ପେନସନ ଦରମା ଭଳି ଟିକସଯୋଗ୍ୟ, ତେଣୁ ସେଥିରେ ମାନକ କଟାଣ ମିଳେ: ନୂଆ ବ୍ୟବସ୍ଥାରେ ₹75,000, ପୁରୁଣାରେ ₹50,000, "
        "ପେନସନଠାରୁ ଅଧିକ ନୁହେଁ। ବାର୍ଷିକୀ (annuity) ଓ ପାରିବାରିକ ପେନସନ ଦରମା ନୁହେଁ।",
        "ଜମାର ସୁଧ, SCSS ସୁଧ ଓ ଭଡ଼ା (30% କମାଇ) ସ୍ଲାବ୍ ହାରରେ ଯୋଡ଼ାଯାଏ।",
        "ନୂଆ ବ୍ୟବସ୍ଥା: ଯେକୌଣସି ବୟସରେ ₹4 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଶୂନ, ଏବଂ ରିହାତି (rebate) ₹12 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଆୟକୁ ଟିକସମୁକ୍ତ କରିଦିଏ। ପୁରୁଣା ବ୍ୟବସ୍ଥା: ବାସିନ୍ଦାଙ୍କ ପାଇଁ "
        "60 ରୁ ₹3 ଲକ୍ଷ ଓ 80 ରୁ ₹5 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଶୂନ, ଜମା ସୁଧର ₹50,000 ପର୍ଯ୍ୟନ୍ତ 80TTB, ଏବଂ ଆପଣଙ୍କ ଅନ୍ୟ କଟାଣ।",
        "ବ୍ୟବସାୟ ଆୟ ନଥିଲେ ଆପଣ ପ୍ରତି ବର୍ଷ ରିଟର୍ନ ଦାଖଲ ବେଳେ ବ୍ୟବସ୍ଥା ବାଛନ୍ତି।"]),
          ("TDS, ଅଗ୍ରିମ ଟିକସ ଓ ରିଟର୍ନ", [
        "ବ୍ୟାଙ୍କ, ସମବାୟ ବ୍ୟାଙ୍କ ବା ଡାକଘର ବରିଷ୍ଠ ନାଗରିକଙ୍କ ସୁଧ ଉପରେ TDS ସେତେବେଳେ ହିଁ କାଟେ ଯେତେବେଳେ ସେହି ବ୍ୟାଙ୍କରେ ସୁଧ ବର୍ଷକୁ ₹1 ଲକ୍ଷ ଟପେ। ବର୍ଷର ଟିକସ ଶୂନ ହେଲେ "
        "ପ୍ରତ୍ୟେକ ବ୍ୟାଙ୍କକୁ Form 121 ଦିଅନ୍ତୁ (ଏହା Form 15G ଓ 15H ର ସ୍ଥାନ ନେଇଛି)।",
        "60 ବର୍ଷ ବା ଅଧିକ ବାସିନ୍ଦା ଯାହାଙ୍କର ବ୍ୟବସାୟ ବା ବୃତ୍ତିର ଆୟ ନାହିଁ, ଅଗ୍ରିମ ଟିକସ ଦିଅନ୍ତି ନାହିଁ। ବାକି ଟିକସ ରିଟର୍ନ ଦାଖଲ ପୂର୍ବରୁ ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ ଟିକସ (self-assessment tax) ଭାବେ ଦିଅନ୍ତୁ।",
        "75 ବର୍ଷ ବା ଅଧିକ ବାସିନ୍ଦା ଯାହାଙ୍କ ଆୟ କେବଳ ପେନସନ ଓ ପେନସନ ଦେଉଥିବା ସେହି ବ୍ୟାଙ୍କର ସୁଧ, ସେହି ବ୍ୟାଙ୍କକୁ Form 125 (ପୁରୁଣା Form 12BBA) ଦିଅନ୍ତି ଏବଂ "
        "ବ୍ୟାଙ୍କ ଟିକସ କାଟିନିଏ। ତେବେ ରିଟର୍ନ ଭରିବା ଜରୁରୀ ନୁହେଁ; ରିଫଣ୍ଡ ପାଇଁ ବା ଅନ୍ୟ ଆୟ ଥିଲେ ଭରନ୍ତୁ।"])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS ସୁଧ ସହ", "60 to 79": "60 ରୁ 79", "80 or older": "80 ବା ଅଧିକ",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "ଆପଣଙ୍କ ବିଷୟରେ", "60 to 79, or 80 and over": "60 ରୁ 79, ବା 80 ଓ ଅଧିକ",
    "Only residents get the higher old-regime limit and 80TTB": "ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଉଚ୍ଚ ସୀମା ଓ 80TTB କେବଳ ବାସିନ୍ଦାଙ୍କୁ ମିଳେ",
    "Your income for the year": "ବର୍ଷର ଆପଣଙ୍କ ଆୟ",
    "Pension from a former employer": "ପୁରୁଣା ନିଯୁକ୍ତିଦାତାଙ୍କଠାରୁ ପେନସନ",
    "Taxed as salary; the standard deduction comes off": "ଦରମା ଭଳି ଟିକସଯୋଗ୍ୟ; ମାନକ କଟାଣ କମେ",
    "Interest on bank, co-operative bank and post office deposits": "ବ୍ୟାଙ୍କ, ସମବାୟ ବ୍ୟାଙ୍କ ଓ ଡାକଘର ଜମାରେ ସୁଧ",
    "Savings, fixed and recurring deposits": "ସଞ୍ଚୟ ଖାତା, ସ୍ଥାୟୀ (FD) ଓ ପୌନଃପୁନିକ (RD) ଜମା",
    "Senior Citizens Savings Scheme interest": "ବରିଷ୍ଠ ନାଗରିକ ସଞ୍ଚୟ ଯୋଜନା (SCSS) ସୁଧ",
    "Taxable; counts for 80TTB with your deposit interest": "ଟିକସଯୋଗ୍ୟ; ଆପଣଙ୍କ ଜମା ସୁଧ ସହ 80TTB ରେ ଗଣାଯାଏ",
    "Annuity and other income": "ବାର୍ଷିକୀ (annuity) ଓ ଅନ୍ୟ ଆୟ",
    "Annuity from an insurer, dividends and the like": "ବୀମା କମ୍ପାନୀରୁ ବାର୍ଷିକୀ, ଡିଭିଡେଣ୍ଡ (dividend) ଇତ୍ୟାଦି",
    "Rent received a year": "ବର୍ଷକୁ ମିଳିଥିବା ଭଡ଼ା", "30% comes off automatically": "30% ଆପେ ଆପେ କମିଯାଏ",
    "Deductions and other facts": "କଟାଣ ଓ ଅନ୍ୟ କଥା", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB ଇତ୍ୟାଦି",
    "I have business or professional income": "ମୋର ବ୍ୟବସାୟ ବା ବୃତ୍ତିର ଆୟ ଅଛି",
    "No advance tax exemption then": "ତେବେ ଅଗ୍ରିମ ଟିକସରୁ ଛାଡ଼ ମିଳେ ନାହିଁ",
    "My pension and interest are all with the one bank that pays my pension": "ମୋ ପେନସନ ଓ ସମସ୍ତ ସୁଧ ସେହି ଗୋଟିଏ ବ୍ୟାଙ୍କରେ ଯାହା ମୋ ପେନସନ ଦିଏ",
    "For the 75-and-over no-return rule": "75 ଓ ଅଧିକ ବୟସରେ ରିଟର୍ନ ନ ଭରିବା ନିୟମ ପାଇଁ",
    "Can you file Form 15H?": "ଆପଣ Form 15H ଦେଇପାରିବେ କି?",
    "Senior Citizens Savings Scheme": "ବରିଷ୍ଠ ନାଗରିକ ସଞ୍ଚୟ ଯୋଜନା (SCSS)",
    "Health insurance deduction (80D)": "ସ୍ୱାସ୍ଥ୍ୟ ବୀମା କଟାଣ (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "ବର୍ଷର ଆପଣଙ୍କ ପେନସନ, ସୁଧ ବା ଭଡ଼ା ଲେଖନ୍ତୁ।",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 ମାର୍ଚ୍ଚ 2027 ରେ ଆପଣଙ୍କ ବୟସ ଲେଖନ୍ତୁ। ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଉଚ୍ଚ ଟିକସମୁକ୍ତ ସୀମା 60 ରେ ଆରମ୍ଭ ହୁଏ ଓ 80 ରେ ପୁଣି ବଢ଼େ।",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "ଏହି କାଲକୁଲେଟର ସେମାନଙ୍କ ପାଇଁ ଯେଉଁମାନେ ବର୍ଷର କୌଣସି ବି ସମୟରେ 60 ବା ଅଧିକ ବୟସର। କମ୍ ବୟସର କରଦାତା ଆୟକର କାଲକୁଲେଟର ବ୍ୟବହାର କରନ୍ତୁ।",
    "Check the age: it should be your age in years.": "ବୟସ ଯାଞ୍ଚ କରନ୍ତୁ: ଏହା ବର୍ଷରେ ଆପଣଙ୍କ ବୟସ ହେବା ଦରକାର।",
    "Both regimes give the same tax.": "ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଟିକସ ସମାନ।",
    "Non-resident.": "ଅଣବାସିନ୍ଦା।",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "ଅଣବାସିନ୍ଦାଙ୍କ ପାଇଁ ନା ଉଚ୍ଚ ଟିକସମୁକ୍ତ ସୀମା, ନା 80TTB, ନା ରିହାତି (rebate), ତେଣୁ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଟିକସ ₹2.5 ଲକ୍ଷରୁ ଅଧିକ ଆୟ ଉପରେ ଆରମ୍ଭ ହୁଏ।",
    "80TTB.": "80TTB।", "TDS.": "TDS।", "Form 121.": "Form 121।",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "ବର୍ଷର ଆପଣଙ୍କ ଟିକସ ଶୂନ, ତେଣୁ ସୁଧ ଉପରେ TDS ଅଟକାଇବା ପାଇଁ ଆପଣ ପ୍ରତ୍ୟେକ ବ୍ୟାଙ୍କକୁ Form 121 ଘୋଷଣା (ପୁରୁଣା Form 15H) ଦେଇପାରିବେ।",
    "No advance tax.": "ଅଗ୍ରିମ ଟିକସ ନାହିଁ।",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "ଆପଣ 60 ବା ଅଧିକ ବୟସର ବାସିନ୍ଦା ଓ ଆପଣଙ୍କର କୌଣସି ବ୍ୟବସାୟ ଆୟ ନାହିଁ, ତେଣୁ ବକେୟା ଟିକସ ରିଟର୍ନ ଦାଖଲ ପୂର୍ବରୁ ଥରକେ ଦେଇପାରିବେ।",
    "Advance tax applies.": "ଅଗ୍ରିମ ଟିକସ ଲାଗୁ।",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ବ୍ୟବସାୟ ବା ବୃତ୍ତିର ଆୟ ଥିଲେ ବରିଷ୍ଠ ନାଗରିକଙ୍କ ଛାଡ଼ ମିଳେ ନାହିଁ, ତେଣୁ TDS ପରେ ବାକି ଟିକସ ₹10,000 ବା ଅଧିକ ହେଲେ କିସ୍ତିରେ ଟିକସ ଦିଅନ୍ତୁ।",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ଅଣବାସିନ୍ଦା ହୋଇଥିବାରୁ, TDS ପରେ ବାକି ଟିକସ ₹10,000 ବା ଅଧିକ ହେଲେ କିସ୍ତିରେ ଟିକସ ଦିଅନ୍ତୁ।",
    "You may not need to file a return.": "ବୋଧହୁଏ ଆପଣଙ୍କୁ ରିଟର୍ନ ଭରିବା ଦରକାର ନାହିଁ।",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 ବା ଅଧିକ ବୟସରେ, ଯଦି କେବଳ ପେନସନ ଓ ସୁଧ ଅଛି ଓ ସବୁ ସେହି ଗୋଟିଏ ବ୍ୟାଙ୍କରେ ଯାହା ଆପଣଙ୍କ ପେନସନ ଦିଏ, ତେବେ ଆପଣ ସେହି ବ୍ୟାଙ୍କକୁ Form 125 (ଏହା Form 12BBA ର ସ୍ଥାନ ନେଇଛି) "
        "ଦେଇପାରିବେ ଓ ବ୍ୟାଙ୍କ ଆପଣଙ୍କ ଟିକସ କାଟିନିଏ। ଅଧିକ କଟିଥିବା ଟିକସର ରିଫଣ୍ଡ ଦରକାର ବା ଅନ୍ୟ ଆୟ ଅଛି, ତେବେ ତଥାପି ରିଟର୍ନ ଭରିବାକୁ ହେବ।",
    "The no-return rule for age 75 and over does not apply yet.": "75 ଓ ଅଧିକ ବୟସରେ ରିଟର୍ନ ନ ଭରିବା ନିୟମ ଏବେ ଲାଗୁ ହେଉନାହିଁ।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "ଏଥିପାଇଁ କେବଳ ପେନସନ ଓ ସୁଧ ଥିବା ଦରକାର, ସୁଧ ସେହି ବ୍ୟାଙ୍କରୁ ଯାହା ଆପଣଙ୍କ ପେନସନ ଦିଏ, ଏବଂ ଭଡ଼ା, SCSS ବା ବାର୍ଷିକୀ ଭଳି ଅନ୍ୟ କୌଣସି ଆୟ ନଥିବା।",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "ଏଥିପାଇଁ କେବଳ ପେନସନ ଓ ସୁଧ ଥିବା ଦରକାର, ସୁଧ ସେହି ବ୍ୟାଙ୍କରୁ ଯାହା ଆପଣଙ୍କ ପେନସନ ଦିଏ, ଏବଂ ଭଡ଼ା, SCSS ବା ବାର୍ଷିକୀ ଭଳି ଅନ୍ୟ କୌଣସି ଆୟ ନଥିବା। "
        "ଯଦି ଆପଣଙ୍କ ପେନସନ ଓ ସୁଧ ଗୋଟିଏ ବ୍ୟାଙ୍କରେ ଅଛି ତେବେ ବକ୍ସରେ ଚିହ୍ନ ଦିଅନ୍ତୁ।",
    "Taxed as salary": "ଦରମା ଭଳି ଟିକସଯୋଗ୍ୟ", "Standard deduction on it": "ସେଥିରେ ମାନକ କଟାଣ",
    "Bank, co-operative and post office deposit interest": "ବ୍ୟାଙ୍କ, ସମବାୟ ବ୍ୟାଙ୍କ ଓ ଡାକଘର ଜମାର ସୁଧ",
    "SCSS interest": "SCSS ସୁଧ", "No standard deduction": "କୌଣସି ମାନକ କଟାଣ ନାହିଁ",
    "Rent after the 30% deduction": "30% କଟାଣ ପରେ ଭଡ଼ା",
    "New regime: income taxed at slab rates": "ନୂଆ ବ୍ୟବସ୍ଥା: ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗୁଥିବା ଆୟ",
    "New regime: tax with cess": "ନୂଆ ବ୍ୟବସ୍ଥା: ସେସ୍ (cess) ସହ ଟିକସ",
    "Old regime: income before deductions": "ପୁରୁଣା ବ୍ୟବସ୍ଥା: କଟାଣ ପୂର୍ବର ଆୟ",
    "Less 80TTB": "ବିୟୋଗ: 80TTB", "Less other old-regime deductions": "ବିୟୋଗ: ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଅନ୍ୟ କଟାଣ",
    "80C, 80D and the like": "80C, 80D ଇତ୍ୟାଦି",
    "Old regime: income taxed at slab rates": "ପୁରୁଣା ବ୍ୟବସ୍ଥା: ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଲାଗୁଥିବା ଆୟ",
    "Old regime: tax with cess": "ପୁରୁଣା ବ୍ୟବସ୍ଥା: ସେସ୍ (cess) ସହ ଟିକସ", "The cheaper regime": "ଶସ୍ତା ବ୍ୟବସ୍ଥା",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "ସୁଧ ଉପରେ ଟିକସ ଲାଗେ, TDS କଟୁ ବା ନ କଟୁ; ଆପଣଙ୍କ Form 26AS ଓ AIS ଯାଞ୍ଚ କରନ୍ତୁ। ଭଡ଼ା 30% କଟାଣ ପରେ ଦେଖାଯାଇଛି, ପୌର କର ବିନା; "
        "ଗୃହ ଋଣ ସୁଧର କଟାଣ ପୁରୁଣା ବ୍ୟବସ୍ଥାର କଟାଣରେ ଯୋଡ଼ନ୍ତୁ।",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "ଆପଣଙ୍କ ଟିକସ: $2 ବ୍ୟବସ୍ଥାରେ <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "ଆପଣଙ୍କ ଟିକସ: $2 ବ୍ୟବସ୍ଥାରେ $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "କୌଣସି ଟିକସ ନାହିଁ: $1 ବ୍ୟବସ୍ଥାରେ <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "କୌଣସି ଟିକସ ନାହିଁ: $1 ବ୍ୟବସ୍ଥାରେ ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 ବ୍ୟବସ୍ଥା $2 ଶସ୍ତା।"),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "ବ୍ୟାଙ୍କ, ସମବାୟ ବ୍ୟାଙ୍କ ଓ ଡାକଘର ଜମାର ଆପଣଙ୍କ ସୁଧରୁ $1 ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ କମାଯାଇପାରେ$2। ବାର୍ଷିକୀ ଓ ଅନ୍ୟ ଆୟ ଗଣାଯାଏ ନାହିଁ।"),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "ଯଦି ଜମାର ଆପଣଙ୍କ ପୂରା ସୁଧ $1 ଗୋଟିଏ ବ୍ୟାଙ୍କରେ, ତେବେ ସେହି ବ୍ୟାଙ୍କ ତାହା ଉପରେ 10% TDS ($2) କାଟେ କାରଣ ଏହା ₹1 ଲକ୍ଷରୁ ଅଧିକ, ଯେପର୍ଯ୍ୟନ୍ତ ଆପଣ Form 121 ନ ଦିଅନ୍ତି। "
     "ଅନେକ ବ୍ୟାଙ୍କର ସୁଧ ପ୍ରତ୍ୟେକ ବ୍ୟାଙ୍କରେ ଅଲଗା ଗଣାଯାଏ।"),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "ଯେପର୍ଯ୍ୟନ୍ତ ପ୍ରତ୍ୟେକ ବ୍ୟାଙ୍କ, ଡାକଘର ବା ସମବାୟ ବ୍ୟାଙ୍କରେ ସୁଧ ବର୍ଷକୁ ₹1 ଲକ୍ଷ ବା କମ୍ ରହେ, ଜମାର ଆପଣଙ୍କ $1 ସୁଧ ଉପରେ TDS କଟେ ନାହିଁ।"),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "ନୂଆ ବ୍ୟବସ୍ଥାରେ $1, ପୁରୁଣାରେ $2, ପେନସନଠାରୁ ଅଧିକ ନୁହେଁ"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 ପର୍ଯ୍ୟନ୍ତ ଶୂନ; ରିହାତି (rebate) $2 ପର୍ଯ୍ୟନ୍ତ ଆୟକୁ ଟିକସମୁକ୍ତ କରେ"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "ଜମା ଓ SCSS ସୁଧର $1 ପର୍ଯ୍ୟନ୍ତ"),
    (r"^Nil up to " + A + r" for your age$", "ଆପଣଙ୍କ ବୟସ ପାଇଁ $1 ପର୍ଯ୍ୟନ୍ତ ଶୂନ"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 ବର୍ଷ ବୟସରେ ଆପଣ $2 ଗୋଷ୍ଠୀରେ ଅଛନ୍ତି: ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଆୟର ପ୍ରଥମ $3 ଟିକସମୁକ୍ତ।"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 ବର୍ଷ ବୟସରେ ଆପଣ $2 ଗୋଷ୍ଠୀରେ ଅଛନ୍ତି: ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଆୟର ପ୍ରଥମ $3 କେବଳ ବାସିନ୍ଦାଙ୍କ ପାଇଁ ଟିକସମୁକ୍ତ, ତେଣୁ ଅଣବାସିନ୍ଦାଙ୍କ ଉପରେ ଟିକସ ₹2.5 ଲକ୍ଷରୁ ଅଧିକରେ ଆରମ୍ଭ ହୁଏ।"),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "ବରିଷ୍ଠ ନାଗରିକ ଭାବେ $1 ପାଇଁ ମୋ ଟିକସ: $3 ବ୍ୟବସ୍ଥାରେ $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, ଆନ୍ୟୁଇଟି ବା ଭଡ଼ା",
    "Open if you have any other income":
        "ଅନ୍ୟ କୌଣସି ଆୟ ଥିଲେ ଖୋଲନ୍ତୁ",
})
