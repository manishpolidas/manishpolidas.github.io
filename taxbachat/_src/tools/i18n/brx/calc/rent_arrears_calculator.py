"""Bodo page brx/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="बाकि भारानि खाजना".format(P=_P, K=_K),
    title="बाकि भारानि खाजना कैलकुलेटर (दफा 23, गोजाम 25A), बड़ो रावआव".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="भाराथाग्रानिफ्राय गोजाम बाकि भारा एबा मोनाखै थानाय भारा फिन मोनदोंना? गोसोथो {P} डिडाकसननि उनाव खाजना गोनां {K} बाहागो आरो मोननैबो बेबस्थायाव गुबुन खाजना नाय।".format(P=_P, K=_K),
    blurb="गोजाम बाकि एबा मोनाखै थानाय भारा फिन मोनदोंना? {P} खमायना खाजना गोनां बाहागो आरो फोरोबा बेबस्थायाव गुबुन खाजना नाय।".format(P=_P, K=_K),
    h1="बाकि भारानि खाजना कैलकुलेटर".format(P=_P, K=_K),
    lede="जाय नो गिरिफोरा गोजाम भारा गोरोबै मोनो, बेसोरनि थाखाय: भारा बांनाय एबा दावराय जानायनि उनावनि बाकि, एबा मोनाखै होनना नागारनाय आरो उनाव मोननाय भारा। रां आरो नोंथांनि गुबुन आय लिर, आरो बेसेबां रांआव खाजना गोनां आरो फोरोबा बेबस्थायाव बेसेबां गुबुन खाजना जागोन नाय।".format(P=_P, K=_K),
    small="जाय खाजना बोसोराव रां मोनदों बेनि बोसोरावनो बे रांआव खाजना गोनां जायो, ननि सम्पत्तिनिफ्राय आय महरै, गोसोथो {P} डिडाकसननि उनाव (दफा 23)। गुबुन खाजना जादों बे रांजों आरो गैयाब्ला नोंथांनि खाजनानि फारागस्रि, रिबेट, सारचार्ज आरो सेस लाना।".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("हिसाबआ माबोरै जायो", [
            "बाकि भारा, एबा उनाव मोननाय मोनाखै थानाय भारा, जाय खाजना बोसोराव रां मोनदों बेनि आय, भाराया जाय बोसोरनि बेनि नङा (आय खाजना आइन, 2025 नि दफा 23(1), गोजाम 25A)।".format(P=_P, K=_K),
            "जेबो बिल गैयाबालानो {P} खमायो (दफा 23(3)); गुबुन जेबो खमाया, धारनि सुदबो नङा, मिउनिसिपेल खाजनाबो नङा। थानाय {K} आव नोंथांनि स्लेब रेटजों खाजना गोनां जायो।".format(P=_P, K=_K),
            "सम्पत्तिया दा नोंथांनि नङाब्लाबो खाजनाया नोंथांनि सायावनो (दफा 23(2))। {P} डिडाकसनआ गोदान बेबस्थायावबो मोनो: दफा 202(2) आ बेखौ खारसिया।".format(P=_P, K=_K),
        ]),
        ("बेखौ नाय", [
            "मोनाखै भाराया बे बोसोरनि आयनिफ्राय बेब्लानो बाहिरै थायो जेब्ला आय खाजना नियम, 2026 नि नियम 21 नि सर्तफोरा आबुङो: थार भाराथाग्रा, भाराथाग्राया न नागारदों एबा बिखौ दिहुननो आगान लादों, आरो मोननो आइनारि आगान लादों एबा बेयो खामानि गैया। बेब्लानो खाजना गोनां जानाय भाराखौ फिन सान खालाम नाङा।".format(P=_P, K=_K),
            "बे रांखौ नोंथांनि रिटार्ननि Schedule HP आव दिन्थि, आरो भाराथाग्रानि होनायनि रेकर्ड आरो कोर्ट एबा गोरोबथायनि कागजफोर दोन।".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "गोरोबै मोननाय भारा",
    "Arrears of rent received":
        "मोननाय बाकि भारा",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "सिगांनि समनि भारा जायखौ भाराथाग्राया गोरोबै होदों, जेरै भारा बांनायनि उनावनि बाकि",
    "Unpaid rent recovered":
        "मोननाय मोनाखै थानाय भारा",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "जाय भाराखौ सिगांनि मोनसे बोसोरनि आयनिफ्राय मोनाखै होनना नागारदोंमोन आरो दा फिन मोनदों",
    "Do you still own the property?":
        "सम्पत्तिया दासिमबो नोंथांनिना?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "फान्दोंना एबा बिहुदोंना? बेबादिबो बे रांनि खाजनाया नोंथांनि सायावनो गोनां जागोन।",
    "Tax on rent received late":
        "गोरोबै मोननाय भारानि खाजना",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "खाजना नायनो मोननाय बाकि एबा मोनाखै थानाय भारा लिर।",
    "Tax on this year’s rent":
        "बे बोसोरनि भारानि खाजना",
    "With this rent, your tax for the year is the same in both regimes.":
        "बे भाराजों, बोसोरनि नोंथांनि खाजनाया मोननैबो बेबस्थायाव समान।",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "सम्पत्तिया दा नोंथांनि नङा, बेबादिबो बे रांआ नोंथांनिनो आय (दफा 23(2))।",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "बे रांनिफ्राय गुबुन जेबो खमाया: धारनि सुदबो नङा, मिउनिसिपेल खाजनाबो नङा।",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "मोनाखै थानाय भाराखौ बेयाव बेब्लासोलो सान खालाम जेब्ला बेखौ नियम 21 नि सिङाव सिगांनि मोनसे बोसोरनि आयनिफ्राय बाहिरै दोनदोंमोन। बेब्लानो बेयाव खाजना गोनां जादोंमोनब्ला, फिन सान खालाम नाङा।",
    "Received":
        "मोनदों",
    "Arrears and unpaid rent recovered":
        "बाकि आरो मोननाय मोनाखै थानाय भारा",
    "Section 23(3), no bills needed":
        "दफा 23(3), बिल नांगौ नङा",
    "Taxed as income from house property":
        "ननि सम्पत्तिनिफ्राय आय महरै खाजना गोनां",
    "Extra tax, new regime":
        "गुबुन खाजना, गोदान बेबस्था",
    "Extra tax, old regime":
        "गुबुन खाजना, गोजाम बेबस्था",
    "Without this rent":
        "बे भारा गैयाब्ला",
    "With this rent":
        "बे भाराजों",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 खमाय"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "ननि सम्पत्तिनिफ्राय आय महरै खाजना गोनां: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "खाजना बोसोर $2 आव $1 मोनदों, $3 खमायना (दफा 23(3))। गुबुन खाजना: गोदान बेबस्थायाव $4, गोजाम बेबस्थायाव $5।"),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "बे भाराजों, बोसोरनि नोंथांनि खाजनाया गोदान बेबस्थायाव $1 खम।"),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "बे भाराजों, बोसोरनि नोंथांनि खाजनाया गोजाम बेबस्थायाव $1 खम।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "आय खाजना आइन, 2025 नि दफा 23 आ बे रांआव बेखौ मोननाय खाजना बोसोरावनो खाजना गोनां खालामो, ननि सम्पत्तिनिफ्राय आय महरै, गोसोथो $1 डिडाकसननि उनाव।"),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "आय खाजना आइन, 2025 नि दफा 23 आ बे रांआव बेखौ मोननाय खाजना बोसोरावनो खाजना गोनां खालामो, ननि सम्पत्तिनिफ्राय आय महरै, गोसोथो $1 डिडाकसननि उनाव। 2026-27 नि सिगांनि खाजना बोसोरनि थाखाय बेनोसो नियमआ आय खाजना आइन, 1961 नि दफा 25A आव दं।"),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "खाजना बोसोर $1 नि नोंथांनि आयआव दाजाबदेरदों"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "बेजों खाजना $1, गैयाब्ला $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "गोरोबै मोननाय भारा $1, खाजना बोसोर $2: $4 खमायना $3 आव खाजना। गुबुन खाजना $5 (गोदान बेबस्था), $6 (गोजाम बेबस्था)।"),
]
