"""Odia page or/presumptive-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_tax.py (the form), static/t/biz-presumptive.js with t/biz-common.js. E opens with words shared by the presumptive, senior citizen and home loan pages, first added with this page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, MON as _MON, LNK as _LNK, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="ଅନୁମାନିତ ଟିକସ (presumptive tax) କାଲକୁଲେଟର",
    title=f"ଅନୁମାନିତ ଟିକସ କାଲକୁଲେଟର: 44AD, 44ADA, 44AE, ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ଛୋଟ ବ୍ୟବସାୟ, ବୃତ୍ତି ବା ମାଲ ଗାଡ଼ିର ପ୍ରାପ୍ତି ଲେଖନ୍ତୁ: 44AD, 44ADA ବା 44AE ରେ ଧରାଯାଇଥିବା ଲାଭ, ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଟିକସ ଓ ପ୍ରକୃତ ଲାଭ ସହ ତୁଳନା।",
    blurb="44AD, 44ADA ବା 44AE ରେ ଧରାଯାଇଥିବା ଲାଭ ଓ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଟିକସ।",
    h1="ଅନୁମାନିତ ଟିକସ (presumptive tax) କାଲକୁଲେଟର",
    lede="ଛୋଟ ବ୍ୟବସାୟୀ, ତାଲିକାଭୁକ୍ତ ବୃତ୍ତିଜୀବୀ ଓ 10 ପର୍ଯ୍ୟନ୍ତ ମାଲ ଗାଡ଼ିର ମାଲିକ ହିସାବ ଖାତା ରଖିବା ବଦଳରେ ନିଜ ପ୍ରାପ୍ତିର ଏକ ନିର୍ଦ୍ଦିଷ୍ଟ ଅଂଶ ଉପରେ ଟିକସ "
         "ଦେଇପାରନ୍ତି। ଆପଣଙ୍କ ପ୍ରାପ୍ତି ଲେଖନ୍ତୁ ଓ ଦେଖନ୍ତୁ ଆଇନ କେତେ ଲାଭ ଧରେ, ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଟିକସ କେତେ, ଏବଂ "
         "ପ୍ରକୃତ ଲାଭ ଘୋଷଣା କଲେ କମ୍ ଟିକସ ଲାଗିବ କି।",
    small=f"ଜଣେ ବ୍ୟକ୍ତି (individual) ପାଇଁ, ଟିକସ ବର୍ଷ {Y} ର ପ୍ରାପ୍ତି ସହ। ବ୍ୟବସାୟ କ୍ଷତି ଦରମାରୁ କମାଯାଇନାହିଁ। " + SHORT,
    secs=[("ଅନୁମାନିତ ଟିକସ କିପରି କାମ କରେ", [
        "ହିସାବ ଖାତାରୁ ଲାଭ ବାହାର କରିବା ବଦଳରେ ଆପଣ ପ୍ରାପ୍ତିର ଏକ ନିର୍ଦ୍ଦିଷ୍ଟ ଅଂଶ ଲାଭ ଭାବେ ଘୋଷଣା କରନ୍ତି: ବ୍ୟବସାୟରେ 6% ବା 8%, ବୃତ୍ତିରେ 50%, "
        "ବା ପ୍ରତ୍ୟେକ ମାଲ ଗାଡ଼ି ପାଇଁ ପ୍ରତି ମାସ ଏକ ନିର୍ଦ୍ଦିଷ୍ଟ ରାଶି। ଖର୍ଚ୍ଚ ଓ ଅବମୂଲ୍ୟନ (depreciation) ଆଗରୁ ଧରାଯାଇଛି।",
        "ବ୍ୟବସାୟ: ବ୍ୟାଙ୍କ, UPI ବା କାର୍ଡରେ ଆସିଥିବା ରାଶିର 6% ଓ ବାକି (ନଗଦ)ର 8%। ସୀମା ₹2 କୋଟି, ବା ₹3 କୋଟି ଯଦି ନଗଦ 5% ବା କମ୍ ହୁଏ।",
        "ବୃତ୍ତି (ଡାକ୍ତର, ଓକିଲ, ଇଞ୍ଜିନିୟର, ସ୍ଥପତି, ଆକାଉଣ୍ଟାଣ୍ଟ ଇତ୍ୟାଦି): ପ୍ରାପ୍ତିର 50%। ସୀମା ₹50 ଲକ୍ଷ, ବା ₹75 ଲକ୍ଷ ଯଦି ନଗଦ 5% ବା କମ୍ ହୁଏ।",
        "ମାଲ ଗାଡ଼ି: 12,000 କିଲୋରୁ ଭାରୀ ଗାଡ଼ି ପାଇଁ ପ୍ରତି ଟନ ପ୍ରତି ମାସ ₹1,000, ବାକି ପ୍ରତ୍ୟେକ ଗାଡ଼ି ପାଇଁ ପ୍ରତି ମାସ ₹7,500। ବର୍ଷରେ କେବେ ବି 10 ରୁ ଅଧିକ ନ ହେବା ଦରକାର।",
        "ଏହି ଲାଭ ଆପଣଙ୍କ ଦରମା ଓ ଅନ୍ୟ ଆୟରେ ଯୋଡ଼ି ସ୍ଲାବ୍ ହାରରେ ଟିକସଯୋଗ୍ୟ। ଆୟକର ଅଧିନିୟମ, 2025 ରେ ତିନୋଟି ଯୋଜନା ଏବେ ଧାରା 58 ରେ।"]),
          ("ମନେରଖନ୍ତୁ", [
        "ବ୍ୟବସାୟ ବା ବୃତ୍ତିରେ ଅନୁମାନିତ ଟିକସ ଥିବା ଲୋକେ ପୂରା ଅଗ୍ରିମ ଟିକସ 15 ମାର୍ଚ୍ଚ 2027 ସୁଦ୍ଧା ଥରକେ ଦେଇପାରନ୍ତି; ମାଲ ଗାଡ଼ି ଥିବା ଲୋକେ ଚାରି କିସ୍ତିରେ ଦିଅନ୍ତି।",
        "ଧରାଯାଇଥିବା ଲାଭଠାରୁ କମ୍ ଘୋଷଣା କଲେ ଓ ମୋଟ ଆୟ ମୂଳ ଛାଡ଼ ସୀମାଠାରୁ ଅଧିକ ହେଲେ, ହିସାବ ଖାତା ଓ ଟିକସ ଅଡିଟ୍ (tax audit) ଜରୁରୀ (ଧାରା 58(3))।",
        "ବ୍ୟବସାୟ ଆୟ ସହ ଆପଣ ନୂଆ ବ୍ୟବସ୍ଥାରେ ରହନ୍ତି, ଯେପର୍ଯ୍ୟନ୍ତ ସମୟରେ ଦାଖଲ ରିଟର୍ନରେ ପୁରୁଣା ନ ବାଛନ୍ତି; ନୂଆକୁ ଫେରିବା କେବଳ ଥରେ ହୋଇପାରେ।",
        "ଅଣବାସିନ୍ଦା (non-resident) ବ୍ୟବସାୟ ଓ ବୃତ୍ତି ଯୋଜନା ନେଇପାରିବେ ନାହିଁ; LLP ଓ କମ୍ପାନୀ ବି ନୁହେଁ।"])])

W = {
    # presumptive: pieces of the result sentences
    "a presumptive profit": "ଧରାଯାଇଥିବା ଲାଭ", "your actual profit": "ଆପଣଙ୍କ ପ୍ରକୃତ ଲାଭ",
    "not change your tax": "ଆପଣଙ୍କ ଟିକସ ବଦଳିବ ନାହିଁ", "5% or less": "5% ବା କମ୍", "more than 5%": "5% ରୁ ଅଧିକ",
    "business": "ବ୍ୟବସାୟ", "profession": "ବୃତ୍ତି", "goods vehicles": "ମାଲ ଗାଡ଼ି", ", salary": ", ଦରମା", ", other income": ", ଅନ୍ୟ ଆୟ",
}

E = {
    # shared by the three pages
    "Tax with cess": "ସେସ୍ (cess) ସହ ଟିକସ", "new regime": "ନୂଆ ବ୍ୟବସ୍ଥା", "old regime": "ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Step": "ପାଦ", "How": "କିପରି", "Share": "ଅଂଶ", "All of it": "ପୂରା", "Advance tax": "ଅଗ୍ରିମ ଟିକସ",
    # presumptive-tax-calculator: the form (tools/business_tax.py)
    "Your work": "ଆପଣଙ୍କ କାମ", "What you do": "ଆପଣ କ’ଣ କରନ୍ତି",
    "Profession: doctors, lawyers, engineers, architects, accountants, technical consultants, interior decorators, IT professionals, film artists, company secretaries":
        "ବୃତ୍ତି: ଡାକ୍ତର, ଓକିଲ, ଇଞ୍ଜିନିୟର, ସ୍ଥପତି, ଆକାଉଣ୍ଟାଣ୍ଟ, ବୈଷୟିକ ପରାମର୍ଶଦାତା, ଇଣ୍ଟେରିୟର ଡେକୋରେଟର, IT ବୃତ୍ତିଜୀବୀ, ଫିଲ୍ମ କଳାକାର, କମ୍ପାନୀ ସଚିବ",
    "Business": "ବ୍ୟବସାୟ", "Profession": "ବୃତ୍ତି", "Vehicles": "ମାଲ ଗାଡ଼ି",
    "Receipts for tax year 2026-27": "ଟିକସ ବର୍ଷ 2026-27 ର ପ୍ରାପ୍ତି",
    "Received by bank, UPI or card": "ବ୍ୟାଙ୍କ, UPI ବା କାର୍ଡରେ ମିଳିଥିବା",
    "Bank transfers, UPI, cards and account-payee cheques, received in the year or by the return’s due date":
        "ବ୍ୟାଙ୍କ ଟ୍ରାନ୍ସଫର, UPI, କାର୍ଡ ଓ ଆକାଉଣ୍ଟ-ପେୟୀ ଚେକ୍, ଯାହା ବର୍ଷରେ ବା ରିଟର୍ନର ଶେଷ ତାରିଖ ସୁଦ୍ଧା ମିଳିଲା",
    "Received in cash": "ନଗଦ ମିଳିଥିବା",
    "Cash, and cheques or drafts that aren’t account payee": "ନଗଦ, ଓ ଏପରି ଚେକ୍ ବା ଡ୍ରାଫ୍ଟ ଯାହା ଆକାଉଣ୍ଟ-ପେୟୀ ନୁହେଁ",
    "Your goods vehicles": "ଆପଣଙ୍କ ମାଲ ଗାଡ଼ି",
    "Trucks, tempos and other goods carriages you own, hire out or lease. Not taxis or buses.":
        "ଟ୍ରକ, ଟେମ୍ପୋ ଓ ଅନ୍ୟ ମାଲ ଗାଡ଼ି ଯାହା ଆପଣଙ୍କର, ବା ଯାହା ଆପଣ ଭଡ଼ା ବା ଲିଜରେ ଦିଅନ୍ତି। ଟ୍ୟାକ୍ସି ବା ବସ୍ ନୁହେଁ।",
    "Vehicle": "ଗାଡ଼ି", "Type": "ପ୍ରକାର", "Weight": "ଓଜନ", "Profit taken": "ଧରାଯାଇଥିବା ଲାଭ",
    "Gross vehicle weight on the registration certificate": "ପଞ୍ଜୀକରଣ ପ୍ରମାଣପତ୍ର (RC) ରେ ଲେଖାଥିବା ମୋଟ ଯାନ ଓଜନ",
    "Over 12,000 kg": "12,000 କିଲୋରୁ ଅଧିକ", "12,000 kg or less": "12,000 କିଲୋ ବା କମ୍",
    "Gross vehicle weight in tonnes": "ମୋଟ ଯାନ ଓଜନ, ଟନରେ",
    "Heavy vehicles only, for example 16.2": "କେବଳ ଭାରୀ ଗାଡ଼ି ପାଇଁ, ଯେପରି 16.2",
    "Months you owned it in 2026-27": "2026-27 ରେ କେତେ ମାସ ଏହା ଆପଣଙ୍କର ଥିଲା",
    "A part of a month counts as a whole month": "ମାସର କିଛି ଅଂଶ ବି ପୂରା ମାସ ଗଣାଯାଏ",
    "Add a vehicle": "ଗାଡ଼ି ଯୋଡ଼ନ୍ତୁ",
    "Your actual profit": "ଆପଣଙ୍କ ପ୍ରକୃତ ଲାଭ",
    "Profit from your books, if you keep them": "ଆପଣଙ୍କ ହିସାବ ଖାତାରୁ ଲାଭ, ଯଦି ଆପଣ ରଖନ୍ତି",
    "Receipts less real business expenses. A loss is a negative number. Leave blank if you don’t know":
        "ପ୍ରାପ୍ତି ବିୟୋଗ ପ୍ରକୃତ ବ୍ୟବସାୟ ଖର୍ଚ୍ଚ। କ୍ଷତି ମାଇନସରେ ଲେଖନ୍ତୁ। ଜଣା ନଥିଲେ ଖାଲି ଛାଡ଼ନ୍ତୁ",
    "Your other income, deductions and tax paid": "ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ, କଟାଣ ଓ ଦେଇଥିବା ଟିକସ",
    "Salary for the year": "ବର୍ଷର ଦରମା",
    "Gross salary, before the standard deduction": "ମୋଟ ଦରମା, ମାନକ କଟାଣ ପୂର୍ବରୁ",
    "Interest, rent after its 30% deduction, and the rest": "ସୁଧ, 30% କଟାଣ ପରେ ଭଡ଼ା, ଓ ବାକି",
    "Deductions, old regime only": "କଟାଣ, କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "80C, 80D and the rest": "80C, 80D ଓ ବାକି",
    "80C, 80D and the rest (now sections 123 to 154)": "80C, 80D ଓ ବାକି (ଏବେ ଧାରା 123 ରୁ 154)",  # R62 section numbers: add-only
    "TDS and advance tax already paid": "ଆଗରୁ ଦେଇଥିବା TDS ଓ ଅଗ୍ରିମ ଟିକସ",
    "From your AIS or Form 26AS": "ଆପଣଙ୍କ AIS ବା Form 26AS ରୁ",
    "Do you need a tax audit?": "ଆପଣଙ୍କୁ ଟିକସ ଅଡିଟ୍ (tax audit) ଦରକାର କି?",
    # presumptive-tax-calculator: results (static/t/biz-presumptive.js, t/biz-common.js)
    "Add each goods vehicle: its type, its weight and the months you owned it in 2026-27.":
        "ପ୍ରତ୍ୟେକ ମାଲ ଗାଡ଼ି ଯୋଡ଼ନ୍ତୁ: ତାହାର ପ୍ରକାର, ତାହାର ଓଜନ ଓ 2026-27 ରେ କେତେ ମାସ ତାହା ଆପଣଙ୍କର ଥିଲା।",
    "Enter your turnover for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ର ଆପଣଙ୍କ ଟର୍ନଓଭର ଲେଖନ୍ତୁ: ବ୍ୟାଙ୍କ, UPI ବା କାର୍ଡରେ କେତେ ଆସିଲା, ଓ ନଗଦ କେତେ।",
    "Enter your fees for 2026-27: what came in by bank, UPI or card, and in cash.":
        "2026-27 ର ଆପଣଙ୍କ ଫି ଲେଖନ୍ତୁ: ବ୍ୟାଙ୍କ, UPI ବା କାର୍ଡରେ କେତେ ଆସିଲା, ଓ ନଗଦ କେତେ।",
    "Limit for presumptive tax": "ଅନୁମାନିତ ଟିକସ: ସୀମା", "Presumptive profit": "ଧରାଯାଇଥିବା ଲାଭ", "No turnover limit for goods vehicles": "ମାଲ ଗାଡ଼ି ପାଇଁ ଟର୍ନଓଭରର କୌଣସି ସୀମା ନାହିଁ",
    "Up to 12 tonnes": "12 ଟନ ପର୍ଯ୍ୟନ୍ତ", "Up to 10 vehicles at any time.": "କୌଣସି ବି ସମୟରେ 10 ଗାଡ଼ି ପର୍ଯ୍ୟନ୍ତ।",
    "Not a heavy vehicle.": "ଭାରୀ ଗାଡ଼ି ନୁହେଁ।",
    "A vehicle of 12 tonnes or less gross weight is taken at ₹7,500 a month, so that is what is used.":
        "12 ଟନ ବା କମ୍ ମୋଟ ଓଜନର ଗାଡ଼ି ପ୍ରତି ମାସ ₹7,500 ରେ ଧରାଯାଏ, ତେଣୁ ସେହିଟି ନିଆଯାଇଛି।",
    "A year has 12 months, so months above 12 are left out.": "ବର୍ଷରେ 12 ମାସ ଥାଏ, ତେଣୁ 12 ରୁ ଅଧିକ ମାସ ଛାଡ଼ିଦିଆଯାଇଛି।",
    "Turnover": "ଟର୍ନଓଭର", "Gross receipts": "ମୋଟ ପ୍ରାପ୍ତି",
    "6% of what came in by bank, UPI or card": "ବ୍ୟାଙ୍କ, UPI ବା କାର୍ଡରେ ଆସିଥିବା ରାଶିର 6%",
    "8% of what came in cash": "ନଗଦ ଆସିଥିବା ରାଶିର 8%", "The two added together": "ଦୁଇଟିର ଯୋଗ",
    "Presumptive tax isn’t open to you": "ଅନୁମାନିତ ଟିକସ (presumptive tax) ଆପଣଙ୍କ ପାଇଁ ଉପଲବ୍ଧ ନୁହେଁ",
    "The schemes for a business or profession are for residents only; non-residents pay tax on actual profit from books.":
        "ବ୍ୟବସାୟ ବା ବୃତ୍ତି ଯୋଜନା କେବଳ ବାସିନ୍ଦାଙ୍କ ପାଇଁ; ଅଣବାସିନ୍ଦା ହିସାବ ଖାତାର ପ୍ରକୃତ ଲାଭ ଉପରେ ଟିକସ ଦିଅନ୍ତି।",
    "Keep books instead.": "ଏହା ବଦଳରେ ହିସାବ ଖାତା ରଖନ୍ତୁ।",
    "Your profit is what your accounts show. Check with a CA whether you also need a tax audit.":
        "ଆପଣଙ୍କ ଲାଭ ସେତିକି ଯେତିକି ଆପଣଙ୍କ ଖାତା ଦେଖାଏ। କୌଣସି CA ଙ୍କୁ ପଚାରନ୍ତୁ ଆପଣଙ୍କୁ ଟିକସ ଅଡିଟ୍ (tax audit) ବି ଦରକାର କି।",
    "Your profit is what your accounts show. A tax audit is needed if your turnover is over ₹1 crore, or ₹10 crore when cash receipts and payments are each 5% or less: check with the tax audit checker.":
        "ଆପଣଙ୍କ ଲାଭ ସେତିକି ଯେତିକି ଆପଣଙ୍କ ଖାତା ଦେଖାଏ। ଟର୍ନଓଭର ₹1 କୋଟିରୁ ଅଧିକ ହେଲେ ଟିକସ ଅଡିଟ୍ (tax audit) ଜରୁରୀ, ବା ₹10 କୋଟିରୁ ଅଧିକ, "
        "ଯଦି ନଗଦ ପ୍ରାପ୍ତି ଓ ନଗଦ ପୈଠ ଦୁଇଟି 5% ବା କମ୍ ହୁଏ: ଟିକସ ଅଡିଟ୍ ଯାଞ୍ଚରେ ଦେଖନ୍ତୁ।",
    "Your profit is what your accounts show, and with receipts over ₹50 lakh you need a tax audit.":
        "ଆପଣଙ୍କ ଲାଭ ସେତିକି ଯେତିକି ଆପଣଙ୍କ ଖାତା ଦେଖାଏ, ଏବଂ ₹50 ଲକ୍ଷରୁ ଅଧିକ ପ୍ରାପ୍ତିରେ ଟିକସ ଅଡିଟ୍ (tax audit) ଜରୁରୀ।",
    "Enter your actual profit to see the tax on it.": "ତାହା ଉପରେ ଟିକସ ଦେଖିବା ପାଇଁ ଆପଣଙ୍କ ପ୍ରକୃତ ଲାଭ ଲେଖନ୍ତୁ।",
    "TDS and advance tax paid": "ଦେଇଥିବା TDS ଓ ଅଗ୍ରିମ ଟିକସ", "Advance tax still to pay": "ଏବେ ଦେବା ବାକି ଅଗ୍ରିମ ଟିକସ",
    "Tax still to pay, no advance tax needed": "ଦେବା ବାକି ଟିକସ, ଅଗ୍ରିମ ଟିକସର ଦରକାର ନାହିଁ",
    "Less TDS and advance tax paid": "ବିୟୋଗ: ଦେଇଥିବା TDS ଓ ଅଗ୍ରିମ ଟିକସ",
    "Advance tax to pay": "ଦେବାକୁ ଥିବା ଅଗ୍ରିମ ଟିକସ", "Left to pay with your return": "ରିଟର୍ନ ସହ ଦେବା ବାକି",
    "Was due by 15 March 2027 on presumptive tax; a shortfall can cost interest": "ଅନୁମାନିତ ଟିକସରେ ଏହା 15 ମାର୍ଚ୍ଚ 2027 ସୁଦ୍ଧା ଦେୟ ଥିଲା; ନିଅଣ୍ଟ ଉପରେ ସୁଧ ଲାଗିପାରେ",
    "All by 15 March 2027 on presumptive tax": "ଅନୁମାନିତ ଟିକସରେ ପୂରା 15 ମାର୍ଚ୍ଚ 2027 ସୁଦ୍ଧା",
    "15%, 45%, 75% and 100% by 15 June, September, December and March": "15 ଜୁନ, ସେପ୍ଟେମ୍ବର, ଡିସେମ୍ବର ଓ ମାର୍ଚ୍ଚ ସୁଦ୍ଧା 15%, 45%, 75% ଓ 100%",
    "Under ₹10,000, so no advance tax": "₹10,000 ରୁ କମ୍, ତେଣୁ ଅଗ୍ରିମ ଟିକସ ନାହିଁ",
    "TDS is more than the tax": "TDS ଟିକସଠାରୁ ଅଧିକ",
    "The old regime costs less.": "ପୁରୁଣା ବ୍ୟବସ୍ଥା ଶସ୍ତା।",
    "With business income you are in the new regime unless you choose the old regime in a return filed by its due date (Form 10-IEA under the old rules; the choice is now made in the return itself), and you can come back to the new regime only once.":
        "ବ୍ୟବସାୟ ଆୟ ସହ ଆପଣ ନୂଆ ବ୍ୟବସ୍ଥାରେ ରହନ୍ତି, ଯେପର୍ଯ୍ୟନ୍ତ ଶେଷ ତାରିଖ ସୁଦ୍ଧା ଦାଖଲ ରିଟର୍ନରେ ପୁରୁଣା ବ୍ୟବସ୍ଥା ନ ବାଛନ୍ତି (ପୁରୁଣା ନିୟମରେ Form 10-IEA; "
        "ଏବେ ଏହି ପସନ୍ଦ ରିଟର୍ନରେ ହିଁ ହୁଏ), ଏବଂ ନୂଆ ବ୍ୟବସ୍ଥାକୁ ଆପଣ କେବଳ ଥରେ ଫେରିପାରିବେ।",
    "Advance tax paid late costs 1% interest; after 31 March it runs at 1% a month until you pay.":
        "ଡେରିରେ ଦେଇଥିବା ଅଗ୍ରିମ ଟିକସରେ 1% ସୁଧ ଲାଗେ; 31 ମାର୍ଚ୍ଚ ପରେ ପୈଠ ହେବା ପର୍ଯ୍ୟନ୍ତ ପ୍ରତି ମାସ 1% ଲାଗେ।",
}

P = [
    # presumptive-tax-calculator: goods vehicles
    (r"^Vehicle (\d+)$", "ଗାଡ଼ି $1"),
    (r"^Vehicle (\d+), heavy$", "ଗାଡ଼ି $1, ଭାରୀ"),
    (r"^Vehicle (\d+), heavy, ([\d.]+) tonnes$", "ଗାଡ଼ି $1, ଭାରୀ, $2 ଟନ"),
    (r"^Vehicle (\d+), not heavy$", "ଗାଡ଼ି $1, ଭାରୀ ନୁହେଁ"),
    (r"^([\d.]+) tonnes$", "$1 ଟନ"),
    (r"^₹1,000 × ([\d.]+) tonnes × (\d+) (months?)$", "₹1,000 × $1 ଟନ × $2 $3"),
    (r"^₹7,500 × (\d+) (months?)$", "₹7,500 × $1 $2"),
    (r"^Enter the months you owned vehicle (\d+) in (\d{4}-\d{2})\.$", "ଗାଡ଼ି $1 $2 ରେ କେତେ ମାସ ଆପଣଙ୍କର ଥିଲା, ତାହା ଲେଖନ୍ତୁ।"),
    (r"^Enter the gross vehicle weight of vehicle (\d+) in tonnes\.$", "ଗାଡ଼ି $1 ର ମୋଟ ଯାନ ଓଜନ ଟନରେ ଲେଖନ୍ତୁ।"),
    (r"^The scheme is only for those who own 10 or fewer at every point in the year\. These (\d+) vehicles are fine if you never had more than 10 together\.$",
     "ଏହି ଯୋଜନା କେବଳ ସେମାନଙ୍କ ପାଇଁ ଯାହାଙ୍କ ପାଖରେ ବର୍ଷର ସବୁ ସମୟରେ 10 ବା କମ୍ ଗାଡ଼ି ଥାଏ। ଏହି $1 ଗାଡ଼ି ଠିକ୍ ଅଛି, ଯଦି ଏକାସାଙ୍ଗରେ କେବେ 10 ରୁ ଅଧିକ ନଥିଲା।"),
    (r"^(.+\.) (A year has 12 months, so months above 12 are left out\.)$", "$1 $2"),
    (r"^You listed (\d+) goods vehicles\. The scheme is only for those who own 10 or fewer at any time in the year, so it isn’t open if you had more than 10 together\.$",
     "ଆପଣ $1 ମାଲ ଗାଡ଼ି ଲେଖିଲେ। ଏହି ଯୋଜନା କେବଳ ସେମାନଙ୍କ ପାଇଁ ଯାହାଙ୍କ ପାଖରେ ବର୍ଷର କୌଣସି ବି ସମୟରେ 10 ବା କମ୍ ଗାଡ଼ି ଥାଏ, ତେଣୁ ଏକାସାଙ୍ଗରେ 10 ରୁ ଅଧିକ ଥିଲେ ଏହା ଉପଲବ୍ଧ ନୁହେଁ।"),
    # presumptive-tax-calculator: business and profession
    (r"^Cash is ([\d.]+%) of it, (5% or less|more than 5%), so the limit is " + _RS + r"$", "ଏଥିରେ ନଗଦ $1, $2, ତେଣୁ ସୀମା $3"),
    (r"^(\d+%) × " + A + r"$", "$1 × $2"),
    (r"^50% of " + A + r"$", "$1 ର 50%"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit\.$", "ଆପଣଙ୍କ ଟର୍ନଓଭର $1, ଯାହା $2 ସୀମାଠାରୁ ଅଧିକ।"),
    (r"^Your turnover of (.+?) is over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ଆପଣଙ୍କ ଟର୍ନଓଭର $1, ଯାହା $2 ସୀମାଠାରୁ ଅଧିକ; ଏହି ସୀମା ଲାଗୁ କାରଣ 5% ରୁ ଅଧିକ ରାଶି ନଗଦରେ ଆସିଲା।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit\.$", "ଆପଣଙ୍କ ପ୍ରାପ୍ତି $1, ଯାହା $2 ସୀମାଠାରୁ ଅଧିକ।"),
    (r"^Your receipts of (.+?) are over the " + _RS + r" limit, which applies because more than 5% came in cash\.$",
     "ଆପଣଙ୍କ ପ୍ରାପ୍ତି $1, ଯାହା $2 ସୀମାଠାରୁ ଅଧିକ; ଏହି ସୀମା ଲାଗୁ କାରଣ 5% ରୁ ଅଧିକ ରାଶି ନଗଦରେ ଆସିଲା।"),
    (r"^Presumptive tax isn’t open to me for (\d{4}-\d{2})\.$", "$1 ପାଇଁ ଅନୁମାନିତ ଟିକସ (presumptive tax) ମୋ ପାଇଁ ଉପଲବ୍ଧ ନୁହେଁ।"),
    (r"^Your tax: <em>" + A + r"</em>$", "ଆପଣଙ୍କ ଟିକସ: <em>$1</em>"),
    (r"^Your tax: " + A + r"$", "ଆପଣଙ୍କ ଟିକସ: $1"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", in the (new|old) regime, which costs " + A + r" less than the (new|old) regime\.$",
     "$2 ଉପରେ $1, $3 ବ୍ୟବସ୍ଥାରେ, ଯାହା $5 ବ୍ୟବସ୍ଥାଠାରୁ $4 କମ୍।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r", the same in both regimes\.$", "$2 ଉପରେ $1, ଦୁଇ ବ୍ୟବସ୍ଥାରେ ସମାନ।"),
    (r"^On (a presumptive profit|your actual profit) of " + A + r"\. No tax in either regime\.$", "$2 ଉପରେ $1। କୌଣସି ବ୍ୟବସ୍ଥାରେ ଟିକସ ନାହିଁ।"),
    (r"^Tax, (new|old) regime$", "ଟିକସ, $1 ବ୍ୟବସ୍ଥା"),
    (r"^Tax in the (new|old) regime$", "$1 ବ୍ୟବସ୍ଥାରେ ଟିକସ"),
    (r"^Your (business|profession|goods vehicles) profit(, salary|)(, other income|) at slab rates$", "ଆପଣଙ୍କ $1 ଲାଭ$2$3, ସ୍ଲାବ୍ ହାରରେ"),
    (r"^Your books show less: " + A + r"\.$", "ଆପଣଙ୍କ ଖାତା କମ୍ ଦେଖାଏ: $1।"),
    (r"^cut your tax by " + A + r"$", "ଆପଣଙ୍କ ଟିକସ $1 କମିଯିବ"),
    (r"^you would have to keep books and get a tax audit, since your total income of " + A + r" is above the " + A
     + r" basic exemption \(section 58\(3\)\)$",
     "ଆପଣଙ୍କୁ ହିସାବ ଖାତା ରଖିବାକୁ ହେବ ଓ ଟିକସ ଅଡିଟ୍ (tax audit) କରାଇବାକୁ ହେବ, କାରଣ ଆପଣଙ୍କ ମୋଟ ଆୟ $1, ଯାହା $2 ମୂଳ ଛାଡ଼ ସୀମାଠାରୁ ଅଧିକ (ଧାରା 58(3))"),
    (r"^you would have to keep books; no audit, since your total income stays within the " + A + r" basic exemption$",
     "ଆପଣଙ୍କୁ ହିସାବ ଖାତା ରଖିବାକୁ ହେବ; ଅଡିଟ୍ ନୁହେଁ, କାରଣ ଆପଣଙ୍କ ମୋଟ ଆୟ $1 ମୂଳ ଛାଡ଼ ସୀମା ଭିତରେ"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\. If you used the scheme in any of the last five years, you also couldn’t use it for the next five\.$",
     "$1 ବଦଳରେ ଏହା ଘୋଷଣା କଲେ $2, କିନ୍ତୁ $3। ଯଦି ଆପଣ ଗତ ପାଞ୍ଚ ବର୍ଷ ମଧ୍ୟରେ କୌଣସି ବର୍ଷ ଏହି ଯୋଜନା ନେଇଥିଲେ, ତେବେ ଆଗାମୀ ପାଞ୍ଚ ବର୍ଷ ବି ଏହା ନେଇପାରିବେ ନାହିଁ।"),
    (r"^Declaring that instead of " + A + r" would (.+?), but (you would have to .+?)\.$", "$1 ବଦଳରେ ଏହା ଘୋଷଣା କଲେ $2, କିନ୍ତୁ $3।"),
    (r"^Your books show more: " + A + r"\.$", "ଆପଣଙ୍କ ଖାତା ଅଧିକ ଦେଖାଏ: $1।"),
    (r"^The scheme takes " + A + r" as your profit whatever you actually earn; you may declare more if you choose\.$",
     "ଆପଣଙ୍କ ପ୍ରକୃତ ରୋଜଗାର ଯାହା ବି ହେଉ, ଯୋଜନା $1 କୁ ଆପଣଙ୍କ ଲାଭ ଧରେ; ଆପଣ ଚାହିଁଲେ ଅଧିକ ଘୋଷଣା କରିପାରିବେ।"),
    (r"^By (\d{1,2} " + _MON + r" \d{4}): (.+?), " + A + r"$", "$1 ସୁଦ୍ଧା: $2, $3"),
    (r"^By (\d{1,2} " + _MON + r" \d{4})$", "$1 ସୁଦ୍ଧା"),
    (r"^(\d+%) in all$", "ମୋଟ $1"),
    (r"^by (\d{1,2} " + _MON + r" \d{4})$", "$1 ସୁଦ୍ଧା"),
    (r"^late: the due date has passed, and a late return is possible until (\d{1,2} " + _MON + r" \d{4}), with a fee of ₹1,000, or ₹5,000 if your income is over ₹5 lakh$",
     "ଡେରି: ଶେଷ ତାରିଖ ବିତିଯାଇଛି, ଏବଂ ଡେରି ରିଟର୍ନ $1 ସୁଦ୍ଧା ଦାଖଲ କରାଯାଇପାରେ, ₹1,000 ଫି ସହ, ବା ଆୟ ₹5 ଲକ୍ଷରୁ ଅଧିକ ହେଲେ ₹5,000 ସହ"),
    (r"^No books or audit needed, as long as you declare at least " + A + r"\. (File ITR-4 \(Sugam\) .+)$",
     "ହିସାବ ଖାତା ବା ଅଡିଟ୍ ଦରକାର ନାହିଁ, ଯଦି ଆପଣ ଅତିକମ୍ $1 ଘୋଷଣା କରନ୍ତି। $2"),
    (r"^No books or audit needed\. (File ITR-4 \(Sugam\) .+)$", "ହିସାବ ଖାତା ବା ଅଡିଟ୍ ଦରକାର ନାହିଁ। $1"),
    # the ITR-4 sentence (biz-presumptive.js, biz-freelancer.js)
    (r"^File ITR-4 \(Sugam\) if your total income is up to " + _RS + r" and you have no short-term capital gains, no more than two house properties "
     + r"and no farming income over " + A + r" \(the " + _LNK + r"ITR form finder(</a>) checks the other bars\); otherwise ITR-3, (.+)\.$",
     "ଯଦି ଆପଣଙ୍କ ମୋଟ ଆୟ $1 ପର୍ଯ୍ୟନ୍ତ, କୌଣସି ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜିଗତ ଲାଭ ନାହିଁ, ଦୁଇରୁ ଅଧିକ ଘର ନାହିଁ ଏବଂ କୃଷି ଆୟ $2 ରୁ ଅଧିକ ନୁହେଁ, "
     "ତେବେ ITR-4 (ସୁଗମ) ଭରନ୍ତୁ (ବାକି ସର୍ତ୍ତ $3ITR ଫର୍ମ ଖୋଜକ$4 ଯାଞ୍ଚ କରେ); ନଚେତ୍ ITR-3, $5।"),
    (r"^Turnover over ₹20 lakh: check whether you need GST registration with the " + _LNK + r"GST registration checker(</a>)\.$",
     "₹20 ଲକ୍ଷରୁ ଅଧିକ ଟର୍ନଓଭର: $1GST ପଞ୍ଜୀକରଣ ଯାଞ୍ଚ$2 ରେ ଦେଖନ୍ତୁ ଆପଣଙ୍କୁ GST ପଞ୍ଜୀକରଣ ଦରକାର କି।"),
    (r"^Turnover over ₹10 lakh: in Manipur, Mizoram, Nagaland and Tripura a business supplying services needs GST registration from ₹10 lakh; check with the "
     + _LNK + r"GST registration checker(</a>)\.$",
     "₹10 ଲକ୍ଷରୁ ଅଧିକ ଟର୍ନଓଭର: ମଣିପୁର, ମିଜୋରାମ, ନାଗାଲାଣ୍ଡ ଓ ତ୍ରିପୁରାରେ ସେବା ଦେଉଥିବା ବ୍ୟବସାୟକୁ ₹10 ଲକ୍ଷରୁ GST ପଞ୍ଜୀକରଣ ଦରକାର; $1GST ପଞ୍ଜୀକରଣ ଯାଞ୍ଚ$2 ରେ ଦେଖନ୍ତୁ।"),
    (r"^My presumptive profit for (\d{4}-\d{2}) is " + A + r"\. My income tax: " + A + r" in the (new|old) regime\.$",
     "$1 ପାଇଁ ମୋ ଧରାଯାଇଥିବା ଲାଭ $2। ମୋ ଆୟକର: $4 ବ୍ୟବସ୍ଥାରେ $3।"),
    (r"^My income tax: " + A + r" in the (new|old) regime\.$", "ମୋ ଆୟକର: $2 ବ୍ୟବସ୍ଥାରେ $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "A shop, trading, a workshop, a food stall or contract work: choose Business. Your own trucks or tempos: choose Vehicles.":
        "ଦୋକାନ, କାରବାର, ୱାର୍କସପ୍, ଖାଦ୍ୟ ଦୋକାନ ବା ଠିକା କାମ: ବ୍ୟବସାୟ ବାଛନ୍ତୁ। ଆପଣଙ୍କ ନିଜ ଟ୍ରକ ବା ଟେମ୍ପୋ: ମାଲ ଗାଡ଼ି ବାଛନ୍ତୁ।",
})
