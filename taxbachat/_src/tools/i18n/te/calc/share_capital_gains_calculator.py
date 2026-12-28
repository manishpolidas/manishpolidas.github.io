"""Telugu page te/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_TE = ("<b>వారసత్వం లేదా బహుమతి.</b> మీ ఖర్చు అంటే గత యజమాని చెల్లించినది, వారు ఉంచుకున్న కాలం మీదిగా లెక్కిస్తారు "
           "(ఆదాయపు పన్ను చట్టం, 2025, సెక్షన్ 73(1), పట్టిక క్రమం 1; సెక్షన్లు 2(101)(c), 90(9)-(10); పాత సెక్షన్లు 49(1), 2(42A)). "
           "31 జనవరి 2018 నియమం గత యజమాని కొనుగోలు తేదీ ప్రకారం వర్తిస్తుంది.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on te/<slug>/ only advance-tax-calculator has a Telugu page, so the other two go up a level.
_NEXT_TE = ('<b>తర్వాత ఏం చేయాలి:</b> <a href="../advance-tax-calculator/">లాభాలపై ముందస్తు పన్ను పడవచ్చు</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">ఏ ITR ఫారం? (స్వల్పకాలిక లాభాలు, లేదా ₹1.25 లక్షలకు మించిన దీర్ఘకాలిక లాభాలు ఉంటే సాధారణంగా ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">బ్రోకర్ స్టేట్‌మెంట్ ఉందా?</a>')

PAGE = dict(
    name="షేర్ల మూలధన లాభాలు (capital gains) కాలిక్యులేటర్",
    title=f"షేర్ల మూలధన లాభాల కాలిక్యులేటర్: STCG, LTCG, ₹1.25 లక్షల మినహాయింపు, తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="అమ్మిన షేర్లు నమోదు చేయండి: ప్రతి అమ్మకంపై లాభం లేదా నష్టం, స్వల్పకాలికమా దీర్ఘకాలికమా, ₹1.25 లక్షల పన్ను లేని పరిమితి, 2018 ఖర్చు నియమం, "
         "మీ ఇతర ఆదాయానికి పైన పడే పన్ను.",
    blurb="అమ్మిన షేర్లపై లాభం లేదా నష్టం, స్వల్పకాలికమా దీర్ఘకాలికమా, ₹1.25 లక్షల మినహాయింపు, పన్ను.",
    h1="షేర్ల మూలధన లాభాలు (capital gains) కాలిక్యులేటర్",
    lede="మీరు అమ్మిన షేర్లు నమోదు చేయండి: ఎప్పుడు కొన్నారు, ఎప్పుడు అమ్మారు, ఎన్ని, రెండు ధరలు. ప్రతి అమ్మకంపై లాభం లేదా నష్టం, అది స్వల్పకాలికమా "
         "దీర్ఘకాలికమా, అందులో ఎంత పన్ను లేనిది, మీ ఇతర ఆదాయానికి పైన దానిపై ఎంత పన్ను పడుతుందో కనిపిస్తుంది.",
    small="షేర్లను భారతీయ ఎక్స్ఛేంజీలో STT కట్టి అమ్మారని, మీరు వాటిని ట్రేడర్‌లా కాకుండా పెట్టుబడిదారుగా ఉంచుకున్నారని, మీ అమ్మకాలన్నీ "
          "ఒకే పన్ను సంవత్సరంలో ఉన్నాయని అనుకున్నాం. రేట్లు 23 జూలై 2024 నుంచి జరిగిన అమ్మకాలకు. " + SHORT,
    secs=[("షేర్లపై పన్ను ఎలా లెక్కిస్తారు", [
        "లాభం: అమ్మకం మొత్తం, మైనస్ అమ్మకపు బ్రోకరేజ్, ఇతర ఛార్జీలు, మైనస్ షేర్ల ఖర్చు (కొనుగోలు ఛార్జీలతో). STT తీసివేయరు.",
        "ఎన్ని నెలలు ఉంచారు: లిస్టెడ్ (listed) షేర్లు 12 నెలలకు మించి ఉంచితే దీర్ఘకాలికం, లిస్ట్ కాని (unlisted) షేర్లు 24 నెలలకు మించి. "
        "కాలపరిమితి చివరి రోజున అమ్మినా అది ఇంకా స్వల్పకాలికమే.",
        "2018 నియమం: 1 ఫిబ్రవరి 2018 కి ముందు కొన్న లిస్టెడ్ షేర్ల ఖర్చు, మీరు ఇచ్చిన ధర, (31 జనవరి 2018 ధర, అమ్మకపు ధరలో తక్కువది) "
        "వీటిలో ఏది ఎక్కువైతే అది.",
        "నష్టం సర్దుబాటు: స్వల్పకాలిక నష్టం ఏ లాభంతోనైనా, దీర్ఘకాలిక నష్టం దీర్ఘకాలిక లాభంతో మాత్రమే. మిగిలిన నష్టం రిటర్న్ సమయానికి ఫైల్ చేస్తే 8 ఏళ్లు ముందుకు వెళ్తుంది.",
        "₹1.25 లక్షల మినహాయింపు: లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై దీర్ఘకాలిక లాభంలో మొదటి ₹1,25,000 ప్రతి సంవత్సరం పన్ను లేనిది. ఇది సంవత్సరంలోని అన్ని అమ్మకాలకు, ఫండ్లకు కలిపి ఒకే పరిమితి.",
        "పన్ను: లిస్టెడ్ షేర్ల స్వల్పకాలిక లాభంపై 20%, దీర్ఘకాలికంపై 12.5%. లిస్ట్ కాని షేర్ల స్వల్పకాలిక లాభం మీ ఆదాయంలో కలిసి స్లాబ్ రేటుపై. "
        "ఆపై సర్‌ఛార్జ్ (surcharge), ఈ లాభాలపై 15% వరకు పరిమితం, 4% సెస్ (cess)."]),
          ("గుర్తుంచుకోండి", [
        "₹1.25 లక్షలు, 2018 నియమం, సర్‌ఛార్జ్ 15% పరిమితి పాత, కొత్త రెండు విధానాల్లోనూ ఒకటే. కొత్త విధానంలో 87A రిబేట్ (rebate) "
        "ఈ లాభాలపై పన్నును తగ్గించదు.",
        "నివాసి ఇతర ఆదాయం ప్రాథమిక మినహాయింపు పరిమితి కంటే తక్కువైతే, మిగిలిన భాగం ముందుగా లాభం నుంచి తీసివేస్తారు.",
        "డీమ్యాట్ ఖాతాలోని షేర్లు కొన్న క్రమంలోనే అమ్మినట్టు లెక్క (ముందు వచ్చినది, ముందు వెళ్తుంది). వేర్వేరు రోజుల్లో కొంటే ప్రతి విడతకు విడిగా ఒక వరుస నమోదు చేయండి.",
        "వారసత్వంగా లేదా బహుమతిగా వచ్చిన షేర్లు: గత యజమాని ఖర్చు, వారు ఉంచుకున్న కాలం మీదిగా లెక్కిస్తారు.",
        "ఇంట్రాడే, F&O లావాదేవీలు వ్యాపార ఆదాయం, మూలధన లాభాలు కాదు. 2026-27 నుంచి కంపెనీ బైబ్యాక్ (buyback) కూడా మూలధన లాభమే: దాన్ని బైబ్యాక్ ధరకు అమ్మకంగా నమోదు చేయండి."])])

W = {
    "Jan": "జనవరి", "Feb": "ఫిబ్రవరి", "Mar": "మార్చి", "Apr": "ఏప్రిల్", "Jun": "జూన్", "Jul": "జూలై", "Aug": "ఆగస్టు",
    "Sep": "సెప్టెంబర్", "Oct": "అక్టోబర్", "Nov": "నవంబర్", "Dec": "డిసెంబర్",
    "the purchase date": "కొనుగోలు తేదీ", "the sale date": "అమ్మకం తేదీ", "the quantity": "సంఖ్య",
    "the buy price": "కొన్న ధర", "the sell price": "అమ్మిన ధర",
    "long-term, 12.5% over ₹1.25 lakh": "దీర్ఘకాలికం, ₹1.25 లక్షలకు పైన 12.5%", "short-term, 20%": "స్వల్పకాలికం, 20%",
    "long-term, 12.5%": "దీర్ఘకాలికం, 12.5%", "short-term, slab rate": "స్వల్పకాలికం, స్లాబ్ రేటు",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "మీకు ఎలా వచ్చాయి",
    "Did you buy the shares you sold, or inherit them?": "అమ్మిన షేర్లు మీరు కొన్నారా, వారసత్వంగా వచ్చాయా?",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>కొన్నాను</b>: మీ సొంత కొనుగోలు తేదీ, ధర నమోదు చేయండి. <b>వారసత్వంగా, బహుమతిగా లేదా వీలునామా ద్వారా వచ్చాయి</b>: గత యజమాని కొనుగోలు తేదీ, ఖర్చు నమోదు చేయండి, ఎందుకంటే వారు ఉంచుకున్న కాలం, ఖర్చు మీవిగా లెక్కిస్తారు."
        "",
    "Bought them": "కొన్నాను", "Inherited, or got by gift or will": "వారసత్వంగా, బహుమతిగా లేదా వీలునామా ద్వారా వచ్చాయి",
    "Your sales": "మీ అమ్మకాలు", "Sale": "అమ్మకం",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "మీరు అమ్మిన ప్రతి కొనుగోలుకు ఒక వరుస. వేర్వేరు రోజుల్లో కొన్న షేర్లు అమ్మారా? ప్రతి రోజుకు ఒక వరుస చేర్చండి.",
    "Share name": "షేర్ పేరు", "Optional, to tell the sales apart": "ఐచ్ఛికం, అమ్మకాలను వేరుగా గుర్తించడానికి",
    "Kind of share": "షేర్ రకం", "Listed share, bought and sold on an exchange": "లిస్టెడ్ షేర్, ఎక్స్ఛేంజీలో కొని అమ్మినది",
    "Listed share, STT not paid when you bought it": "లిస్టెడ్ షేర్, కొన్నప్పుడు STT కట్టలేదు", "Unlisted share": "లిస్ట్ కాని షేర్",
    "Bought on": "కొన్న తేదీ", "Sold on": "అమ్మిన తేదీ", "Quantity": "సంఖ్య", "Number of shares sold": "అమ్మిన షేర్ల సంఖ్య",
    "Buy price a share": "ఒక్కో షేర్ కొన్న ధర", "₹, without charges. 0 for bonus shares.": "₹, ఛార్జీలు లేకుండా. బోనస్ షేర్లకు 0.",
    "Sell price a share": "ఒక్కో షేర్ అమ్మిన ధర", "₹, without charges": "₹, ఛార్జీలు లేకుండా",
    "Charges and the 2018 price": "ఛార్జీలు, 2018 ధర",
    "Charges when buying": "కొనేటప్పుడు ఛార్జీలు", "Brokerage, stamp duty, GST on them. Leave out STT.": "బ్రోకరేజ్, స్టాంప్ డ్యూటీ, వాటిపై GST. STT వదిలేయండి.",
    "Charges when selling": "అమ్మేటప్పుడు ఛార్జీలు", "Brokerage, DP charges, GST on them. Leave out STT.": "బ్రోకరేజ్, DP ఛార్జీలు, వాటిపై GST. STT వదిలేయండి.",
    "Price on 31 January 2018 a share": "31 జనవరి 2018 న ఒక్కో షేర్ ధర",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "1 ఫిబ్రవరి 2018 కి ముందు కొన్న లిస్టెడ్ షేర్లకు మాత్రమే: ఆ రోజు కోట్ అయిన అత్యధిక ధర",
    "Add another sale": "ఇంకో అమ్మకం చేర్చండి",
    "Your income": "మీ ఆదాయం", "Your other taxable income this year": "ఈ సంవత్సరం మీ ఇతర పన్ను విధించదగిన ఆదాయం",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "జీతం, వడ్డీ, అద్దె మొదలైనవి మినహాయింపుల తర్వాత, ఈ లాభాలు కాకుండా. లేకపోతే 0.",
    "Tax regime": "పన్ను విధానం",     "Where you live for tax": "పన్ను కోసం మీరు ఎక్కడి నివాసి",
    "The rest of your year": "మీ సంవత్సరంలో మిగతాది",
    "Other long-term gains on listed shares and equity funds this year": "ఈ సంవత్సరం లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై ఇతర దీర్ఘకాలిక లాభాలు",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "వేరే చోట అమ్మినవి. ₹1.25 లక్షల పన్ను లేని పరిమితి అన్నిటికీ కలిపి ఒకటే.",
    "Other short-term gains on listed shares and equity funds this year": "ఈ సంవత్సరం లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై ఇతర స్వల్పకాలిక లాభాలు",
    "Taxed at 20%": "20% పన్ను",
    "Long-term capital losses brought forward": "ముందుకు తెచ్చిన దీర్ఘకాలిక మూలధన నష్టాలు",
    "From returns for the last 8 years, filed on time": "గత 8 ఏళ్ల రిటర్న్‌ల నుంచి, సమయానికి ఫైల్ చేసినవి",
    "Short-term capital losses brought forward": "ముందుకు తెచ్చిన స్వల్పకాలిక మూలధన నష్టాలు",
    "Can meet any capital gain": "ఏ మూలధన లాభంతోనైనా సర్దుబాటు చేయవచ్చు",
    "Previous owner’s purchase date": "గత యజమాని కొనుగోలు తేదీ", "Previous owner’s cost a share": "గత యజమాని ఒక్కో షేర్ ఖర్చు",
    "Previous owner’s charges when buying": "గత యజమాని కొనేటప్పుడు ఛార్జీలు",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "లాభం, పన్ను చూడటానికి ఒక అమ్మకం చేర్చండి.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "ఒక అమ్మకం చేర్చండి: మీరు కొన్న, అమ్మిన తేదీలు, సంఖ్య, రెండు ధరలు.",
    "No tax": "పన్ను లేదు", "<em>No tax</em> on these sales": "ఈ అమ్మకాలపై <em>పన్ను లేదు</em>",
    "Losses cancel the gains.": "నష్టాలు లాభాలను రద్దు చేస్తాయి.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "లాభాలు లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై దీర్ఘకాలిక లాభాలు, సంవత్సరానికి ₹1.25 లక్షల పన్ను లేని పరిమితిలోనే ఉన్నాయి.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "మీ ఇతర ఆదాయం తక్కువ కాబట్టి వాడని ప్రాథమిక మినహాయింపు లేదా రిబేట్ పన్నును కవర్ చేస్తుంది.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై మీ దీర్ఘకాలిక లాభాలు ₹1.25 లక్షల ఉచిత పరిమితిలోనే ఉన్నాయి.",
    "Held": "ఉంచిన కాలం", "Taxed as": "పన్ను రకం", "Cost": "ఖర్చు", "Sale value less charges": "అమ్మకం విలువ మైనస్ ఛార్జీలు", "Gain or loss": "లాభం లేదా నష్టం",
    "Short-term, listed shares (20%)": "స్వల్పకాలికం, లిస్టెడ్ షేర్లు (20%)", "Short-term, unlisted shares (your slab rate)": "స్వల్పకాలికం, లిస్ట్ కాని షేర్లు (మీ స్లాబ్ రేటు)",
    "Long-term, listed shares": "దీర్ఘకాలికం, లిస్టెడ్ షేర్లు", "Long-term, unlisted shares (12.5%)": "దీర్ఘకాలికం, లిస్ట్ కాని షేర్లు (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "దీర్ఘకాలికం, ₹1.25 లక్షలకు పైన 12.5%", "Short-term, 20%": "స్వల్పకాలికం, 20%",
    "Long-term, 12.5%": "దీర్ఘకాలికం, 12.5%", "Short-term, slab rate": "స్వల్పకాలికం, స్లాబ్ రేటు",
    "Of which tax-free, up to ₹1.25 lakh a year": "అందులో పన్ను లేనిది, సంవత్సరానికి ₹1.25 లక్షల వరకు",
    "Your tax with these gains": "ఈ లాభాలతో మీ పన్ను", "Your tax without them": "అవి లేకుండా మీ పన్ను", "Extra tax": "అదనపు పన్ను",
    "Next steps:": "తర్వాత ఏం చేయాలి:", "Gains can mean advance tax": "లాభాలపై ముందస్తు పన్ను పడవచ్చు",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "ఏ ITR ఫారం? (స్వల్పకాలిక లాభాలు, లేదా ₹1.25 లక్షలకు మించిన దీర్ఘకాలిక లాభాలు ఉంటే సాధారణంగా ITR-2)",
    "Got a broker statement?": "బ్రోకర్ స్టేట్‌మెంట్ ఉందా?",
    _NEXT_EN: _NEXT_TE,
    "Inherited or gifted.": "వారసత్వం లేదా బహుమతి.", _INH: _INH_TE,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_TE.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“ఛార్జీలు, 2018 ధర” కింద 31 జనవరి 2018 అత్యధిక ధర చేర్చండి, మీ ఖర్చు పెరగవచ్చు, దాంతో లాభం తగ్గుతుంది.",
    "Other gains you entered": "మీరు నమోదు చేసిన ఇతర లాభాలు", "Losses set off": "సర్దుబాటు చేసిన నష్టాలు",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "స్వల్పకాలిక నష్టం ఏ లాభంతోనైనా, దీర్ఘకాలిక నష్టం దీర్ఘకాలిక లాభాలతో మాత్రమే. ముందుకు తెచ్చిన నష్టాలూ అలాగే.",
    "Tax-free long-term gains on listed shares and equity funds": "లిస్టెడ్ షేర్లు, ఈక్విటీ ఫండ్లపై పన్ను లేని దీర్ఘకాలిక లాభాలు",
    "Tax on your income and these gains": "మీ ఆదాయం, ఈ లాభాలపై పన్ను",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "స్లాబ్‌లు, ప్రత్యేక రేట్లు, రిబేట్, సర్‌ఛార్జ్, సెస్, స్లాబ్ కాలిక్యులేటర్ వాడే అదే ఇంజిన్‌తో లెక్కించినవి",
    "Less tax without them": "తీసివేయండి: అవి లేకుండా పన్ను", "Your other income, and any other gains you entered": "మీ ఇతర ఆదాయం, మీరు నమోదు చేసిన ఇతర లాభాలు",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (సెక్యూరిటీస్ ట్రాన్సాక్షన్ ట్యాక్స్) లాభం నుంచి తీసివేయరు. స్వల్పకాలిక లాభాలకు అమ్మకంపై STT ఉండాలి; లిస్టెడ్ షేర్లపై దీర్ఘకాలిక లాభాలకు కొనుగోలుపై కూడా ఉండాలి, ప్రభుత్వం నోటిఫై చేసిన మినహాయింపులు తప్ప. రేట్లు 23 జూలై 2024 నుంచి జరిగిన అమ్మకాలకు."
        "",
    "Bought": "కొన్నది", "Sold": "అమ్మినది",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "అమ్మకం $1"),
    (r"^Trade (\d+)$", "లావాదేవీ $1"),
    (r"^Table: (.+) \(scrollable\)$", "పట్టిక: $1 (స్క్రోల్ చేయండి)"),
    (r"^1 month$", "1 నెల"),
    (r"^(\d+) months?$", "$1 నెలలు"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1, $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1, $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "అమ్మకం $1 ఇంకా లెక్కలోకి రాలేదు: $2 చేర్చండి."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "అమ్మకం $1: అమ్మకం తేదీ కొనుగోలు తేదీ కంటే ముందు ఉంది. రెండు తేదీలు సరిచూడండి."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "అమ్మకం $1 23 జూలై 2024 కి ముందుది, ఈనాటి మూలధన లాభాల రేట్లు అప్పటి నుంచే మొదలయ్యాయి. ఈ కాలిక్యులేటర్ ఆ తేదీన లేదా ఆ తర్వాత జరిగిన అమ్మకాలకు."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "మీ అమ్మకాలు వేర్వేరు పన్ను సంవత్సరాల్లో ఉన్నాయి ($1). ప్రతి సంవత్సరానికి సొంత ₹1.25 లక్షల మినహాయింపు, స్లాబ్‌లు ఉంటాయి, కాబట్టి ఒకసారి ఒక సంవత్సరం అమ్మకాలు నమోదు చేయండి."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "ఈ అమ్మకాలపై పన్ను: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> నష్టం, కాబట్టి పన్ను లేదు"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "ఇది మీకు వచ్చిన $2 లాభంలో $1."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "గడువు తేదీలోగా రిటర్న్ ఫైల్ చేస్తే $1 నష్టం 8 ఏళ్లు ముందుకు వెళ్తుంది."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "ఈ అమ్మకం పన్ను సంవత్సరం $1 తర్వాతది; అంకెలు $2 స్లాబ్‌లతో."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>అమ్మకం $1 1 ఫిబ్రవరి 2018 కి ముందు కొన్నది.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "అమ్మకం $1 1 ఫిబ్రవరి 2018 కి ముందు కొన్నది."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>అమ్మకం $1:</b> $2"),
    (r"^Sale (\d+):$", "అమ్మకం $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 జనవరి 2018 విలువ వల్ల ఖర్చు $1 నుంచి $2 కి పెరిగింది."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>అమ్మకం $1 దీర్ఘకాలికం కావడానికి $2 రోజులు తక్కువ.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "అమ్మకం $1 దీర్ఘకాలికం కావడానికి $2 రోజులు తక్కువ."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 న లేదా ఆ తర్వాత అమ్మితే, లాభంపై 20% బదులు 12.5% పన్ను పడేది."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1; ఖర్చు $2. $3 ఉంచారు: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 అమ్మకం$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 ఛార్జీలు = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ", మైనస్ $1 ఛార్జీలు"),
    (r"^, raised to " + A + r" for 31 January 2018$", ", 31 జనవరి 2018 కోసం $1 కి పెరిగింది"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "దీర్ఘకాలికం $1, స్వల్పకాలికం $2. ఇవి అవే పరిమితుల్లో లెక్కకు వస్తాయి."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "సంవత్సరంలో మొదటి $1 (ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 198; ఇంతకు ముందు 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 లో నా షేర్ల అమ్మకాలపై పన్ను: $3 లాభంపై $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "లిస్టెడ్‌గా తీసుకున్నాం",
    "Regime and residence":
        "విధానం, నివాసం",
    "New, resident":
        "కొత్తది, నివాసి",
    "Inherited, a gift?":
        "వారసత్వంగా వచ్చిందా, బహుమతా?",
})
