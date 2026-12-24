"""Telugu page te/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.te.ui import SHORT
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
    name="ఏకైక యజమాని, ఫర్మ్ లేదా కంపెనీ: పన్ను పోలిక",
    title=f"ఏకైక యజమాని, ఫర్మ్ లేదా కంపెనీ: పన్ను పోలిక, {Y} | {C.SITE_NAME}",
    desc=f"ఒకే వ్యాపార లాభంపై {Y} ఆదాయపు పన్ను చూడండి: ఏకైక యజమానిగా, భాగస్వామ్య ఫర్మ్ లేదా LLP గా, ప్రైవేట్ కంపెనీగా, యజమానులు డబ్బు తీసుకునేటప్పుడు పడే పన్నుతో కలిపి."
         "",
    blurb="ఒకే వ్యాపార లాభంపై ఏకైక యజమాని, భాగస్వామ్య ఫర్మ్ లేదా LLP, చిన్న ప్రైవేట్ కంపెనీ పన్ను, యజమానులు డబ్బు తీసుకునేటప్పుడు పడే పన్నుతో సహా.",
    h1="ఏకైక యజమాని, ఫర్మ్ లేదా కంపెనీ: పన్ను పోలిక",
    lede=f"ఒక సంవత్సరం వ్యాపార లాభం నమోదు చేయండి. పన్ను సంవత్సరం {Y} పన్ను చూడండి: మీరే ఏకైక యజమాని (sole proprietor) గా నడిపితే, "
         "భాగస్వామ్య ఫర్మ్ లేదా LLP గా, లేదా చిన్న ప్రైవేట్ కంపెనీగా నడిపితే, యజమానులు డబ్బు తీసుకునేటప్పుడు పడే పన్నుతో కలిపి. పన్ను మాత్రమే "
         "లెక్కించాం, ప్రతి నిర్మాణానికి ఉండే ఇతర ఖర్చులు కాదు.",
    small="ఇది సమాచారం, సలహా కాదు; ఇది ఆదాయపు పన్ను శాఖ లేదా ఏ ప్రభుత్వ సంస్థ కాదు. ఆదాయపు పన్ను మాత్రమే లెక్కించాం: కంప్లయన్స్, ఆడిట్, అకౌంటింగ్, "
          "బాధ్యత (liability) కాదు. ప్రతి యజమాని నివాసి వ్యక్తి అని, సమాన వాటాలు, ఒకే రకమైన ఇతర ఆదాయం ఉన్నాయని, ప్రతి యజమాని చౌకైన "
          "విధానం ఎంచుకుంటారని అనుకున్నాం. వ్యాపార నిర్మాణం ఎంచుకునే లేదా మార్చే ముందు చార్టర్డ్ అకౌంటెంట్‌ను కలవండి. " + SHORT,
    secs=[("ప్రతి నిర్మాణం లెక్క ఎలా", [
        "ఏకైక యజమాని: లాభం మొత్తం మీ వ్యాపార ఆదాయం, చౌకైన విధానంలో మీ స్లాబ్ రేట్లపై. టర్నోవర్ అంచనా పన్ను పథకం "
        "(presumptive scheme) పరిధిలో ఉండి, దాని లాభం (టర్నోవర్‌లో 6% లేదా 8%, వృత్తి రసీదుల్లో 50%) మీ నిజమైన లాభం కంటే తక్కువ "
        "అయితే, ఆ అంకె కూడా చూపిస్తాం.",
        f"ఫర్మ్ లేదా LLP: ఫర్మ్ మూలధనంపై వడ్డీ ({R['intMax']}% వరకు), పనిచేసే భాగస్వాముల జీతాన్ని సెక్షన్ 35(e) పరిమితి వరకు తీసివేస్తుంది: "
        f"బుక్ ప్రాఫిట్‌లో మొదటి {_inr(R['slab'])} పై {_inr(R['floor'])} లేదా {R['pct1']}%, ఏది ఎక్కువైతే అది, మిగతాదానిపై {R['pct2']}%. "
        f"మిగిలిన మొత్తంపై ఫర్మ్ {_FIRM_R} (సెస్‌తో) కడుతుంది; భాగస్వాములు జీతం, వడ్డీపై తమ స్లాబ్ రేట్లపై కడతారు (సెక్షన్ 26(2)(g)); లాభంలో "
        "వారి వాటా పన్ను లేనిది (షెడ్యూల్ III, క్రమం 2).",
        f"కంపెనీ: కంపెనీ డైరెక్టర్ల జీతం తీసివేసి, మిగతాదానిపై సెక్షన్ 200 కింద {_C2_R} (సెస్, సర్‌ఛార్జ్‌తో {_C2_ALL}) కడుతుంది, లేదా "
        "సాధారణ రేటు, అది తక్కువైతే. దాని పన్ను తర్వాత మిగిలిన డబ్బు డివిడెండ్‌గా పంచుతారు లేదా కంపెనీలో ఉంచుతారు. డైరెక్టర్లు జీతం "
        "(స్టాండర్డ్ డిడక్షన్ తర్వాత), డివిడెండ్‌పై తమ స్లాబ్ రేట్లపై పన్ను కడతారు. మీరు జీతం నమోదు చేయకపోతే, జీతం లేకుండా నుంచి లాభం మొత్తం వరకు, 1% "
        "దశల్లో ప్రతి విభజనను ప్రయత్నిస్తాం.",
        "పోలిక: మొత్తం అంటే వ్యాపారంపై పన్ను, దాని వల్ల యజమానులపై పడే అదనపు పన్ను. కంపెనీలో ఉంచిన డబ్బుపై ఒక్కసారే పన్ను పడింది, "
        "కాబట్టి దాన్ని విడిగా చూపిస్తాం: పంచితే ఇంకా పన్ను పడుతుంది."]),
          ("ఇంకా తెలుసుకోవాల్సినవి", [
        "ఇది ఆదాయపు పన్ను పోలిక మాత్రమే. రిజిస్ట్రేషన్, కంపెనీ లేదా LLP వార్షిక ఫైలింగ్, ఆడిట్, అకౌంటింగ్ ఫీజు, GST, LLP లేదా కంపెనీ ఇచ్చే "
        "పరిమిత బాధ్యత ఇందులో లేవు, ఇవి తరచుగా పన్ను తేడా కంటే ఎక్కువ ముఖ్యం.",
        f"కంపెనీ ఎప్పుడూ చౌక కాదు: {_C2_ALL} రేటు కంపెనీలో ఉంచిన డబ్బుపై మాత్రమే. డివిడెండ్‌గా పంచితే వాటాదారు దానిపై మళ్లీ "
        "స్లాబ్ రేటుపై పన్ను కడతారు (సెక్షన్ 92(2)(a)).",
        "వాటాదారు డైరెక్టర్ జీతం చేసిన పనికి తగినట్టు ఉండాలి. సంబంధిత వ్యక్తికి ఇచ్చిన చెల్లింపు అసెస్సింగ్ ఆఫీసర్‌కు ఎక్కువ అనిపిస్తే "
        "అది తీసివేయడానికి అనుమతి ఉండదు (సెక్షన్ 36(2), పాత 40A(2)).",
        "సెక్షన్ 200 ఆప్షన్ ఒకసారి తీసుకుంటే వెనక్కి తీసుకోలేరు, దీని కోసం కంపెనీ చాలా ప్రత్యేక మినహాయింపులు వదులుకుంటుంది. ఫర్మ్, కంపెనీ "
        "రేట్లు ఫైనాన్స్ యాక్ట్, 2026 ప్రకారం.",
        "LLP పై ఆదాయపు పన్ను ఫర్మ్ లాగానే పడుతుంది. వ్యాపార అంచనా పన్ను పథకం LLP కి లేదు; ఈ కాలిక్యులేటర్ దాన్ని ఏకైక యజమానికి "
        "మాత్రమే చూపిస్తుంది.",
        "కేవలం పన్ను కోసం నిర్మాణం మార్చకండి: మార్చడానికి సొంత ఖర్చులు, పన్ను పరిణామాలు ఉంటాయి. దీన్ని మొదటి అంచనాగా తీసుకుని అంకెలను చార్టర్డ్ అకౌంటెంట్ "
        "దగ్గరకు తీసుకెళ్లండి."])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Telugu)
    "Sole proprietor": "ఏకైక యజమాని", "Sole proprietor (presumptive)": "ఏకైక యజమాని (అంచనా పన్ను)",
    "Firm or LLP": "ఫర్మ్ లేదా LLP", "Private company": "ప్రైవేట్ కంపెనీ",
    "sole proprietor": "ఏకైక యజమాని", "sole proprietor (presumptive)": "ఏకైక యజమాని (అంచనా పన్ను)",
    "firm or LLP": "ఫర్మ్ లేదా LLP", "firm or llp": "ఫర్మ్ లేదా LLP", "private company": "ప్రైవేట్ కంపెనీ",
    "Receipts": "రసీదులు",
    " with surcharge and marginal relief": " సర్‌ఛార్జ్, మార్జినల్ రిలీఫ్‌తో",
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": "వ్యాపారం", "Profit a year, before paying the owners": "సంవత్సర లాభం, యజమానులకు చెల్లించే ముందు",
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        "రసీదులు మైనస్ వ్యాపార ఖర్చులు, యజమానులకు జీతం, భాగస్వాముల చెల్లింపు లేదా వడ్డీ ఇచ్చే ముందు",
    "How many owners": "ఎంత మంది యజమానులు",
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        "ఫర్మ్‌లో పనిచేసే భాగస్వాములు, లేదా కంపెనీలో షేర్లు ఉన్న డైరెక్టర్లు. ఏకైక యజమాని సంస్థకు ఎప్పుడూ ఒక్కరే.",
    "Each owner’s own position": "ప్రతి యజమాని సొంత పరిస్థితి", "Each owner’s other income": "ప్రతి యజమాని ఇతర ఆదాయం",
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        "వడ్డీ, 30% మినహాయింపు తర్వాత అద్దె మొదలైనవి. ప్రతి యజమానికీ ఒకటే అని తీసుకుంటాం",
    "Each owner’s deductions, old regime only": "ప్రతి యజమాని మినహాయింపులు, పాత విధానంలో మాత్రమే",
    "Presumptive tax for the sole proprietor": "ఏకైక యజమానికి అంచనా పన్ను",
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": "ఐచ్ఛికం: అంచనా పథకం (పాత 44AD, 44ADA) చూడటానికి",
    "What the business does": "వ్యాపారం ఏం చేస్తుంది",
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        "వృత్తి: జాబితాలో ఉన్నవి, డాక్టర్లు, లాయర్లు, ఇంజనీర్లు, ఆర్కిటెక్ట్‌లు, అకౌంటెంట్లు, టెక్నికల్ కన్సల్టెంట్‌లు లాంటివి",
    "Turnover or gross receipts": "టర్నోవర్ లేదా స్థూల రసీదులు", "Of which received in cash": "అందులో నగదుగా వచ్చినది",
    "The firm or LLP": "ఫర్మ్ లేదా LLP", "Optional: partners’ pay and interest": "ఐచ్ఛికం: భాగస్వాముల జీతం, వడ్డీ",
    "Pay to working partners, all of them": "పనిచేసే భాగస్వాములందరికీ జీతం",
    "Leave blank to use the most the firm can deduct": "ఫర్మ్ గరిష్ఠంగా తీసివేయగలిగేది వాడటానికి ఖాళీగా వదలండి",
    "Partners’ capital, all of them": "భాగస్వాములందరి మూలధనం", "For interest on capital": "మూలధనంపై వడ్డీ కోసం",
    "Interest on capital, % a year": "మూలధనంపై వడ్డీ, సంవత్సరానికి %",
    "The company": "కంపెనీ", "Optional: salary, dividend or keep it in": "ఐచ్ఛికం: జీతం, డివిడెండ్ లేదా కంపెనీలోనే ఉంచడం",
    "Salary to directors, all of them, a year": "డైరెక్టర్లందరికీ జీతం, సంవత్సరానికి",
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        "జీతం, డివిడెండ్ ప్రతి విభజనను ప్రయత్నించి అతి తక్కువ పన్ను ఉన్నది వాడటానికి ఖాళీగా వదలండి",
    "Profit left after the company’s tax": "కంపెనీ పన్ను తర్వాత మిగిలిన లాభం",
    "Paid out as dividend": "డివిడెండ్‌గా పంచినది", "Kept in the company": "కంపెనీలో ఉంచినది",
    "Partner salary and interest a firm can deduct": "ఫర్మ్ తీసివేయగల భాగస్వాముల జీతం, వడ్డీ",
    "Presumptive tax calculator": "అంచనా పన్ను కాలిక్యులేటర్", "Dividend tax calculator": "డివిడెండ్ పన్ను కాలిక్యులేటర్",
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        "యజమానులకు చెల్లించే ముందు సంవత్సర వ్యాపార లాభం నమోదు చేయండి. ఇది లాభంపై పన్నును పోలుస్తుంది, కాబట్టి సున్నా కంటే ఎక్కువ అంకె నమోదు చేయండి.",
    "Sole proprietor": "ఏకైక యజమాని", "Firm or LLP": "ఫర్మ్ లేదా LLP", "Private company": "ప్రైవేట్ కంపెనీ",
    "Business income": "వ్యాపార ఆదాయం", "Money with you": "మీ దగ్గర మిగిలే డబ్బు",
    "Firm’s tax": "ఫర్మ్ పన్ను", "Partners’ tax": "భాగస్వాముల పన్ను", "Money with partners": "భాగస్వాముల దగ్గర డబ్బు",
    "Company’s tax": "కంపెనీ పన్ను", "Directors’ tax": "డైరెక్టర్ల పన్ను", "Money with directors": "డైరెక్టర్ల దగ్గర డబ్బు",
    "Profit": "లాభం", "Owners": "యజమానులు",
    "Sole proprietor, on actual profit": "ఏకైక యజమాని, నిజమైన లాభంపై", "Sole proprietor, presumptive": "ఏకైక యజమాని, అంచనా పన్ను",
    "Firm or LLP, firm and partners together": "ఫర్మ్ లేదా LLP, ఫర్మ్, భాగస్వాములు కలిపి",
    "Private company, company and directors together": "ప్రైవేట్ కంపెనీ, కంపెనీ, డైరెక్టర్లు కలిపి",
    "Kept in the company, taxed once": "కంపెనీలో ఉంచినది, ఒక్కసారి పన్ను పడింది",
    "Your turnover is less than your profit. Check the two figures.": "మీ టర్నోవర్ మీ లాభం కంటే తక్కువ. రెండు అంకెలు సరిచూడండి.",
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        "<b>ఒక్క యజమానితో ఫర్మ్ ఉండదు.</b> భాగస్వామ్యానికి కనీసం ఇద్దరు భాగస్వాములు కావాలి. దాన్ని చూడటానికి 2 లేదా ఎక్కువ యజమానులను నమోదు చేయండి.",
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        "ఆదాయపు పన్ను మాత్రమే లెక్కిస్తుంది. రిజిస్ట్రేషన్, వార్షిక ఫైలింగ్‌లు, ఆడిట్, అకౌంటింగ్ ఫీజు, GST, బాధ్యత లెక్కించలేదు, తరచుగా ఎంపికను నిర్ణయించేవి ఇవే.",
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        "సమాచారం, సలహా కాదు; ఇది ఆదాయపు పన్ను శాఖ కాదు. రేట్లు: ఫైనాన్స్ యాక్ట్, 2026, ఆదాయపు పన్ను చట్టం, 2025 లోని సెక్షన్ 200.",
    "Sole proprietor: business income": "ఏకైక యజమాని: వ్యాపార ఆదాయం", "The whole profit, taxed to one owner": "లాభం మొత్తం, ఒక్క యజమానిపై పన్ను",
    "Sole proprietor: tax": "ఏకైక యజమాని: పన్ను",
    "Sole proprietor, presumptive: profit taken": "ఏకైక యజమాని, అంచనా పన్ను: తీసుకున్న లాభం",
    "6% of receipts by bank or UPI, 8% of cash": "బ్యాంక్ లేదా UPI ద్వారా వచ్చిన రసీదుల్లో 6%, నగదులో 8%",
    "50% of gross receipts": "స్థూల రసీదుల్లో 50%", "Sole proprietor, presumptive: tax": "ఏకైక యజమాని, అంచనా పన్ను: పన్ను",
    "Firm: interest on capital": "ఫర్మ్: మూలధనంపై వడ్డీ", "Firm: book profit": "ఫర్మ్: బుక్ ప్రాఫిట్", "Profit less interest": "లాభం మైనస్ వడ్డీ",
    "Firm: limit on partners’ pay": "ఫర్మ్: భాగస్వాముల జీతంపై పరిమితి", "Firm: partners’ pay deducted": "ఫర్మ్: తీసివేసిన భాగస్వాముల జీతం",
    "The most it can deduct, up to the book profit": "గరిష్ఠంగా తీసివేయగలిగేది, బుక్ ప్రాఫిట్ వరకు",
    "What you entered, up to the limit": "మీరు నమోదు చేసినది, పరిమితి వరకు", "Firm: taxable profit": "ఫర్మ్: పన్ను విధించదగిన లాభం",
    "Book profit less partners’ pay": "బుక్ ప్రాఫిట్ మైనస్ భాగస్వాముల జీతం", "Firm: tax": "ఫర్మ్: పన్ను",
    "Partners: tax on pay and interest": "భాగస్వాములు: జీతం, వడ్డీపై పన్ను", "Partners: share of profit": "భాగస్వాములు: లాభంలో వాటా",
    "Tax-free in their hands": "వారి చేతిలో పన్ను లేనిది",
    "Company: directors’ salary": "కంపెనీ: డైరెక్టర్ల జీతం", "The split with the least tax, of every 1% step": "ప్రతి 1% దశలో, అతి తక్కువ పన్ను ఉన్న విభజన",
    "What you entered": "మీరు నమోదు చేసినది", "Company: taxable profit": "కంపెనీ: పన్ను విధించదగిన లాభం", "Profit less salary": "లాభం మైనస్ జీతం",
    "Company: tax": "కంపెనీ: పన్ను", "Normal rate with cess": "సెస్‌తో సాధారణ రేటు",
    "Company: tax at the normal rate, for comparison": "కంపెనీ: సాధారణ రేటుపై పన్ను, పోలిక కోసం",
    "Company: profit kept after its tax": "కంపెనీ: పన్ను తర్వాత ఉంచుకున్న లాభం", "Not paid out this year": "ఈ సంవత్సరం పంచలేదు",
    "Company: dividend paid out": "కంపెనీ: పంచిన డివిడెండ్", "All the profit left after its tax": "పన్ను తర్వాత మిగిలిన లాభం మొత్తం",
    "Directors: tax on salary and dividend": "డైరెక్టర్లు: జీతం, డివిడెండ్‌పై పన్ను",
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", "31 మార్చి $1 నాటికి వయసు"),
    (r"^All of it, for tax year (\d{4}-\d{2})$", "మొత్తం, పన్ను సంవత్సరం $1 కి"),
    (r"^The firm can deduct up to (\d+)% simple$", "ఫర్మ్ $1% వరకు సాధారణ వడ్డీ తీసివేయవచ్చు"),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", "$1 గా అతి తక్కువ పన్ను: $2$3$4"),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", "$1 గా పన్ను: $2$3$4"),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", "$3 లాభంపై, $2 కంటే సంవత్సరానికి $1 తక్కువ."),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     "<b>అంచనా పన్ను పథకం వర్తించదు.</b> $2 $1 పథకం పరిమితి $3 కంటే ఎక్కువ."),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     "<b>ఇక్కడ అంచనా పన్నుతో లాభం లేదు.</b> పథకం మీ లాభాన్ని కనీసం $1 గా తీసుకుంటుంది, ఇది మీ $2 కంటే ఎక్కువ. ఇంతకంటే తక్కువ చూపించడానికి "
     "ఖాతా పుస్తకాలు (books of account) కావాలి, బహుశా ఆడిట్ కూడా."),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     "<b>కంపెనీ $1 తన దగ్గర ఉంచుకుంటుంది.</b> ఇప్పటి వరకు దాని పన్ను $2, కానీ ఆ డబ్బుపై ఒక్కసారే పన్ను పడింది: డివిడెండ్‌గా పంచితే వాటాదారులు "
     "దానిపై తమ స్లాబ్ రేట్లపై పన్ను కడతారు. అందుకే ఇక్కడ కంపెనీకి ర్యాంక్ ఇవ్వలేదు."),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     "<b>డైరెక్టర్ల జీతం సహేతుకంగా ఉండాలి.</b> ఒక్కొక్కరికి $1 తీసివేయదగినదిగా అనుకున్నాం; సంబంధిత వ్యక్తికి ఇచ్చిన జీతం చేసిన పనికి ఎక్కువ అని అసెస్సింగ్ ఆఫీసర్ (Assessing Officer) భావిస్తే, "
     "ఎక్కువైన భాగానికి అనుమతి ఉండదు (సెక్షన్ 36(2))."),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     "ఏకైక యజమాని వ్యాపారం ఒక్క వ్యక్తిది, కాబట్టి దాని అంకె లాభం మొత్తంపై ఒక్క వ్యక్తి పన్ను. ఫర్మ్ లేదా కంపెనీతో తేడాలో కొంత భాగం "
     "లాభాన్ని $1 యజమానుల మధ్య పంచడం వల్ల."),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     "మూలధనంపై $1 వడ్డీ లాభం కంటే ఎక్కువ; $2 మాత్రమే చెల్లించినట్టు తీసుకున్నాం."),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     "సంవత్సరానికి $1% మించిన వడ్డీని ఫర్మ్ తీసివేయలేదు, కాబట్టి $2% వాడాం."),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     "భాగస్వాములకు $1 చెల్లింపు $2 పరిమితి కంటే ఎక్కువ: ఫర్మ్ $3 తీసివేస్తుంది, మిగతాదానిపై ఫర్మ్‌లో పన్ను పడుతుంది."),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     "భాగస్వాముల చెల్లింపు తర్వాత ఫర్మ్‌కు $1 నష్టం: ఈ సంవత్సరం దానికి పన్ను లేదు; నష్టాన్ని ముందుకు తీసుకెళ్లవచ్చు."),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     "$1 జీతం లాభం కంటే ఎక్కువ; $2 వాడాం, కాబట్టి కంపెనీకి పన్ను విధించదగిన లాభం లేదు."),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", "స్లాబ్ రేట్లు, $1, ఇతర ఆదాయంపై పన్నుకు అదనంగా"),
    (r"^Slab rates, " + _RG + r"$", "స్లాబ్ రేట్లు, $1"),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", "$1 లేదా బుక్ ప్రాఫిట్‌లో $2%, ఏది ఎక్కువైతే అది"),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", "$1 లేదా $3 లో $2%, ఏది ఎక్కువైతే అది, మిగతాదానిపై $4%"),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", "$1$2, సెస్‌తో"),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", "$1 × $2 (ఒక్కొక్కరిపై $3 పన్ను, $4)"),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", "సెక్షన్ 200: $1%, $2% స్థిర సర్‌ఛార్జ్, సెస్‌తో"),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", "$2 వరకు టర్నోవర్‌పై $1%, సెస్‌తో"),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", "$1 × $2 (ఒక్కొక్కరికి: జీతం $3, డివిడెండ్ $4, $5)"),
]
