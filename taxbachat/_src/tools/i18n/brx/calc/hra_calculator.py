"""Bodo page brx/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.brx.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA कैलकुलेटर",
    title=f"HRA कैलकुलेटर बड़ो रावआव, {Y} | {C.SITE_NAME}",
    desc="न भारा भातानि (HRA) खाजना-गैयि बाहागोखौ दिहुन: थाम सिमानि गेजेराव जेबे गासैनिख्रुइ खम, आरो गोजाम आरो गोदान बेबस्थायाव बेनि गोहो।",
    blurb="न भारा भातानि (HRA) खाजना-गैयि बाहागो, आरो बेनिफ्राय बेसेबां खाजना खमो।",
    h1="HRA कैलकुलेटर",
    lede="बेसिक दरमाहा, HRA आरो न भारा लिर, आरो नाय नोंथांनि न भारा भातानि बेसेबां बाहागो खाजना-गैयि, आरो गोजाम बेबस्थायाव बेनिफ्राय बेसेबां खाजना खमो।",
    small="गनायनाय जादों दरमाहा, HRA आरो भाराखौ नोंथांनि होनाय दानफोराव समानै राननाय जादों, आरो नोंथां थाग्रा (resident)। " + SHORT,
    secs=[("थाम सिमा", [
        "खाजना-गैयि HRA आ बे थामनि गेजेराव गासैनिख्रुइ खम: नोंथांनि मोननाय HRA; भारा बिखावनानै बेसिक दरमाहा आरो DA नि 10%; आरो बेसिक दरमाहा आरो DA नि 50% (मुम्बाइ, दिल्ली, कलकाता, चेन्नाइ, बेंगालुरु, हायद्राबाद, पुने, आहमेदाबादआव) एबा 40% (गुबुन जायगायाव)।",
        "HRA नि बे रेहाइया गोजाम बेबस्थायाव ल' मोनो।",
        "बोसोरआव ₹1 लाखनिख्रुइ बांसिन भारा जायोब्ला हाबा होग्रानो न-गिरिनि PAN होनांगौ।",
        "भारा गावजानाय (rent agreement) आरो भारानि रसिद एबा बेंक रेकर्डफोर रैखा खालामना दोन।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "गोजाम आरो गोदान बेबस्थाखौ रुजु",
    "Needs your gross salary":
        "नोंथांनि गासै दरमाहा नांगौ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, सोलायनाय एबा बोसोरनि मोनसे बाहागोनि भारा, आरो ननि मालिका सोर, फोरमाननि फारिलाइनि थाखाय",
})
