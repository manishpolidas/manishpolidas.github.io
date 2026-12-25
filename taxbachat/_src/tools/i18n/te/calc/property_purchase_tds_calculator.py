"""Telugu page te/property-purchase-tds-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_payer.py (_prop: the form and the page), static/t/tdsp-prop.js (the results) and
static/t/tdsp-common.js (the Form 141 due date; its short dates, "10 Feb 2027", go through the share page's pattern)."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE

Y = C.TAX_YEAR
_SDV = "స్టాంప్ డ్యూటీ విలువ"   # stamp duty value

PAGE = dict(
    name="ఆస్తి కొనుగోలుపై TDS",
    title=f"ఆస్తి కొనుగోలుపై TDS కాలిక్యులేటర్ (కొనేవారి కోసం), తెలుగులో | {C.SITE_NAME}",
    desc="నివాసి నుంచి ఇల్లు, ఫ్లాట్ లేదా ప్లాట్ కొంటున్నారా? ప్రతి వాయిదాపై 1% TDS, ప్రతి కొనుగోలుదారు వాటా, అమ్మేవారికి వచ్చే మొత్తం, "
         "Form 141 గడువు తేదీ చూడండి.",
    blurb="నివాసి నుంచి ఆస్తి కొంటున్నారా? ప్రతి వాయిదాపై 1% TDS, ప్రతి కొనుగోలుదారు వాటా, అమ్మేవారికి వచ్చే మొత్తం, Form 141 "
          "గడువు తేదీలు.",
    h1="ఆస్తి కొనుగోలుపై TDS కాలిక్యులేటర్: కొనేవారికి 1% TDS",
    lede=f"మీరు నివాసి నుంచి ఇల్లు, ఫ్లాట్ లేదా ప్లాట్ కొంటుంటే, ధర లేదా {_SDV} ₹50 లక్షలు లేదా ఎక్కువ అయితే, అమ్మేవారికి "
         "డబ్బు ఇచ్చే ముందు రెండింటిలో ఏది ఎక్కువైతే దానిలో 1% కట్ చేస్తారు. ధర, కొనుగోలుదారులు, అమ్మేవారు, ప్రతి చెల్లింపు నమోదు చేసి, TDS, "
         "అమ్మేవారికి వచ్చే మొత్తం, జమ గడువు తేదీ చూడండి.",
    small=f"పన్ను సంవత్సరం {Y}, నివాసి అమ్మేవారి నుంచి ఇల్లు, ఫ్లాట్ లేదా వ్యవసాయేతర భూమి కొనుగోలు. ఆలస్యంగా కట్ చేసినా జమ చేసినా వడ్డీ, ఫీజు ఇక్కడ "
          "లెక్కించలేదు. " + SHORT,
    secs=[("లెక్క ఎలా", [
        f"<b>ధర, {_SDV} సరిచూడండి.</b> ధర లేదా {_SDV} ₹50 లక్షలు లేదా ఎక్కువ అయితే TDS పడుతుంది, అది రెండింటిలో ఏది ఎక్కువైతే "
        "దానిలో 1%, మొత్తం మొత్తంపై, ₹50 లక్షలకు పైన ఉన్న భాగంపై మాత్రమే కాదు. ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 393(1), పట్టిక "
        "(Table) item 3(i) (పాత సెక్షన్ 194IA), దాని Note 3; Finance Act, 2026 లోని సెక్షన్ 84(a) ఈ Note ను 1 ఏప్రిల్ 2026 నుంచి item "
        "3(i) కి వర్తింపజేస్తుంది. గ్రామీణ ప్రాంత వ్యవసాయ భూమిపై వర్తించదు; అమ్మేవారు ప్రవాసి అయినా వర్తించదు.",
        f"<b>ప్రతి చెల్లింపుపై రేటు వేయండి.</b> ప్రతి వాయిదాలో 1%, టోకెన్, అడ్వాన్స్ కూడా. {_SDV} ఎక్కువైన చోట, ప్రతి చెల్లింపు TDS దాని "
        f"ప్రకారం పెరుగుతుంది: {_SDV} లో ఆ చెల్లింపు వాటా. ఏ అమ్మేవారికైనా PAN లేకపోతే లేదా నిష్క్రియం (inoperative) అయితే, ఆ అమ్మేవారి "
        "వాటాపై 20% (సెక్షన్ 397).",
        "<b>పంచండి.</b> ప్రతి కొనుగోలుదారు తమ వాటాపై TDS కట్ చేస్తారు; ప్రతి అమ్మేవారి వాటాపై PAN విడిగా చూస్తారు.",
        "<b>జమ చేయండి.</b> కట్ చేసిన నెల ముగిసిన 30 రోజుల్లోగా, ఇ-ఫైలింగ్ పోర్టల్‌లో Form 141 చలాన్-కమ్-స్టేట్‌మెంట్ ద్వారా. TAN "
        "అవసరం లేదు. అమ్మేవారు TDS సర్టిఫికెట్‌ను TRACES పోర్టల్ నుంచి డౌన్‌లోడ్ చేసుకోవచ్చు (Form 141 FAQs 11, 22)."]),
          ("ఉదాహరణ", [
        "₹75 లక్షలు, ₹25 లక్షల మూడు వాయిదాల్లో. ధర ₹50 లక్షలకు పైన ఉంది, కాబట్టి ప్రతి వాయిదాపై 1%: ₹25,000 కట్ చేసి అమ్మేవారికి "
        "₹24,75,000 ఇస్తారు, మొత్తం ₹75,000 TDS. ఇద్దరు సమాన కొనుగోలుదారులు ఉంటే ప్రతి వాయిదా నుంచి ఒక్కొక్కరు ₹12,500 కట్ చేస్తారు."]),
          ("ప్రత్యేక పరిస్థితులు", [
        f"<b>ధర ₹49 లక్షలు, {_SDV} ₹52 లక్షలు.</b> {_SDV} ₹50 లక్షలు లేదా ఎక్కువ, కాబట్టి TDS పడుతుంది: ₹52 లక్షలలో 1%, ₹52,000, "
        "మీరు అమ్మేవారికి ₹49 లక్షల నుంచి ₹52,000 తీసేసి ఇచ్చినా.",
        f"<b>ధర ₹60 లక్షలు, {_SDV} ₹55 లక్షలు.</b> ధర ఎక్కువ, కాబట్టి TDS ₹60 లక్షలలో 1%, ₹60,000.",
        "<b>ప్రతి కొనుగోలుదారు వాటా ₹50 లక్షల కంటే తక్కువ, కానీ మొత్తం ఎక్కువ.</b> పరిమితిని కొనుగోలుదారులందరూ అమ్మేవారందరికీ కలిపి ఇచ్చిన "
        "మొత్తంపై చూస్తారు (Note 1), కాబట్టి ప్రతి కొనుగోలుదారు తమ వాటాపై TDS కట్ చేస్తారు.",
        "<b>ప్రవాసి (NRI) అమ్మేవారు.</b> వేరే నియమం, మూలధన లాభాల రేటుపై: "
        '<a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ఆస్తి TDS కాలిక్యులేటర్</a> (ఇంగ్లీష్‌లో) చూడండి.',
        "<b>గ్రామీణ ప్రాంత వ్యవసాయ భూమి</b> పై ఈ TDS పడదు.",
        "ఆలస్యంగా కట్ చేసినా జమ చేసినా వడ్డీ, లేట్ ఫీజు ఇక్కడ లెక్కించలేదు; పాత రేట్లు నెలకు 1%, 1.5%, ప్రస్తుత నియమాలు చూడండి."]),
          ("ప్రశ్నలు", [
        "<b>TAN కావాలా?</b> అవసరం లేదు. వ్యక్తులు ఇ-ఫైలింగ్ పోర్టల్‌లో Form 141 చలాన్-కమ్-స్టేట్‌మెంట్ ఫైల్ చేస్తారు.",
        "<b>TDS భారం ఎవరిపై?</b> అమ్మేవారిపై. మీరు ధర నుంచి TDS తీసేసి వారికి ఇస్తారు, వారు తమ రిటర్న్‌లో TDS క్లెయిమ్ చేస్తారు.",
        f"<b>TDS {_SDV} పై పడుతుందా, ధరపైనా?</b> ఏది ఎక్కువైతే దానిపై (సెక్షన్ 393(1) Table item 3(i), Note 3). {_SDV} నమోదు చేయండి, "
        "ఈ కాలిక్యులేటర్ ఎక్కువ అంకెను తీసుకుంటుంది."])])

# Fragments the patterns below capture.
W = {
    "1% of each payment": "ప్రతి చెల్లింపులో 1%",
    "20% on a seller with no PAN, 1% on the rest": "PAN లేని అమ్మేవారిపై 20%, మిగతావారిపై 1%",
}

E = {
    # property-purchase-tds-calculator: the form (tools/tds_payer.py _prop)
    "The property": "ఆస్తి",
    "Price you pay, in all": "మీరు కట్టే మొత్తం ధర", "As in the agreement": "ఒప్పందంలో ఉన్నట్టు",
    "Stamp duty value": _SDV,
    "The state’s value, from the registration papers. TDS is on this if it is more than the price. Blank: same as the price":
        "రిజిస్ట్రేషన్ పత్రాల్లోని రాష్ట్ర విలువ. ధర కంటే ఎక్కువైతే TDS దీనిపై. ఖాళీగా వదిలితే: ధరే",
    "What is it?": "ఇది ఏమిటి?", "House, flat, shop or plot": "ఇల్లు, ఫ్లాట్, షాపు లేదా ప్లాట్",
    "Agricultural land in a rural area": "గ్రామీణ ప్రాంతంలో వ్యవసాయ భూమి",
    "Is the seller a resident?": "అమ్మేవారు నివాసా?", "Resident in India": "భారతదేశ నివాసి", "Non-resident (NRI)": "ప్రవాసి (NRI)",
    "Sellers": "అమ్మేవారు", "Seller": "అమ్మేవారు", "Add a seller": "అమ్మేవారిని చేర్చండి",
    "Share of the price (%)": "ధరలో వాటా (%)", "Blank: shared equally": "ఖాళీగా వదిలితే: సమానంగా",
    "Valid PAN": "చెల్లుబాటయ్యే PAN", "No PAN or inoperative": "PAN లేదు లేదా నిష్క్రియం",
    "Buyers (you and co-buyers)": "కొనుగోలుదారులు (మీరు, సహ-కొనుగోలుదారులు)", "Buyer": "కొనుగోలుదారు", "Add a buyer": "కొనుగోలుదారును చేర్చండి",
    "Payments (instalments)": "చెల్లింపులు (వాయిదాలు)", "Payment": "చెల్లింపు", "Add a payment": "చెల్లింపు చేర్చండి",
    "Date": "తేదీ", "Amount": "మొత్తం",
    "Token, advance and each instalment. Blank: the whole price is paid at once, with no date.":
        "టోకెన్, అడ్వాన్స్, ప్రతి వాయిదా. ఖాళీగా వదిలితే: మొత్తం ధర ఒకేసారి, తేదీ లేకుండా.",
    f"Property TDS, tax year {Y}": f"ఆస్తి TDS, పన్ను సంవత్సరం {Y}",
    "Enter the price to see the TDS.": "TDS చూడటానికి ధర నమోదు చేయండి.",
    # property-purchase-tds-calculator: results (static/t/tdsp-prop.js)
    "Enter the price you pay.": "మీరు కట్టే ధర నమోదు చేయండి.",
    "No TDS on agricultural land in a rural area": "గ్రామీణ ప్రాంత వ్యవసాయ భూమిపై TDS లేదు",
    "This TDS is for houses, flats, shops and other land. Check that the land is rural agricultural land under the Act’s definition.":
        "ఈ TDS ఇళ్లు, ఫ్లాట్లు, షాపులు, ఇతర భూమికి. చట్టం నిర్వచనం ప్రకారం భూమి గ్రామీణ వ్యవసాయ భూమా అని సరిచూడండి.",
    "An NRI seller is a different rule": "NRI అమ్మేవారికి వేరే నియమం",
    "Deduct at the capital gains rate, not 1%. See the NRI property TDS calculator.":
        "1% కాదు, మూలధన లాభాల రేటుపై కట్ చేయండి. NRI ఆస్తి TDS కాలిక్యులేటర్ (ఇంగ్లీష్‌లో) చూడండి.",
    "No TDS: the price and the stamp duty value are under ₹50 lakh": f"TDS లేదు: ధర, {_SDV} రెండూ ₹50 లక్షల కంటే తక్కువ",
    "No TDS: the price is under ₹50 lakh": "TDS లేదు: ధర ₹50 లక్షల కంటే తక్కువ",
    "TDS applies when the price or the stamp duty value is ₹50 lakh or more, at 1% of whichever is higher.":
        f"ధర లేదా {_SDV} ₹50 లక్షలు లేదా ఎక్కువ అయితే TDS పడుతుంది, రెండింటిలో ఏది ఎక్కువైతే దానిలో 1%.",
    "Section 393(1) Table item 3(i) and its Note 3 of the Income-tax Act, 2025 (old 194IA). Information, not advice.":
        "ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 393(1) Table item 3(i), దాని Note 3 (పాత 194IA). సమాచారం, సలహా కాదు.",
    "Information, not advice.": "సమాచారం, సలహా కాదు.",
    "Each buyer’s share is under ₹50 lakh, but the whole price is not. The limit is tested on what all the buyers pay all the sellers together (Note 1 to Table item 3), so every buyer deducts.":
        "ప్రతి కొనుగోలుదారు వాటా ₹50 లక్షల కంటే తక్కువ, కానీ మొత్తం ధర కాదు. పరిమితిని కొనుగోలుదారులందరూ అమ్మేవారందరికీ కలిపి ఎంత ఇస్తారో దానిపై చూస్తారు (Table item 3 కి Note 1), కాబట్టి ప్రతి కొనుగోలుదారు TDS కట్ చేస్తారు."
        "",
    # the payments table
    "Paid to seller": "అమ్మేవారికి ఇచ్చినది", "Form 141 due": "Form 141 గడువు", "Add the date": "తేదీ చేర్చండి",
    "Total": "మొత్తం",
    # result rows and working
    "Price": "ధర", "Stamp duty value (TDS worked on this)": f"స్టాంప్ డ్యూటీ విలువ (TDS దీనిపై లెక్కించాం)",
    "TDS rate": "TDS రేటు", "1% (20% for a seller with no PAN)": "1% (PAN లేని అమ్మేవారికి 20%)",
    "Total TDS": "మొత్తం TDS", "Net paid to seller": "అమ్మేవారికి నికరంగా ఇచ్చినది",
    "Test": "పరీక్ష",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the stamp duty value":
        f"ధర లేదా స్టాంప్ డ్యూటీ విలువ ₹50 లక్షలు లేదా ఎక్కువ; ఎక్కువదైన స్టాంప్ డ్యూటీ విలువపై TDS",
    "Price or stamp duty value of ₹50 lakh or more; TDS on the higher, the price":
        f"ధర లేదా స్టాంప్ డ్యూటీ విలువ ₹50 లక్షలు లేదా ఎక్కువ; ఎక్కువదైన ధరపై TDS",
    "Rate": "రేటు", "1%, 20% where the seller gave no PAN (section 397)": "1%, అమ్మేవారు PAN ఇవ్వని చోట 20% (సెక్షన్ 397)",
    "Section 393(1) item 3(i)": "సెక్షన్ 393(1) item 3(i)",
    "Each payment, each seller’s share": "ప్రతి చెల్లింపు, ప్రతి అమ్మేవారి వాటా",
    # what to do (hint)
    "What to do.": "ఏం చేయాలి.",
    "Get each seller’s PAN before the first payment.": "మొదటి చెల్లింపుకు ముందే ప్రతి అమ్మేవారి PAN తీసుకోండి.",
    "Deduct from every payment, the token and advances too.": "ప్రతి చెల్లింపు నుంచి కట్ చేయండి, టోకెన్, అడ్వాన్స్‌ల నుంచి కూడా.",
    "Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.":
        "కట్ చేసిన నెల ముగిసిన 30 రోజుల్లోగా ఇ-ఫైలింగ్ పోర్టల్‌లో Form 141 చలాన్-కమ్-స్టేట్‌మెంట్ ద్వారా TDS జమ చేయండి. TAN అవసరం లేదు.",
    "Give the seller the certificate from the portal.": "పోర్టల్ నుంచి వచ్చిన సర్టిఫికెట్‌ను అమ్మేవారికి ఇవ్వండి.",
    "<b>What to do.</b><ol><li>Get each seller’s PAN before the first payment.</li><li>Deduct from every payment, the token and advances too.</li><li>Pay the TDS through the Form 141 challan-cum-statement on the e-filing portal within 30 days from the end of the month of deduction. No TAN is needed.</li><li>Give the seller the certificate from the portal.</li></ol>":
        "<b>ఏం చేయాలి.</b><ol><li>మొదటి చెల్లింపుకు ముందే ప్రతి అమ్మేవారి PAN తీసుకోండి.</li><li>ప్రతి చెల్లింపు నుంచి కట్ చేయండి, టోకెన్, అడ్వాన్స్‌ల నుంచి కూడా.</li><li>కట్ చేసిన నెల ముగిసిన 30 రోజుల్లోగా ఇ-ఫైలింగ్ పోర్టల్‌లో Form 141 చలాన్-కమ్-స్టేట్‌మెంట్ ద్వారా TDS జమ చేయండి. TAN అవసరం లేదు.</li><li>పోర్టల్ నుంచి వచ్చిన సర్టిఫికెట్‌ను అమ్మేవారికి ఇవ్వండి.</li></ol>"
        ""
        "",
    # notes
    "Shares do not add to 100%: they are scaled to 100%.": "వాటాలు కలిపి 100% కావడం లేదు: వాటిని 100% కి సరిపెట్టాం.",
    "The TDS worked out on the stamp duty value is more than a payment, so it is shown as the whole payment: check the stamp duty value you entered.":
        f"స్టాంప్ డ్యూటీ విలువపై లెక్కించిన TDS ఒక చెల్లింపు కంటే ఎక్కువ, కాబట్టి దాన్ని మొత్తం చెల్లింపుగా చూపించాం: మీరు నమోదు చేసిన స్టాంప్ డ్యూటీ విలువ సరిచూడండి.",
    "Add the date of each payment to see the Form 141 due dates.": "Form 141 గడువు తేదీలు చూడటానికి ప్రతి చెల్లింపు తేదీ చేర్చండి.",
    "Interest and fee for late deduction or deposit are not worked out here. Information, not advice.":
        "ఆలస్యంగా కట్ చేసినా జమ చేసినా వడ్డీ, ఫీజు ఇక్కడ లెక్కించలేదు. సమాచారం, సలహా కాదు.",
}

P = [
    # property-purchase-tds-calculator (static/t/tdsp-prop.js)
    (r'^Deduct at the capital gains rate, not 1%\. See the <a href="\.\./nri-property-tds-calculator/">NRI property TDS calculator</a>\.$',
     '1% కాదు, మూలధన లాభాల రేటుపై కట్ చేయండి. <a hreflang="en-IN" href="/taxbachat/nri-property-tds-calculator/">NRI ఆస్తి TDS కాలిక్యులేటర్</a> (ఇంగ్లీష్‌లో) చూడండి.'
     ''),
    (r"^(Seller|Buyer|Payment) (\d+)$", "$1 $2"),
    (r"^Buyer (\d+) TDS$", "కొనుగోలుదారు $1 TDS"),
    (r"^Buyer (\d+) TDS \(" + RATE + r"\)$", "కొనుగోలుదారు $1 TDS ($2)"),
    (r"^Seller (\d+) receives \(" + RATE + r"\)$", "అమ్మేవారు $1 కి వచ్చేది ($2)"),
    (r"^TDS in all: " + EM + A + EM2 + r"$", "మొత్తం TDS: $1$2$3"),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest), "
     r"scaled up to the stamp duty value\.$",
     f"$1 చెల్లింపులు, మొత్తం $2: అమ్మేవారికి $3 వస్తుంది. $4, {_SDV} ప్రకారం పెంచి."),
    (r"^(\d+) payments? totalling " + A + r": the seller gets " + A + r"\. (1% of each payment|20% on a seller with no PAN, 1% on the rest)\.$",
     "$1 చెల్లింపులు, మొత్తం $2: అమ్మేవారికి $3 వస్తుంది. $4."),
    (r"^The stamp duty value, " + A + r", is more than the price, so TDS is 1% of the stamp duty value: on each payment, its share of " + A
     + r"\. The seller still receives the price less this TDS\.$",
     f"{_SDV}, $1, ధర కంటే ఎక్కువ, కాబట్టి TDS {_SDV} లో 1%: ప్రతి చెల్లింపుపై, $2 లో దాని వాటా. అయినా అమ్మేవారికి ధర నుంచి "
     "ఈ TDS తీసేసే ఇస్తారు."),
    (r"^The payments add up to " + A + r", not the price " + A + r": check\.$", "చెల్లింపులు కలిపితే $1, ధర $2 కాదు: సరిచూడండి."),
    (r"^Property TDS: " + A + r" on a price of " + A + r" \(stamp duty value " + A + r"\)\. Seller receives " + A + r"\.$",
     f"ఆస్తిపై TDS: $2 ధరపై $1 ({_SDV} $3). అమ్మేవారికి $4 వస్తుంది."),
    (r"^Property TDS: " + A + r" on a price of " + A + r"\. Seller receives " + A + r"\.$",
     "ఆస్తిపై TDS: $2 ధరపై $1. అమ్మేవారికి $3 వస్తుంది."),
]
