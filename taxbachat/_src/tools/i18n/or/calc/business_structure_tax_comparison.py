"""Odia page or/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RS
from tools.partner_pay import RULE as R

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        s = ",".join(g) + "," + t
    return "₹" + s


_d = entity()
_E, _CESS = _d["E"], _d["cess"]
_F, _C, _C2 = _E["firm"], _E["company"], _E["company200"]
_FIRM_R, _C2_R = _pc(_F["rate"]), _pc(_C2["rate"])
_C2_ALL = _pc(round(_C2["rate"] * (1 + _C2["sur"][0][1]) * (1 + _CESS), 6))

PAGE = dict(
    name="ପ୍ରୋପ୍ରାଇଟର, ଫର୍ମ ବା କମ୍ପାନୀ: ଟିକସ ତୁଳନା",
    title=f"ପ୍ରୋପ୍ରାଇଟର, ଫର୍ମ ବା କମ୍ପାନୀ: ଟିକସ ତୁଳନା, {Y} | {C.SITE_NAME}",
    desc=f"ଏକା ବ୍ୟବସାୟ ଲାଭ ଉପରେ {Y} ର ଆୟକର ଦେଖନ୍ତୁ: ଏକକ ମାଲିକ, ଅଂଶୀଦାରି ଫର୍ମ ବା LLP, ଓ ଘରୋଇ କମ୍ପାନୀ ଭାବେ, ମାଲିକମାନଙ୍କ "
         "ଟଙ୍କା ଉଠାଇବାର ଟିକସ ମିଶାଇ।",
    blurb="ଏକା ବ୍ୟବସାୟ ଲାଭ ଉପରେ ଏକକ ମାଲିକ, ଅଂଶୀଦାରି ଫର୍ମ ବା LLP, ଓ ଛୋଟ ଘରୋଇ କମ୍ପାନୀର ଟିକସ, ମାଲିକମାନଙ୍କ ଟଙ୍କା ଉଠାଇବାର ଟିକସ ସହ।",
    h1="ପ୍ରୋପ୍ରାଇଟର, ଫର୍ମ ବା କମ୍ପାନୀ: ଟିକସ ତୁଳନା",
    lede=f"ଏକ ବର୍ଷର ବ୍ୟବସାୟ ଲାଭ ଲେଖନ୍ତୁ। ଟିକସ ବର୍ଷ {Y} ର ଟିକସ ଦେଖନ୍ତୁ: ଯଦି ଆପଣ ଏହାକୁ ନିଜେ ଏକକ ମାଲିକ (sole proprietor) ଭାବେ ଚଳାନ୍ତି, "
         "ଅଂଶୀଦାରି ଫର୍ମ ବା LLP ଭାବେ, ବା ଛୋଟ ଘରୋଇ କମ୍ପାନୀ ଭାବେ, ମାଲିକମାନେ ଟଙ୍କା ଉଠାଇଲେ ଲାଗୁଥିବା ଟିକସ ମିଶାଇ। କେବଳ ଟିକସ "
         "ଗଣାଯାଇଛି, ପ୍ରତ୍ୟେକ ଢାଞ୍ଚାର ଅନ୍ୟ ଖର୍ଚ୍ଚ ନୁହେଁ।",
    small="ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ; ଆୟକର ବିଭାଗ ବା କୌଣସି ସରକାରୀ ସଂସ୍ଥା ନୁହେଁ। କେବଳ ଆୟକର ଗଣାଯାଇଛି: ଅନୁପାଳନ, ଅଡିଟ୍, ହିସାବ ଓ "
          "ଦାୟିତ୍ୱ (liability) ନୁହେଁ। ପ୍ରତ୍ୟେକ ମାଲିକଙ୍କୁ ବାସିନ୍ଦା ବ୍ୟକ୍ତି ଧରାଯାଇଛି, ସମାନ ଅଂଶ ଓ ସମାନ ଅନ୍ୟ ଆୟ ସହ, ଏବଂ ପ୍ରତ୍ୟେକ ମାଲିକ ଶସ୍ତା "
          "ବ୍ୟବସ୍ଥା ବାଛନ୍ତି। ବ୍ୟବସାୟର ଢାଞ୍ଚା ବାଛିବା ବା ବଦଳାଇବା ଆଗରୁ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କୁ ଭେଟନ୍ତୁ। " + SHORT,
    secs=[("ପ୍ରତ୍ୟେକ ଢାଞ୍ଚାର ହିସାବ କିପରି ହୁଏ", [
        "ଏକକ ମାଲିକ: ପୂରା ଲାଭ ଆପଣଙ୍କ ବ୍ୟବସାୟ ଆୟ, ଶସ୍ତା ବ୍ୟବସ୍ଥାରେ ଆପଣଙ୍କ ସ୍ଲାବ୍ ହାରରେ। ଟର୍ନଓଭର ଅନୁମାନିତ ଟିକସ ଯୋଜନା "
        "(presumptive scheme)ରେ ଆସୁଥିଲେ ଓ ତାହାର ଲାଭ (ଟର୍ନଓଭରର 6% ବା 8%, ବୃତ୍ତି ପ୍ରାପ୍ତିର 50%) ଆପଣଙ୍କ ପ୍ରକୃତ ଲାଭଠାରୁ କମ୍ "
        "ହେଲେ, ସେହି ଅଙ୍କ ବି ଦେଖାଯାଏ।",
        f"ଫର୍ମ ବା LLP: ଫର୍ମ ପୁଞ୍ଜି ଉପରେ ସୁଧ ({R['intMax']}% ପର୍ଯ୍ୟନ୍ତ) ଓ କାମ କରୁଥିବା ଅଂଶୀଦାରଙ୍କ ଦରମା ଧାରା 35(e) ସୀମା ପର୍ଯ୍ୟନ୍ତ କମାଏ: "
        f"ବୁକ୍ ପ୍ରଫିଟର ପ୍ରଥମ {_inr(R['slab'])} ଉପରେ {_inr(R['floor'])} ବା {R['pct1']}%, ଯାହା ଅଧିକ, ଓ ବାକିର {R['pct2']}%। "
        f"ଫର୍ମ ବାକି ରାଶି ଉପରେ {_FIRM_R} (ଓ ସେସ୍) ଦିଏ; ଅଂଶୀଦାରମାନେ ଦରମା ଓ ସୁଧ ଉପରେ ନିଜ ସ୍ଲାବ୍ ହାରରେ (ଧାରା 26(2)(g)); ଲାଭରେ "
        "ସେମାନଙ୍କ ଅଂଶ ଟିକସମୁକ୍ତ (ଅନୁସୂଚୀ III, କ୍ରମ 2)।",
        f"କମ୍ପାନୀ: କମ୍ପାନୀ ନିର୍ଦ୍ଦେଶକଙ୍କ ଦରମା କମାଏ ଓ ବାକି ଉପରେ ଧାରା 200 ଅଧୀନରେ {_C2_R} (ସେସ୍ ଓ ସରଚାର୍ଜ ମିଶାଇ {_C2_ALL}) ଦିଏ, ବା "
        "ସାଧାରଣ ହାର, ଯଦି କମ୍ ହୁଏ। ତାହାର ଟିକସ ପରେ ବାକି ଟଙ୍କା ଡିଭିଡେଣ୍ଡ (dividend) ଭାବେ ବଣ୍ଟାଯାଏ ବା କମ୍ପାନୀରେ ରହେ। ନିର୍ଦ୍ଦେଶକମାନେ ଦରମା "
        "(ମାନକ କଟାଣ ପରେ) ଓ ଡିଭିଡେଣ୍ଡ ଉପରେ ନିଜ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଦିଅନ୍ତି। ଆପଣ ଦରମା ନ ଲେଖିଲେ ଦରମା ବିନାରୁ ପୂରା ଲାଭ ପର୍ଯ୍ୟନ୍ତ, 1% ର "
        "ପାଦରେ ପ୍ରତ୍ୟେକ ବଣ୍ଟନ ଚେଷ୍ଟା କରାଯାଏ।",
        "ତୁଳନା: ମୋଟ ରାଶି ବ୍ୟବସାୟ ଉପରେ ଟିକସ ଓ ସେଥିଯୋଗୁ ମାଲିକଙ୍କ ଉପରେ ଲାଗିଥିବା ଅତିରିକ୍ତ ଟିକସ। କମ୍ପାନୀରେ ରଖାଯାଇଥିବା ଟଙ୍କା କେବଳ ଥରେ ଟିକସ ଦେଇଛି, "
        "ତେଣୁ ତାହାକୁ ଅଲଗା ଦେଖାଯାଏ: ବଣ୍ଟିଲେ ଆହୁରି ଟିକସ ଲାଗିବ।"]),
          ("ଆଉ କ’ଣ ଜାଣିବେ", [
        "ଏହା କେବଳ ଆୟକରର ତୁଳନା। ପଞ୍ଜୀକରଣ, କମ୍ପାନୀ ବା LLP ର ବାର୍ଷିକ ଫାଇଲିଂ ଓ ଅଡିଟ୍, ହିସାବ ରଖିବା ଫି, GST ଓ LLP ବା କମ୍ପାନୀରୁ "
        "ମିଳୁଥିବା ସୀମିତ ଦାୟିତ୍ୱ ଏଥିରେ ନାହିଁ, ଏବଂ ଅନେକ ସମୟରେ ଟିକସ ଫରକଠାରୁ ଅଧିକ ଗୁରୁତ୍ୱପୂର୍ଣ୍ଣ।",
        f"କମ୍ପାନୀ ସବୁବେଳେ ଶସ୍ତା ନୁହେଁ: {_C2_ALL} ହାର କେବଳ କମ୍ପାନୀରେ ରଖାଯାଇଥିବା ଟଙ୍କା ଉପରେ। ଡିଭିଡେଣ୍ଡ ଭାବେ ବଣ୍ଟିଲେ ସେୟାରଧାରୀ ତାହା ଉପରେ ପୁଣି "
        "ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଦିଅନ୍ତି (ଧାରା 92(2)(a))।",
        "ସେୟାରଧାରୀ ନିର୍ଦ୍ଦେଶକଙ୍କ ଦରମା କାମ ଅନୁସାରେ ଉଚିତ ହେବା ଦରକାର। ସମ୍ପର୍କିତ ବ୍ୟକ୍ତିଙ୍କୁ ଦିଆଯାଇଥିବା ପୈଠ ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀଙ୍କୁ ଅଧିକ ଲାଗିଲେ "
        "ତାହା କମେ ନାହିଁ (ଧାରା 36(2), ପୁରୁଣା 40A(2))।",
        "ଧାରା 200 ର ବିକଳ୍ପ ଥରେ ନେଲେ ଫେରାଯାଏ ନାହିଁ, ଏବଂ ଏଥିପାଇଁ କମ୍ପାନୀ ଅଧିକାଂଶ ବିଶେଷ କଟାଣ ଛାଡ଼େ। ଫର୍ମ ଓ କମ୍ପାନୀ "
        "ର ହାର ବିତ୍ତ ଅଧିନିୟମ, 2026 ରୁ।",
        "LLP ଉପରେ ଆୟକର ଫର୍ମ ପରି ହିଁ ଲାଗେ। ବ୍ୟବସାୟର ଅନୁମାନିତ ଟିକସ ଯୋଜନା LLP ପାଇଁ ନୁହେଁ; ଏହି କାଲକୁଲେଟର ତାହାକୁ କେବଳ ଏକକ ମାଲିକ "
        "ପାଇଁ ଦେଖାଏ।",
        "କେବଳ ଟିକସ ପାଇଁ ଢାଞ୍ଚା ବଦଳାନ୍ତୁ ନାହିଁ: ବଦଳାଇବାର ନିଜସ୍ୱ ଖର୍ଚ୍ଚ ଓ ଟିକସ-ପରିଣାମ ଅଛି। ଏହାକୁ ପ୍ରଥମ ଝଲକ ଭାବନ୍ତୁ ଓ ଅଙ୍କଗୁଡ଼ିକ ଚାର୍ଟାର୍ଡ ଆକାଉଣ୍ଟାଣ୍ଟଙ୍କ "
        "ପାଖକୁ ନିଅନ୍ତୁ।"])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Odia)
    "Sole proprietor": "ଏକକ ମାଲିକ (sole proprietor)", "Sole proprietor (presumptive)": "ଏକକ ମାଲିକ (ଅନୁମାନିତ ଟିକସ)",
    "Firm or LLP": "ଫର୍ମ ବା LLP", "Private company": "ଘରୋଇ କମ୍ପାନୀ",
    "sole proprietor": "ଏକକ ମାଲିକ", "sole proprietor (presumptive)": "ଏକକ ମାଲିକ (ଅନୁମାନିତ ଟିକସ)",
    "firm or LLP": "ଫର୍ମ ବା LLP", "firm or llp": "ଫର୍ମ ବା LLP", "private company": "ଘରୋଇ କମ୍ପାନୀ",
    "Receipts": "ପ୍ରାପ୍ତି",
    " with surcharge and marginal relief": " ସରଚାର୍ଜ (surcharge) ଓ ମାର୍ଜିନାଲ ରିଲିଫ୍ ସହ",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "ବ୍ୟବସାୟ", "Profit a year, before paying the owners": "ବର୍ଷର ଲାଭ, ମାଲିକଙ୍କୁ ପୈଠ ପୂର୍ବରୁ",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "ପ୍ରାପ୍ତି ବିୟୋଗ ବ୍ୟବସାୟ ଖର୍ଚ୍ଚ, ମାଲିକଙ୍କୁ କୌଣସି ଦରମା, ଅଂଶୀଦାରଙ୍କ ପୈଠ ବା ସୁଧ ପୂର୍ବରୁ",
    "How many owners": "କେତେ ମାଲିକ",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ଫର୍ମରେ କାମ କରୁଥିବା ଅଂଶୀଦାର, ବା କମ୍ପାନୀର ସେୟାର ରଖୁଥିବା ନିର୍ଦ୍ଦେଶକ। ଏକକ ମାଲିକର ବ୍ୟବସାୟ ସବୁବେଳେ ଜଣଙ୍କର।",
    "Each owner’s own position": "ପ୍ରତ୍ୟେକ ମାଲିକଙ୍କ ନିଜ ସ୍ଥିତି", "Each owner’s other income": "ପ୍ରତ୍ୟେକ ମାଲିକଙ୍କ ଅନ୍ୟ ଆୟ",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "ସୁଧ, 30% କଟାଣ ପରେ ଭଡ଼ା ଇତ୍ୟାଦି। ପ୍ରତ୍ୟେକ ମାଲିକଙ୍କ ପାଇଁ ସମାନ ଧରାଯାଇଛି",
    "Each owner’s deductions, old regime only": "ପ୍ରତ୍ୟେକ ମାଲିକଙ୍କ କଟାଣ, କେବଳ ପୁରୁଣା ବ୍ୟବସ୍ଥାରେ",
    "Presumptive tax for the sole proprietor": "ଏକକ ମାଲିକ ପାଇଁ ଅନୁମାନିତ ଟିକସ (presumptive tax)",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ବୈକଳ୍ପିକ: ଅନୁମାନିତ ଟିକସ ଯୋଜନା ଦେଖିବା ପାଇଁ (ପୁରୁଣା 44AD ଓ 44ADA)",
    "What the business does": "ବ୍ୟବସାୟ କ’ଣ କରେ",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "ବୃତ୍ତି: ତାଲିକାଭୁକ୍ତ ବୃତ୍ତି, ଯେପରି ଡାକ୍ତର, ଓକିଲ, ଇଞ୍ଜିନିୟର, ସ୍ଥପତି, ଆକାଉଣ୍ଟାଣ୍ଟ ଓ ବୈଷୟିକ ପରାମର୍ଶଦାତା",
    "Turnover or gross receipts": "ଟର୍ନଓଭର ବା ମୋଟ ପ୍ରାପ୍ତି", "Of which received in cash": "ଏଥିରେ ନଗଦରେ ମିଳିଥିବା",
    "The firm or LLP": "ଫର୍ମ ବା LLP", "Optional: partners’ pay and interest": "ବୈକଳ୍ପିକ: ଅଂଶୀଦାରଙ୍କ ପୈଠ ଓ ସୁଧ",
    "Pay to working partners, all of them": "କାମ କରୁଥିବା ସମସ୍ତ ଅଂଶୀଦାରଙ୍କ ପୈଠ",
    "Leave blank to use the most the firm can deduct": "ଫର୍ମ ସର୍ବାଧିକ ଯେତିକି କମାଇପାରେ, ତାହା ନେବା ପାଇଁ ଖାଲି ଛାଡ଼ନ୍ତୁ",
    "Partners’ capital, all of them": "ସମସ୍ତ ଅଂଶୀଦାରଙ୍କ ପୁଞ୍ଜି", "For interest on capital": "ପୁଞ୍ଜି ଉପରେ ସୁଧ ପାଇଁ",
    "Interest on capital, % a year": "ପୁଞ୍ଜି ଉପରେ ସୁଧ, % ବାର୍ଷିକ",
    "The company": "କମ୍ପାନୀ", "Optional: salary, dividend or keep it in": "ବୈକଳ୍ପିକ: ଦରମା, ଡିଭିଡେଣ୍ଡ ବା କମ୍ପାନୀରେ ହିଁ ରଖନ୍ତୁ",
    "Salary to directors, all of them, a year": "ସମସ୍ତ ନିର୍ଦ୍ଦେଶକଙ୍କ ଦରମା, ବାର୍ଷିକ",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "ଦରମା ଓ ଡିଭିଡେଣ୍ଡର ପ୍ରତ୍ୟେକ ବଣ୍ଟନ ଚେଷ୍ଟା କରି ସବୁଠାରୁ କମ୍ ଟିକସ ଥିବାଟି ନେବା ପାଇଁ ଖାଲି ଛାଡ଼ନ୍ତୁ",
    "Profit left after the company’s tax": "କମ୍ପାନୀର ଟିକସ ପରେ ବାକି ଲାଭ",
    "Paid out as dividend": "ଡିଭିଡେଣ୍ଡ (dividend) ଭାବେ ବଣ୍ଟାଗଲା", "Kept in the company": "କମ୍ପାନୀରେ ରଖାଗଲା",
    "Partner salary and interest a firm can deduct": "ଫର୍ମ କେତେ ଅଂଶୀଦାର ଦରମା ଓ ସୁଧ କମାଇପାରେ",
    "Presumptive tax calculator": "ଅନୁମାନିତ ଟିକସ କାଲକୁଲେଟର", "Dividend tax calculator": "ଡିଭିଡେଣ୍ଡ ଟିକସ କାଲକୁଲେଟର",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "ମାଲିକଙ୍କୁ ପୈଠ ପୂର୍ବରୁ, ବର୍ଷର ବ୍ୟବସାୟ ଲାଭ ଲେଖନ୍ତୁ। ଏହା ଲାଭ ଉପରେ ଟିକସର ତୁଳନା କରେ, ତେଣୁ ଶୂନରୁ ଅଧିକ ରାଶି ଲେଖନ୍ତୁ।",
    "Sole proprietor": "ଏକକ ମାଲିକ", "Firm or LLP": "ଫର୍ମ ବା LLP", "Private company": "ଘରୋଇ କମ୍ପାନୀ",
    "Business income": "ବ୍ୟବସାୟର ଆୟ", "Money with you": "ଆପଣଙ୍କ ପାଖରେ ଟଙ୍କା",
    "Firm’s tax": "ଫର୍ମର ଟିକସ", "Partners’ tax": "ଅଂଶୀଦାରଙ୍କ ଟିକସ", "Money with partners": "ଅଂଶୀଦାରଙ୍କ ପାଖରେ ଟଙ୍କା",
    "Company’s tax": "କମ୍ପାନୀର ଟିକସ", "Directors’ tax": "ନିର୍ଦ୍ଦେଶକଙ୍କ ଟିକସ", "Money with directors": "ନିର୍ଦ୍ଦେଶକଙ୍କ ପାଖରେ ଟଙ୍କା",
    "Profit": "ଲାଭ", "Owners": "ମାଲିକ",
    "Sole proprietor, on actual profit": "ଏକକ ମାଲିକ, ପ୍ରକୃତ ଲାଭ ଉପରେ", "Sole proprietor, presumptive": "ଏକକ ମାଲିକ, ଅନୁମାନିତ ଟିକସ",
    "Firm or LLP, firm and partners together": "ଫର୍ମ ବା LLP, ଫର୍ମ ଓ ଅଂଶୀଦାର ମିଶାଇ",
    "Private company, company and directors together": "ଘରୋଇ କମ୍ପାନୀ, କମ୍ପାନୀ ଓ ନିର୍ଦ୍ଦେଶକ ମିଶାଇ",
    "Kept in the company, taxed once": "କମ୍ପାନୀରେ ରଖାଗଲା, ଥରେ ଟିକସ ଲାଗିଲା",
    "Your turnover is less than your profit. Check the two figures.": "ଆପଣଙ୍କ ଟର୍ନଓଭର ଆପଣଙ୍କ ଲାଭଠାରୁ କମ୍। ଦୁଇଟି ଅଙ୍କ ଯାଞ୍ଚ କରନ୍ତୁ।",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ଜଣେ ମାଲିକର ଫର୍ମ ହୁଏ ନାହିଁ।</b> ଅଂଶୀଦାରିରେ ଅତିକମ୍ ଦୁଇ ଜଣ ଅଂଶୀଦାର ଦରକାର। ତାହା ଦେଖିବା ପାଇଁ 2 ବା ଅଧିକ ମାଲିକ ଲେଖନ୍ତୁ।",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "କେବଳ ଆୟକର ଗଣାଯାଇଛି। ପଞ୍ଜୀକରଣ, ବାର୍ଷିକ ଫାଇଲିଂ, ଅଡିଟ୍, ହିସାବ ଫି, GST ଓ ଦାୟିତ୍ୱ ଗଣାଯାଇନାହିଁ, ଏବଂ ଅନେକ ସମୟରେ ସେଗୁଡ଼ିକ ହିଁ ନିଷ୍ପତ୍ତି ସ୍ଥିର କରେ।",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "ଏହା ସୂଚନା, ପରାମର୍ଶ ନୁହେଁ; ଏହା ଆୟକର ବିଭାଗ ନୁହେଁ। ହାର: ବିତ୍ତ ଅଧିନିୟମ, 2026 ଓ ଆୟକର ଅଧିନିୟମ, 2025 ର ଧାରା 200।",
    "Sole proprietor: business income": "ଏକକ ମାଲିକ: ବ୍ୟବସାୟର ଆୟ", "The whole profit, taxed to one owner": "ପୂରା ଲାଭ, ଜଣେ ମାଲିକଙ୍କ ଉପରେ ଟିକସ",
    "Sole proprietor: tax": "ଏକକ ମାଲିକ: ଟିକସ",
    "Sole proprietor, presumptive: profit taken": "ଏକକ ମାଲିକ, ଅନୁମାନିତ ଟିକସ: ଧରାଯାଇଥିବା ଲାଭ",
    "6% of receipts by bank or UPI, 8% of cash": "ବ୍ୟାଙ୍କ ବା UPI ରେ ମିଳିଥିବା ପ୍ରାପ୍ତିର 6%, ନଗଦର 8%",
    "50% of gross receipts": "ମୋଟ ପ୍ରାପ୍ତିର 50%", "Sole proprietor, presumptive: tax": "ଏକକ ମାଲିକ, ଅନୁମାନିତ ଟିକସ: ଟିକସ",
    "Firm: interest on capital": "ଫର୍ମ: ପୁଞ୍ଜି ଉପରେ ସୁଧ", "Firm: book profit": "ଫର୍ମ: ବୁକ୍ ପ୍ରଫିଟ", "Profit less interest": "ଲାଭ ବିୟୋଗ ସୁଧ",
    "Firm: limit on partners’ pay": "ଫର୍ମ: ଅଂଶୀଦାରଙ୍କ ପୈଠର ସୀମା", "Firm: partners’ pay deducted": "ଫର୍ମ: କମାଯାଇଥିବା ଅଂଶୀଦାରଙ୍କ ପୈଠ",
    "The most it can deduct, up to the book profit": "ସର୍ବାଧିକ ଯେତିକି କମାଇପାରେ, ବୁକ୍ ପ୍ରଫିଟ ପର୍ଯ୍ୟନ୍ତ",
    "What you entered, up to the limit": "ଆପଣ ଯାହା ଲେଖିଲେ, ସୀମା ପର୍ଯ୍ୟନ୍ତ", "Firm: taxable profit": "ଫର୍ମ: ଟିକସଯୋଗ୍ୟ ଲାଭ",
    "Book profit less partners’ pay": "ବୁକ୍ ପ୍ରଫିଟ ବିୟୋଗ ଅଂଶୀଦାରଙ୍କ ପୈଠ", "Firm: tax": "ଫର୍ମ: ଟିକସ",
    "Partners: tax on pay and interest": "ଅଂଶୀଦାର: ପୈଠ ଓ ସୁଧ ଉପରେ ଟିକସ", "Partners: share of profit": "ଅଂଶୀଦାର: ଲାଭରେ ଅଂଶ",
    "Tax-free in their hands": "ସେମାନଙ୍କ ହାତରେ ଟିକସମୁକ୍ତ",
    "Company: directors’ salary": "କମ୍ପାନୀ: ନିର୍ଦ୍ଦେଶକଙ୍କ ଦରମା", "The split with the least tax, of every 1% step": "1% ର ପ୍ରତ୍ୟେକ ପାଦ ମଧ୍ୟରୁ ସବୁଠାରୁ କମ୍ ଟିକସ ଥିବା ବଣ୍ଟନ",
    "What you entered": "ଆପଣ ଯାହା ଲେଖିଲେ", "Company: taxable profit": "କମ୍ପାନୀ: ଟିକସଯୋଗ୍ୟ ଲାଭ", "Profit less salary": "ଲାଭ ବିୟୋଗ ଦରମା",
    "Company: tax": "କମ୍ପାନୀ: ଟିକସ", "Normal rate with cess": "ସାଧାରଣ ହାର, ସେସ୍ ସହ",
    "Company: tax at the normal rate, for comparison": "କମ୍ପାନୀ: ସାଧାରଣ ହାରରେ ଟିକସ, ତୁଳନା ପାଇଁ",
    "Company: profit kept after its tax": "କମ୍ପାନୀ: ଟିକସ ପରେ ରଖାଯାଇଥିବା ଲାଭ", "Not paid out this year": "ଏ ବର୍ଷ ବଣ୍ଟାଯାଇନାହିଁ",
    "Company: dividend paid out": "କମ୍ପାନୀ: ବଣ୍ଟାଯାଇଥିବା ଡିଭିଡେଣ୍ଡ", "All the profit left after its tax": "କମ୍ପାନୀର ଟିକସ ପରେ ବାକି ସମସ୍ତ ଲାଭ",
    "Directors: tax on salary and dividend": "ନିର୍ଦ୍ଦେଶକ: ଦରମା ଓ ଡିଭିଡେଣ୍ଡ ଉପରେ ଟିକସ",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 ମାର୍ଚ୍ଚ $1 ରେ ବୟସ"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "ପୂରା, ଟିକସ ବର୍ଷ $1 ପାଇଁ"),
    (r"^The firm can deduct up to (\d+)% simple$", "ଫର୍ମ $1% ପର୍ଯ୍ୟନ୍ତ ସାଧାରଣ ସୁଧ କମାଇପାରେ"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "ସବୁଠାରୁ କମ୍ ଟିକସ $1 ଭାବେ: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 ଭାବେ ଟିକସ: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 ଲାଭ ଉପରେ, $2 ଠାରୁ ବର୍ଷକୁ $1 କମ୍।"),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>ଅନୁମାନିତ ଟିକସ ଯୋଜନା ମିଳେ ନାହିଁ।</b> $2 ର $1 ଯୋଜନାର $3 ସୀମାଠାରୁ ଅଧିକ।"),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>ଏଠାରେ ଅନୁମାନିତ ଟିକସରୁ ଲାଭ ନାହିଁ।</b> ଯୋଜନା ଆପଣଙ୍କ ଲାଭ ଅତିକମ୍ $1 ଧରେ, ଯାହା ଆପଣଙ୍କ $2 ଠାରୁ ଅଧିକ। ଏହାଠାରୁ କମ୍ ଦେଖାଇବା ପାଇଁ "
     "ହିସାବ ଖାତା (books of account) ଦରକାର, ଏବଂ ବୋଧହୁଏ ଅଡିଟ୍ ବି।"),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>କମ୍ପାନୀ $1 ନିଜ ପାଖରେ ରଖେ।</b> ଏପର୍ଯ୍ୟନ୍ତ ତାହାର ଟିକସ $2, କିନ୍ତୁ ସେହି ଟଙ୍କା ଉପରେ କେବଳ ଥରେ ଟିକସ ଲାଗିଛି: ଡିଭିଡେଣ୍ଡ ଭାବେ ବଣ୍ଟିଲେ ସେୟାରଧାରୀମାନେ "
     "ତାହା ଉପରେ ନିଜ ସ୍ଲାବ୍ ହାରରେ ଟିକସ ଦେବେ। ତେଣୁ ଏଠାରେ କମ୍ପାନୀକୁ କ୍ରମରେ ରଖାଯାଇନାହିଁ।"),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>ନିର୍ଦ୍ଦେଶକଙ୍କ ଦରମା ଉଚିତ ହେବା ଦରକାର।</b> ପ୍ରତ୍ୟେକଙ୍କ $1 କମାଯୋଗ୍ୟ ଧରାଯାଇଛି; ଟିକସ ନିର୍ଦ୍ଧାରଣ ଅଧିକାରୀ (Assessing Officer)ଙ୍କୁ ସମ୍ପର୍କିତ ବ୍ୟକ୍ତିଙ୍କ "
     "ପୈଠ କାମ ଅନୁସାରେ ଅଧିକ ଲାଗିଲେ, ଅଧିକ ଅଂଶ କମେ ନାହିଁ (ଧାରା 36(2))।"),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "ଏକକ ମାଲିକର ବ୍ୟବସାୟ ଜଣେ ବ୍ୟକ୍ତିଙ୍କର, ତେଣୁ ତାହାର ଅଙ୍କ ପୂରା ଲାଭ ଉପରେ ଜଣେ ବ୍ୟକ୍ତିଙ୍କ ଟିକସ। ଫର୍ମ ବା କମ୍ପାନୀ ସହ ଫରକର ଏକ ଅଂଶ "
     "ଲାଭର $1 ମାଲିକଙ୍କ ମଧ୍ୟରେ ବଣ୍ଟା ହେବା।"),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "ପୁଞ୍ଜି ଉପରେ $1 ସୁଧ ଲାଭଠାରୁ ଅଧିକ; କେବଳ $2 ଦିଆଯାଇଛି ବୋଲି ଧରାଯାଇଛି।"),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "ବର୍ଷକୁ $1% ରୁ ଅଧିକ ସୁଧ ଫର୍ମ କମାଇପାରେ ନାହିଁ, ତେଣୁ $2% ନିଆଯାଇଛି।"),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "ଅଂଶୀଦାରଙ୍କ $1 ପୈଠ $2 ସୀମାଠାରୁ ଅଧିକ: ଫର୍ମ $3 କମାଏ, ଏବଂ ବାକି ଉପରେ ଫର୍ମରେ ଟିକସ ଲାଗେ।"),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "ଅଂଶୀଦାରଙ୍କ ପୈଠ ପରେ ଫର୍ମର $1 କ୍ଷତି: ଏ ବର୍ଷ ତାହା ଉପରେ କୌଣସି ଟିକସ ନାହିଁ; କ୍ଷତି ଆଗକୁ ନିଆଯାଇପାରେ।"),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 ଦରମା ଲାଭଠାରୁ ଅଧିକ; $2 ନିଆଯାଇଛି, ତେଣୁ କମ୍ପାନୀର କୌଣସି ଟିକସଯୋଗ୍ୟ ଲାଭ ନାହିଁ।"),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "ସ୍ଲାବ୍ ହାର, $1, କେବଳ ଅନ୍ୟ ଆୟ ଉପରେ ଟିକସ ଉପରେ"),
    (r"^Slab rates, " + _RG + r"$", "ସ୍ଲାବ୍ ହାର, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 ବା ବୁକ୍ ପ୍ରଫିଟର $2%, ଯାହା ଅଧିକ"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 ବା $3 ର $2%, ଯାହା ଅଧିକ, ଓ ବାକିର $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, ସେସ୍ ସହ"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ପ୍ରତ୍ୟେକଙ୍କ ଉପରେ $3 ଟିକସ, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "ଧାରା 200: $1%, $2% ର ସମତୁଲ ସରଚାର୍ଜ ଓ ସେସ୍ ସହ"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 ପର୍ଯ୍ୟନ୍ତ ଟର୍ନଓଭରରେ $1%, ସେସ୍ ସହ"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ପ୍ରତ୍ୟେକ: ଦରମା $3, ଡିଭିଡେଣ୍ଡ $4, $5)"),
]
