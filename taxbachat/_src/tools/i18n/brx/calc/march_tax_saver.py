"""Bodo page brx/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.brx.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 मार्सनि सिगां खाजना खमायनाय",
    title=f"31 मार्सनि सिगां 80C आरो खाजना खमायनाय, बड़ो रावआव | {C.SITE_NAME}",
    desc="नाय 80C, 80D आरो NPS आव दासिम बेसेबां जायगा थादों, लाखिआब्ला बेसेबां बांसिन खाजना होनांगोन, आरो गोजाम बेबस्थायाव बेफोरखौ आबुंनायआ फायदा होयो नामा।",
    blurb="80C, 80D आरो NPS आव थानाय जायगा, आरो लाखिआब्ला खाजनानि लोकसान।",
    h1="31 मार्सनि सिगां खाजना खमायनाय (80C लोगो)",
    lede=f"खाजना बोसोर {Y} नि थाखाय सिगाङाव जेसेबां लाखिदों बेखौ लिर। बे बिलाइया सिमा फ्रोमबो थानाय जायगा, लांदां जायगा फ्रोमनिफ्राय खाजनानि लोकसान, आरो बेफोरखौ आबुंब्ला गोजाम बेबस्थाया सैथोनाथाय फायदा होयो नामा बेखौ दिन्थियो।",
    small=f"दरमाहानि आय दंनाय थाग्रा मानसिनि थाखाय, खाजना बोसोर {Y}। सान गोनायनायखौ नोंथांनि डिभाइसनि तारिखनिफ्राय खालामो। " + SHORT,
    secs=[("गोसो होनानै नाय", [
        "80C नि सिमा ₹1.5 लाख आरो बेयाव EPF, PPF, ELSS, जिउ बिमा, गथ'फोरनि टिउसन फि आरो न धारनि मूल रां सान खालामो। 80D आरो NPS नि जायगा गुबुन।",
        "बे गासै डिडाकसनफोर गोजाम बेबस्थायाव ल' मोनो। गोदान बेबस्थायाव खाजना खम जायोब्ला खाजना खमायनो ल' इनभेस्ट खालामनायनि फायदा गैया।",
        "खाजनानि थाखाय ल' जेरैबादि इनभेस्ट खालामनो नाङा जायनि लक-इन नोंथांहा सहायनो हाया।"])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, न दाहार, हेल्थ प्रिमियाम, NPS, बैसो। बेफोरनि जायखि जाया फिननायखौ सोलायनो हायो",
})
