"""Odia page or/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from ..ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " କିଛି ଦିନ ଆଗରୁ ଜମା କରନ୍ତୁ: 31 ମାର୍ଚ୍ଚ ପରେ କରିଥିବା ଜମା ପରବର୍ତ୍ତୀ ଟିକସ ବର୍ଷରେ ଗଣାଯାଏ।"

PAGE = dict(
    name="PPF ଓ ସୁକନ୍ୟା ଖାତା ଚାଲୁ ରଖନ୍ତୁ",
    title=f"PPF ଓ ସୁକନ୍ୟା ସମୃଦ୍ଧି: 31 ମାର୍ଚ୍ଚ ପୂର୍ବରୁ ସର୍ବନିମ୍ନ ଜମା, ଓଡ଼ିଆରେ | {C.SITE_NAME}",
    desc="PPF ବା ସୁକନ୍ୟା ସମୃଦ୍ଧି ଖାତା ବନ୍ଦ ନ ହେବା ପାଇଁ 31 ମାର୍ଚ୍ଚ ସୁଦ୍ଧା ଅତିକମ୍ କେତେ ଜମା କରିବାକୁ ହେବ, ଏବଂ ଅଟକିଥିବା ଖାତା ପୁଣି ଚାଲୁ କରିବାକୁ କେତେ ଲାଗିବ।",
    blurb="31 ମାର୍ଚ୍ଚ ସୁଦ୍ଧା PPF ଓ ସୁକନ୍ୟାରେ ସର୍ବନିମ୍ନ ଜମା, ଏବଂ ଅଟକିଥିବା ଖାତା ପୁଣି ଚାଲୁ କରିବାର ଖର୍ଚ୍ଚ।",
    h1="31 ମାର୍ଚ୍ଚ ପୂର୍ବରୁ ଆପଣଙ୍କ PPF ଓ ସୁକନ୍ୟା ସମୃଦ୍ଧି ଖାତା ଚାଲୁ ରଖନ୍ତୁ",
    lede=f"PPF ଖାତାରେ ପ୍ରତି ଟିକସ ବର୍ଷ ଅତିକମ୍ {_inr(_KP['min'])} ଓ ସୁକନ୍ୟା ସମୃଦ୍ଧି ଖାତାରେ ଅତିକମ୍ {_inr(_KS['min'])} ଜମା ହେବା ଦରକାର, "
         "ନଚେତ୍ ଖାତା ଅଟକିଯାଏ। ଆପଣଙ୍କ ଖାତା ବାଛନ୍ତୁ ଓ ଛୁଟିଯାଇଥିବା ବର୍ଷ ଲେଖନ୍ତୁ: ଆପଣଙ୍କୁ ଏ ବର୍ଷର ସର୍ବନିମ୍ନ ଜମା, ଖାତା ପୁଣି ଚାଲୁ କରିବାର ଖର୍ଚ୍ଚ, "
         "ଏବଂ 31 ମାର୍ଚ୍ଚର କ୍ୟାଲେଣ୍ଡର ରିମାଇଣ୍ଡର ଦେଖାଯିବ।",
    small="ପୂରା ଟିକସ ବର୍ଷ (ଏପ୍ରିଲରୁ ମାର୍ଚ୍ଚ) ଗଣାଯାଇଛି ଯେଉଁଥିରେ ସର୍ବନିମ୍ନଠାରୁ କମ୍ ଜମା ହୋଇଥିଲା। ଅଙ୍କଗୁଡ଼ିକ ଯୋଜନାର ପ୍ରକାଶିତ ନିୟମରୁ; ଠିକ୍ ରାଶି "
          "ଆପଣଙ୍କ ଡାକଘର ବା ବ୍ୟାଙ୍କ ଆବେଦନ ବେଳେ ହିସାବ କରନ୍ତି। 31 ମାର୍ଚ୍ଚ ପର୍ଯ୍ୟନ୍ତ ଦିନ ଭାରତର ଆଜିର ତାରିଖରୁ ଗଣାଯାଏ। " + SHORT,
    secs=[("ଏହି ପୃଷ୍ଠାର ନିୟମ", [
        f"ସର୍ବନିମ୍ନ ଜମା, ପ୍ରତି ଟିକସ ବର୍ଷ: PPF {_inr(_KP['min'])}, ସୁକନ୍ୟା ସମୃଦ୍ଧି {_inr(_KS['min'])}। ଏକ ଟିକସ ବର୍ଷରେ ସର୍ବାଧିକ: PPF {_inr(_KP['max'])}, ସୁକନ୍ୟା {_inr(_KS['max'])}।",
        "ସର୍ବନିମ୍ନ ଛୁଟିଗଲେ PPF ଖାତା “ବନ୍ଦ” (discontinued) ହୋଇଯାଏ: ପୁଣି ଚାଲୁ ହେବା ପର୍ଯ୍ୟନ୍ତ ନା ଋଣ, ନା ଆଂଶିକ ଉଠାଣ। ସୁକନ୍ୟା ଖାତା “ଖିଲାପରେ” (under default) ଚାଲିଯାଏ।",
        f"PPF କୁ ପରିପକ୍ୱତା ପୂର୍ବରୁ ପୁଣି ଚାଲୁ କରନ୍ତୁ: ପ୍ରତ୍ୟେକ ଛୁଟିଯାଇଥିବା ବର୍ଷର {_inr(_KP['min'])}, ଏବଂ {_inr(_KP['fee'])} ଶୁଳ୍କ।",
        f"ସୁକନ୍ୟାକୁ ଖାତା ଖୋଲିବାର {_KS['payYears']} ବର୍ଷ ଭିତରେ ନିୟମିତ (regularise) କରନ୍ତୁ: ପ୍ରତ୍ୟେକ ଛୁଟିଯାଇଥିବା ବର୍ଷର {_inr(_KS['min'])} ଓ ପ୍ରତ୍ୟେକ ଛୁଟିଯାଇଥିବା ବର୍ଷର "
        f"{_inr(_KS['penalty'])} ଜୋରିମାନା।",
        f"ଏମିତି ଛାଡ଼ିଦେଲେ ବି ଜମା ରାଶି ଉପରେ ସୁଧ ମିଳୁଥାଏ। କିନ୍ତୁ PPF ପରିପକ୍ୱ ହୋଇ ବନ୍ଦ ହେବା ପର୍ଯ୍ୟନ୍ତ ଆପଣ ଅନ୍ୟ PPF ଖାତା ଖୋଲିପାରିବେ ନାହିଁ, ଏବଂ ସୁକନ୍ୟା "
        f"{_KS['payYears']} ବର୍ଷ ପରେ ନିୟମିତ ହୋଇପାରିବ ନାହିଁ।"]),
          ("PPF ର ₹50 ଶୁଳ୍କ ଥରେ ନା ପ୍ରତି ବର୍ଷ?", [
        "PPF ଯୋଜନା, 2019 କହେ ଯେ ବନ୍ଦ ଖାତା ପରିପକ୍ୱତା ଅବଧିରେ ପଚାଶ ଟଙ୍କା ଶୁଳ୍କ ଓ ପ୍ରତ୍ୟେକ ଖିଲାପ ବର୍ଷର ପାଞ୍ଚ ଶହ ଟଙ୍କା ସର୍ବନିମ୍ନ ଜମାର ବକେୟା ସହ ପୁଣି ଚାଲୁ ହୋଇପାରେ।",
        f"ପ୍ରତ୍ୟେକ ଛୁଟିଯାଇଥିବା ବର୍ଷର {_inr(_KP['min'])} ସ୍ପଷ୍ଟ। ଶବ୍ଦରୁ ସ୍ପଷ୍ଟ ନୁହେଁ ଯେ {_inr(_KP['fee'])} ଶୁଳ୍କ ଥରେ ନା ପ୍ରତି ବର୍ଷ, ତେଣୁ ଏହି ପୃଷ୍ଠା ଛୁଟିଯାଇଥିବା ଜମା ଦେଖାଏ "
        "କିନ୍ତୁ PPF ର ମୋଟ ନୁହେଁ: ଶୁଳ୍କ ଆପଣଙ୍କ ଡାକଘର ବା ବ୍ୟାଙ୍କକୁ ପଚାରନ୍ତୁ।",
        "ସୁକନ୍ୟା ସମୃଦ୍ଧିର ପାଠ ସ୍ପଷ୍ଟ: ପ୍ରତ୍ୟେକ ଖିଲାପ ବର୍ଷର ପଚାଶ ଟଙ୍କା ଜୋରିମାନା, ତେଣୁ ତାହାର ମୋଟ ଦେଖାଯାଏ।",
        "ଟଙ୍କା ସେହି ଡାକଘର ବା ବ୍ୟାଙ୍କରେ ଜମା କରନ୍ତୁ ଯେଉଁଠି ଖାତା ଅଛି, ଲିଖିତ ଆବେଦନ ସହ। ଜମା କରିବା ଆଗରୁ ସେମାନଙ୍କ ସହ ରାଶି ନିଶ୍ଚିତ କରନ୍ତୁ।"])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "ପୁଣି ଚାଲୁ କରିବାକୁ କିଛି ନାହିଁ। "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "ମୋର PPF ଖାତା ଅଛି",
    "PPF: tax years with no deposit": "PPF: ଜମା ନଥିବା ଟିକସ ବର୍ଷ",
    "Sukanya Samriddhi": "ସୁକନ୍ୟା ସମୃଦ୍ଧି",
    "I have a Sukanya Samriddhi account": "ମୋର ସୁକନ୍ୟା ସମୃଦ୍ଧି ଖାତା ଅଛି",
    "Sukanya: tax years with no deposit": "ସୁକନ୍ୟା: ଜମା ନଥିବା ଟିକସ ବର୍ଷ",
    "Full years since the account was opened": "ଖାତା ଖୋଲିବା ପରଠାରୁ ପୂରା ବର୍ଷ",
    "From the passbook. Needed if you missed a year": "ପାସବୁକରୁ ଦେଖନ୍ତୁ। କୌଣସି ବର୍ଷ ଛୁଟିଥିଲେ ଜରୁରୀ",
    "What to pay by 31 March": "31 ମାର୍ଚ୍ଚ ସୁଦ୍ଧା କ’ଣ ଜମା କରିବେ",
    "PPF calculator": "PPF କାଲକୁଲେଟର", "Sukanya Samriddhi calculator": "ସୁକନ୍ୟା ସମୃଦ୍ଧି କାଲକୁଲେଟର",
    "Track when each account matures": "ଦେଖନ୍ତୁ ପ୍ରତ୍ୟେକ ଖାତା କେବେ ପରିପକ୍ୱ ହୁଏ",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "ଆରମ୍ଭ କରିବା ପାଇଁ PPF ବା ସୁକନ୍ୟା ସମୃଦ୍ଧି ବାଛନ୍ତୁ।",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "ସୁକନ୍ୟା: ଛୁଟିଯାଇଥିବା ବର୍ଷ ଖାତା ଖୋଲିବା ପରର ପୂରା ବର୍ଷଠାରୁ ଅଧିକ ହୋଇପାରିବ ନାହିଁ।",
    "PPF: revival fee": "PPF: ପୁଣି ଚାଲୁ କରିବା ଶୁଳ୍କ", "PPF: total to revive": "PPF: ପୁଣି ଚାଲୁ କରିବାର ମୋଟ",
    "Ask your post office or bank": "ଆପଣଙ୍କ ଡାକଘର ବା ବ୍ୟାଙ୍କକୁ ପଚାରନ୍ତୁ",
    "Sukanya: to regularise": "ସୁକନ୍ୟା: ନିୟମିତ (regularise) କରିବା ପାଇଁ",
    "Sukanya: deposits": "ସୁକନ୍ୟା: ଜମା", "Sukanya: missed years": "ସୁକନ୍ୟା: ଛୁଟିଯାଇଥିବା ବର୍ଷ",
    "Can’t be regularised now": "ଆଉ ନିୟମିତ ହୋଇପାରିବ ନାହିଁ",
    "PPF missed deposits": "PPF ର ଛୁଟିଯାଇଥିବା ଜମା", "Sukanya missed deposits": "ସୁକନ୍ୟାର ଛୁଟିଯାଇଥିବା ଜମା", "Sukanya penalty": "ସୁକନ୍ୟା ଜୋରିମାନା",
    "To regularise": "ନିୟମିତ କରିବା ପାଇଁ", "Missed deposits + penalty": "ଛୁଟିଯାଇଥିବା ଜମା + ଜୋରିମାନା",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "ଠିକ୍ ରାଶି ଆପଣଙ୍କ ଡାକଘର ବା ବ୍ୟାଙ୍କ ଆବେଦନ ବେଳେ ହିସାବ କରନ୍ତି; ଜମା କରିବା ଆଗରୁ ସେମାନଙ୍କୁ ପଚାରିନିଅନ୍ତୁ।",
    "Add a 31 March reminder to my calendar": "31 ମାର୍ଚ୍ଚର ରିମାଇଣ୍ଡର ମୋ କ୍ୟାଲେଣ୍ଡରରେ ଯୋଡ଼ନ୍ତୁ",
    "Nothing to revive.": "ପୁଣି ଚାଲୁ କରିବାକୁ କିଛି ନାହିଁ।",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "ଗତ ବର୍ଷଗୁଡ଼ିକ (ଏପ୍ରିଲରୁ ମାର୍ଚ୍ଚ) ଯେଉଁଥିରେ $1 ରୁ କମ୍ ଜମା ହେଲା। କୌଣସିଟି ନଥିଲେ 0। ଏହି ବର୍ଷକୁ ଗଣନ୍ତୁ ନାହିଁ"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "ଗତ ବର୍ଷଗୁଡ଼ିକ ଯେଉଁଥିରେ $1 ରୁ କମ୍ ଜମା ହେଲା। କୌଣସିଟି ନଥିଲେ 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 ସୁଦ୍ଧା: $2; $3।"),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 ସୁଦ୍ଧା: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 ସୁଦ୍ଧା: $2।"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 ସୁଦ୍ଧା: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: ଅତିକମ୍ $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: ଏ ବର୍ଷର $1$2$3, ଏବଂ ଖାତା ପୁଣି ଚାଲୁ କରିବା ପାଇଁ $4 ର ଛୁଟିଯାଇଥିବା ଜମା ଓ ଶୁଳ୍କ"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "ସୁକନ୍ୟା: ଅତିକମ୍ $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "ସୁକନ୍ୟା: $1$2$3, ଯାହାଫଳରେ ଛୁଟିଯାଇଥିବା $4 ନିୟମିତ ହୋଇଯାଏ"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "ସୁକନ୍ୟା: ଛୁଟିଯାଇଥିବା $1 $2ଆଉ ନିୟମିତ ହୋଇପାରିବ ନାହିଁ$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "ସୁକନ୍ୟା: $1କିଛି ଦେୟ ନାହିଁ$2, ଜମାର ସମୟ ଶେଷ ହୋଇସାରିଛି"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ଏହି ତାରିଖ $2 ଦିନ ଦୂରରେ।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ଏହି ତାରିଖ କାଲି।" + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1ଏହି ତାରିଖ ଆଜି।" + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 ର ସର୍ବନିମ୍ନ ଜମା"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "ସୁକନ୍ୟା: $1 ର ସର୍ବନିମ୍ନ ଜମା"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: ଛୁଟିଯାଇଥିବା ଜମା, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "ସୁକନ୍ୟା: ଛୁଟିଯାଇଥିବା ଜମା, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "ସୁକନ୍ୟା: ଜୋରିମାନା, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "ସୁକନ୍ୟା: $1 ସୁଦ୍ଧା ମୋଟ"),
    (r"^Total by " + D + r"$", "$1 ସୁଦ୍ଧା ମୋଟ"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "ନିୟମିତ କରିବାର ରାଶି + $2 ପାଇଁ $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, ଥରେ ବା ପ୍ରତ୍ୟେକ ଛୁଟିଯାଇଥିବା ବର୍ଷ ପାଇଁ: ଆପଣଙ୍କ ଡାକଘର ବା ବ୍ୟାଙ୍କକୁ ପଚାରନ୍ତୁ"),
    (r"^None: deposits stop (\d+) years after opening$", "କିଛି ନୁହେଁ: ଖାତା ଖୋଲିବାର $1 ବର୍ଷ ପରେ ଜମା ବନ୍ଦ ହୋଇଯାଏ"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: ଯୋଜନା କହେ ଯେ ଖାତା ପୁଣି ଚାଲୁ କରିବା ପାଇଁ “ପଚାଶ ଟଙ୍କା ଶୁଳ୍କ, ଏବଂ ପ୍ରତ୍ୟେକ ଖିଲାପ ବର୍ଷର ପାଞ୍ଚ ଶହ ଟଙ୍କା ସର୍ବନିମ୍ନ ଜମାର ବକେୟା” ଲାଗେ। "
     "ଏଥିରେ ସ୍ପଷ୍ଟ କୁହାଯାଇନାହିଁ ଯେ $1 ଥରେ ନା ପ୍ରତି ବର୍ଷ, ତେଣୁ ଏଠାରେ PPF ର ମୋଟ ଦେଖାଯାଇନାହିଁ। ଆପଣଙ୍କ ଡାକଘର ବା ବ୍ୟାଙ୍କକୁ ପଚାରନ୍ତୁ, ଏବଂ ଖାତା ପରିପକ୍ୱ ହେବା ଆଗରୁ ତାହାକୁ ପୁଣି ଚାଲୁ କରନ୍ତୁ।"),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "ସୁକନ୍ୟାରେ ଖାତା ଖୋଲିବାରୁ $1 ବର୍ଷ ପର୍ଯ୍ୟନ୍ତ ଜମା ନିଆଯାଏ; ଛୁଟିଯାଇଥିବା ବର୍ଷ ଏହି $2 ବର୍ଷ ଭିତରେ ହିଁ ନିୟମିତ ହୋଇପାରେ।"),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ଖିଲାପରେ ପଡ଼ିଥିବା ସୁକନ୍ୟା ଖାତା ଯଦି ଖୋଲିବାର $1 ବର୍ଷ ଭିତରେ ନିୟମିତ ନ ହୁଏ, ତେବେ ପରେ ନିୟମିତ ହୋଇପାରିବ ନାହିଁ। ପୂରା ଜମା ରାଶି ଉପରେ, ଖିଲାପ ପୂର୍ବର ଜମା ସହ, ଖାତା ବନ୍ଦ ହେବା ପର୍ଯ୍ୟନ୍ତ ଯୋଜନାର ହାରରେ ସୁଧ ମିଳୁଥାଏ।"),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "ପ୍ରତ୍ୟେକ ଟିକସ ବର୍ଷର ମୋଟ ଜମା, ଛୁଟିଯାଇଥିବା ବର୍ଷର ଜମା ସହ, ପ୍ରତ୍ୟେକ ଯୋଜନାରେ $1 ଭିତରେ ରହେ।"),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: ଛୁଟିଯାଇଥିବା ଟିକସ ବର୍ଷ 0 ରୁ $1 ପର୍ଯ୍ୟନ୍ତ ପୂର୍ଣ୍ଣ ସଂଖ୍ୟାରେ ଲେଖନ୍ତୁ।"),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "ସୁକନ୍ୟା: ଛୁଟିଯାଇଥିବା ଟିକସ ବର୍ଷ 0 ରୁ $1 ପର୍ଯ୍ୟନ୍ତ ପୂର୍ଣ୍ଣ ସଂଖ୍ୟାରେ ଲେଖନ୍ତୁ।"),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "ସୁକନ୍ୟା: ଖାତା ଖୋଲିବା ପରର ପୂରା ବର୍ଷ ଲେଖନ୍ତୁ, 0 ରୁ $1 ପର୍ଯ୍ୟନ୍ତ।"),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "ସୁକନ୍ୟା: ଖାତା ଖୋଲିବା ପରର ପୂରା ବର୍ଷ ଲେଖନ୍ତୁ। ଛୁଟିଯାଇଥିବା ବର୍ଷ ଖାତା ଖୋଲିବାର $1 ବର୍ଷ ଭିତରେ ହିଁ ଠିକ୍ ହୋଇପାରେ।"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: ଏପର୍ଯ୍ୟନ୍ତ ଜମା",
    "PPF: still due":
        "PPF: ଏବେ ବି ଜମା କରିବାକୁ ବାକି",
    "Sukanya: paid in so far":
        "ସୁକନ୍ୟା: ଏପର୍ଯ୍ୟନ୍ତ ଜମା",
    "Sukanya: still due":
        "ସୁକନ୍ୟା: ଏବେ ବି ଜମା କରିବାକୁ ବାକି",
})
