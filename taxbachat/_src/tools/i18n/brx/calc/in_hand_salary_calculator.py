"""Bodo page brx/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.brx.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="आखायाव मोननाय दरमाहा",
    title=f"इन-हेन्ड दरमाहा कैलकुलेटर बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="बोसोरनि CTC लिर आरो नाय PF, प्रफेसनेल खाजना आरो आय खाजना खावनायनि उनाव दानफ्रोम बेंक एकाउन्टआव बेसेबां रां फैगोन, मोननै खाजना बेबस्थायावबो।",
    blurb="बोसोरनि CTC निफ्राय दानफ्रोम आखायाव मोननाय दरमाहा, मोननै खाजना बेबस्थायावबो।",
    h1="इन-हेन्ड दरमाहा कैलकुलेटर",
    lede="नोंथांनि बोसोरनि CTC लिर, आरो नाय PF, प्रफेसनेल खाजना आरो आय खाजना खावनायनि उनाव दानफ्रोम नोंथांनि बेंक एकाउन्टआव बेसेबां फैगोन, गोदान आरो गोजाम मोननै बेबस्थायावबो।",
    small="नोंथांनि खाजनाखौ बोसोरनि खाजनाखौ 12 दानाव समानै रानना हिसाब खालामनाय जादों, थिक खालामनाय दरमाहायाव ल'। गनायनाय जादों नोंथां थाग्रा (resident), बैसो 60 निफ्राय खम, आरो बे हाबानिफ्राय गुबुन आय गैया। " + SHORT,
    secs=[("बेयो माबोरै हाबा मावो", [
        "CTC आ कम्पानिया नोंथांनि थाखाय बोसोराव खरच खालामनाय गासै रां। बेयाव हाबा होग्रानि PF आरो ग्रेच्युइटिबो थानो हायो, जायखौ नोंथां आखायाव मोनाखै।",
        "थिक खालामनाय दरमाहानिफ्राय नोंथांनि गावनि PF, प्रफेसनेल खाजना आरो आय खाजना (TDS) खमो, आरो जायखौ थाथायो बेयो दाननि इन-हेन्ड दरमाहा।",
        "सोलायनो हानाय दरमाहा (बनास, इनसेन्टिभ) दाननि अनजिमायाव सान खालामाखै; बेखौ मोनब्ला सायावनिफ्राय फैयो।",
        "जोबथा खौथाया नोंथांनि दरमाहा सिलिप (payslip) नि: हाबा होग्राफोरा माखासे दानाव बांसिन TDS खावनो हायो।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "सोलायनाय दरमाहा, गुदि दरमाहा, PF, भारा एबा गोजाम बेबस्था। बेफोरनि जायखि जाया गोनांब्ला खुलि",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "आंनि दरमाहा सिलिप (payslip) जों रुजु खालाम",
})
