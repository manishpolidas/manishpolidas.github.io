"""Odia page or/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="ଭଡ଼ା ଆୟ ଉପରେ ଟିକସ କାଲକୁଲେଟର",
    title=f"ଭଡ଼ା ଆୟ ଉପରେ ଟିକସ କାଲକୁଲେଟର: 30% କଟାଣ, ସୁଧ, TDS, ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ଭଡ଼ାରେ ଦେଇଥିବା ଘରର ଭଡ଼ା ଓ ଖର୍ଚ୍ଚ ଲେଖନ୍ତୁ: ଘରୁ ଆୟ ବା କ୍ଷତି, 30% କଟାଣ, ସମ୍ପତ୍ତି କର, ଋଣ ସୁଧ, ଭଡ଼ାଟିଆଙ୍କ TDS ଓ ଦୁଇ ବ୍ୟବସ୍ଥାରେ ଟିକସ।",
    blurb="ଭଡ଼ାରେ ଦେଇଥିବା ଘରର ଟିକସ: 30% କଟାଣ, ସମ୍ପତ୍ତି କର, ଋଣ ସୁଧ, କ୍ଷତି, ସହ-ମାଲିକ ଓ TDS, ଦୁଇ ବ୍ୟବସ୍ଥାରେ।",
    h1="ଭଡ଼ା ଆୟ ଉପରେ ଟିକସ କାଲକୁଲେଟର",
    lede="ଭଡ଼ାରେ ଦେଇଥିବା ଘରର ଭଡ଼ା ଓ ସେଥିରେ ଆପଣଙ୍କ ଖର୍ଚ୍ଚ ଲେଖନ୍ତୁ। ଆପଣ ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ବା କ୍ଷତି ପାଇବେ, କ୍ଷତିର କେତେ ଅଂଶ ଏବେ କାମରେ ଆସେ, "
         "ଆପଣଙ୍କ ଭଡ଼ାଟିଆ କେତେ TDS କାଟିପାରନ୍ତି, ଏବଂ ପୁରୁଣା ଓ ନୂଆ ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଟିକସ।",
    small="ଭଡ଼ାକୁ ଗୃହ ସମ୍ପତ୍ତି ଆୟ ଧରାଯାଇଛି। ଧରାଯାଇଛି ଯେ ଘରଟି ଆବାସିକ, ପୂରା ଟିକସ ବର୍ଷ ଭଡ଼ାରେ ରହିଲା ଯଦି ଆପଣ କମ୍ ମାସ ନ ଲେଖନ୍ତି, ଘରଟି ଆପଣଙ୍କର, "
          "ଏବଂ 2% ବା 10% TDS ଭଡ଼ାଟିଆଙ୍କ ପ୍ରକାର ଉପରେ ନିର୍ଭର କରେ। ବିଦେଶରେ ଦେଇଥିବା ସୁଧ, ଘରର ବ୍ୟବସାୟିକ ବ୍ୟବହାର ଓ ଜିନିଷ ରୂପରେ ଭଡ଼ା ସାମିଲ ନାହିଁ। " + SHORT,
    secs=[("ଏହା କିପରି କାମ କରେ", [
        "ବାର୍ଷିକ ମୂଲ୍ୟ (annual value): ଘର ଯେତେ ଭଡ଼ା ଆଣିପାରେ ଓ ଆପଣଙ୍କୁ ଯେତେ ଭଡ଼ା ମିଳେ, ସେଥିମଧ୍ୟରୁ ଯାହା ଅଧିକ। ବର୍ଷର କିଛି ଅଂଶ ଘର ଖାଲି ରହିଲା "
        "ଏବଂ ଭଡ଼ା ମିଳିପାରୁଥିବାଠାରୁ କମ୍ ରହିଲା, ତେବେ ଯେଉଁ ଭଡ଼ା ମିଳିଲା ସେହିଟି।",
        "ସମ୍ପତ୍ତି କର ବିୟୋଗ: ବର୍ଷରେ ଆପଣ ଦେଇଥିବା ପୌର କର କମେ। ଭଡ଼ାଟିଆ ଦେଇଥିବା କର ନୁହେଁ।",
        "30% ବିୟୋଗ: ବାକି ଅଂଶର 30%, ମରାମତି ଓ ରକ୍ଷଣାବେକ୍ଷଣ ପାଇଁ। କୌଣସି ବିଲ୍ ଦରକାର ନାହିଁ।",
        "ସୁଧ ବିୟୋଗ: ଘର ଋଣର ପୂରା ସୁଧ, କୌଣସି ସୀମା ନାହିଁ। ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ପୂର୍ବର ସୁଧ ପାଞ୍ଚ ଭାଗରେ ଆସେ।",
        "ବାକି ଉପରେ ଟିକସ: ଲାଭ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟରେ ଯୋଡ଼ାଯାଏ। କ୍ଷତି ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ₹2 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ କମେ, ନୂଆରେ ଆଦୌ ନୁହେଁ।"]),
          ("ମନେରଖନ୍ତୁ", [
        "30% ରେ ହିଁ ମରାମତି, ଭଡ଼ା ଆଦାୟ ଓ ରକ୍ଷଣାବେକ୍ଷଣର ସମସ୍ତ ଖର୍ଚ୍ଚ ସାମିଲ; ମରାମତି ଅଲଗା କମାନ୍ତୁ ନାହିଁ।",
        "TDS କଟିଥିଲେ ବି ପୂରା ଭଡ଼ା ଦେଖାନ୍ତୁ, ତା’ପରେ Form 26AS ରୁ TDS ର କ୍ରେଡିଟ୍ ନିଅନ୍ତୁ।",
        "ବ୍ୟକ୍ତି ବା HUF ଭଡ଼ାଟିଆ ଭଡ଼ା ମାସକୁ ₹50,000 ରୁ ଅଧିକ ହେଲେ 2% କାଟନ୍ତି; କମ୍ପାନୀ ବା ଫର୍ମ କୋଠା ପାଇଁ 10% (ଧାରା 393)।",
        "ନୂଆ ବ୍ୟବସ୍ଥାରେ ଭଡ଼ା ଘରର କ୍ଷତି ଆପଣଙ୍କ ଦରମା ଟିକସ କମାଏ ନାହିଁ ଓ ସବୁଦିନ ପାଇଁ ଚାଲିଯାଏ। କ୍ଷତି ବଡ଼ ହେଲେ ଦୁଇ ବ୍ୟବସ୍ଥାର ତୁଳନା କରନ୍ତୁ।",
        "ସହ-ମାଲିକମାନେ ନିଜ ନିଜ ଅଂଶ ଦେଖାନ୍ତି, ଯଦି ଡିଡରେ ଅଂଶ ଲେଖାଥାଏ ଓ ପ୍ରତ୍ୟେକ ନିଜ ଟଙ୍କାରୁ ଦେଇଥାନ୍ତି।"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "ଭଡ଼ା", "Rent you get each month": "ପ୍ରତି ମାସ ମିଳୁଥିବା ଭଡ଼ା", "From your tenant, before any TDS they cut": "ଭଡ଼ାଟିଆଙ୍କଠାରୁ, ସେ କାଟିଥିବା TDS ପୂର୍ବରୁ",
    "Months the home was let out": "କେତେ ମାସ ଘର ଭଡ଼ାରେ ରହିଲା",
    "Blank means all 12. Fewer means it stood empty for part of the year": "ଖାଲି ଅର୍ଥ ପୂରା 12। କମ୍ ଅର୍ଥ ବର୍ଷର କିଛି ଅଂଶ ଘର ଖାଲି ରହିଲା",
    "Rent it could fetch each month": "ପ୍ରତି ମାସ ଏହା କେତେ ଭଡ଼ା ଆଣିପାରେ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "କେବଳ ଯଦି ଏହା ଆପଣ ପାଉଥିବା ଭଡ଼ାଠାରୁ ଅଧିକ, ଯେପରି ବଜାରଠାରୁ କମ୍ ଭଡ଼ା। ଖାଲି: ଯେଉଁ ଭଡ଼ା ମିଳେ",
    "Rent you could not recover this year": "ଏ ବର୍ଷ ଯେଉଁ ଭଡ଼ା ଆଦାୟ ହୋଇପାରିଲା ନାହିଁ",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "ଯେଉଁ ଭଡ଼ା ଭଡ଼ାଟିଆ କେବେ ଦେଲେ ନାହିଁ ଓ ଆପଣ ଆଦାୟ କରିବାକୁ ଚେଷ୍ଟା କଲେ। ସର୍ତ୍ତ ଇଂରାଜୀ ପୃଷ୍ଠାରେ ଅଛି",
    "Your share of the home, %": "ଘରେ ଆପଣଙ୍କ ଅଂଶ, %",
    "Co-owners each report their own share. Blank means you own all of it": "ପ୍ରତ୍ୟେକ ସହ-ମାଲିକ ନିଜ ଅଂଶ ଦେଖାନ୍ତି। ଖାଲି ଅର୍ଥ ପୂରା ଘର ଆପଣଙ୍କର",
    "What you pay": "ଆପଣ କ’ଣ ଦିଅନ୍ତି", "Property tax you paid this year": "ଏ ବର୍ଷ ଆପଣ ଦେଇଥିବା ସମ୍ପତ୍ତି କର",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "ପୌରସଂସ୍ଥାକୁ ଏହି ଟିକସ ବର୍ଷରେ ଆପଣ ଦେଇଥିବା କର, ତାହା ଯେଉଁ ବର୍ଷର ହେଉ",
    "Home-loan interest for the year": "ବର୍ଷର ଗୃହ ଋଣ ସୁଧ",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "ପୂରା ଘରର; ଆପଣଙ୍କ ଅଂଶ ଆପେ ଆପେ ବାହାରେ। ଭଡ଼ା ଘରରେ କୌଣସି ସୀମା ନାହିଁ",
    "Interest paid before the home was finished": "ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ପୂର୍ବରୁ ଦେଇଥିବା ସୁଧ",
    "Home finished this year: part 1 of 5": "ଘର ଏ ବର୍ଷ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା: 5 ରୁ ଭାଗ 1", "Finished last year: part 2 of 5": "ଗତ ବର୍ଷ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା: 5 ରୁ ଭାଗ 2",
    "Finished 2 years ago: part 3 of 5": "2 ବର୍ଷ ଆଗରୁ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା: 5 ରୁ ଭାଗ 3", "Finished 3 years ago: part 4 of 5": "3 ବର୍ଷ ଆଗରୁ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା: 5 ରୁ ଭାଗ 4",
    "Finished 4 years ago: part 5 of 5": "4 ବର୍ଷ ଆଗରୁ ସମ୍ପୂର୍ଣ୍ଣ ହେଲା: 5 ରୁ ଭାଗ 5",
    "It is claimed in five equal parts from the year the home is finished": "ଏହା ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ବର୍ଷରୁ ପାଞ୍ଚ ସମାନ ଭାଗରେ କମେ",
    "Total interest paid before it was finished": "ସମ୍ପୂର୍ଣ୍ଣ ହେବା ପୂର୍ବରୁ ଦେଇଥିବା ମୋଟ ସୁଧ", "All of it, from your lender’s certificates": "ପୂରା, ଆପଣଙ୍କ ଋଣଦାତାଙ୍କ ପ୍ରମାଣପତ୍ରରୁ",
    "House property loss brought forward": "ଆଗକୁ ଆଣାଯାଇଥିବା ଗୃହ ସମ୍ପତ୍ତି କ୍ଷତି",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "ଗତ ଟିକସ ବର୍ଷରୁ, 8 ବର୍ଷ ପଛ ପର୍ଯ୍ୟନ୍ତ; ପ୍ରଥମେ ଏ ବର୍ଷର ଭଡ଼ାରୁ କମେ",
    "Your tenant": "ଆପଣଙ୍କ ଭଡ଼ାଟିଆ", "Who pays you rent": "ଆପଣଙ୍କୁ ଭଡ଼ା କିଏ ଦିଅନ୍ତି", "An individual or HUF": "କୌଣସି ବ୍ୟକ୍ତି ବା HUF",
    "A company, firm or audited business": "କୌଣସି କମ୍ପାନୀ, ଫର୍ମ ବା ଅଡିଟ୍ ଥିବା ବ୍ୟବସାୟ", "Decides the TDS rate, if any": "ଏଥିରୁ ହିଁ TDS ହାର ସ୍ଥିର ହୁଏ, ଯଦି ଲାଗେ",
    "Your other income, to work out the tax": "ଟିକସ ହିସାବ ପାଇଁ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ", "Other income a year": "ବର୍ଷର ଅନ୍ୟ ଆୟ",
    "Old-regime deductions": "ପୁରୁଣା ବ୍ୟବସ୍ଥାର କଟାଣ",
    "80C, 80D, NPS and the rest, for the old regime only": "80C, 80D, NPS ଓ ବାକି, କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥା ପାଇଁ",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C, 80D, NPS ଓ ବାକି (ଏବେ ଧାରା 123 ରୁ 154), କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥା ପାଇଁ",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ପ୍ରତି ମାସ ମିଳୁଥିବା ଭଡ଼ା ଲେଖନ୍ତୁ।",
    "Your share should be more than 0% and at most 100%.": "ଆପଣଙ୍କ ଅଂଶ 0% ରୁ ଅଧିକ ଓ ସର୍ବାଧିକ 100% ହେବା ଦରକାର।",
    "Months let out should be between 0 and 12.": "ଭଡ଼ା ମାସ 0 ରୁ 12 ମଧ୍ୟରେ ହେବା ଦରକାର।",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "ଘରୁ ଆପଣଙ୍କ ଆୟ ଦେଖିବା ପାଇଁ ମିଳୁଥିବା ମାସିକ ଭଡ଼ା, ବା ଆପଣ ଦେଇଥିବା ସୁଧ ଓ ସମ୍ପତ୍ତି କର ଲେଖନ୍ତୁ।",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "ଯେଉଁ ଭଡ଼ା ଆଦାୟ ହେଲା ନାହିଁ ତାହା ଭଡ଼ା ମାସର ଭଡ଼ାଠାରୁ ଅଧିକ। ଦୁଇଟି ଅଙ୍କ ଯାଞ୍ଚ କରନ୍ତୁ।",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "ନୂଆ ବ୍ୟବସ୍ଥାରେ କ୍ଷତି ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ କମାଇପାରେ ନାହିଁ, ତେଣୁ ସେଠାରେ ଆପଣଙ୍କ ଟିକସ ବଦଳେ ନାହିଁ।",
    "Vacancy relief.": "ଖାଲି ରହିବାର ରିଲିଫ୍।", "The annual value is the higher figure.": "ବାର୍ଷିକ ମୂଲ୍ୟ ବଡ଼ ଅଙ୍କ।",
    "Your tenant should cut tax.": "ଆପଣଙ୍କ ଭଡ଼ାଟିଆ ଟିକସ କାଟିବା ଉଚିତ।",
    "Annual value": "ବାର୍ଷିକ ମୂଲ୍ୟ (annual value)", "Annual value, your share": "ବାର୍ଷିକ ମୂଲ୍ୟ, ଆପଣଙ୍କ ଅଂଶ",
    "Less property tax you paid": "ବିୟୋଗ: ଆପଣ ଦେଇଥିବା ସମ୍ପତ୍ତି କର", "Less 30% standard deduction": "ବିୟୋଗ: 30% ମାନକ କଟାଣ",
    "Less home-loan interest": "ବିୟୋଗ: ଗୃହ ଋଣ ସୁଧ", "Less loss brought forward": "ବିୟୋଗ: ଆଗକୁ ଆଣାଯାଇଥିବା କ୍ଷତି",
    "Loss from house property": "ଗୃହ ସମ୍ପତ୍ତିରୁ କ୍ଷତି", "Income or loss from house property": "ଗୃହ ସମ୍ପତ୍ତିରୁ ଆୟ ବା କ୍ଷତି",
    "Carried forward, old regime": "ଆଗକୁ ନିଆଗଲା, ପୁରୁଣା ବ୍ୟବସ୍ଥା",
    "Earlier loss still to carry forward": "ପୂର୍ବର କ୍ଷତି ଯାହା ଏବେ ଆଗକୁ ଯିବ", "New regime tax": "ନୂଆ ବ୍ୟବସ୍ଥାର ଟିକସ",
    "TDS your tenant may cut": "ଭଡ଼ାଟିଆ ଯେଉଁ TDS କାଟିପାରନ୍ତି",
    "Rent for the year": "ବର୍ଷର ଭଡ଼ା", "Less rent you couldn’t recover": "ବିୟୋଗ: ଯେଉଁ ଭଡ଼ା ଆଦାୟ ହେଲା ନାହିଁ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ଛାଡ଼ିଦିଆଗଲା, ଯଦି ଭଡ଼ାଟିଆ ଦେଲେ ନାହିଁ ଓ ଆପଣ ନିୟମରେ କୁହାଯାଇଥିବା ପଦକ୍ଷେପ ନେଲେ",
    "Rent it could fetch": "ଏହା କେତେ ଭଡ଼ା ଆଣିପାରେ",
    "Empty part of the year and the rent is lower, so the rent received": "ବର୍ଷର କିଛି ଅଂଶ ଖାଲି ରହିଲା ଓ ଭଡ଼ା କମ୍, ତେଣୁ ମିଳିଥିବା ଭଡ଼ା",
    "The higher of the rent it could fetch and the rent received": "ଯେତେ ଭଡ଼ା ଆଣିପାରେ ଓ ଯାହା ମିଳିଲା, ସେଥିମଧ୍ୟରୁ ଅଧିକ",
    "Your share": "ଆପଣଙ୍କ ଅଂଶ", "Less property tax paid": "ବିୟୋଗ: ଦେଇଥିବା ସମ୍ପତ୍ତି କର",
    "Tax you paid to the local body in the year": "ବର୍ଷରେ ସ୍ଥାନୀୟ ସଂସ୍ଥାକୁ ଆପଣ ଦେଇଥିବା କର",
    "Tax you paid to the local body in the year, your share": "ବର୍ଷରେ ସ୍ଥାନୀୟ ସଂସ୍ଥାକୁ ଆପଣ ଦେଇଥିବା କର, ଆପଣଙ୍କ ଅଂଶ",
    "Net annual value": "ନିଟ୍ ବାର୍ଷିକ ମୂଲ୍ୟ", "Less 30%": "ବିୟୋଗ: 30%", "A flat allowance for repairs; no bills needed": "ମରାମତିର ସିଧା ଛାଡ଼; କୌଣସି ବିଲ୍ ଦରକାର ନାହିଁ",
    "Less interest": "ବିୟୋଗ: ସୁଧ", "In full for a let-out home": "ଭଡ଼ା ଘରରେ ପୂରା", "In full for a let-out home, your share": "ଭଡ଼ା ଘରରେ ପୂରା, ଆପଣଙ୍କ ଅଂଶ",
    "Less pre-construction interest": "ବିୟୋଗ: ନିର୍ମାଣ ପୂର୍ବର ସୁଧ",
    "Set off against house property income only": "କେବଳ ଗୃହ ସମ୍ପତ୍ତି ଆୟରୁ କମେ", "A minus sign is a loss": "ମାଇନସର ଅର୍ଥ କ୍ଷତି",
    "Set off this year, old regime": "ଏ ବର୍ଷ କମିଲା, ପୁରୁଣା ବ୍ୟବସ୍ଥା", "Up to ₹2 lakh against other income (section 109)": "ଅନ୍ୟ ଆୟରୁ ₹2 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ (ଧାରା 109)",
    "Carried forward": "ଆଗକୁ ନିଆଗଲା", "Up to 8 years, against house property income (section 110)": "8 ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ, ଗୃହ ସମ୍ପତ୍ତି ଆୟରୁ (ଧାରା 110)",
    "Old regime tax without the house": "ଘର ବିନା ପୁରୁଣା ବ୍ୟବସ୍ଥାର ଟିକସ", "New regime tax without the house": "ଘର ବିନା ନୂଆ ବ୍ୟବସ୍ଥାର ଟିକସ",
    "A loss can’t reduce other income": "କ୍ଷତି ଅନ୍ୟ ଆୟ କମାଇପାରେ ନାହିଁ",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "ଆପଣଙ୍କ ଦୋକାନ ବା ଅଫିସର ଭଡ଼ା ବି ଗୃହ ସମ୍ପତ୍ତି ଆୟ, ଯେପର୍ଯ୍ୟନ୍ତ ଆପଣ ସେଠାରେ ନିଜେ ବ୍ୟବସାୟ ନ ଚଳାନ୍ତି।",
    "To use the old regime a salaried person must file by the due date.":
        "ପୁରୁଣା ବ୍ୟବସ୍ଥା ନେବା ପାଇଁ ଦରମାଭୋଗୀଙ୍କୁ ଶେଷ ତାରିଖ ସୁଦ୍ଧା ରିଟର୍ନ ଦାଖଲ କରିବାକୁ ହେବ।",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "ପ୍ରତ୍ୟେକ ସହ-ମାଲିକ ନିଜ ଅଂଶ ଦେଖାନ୍ତି, ଯଦି ଡିଡରେ ଅଂଶ ଲେଖାଥାଏ ଓ ପ୍ରତ୍ୟେକ ନିଜ ଟଙ୍କାରୁ ଦେଇଥାନ୍ତି।",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS ଆଗରୁ ଦିଆଯାଇଥିବା ଟିକସ: ଏହା ଆପଣଙ୍କ ଟିକସରେ କ୍ରେଡିଟ୍ ହୁଏ ଓ Form 26AS ଏବଂ ଆପଣଙ୍କ AIS ରେ ଦେଖାଯାଏ। ଏହା ପୂରା ଭଡ଼ା ଉପରେ କଟେ, ତେଣୁ ସହ-ମାଲିକଙ୍କ ମଧ୍ୟରେ ବଣ୍ଟାଯାଏ।",
    "Old regime": "ପୁରୁଣା ବ୍ୟବସ୍ଥା", "New regime": "ନୂଆ ବ୍ୟବସ୍ଥା", "House saves": "ଘରୁ ସଞ୍ଚୟ", "House adds": "ଘରୁ ବଢ଼ିଲା",
    "Loss set off": "କମାଯାଇଥିବା କ୍ଷତି", "Loss used": "କାମରେ ଆସିଥିବା କ୍ଷତି",
    "Item": "ବିବରଣୀ", "Amount": "ରାଶି", "Property tax": "ସମ୍ପତ୍ତି କର", "30% deduction": "30% କଟାଣ", "Annual value (your share)": "ବାର୍ଷିକ ମୂଲ୍ୟ (ଆପଣଙ୍କ ଅଂଶ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "ଏହି ଘରୁ ଆପଣଙ୍କ ଆୟ: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "ଏହି ଘରୁ ଆପଣଙ୍କ କ୍ଷତି: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "ଏହି ଘରରେ କିଛି ଟିକସଯୋଗ୍ୟ ନାହିଁ: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "ଏହା କେତେ ଟିକସ ଯୋଡ଼େ, ଦେଖିବା ପାଇଁ ଆପଣଙ୍କ ଦରମା ବା ଅନ୍ୟ ଆୟ ଲେଖନ୍ତୁ। 30% କଟାଣ ଓ ସୁଧ ପରେ ଘରୁ $1।"),
    (r"^a loss of " + A + r"$", "$1 କ୍ଷତି"),
    (r"^income of " + A + r"$", "$1 ଆୟ"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଏହା ଆପଣଙ୍କ ଟିକସ $1 କମାଏ, କାରଣ କ୍ଷତିର ₹2 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟରୁ କମେ।"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଏହା ଆପଣଙ୍କ ଟିକସ କମାଏ ନାହିଁ, ଯାହା କ୍ଷତି ସହ ବା ବିନା $1।"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "ଏହା ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ଟିକସରେ $1 ଓ ନୂଆରେ $2 ଯୋଡ଼େ।"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "$2 ବ୍ୟବସ୍ଥାରେ ଆପଣ ମୋଟ $1 ଦିଅନ୍ତି$3।"),
    (r"^, " + A + r" less than in the other$", ", ଅନ୍ୟଟିଠାରୁ $1 କମ୍"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 କ୍ଷତି।</b> ପୁରୁଣା ବ୍ୟବସ୍ଥା: ଏ ବର୍ଷ $2 ଆପଣଙ୍କ ଅନ୍ୟ ଆୟରୁ କମେ$3। ନୂଆ ବ୍ୟବସ୍ଥା: ଏହାର କିଛି ବି ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ କମାଇପାରେ ନାହିଁ, ଏବଂ ଅଧିନିୟମ ଏହାକୁ ଶେଷ ବୋଲି ଧରେ, "
     "ତେଣୁ କିଛି ବି ଆଗକୁ ଯିବ ବୋଲି ଧରନ୍ତୁ ନାହିଁ।"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " ଏବଂ $1 8 ବର୍ଷ ଆଗକୁ ଯାଏ, କେବଳ ଗୃହ ସମ୍ପତ୍ତି ଆୟରୁ କମିବା ପାଇଁ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " ଏବଂ $1 8 ବର୍ଷ ଆଗକୁ ଯାଏ, କେବଳ ଗୃହ ସମ୍ପତ୍ତି ଆୟରୁ କମିବା ପାଇଁ"),
    (r"^A loss of " + A + r"\.$", "$1 କ୍ଷତି।"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>ଖାଲି ରହିବାର ରିଲିଫ୍।</b> ଘର $1 ମାସ ଖାଲି ରହିଲା ଓ ଭଡ଼ା ମିଳିପାରୁଥିବାଠାରୁ କମ୍ ରହିଲା, ତେଣୁ ବାର୍ଷିକ ମୂଲ୍ୟ ଆପଣ ପାଇଥିବା $2, ଏହା ରୋଜଗାର କରିପାରୁଥିବା $3 ନୁହେଁ।"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>ବାର୍ଷିକ ମୂଲ୍ୟ ବଡ଼ ଅଙ୍କ।</b> ଘର $1 ଆଣିପାରୁଥିଲା, ଆପଣ ପାଇଥିବା $2 ଠାରୁ ଅଧିକ, ଏବଂ ଖାଲି ରହିବାର ରିଲିଫ୍ ସେତେବେଳେ ହିଁ ମିଳେ ଯେତେବେଳେ ଘର ବର୍ଷର କିଛି ଅଂଶ ଖାଲି ରହିଥାଏ।"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>ଆପଣଙ୍କ ଭଡ଼ାଟିଆ ଟିକସ କାଟିବା ଉଚିତ।</b> ମାସକୁ ₹50,000 ରୁ ଅଧିକ ଭଡ଼ା: $2 ଉପରେ ପାଖାପାଖି $1, ଯାହାର କ୍ରେଡିଟ୍ ଆପଣ ନିଜ ରିଟର୍ନରେ ନିଅନ୍ତି।"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "ମାସକୁ ₹50,000 ରୁ ଅଧିକ ଭଡ଼ା: $2 ଉପରେ ପାଖାପାଖି $1, ଯାହାର କ୍ରେଡିଟ୍ ଆପଣ ନିଜ ରିଟର୍ନରେ ନିଅନ୍ତି।"),
    (r"^Less pre-construction interest, part (\d) of 5$", "ବିୟୋଗ: ନିର୍ମାଣ ପୂର୍ବର ସୁଧ, 5 ରୁ ଭାଗ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 ମାସ"),
    (r"^([\d.]+%) of the annual value$", "ବାର୍ଷିକ ମୂଲ୍ୟର $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2; ଭଡ଼ା ମାସକୁ ₹50,000 ରୁ ଅଧିକ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% କଟାଣ ଓ ସୁଧ ପରେ ଏ ବର୍ଷ ଭଡ଼ା ଘରୁ ମୋ ଆୟ $1।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "କେବଳ ବିଳମ୍ବରେ ରିଟର୍ନ ଦାଖଲ କଲେ ଘରର କ୍ଷତି ବାତିଲ ହୁଏ ନାହିଁ (ଧାରା 121 ରେ ଏହାର ଉଲ୍ଲେଖ ନାହିଁ)। କିନ୍ତୁ ବିଳମ୍ବରେ ଦାଖଲ କରୁଥିବା ଦରମାଭୋଗୀଙ୍କ ଉପରେ ନୂଆ ବ୍ୟବସ୍ଥାରେ ଟିକସ ଲାଗେ, ଯେଉଁଠି ଏହି ପୃଷ୍ଠା କ୍ଷତି ଆଗକୁ ଯାଏ ନାହିଁ ବୋଲି ଧରେ।",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>ଆଗର କ୍ଷତି କେଉଁଠୁ ଆସିଲା ଦେଖନ୍ତୁ।</b> ଆପଣ ନିଜେ ରହୁଥିବା ଘରର ଋଣ ସୁଧରୁ ହୋଇଥିବା କ୍ଷତି ନୂଆ ବ୍ୟବସ୍ଥାରେ କମେ ନାହିଁ (ଧାରା 202(2)(b))। ଆପଣଙ୍କର ସେପରି ହେଲେ, ନୂଆ ବ୍ୟବସ୍ଥାର ଟିକସ ଏଠାରେ ଦେଖାଯାଇଥିବାଠାରୁ ଅଧିକ ହେବ।",
    "Empty months, co-owners or unpaid rent":
        "ଖାଲି ମାସ, ସହ-ମାଲିକ ବା ନମିଳିଥିବା ଭଡ଼ା",
    "Also a rent below the market":
        "ବଜାରଠାରୁ କମ୍ ଭଡ଼ା ମଧ୍ୟ",
    "Earlier interest or loss":
        "ଆଗର ସୁଧ ବା କ୍ଷତି",
    "Before it was finished":
        "ଘର ସମ୍ପୂର୍ଣ୍ଣ ହେବା ପୂର୍ବର",
    "Matters above ₹50,000 a month":
        "ମାସକୁ ₹50,000 ରୁ ଅଧିକ ହେଲେ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "ଆଗର କ୍ଷତି କେଉଁଠୁ ଆସିଲା ଦେଖନ୍ତୁ। ଆପଣ ନିଜେ ରହୁଥିବା ଘରର ଋଣ ସୁଧରୁ ହୋଇଥିବା କ୍ଷତି ନୂଆ ବ୍ୟବସ୍ଥାରେ କମେ ନାହିଁ (ଧାରା 202(2)(b))। ଆପଣଙ୍କର ସେପରି ହେଲେ, ନୂଆ ବ୍ୟବସ୍ଥାର ଟିକସ ଏଠାରେ ଦେଖାଯାଇଥିବାଠାରୁ ଅଧିକ ହେବ।",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>ଅନ୍ୟ ଏକ ବ୍ୟାଖ୍ୟା।</b> ଭଡ଼ା “ଏପରି ଖାଲି ରହିବା ଯୋଗୁଁ” କମ୍ ହେଲେ ଧାରା 21(2) ଏହି ରିଲିଫ୍ ଦିଏ। ଖାଲି ମାସ ନଥିଲେ ମଧ୍ୟ ଆପଣଙ୍କ ଭଡ଼ା $1 ରୁ କମ୍ ହୋଇଥାଆନ୍ତା, ତେଣୁ ଅଧିକାରୀ କହିପାରନ୍ତି ଯେ ଖାଲି ରହିବା କାରଣ ନୁହେଁ, ଏବଂ $2 କୁ ବାର୍ଷିକ ମୂଲ୍ୟ ଧରିପାରନ୍ତି। ଏହି ପୃଷ୍ଠା ଆପଣ ପାଇଥିବା ଭଡ଼ା ନିଏ; $3ଖାଲି ଘର ଓ ନମିଳିଥିବା ଭଡ଼ା ଯାଞ୍ଚ</a> ଦୁଇଟି ଯାକ ଦେଖାଏ।"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "ଅନ୍ୟ ଏକ ବ୍ୟାଖ୍ୟା। ଭଡ଼ା “ଏପରି ଖାଲି ରହିବା ଯୋଗୁଁ” କମ୍ ହେଲେ ଧାରା 21(2) ଏହି ରିଲିଫ୍ ଦିଏ। ଖାଲି ମାସ ନଥିଲେ ମଧ୍ୟ ଆପଣଙ୍କ ଭଡ଼ା $1 ରୁ କମ୍ ହୋଇଥାଆନ୍ତା, ତେଣୁ ଅଧିକାରୀ କହିପାରନ୍ତି ଯେ ଖାଲି ରହିବା କାରଣ ନୁହେଁ, ଏବଂ $2 କୁ ବାର୍ଷିକ ମୂଲ୍ୟ ଧରିପାରନ୍ତି। ଏହି ପୃଷ୍ଠା ଆପଣ ପାଇଥିବା ଭଡ଼ା ନିଏ; ଖାଲି ଘର ଓ ନମିଳିଥିବା ଭଡ଼ା ଯାଞ୍ଚ ଦୁଇଟି ଯାକ ଦେଖାଏ।"),
]
