"""Odia page or/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ "

PAGE = dict(
    name="ଗୃହ ଋଣ (home loan) ଟିକସ କାଲକୁଲେଟର",
    title=f"ଗୃହ ଋଣ ଟିକସ କାଲକୁଲେଟର: ସୁଧ, ମୂଳ ଋଣ, 80EE, 80EEA, ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ଋଣଦାତାଙ୍କ ପ୍ରମାଣପତ୍ରରୁ ସୁଧ ଓ ମୂଳ ଋଣ ଲେଖନ୍ତୁ: ଗୃହ ଋଣରୁ ଦୁଇ ବ୍ୟବସ୍ଥାରେ କେତେ ଟିକସ ବଞ୍ଚେ, ନିଜ ବା ଭଡ଼ା ଘରେ, ଏକା ବା ସହ-ମାଲିକଙ୍କ ସହ।",
    blurb="ଗୃହ ଋଣରୁ ଦୁଇ ବ୍ୟବସ୍ଥାରେ କେତେ ଟିକସ ବଞ୍ଚେ: ସୁଧ, ମୂଳ ଋଣ, ଭଡ଼ା ଘର, ମିଳିତ ଋଣ।",
    h1="ଗୃହ ଋଣ (home loan) ଟିକସ କାଲକୁଲେଟର",
    lede="ଆପଣଙ୍କ ଋଣଦାତାଙ୍କ ପ୍ରମାଣପତ୍ରରୁ ଏ ବର୍ଷର ସୁଧ ଓ ମୂଳ ଋଣ ଲେଖନ୍ତୁ, ଏବଂ ଦେଖନ୍ତୁ ଆପଣଙ୍କ ଗୃହ ଋଣ ପ୍ରତ୍ୟେକ ବ୍ୟବସ୍ଥାରେ କେତେ ଟିକସ ବଞ୍ଚାଏ, "
         "ନିଜେ ରହୁଥିବା ଘର ପାଇଁ ବା ଭଡ଼ାରେ ଦେଇଥିବା ଘର ପାଇଁ, ଏକା ବା କୌଣସି ସହ-ମାଲିକଙ୍କ ସହ।",
    small="ଧରାଯାଇଛି ଯେ ଗୋଟିଏ ଘର ଓ ଗୋଟିଏ ଋଣ ଅଛି, ଆପଣ 60 ରୁ କମ୍ ବୟସର ବାସିନ୍ଦା ଯଦି ଆପଣ ବୟସ ନ ଲେଖନ୍ତି, ଏବଂ ଘରୁ ଅନ୍ୟ କୌଣସି ଆୟ ନାହିଁ। " + SHORT,
    secs=[("ଏହା କିପରି କାମ କରେ", [
        "ନିଜେ ରହୁଥିବା ଘର: ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ବର୍ଷକୁ ₹2 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ସୁଧ ଆପଣଙ୍କ ଆୟରୁ ଗୃହ ସମ୍ପତ୍ତି କ୍ଷତି ଭାବେ କମେ। ଋଣ ମରାମତି ପାଇଁ ହେଲେ, "
        "ବା ଘର ଋଣ ବର୍ଷ ଶେଷରୁ ପାଞ୍ଚ ବର୍ଷ ପରେ ସମ୍ପୂର୍ଣ୍ଣ ହୋଇଥିଲେ, ସୀମା ₹30,000। ନୂଆ ବ୍ୟବସ୍ଥାରେ କିଛି ମିଳେ ନାହିଁ।",
        "ଭଡ଼ାରେ ଦେଇଥିବା ଘର: ଭଡ଼ା ବିୟୋଗ ସମ୍ପତ୍ତି କର, ବିୟୋଗ 30%, ବିୟୋଗ ପୂରା ସୁଧ। ଦୁଇ ବ୍ୟବସ୍ଥାରେ ସୁଧ ଭଡ଼ାରୁ ପୂରା କମେ। କ୍ଷତି ବାକି ରହିଲେ ପୁରୁଣା "
        "ବ୍ୟବସ୍ଥା ତାହାର ₹2 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଦରମାରୁ କମାଏ ଓ ବାକି 8 ବର୍ଷ ଆଗକୁ ନିଏ; ନୂଆ ବ୍ୟବସ୍ଥା ତାହା ଗଣେ ନାହିଁ।",
        "ମୂଳ ଋଣ ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ: ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ 80C ରେ, ଆପଣଙ୍କ EPF, PPF ଓ ବୀମା ସହ ସେହି ₹1.5 ଲକ୍ଷ ଭିତରେ। ଏହି କାଲକୁଲେଟର ମୂଳ ଋଣ ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ବର୍ଷରୁ ଗଣେ।",
        "ଦଖଲ ପୂର୍ବର ସୁଧ: ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ବର୍ଷରୁ ପାଞ୍ଚ ସମାନ ଭାଗରେ କମେ। ନିଜେ ରହୁଥିବା ଘର ପାଇଁ ଏହା ସେହି ₹2 ଲକ୍ଷ ସୀମାରେ।",
        "ମିଳିତ ଋଣ: ପ୍ରତ୍ୟେକ ସହ-ମାଲିକ ଯିଏ ସହ-ଋଣଗ୍ରହୀତା ବି, ସୁଧ ଓ ମୂଳ ଋଣର ନିଜ ଅଂଶ ଦାବି କରନ୍ତି, ନିଜ ₹2 ଲକ୍ଷ ଓ ₹1.5 ଲକ୍ଷ ସୀମା ସହ।"]),
          ("ଆଇନ ଏବେ କେଉଁଠି", [
        "ସୁଧ: 1961 ଅଧିନିୟମର ଧାରା 24(b) ଏବେ ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 22। କ୍ଷତି ସମାୟୋଜନ ଓ ଆଗକୁ ନେବା: ଧାରା 109 ଓ 110।",
        "ନୂଆ ବ୍ୟବସ୍ଥା: ଧାରା 202 (ପୁରୁଣା 115BAC) ନିଜେ ରହୁଥିବା ଘରର ସୁଧ ଓ ଗୃହ ସମ୍ପତ୍ତି କ୍ଷତି ଗଣେ ନାହିଁ।",
        "ମୂଳ ଋଣ ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ: 80C ଏବେ ଧାରା 123। 80EE ଓ 80EEA ଏବେ ଧାରା 130 ଓ 131, ପୂର୍ବ ତାରିଖ ଓ ସୀମା ସହ।"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        ", କାରଣ ଋଣ ମରାମତି ପାଇଁ ବା ଘର ଋଣ ବର୍ଷର ପାଞ୍ଚ ବର୍ଷରୁ ଅଧିକ ପରେ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା",
    ", after 80EE or 80EEA": ", 80EE ବା 80EEA ପରେ", ", inside the same cap": ", ସେହି ସୀମା ଭିତରେ",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "ଆପଣଙ୍କ ଗୃହ ଋଣ", "The home": "ଘର",
    "I live in it, or it’s empty": "ମୁଁ ଏଥିରେ ରହେ, ବା ଏହା ଖାଲି ଅଛି", "It’s let out": "ଏହା ଭଡ଼ାରେ ଦିଆଯାଇଛି",
    "Interest this year": "ଏ ବର୍ଷର ସୁଧ",
    "From your lender’s certificate, for the whole loan": "ଋଣଦାତାଙ୍କ ପ୍ରମାଣପତ୍ରରୁ, ପୂରା ଋଣର",
    "Principal repaid this year": "ଏ ବର୍ଷ ପରିଶୋଧ କରିଥିବା ମୂଳ ଋଣ",
    "Your share of the loan and home, %": "ଋଣ ଓ ଘରେ ଆପଣଙ୍କ ଅଂଶ, %",
    "For a joint loan with a co-owner; blank for 100%": "ସହ-ମାଲିକଙ୍କ ସହ ମିଳିତ ଋଣ ପାଇଁ; 100% ପାଇଁ ଖାଲି ଛାଡ଼ନ୍ତୁ",
    "Rent you receive a year": "ବର୍ଷକୁ ମିଳୁଥିବା ଭଡ଼ା", "Your whole home’s rent": "ପୂରା ଘରର ଭଡ଼ା",
    "Property tax you pay a year": "ବର୍ଷକୁ ଦେଇଥିବା ସମ୍ପତ୍ତି କର",
    "The loan was to": "ଋଣ କାହିଁକି ନେଲେ", "Buy or build": "କିଣିବା ବା ତିଆରି ପାଇଁ", "Repair or renovate": "ମରାମତି ବା ନବୀକରଣ ପାଇଁ",
    "Bought under construction, first-home deductions, stamp duty": "ନିର୍ମାଣାଧୀନ କିଣା, ପ୍ରଥମ ଘରର କଟାଣ, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ",
    "When you got possession": "ଦଖଲ କେବେ ମିଳିଲା", "Or when building was completed": "ବା ନିର୍ମାଣ କେବେ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା",
    "Before April 2022, or none": "ଏପ୍ରିଲ 2022 ପୂର୍ବରୁ, ବା କୌଣସିଟି ନୁହେଁ", "2026-27, this year": "2026-27, ଏହି ବର୍ଷ",
    "Not finished yet": "ଏପର୍ଯ୍ୟନ୍ତ ସମ୍ପୂର୍ଣ୍ଣ ହୋଇନାହିଁ",
    "Interest paid before that year, in total": "ସେହି ବର୍ଷ ପୂର୍ବରୁ ଦେଇଥିବା ସୁଧ, ମୋଟ",
    "Before possession; it comes off in five parts": "ଦଖଲ ପୂର୍ବର; ଏହା ପାଞ୍ଚ ଭାଗରେ କମେ",
    "Finished more than five years after the year you borrowed": "ଋଣ ବର୍ଷର ପାଞ୍ଚ ବର୍ଷରୁ ଅଧିକ ପରେ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା",
    "The limit for a home you live in drops to ₹30,000": "ନିଜେ ରହୁଥିବା ଘରର ସୀମା କମି ₹30,000 ହୋଇଯାଏ",
    "Extra deduction for a first home": "ପ୍ରଥମ ଘର ପାଇଁ ଅତିରିକ୍ତ କଟାଣ",
    "Only if the loan and home meet its conditions": "କେବଳ ଯେତେବେଳେ ଋଣ ଓ ଘର ଏହାର ସର୍ତ୍ତ ପୂରଣ କରେ",
    "No, or not sure": "ନା, ବା ନିଶ୍ଚିତ ନୁହେଁ",
    "80EE: loan sanctioned in 2016-17": "80EE: ଋଣ 2016-17 ରେ ମଞ୍ଜୁର ହେଲା",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: ଋଣ ଏପ୍ରିଲ 2019 ରୁ ମାର୍ଚ୍ଚ 2022 ମଧ୍ୟରେ ମଞ୍ଜୁର ହେଲା",
    "Stamp duty and registration paid this year": "ଏ ବର୍ଷ ଦେଇଥିବା ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ଓ ପଞ୍ଜୀକରଣ",
    "For 80C, in the year you bought": "80C ପାଇଁ, କିଣା ବର୍ଷରେ",
    "Tax-free HRA you claim": "ଆପଣ ଦାବି କରିଥିବା ଟିକସମୁକ୍ତ HRA",
    "Old regime only; work it out with the HRA calculator": "କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥା; HRA କାଲକୁଲେଟରରୁ ବାହାର କରନ୍ତୁ",
    "Interest and the like": "ସୁଧ ଇତ୍ୟାଦି", "Your other old-regime deductions": "ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଆପଣଙ୍କ ଅନ୍ୟ କଟାଣ",
    "Your own EPF a year": "ବର୍ଷକୁ ଆପଣଙ୍କ ନିଜ EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "ଏହା ମୂଳ ଋଣ ସହ 80C ର ₹1.5 ଲକ୍ଷ ସୀମା ଭାଗ କରେ",
    "Other 80C: PPF, ELSS, insurance, school fees": "ଅନ୍ୟ 80C: PPF, ELSS, ବୀମା, ସ୍କୁଲ ଫି",
    "Other deductions: 80D, NPS and the like": "ଅନ୍ୟ କଟାଣ: 80D, NPS ଇତ୍ୟାଦି",
    "Prepay the loan or not?": "ଋଣ ଆଗରୁ ଶୁଝିବେ କି ନାହିଁ?",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "ଆପଣଙ୍କ ଅଂଶ 0% ରୁ ଅଧିକ ଓ ସର୍ବାଧିକ 100% ହେବା ଦରକାର।",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "ଆପଣଙ୍କ ଋଣଦାତାଙ୍କ ପ୍ରମାଣପତ୍ରରୁ ଏ ବର୍ଷ ଦେଇଥିବା ସୁଧ ଓ ମୂଳ ଋଣ ଲେଖନ୍ତୁ।",
    "The property tax is more than the rent. Check the two figures.": "ସମ୍ପତ୍ତି କର ଭଡ଼ାଠାରୁ ଅଧିକ। ଦୁଇଟି ଅଙ୍କ ଯାଞ୍ଚ କରନ୍ତୁ।",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ପର୍ଯ୍ୟନ୍ତ କମାଇବାକୁ କିଛି ନାହିଁ: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ପର୍ଯ୍ୟନ୍ତ କମାଇବାକୁ କିଛି ନାହିଁ: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "ଦଖଲ ପୂର୍ବରୁ ଦେଇଥିବା ସୁଧ ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ବର୍ଷରୁ ପାଞ୍ଚ ସମାନ ଭାଗରେ କମେ, ଏବଂ ଏହି କାଲକୁଲେଟର 80C ପାଇଁ ମୂଳ ଋଣ ବି ସେତେବେଳୁ ଗଣେ।",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ଏଥିରୁ କେତେ ଟିକସ ବଞ୍ଚେ ଓ କେଉଁ ବ୍ୟବସ୍ଥା ଶସ୍ତା, ଦେଖିବା ପାଇଁ ଆପଣଙ୍କ ଦରମା ବା ଅନ୍ୟ ଆୟ ଲେଖନ୍ତୁ।",
    "Keep every interest certificate.": "ସୁଧର ପ୍ରତ୍ୟେକ ପ୍ରମାଣପତ୍ର ସାଇତି ରଖନ୍ତୁ।",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ବର୍ଷ ପୂର୍ବର 31 ମାର୍ଚ୍ଚ ସୁଦ୍ଧା ଦେଇଥିବା ସୁଧ ଯୋଡ଼ନ୍ତୁ; ସେହି ବର୍ଷରୁ ପାଞ୍ଚ ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ପ୍ରତି ବର୍ଷ ଏହାର ପଞ୍ଚମାଂଶ କମେ।",
    "The new regime can’t use the loss.": "ନୂଆ ବ୍ୟବସ୍ଥା କ୍ଷତି ବ୍ୟବହାର କରିପାରେ ନାହିଁ।",
    "The new regime is still cheaper.": "ନୂଆ ବ୍ୟବସ୍ଥା ତଥାପି ଶସ୍ତା।",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "ଆପଣ HRA ବି ଦାବି କରନ୍ତି: ଏହା ସେତେବେଳେ ହିଁ ଚାଲେ ଯେତେବେଳେ ଆପଣ ଭଡ଼ା ଘରେ ରୁହନ୍ତି, ଯେପରି ଆପଣଙ୍କ ନିଜ ଘର ଅନ୍ୟ ସହରରେ ଅଛି ବା ଏବେ ତିଆରି ହେଉଛି।",
    "Your share of the interest": "ସୁଧରେ ଆପଣଙ୍କ ଅଂଶ", "Rent after property tax": "ସମ୍ପତ୍ତି କର ପରେ ଭଡ଼ା",
    "Less 30% for repairs": "ବିୟୋଗ: ମରାମତି ପାଇଁ 30%", "Interest deducted, old regime": "କମାଯାଇଥିବା ସୁଧ, ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Interest above the limit": "ସୀମାଠାରୁ ଅଧିକ ସୁଧ", "Principal and stamp duty in 80C": "80C ରେ ମୂଳ ଋଣ ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ",
    "Income or loss from the house": "ଘରୁ ଆୟ ବା କ୍ଷତି", "Loss carried forward, old regime": "ଆଗକୁ ନିଆଯାଇଥିବା କ୍ଷତି, ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Loss lost in the new regime": "ନୂଆ ବ୍ୟବସ୍ଥାରେ ବେକାର ଯାଇଥିବା କ୍ଷତି", "Old regime tax": "ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଟିକସ",
    "Your co-owner’s share: interest": "ସହ-ମାଲିକଙ୍କ ଅଂଶ: ସୁଧ", "Your co-owner’s share: principal": "ସହ-ମାଲିକଙ୍କ ଅଂଶ: ମୂଳ ଋଣ",
    "Your share": "ଆପଣଙ୍କ ଅଂଶ", "Rent less property tax": "ଭଡ଼ା ବିୟୋଗ ସମ୍ପତ୍ତି କର",
    "Less 30% standard deduction": "ବିୟୋଗ: 30% ମାନକ କଟାଣ", "Whatever you spend on repairs": "ମରାମତିରେ ଆପଣ ଯେତେ ବି ଖର୍ଚ୍ଚ କରନ୍ତୁ",
    "Less interest": "ବିୟୋଗ: ସୁଧ", "In full, in both regimes": "ପୂରା, ଦୁଇ ବ୍ୟବସ୍ଥାରେ", "Interest": "ସୁଧ",
    "Pre-construction interest": "ନିର୍ମାଣ ପୂର୍ବର ସୁଧ", "Income from the house": "ଘରୁ ଆୟ",
    "Loss from the house, old regime": "ଘରୁ କ୍ଷତି, ପୁରୁଣା ବ୍ୟବସ୍ଥା", "Negative is a loss": "ମାଇନସର ଅର୍ଥ କ୍ଷତି",
    "Set off against other income, old regime": "ଅନ୍ୟ ଆୟରୁ ସମାୟୋଜିତ, ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Carried forward, old regime": "ଆଗକୁ ନିଆଗଲା, ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Against house income for up to 8 years": "ଘର ଆୟ ବିପକ୍ଷରେ 8 ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ",
    "80C room left": "80C ରେ ବାକି ସ୍ଥାନ", "Principal and stamp duty used": "ବ୍ୟବହୃତ ମୂଳ ଋଣ ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ",
    "Old regime tax without the loan": "ଋଣ ବିନା ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଟିକସ",
    "New regime tax without the loan": "ଋଣ ବିନା ନୂଆ ବ୍ୟବସ୍ଥାର ଟିକସ", "New regime tax with it": "ଏହା ସହ ନୂଆ ବ୍ୟବସ୍ଥାର ଟିକସ",
    "Interest comes off the rent; a loss isn’t set off": "ସୁଧ ଭଡ଼ାରୁ କମେ; କ୍ଷତି ସମାୟୋଜନ ହୁଏ ନାହିଁ",
    "Nothing for a home you live in": "ନିଜେ ରହୁଥିବା ଘର ପାଇଁ କିଛି ନାହିଁ", "Saved": "ସଞ୍ଚୟ",
    "Cheaper regime without the loan minus cheaper regime with it": "ଋଣ ବିନା ଶସ୍ତା ବ୍ୟବସ୍ଥାର ଟିକସ ବିୟୋଗ ଋଣ ସହ ଶସ୍ତା ବ୍ୟବସ୍ଥାର ଟିକସ",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "ପୁରୁଣା ବ୍ୟବସ୍ଥା ନିଜେ ରହୁଥିବା ଘରର ସୁଧ, ମୂଳ ଋଣ ଓ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ, ଏବଂ 80EE ବା 80EEA ଗଣେ; ନୂଆ ବ୍ୟବସ୍ଥା କେବଳ ଭଡ଼ାରେ ଦେଇଥିବା ଘରର ସୁଧ, ତାହାର ଭଡ଼ା ବିପକ୍ଷରେ, ଗଣେ।",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "ପୁରୁଣା ବ୍ୟବସ୍ଥା ନେବା ପାଇଁ ରିଟର୍ନ ଶେଷ ତାରିଖ ସୁଦ୍ଧା ଦାଖଲ କରିବା ଜରୁରୀ, ଯାହା ଅଧିକାଂଶ ଦରମାଭୋଗୀଙ୍କ ପାଇଁ 31 ଜୁଲାଇ।",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE ପାଇଁ ଋଣ 1 ଏପ୍ରିଲ 2016 ରୁ 31 ମାର୍ଚ୍ଚ 2017 ମଧ୍ୟରେ ମଞ୍ଜୁର ହୋଇଥିବା ଦରକାର, ₹35 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ, ₹50 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଘର ପାଇଁ, ଏବଂ ସେତେବେଳେ ଆପଣଙ୍କ ପାଖରେ ଅନ୍ୟ ଘର ନଥିବା ଦରକାର।",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA ପାଇଁ ଋଣ 1 ଏପ୍ରିଲ 2019 ରୁ 31 ମାର୍ଚ୍ଚ 2022 ମଧ୍ୟରେ ମଞ୍ଜୁର ହୋଇଥିବା ଦରକାର, ₹45 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଷ୍ଟାମ୍ପ ଶୁଳ୍କ ମୂଲ୍ୟର ଘର ପାଇଁ, ସେତେବେଳେ ଅନ୍ୟ ଘର ନଥିବା, ଏବଂ 80EE ରେ କୌଣସି ଦାବି କରିନଥିବା।",
    "Interest deducted": "କମାଯାଇଥିବା ସୁଧ", "Principal in 80C": "80C ରେ ମୂଳ ଋଣ", "80EE or 80EEA": "80EE ବା 80EEA",
    "Saved by the loan": "ଋଣରୁ ସଞ୍ଚୟ", "Loss not used": "ବ୍ୟବହାର ହୋଇନଥିବା କ୍ଷତି", "Principal": "ମୂଳ ଋଣ",
    "Tax without the loan": "ଋଣ ବିନା ଟିକସ", "Tax with the loan": "ଋଣ ସହ ଟିକସ",
    "My home isn’t finished yet, so nothing is deductible this year.": "ମୋ ଘର ଏପର୍ଯ୍ୟନ୍ତ ସମ୍ପୂର୍ଣ୍ଣ ହୋଇନାହିଁ, ତେଣୁ ଏ ବର୍ଷ କିଛି କମାଯାଇପାରିବ ନାହିଁ।",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "ଆପଣ <em>$1</em> କମାଇପାରିବେ"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "ଆପଣ $1 କମାଇପାରିବେ"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "ଆପଣଙ୍କ ଗୃହ ଋଣ ଏ ବର୍ଷ <em>$1</em> ଟିକସ ବଞ୍ଚାଏ"),
    (r"^Your home loan saves " + A + r" in tax this year$", "ଆପଣଙ୍କ ଗୃହ ଋଣ ଏ ବର୍ଷ $1 ଟିକସ ବଞ୍ଚାଏ"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ପୁରୁଣା ବ୍ୟବସ୍ଥା: $1 (ଋଣ ବିନାଠାରୁ $2 କମ୍)। ନୂଆ ବ୍ୟବସ୍ଥା: $3 ($4 କମ୍)। $5 ବ୍ୟବସ୍ଥା $6 ଶସ୍ତା।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "ପୁରୁଣା ବ୍ୟବସ୍ଥା: $1 (ଋଣ ବିନାଠାରୁ $2 କମ୍)। ନୂଆ ବ୍ୟବସ୍ଥା: $3 ($4 କମ୍)। $5 ବ୍ୟବସ୍ଥା ଶସ୍ତା।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "ପୁରୁଣା ବ୍ୟବସ୍ଥା: $1 (ଋଣ ବିନାଠାରୁ $2 କମ୍)। ନୂଆ ବ୍ୟବସ୍ଥା: $3, ଯେଉଁଥିରେ ନିଜେ ରହୁଥିବା ଘରରେ କିଛି ମିଳେ ନାହିଁ। $4 ବ୍ୟବସ୍ଥା $5 ଶସ୍ତା।"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "ପୁରୁଣା ବ୍ୟବସ୍ଥା: $1 (ଋଣ ବିନାଠାରୁ $2 କମ୍)। ନୂଆ ବ୍ୟବସ୍ଥା: $3, ଯେଉଁଥିରେ ନିଜେ ରହୁଥିବା ଘରରେ କିଛି ମିଳେ ନାହିଁ। $4 ବ୍ୟବସ୍ଥା ଶସ୍ତା।"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 ସୁଧ ଉପରେ କୌଣସି କଟାଣ ମିଳେ ନାହିଁ।"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "ନିଜେ ରହୁଥିବା ଘର ପାଇଁ ବର୍ଷକୁ $1 ସୀମା ଅଛି$2$3। ଘର ଭଡ଼ାରେ ଦିଆଯାଇଥିଲେ ସମସ୍ତ ସୁଧ ଭଡ଼ା ବିପକ୍ଷରେ ଗଣାଯାଇଥାନ୍ତା।"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 କ୍ଷତି ଆଗକୁ ଯାଏ।"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "ଗୃହ ସମ୍ପତ୍ତି କ୍ଷତିର କେବଳ ₹2 ଲକ୍ଷ ଏ ବର୍ଷ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟରୁ କମେ; ବାକି ଆଗାମୀ 8 ବର୍ଷରେ ଗୃହ ସମ୍ପତ୍ତି ଆୟରୁ ସମାୟୋଜନ ହୋଇପାରେ। "
     "ନୂଆ ବ୍ୟବସ୍ଥାରେ $1 ର ପୂରା କ୍ଷତି ବେକାର ଯାଏ।"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "ଘରୁ ଆପଣଙ୍କ $1 କ୍ଷତି ନୂଆ ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଦରମା ବା ଅନ୍ୟ ଆୟ କମାଇପାରେ ନାହିଁ, ଏବଂ ଆଗକୁ ବି ନିଆଯାଇପାରେ ନାହିଁ। ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଏହା ପୂରା ଏହି ବର୍ଷ କମେ।"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "ନୂଆ ବ୍ୟବସ୍ଥାରେ ନିଜେ ରହୁଥିବା ଘରରୁ କିଛି ମିଳେ ନାହିଁ, ତଥାପି ଋଣ ସହ ବି ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ $1 ଅଧିକ ଟିକସ ଲାଗେ। "
     "ସୁଧ ଓ ମୂଳ ଋଣ ସେତେବେଳେ ହିଁ ସାହାଯ୍ୟ କରେ ଯେତେବେଳେ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ କଟାଣ ଏହାଠାରୁ ଅଧିକ ହୁଏ।"),
    (r"^Pre-construction interest, part (\d) of 5$", "ନିର୍ମାଣ ପୂର୍ବର ସୁଧ, 5 ରୁ ଭାଗ $1"),
    (r"^(80EEA?) on interest above the limit$", "ସୀମାଠାରୁ ଅଧିକ ସୁଧ ଉପରେ $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "ସୁଧ $2 ଓ ମୂଳ ଋଣ $3 ର $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "ନିଜେ ରହୁଥିବା ଘର ପାଇଁ $1 ପର୍ଯ୍ୟନ୍ତ ସୀମିତ, କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥା"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5, 5 ରୁ ଭାଗ $2$3"),
    (r"^Up to " + _RS + r" a year$", "ବର୍ଷକୁ $1 ପର୍ଯ୍ୟନ୍ତ"),
    (r"^Interest above the limit, up to " + A + r"$", "ସୀମାଠାରୁ ଅଧିକ ସୁଧ, $1 ପର୍ଯ୍ୟନ୍ତ"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 ବିୟୋଗ EPF $2 ଓ ଅନ୍ୟ 80C $3"),
    (r"^" + A + r" paid$", "$1 ଦିଆଯାଇଛି"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "ପ୍ରତ୍ୟେକ ସହ-ମାଲିକ ଯିଏ ଋଣଗ୍ରହୀତା ବି ଓ ନିଜ ଟଙ୍କାରୁ ଦିଅନ୍ତି, ନିଜ ରିଟର୍ନରେ ନିଜ ଅଂଶ ଦାବି କରନ୍ତି, ନିଜ $1 ଓ $2 ସୀମା ସହ।"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "ମୋ ଗୃହ ଋଣ ଏ ବର୍ଷ ମୋର $1 ଟିକସ ବଞ୍ଚାଏ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA, EPF, 80C; ଅନ୍ୟ ଆୟ ଓ ବୟସ ମଧ୍ୟ",
    "Joint loan, or a loan for repairs":
        "ମିଳିତ ଋଣ, ବା ମରାମତି ପାଇଁ ଋଣ",
    "Can lower what you can claim":
        "ଆପଣ ଯେତିକି ଦାବି କରିପାରିବେ ତାହା ଏଥିରେ କମିପାରେ",
})
