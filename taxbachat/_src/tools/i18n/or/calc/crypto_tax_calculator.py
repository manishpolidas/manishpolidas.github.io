"""Odia page or/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="କ୍ରିପ୍ଟୋ ଟିକସ କାଲକୁଲେଟର",
    title=f"କ୍ରିପ୍ଟୋ ଟିକସ କାଲକୁଲେଟର: 30% ଟିକସ, 1% TDS, ଓଡ଼ିଆରେ, {Y} | {C.SITE_NAME}",
    desc="କ୍ରିପ୍ଟୋ ବିକ୍ରି ଲେଖନ୍ତୁ: ପ୍ରତ୍ୟେକ ଲାଭରେ 30% ଟିକସ, କେବଳ ଖର୍ଚ୍ଚ କମେ, କ୍ଷତିର କୌଣସି ସମାୟୋଜନ ନାହିଁ, 1% TDS ର କ୍ରେଡିଟ୍, ଏବଂ ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍ ଓ ଉପହାର।",
    blurb="ପ୍ରତ୍ୟେକ କ୍ରିପ୍ଟୋ ଲାଭରେ 30%, କ୍ଷତିର କୌଣସି ସମାୟୋଜନ ନାହିଁ, 1% TDS ର କ୍ରେଡିଟ୍, ଷ୍ଟେକିଂ ଓ ଉପହାର।",
    h1="କ୍ରିପ୍ଟୋ ଟିକସ କାଲକୁଲେଟର",
    lede="କ୍ରିପ୍ଟୋ ଓ ଅନ୍ୟ ଭର୍ଚୁଆଲ ଡିଜିଟାଲ ସମ୍ପତ୍ତି (VDA) ର ଲାଭ ଉପରେ ସିଧା 30% ଟିକସ ଲାଗେ, ଏବଂ କେବଳ କିଣିବା ଖର୍ଚ୍ଚ କମେ। ଗୋଟିଏ କଏନର କ୍ଷତି "
         "ଅନ୍ୟ କଏନର ଲାଭରୁ, ବା ଅନ୍ୟ କୌଣସି ଆୟରୁ କମେ ନାହିଁ। ଆପଣଙ୍କ ବିକ୍ରି ଲେଖନ୍ତୁ ଓ ଦେଖନ୍ତୁ କେତେ ଟିକସ ଲାଗେ, କେଉଁ କ୍ଷତି ବେକାର ଯାଏ ଓ କେତେ TDS ର କ୍ରେଡିଟ୍ ମିଳେ।",
    small="ଜଣେ ବାସିନ୍ଦା ବ୍ୟକ୍ତିଙ୍କ ପାଇଁ ଯିଏ କ୍ରିପ୍ଟୋକୁ ନିବେଶ ଭାବନ୍ତି (ଲାଭରେ 30%)। ଷ୍ଟେକିଂ, ମାଇନିଂ ଓ ଏୟାରଡ୍ରପକୁ ମିଳିବା ଦିନର ଦରରେ "
          "ସ୍ଲାବ୍ ହାରର ଆୟ ଧରାଯାଇଛି; ଆଇନରେ ଏହାର ଅଲଗା ନିୟମ ନାହିଁ ଏବଂ କୌଣସି CA ମାଇନିଂକୁ ବ୍ୟବସାୟ ଆୟ ଧରିପାରନ୍ତି। 1% TDS ମୋଟ ବିକ୍ରି ଉପରେ "
          "ଅନୁମାନିତ; ଏକ୍ସଚେଞ୍ଜ ପ୍ରତ୍ୟେକ କାରବାରରେ ଅଲଗା କାଟନ୍ତି। " + SHORT,
    secs=[("କ୍ରିପ୍ଟୋ ଉପରେ ଟିକସ କିପରି ଲାଗେ", [
        "ଲାଭରେ 30%: ଭର୍ଚୁଆଲ ଡିଜିଟାଲ ସମ୍ପତ୍ତି ବିକ୍ରିର ଆୟ ଉପରେ 30% ଟିକସ (ଧାରା 115BBH, ନୂଆ ଅଧିନିୟମରେ ବି), ସହିତ 4% ସେସ୍ (cess) ଓ ସରଚାର୍ଜ (surcharge) ଲାଗିଲେ। "
        "ଏହା ସ୍ଲାବରେ ଯୋଡ଼ା ହୁଏ ନାହିଁ, ତେଣୁ ₹12 ଲକ୍ଷ ପର୍ଯ୍ୟନ୍ତ ରିହାତି (rebate) ଏହାକୁ ଢାଙ୍କେ ନାହିଁ।",
        "କେବଳ ଖର୍ଚ୍ଚ କମେ: ଲାଭ = ଯାହା ମିଳିଲା ବିୟୋଗ ଯାହା ଦେଲେ, କିଣିବା ଫି ଖର୍ଚ୍ଚରେ ସାମିଲ। ବିକ୍ରିର ଏକ୍ସଚେଞ୍ଜ ଫି, ଗ୍ୟାସ୍ ଫି, ଇଣ୍ଟରନେଟ ଓ ବିଜୁଳି କମେ ନାହିଁ।",
        "କ୍ଷତି ବେକାର ଯାଏ: କୌଣସି କାରବାରର କ୍ଷତି ଅନ୍ୟ କୌଣସି ଆୟରୁ, ଏପରିକି ଅନ୍ୟ କ୍ରିପ୍ଟୋର ଲାଭରୁ ବି କମେ ନାହିଁ, ଏବଂ ଆଗକୁ ବି ଯାଏ ନାହିଁ। ପ୍ରତ୍ୟେକ ବିକ୍ରି ଅଲଗା।",
        "ବିକ୍ରିରେ 1% TDS: ଏକ୍ସଚେଞ୍ଜ, ବା ସିଧା କାରବାରରେ କିଣାଳି, ବିକ୍ରି ରାଶିର 1% କାଟନ୍ତି (ଧାରା 194S, ଏବେ 393(1))। ଏହା କ୍ରେଡିଟ୍, ଅଲଗା ଟିକସ ନୁହେଁ: "
        "ଏହା ଆପଣଙ୍କ ଟିକସରୁ କମେ ବା ରିଫଣ୍ଡ ହୁଏ।",
        "Schedule VDA ରେ ଦେଖାନ୍ତୁ: ITR-2 ବା ITR-3 ଭରନ୍ତୁ। ପ୍ରତ୍ୟେକ ବିକ୍ରିର ତାରିଖ, ଖର୍ଚ୍ଚ, ବିକ୍ରି ରାଶି ଓ ଆୟ ଜଣାଇବାକୁ ହୁଏ। ITR-1 ଓ ITR-4 ଚାଲେ ନାହିଁ।"]),
          ("ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍ ଓ ଉପହାର", [
        "ଷ୍ଟେକିଂ, ମାଇନିଂ ଓ ଏୟାରଡ୍ରପ୍: ଏଗୁଡ଼ିକର ଅଲଗା ନିୟମ ନାହିଁ। ସାଧାରଣ ମତ ହେଉଛି ମିଳିବା ଦିନର ଦର ସ୍ଲାବ୍ ହାରରେ ଆୟ, ଏବଂ ସେହିଟି ପରେ ବିକ୍ରି ବେଳେ ଆପଣଙ୍କ ଖର୍ଚ୍ଚ ହୁଏ। "
        "ରାଶି ବଡ଼ ହେଲେ CA ଙ୍କୁ ପଚାରନ୍ତୁ।",
        "କ୍ରିପ୍ଟୋ ଉପହାର: ସମ୍ପର୍କୀୟଙ୍କଠାରୁ ମିଳିଥିବା ଉପହାରରେ ଟିକସ ନାହିଁ। ଅନ୍ୟ କାହାଠାରୁ ମିଳିଥିବା କ୍ରିପ୍ଟୋ ଅନ୍ୟ ସମ୍ପତ୍ତି (ଯେପରି ଗହଣା ବା ସେୟାର) ଭାବେ ଗଣାଯାଏ: ବର୍ଷକୁ "
        "ଏଗୁଡ଼ିକର ମୋଟ ₹50,000 ଟପିଲେ ପୂରା ସ୍ଲାବ୍ ହାରରେ ଟିକସଯୋଗ୍ୟ। ଟଙ୍କା ଉପହାରର ନିଜସ୍ୱ ₹50,000 ସୀମା ଅଛି।",
        "ଗୋଟିଏ କଏନକୁ ଅନ୍ୟ ସହ ବଦଳାଇବା ସେହି ଦିନର ଦରରେ ପ୍ରଥମ କଏନର ବିକ୍ରି।",
        "₹50,000 TDS ସୀମା ଛାଡ଼ ନୁହେଁ: ଏହା ଉପରେ ହିଁ ଏକ୍ସଚେଞ୍ଜ 1% କାଟିବା ଆରମ୍ଭ କରେ। 30% ଟିକସ ଲାଭର ପ୍ରଥମ ଟଙ୍କାରୁ ଲାଗେ, ଆପଣ ଦିନେ ରଖନ୍ତୁ ବା ଦଶ ବର୍ଷ।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "ବିକ୍ରି ହୋଇଥିବା, ବା ଅନ୍ୟ କଏନ ସହ ବଦଳାଯାଇଥିବା, ପ୍ରତ୍ୟେକ ସମ୍ପତ୍ତି ପାଇଁ ଗୋଟିଏ ଧାଡ଼ି।",
    "Add a sale": "ବିକ୍ରି ଯୋଡ଼ନ୍ତୁ", "Asset": "ସମ୍ପତ୍ତି", "Bitcoin, an NFT or a token. Only for your own reference": "ବିଟକଏନ, କୌଣସି NFT ବା ଟୋକେନ। କେବଳ ଆପଣଙ୍କ ଚିହ୍ନଟ ପାଇଁ",
    "Bought for": "କିଣା ରାଶି", "What you paid for what you sold": "ଯାହା ବିକିଲେ ସେଥିପାଇଁ ଆପଣ କେତେ ଦେଇଥିଲେ",
    "Sold for": "ବିକ୍ରି ରାଶି", "What you got, before the fee": "ଆପଣ କେତେ ପାଇଲେ, ଫି ପୂର୍ବରୁ",
    "Fee when buying": "କିଣିବା ବେଳର ଫି", "Counts as part of the cost": "ଖର୍ଚ୍ଚର ଅଂଶ ଭାବେ ଗଣାଯାଏ",
    "Fee when selling": "ବିକିବା ବେଳର ଫି", "Not deductible: shown so you can see it is left out": "କମେ ନାହିଁ: କେବଳ ଏହା ଛାଡ଼ିଦିଆଯାଇଛି ବୋଲି ଦେଖାଇବା ପାଇଁ",
    "Staking, mining, airdrops and gifts": "ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍ ଓ ଉପହାର",
    "Staking, mining and airdrop income": "ଷ୍ଟେକିଂ, ମାଇନିଂ ଓ ଏୟାରଡ୍ରପ୍ ଆୟ",
    "The value in rupees on the day you got each reward, added up": "ପ୍ରତ୍ୟେକ ପୁରସ୍କାର ମିଳିବା ଦିନର ଟଙ୍କାରେ ଦର, ଯୋଗ କରି",
    "Gifts of crypto from people who are not relatives": "ଅଣସମ୍ପର୍କୀୟଙ୍କଠାରୁ ମିଳିଥିବା କ୍ରିପ୍ଟୋ ଉପହାର",
    "The value on the day, added up. Gifts from relatives are not taxed": "ସେହି ଦିନର ଦର, ଯୋଗ କରି। ସମ୍ପର୍କୀୟଙ୍କ ଉପହାରରେ ଟିକସ ନାହିଁ",
    "Only if you have them": "କେବଳ ଥିଲେ", "TDS already deducted": "ଆଗରୁ କଟିଥିବା TDS",
    "TDS limit that applies to you": "ଆପଣଙ୍କ ଉପରେ ଲାଗୁ TDS ସୀମା", "₹50,000 a year (most people)": "ବର୍ଷକୁ ₹50,000 (ଅଧିକାଂଶ ଲୋକ)", "₹10,000 a year": "ବର୍ଷକୁ ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "ବ୍ୟବସାୟ ଆୟ ନଥିବା ବ୍ୟକ୍ତି ଓ HUF, ବା ₹1 କୋଟି ପର୍ଯ୍ୟନ୍ତ ଟର୍ନଓଭର (ବୃତ୍ତିରେ ₹50 ଲକ୍ଷ) ଥିବାଙ୍କ ପାଇଁ ₹50,000; ବାକି ସମସ୍ତଙ୍କ ପାଇଁ ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS ବା ଆପଣଙ୍କ AIS ରେ ଦେଖାଯାଉଥିବା TDS", "Blank: 1% of your sales is estimated": "ଖାଲି: ଆପଣଙ୍କ ବିକ୍ରିର 1% ଅନୁମାନ କରାଯାଏ",
    "Your other income": "ଆପଣଙ୍କ ଅନ୍ୟ ଆୟ", "For the year, before the standard deduction. Blank if none": "ବର୍ଷର, ମାନକ କଟାଣ ପୂର୍ବରୁ। ନଥିଲେ ଖାଲି",
    "Interest, rent after its 30% deduction, business profit": "ସୁଧ, 30% କଟାଣ ପରେ ଭଡ଼ା, ବ୍ୟବସାୟର ଲାଭ",
    "Your regime": "ଆପଣଙ୍କ ବ୍ୟବସ୍ଥା", "60 and 80 change the old regime only": "60 ଓ 80 ବୟସ କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥା ବଦଳାଏ",
    "Deductions in the old regime": "ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ କଟାଣ", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D ଓ ବାକି। ନୂଆ ବ୍ୟବସ୍ଥାରେ ଗଣାଯାଏ ନାହିଁ", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D ଓ ବାକି (ଏବେ ଧାରା 123 ରୁ 154)। ନୂଆ ବ୍ୟବସ୍ଥାରେ ଗଣାଯାଏ ନାହିଁ",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "ଆପଣଙ୍କ ଲାଭ କେଉଁ ଟିକସ ହାରରେ ଆସେ ଜାଣିବା ପାଇଁ। ଆପଣଙ୍କୁ ଭାରତର ବାସିନ୍ଦା ଧରାଯାଇଛି।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ଟିକସ ଦେଖିବା ପାଇଁ ଆପଣଙ୍କ କ୍ରିପ୍ଟୋ ବିକ୍ରି ଯୋଡ଼ନ୍ତୁ।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "ଉପହାରରେ ମିଳିଥିବା କ୍ରିପ୍ଟୋ ଅନ୍ୟ ସମ୍ପତ୍ତି ଭାବେ ଗଣାଯାଏ, ଯେପରି ଗହଣା ବା ସେୟାର: ଅଣସମ୍ପର୍କୀୟଙ୍କଠାରୁ ବର୍ଷକୁ ₹50,000 ବା କମ୍ ହେଲେ ଟିକସ ନାହିଁ। ଟଙ୍କା ଉପହାରର ନିଜସ୍ୱ "
        "₹50,000 ସୀମା ଅଛି। ଟିକସ ଦେଖିବା ପାଇଁ ଆପଣଙ୍କ କାରବାର, ବା ଷ୍ଟେକିଂ, ମାଇନିଂ ବା ଏୟାରଡ୍ରପ୍ ଆୟ ଲେଖନ୍ତୁ।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ପ୍ରତ୍ୟେକ ବିକ୍ରି ଯୋଡ଼ନ୍ତୁ: ଆପଣ କେତେ ଦେଲେ ଓ କେତେ ପାଇଲେ। ଯେଉଁ କାରବାରରେ ଦୁଇଟି ନାହିଁ, ତାହା କିଛି ଯୋଡ଼େ ନାହିଁ। ଆପଣ ଷ୍ଟେକିଂ, ମାଇନିଂ ବା ଏୟାରଡ୍ରପ୍ ଆୟ ବି ଲେଖିପାରିବେ।",
    "Cost is what you paid. Nothing else is deducted": "ଖର୍ଚ୍ଚ ସେତିକି ଯାହା ଆପଣ ଦେଲେ। ଆଉ କିଛି କମେ ନାହିଁ",
    "Gains that are taxed": "ଟିକସଯୋଗ୍ୟ ଲାଭ", "Every trade that made money, added up. A trade that lost counts as nil": "ଲାଭ ଥିବା ପ୍ରତ୍ୟେକ କାରବାର, ଯୋଗ କରି। କ୍ଷତି ଥିବା କାରବାର ଶୂନ ଗଣାଯାଏ",
    "Losses ignored": "ଛାଡ଼ିଦିଆଯାଇଥିବା କ୍ଷତି", "They can’t be set off against any gain or carried forward": "ଏଗୁଡ଼ିକ କୌଣସି ଲାଭରୁ କମେ ନାହିଁ ଓ ଆଗକୁ ବି ଯାଏ ନାହିଁ",
    "Tax on the gains at 30%": "ଲାଭରେ 30% ଟିକସ", "Flat rate, no slab, no exemption, no rebate": "ସିଧା ହାର, କୌଣସି ସ୍ଲାବ୍ ନାହିଁ, କୌଣସି ଛାଡ଼ ବା rebate ନାହିଁ",
    "Tax on staking, mining, airdrops and gifts": "ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍ ଓ ଉପହାର ଉପରେ ଟିକସ",
    "Added to your other income and taxed at your slab rate": "ଆପଣଙ୍କ ଅନ୍ୟ ଆୟରେ ଯୋଡ଼ି ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସ",
    "Total extra tax": "ମୋଟ ଅତିରିକ୍ତ ଟିକସ",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "କ୍ରିପ୍ଟୋ ସହ ଟିକସ, ବିୟୋଗ ତାହା ବିନା ଟିକସ (ସରଚାର୍ଜ ଓ 4% ସେସ୍ ସହ)",
    "Less TDS deducted (from your statement)": "ବିୟୋଗ: କଟିଥିବା TDS (ଆପଣଙ୍କ ଷ୍ଟେଟମେଣ୍ଟରୁ)", "Less 1% TDS (estimated)": "ବିୟୋଗ: 1% TDS (ଅନୁମାନିତ)",
    "As shown in Form 26AS or your AIS": "ଯେମିତି Form 26AS ବା ଆପଣଙ୍କ AIS ରେ ଦେଖାଯାଇଛି", "Refund due": "ମିଳିବାକୁ ଥିବା ରିଫଣ୍ଡ",
    "Losses don’t offset gains.": "କ୍ଷତି ଲାଭରୁ କମେ ନାହିଁ।", "No tax, and no relief.": "ନା ଟିକସ, ନା ରିଲିଫ୍।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ନା ଟିକସ, ନା ରିଲିଫ୍।</b> କ୍ରିପ୍ଟୋ କ୍ଷତି ଦରମା, ସେୟାର ବା ଅନ୍ୟ କ୍ରିପ୍ଟୋରୁ କମେ ନାହିଁ, ଏବଂ ଆଗକୁ ବି ଯାଏ ନାହିଁ।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "କ୍ରିପ୍ଟୋ କ୍ଷତି ଦରମା, ସେୟାର ବା ଅନ୍ୟ କ୍ରିପ୍ଟୋରୁ କମେ ନାହିଁ, ଏବଂ ଆଗକୁ ବି ଯାଏ ନାହିଁ।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "ବିକିବା ବେଳେ ଦେଇଥିବା ଫି କମେ ନାହିଁ: କେବଳ କିଣା ଖର୍ଚ୍ଚ ଗଣାଯାଏ। TDS ବିକ୍ରି ରାଶି ଉପରେ ଓ 30% ଲାଭ ଉପରେ।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "କାରବାର କରାଉଥିବା ଏକ୍ସଚେଞ୍ଜ 1% TDS କାଟେ ଏବଂ ତାହା Form 26AS ଓ ଆପଣଙ୍କ AIS ରେ ଦେଖାଯାଏ। ସେଠାକାର ଅଙ୍କ ନିଅନ୍ତୁ; ପ୍ରତ୍ୟେକ କାରବାରରେ ଅଲଗା କଟିପାରେ, ତେଣୁ ଉପରର ଅନୁମାନ ମୋଟାମୋଟି।",
    "No tax on your crypto this year": "ଏ ବର୍ଷ ଆପଣଙ୍କ କ୍ରିପ୍ଟୋରେ କୌଣସି ଟିକସ ନାହିଁ", "Taxed at your slab rate, not 30%.": "30% ରେ ନୁହେଁ, ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ ଟିକସ।",
    "Advance tax on the gain": "ଲାଭ ଉପରେ ଅଗ୍ରିମ ଟିକସ", "Which ITR form to file": "କେଉଁ ITR ଫର୍ମ ଭରିବେ",
    "Tax on more than one house": "ଏକାଧିକ ଘର ଉପରେ ଟିକସ", "Home loan tax benefit": "ଗୃହ ଋଣରୁ ଟିକସ ଲାଭ",
    "A rate above 100% is not allowed here, so we used 100%.": "ଏଠାରେ 100% ରୁ ଅଧିକ ହାର ଚାଲେ ନାହିଁ, ତେଣୁ ଆମେ 100% ନେଲୁ।",
    "Trade": "କାରବାର", "Tax at 30%": "30% ରେ ଟିକସ", "Taxed gains": "ଟିକସଯୋଗ୍ୟ ଲାଭ",
    "Tax on gains": "ଲାଭ ଉପରେ ଟିକସ", "Tax on staking, mining, airdrops, gifts": "ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍, ଉପହାର ଉପରେ ଟିକସ", "TDS credit": "TDS କ୍ରେଡିଟ୍",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 ରେ ବିକିଲେ, ବିୟୋଗ ଖର୍ଚ୍ଚ $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "ଖର୍ଚ୍ଚ: ଆପଣ ଦେଇଥିବା $1 ଓ କିଣା ଫି $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "ବିକ୍ରି ରାଶିର 1%, ଯେତେବେଳେ ବର୍ଷକୁ ବିକ୍ରି $1 ଟପେ"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>କ୍ଷତି ଲାଭରୁ କମେ ନାହିଁ।</b> ଅନ୍ୟ କାରବାରରେ $2 ହରାଇବା ସତ୍ତ୍ୱେ ଆପଣ $1 ଲାଭ ଉପରେ 30% ଦିଅନ୍ତି। କ୍ଷତି କମିପାରିଥିଲେ ଆପଣ $3 ଦେଇଥାନ୍ତେ; ଏହି ନିୟମ ଆପଣଙ୍କୁ $4 ପଡ଼େ।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "ଅନ୍ୟ କାରବାରରେ $2 ହରାଇବା ସତ୍ତ୍ୱେ ଆପଣ $1 ଲାଭ ଉପରେ 30% ଦିଅନ୍ତି। କ୍ଷତି କମିପାରିଥିଲେ ଆପଣ $3 ଦେଇଥାନ୍ତେ; ଏହି ନିୟମ ଆପଣଙ୍କୁ $4 ପଡ଼େ।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "ବିକିବା ବେଳେ ଦେଇଥିବା ଫି, ଏଠାରେ $1, କମେ ନାହିଁ: କେବଳ କିଣା ଖର୍ଚ୍ଚ ଗଣାଯାଏ। TDS ବିକ୍ରି ରାଶି ଉପରେ ଓ 30% ଲାଭ ଉପରେ।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "ଅଣସମ୍ପର୍କୀୟଙ୍କଠାରୁ କ୍ରିପ୍ଟୋରେ ମିଳିଥିବା $1 ଉପହାର ବର୍ଷକୁ ₹50,000 ବା କମ୍, ତେଣୁ କୌଣସି ଟିକସ ନାହିଁ। କ୍ରିପ୍ଟୋ ଅନ୍ୟ ସମ୍ପତ୍ତି ଭାବେ ଗଣାଯାଏ: ବର୍ଷରେ ସେମାନଙ୍କଠାରୁ ମିଳିଥିବା ଗହଣା, "
     "ସେୟାର ବା ଏପରି ଉପହାର ଏହି ଯୋଗରେ ମିଶାନ୍ତୁ; ଟଙ୍କା ଉପହାରର ନିଜସ୍ୱ ₹50,000 ସୀମା ଅଛି। ସମ୍ପର୍କୀୟଙ୍କ ଉପହାରରେ କେବେ ଟିକସ ନାହିଁ।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "ଆପଣଙ୍କ କ୍ରିପ୍ଟୋ ଆୟ ଉପରେ ଟିକସ: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "ଆପଣଙ୍କ କ୍ରିପ୍ଟୋ ଉପରେ ଟିକସ: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 ଲାଭ ଉପରେ 30% ଟିକସ$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 ଲାଭ ଉପରେ 30% ଟିକସ$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", ଏବଂ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ $1 ଷ୍ଟେକିଂ, ମାଇନିଂ, ଏୟାରଡ୍ରପ୍ ବା ଉପହାର ଆୟ ଉପରେ ଟିକସ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS ପରେ ଆପଣ $2 ଦିଅନ୍ତି।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS ଟିକସଠାରୁ ଅଧିକ: $2 ରିଫଣ୍ଡ ମିଳିବା ଉଚିତ।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 ପାଇଁ ମୋ କ୍ରିପ୍ଟୋ ଟିକସ: $2 ($3 ଲାଭ ଉପରେ 30%)।"),
]
