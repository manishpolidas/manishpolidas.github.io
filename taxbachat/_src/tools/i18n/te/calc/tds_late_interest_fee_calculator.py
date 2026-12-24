"""Telugu page te/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.te.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS ఆలస్య వడ్డీ, లేట్ ఫీజు",
    title=f"TDS ఆలస్య వడ్డీ, లేట్ ఫీజు కాలిక్యులేటర్, తెలుగులో | {C.SITE_NAME}",
    desc=f"TDS ఆలస్యంగా కట్ చేశారా, అసలు కట్ చేయలేదా, ఆలస్యంగా జమ చేశారా? నెలకు {_R1}, {_R15} వడ్డీ, ఆలస్యంగా ఫైల్ చేసిన స్టేట్‌మెంట్‌కు "
         f"రోజుకు {_FEE} ఫీజు, ప్రతి దశతో చూడండి.",
    blurb=f"TDS ఆలస్యంగా కట్ చేసినా జమ చేసినా నెలకు {_R1}, {_R15} వడ్డీ, ఆలస్యంగా ఫైల్ చేసిన స్టేట్‌మెంట్‌కు రోజుకు {_FEE} ఫీజు.",
    h1="TDS ఆలస్య వడ్డీ, లేట్ ఫీజు కాలిక్యులేటర్",
    lede="యజమానులు, వ్యాపారాలు, అద్దెపై TDS కట్ చేసే అద్దెదారులు, ఆస్తి కొనేవారి కోసం. TDS మొత్తం, దాన్ని కట్ చేయాల్సిన తేదీ, "
         "మీరు ఎప్పుడు కట్ చేశారు, ఎప్పుడు జమ చేశారు, స్టేట్‌మెంట్ ఎప్పుడు ఫైల్ చేశారు నమోదు చేయండి. ఆలస్యమైన ప్రతి నెల వడ్డీ, లేట్ ఫీజు చూడండి, లెక్కలోని "
         "ప్రతి దశతో.",
    small="1 ఏప్రిల్ 2026 నుంచి కట్టాల్సిన TDS కోసం, ఆదాయపు పన్ను చట్టం, 2025 కింద, ప్రభుత్వ కార్యాలయం కాని చెల్లింపుదారు కోసం. ఒక TDS "
          "మొత్తం, ఒకేసారి జమ. నమోదు చేసిన TDS మొత్తంపై వడ్డీ, దగ్గరి రూపాయికి. ఇది ఒక వర్క్‌షీట్ (worksheet): డిమాండ్ చేసే "
          "మొత్తాన్ని TRACES లో TDS ప్రాసెసింగ్ నిర్ణయిస్తుంది. " + SHORT,
    secs=[("ఏం పడుతుంది, ఎప్పటి నుంచి", [
        f"TDS కట్ చేయలేదు, లేదా ఆలస్యంగా కట్ చేశారు: కట్ చేయాల్సిన తేదీ నుంచి కట్ చేసిన తేదీ వరకు, ప్రతి నెలకు లేదా నెలలో భాగానికి {_R1} వడ్డీ "
        "(సెక్షన్ 398(3)(a)(i), పాత 201(1A)(i)).",
        f"కట్ చేశారు, కానీ ఆలస్యంగా జమ చేశారు: కట్ చేసిన తేదీ నుంచి (జమ గడువు తేదీ నుంచి కాదు) జమ చేసిన తేదీ వరకు, ప్రతి నెలకు లేదా నెలలో "
        f"భాగానికి {_R15} వడ్డీ (సెక్షన్ 398(3)(a)(ii), పాత 201(1A)(ii)).",
        f"స్టేట్‌మెంట్ ఆలస్యంగా ఫైల్ చేశారు: గడువు తేదీ మర్నాటి నుంచి ఫైల్ చేసిన రోజు వరకు రోజుకు {_FEE}, స్టేట్‌మెంట్‌లోని TDS వరకు పరిమితం (సెక్షన్ 427, పాత 234E).",
        "వడ్డీ సాధారణ వడ్డీ. ఒకే TDS పై రెండు భాగాలూ పడవచ్చు. వడ్డీని స్టేట్‌మెంట్ ఫైల్ చేసే ముందు కట్టాలి (సెక్షన్ 398(3)(b)), "
        "ఫీజు కూడా (సెక్షన్ 427(2)(b))."]),
          ("వాడిన గడువు తేదీలు", [
        "జమ, Form 138, 140, 144: తర్వాతి నెల 7వ తేదీ లోగా; మార్చిలో కట్ చేసిన TDS 30 ఏప్రిల్ లోగా (ఆదాయపు పన్ను నియమాలు, 2026 లోని నియమం 218(2)).",
        "జమ, స్టేట్‌మెంట్, Form 141: కట్ చేసిన నెల ముగిసిన 30 రోజుల్లోగా (నియమాలు 218(3), 219(5)).",
        "త్రైమాసిక స్టేట్‌మెంట్, Form 138, 140, 144: 31 జూలై (ఏప్రిల్ నుంచి జూన్), 31 అక్టోబర్ (జూలై నుంచి సెప్టెంబర్), 31 జనవరి (అక్టోబర్ నుంచి "
        "డిసెంబర్), 31 మే (జనవరి నుంచి మార్చి) (నియమం 219(4)).",
        "ఆలస్యంగా కట్ చేస్తే, జమ, స్టేట్‌మెంట్ తేదీలు మీరు నిజంగా కట్ చేసిన నెల నుంచి లెక్కిస్తారు; అసలు కట్ చేయకపోతే TDS కట్టాల్సిన "
        "నెల నుంచి. మీ స్టేట్‌మెంట్ గడువు తేదీ వేరుగా ఉంటే, ఉదాహరణకు పొడిగిస్తే, దాన్ని నమోదు చేయండి."]),
          ("నెలలు ఎలా లెక్కిస్తారు", [
        "నెలలో భాగం పూర్తి నెల: సెక్షన్ 398(3)(a) లో “every month or part of a month” అని ఉంది, నియమం 269(b) లో “any "
        "fraction of a month shall be deemed to be a full month” అని ఉంది.",
        "ఏ నెల అనేది పాఠం చెప్పదు. ఒక అర్థంలో కాలం తాకే అన్ని క్యాలెండర్ నెలలు లెక్కిస్తారు: 31 మే న కట్టాల్సి, "
        "1 జూన్ న కట్ చేస్తే 2 నెలలు. మరో అర్థంలో ప్రారంభ తేదీ నుంచి నెలలు లెక్కిస్తారు: 31 మే నుంచి 1 జూన్ 1 నెల. ఈ పేజీ క్యాలెండర్ నెలలు "
        "తీసుకుంటుంది, మీరు మరొకటి ఎంచుకోకపోతే, రెండో అర్థం ఫలితం కూడా చూపిస్తుంది. మీ అకౌంటెంట్ లేదా TRACES డిఫాల్ట్ సారాంశంతో "
        "సరిచూసుకోండి.",
        "రౌండింగ్: నియమం 269(c) “payable by the assessee” వడ్డీ కోసం మొత్తాన్ని ₹100 గుణిజానికి కిందకు రౌండ్ చేస్తుంది. TDS ప్రాసెసింగ్ "
        "చెల్లింపుదారుకు దీన్ని వర్తింపజేస్తుందో లేదో ఖచ్చితం కాదు, కాబట్టి పేజీ పూర్తి మొత్తంపై లెక్కిస్తుంది, తేడా ఉంటే రౌండ్ చేసిన "
        "అంకెను గమనికలో చూపిస్తుంది.",
        "స్టేట్‌మెంట్ ఆలస్యంగా ఫైల్ చేస్తే అసెస్సింగ్ ఆఫీసర్ (Assessing Officer) ₹10,000 నుంచి ₹1,00,000 వరకు జరిమానా కూడా విధించవచ్చు "
        "(సెక్షన్ 461, పాత 271H); TDS, ఫీజు, వడ్డీ కట్టి గడువు తేదీ నుంచి ఒక నెలలోగా స్టేట్‌మెంట్ ఫైల్ చేస్తే ఆలస్యానికి జరిమానా "
        "ఉండదు.",
        "1 ఏప్రిల్ 2026 కి ముందు కట్టాల్సిన TDS (చెల్లింపు లేదా క్రెడిట్, ఏది ముందైతే అది, 31 మార్చి 2026 న లేదా ముందు) కి 1961 చట్టం వర్తిస్తుంది "
        "(సెక్షన్లు 201(1A), 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "తాకిన క్యాలెండర్ నెలలు", "months from the start date": "ప్రారంభ తేదీ నుంచి నెలలు",
    "calendar months": "క్యాలెండర్ నెలలు", "months counted from the start date": "ప్రారంభ తేదీ నుంచి లెక్కించిన నెలలు",
    "for deducting late": "ఆలస్యంగా కట్ చేసినందుకు", "for not deducting": "కట్ చేయనందుకు", "for depositing late": "ఆలస్యంగా జమ చేసినందుకు",
    "late fee": "లేట్ ఫీజు",
    ", the date you deducted it": ", మీరు కట్ చేసిన తేదీ", ", the date you deposited it": ", మీరు జమ చేసిన తేదీ",
    ", the date of the payee’s return (398(3)(c))": ", చెల్లింపు పొందినవారి రిటర్న్ తేదీ (398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS మొత్తం",
    "The tax that should have been deducted on this payment": "ఈ చెల్లింపుపై కట్ చేయాల్సిన పన్ను",
    "Date it should have been deducted": "కట్ చేయాల్సిన తేదీ",
    "The date you paid or credited the amount, whichever came first": "మీరు మొత్తం చెల్లించిన లేదా క్రెడిట్ చేసిన తేదీ, ఏది ముందైతే అది",
    "Did you deduct it?": "మీరు కట్ చేశారా?", "Yes, late": "అవును, ఆలస్యంగా", "Yes, on time": "అవును, సమయానికి", "No, not deducted": "లేదు, కట్ చేయలేదు",
    "Date you actually deducted it": "మీరు నిజంగా కట్ చేసిన తేదీ", "Only if you deducted it late": "ఆలస్యంగా కట్ చేస్తేనే",
    "Date you deposited it": "మీరు జమ చేసిన తేదీ", "Or the day you plan to deposit it": "లేదా జమ చేయాలనుకున్న రోజు",
    "The statement": "స్టేట్‌మెంట్", "Statement or return": "స్టేట్‌మెంట్ లేదా రిటర్న్",
    "This also sets the deposit due date": "ఇది జమ గడువు తేదీని కూడా నిర్ణయిస్తుంది",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: త్రైమాసిక స్టేట్‌మెంట్, నివాసులకు చెల్లింపులు (పాత 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: త్రైమాసిక స్టేట్‌మెంట్, జీతం (పాత 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: త్రైమాసిక స్టేట్‌మెంట్, ప్రవాసులకు చెల్లింపులు (పాత 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: చలాన్-కమ్-స్టేట్‌మెంట్, వ్యక్తి కొన్న అద్దె లేదా ఆస్తి, 194M చెల్లింపులు, క్రిప్టో",
    "Due date of the statement": "స్టేట్‌మెంట్ గడువు తేదీ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "ఖాళీగా వదిలితే: కట్ చేసిన త్రైమాసికం లేదా నెలకు నియమాల నుంచి లెక్కిస్తాం",
    "Date you filed it": "మీరు ఫైల్ చేసిన తేదీ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "లేదా ఫైల్ చేయాలనుకున్న రోజు. ఖాళీగా వదిలితే: లేట్ ఫీజు లెక్కించం",
    "TDS in the whole statement": "స్టేట్‌మెంట్ మొత్తంలో TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "ఫీజు దీనికి మించకూడదు. ఖాళీగా వదిలితే: పైన ఉన్న TDS మొత్తం",
    "Counting months, and the payee’s own return": "నెలల లెక్క, చెల్లింపు పొందినవారి సొంత రిటర్న్",
    "Count part of a month as": "నెలలో భాగాన్ని ఇలా లెక్కించండి",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "చట్టం “every month or part of a month” అంటుంది కానీ ఏ రకమైన నెలో చెప్పదు. క్యాలెండర్ నెలలు అంతే లేదా ఎక్కువ ఇస్తాయి.",
    "Each calendar month touched": "తాకిన ప్రతి క్యాలెండర్ నెల", "Months from the start date": "ప్రారంభ తేదీ నుంచి నెలలు",
    "Payee filed their return on": "చెల్లింపు పొందినవారు రిటర్న్ ఫైల్ చేసిన తేదీ",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "మీరు కట్ చేయకపోతే, చెల్లింపు పొందినవారు ఫైల్ చేసి, ఈ ఆదాయాన్ని లెక్కించి, పన్ను కట్టి, అకౌంటెంట్ Form 149 లో ధృవీకరిస్తేనే",
    "Interest and fee on this TDS": "ఈ TDS పై వడ్డీ, ఫీజు",
    "Keep a TDS ledger for the year": "సంవత్సరానికి TDS లెడ్జర్ నిర్వహించండి", "Check the TDS rate and limit": "TDS రేటు, పరిమితి సరిచూడండి",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "రేట్లు లోడ్ కాలేదు. పేజీని మళ్లీ లోడ్ చేయండి.",
    "Enter the TDS amount and the date it should have been deducted.": "TDS మొత్తం, దాన్ని కట్ చేయాల్సిన తేదీ నమోదు చేయండి.",
    "The TDS amount can’t be below zero.": "TDS మొత్తం సున్నా కంటే తక్కువ ఉండకూడదు.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS కట్ చేయాల్సిన తేదీ నమోదు చేయండి: మీరు మొత్తం చెల్లించిన లేదా క్రెడిట్ చేసిన తేదీ, ఏది ముందైతే అది.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "మీరు TDS నిజంగా కట్ చేసిన తేదీ నమోదు చేయండి, లేదా “అవును, సమయానికి” లేదా “లేదు, కట్ చేయలేదు” ఎంచుకోండి.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "మీరు కట్ చేసిన తేదీ కట్ చేయాల్సిన తేదీ కంటే ముందు ఉండకూడదు. ముందే కట్ చేస్తే “అవును, సమయానికి” ఎంచుకోండి.",
    "Enter the date you deposited the TDS, or the day you plan to.": "మీరు TDS జమ చేసిన తేదీ, లేదా జమ చేయాలనుకున్న రోజు నమోదు చేయండి.",
    "The deposit date can’t be before the date you deducted the TDS.": "జమ తేదీ మీరు TDS కట్ చేసిన తేదీ కంటే ముందు ఉండకూడదు.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "జమ తేదీ TDS కట్ చేయాల్సిన తేదీ కంటే ముందు ఉండకూడదు.",
    "No interest or fee <em>on these dates</em>": "<em>ఈ తేదీలకు</em> వడ్డీ గానీ ఫీజు గానీ లేదు",
    "No interest or fee on these dates": "ఈ తేదీలకు వడ్డీ గానీ ఫీజు గానీ లేదు",
    "No interest or fee on these dates.": "ఈ తేదీలకు వడ్డీ గానీ ఫీజు గానీ లేదు.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS సమయానికి కట్ చేసి జమ చేశారు, స్టేట్‌మెంట్ గడువు తేదీలోగా ఫైల్ చేశారు.",
    "TDS deducted and deposited on time.": "TDS సమయానికి కట్ చేసి జమ చేశారు.",
    "Late statement fee": "ఆలస్య స్టేట్‌మెంట్ ఫీజు", "Days late": "ఆలస్యమైన రోజులు", "Not entered": "నమోదు చేయలేదు",
    "Deposit was due by": "జమ గడువు", "Statement was due by": "స్టేట్‌మెంట్ గడువు తేదీ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "స్టేట్‌మెంట్ ఫైల్ చేసే ముందు వడ్డీ కట్టండి (సెక్షన్ 398(3)(b)). లేట్ ఫీజు చూడటానికి ఫైలింగ్ తేదీ చేర్చండి.",
    "Should have been deducted on": "కట్ చేయాల్సిన తేదీ", "The date of payment or credit, whichever came first": "చెల్లింపు లేదా క్రెడిట్ తేదీ, ఏది ముందైతే అది",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "ఆలస్యంగా కట్ చేసినందుకు వడ్డీ, 398(3)(a)(i), పాత 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "కట్ చేయనందుకు వడ్డీ, 398(3)(a)(i), పాత 201(1A)",
    "Deducted on time, so nothing is charged": "సమయానికి కట్ చేశారు, కాబట్టి ఏమీ పడదు",
    "Deposit due date": "జమ గడువు",
    "The 7th of the next month after you deducted it (rule 218)": "మీరు కట్ చేసిన తర్వాతి నెల 7వ తేదీ (నియమం 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS కట్టాల్సిన తర్వాతి నెల 7వ తేదీ (నియమం 218)",
    "30 April, for March after you deducted it (rule 218)": "30 ఏప్రిల్, మీరు కట్ చేసిన మార్చి కోసం (నియమం 218)",
    "30 April, for March after the TDS fell due (rule 218)": "30 ఏప్రిల్, TDS కట్టాల్సిన మార్చి కోసం (నియమం 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "మీరు కట్ చేసిన నెల ముగిసిన 30 రోజుల్లో (నియమం 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS కట్టాల్సిన నెల ముగిసిన 30 రోజుల్లో (నియమం 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "ఆలస్యంగా జమ చేసినందుకు వడ్డీ, 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "ఆలస్యంగా జమ చేసినందుకు వడ్డీ, 398(3)(a)(ii), పాత 201(1A)",
    "Nothing was deducted, so this part does not apply": "ఏమీ కట్ చేయలేదు, కాబట్టి ఈ భాగం వర్తించదు",
    "Statement due date": "స్టేట్‌మెంట్ గడువు తేదీ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: నెల ముగిసిన 30 రోజుల్లో (నియమం 219(5))",
    "Late fee, section 427, old 234E": "లేట్ ఫీజు, సెక్షన్ 427, పాత 234E",
    "Enter the date you filed or plan to file to work it out": "లెక్కించడానికి మీరు ఫైల్ చేసిన లేదా చేయాలనుకున్న తేదీ నమోదు చేయండి",
    "Interest and fee in all": "మొత్తం వడ్డీ, ఫీజు",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "మిమ్మల్ని డిఫాల్ట్‌గా చూడకపోతేనే 1% చెల్లింపు పొందినవారి రిటర్న్ వరకు నడుస్తుంది: చెల్లింపు పొందినవారు ఆదాయాన్ని కలిపి, పన్ను కట్టి, అకౌంటెంట్ Form 149 లో ధృవీకరించాలి (సెక్షన్ 398(2))."
        "",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "చట్టం 1% ను పన్ను “కట్ చేసిన” తేదీ వరకు నడిపిస్తుంది. అసలు కట్ చేయని చోట, మీరు జమ చేసిన తేదీ వరకు లెక్కిస్తాం. ఈ అర్థం ధృవీకరించలేదు; చెల్లింపు పొందినవారు ఫైల్ చేసి కట్టి ఉంటే, వారి రిటర్న్ కోసం ఐచ్ఛిక పెట్టె చూడండి."
        "",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "స్టేట్‌మెంట్ తేదీ TDS కట్టాల్సిన నెల ప్రకారం. ఆ నెల స్టేట్‌మెంట్ వేరే తేదీకి గడువు ఉంటే, దాన్ని నమోదు చేయండి.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "వడ్డీ, ఫీజు: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. నెలల లెక్క విధానం: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "ఆలస్యంగా కట్ చేయడం, నెలకు $1"),
    (r"^Depositing late, " + RATE + r" a month$", "ఆలస్యంగా జమ చేయడం, నెలకు $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>జరిమానా ప్రమాదం.</b> $1 తర్వాత ఒక నెలకు మించి ఫైల్ చేశారు, కాబట్టి అసెస్సింగ్ ఆఫీసర్ (Assessing Officer) $2 నుంచి $3 వరకు జరిమానా కూడా "
     "విధించవచ్చు (సెక్షన్ 461, పాత 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "TDS, ఫీజు, వడ్డీ ఫైల్ చేసే ముందు కట్టి, $1 లోగా ఫైల్ చేస్తే <b>ఆలస్యానికి జరిమానా లేదు</b> (సెక్షన్ 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 నుంచి $2$3 వరకు: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 న జమ చేశారు, గడువులోగా, కాబట్టి ఏమీ పడదు"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 న జమ చేశారు, గడువు తర్వాత, కాబట్టి వడ్డీ కట్ చేసిన తేదీ $2 నుంచి నడుస్తుంది: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: త్రైమాసిక గడువు తేదీ (నియమం 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 న ఫైల్ చేశారు, గడువులోగా, కాబట్టి ఫీజు లేదు"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 నుంచి $2 వరకు: $3 × $4 = $5, కట్ చేయాల్సిన పన్ను $6 వరకు పరిమితం"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 నుంచి $2 వరకు: $3 × $4 = $5, $6 పరిమితిలోనే"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>లెక్కించే మరో విధానం.</b> $1 తో వడ్డీ $3 బదులు $2 ($4), మొత్తం $5. ఏ నెల అని చట్టం చెప్పదు."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 వద్ద $1, $4 వద్ద $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 వద్ద $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "TDS ను ముందుగా $1 కి కిందకు రౌండ్ చేస్తే (నియమం 269(c); TDS వడ్డీకి ధృవీకరించలేదు), వడ్డీ $2 అవుతుంది."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "జమ, స్టేట్‌మెంట్ తేదీలు మీరు కట్ చేసిన నెల $1 ప్రకారం. ఆ చెల్లింపు స్టేట్‌మెంట్ వేరే తేదీకి గడువు ఉంటే, దాన్ని నమోదు చేయండి."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "స్టేట్‌మెంట్ మొత్తంలో TDS ఈ TDS కంటే తక్కువ ఉండదు, కాబట్టి పరిమితి $1."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "ఇది ఆదాయపు పన్ను చట్టం, 2025 కింద $1 నుంచి కట్టాల్సిన TDS కోసం. చెల్లింపు లేదా క్రెడిట్ 31 మార్చి 2026 న లేదా ముందు జరిగిన చోట 1961 చట్టం వర్తిస్తుంది (సెక్షన్లు 201(1A), 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS ఆలస్య వడ్డీ, ఫీజు: $1 (ఆలస్యంగా కట్ చేసినందుకు $2, ఆలస్యంగా జమ చేసినందుకు $3, లేట్ ఫీజు $4). TaxBachat లో లెక్కించినది; సలహా కాదు."),
]
