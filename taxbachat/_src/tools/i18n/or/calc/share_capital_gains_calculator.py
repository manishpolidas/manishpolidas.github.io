"""Odia page or/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>ଉତ୍ତରାଧିକାର ବା ଉପହାର।</b> ଆପଣଙ୍କ ଖର୍ଚ୍ଚ ସେତିକି ଯାହା ପୂର୍ବ ମାଲିକ ଦେଇଥିଲେ, ଏବଂ ସେମାନେ ରଖିଥିବା ସମୟ ଆପଣଙ୍କର ଗଣାଯାଏ "
           "(ଆୟକର ଅଧିନିୟମ, 2025, ଧାରା 73(1), ସାରଣୀ କ୍ରମ 1; ଧାରା 2(101)(c) ଓ 90(9)-(10); ପୁରୁଣା ଧାରା 49(1) ଓ 2(42A))। "
           "31 ଜାନୁଆରୀ 2018 ନିୟମ ପୂର୍ବ ମାଲିକଙ୍କ କିଣା ତାରିଖରୁ ଲାଗେ।")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Odia page, so the other two go up a level.
_NEXT_HI = ('<b>ଏହା ପରେ କ’ଣ କରିବେ:</b> <a href="../advance-tax-calculator/">ଲାଭ ଉପରେ ଅଗ୍ରିମ ଟିକସ ଲାଗିପାରେ</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">କେଉଁ ITR ଫର୍ମ? (ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ, ବା ₹1.25 ଲକ୍ଷରୁ ଅଧିକ ଦୀର୍ଘକାଳୀନ ଲାଭ ଥିଲେ ସାଧାରଣତଃ ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ବ୍ରୋକରଙ୍କ ଷ୍ଟେଟମେଣ୍ଟ ଅଛି?</a>')

PAGE = dict(
    name="ସେୟାର ପୁଞ୍ଜିଗତ ଲାଭ (capital gains) କାଲକୁଲେଟର",
    title=f"ସେୟାର ପୁଞ୍ଜିଗତ ଲାଭ କାଲକୁଲେଟର: STCG, LTCG, ₹1.25 ଲକ୍ଷ ଛାଡ଼, ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="ବିକ୍ରି ହୋଇଥିବା ସେୟାର ଲେଖନ୍ତୁ: ପ୍ରତ୍ୟେକ ବିକ୍ରିରେ ଲାଭ ବା କ୍ଷତି, ସ୍ୱଳ୍ପକାଳୀନ ବା ଦୀର୍ଘକାଳୀନ, ₹1.25 ଲକ୍ଷ ଟିକସମୁକ୍ତ ସୀମା, 2018 ଖର୍ଚ୍ଚ ନିୟମ "
         "ଏବଂ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଉପରେ ଲାଗୁଥିବା ଟିକସ।",
    blurb="ବିକ୍ରି ହୋଇଥିବା ସେୟାରରେ ଲାଭ ବା କ୍ଷତି, ସ୍ୱଳ୍ପକାଳୀନ ବା ଦୀର୍ଘକାଳୀନ, ₹1.25 ଲକ୍ଷ ଛାଡ଼ ଓ ଟିକସ।",
    h1="ସେୟାର ପୁଞ୍ଜିଗତ ଲାଭ (capital gains) କାଲକୁଲେଟର",
    lede="ଆପଣ ବିକିଥିବା ସେୟାର ଲେଖନ୍ତୁ: କେବେ କିଣିଲେ ଓ କେବେ ବିକିଲେ, କେତୋଟି, ଓ ଦୁଇଟି ଦର। ଆପଣ ପ୍ରତ୍ୟେକ ବିକ୍ରିରେ ଲାଭ ବା କ୍ଷତି ପାଇବେ, ତାହା ସ୍ୱଳ୍ପକାଳୀନ ନା "
         "ଦୀର୍ଘକାଳୀନ, ତାହାର କେତେ ଅଂଶ ଟିକସମୁକ୍ତ, ଏବଂ ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଉପରେ ତାହା ଉପରେ କେତେ ଟିକସ ଲାଗେ।",
    small="ଧରାଯାଇଛି ଯେ ସେୟାର ଭାରତୀୟ ଏକ୍ସଚେଞ୍ଜରେ STT ଦେଇ ବିକ୍ରି ହୋଇଥିଲା, ଆପଣ ସେଗୁଡ଼ିକୁ ନିବେଶକ ଭାବେ ରଖନ୍ତି, ଟ୍ରେଡର ଭାବେ ନୁହେଁ, ଏବଂ ଆପଣଙ୍କ ସମସ୍ତ "
          "ବିକ୍ରି ଗୋଟିଏ ଟିକସ ବର୍ଷରେ। ହାର 23 ଜୁଲାଇ 2024 ରୁ ହୋଇଥିବା ବିକ୍ରି ପାଇଁ। " + SHORT,
    secs=[("ସେୟାର ଉପରେ ଟିକସ କିପରି ହିସାବ ହୁଏ", [
        "ଲାଭ: ବିକ୍ରି ରାଶି, ବିୟୋଗ ବିକ୍ରିର ବ୍ରୋକରେଜ୍ ଓ ଅନ୍ୟ ଶୁଳ୍କ, ବିୟୋଗ ସେୟାରର ଖର୍ଚ୍ଚ (କିଣିବା ଶୁଳ୍କ ସହ)। STT କମେ ନାହିଁ।",
        "କେତେ ମାସ ରଖିଲେ: ତାଲିକାଭୁକ୍ତ (listed) ସେୟାର 12 ମାସରୁ ଅଧିକ ରଖିଲେ ଦୀର୍ଘକାଳୀନ, ତାଲିକାଭୁକ୍ତ ନଥିବା (unlisted) 24 ମାସରୁ ଅଧିକ। "
        "ଅବଧିର ଠିକ୍ ଶେଷ ଦିନର ବିକ୍ରି ଏବେ ବି ସ୍ୱଳ୍ପକାଳୀନ।",
        "2018 ନିୟମ: 1 ଫେବୃଆରୀ 2018 ପୂର୍ବରୁ କିଣିଥିବା ତାଲିକାଭୁକ୍ତ ସେୟାରର ଖର୍ଚ୍ଚ, ଆପଣ ଦେଇଥିବା ଦର ଓ (31 ଜାନୁଆରୀ 2018 ର ଦର ଓ ବିକ୍ରି ଦର ମଧ୍ୟରୁ କମ୍) "
        "ମଧ୍ୟରୁ ଯାହା ଅଧିକ, ତାହା ଧରାଯାଏ।",
        "କ୍ଷତି ସମାୟୋଜନ: ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି ଯେକୌଣସି ଲାଭରୁ କମେ, ଦୀର୍ଘକାଳୀନ କ୍ଷତି କେବଳ ଦୀର୍ଘକାଳୀନ ଲାଭରୁ। ବାକି କ୍ଷତି 8 ବର୍ଷ ଆଗକୁ ଯାଏ, ଯଦି ରିଟର୍ନ ସମୟରେ ଦାଖଲ ହୋଇଥାଏ।",
        "₹1.25 ଲକ୍ଷ ଛାଡ଼: ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ଦୀର୍ଘକାଳୀନ ଲାଭର ପ୍ରଥମ ₹1,25,000 ପ୍ରତି ବର୍ଷ ଟିକସମୁକ୍ତ। ଏହା ବର୍ଷସାରାର ସମସ୍ତ ବିକ୍ରି ଓ ଫଣ୍ଡ ପାଇଁ ଗୋଟିଏ ସୀମା।",
        "ଟିକସ: ତାଲିକାଭୁକ୍ତ ସେୟାରର ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ 20%, ଦୀର୍ଘକାଳୀନ 12.5%। ତାଲିକାଭୁକ୍ତ ନଥିବା ସେୟାରର ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ ଆପଣଙ୍କ ଆୟରେ ଯୋଡ଼ି ସ୍ଲାବ୍ ହାରରେ। "
        "ତା’ପରେ ସରଚାର୍ଜ (surcharge), ଏହି ଲାଭ ଉପରେ 15% ପର୍ଯ୍ୟନ୍ତ ସୀମିତ, ଓ 4% ସେସ୍ (cess)।"]),
          ("ମନେରଖନ୍ତୁ", [
        "₹1.25 ଲକ୍ଷ, 2018 ନିୟମ ଓ ସରଚାର୍ଜର 15% ସୀମା ପୁରୁଣା ଓ ନୂଆ, ଦୁଇ ବ୍ୟବସ୍ଥାରେ ସମାନ। ନୂଆ ବ୍ୟବସ୍ଥାରେ 87A ରିହାତି (rebate) "
        "ଏହି ଲାଭର ଟିକସ କମାଏ ନାହିଁ।",
        "ବାସିନ୍ଦାଙ୍କ ଅନ୍ୟ ଆୟ ମୂଳ ଛାଡ଼ ସୀମାଠାରୁ କମ୍ ହେଲେ, ବାକି ଅଂଶ ପ୍ରଥମେ ଲାଭରୁ କମେ।",
        "ଡିମାଟ ଖାତାର ସେୟାର ସେହି କ୍ରମରେ ବିକ୍ରି ହୋଇଥିବା ଧରାଯାଏ ଯେଉଁ କ୍ରମରେ କିଣାଯାଇଥିଲା (ପ୍ରଥମେ ଆସିଲା, ପ୍ରଥମେ ଗଲା)। ଅନେକ ଦିନ କିଣିଥିଲେ ପ୍ରତ୍ୟେକ ଖେପର ଅଲଗା ଧାଡ଼ି ଲେଖନ୍ତୁ।",
        "ଉତ୍ତରାଧିକାର ବା ଉପହାରରେ ମିଳିଥିବା ସେୟାର: ପୂର୍ବ ମାଲିକଙ୍କ ଖର୍ଚ୍ଚ ଓ ସେମାନେ ରଖିଥିବା ସମୟ ଆପଣଙ୍କର ଗଣାଯାଏ।",
        "ଇଣ୍ଟ୍ରାଡେ ଓ F&O କାରବାର ବ୍ୟବସାୟ ଆୟ, ପୁଞ୍ଜିଗତ ଲାଭ ନୁହେଁ। 2026-27 ରୁ କମ୍ପାନୀର ବାଇବ୍ୟାକ୍ (buyback) ବି ପୁଞ୍ଜିଗତ ଲାଭ: ତାହାକୁ ବାଇବ୍ୟାକ୍ ଦରରେ ବିକ୍ରି ଭଳି ଲେଖନ୍ତୁ।"])])

W = {
    "Jan": "ଜାନୁଆରୀ", "Feb": "ଫେବୃଆରୀ", "Mar": "ମାର୍ଚ୍ଚ", "Apr": "ଏପ୍ରିଲ", "Jun": "ଜୁନ", "Jul": "ଜୁଲାଇ", "Aug": "ଅଗଷ୍ଟ",
    "Sep": "ସେପ୍ଟେମ୍ବର", "Oct": "ଅକ୍ଟୋବର", "Nov": "ନଭେମ୍ବର", "Dec": "ଡିସେମ୍ବର",
    "the purchase date": "କିଣା ତାରିଖ", "the sale date": "ବିକ୍ରି ତାରିଖ", "the quantity": "ସଂଖ୍ୟା",
    "the buy price": "କିଣା ଦର", "the sell price": "ବିକ୍ରି ଦର",
    "long-term, 12.5% over ₹1.25 lakh": "ଦୀର୍ଘକାଳୀନ, ₹1.25 ଲକ୍ଷରୁ ଅଧିକରେ 12.5%", "short-term, 20%": "ସ୍ୱଳ୍ପକାଳୀନ, 20%",
    "long-term, 12.5%": "ଦୀର୍ଘକାଳୀନ, 12.5%", "short-term, slab rate": "ସ୍ୱଳ୍ପକାଳୀନ, ସ୍ଲାବ୍ ହାର",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "ସେୟାର କିପରି ମିଳିଲା",
    "Did you buy the shares you sold, or inherit them?": "ବିକ୍ରି ହୋଇଥିବା ସେୟାର ଆପଣ କିଣିଥିଲେ, ନା ଉତ୍ତରାଧିକାରରେ ମିଳିଥିଲା?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>କିଣିଥିଲେ</b>: ଆପଣଙ୍କ କିଣା ତାରିଖ ଓ ଦର ଲେଖନ୍ତୁ। <b>ଉତ୍ତରାଧିକାର, ଉପହାର ବା ଇଚ୍ଛାପତ୍ରରୁ ମିଳିଥିଲା</b>: ପୂର୍ବ ମାଲିକଙ୍କ କିଣା ତାରିଖ ଓ ଖର୍ଚ୍ଚ ଲେଖନ୍ତୁ, "
        "କାରଣ ସେମାନେ ରଖିଥିବା ସମୟ ଓ ଖର୍ଚ୍ଚ ଆପଣଙ୍କର ଗଣାଯାଏ।",
    "Bought them": "କିଣିଥିଲେ", "Inherited, or got by gift or will": "ଉତ୍ତରାଧିକାର, ଉପହାର ବା ଇଚ୍ଛାପତ୍ରରୁ ମିଳିଥିଲା",
    "Your sales": "ଆପଣଙ୍କ ବିକ୍ରି", "Sale": "ବିକ୍ରି",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "ବିକ୍ରି ହୋଇଥିବା ପ୍ରତ୍ୟେକ କିଣାର ଗୋଟିଏ ଧାଡ଼ି। ଅଲଗା ଅଲଗା ଦିନ କିଣିଥିବା ସେୟାର ବିକିଲେ? ପ୍ରତ୍ୟେକ ଦିନର ଗୋଟିଏ ଧାଡ଼ି ଯୋଡ଼ନ୍ତୁ।",
    "Share name": "ସେୟାରର ନାମ", "Optional, to tell the sales apart": "ବୈକଳ୍ପିକ, ବିକ୍ରିକୁ ଅଲଗା ଚିହ୍ନିବା ପାଇଁ",
    "Kind of share": "ସେୟାରର ପ୍ରକାର", "Listed share, bought and sold on an exchange": "ତାଲିକାଭୁକ୍ତ (listed) ସେୟାର, ଏକ୍ସଚେଞ୍ଜରେ କିଣା ଓ ବିକ୍ରି",
    "Listed share, STT not paid when you bought it": "ତାଲିକାଭୁକ୍ତ ସେୟାର, କିଣିବା ବେଳେ STT ଦିଆଯାଇନଥିଲା", "Unlisted share": "ତାଲିକାଭୁକ୍ତ ନଥିବା (unlisted) ସେୟାର",
    "Bought on": "କିଣିବା ତାରିଖ", "Sold on": "ବିକିବା ତାରିଖ", "Quantity": "ସଂଖ୍ୟା", "Number of shares sold": "ବିକ୍ରି ହୋଇଥିବା ସେୟାର ସଂଖ୍ୟା",
    "Buy price a share": "ପ୍ରତି ସେୟାରର କିଣା ଦର", "₹, without charges. 0 for bonus shares.": "₹, ଶୁଳ୍କ ବିନା। ବୋନସ ସେୟାର ପାଇଁ 0।",
    "Sell price a share": "ପ୍ରତି ସେୟାରର ବିକ୍ରି ଦର", "₹, without charges": "₹, ଶୁଳ୍କ ବିନା",
    "Charges and the 2018 price": "ଶୁଳ୍କ ଓ 2018 ର ଦର",
    "Charges when buying": "କିଣିବା ବେଳର ଶୁଳ୍କ", "Brokerage, stamp duty, GST on them. Leave out STT.": "ବ୍ରୋକରେଜ୍, ଷ୍ଟାମ୍ପ ଶୁଳ୍କ, ସେଥିରେ GST। STT ଯୋଡ଼ନ୍ତୁ ନାହିଁ।",
    "Charges when selling": "ବିକିବା ବେଳର ଶୁଳ୍କ", "Brokerage, DP charges, GST on them. Leave out STT.": "ବ୍ରୋକରେଜ୍, DP ଶୁଳ୍କ, ସେଥିରେ GST। STT ଯୋଡ଼ନ୍ତୁ ନାହିଁ।",
    "Price on 31 January 2018 a share": "31 ଜାନୁଆରୀ 2018 ରେ ପ୍ରତି ସେୟାରର ଦର",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "କେବଳ 1 ଫେବୃଆରୀ 2018 ପୂର୍ବରୁ କିଣିଥିବା ତାଲିକାଭୁକ୍ତ ସେୟାର ପାଇଁ: ସେହି ଦିନର ସବୁଠାରୁ ଉଚ୍ଚ ଦର",
    "Add another sale": "ଆଉ ଗୋଟିଏ ବିକ୍ରି ଯୋଡ଼ନ୍ତୁ",
    "Your income": "ଆପଣଙ୍କ ଆୟ", "Your other taxable income this year": "ଏ ବର୍ଷ ଆପଣଙ୍କ ଅନ୍ୟ ଟିକସଯୋଗ୍ୟ ଆୟ",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "ଦରମା, ସୁଧ, ଭଡ଼ା ଇତ୍ୟାଦି, କଟାଣ ପରେ, ଏହି ଲାଭ ବିନା। ନଥିଲେ 0।",
    "Tax regime": "ଟିକସ ବ୍ୟବସ୍ଥା",     "Where you live for tax": "ଟିକସ ପାଇଁ ଆପଣ କେଉଁଠାର ବାସିନ୍ଦା",
    "The rest of your year": "ଆପଣଙ୍କ ବର୍ଷର ବାକି ଅଂଶ",
    "Other long-term gains on listed shares and equity funds this year": "ଏ ବର୍ଷ ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ଅନ୍ୟ ଦୀର୍ଘକାଳୀନ ଲାଭ",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "ଅନ୍ୟ କେଉଁଠି ବିକ୍ରି ହୋଇଥିବା। ₹1.25 ଲକ୍ଷ ଟିକସମୁକ୍ତ ସୀମା ଏସବୁରେ ବଣ୍ଟା ହୁଏ।",
    "Other short-term gains on listed shares and equity funds this year": "ଏ ବର୍ଷ ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ଅନ୍ୟ ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ",
    "Taxed at 20%": "20% ରେ ଟିକସ",
    "Long-term capital losses brought forward": "ଗତ ବର୍ଷଗୁଡ଼ିକରୁ ଆଗକୁ ଆଣାଯାଇଥିବା ଦୀର୍ଘକାଳୀନ ପୁଞ୍ଜିଗତ କ୍ଷତି",
    "From returns for the last 8 years, filed on time": "ଗତ 8 ବର୍ଷର ସମୟରେ ଦାଖଲ ରିଟର୍ନରୁ",
    "Short-term capital losses brought forward": "ଗତ ବର୍ଷଗୁଡ଼ିକରୁ ଆଗକୁ ଆଣାଯାଇଥିବା ସ୍ୱଳ୍ପକାଳୀନ ପୁଞ୍ଜିଗତ କ୍ଷତି",
    "Can meet any capital gain": "ଯେକୌଣସି ପୁଞ୍ଜିଗତ ଲାଭରୁ କମିପାରେ",
    "Previous owner’s purchase date": "ପୂର୍ବ ମାଲିକଙ୍କ କିଣା ତାରିଖ", "Previous owner’s cost a share": "ପୂର୍ବ ମାଲିକଙ୍କ ପ୍ରତି ସେୟାର ଖର୍ଚ୍ଚ",
    "Previous owner’s charges when buying": "ପୂର୍ବ ମାଲିକଙ୍କ କିଣିବା ବେଳର ଶୁଳ୍କ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "ଲାଭ ଓ ଟିକସ ଦେଖିବା ପାଇଁ ଗୋଟିଏ ବିକ୍ରି ଯୋଡ଼ନ୍ତୁ।",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ଗୋଟିଏ ବିକ୍ରି ଯୋଡ଼ନ୍ତୁ: କିଣିବା ଓ ବିକିବା ତାରିଖ, ସଂଖ୍ୟା ଓ ଦୁଇଟି ଦର।",
    "No tax": "କୌଣସି ଟିକସ ନାହିଁ", "<em>No tax</em> on these sales": "ଏହି ବିକ୍ରିରେ <em>କୌଣସି ଟିକସ ନାହିଁ</em>",
    "Losses cancel the gains.": "କ୍ଷତି ଲାଭକୁ ସମାନ କରିଦେଲା।",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "ଏହି ଲାଭ ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ଦୀର୍ଘକାଳୀନ ଲାଭ, ବର୍ଷର ₹1.25 ଲକ୍ଷ ଭିତରେ ଯାହା ଟିକସମୁକ୍ତ।",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ ଏତେ କମ୍ ଯେ ବାକି ମୂଳ ଛାଡ଼ ବା ରିହାତି (rebate) ଟିକସକୁ ଢାଙ୍କିଦିଏ।",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡରେ ଆପଣଙ୍କ ଦୀର୍ଘକାଳୀନ ଲାଭ ₹1.25 ଲକ୍ଷ ମୁକ୍ତ ସୀମା ଭିତରେ।",
    "Held": "କେତେ ଦିନ ରଖିଲେ", "Taxed as": "ଟିକସ କିପରି", "Cost": "ଖର୍ଚ୍ଚ", "Sale value less charges": "ବିକ୍ରି ରାଶି, ବିୟୋଗ ଶୁଳ୍କ", "Gain or loss": "ଲାଭ ବା କ୍ଷତି",
    "Short-term, listed shares (20%)": "ସ୍ୱଳ୍ପକାଳୀନ, ତାଲିକାଭୁକ୍ତ ସେୟାର (20%)", "Short-term, unlisted shares (your slab rate)": "ସ୍ୱଳ୍ପକାଳୀନ, ତାଲିକାଭୁକ୍ତ ନଥିବା ସେୟାର (ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାର)",
    "Long-term, listed shares": "ଦୀର୍ଘକାଳୀନ, ତାଲିକାଭୁକ୍ତ ସେୟାର", "Long-term, unlisted shares (12.5%)": "ଦୀର୍ଘକାଳୀନ, ତାଲିକାଭୁକ୍ତ ନଥିବା ସେୟାର (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "ଦୀର୍ଘକାଳୀନ, ₹1.25 ଲକ୍ଷରୁ ଅଧିକରେ 12.5%", "Short-term, 20%": "ସ୍ୱଳ୍ପକାଳୀନ, 20%",
    "Long-term, 12.5%": "ଦୀର୍ଘକାଳୀନ, 12.5%", "Short-term, slab rate": "ସ୍ୱଳ୍ପକାଳୀନ, ସ୍ଲାବ୍ ହାର",
    "Of which tax-free, up to ₹1.25 lakh a year": "ଏଥିରେ ଟିକସମୁକ୍ତ, ବର୍ଷକୁ ₹1.25 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ",
    "Your tax with these gains": "ଏହି ଲାଭ ସହ ଆପଣଙ୍କ ଟିକସ", "Your tax without them": "ଏଗୁଡ଼ିକ ବିନା ଆପଣଙ୍କ ଟିକସ", "Extra tax": "ଅତିରିକ୍ତ ଟିକସ",
    "Next steps:": "ଏହା ପରେ କ’ଣ କରିବେ:", "Gains can mean advance tax": "ଲାଭ ଉପରେ ଅଗ୍ରିମ ଟିକସ ଲାଗିପାରେ",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "କେଉଁ ITR ଫର୍ମ? (ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ, ବା ₹1.25 ଲକ୍ଷରୁ ଅଧିକ ଦୀର୍ଘକାଳୀନ ଲାଭ ଥିଲେ ସାଧାରଣତଃ ITR-2)",
    "Got a broker statement?": "ବ୍ରୋକରଙ୍କ ଷ୍ଟେଟମେଣ୍ଟ ଅଛି?",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "ଉତ୍ତରାଧିକାର ବା ଉପହାର।", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ଶୁଳ୍କ ଓ 2018 ର ଦର” ରେ 31 ଜାନୁଆରୀ 2018 ର ସବୁଠାରୁ ଉଚ୍ଚ ଦର ଲେଖନ୍ତୁ; ଆପଣଙ୍କ ଖର୍ଚ୍ଚ ବଢ଼ିପାରେ, ଯାହାଫଳରେ ଲାଭ କମେ।",
    "Other gains you entered": "ଆପଣ ଲେଖିଥିବା ଅନ୍ୟ ଲାଭ", "Losses set off": "କ୍ଷତି ସମାୟୋଜନ",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ସ୍ୱଳ୍ପକାଳୀନ କ୍ଷତି ଯେକୌଣସି ଲାଭରୁ କମେ, ଦୀର୍ଘକାଳୀନ କ୍ଷତି କେବଳ ଦୀର୍ଘକାଳୀନ ଲାଭରୁ। ଆଗକୁ ଆଣାଯାଇଥିବା କ୍ଷତି ବି ଏମିତି ଚାଲେ।",
    "Tax-free long-term gains on listed shares and equity funds": "ତାଲିକାଭୁକ୍ତ ସେୟାର ଓ ଇକ୍ୱିଟି ଫଣ୍ଡର ଟିକସମୁକ୍ତ ଦୀର୍ଘକାଳୀନ ଲାଭ",
    "Tax on your income and these gains": "ଆପଣଙ୍କ ଆୟ ଓ ଏହି ଲାଭ ଉପରେ ଟିକସ",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "ସ୍ଲାବ୍, ବିଶେଷ ହାର, ରିହାତି (rebate), ସରଚାର୍ଜ (surcharge) ଓ ସେସ୍ (cess), ସ୍ଲାବ୍ କାଲକୁଲେଟରର ସେହି ହିସାବରେ",
    "Less tax without them": "ବିୟୋଗ: ଏଗୁଡ଼ିକ ବିନା ଟିକସ", "Your other income, and any other gains you entered": "ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ, ଓ ଆପଣ ଲେଖିଥିବା ଅନ୍ୟ କୌଣସି ଲାଭ",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (ସିକ୍ୟୁରିଟି କାରବାର କର) ଲାଭରୁ କମେ ନାହିଁ। ସ୍ୱଳ୍ପକାଳୀନ ଲାଭ ପାଇଁ ବିକ୍ରିରେ STT ଦିଆଯାଇଥିବା ଦରକାର; ତାଲିକାଭୁକ୍ତ ସେୟାରର ଦୀର୍ଘକାଳୀନ ଲାଭ ପାଇଁ "
        "କିଣାରେ ବି, ସରକାରଙ୍କ ବିଜ୍ଞାପିତ ଛାଡ଼କୁ ଛାଡ଼ି। ହାର 23 ଜୁଲାଇ 2024 ରୁ ହୋଇଥିବା ବିକ୍ରି ପାଇଁ।",
    "Bought": "କିଣାଗଲା", "Sold": "ବିକାଗଲା",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "ବିକ୍ରି $1"),
    (r"^Trade (\d+)$", "କାରବାର $1"),
    (r"^Table: (.+) \(scrollable\)$", "ସାରଣୀ: $1 (ସ୍କ୍ରୋଲ କରନ୍ତୁ)"),
    (r"^1 month$", "1 ମାସ"),
    (r"^(\d+) months?$", "$1 ମାସ"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 ଓ $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 ଓ $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "ବିକ୍ରି $1 ଏପର୍ଯ୍ୟନ୍ତ ଗଣାଯାଇନାହିଁ: $2 ଲେଖନ୍ତୁ।"),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "ବିକ୍ରି $1: ବିକ୍ରି ତାରିଖ କିଣା ତାରିଖ ପୂର୍ବରୁ। ଦୁଇଟି ତାରିଖ ଯାଞ୍ଚ କରନ୍ତୁ।"),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "ବିକ୍ରି $1 23 ଜୁଲାଇ 2024 ପୂର୍ବର, ଯେତେବେଳେ ଆଜିର ପୁଞ୍ଜିଗତ ଲାଭ ହାର ଆରମ୍ଭ ହେଲା। ଏହି କାଲକୁଲେଟର ସେହି ତାରିଖ ବା ତା’ପରର ବିକ୍ରି ପାଇଁ।"),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "ଆପଣଙ୍କ ବିକ୍ରି ଅଲଗା ଅଲଗା ଟିକସ ବର୍ଷରେ ($1)। ପ୍ରତ୍ୟେକ ବର୍ଷର ନିଜ ₹1.25 ଲକ୍ଷ ଛାଡ଼ ଓ ସ୍ଲାବ୍ ଅଛି, ତେଣୁ ଥରକେ ଗୋଟିଏ ବର୍ଷର ବିକ୍ରି ଲେଖନ୍ତୁ।"),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ଏହି ବିକ୍ରିରେ ଟିକସ: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> କ୍ଷତି, ତେଣୁ କୌଣସି ଟିକସ ନାହିଁ"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ଏହା ଆପଣଙ୍କ $2 ଲାଭର $1।"),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 କ୍ଷତି 8 ବର୍ଷ ଆଗକୁ ଯାଏ, ଯଦି ଆପଣ ଶେଷ ତାରିଖ ସୁଦ୍ଧା ରିଟର୍ନ ଦାଖଲ କରନ୍ତି।"),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ଏହି ବିକ୍ରି ଟିକସ ବର୍ଷ $1 ପରର; ଅଙ୍କଗୁଡ଼ିକ $2 ର ସ୍ଲାବରୁ।"),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>ବିକ୍ରି $1 1 ଫେବୃଆରୀ 2018 ପୂର୍ବରୁ କିଣାଯାଇଥିଲା।</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "ବିକ୍ରି $1 1 ଫେବୃଆରୀ 2018 ପୂର୍ବରୁ କିଣାଯାଇଥିଲା।"),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>ବିକ୍ରି $1:</b> $2"),
    (r"^Sale (\d+):$", "ବିକ୍ରି $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 ଜାନୁଆରୀ 2018 ର ମୂଲ୍ୟ ଯୋଗୁ ଖର୍ଚ୍ଚ $1 ରୁ ବଢ଼ି $2 ହୋଇଛି।"),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>ବିକ୍ରି $1 ଦୀର୍ଘକାଳୀନ ହେବାରୁ $2 ଦିନ ପଛରେ।</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "ବିକ୍ରି $1 ଦୀର୍ଘକାଳୀନ ହେବାରୁ $2 ଦିନ ପଛରେ।"),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 ରେ ବା ତା’ପରେ ବିକିଥିଲେ, ଲାଭ ଉପରେ 20% ବଦଳରେ 12.5% ଟିକସ ଲାଗିଥାନ୍ତା।"),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; ଖର୍ଚ୍ଚ $2। $3 ରଖିଲେ: $4।"),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 ବିକ୍ରି$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ଶୁଳ୍କ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", ବିୟୋଗ $1 ଶୁଳ୍କ"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 ଜାନୁଆରୀ 2018 ପାଇଁ ବଢ଼ି $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "ଦୀର୍ଘକାଳୀନ $1, ସ୍ୱଳ୍ପକାଳୀନ $2। ଏଗୁଡ଼ିକ ସେହି ସୀମାରେ ଗଣାଯାଏ।"),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "ବର୍ଷର ପ୍ରଥମ $1 (ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 198; ପୂର୍ବରୁ 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 ରେ ମୋ ସେୟାର ବିକ୍ରି ଉପରେ ଟିକସ: $3 ଲାଭ ଉପରେ $2।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "ଲିଷ୍ଟେଡ୍ ଧରାଯାଇଛି",
    "Regime and residence":
        "ବ୍ୟବସ୍ଥା ଓ ବାସସ୍ଥାନ",
    "New, resident":
        "ନୂଆ, ବାସିନ୍ଦା",
    "Inherited, a gift?":
        "ଉତ୍ତରାଧିକାରରେ ମିଳିଛି, ନା ଉପହାର?",
})
