"""Telugu page te/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="క్రిప్టో పన్ను కాలిక్యులేటర్",
    title=f"క్రిప్టో పన్ను కాలిక్యులేటర్: 30% పన్ను, 1% TDS, తెలుగులో, {Y} | {C.SITE_NAME}",
    desc="క్రిప్టో అమ్మకాలు నమోదు చేయండి: ప్రతి లాభంపై 30% పన్ను, ఖర్చు మాత్రమే తీసివేస్తారు, నష్టాల సర్దుబాటు లేదు, 1% TDS క్రెడిట్, స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లు, బహుమతులు.",
    blurb="ప్రతి క్రిప్టో లాభంపై 30%, నష్టాల సర్దుబాటు లేదు, 1% TDS క్రెడిట్, స్టేకింగ్, బహుమతులు.",
    h1="క్రిప్టో పన్ను కాలిక్యులేటర్",
    lede="క్రిప్టో, ఇతర వర్చువల్ డిజిటల్ ఆస్తుల (VDA) లాభంపై నేరుగా 30% పన్ను, కొన్న ఖర్చు మాత్రమే తీసివేస్తారు. ఒక కాయిన్ నష్టం "
         "మరో కాయిన్ లాభం నుంచి గానీ, వేరే ఆదాయం నుంచి గానీ తీసివేయరు. మీ అమ్మకాలు నమోదు చేసి ఎంత పన్ను పడుతుందో, ఏ నష్టం వృథా అవుతుందో, ఎంత TDS క్రెడిట్ వస్తుందో చూడండి.",
    small="క్రిప్టోను పెట్టుబడిగా భావించే నివాసి వ్యక్తికి (లాభంపై 30%). స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లను అందుకున్న రోజు విలువపై "
          "స్లాబ్ రేటు ఆదాయంగా తీసుకున్నాం; చట్టంలో దీనికి ప్రత్యేక నియమం లేదు, CA మైనింగ్‌ను వ్యాపార ఆదాయంగా చూడవచ్చు. 1% TDS మొత్తం అమ్మకాలపై "
          "అంచనా; ఎక్స్ఛేంజీలు ప్రతి లావాదేవీపై విడిగా కట్ చేస్తాయి. " + SHORT,
    secs=[("క్రిప్టోపై పన్ను ఎలా", [
        "లాభంపై 30%: వర్చువల్ డిజిటల్ ఆస్తి అమ్మకం ఆదాయంపై 30% పన్ను (సెక్షన్ 115BBH, కొత్త చట్టంలోనూ), దానితో 4% సెస్ (cess), వర్తిస్తే సర్‌ఛార్జ్ (surcharge). "
        "ఇది స్లాబ్‌లో కలవదు, కాబట్టి ₹12 లక్షల వరకు రిబేట్ (rebate) దీనికి వర్తించదు.",
        "ఖర్చు మాత్రమే తీసివేస్తారు: లాభం = వచ్చింది మైనస్ ఇచ్చింది, కొనుగోలు ఫీజు ఖర్చులో భాగం. అమ్మకపు ఎక్స్ఛేంజ్ ఫీజు, గ్యాస్ ఫీజు, ఇంటర్నెట్, కరెంటు తీసివేయరు.",
        "నష్టం వృథా: ఏ లావాదేవీ నష్టమైనా వేరే ఆదాయం నుంచి, మరో క్రిప్టో లాభం నుంచి కూడా తీసివేయరు, ముందుకు కూడా తీసుకెళ్లలేరు. ప్రతి అమ్మకం విడిగా.",
        "అమ్మకంపై 1% TDS: ఎక్స్ఛేంజ్, లేదా నేరుగా లావాదేవీలో కొనేవారు, అమ్మకం మొత్తంలో 1% కట్ చేస్తారు (సెక్షన్ 194S, ఇప్పుడు 393(1)). ఇది క్రెడిట్, వేరే పన్ను కాదు: "
        "మీ పన్ను నుంచి తీసివేస్తారు లేదా రీఫండ్ అవుతుంది.",
        "Schedule VDA లో చూపించండి: ITR-2 లేదా ITR-3 ఫైల్ చేయండి. ప్రతి అమ్మకం తేదీలు, ఖర్చు, అమ్మకం మొత్తం, ఆదాయం చెప్పాలి. ITR-1, ITR-4 పనికిరావు."]),
          ("స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లు, బహుమతులు", [
        "స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లు: వీటికి ప్రత్యేక నియమం లేదు. అందుకున్న రోజు విలువ స్లాబ్ రేటుపై ఆదాయం అని సాధారణ అభిప్రాయం, తర్వాత అమ్మినప్పుడు అదే మీ ఖర్చు అవుతుంది. "
        "మొత్తం పెద్దదైతే CA ని అడగండి.",
        "క్రిప్టో బహుమతులు: బంధువుల నుంచి వచ్చిన బహుమతులపై పన్ను లేదు. వేరే ఎవరి నుంచైనా వచ్చిన క్రిప్టో ఇతర ఆస్తిగా (నగలు, షేర్లు లాంటివి) లెక్క: సంవత్సరంలో "
        "వాటి మొత్తం ₹50,000 దాటితే మొత్తంపై స్లాబ్ రేటుపై పన్ను. డబ్బు బహుమతులకు వేరుగా ₹50,000 పరిమితి ఉంది.",
        "ఒక కాయిన్‌ను మరో కాయిన్‌తో మార్చడం అంటే ఆ రోజు విలువపై మొదటి కాయిన్ అమ్మకం.",
        "₹50,000 TDS పరిమితి మినహాయింపు కాదు: దాన్ని దాటితేనే ఎక్స్ఛేంజ్ 1% కట్ చేయడం మొదలుపెడుతుంది. 30% పన్ను లాభంలో మొదటి రూపాయి నుంచే, ఒక్క రోజు ఉంచినా పదేళ్లు ఉంచినా."])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "మీరు అమ్మిన లేదా మరో కాయిన్‌తో మార్చిన ప్రతి ఆస్తికి ఒక వరుస.",
    "Add a sale": "అమ్మకం చేర్చండి", "Asset": "ఆస్తి", "Bitcoin, an NFT or a token. Only for your own reference": "Bitcoin, NFT లేదా టోకెన్. మీ సొంత గుర్తు కోసం మాత్రమే",
    "Bought for": "కొన్న ధర", "What you paid for what you sold": "అమ్మినదానికి మీరు చెల్లించినది",
    "Sold for": "అమ్మిన ధర", "What you got, before the fee": "ఫీజుకు ముందు మీకు వచ్చినది",
    "Fee when buying": "కొనేటప్పుడు ఫీజు", "Counts as part of the cost": "ఖర్చులో భాగంగా లెక్క",
    "Fee when selling": "అమ్మేటప్పుడు ఫీజు", "Not deductible: shown so you can see it is left out": "తీసివేయరు: లెక్కలోకి తీసుకోలేదని చూడటానికి చూపిస్తున్నాం",
    "Staking, mining, airdrops and gifts": "స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లు, బహుమతులు",
    "Staking, mining and airdrop income": "స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్ ఆదాయం",
    "The value in rupees on the day you got each reward, added up": "ప్రతి రివార్డ్ అందుకున్న రోజు రూపాయల్లో విలువ, అన్నీ కలిపి",
    "Gifts of crypto from people who are not relatives": "బంధువులు కానివారి నుంచి క్రిప్టో బహుమతులు",
    "The value on the day, added up. Gifts from relatives are not taxed": "ఆ రోజు విలువ, అన్నీ కలిపి. బంధువుల బహుమతులపై పన్ను లేదు",
    "Only if you have them": "ఉంటే మాత్రమే", "TDS already deducted": "ఇప్పటికే కట్ అయిన TDS",
    "TDS limit that applies to you": "మీకు వర్తించే TDS పరిమితి", "₹50,000 a year (most people)": "సంవత్సరానికి ₹50,000 (చాలా మందికి)", "₹10,000 a year": "సంవత్సరానికి ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "వ్యాపార ఆదాయం లేని, లేదా వ్యాపార టర్నోవర్ ₹1 కోటి వరకు (వృత్తి ₹50 లక్షలు) ఉన్న వ్యక్తులు, HUF లకు ₹50,000; ఇతరులకు ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS లేదా మీ AIS లో చూపిన TDS", "Blank: 1% of your sales is estimated": "ఖాళీగా వదిలితే: మీ అమ్మకాల్లో 1% అంచనా వేస్తాం",
    "Your other income": "మీ ఇతర ఆదాయం", "For the year, before the standard deduction. Blank if none": "సంవత్సరానికి, స్టాండర్డ్ డిడక్షన్‌కు ముందు. లేకపోతే ఖాళీగా వదలండి",
    "Interest, rent after its 30% deduction, business profit": "వడ్డీ, 30% మినహాయింపు తర్వాత అద్దె, వ్యాపార లాభం",
    "Your regime": "మీ విధానం", "60 and 80 change the old regime only": "60, 80 ఏళ్లు పాత విధానాన్ని మాత్రమే మారుస్తాయి",
    "Deductions in the old regime": "పాత విధానంలో మినహాయింపులు", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D మొదలైనవి. కొత్త విధానంలో పట్టించుకోం", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D మొదలైనవి (ఇప్పుడు సెక్షన్లు 123 నుంచి 154). కొత్త విధానంలో పట్టించుకోం",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "మీ లాభాలు ఏ పన్ను రేటు దగ్గర పడతాయో తెలుసుకోవడానికి. మీరు భారతదేశ నివాసి అని తీసుకుంటాం.",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "పన్ను చూడటానికి మీ క్రిప్టో అమ్మకాలు చేర్చండి.",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "బహుమతిగా వచ్చిన క్రిప్టో నగలు, షేర్ల లాగా ఇతర ఆస్తిగా లెక్క: బంధువులు కానివారి నుంచి సంవత్సరంలో ₹50,000 లేదా తక్కువ అయితే పన్ను లేదు. డబ్బు బహుమతులకు వేరుగా ₹50,000 పరిమితి ఉంది. పన్ను చూడటానికి మీ లావాదేవీలు, లేదా స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్ ఆదాయం చేర్చండి."
        "",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ప్రతి అమ్మకం చేర్చండి: మీరు చెల్లించినది, మీకు వచ్చినది. రెండూ లేని లావాదేవీ ఏమీ కలపదు. స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్ ఆదాయం కూడా నమోదు చేయవచ్చు.",
    "Cost is what you paid. Nothing else is deducted": "ఖర్చు అంటే మీరు చెల్లించినది. వేరే ఏదీ తీసివేయరు",
    "Gains that are taxed": "పన్ను పడే లాభాలు", "Every trade that made money, added up. A trade that lost counts as nil": "లాభం వచ్చిన ప్రతి లావాదేవీ, అన్నీ కలిపి. నష్టం వచ్చిన లావాదేవీ సున్నాగా లెక్క",
    "Losses ignored": "పట్టించుకోని నష్టాలు", "They can’t be set off against any gain or carried forward": "ఏ లాభంతోనూ సర్దుబాటు చేయలేరు, ముందుకు తీసుకెళ్లలేరు",
    "Tax on the gains at 30%": "లాభాలపై 30% పన్ను", "Flat rate, no slab, no exemption, no rebate": "స్థిర రేటు, స్లాబ్ లేదు, మినహాయింపు లేదు, రిబేట్ లేదు",
    "Tax on staking, mining, airdrops and gifts": "స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లు, బహుమతులపై పన్ను",
    "Added to your other income and taxed at your slab rate": "మీ ఇతర ఆదాయంలో కలిపి మీ స్లాబ్ రేటుపై పన్ను",
    "Total extra tax": "మొత్తం అదనపు పన్ను",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "క్రిప్టోతో కలిపి పన్ను, మైనస్ అది లేకుండా పన్ను (సర్‌ఛార్జ్, 4% సెస్ కలిపి)",
    "Less TDS deducted (from your statement)": "తీసివేయండి: కట్ అయిన TDS (మీ స్టేట్‌మెంట్ నుంచి)", "Less 1% TDS (estimated)": "తీసివేయండి: 1% TDS (అంచనా)",
    "As shown in Form 26AS or your AIS": "Form 26AS లేదా మీ AIS లో చూపినట్టు", "Refund due": "రావాల్సిన రీఫండ్",
    "Losses don’t offset gains.": "నష్టాలు లాభాలను సర్దుబాటు చేయవు.", "No tax, and no relief.": "పన్ను లేదు, ఉపశమనమూ లేదు.",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>పన్ను లేదు, ఉపశమనమూ లేదు.</b> క్రిప్టో నష్టాన్ని జీతం, షేర్లు లేదా మరో క్రిప్టోతో సర్దుబాటు చేయలేరు, ముందుకు తీసుకెళ్లలేరు.",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "క్రిప్టో నష్టాన్ని జీతం, షేర్లు లేదా మరో క్రిప్టోతో సర్దుబాటు చేయలేరు, ముందుకు తీసుకెళ్లలేరు.",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "అమ్మేటప్పుడు కట్టిన ఫీజు తీసివేయరు: కొనుగోలు ఖర్చు మాత్రమే లెక్క. TDS అమ్మకం విలువపై, 30% లాభంపై.",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "లావాదేవీ చేసే ఎక్స్ఛేంజ్ 1% TDS కట్ చేసి Form 26AS, మీ AIS లో చూపిస్తుంది. అక్కడి అంకె వాడండి; ప్రతి లావాదేవీపై విడిగా కట్ కావచ్చు, కాబట్టి పైన ఉన్న అంచనా సుమారుగానే.",
    "No tax on your crypto this year": "ఈ సంవత్సరం మీ క్రిప్టోపై పన్ను లేదు", "Taxed at your slab rate, not 30%.": "30% కాదు, మీ స్లాబ్ రేటుపై పన్ను.",
    "Advance tax on the gain": "లాభంపై ముందస్తు పన్ను", "Which ITR form to file": "ఏ ITR ఫారం ఫైల్ చేయాలి",
    "Tax on more than one house": "ఒకటి కంటే ఎక్కువ ఇళ్లపై పన్ను", "Home loan tax benefit": "గృహ రుణం పన్ను ప్రయోజనం",
    "A rate above 100% is not allowed here, so we used 100%.": "ఇక్కడ 100% మించిన రేటుకు అనుమతి లేదు, కాబట్టి 100% వాడాం.",
    "Trade": "లావాదేవీ", "Tax at 30%": "30% పన్ను", "Taxed gains": "పన్ను పడే లాభాలు",
    "Tax on gains": "లాభాలపై పన్ను", "Tax on staking, mining, airdrops, gifts": "స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్‌లు, బహుమతులపై పన్ను", "TDS credit": "TDS క్రెడిట్",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 కి అమ్మారు, మైనస్ ఖర్చు $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "ఖర్చు: మీరు చెల్లించిన $1, కొనుగోలు ఫీజు $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "అమ్మకం మొత్తంలో 1%, సంవత్సరంలో అమ్మకాలు $1 దాటాక"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>నష్టాలు లాభాలను సర్దుబాటు చేయవు.</b> ఇతర లావాదేవీల్లో $2 పోగొట్టుకున్నా మీరు $1 లాభంపై 30% కడతారు. నష్టాన్ని సర్దుబాటు చేయగలిగితే మీరు $3 కట్టేవారు; ఈ నియమం వల్ల మీకు $4 ఖర్చు."),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "ఇతర లావాదేవీల్లో $2 పోగొట్టుకున్నా మీరు $1 లాభంపై 30% కడతారు. నష్టాన్ని సర్దుబాటు చేయగలిగితే మీరు $3 కట్టేవారు; ఈ నియమం వల్ల మీకు $4 ఖర్చు."),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "అమ్మేటప్పుడు కట్టిన ఫీజు, ఇక్కడ $1, తీసివేయరు: కొనుగోలు ఖర్చు మాత్రమే లెక్క. TDS అమ్మకం విలువపై, 30% లాభంపై."),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "బంధువులు కానివారి నుంచి క్రిప్టోగా వచ్చిన $1 బహుమతులు సంవత్సరంలో ₹50,000 లేదా తక్కువ, కాబట్టి పన్ను లేదు. క్రిప్టో ఇతర ఆస్తిగా లెక్క: సంవత్సరంలో వారి నుంచి వచ్చిన నగలు, "
     "షేర్లు లాంటి బహుమతులను ఈ మొత్తంలో కలపండి; డబ్బు బహుమతులకు వేరుగా ₹50,000 పరిమితి ఉంది. బంధువుల బహుమతులపై ఎప్పుడూ పన్ను లేదు."),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "మీ క్రిప్టో ఆదాయంపై పన్ను: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "మీ క్రిప్టోపై పన్ను: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 లాభంపై 30% పన్ను$2. $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 లాభంపై 30% పన్ను$2."),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", దానితో పాటు మీ స్లాబ్ రేటుపై $1 స్టేకింగ్, మైనింగ్, ఎయిర్‌డ్రాప్ లేదా బహుమతుల ఆదాయంపై పన్ను"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS తర్వాత మీరు $2 కడతారు."),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS పన్ను కంటే ఎక్కువ: $2 రీఫండ్ రావాలి."),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 కి నా క్రిప్టో పన్ను: $2 ($3 లాభంపై 30%)."),
]
