"""Telugu page te/senior-citizen-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/family_care.py (the form), static/t/care-senior.js with t/care-common.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR

PAGE = dict(
    name="సీనియర్ సిటిజన్ పన్ను కాలిక్యులేటర్",
    title=f"సీనియర్ సిటిజన్ పన్ను కాలిక్యులేటర్ తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="60 ఏళ్లు లేదా పైబడినవారికి: పెన్షన్, వడ్డీ, SCSS, అద్దెపై రెండు విధానాల్లో పన్ను, 80TTB, TDS, ముందస్తు పన్ను, 75 ఏళ్లకు రిటర్న్ అవసరం లేని నియమం.",
    blurb="60 ఏళ్లు, పైబడినవారు: పెన్షన్, వడ్డీ, అద్దెపై రెండు విధానాల్లో పన్ను, 80TTB తో.",
    h1="సీనియర్ సిటిజన్ పన్ను కాలిక్యులేటర్",
    lede="మీ పెన్షన్, వడ్డీ, SCSS, అద్దె నమోదు చేయండి. రెండు విధానాల్లో మీ పన్ను, పాత విధానంలో 80TTB తో ఎంత ఆదా, TDS ఎప్పుడు కట్ అవుతుంది, "
         "75 ఏళ్లకు మీరు రిటర్న్ ఫైల్ చేయనక్కర్లేదా అనేది చూడండి.",
    small=f"{Y} లో ఎప్పుడైనా మీ వయసు 60 ఏళ్లు లేదా ఎక్కువ అని అనుకున్నాం. అద్దెను 30% మినహాయింపు తర్వాత, మున్సిపల్ పన్ను లేకుండా చూపించాం. "
          "SCSS వడ్డీపై పన్ను పడుతుంది, 80TTB లో మీ ఇతర డిపాజిట్ల వడ్డీతో కలిపి అదే ₹50,000 పరిమితిలో లెక్కకు వస్తుంది. " + SHORT,
    secs=[("ఇది ఎలా పనిచేస్తుంది", [
        "పాత యజమాని నుంచి వచ్చే పెన్షన్‌పై జీతంలాగే పన్ను పడుతుంది, కాబట్టి దానిపై స్టాండర్డ్ డిడక్షన్ వస్తుంది: కొత్త విధానంలో ₹75,000, పాత విధానంలో ₹50,000, "
        "పెన్షన్‌కు మించకుండా. యాన్యుటీ (annuity), ఫ్యామిలీ పెన్షన్ జీతం కాదు.",
        "డిపాజిట్ వడ్డీ, SCSS వడ్డీ, అద్దె (30% తీసేశాక) స్లాబ్ రేట్లపై కలుస్తాయి.",
        "కొత్త విధానం: ఏ వయసులోనైనా ₹4 లక్షల వరకు సున్నా, రిబేట్ (rebate) ₹12 లక్షల వరకు ఆదాయాన్ని పన్ను లేనిదిగా చేస్తుంది. పాత విధానం: నివాసులకు "
        "60 నుంచి ₹3 లక్షలు, 80 నుంచి ₹5 లక్షల వరకు సున్నా, డిపాజిట్ వడ్డీపై ₹50,000 వరకు 80TTB, మీ ఇతర మినహాయింపులు.",
        "వ్యాపార ఆదాయం లేకపోతే ప్రతి సంవత్సరం రిటర్న్ ఫైల్ చేసేటప్పుడు విధానం ఎంచుకుంటారు."]),
          ("TDS, ముందస్తు పన్ను, రిటర్న్", [
        "బ్యాంక్, సహకార బ్యాంక్ లేదా పోస్టాఫీసు సీనియర్ సిటిజన్ వడ్డీపై ఆ బ్యాంకులో వడ్డీ సంవత్సరానికి ₹1 లక్ష దాటితేనే TDS కట్ చేస్తుంది. సంవత్సర పన్ను సున్నా అయితే "
        "ప్రతి బ్యాంకుకు Form 121 ఇవ్వండి (ఇది Form 15G, 15H స్థానంలో వచ్చింది).",
        "వ్యాపారం లేదా వృత్తి ఆదాయం లేని 60 ఏళ్లు లేదా పైబడిన నివాసులు ముందస్తు పన్ను కట్టరు. మిగిలిన పన్నును రిటర్న్ ఫైల్ చేసే ముందు సెల్ఫ్-అసెస్‌మెంట్ పన్ను (self-assessment tax) గా కట్టండి.",
        "పెన్షన్, పెన్షన్ ఇచ్చే అదే బ్యాంకు వడ్డీ మాత్రమే ఆదాయంగా ఉన్న 75 ఏళ్లు లేదా పైబడిన నివాసులు ఆ బ్యాంకుకు Form 125 (పాత Form 12BBA) ఇస్తారు, "
        "బ్యాంకే పన్ను కట్ చేస్తుంది. అప్పుడు రిటర్న్ ఫైల్ చేయడం తప్పనిసరి కాదు; రీఫండ్ కోసం లేదా ఇతర ఆదాయం ఉంటే ఫైల్ చేయండి."])])

W = {
    # senior citizens
    ", SCSS interest included": ", SCSS వడ్డీతో కలిపి", "60 to 79": "60 నుంచి 79", "80 or older": "80 లేదా పైబడి",
}

E = {
    # senior-citizen-tax-calculator: the form (tools/family_care.py)
    "About you": "మీ గురించి", "60 to 79, or 80 and over": "60 నుంచి 79, లేదా 80, పైబడి",
    "Only residents get the higher old-regime limit and 80TTB": "ఎక్కువ పాత-విధానం పరిమితి, 80TTB నివాసులకు మాత్రమే",
    "Your income for the year": "సంవత్సరానికి మీ ఆదాయం",
    "Pension from a former employer": "పాత యజమాని నుంచి పెన్షన్",
    "Taxed as salary; the standard deduction comes off": "జీతంగా పన్ను; స్టాండర్డ్ డిడక్షన్ తీసివేస్తారు",
    "Interest on bank, co-operative bank and post office deposits": "బ్యాంక్, సహకార బ్యాంక్, పోస్టాఫీసు డిపాజిట్లపై వడ్డీ",
    "Savings, fixed and recurring deposits": "సేవింగ్స్, ఫిక్స్‌డ్, రికరింగ్ డిపాజిట్లు",
    "Senior Citizens Savings Scheme interest": "సీనియర్ సిటిజన్స్ సేవింగ్స్ స్కీమ్ వడ్డీ",
    "Taxable; counts for 80TTB with your deposit interest": "పన్ను పడుతుంది; మీ డిపాజిట్ వడ్డీతో కలిపి 80TTB కి లెక్క",
    "Annuity and other income": "యాన్యుటీ, ఇతర ఆదాయం",
    "Annuity from an insurer, dividends and the like": "బీమా సంస్థ నుంచి యాన్యుటీ, డివిడెండ్లు లాంటివి",
    "Rent received a year": "సంవత్సరానికి వచ్చిన అద్దె", "30% comes off automatically": "30% దానంతటదే తీసివేస్తాం",
    "Deductions and other facts": "మినహాయింపులు, ఇతర వివరాలు", "80C, 80D, 80DDB and the like": "80C, 80D, 80DDB లాంటివి",
    "I have business or professional income": "నాకు వ్యాపారం లేదా వృత్తి ఆదాయం ఉంది",
    "No advance tax exemption then": "అప్పుడు ముందస్తు పన్ను మినహాయింపు ఉండదు",
    "My pension and interest are all with the one bank that pays my pension": "నా పెన్షన్, వడ్డీ అన్నీ నాకు పెన్షన్ ఇచ్చే ఒకే బ్యాంకులో ఉన్నాయి",
    "For the 75-and-over no-return rule": "75 ఏళ్లు, పైబడినవారికి రిటర్న్ అవసరం లేని నియమం కోసం",
    "Can you file Form 15H?": "మీరు Form 15H ఫైల్ చేయగలరా?",
    "Senior Citizens Savings Scheme": "సీనియర్ సిటిజన్స్ సేవింగ్స్ స్కీమ్",
    "Health insurance deduction (80D)": "ఆరోగ్య బీమా మినహాయింపు (80D)",
    # senior-citizen-tax-calculator: results (static/t/care-senior.js)
    "Enter your pension, interest or rent for the year.": "సంవత్సరానికి మీ పెన్షన్, వడ్డీ లేదా అద్దె నమోదు చేయండి.",
    "Enter your age on 31 March 2027. The old regime’s higher tax-free limit starts at 60 and again at 80.":
        "31 మార్చి 2027 నాటికి మీ వయసు నమోదు చేయండి. పాత విధానంలో ఎక్కువ పన్ను లేని పరిమితి 60 కి, మళ్లీ 80 కి మొదలవుతుంది.",
    "This calculator is for people who are 60 or older at any time in the year. Use the income tax calculator for younger taxpayers.":
        "ఈ కాలిక్యులేటర్ సంవత్సరంలో ఎప్పుడైనా 60 ఏళ్లు లేదా పైబడినవారి కోసం. చిన్నవారు ఆదాయపు పన్ను కాలిక్యులేటర్ వాడండి.",
    "Check the age: it should be your age in years.": "వయసు సరిచూడండి: అది సంవత్సరాల్లో మీ వయసు అయి ఉండాలి.",
    "Both regimes give the same tax.": "రెండు విధానాల్లోనూ పన్ను ఒకటే.",
    "Non-resident.": "ప్రవాసి.",
    "There is no higher tax-free limit, no 80TTB and no rebate for a non-resident, so the old regime starts at ₹2.5 lakh.":
        "ప్రవాసికి ఎక్కువ పన్ను లేని పరిమితి, 80TTB, రిబేట్ ఉండవు, కాబట్టి పాత విధానం ₹2.5 లక్షల నుంచి మొదలవుతుంది.",
    "80TTB.": "80TTB.", "TDS.": "TDS.", "Form 121.": "Form 121.",
    "Your tax for the year is nil, so you can give each bank a Form 121 declaration (the old Form 15H) to stop TDS on your interest.":
        "సంవత్సరానికి మీ పన్ను సున్నా, కాబట్టి మీ వడ్డీపై TDS ఆపడానికి ప్రతి బ్యాంకుకు Form 121 డిక్లరేషన్ (పాత Form 15H) ఇవ్వవచ్చు.",
    "No advance tax.": "ముందస్తు పన్ను లేదు.",
    "You are a resident aged 60 or more with no business income, so you can pay what you owe in one go before filing.":
        "మీరు వ్యాపార ఆదాయం లేని 60 ఏళ్లు లేదా పైబడిన నివాసి, కాబట్టి కట్టాల్సినదంతా ఫైల్ చేసే ముందు ఒకేసారి కట్టవచ్చు.",
    "Advance tax applies.": "ముందస్తు పన్ను వర్తిస్తుంది.",
    "With business or professional income the senior exemption is lost, so pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "వ్యాపారం లేదా వృత్తి ఆదాయం ఉంటే సీనియర్ మినహాయింపు పోతుంది, కాబట్టి TDS తర్వాత మిగిలిన పన్ను ₹10,000 లేదా ఎక్కువైతే వాయిదాల్లో కట్టండి.",
    "As a non-resident, pay tax in instalments if the tax left after TDS is ₹10,000 or more.":
        "ప్రవాసిగా, TDS తర్వాత మిగిలిన పన్ను ₹10,000 లేదా ఎక్కువైతే వాయిదాల్లో కట్టండి.",
    "You may not need to file a return.": "మీరు రిటర్న్ ఫైల్ చేయనక్కర్లేకపోవచ్చు.",
    "At 75 or more, with only pension and interest and all of it with the one bank that pays your pension, you can give that bank Form 125 (it replaced Form 12BBA) and it deducts your tax. You still have to file if you want a refund of excess tax or have other income.":
        "75 లేదా పైబడి, పెన్షన్, వడ్డీ మాత్రమే ఉండి, అదంతా మీకు పెన్షన్ ఇచ్చే ఒకే బ్యాంకులో ఉంటే, ఆ బ్యాంకుకు Form 125 (Form 12BBA స్థానంలో వచ్చినది) ఇవ్వవచ్చు, బ్యాంకే మీ పన్ను కట్ చేస్తుంది. ఎక్కువ కట్ అయిన పన్ను రీఫండ్ కావాలన్నా, ఇతర ఆదాయం ఉన్నా రిటర్న్ ఫైల్ చేయాల్సిందే."
        "",
    "The no-return rule for age 75 and over does not apply yet.": "75 ఏళ్లు, పైబడినవారికి రిటర్న్ అవసరం లేని నియమం ఇంకా వర్తించదు.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity.":
        "దీనికి పెన్షన్, వడ్డీ మాత్రమే ఉండాలి, వడ్డీ పెన్షన్ ఇచ్చే అదే బ్యాంకు నుంచి రావాలి, అద్దె, SCSS, యాన్యుటీ లాంటి వేరే ఆదాయం ఉండకూడదు.",
    "It needs pension and interest only, with the interest from the same bank that pays your pension, and no other income such as rent, SCSS or annuity. Tick the box if your pension and interest are with one bank.":
        "దీనికి పెన్షన్, వడ్డీ మాత్రమే ఉండాలి, వడ్డీ పెన్షన్ ఇచ్చే అదే బ్యాంకు నుంచి రావాలి, అద్దె, SCSS, యాన్యుటీ లాంటి వేరే ఆదాయం ఉండకూడదు. మీ పెన్షన్, వడ్డీ ఒకే బ్యాంకులో ఉంటే పెట్టెలో టిక్ పెట్టండి."
        "",
    "Taxed as salary": "జీతంగా పన్ను", "Standard deduction on it": "దానిపై స్టాండర్డ్ డిడక్షన్",
    "Bank, co-operative and post office deposit interest": "బ్యాంక్, సహకార, పోస్టాఫీసు డిపాజిట్ వడ్డీ",
    "SCSS interest": "SCSS వడ్డీ", "No standard deduction": "స్టాండర్డ్ డిడక్షన్ లేదు",
    "Rent after the 30% deduction": "30% మినహాయింపు తర్వాత అద్దె",
    "New regime: income taxed at slab rates": "కొత్త విధానం: స్లాబ్ రేట్లపై పన్ను పడే ఆదాయం",
    "New regime: tax with cess": "కొత్త విధానం: సెస్‌తో పన్ను",
    "Old regime: income before deductions": "పాత విధానం: మినహాయింపులకు ముందు ఆదాయం",
    "Less 80TTB": "తీసివేయండి: 80TTB", "Less other old-regime deductions": "తీసివేయండి: ఇతర పాత-విధానం మినహాయింపులు",
    "80C, 80D and the like": "80C, 80D లాంటివి",
    "Old regime: income taxed at slab rates": "పాత విధానం: స్లాబ్ రేట్లపై పన్ను పడే ఆదాయం",
    "Old regime: tax with cess": "పాత విధానం: సెస్‌తో పన్ను", "The cheaper regime": "చౌకైన విధానం",
    "Interest is taxable whether or not TDS was deducted; check your Form 26AS and AIS. Rent is shown after the 30% deduction with no municipal tax; add a deduction for interest on a house loan under old-regime deductions.":
        "TDS కట్ అయినా కాకపోయినా వడ్డీపై పన్ను పడుతుంది; మీ Form 26AS, AIS సరిచూడండి. అద్దెను 30% మినహాయింపు తర్వాత, మున్సిపల్ పన్ను లేకుండా చూపించాం; గృహ రుణం వడ్డీ మినహాయింపును పాత-విధానం మినహాయింపుల్లో చేర్చండి."
        "",
}

P = [
    # senior-citizen-tax-calculator
    (r"^Your tax: <em>" + A + r"</em> in the (new|old) regime$", "మీ పన్ను: $2 విధానంలో <em>$1</em>"),
    (r"^Your tax: " + A + r" in the (new|old) regime$", "మీ పన్ను: $2 విధానంలో $1"),
    (r"^No tax: <em>₹0</em> in the (new|old) regime$", "పన్ను లేదు: $1 విధానంలో <em>₹0</em>"),
    (r"^No tax: ₹0 in the (new|old) regime$", "పన్ను లేదు: $1 విధానంలో ₹0"),
    (r"^The (new|old) regime is cheaper by " + A + r"\.$", "$1 విధానం $2 చౌక."),
    (r"^" + A + r" of your bank, co-operative bank and post office deposit interest is deductible in the old regime(, SCSS interest included|)\. Annuities and other income are not counted\.$",
     "బ్యాంక్, సహకార బ్యాంక్, పోస్టాఫీసు డిపాజిట్లపై మీ వడ్డీలో $1 పాత విధానంలో తీసివేయవచ్చు$2. యాన్యుటీ, ఇతర ఆదాయం లెక్కలోకి రావు."),
    (r"^If all your deposit interest of " + A + r" is with one bank, that bank deducts TDS at 10% on it \(" + A
     + r"\) because it is over ₹1 lakh, unless you give Form 121\. Interest with several banks is counted bank by bank\.$",
     "మీ డిపాజిట్ వడ్డీ $1 మొత్తం ఒకే బ్యాంకులో ఉంటే, అది ₹1 లక్ష దాటినందున ఆ బ్యాంక్ దానిపై 10% TDS ($2) కట్ చేస్తుంది, మీరు Form 121 ఇవ్వకపోతే. "
     "ఎక్కువ బ్యాంకుల వడ్డీని ప్రతి బ్యాంకులో విడిగా లెక్కిస్తారు."),
    (r"^No TDS on your deposit interest of " + A + r" while it stays at or under ₹1 lakh a year with each bank, post office or co-operative bank\.$",
     "ప్రతి బ్యాంక్, పోస్టాఫీసు లేదా సహకార బ్యాంకులో వడ్డీ సంవత్సరానికి ₹1 లక్ష లేదా తక్కువ ఉన్నంత వరకు మీ $1 డిపాజిట్ వడ్డీపై TDS కట్ కాదు."),
    (r"^" + A + r" in the new regime, " + A + r" in the old, at most the pension$", "కొత్త విధానంలో $1, పాత విధానంలో $2, పెన్షన్‌కు మించకుండా"),
    (r"^" + A + r" × 70%$", "$1 × 70%"),
    (r"^Nil up to " + _RS + r"; rebate makes income up to " + _RS + r" tax-free$", "$1 వరకు సున్నా; రిబేట్ (rebate) $2 వరకు ఆదాయాన్ని పన్ను లేనిదిగా చేస్తుంది"),
    (r"^Up to " + A + r" of deposit and SCSS interest$", "డిపాజిట్, SCSS వడ్డీలో $1 వరకు"),
    (r"^Nil up to " + A + r" for your age$", "మీ వయసుకు $1 వరకు సున్నా"),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A + r" of income is tax-free\.$",
     "$1 ఏళ్ల వయసులో మీరు $2 గ్రూపులో ఉన్నారు: పాత విధానంలో ఆదాయంలో మొదటి $3 పన్ను లేనిది."),
    (r"^Age (\d+) puts you in the (60 to 79|80 or older) group: in the old regime the first " + A
     + r" of income is tax-free only for residents, so non-residents start at ₹2\.5 lakh\.$",
     "$1 ఏళ్ల వయసులో మీరు $2 గ్రూపులో ఉన్నారు: పాత విధానంలో ఆదాయంలో మొదటి $3 నివాసులకు మాత్రమే పన్ను లేనిది, కాబట్టి ప్రవాసులకు పన్ను ₹2.5 లక్షల పైన మొదలవుతుంది."),
    (r"^My tax as a senior citizen for (\d{4}-\d{2}): " + A + r" in the (new|old) regime\.$", "సీనియర్ సిటిజన్‌గా $1 కి నా పన్ను: $3 విధానంలో $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "SCSS, annuity or rent":
        "SCSS, యాన్యుటీ లేదా అద్దె",
    "Open if you have any other income":
        "వేరే ఆదాయం ఉంటే తెరవండి",
})
