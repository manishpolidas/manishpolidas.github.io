"""Hindi page hi/ca-handoff-pack/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/ca_handoff.py (the form), static/t/cap-page.js and static/t/cap-core.js (the pack).
The names of other calculators and tax breaks in a pack come from the page's data and stay as the table has them
(those with a Hindi page are translated by their own entries; others stay in English: see REVIEW.md)."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, D

PAGE = dict(
    name="CA के लिए काग़ज़ों का पैक",
    title=f"चार्टर्ड अकाउंटेंट (CA) के लिए कर पैक, हिन्दी में | {C.SITE_NAME}",
    desc="अपनी सहेजी प्रोफ़ाइल, दोनों व्यवस्थाओं की तुलना, परिदृश्य, कर छूट की जाँच और ज़रूरी काग़ज़ों की सूची एक प्रिंट होने वाले पन्ने में CA के लिए जोड़ें।",
    blurb="सहेजी प्रोफ़ाइल, व्यवस्थाओं की तुलना, परिदृश्य और काग़ज़ों की सूची, CA के लिए एक प्रिंट होने वाले पन्ने में।",
    h1="CA के लिए काग़ज़ों का पैक",
    lede="एक प्रिंट होने वाला पन्ना, उसी से जो यह ब्राउज़र पहले से सहेजे हुए है: आपकी प्रोफ़ाइल, पुरानी और नई व्यवस्था आमने-सामने, सहेजे परिदृश्य, "
         "आपकी चिह्नित कर छूटें, सहेजे कैलकुलेटर नतीजे, साथ लाने वाले काग़ज़ और आपके सवालों के लिए जगह।",
    small="पैक सिर्फ़ वही दोहराता है जो इस ब्राउज़र ने सहेजा है, और प्रोफ़ाइल पर आधारित एक अनुमान। यह कोई आधिकारिक दस्तावेज़ नहीं। हर आँकड़ा अपने "
          "रिकॉर्ड और किसी चार्टर्ड अकाउंटेंट से जाँचें। " + SHORT,
    secs=[("यह कैसे काम करता है", [
        "<b>साइट को आम तरह इस्तेमाल करें।</b> कैलकुलेटर आपके आँकड़े टाइप करते समय इसी ब्राउज़र में सहेज लेते हैं। एक बार My TaxBachat पर अपनी "
        "प्रोफ़ाइल भर दें।",
        "<b>हिस्से चुनें।</b> साझा करने से पहले हिस्से बंद करें, PAN छिपाएँ, या निजी ब्योरा हटाएँ।",
        "<b>प्रिंट या डाउनलोड करें।</b> “प्रिंट करें या PDF में सहेजें” (A4) चुनें, या वही डेटा शीट में पाने के लिए Excel डाउनलोड करें।"]),
          ("सवाल", [
        "<b>क्या पैक मेरे डिवाइस से बाहर जाता है?</b> नहीं। यह आपके ब्राउज़र में, उसी से बनता है जो इस ब्राउज़र ने सहेजा है। कुछ अपलोड नहीं होता, और "
        "आपका PAN सहेजा नहीं जाता।",
        "<b>“निजी ब्योरा हटाएँ” क्या करता है?</b> यह आपका नाम, PAN, प्रोफ़ाइल का नाम, राज्य और परिदृश्यों के नाम हटा देता है, और सहेजे Form 16, "
        "वेतन पर्ची, TDS और AIS नतीजों की सारांश पंक्तियाँ भी, जिनमें नाम हो सकते हैं। रकमें रहती हैं, क्योंकि CA को उनकी ज़रूरत है। जो सवाल आप "
        "लिखते हैं, वे जैसे लिखे वैसे ही आते हैं।",
        "<b>कोई कैलकुलेटर क्यों नहीं दिख रहा?</b> सिर्फ़ उसी कैलकुलेटर का नतीजा सहेजा होता है जिसे आपने इस ब्राउज़र में इस्तेमाल किया है। उसे खोलें, "
        "आँकड़े डालें, और वापस आएँ।",
        "<b>क्या व्यवस्थाओं की तुलना मेरा कर है?</b> यह सिर्फ़ प्रोफ़ाइल से निकला अनुमान है। आपका CA आपके काग़ज़ों से काम करेगा।"])])

W = {"Old regime": "पुरानी व्यवस्था", "New regime": "नई व्यवस्था"}

E = {
    # the form (tools/ca_handoff.py)
    "Your pack": "आपका पैक", "What goes in the pack": "पैक में क्या जाएगा",
    "Each section reads only what this browser has saved. A section with nothing saved says so.":
        "हर हिस्सा सिर्फ़ वही पढ़ता है जो इस ब्राउज़र ने सहेजा है। जिस हिस्से में कुछ सहेजा नहीं, वह यही बताता है।",
    "Profile": "प्रोफ़ाइल", "Salary, rent, home loan and the rest of the profile in use": "वेतन, किराया, होम लोन और इस्तेमाल में चल रही प्रोफ़ाइल की बाक़ी बातें",
    "Regime comparison": "व्यवस्थाओं की तुलना", "Tax in each regime, worked from the profile": "हर व्यवस्था में कर, प्रोफ़ाइल से निकाला गया",
    "Saved scenarios": "सहेजे परिदृश्य", "Tax-break audit": "कर छूटों की जाँच",
    "Breaks you marked Applied, Interested or Not applicable": "जिन छूटों को आपने “लिया”, “रुचि है” या “लागू नहीं” चिह्नित किया",
    "Saved calculator results": "सहेजे कैलकुलेटर नतीजे",
    "Income tax, HRA, home loan, capital gains, slip decoder, Form 16, TDS match": "आयकर, HRA, होम लोन, पूँजीगत लाभ, वेतन पर्ची, Form 16, TDS मिलान",
    "Documents to bring": "साथ लाने वाले काग़ज़", "Open questions box": "खुले सवालों का खाना",
    "Your details": "आपका ब्योरा", "Name": "नाम", "Your name": "आपका नाम",
    "Optional. Not kept in this browser after you leave the page.": "वैकल्पिक। पन्ना छोड़ने के बाद इस ब्राउज़र में नहीं रखा जाता।",
    "Mask my PAN": "मेरा PAN छिपाएँ", "Shows ABCXXXXXXF instead of the full number": "पूरे नंबर की जगह ABCXXXXXXF दिखाता है",
    "Remove personal details": "निजी ब्योरा हटाएँ",
    "Leaves out your name, PAN, profile name, state, scenario names and document-reader summaries":
        "आपका नाम, PAN, प्रोफ़ाइल का नाम, राज्य, परिदृश्यों के नाम और दस्तावेज़ पढ़ने वाले औज़ारों के सारांश हटा देता है",
    "Open questions": "खुले सवाल", "What do you want to ask your CA?": "आप अपने CA से क्या पूछना चाहते हैं?", "One question a line": "हर पंक्ति में एक सवाल",
    "Can I switch regime this year?\nHow is my RSU income taxed?": "क्या मैं इस साल व्यवस्था बदल सकता/सकती हूँ?\nमेरी RSU आय पर कर कैसे लगता है?",
    "Fill in the steps above to see your pack.": "अपना पैक देखने के लिए ऊपर के क़दम भरें।",
    # results (static/t/cap-page.js, static/t/cap-core.js)
    "Choose at least one section to turn on.": "कम से कम एक हिस्सा चालू करें।",
    "Preview below. Print or save as PDF, or download the Excel file.": "झलक नीचे है। प्रिंट करें या PDF में सहेजें, या Excel फ़ाइल डाउनलोड करें।",
    "The PAN you typed is not in the usual form (five letters, four digits, one letter), so it is left out of the pack. Check it and type it again.":
        "आपका डाला PAN आम रूप (पाँच अक्षर, चार अंक, एक अक्षर) में नहीं है, इसलिए पैक में नहीं डाला गया। जाँचकर फिर से लिखें।",
    "I put together a tax pack for my CA with TaxBachat, in my browser. Nothing was uploaded.":
        "मैंने TaxBachat से अपने CA के लिए कर पैक अपने ब्राउज़र में बनाया। कुछ अपलोड नहीं हुआ।",
    "Tax pack for my chartered accountant": "मेरे चार्टर्ड अकाउंटेंट के लिए कर पैक", "Prepared on": "तैयार किया", "Tax year": "कर वर्ष",
    "PAN": "PAN", "Gross salary a year": "साल का कुल वेतन", "Basic pay a year": "साल का मूल वेतन", "HRA a year": "साल का HRA",
    "Rent paid a year": "साल में दिया किराया", "City": "शहर", "Age": "उम्र", "Regime in use": "चल रही व्यवस्था",
    "Home-loan interest a year": "साल का होम लोन ब्याज", "Home-loan principal a year": "साल का होम लोन मूलधन", "Your EPF a year": "साल का आपका EPF",
    "Residence for tax": "कर के लिए निवास", "State": "राज्य", "Metro": "महानगर", "Other city": "दूसरा शहर",
    "New regime": "नई व्यवस्था", "Old regime": "पुरानी व्यवस्था", "Resident": "निवासी", "Non-resident": "अनिवासी",
    "No profile figures are saved in this browser. Fill in the profile on My TaxBachat.":
        "इस ब्राउज़र में प्रोफ़ाइल के कोई आँकड़े सहेजे नहीं हैं। My TaxBachat पर प्रोफ़ाइल भरें।",
    "Add a salary to your profile to compare the regimes.": "व्यवस्थाओं की तुलना के लिए अपनी प्रोफ़ाइल में वेतन डालें।",
    "Total tax with cess": "सेस के साथ कुल कर", "Lower of the two": "दोनों में कम", "Regime you noted in your profile": "प्रोफ़ाइल में आपकी लिखी व्यवस्था",
    "No scenarios are saved. Use “Save as scenario” on a calculator.": "कोई परिदृश्य सहेजा नहीं है। किसी कैलकुलेटर पर “परिदृश्य के रूप में सहेजें” इस्तेमाल करें।",
    "Scenario": "परिदृश्य", "Calculator": "कैलकुलेटर", "Result": "नतीजा", "Saved": "सहेजा", "No result saved": "कोई नतीजा सहेजा नहीं",
    "Applied": "लिया", "Interested": "रुचि है", "Not applicable": "लागू नहीं",
    "No breaks are marked yet. Mark them on the list or on each break’s page.": "अभी कोई छूट चिह्नित नहीं। सूची में या हर छूट के पन्ने पर चिह्नित करें।",
    "Break": "छूट", "Status you set": "आपकी चुनी स्थिति",
    "No calculator results are saved in this browser yet.": "इस ब्राउज़र में अभी कोई कैलकुलेटर नतीजा सहेजा नहीं है।",
    "Figures saved, no result line": "आँकड़े सहेजे, नतीजे की पंक्ति नहीं",
    "Result saved (summary left out to remove personal details)": "नतीजा सहेजा (निजी ब्योरा हटाने के लिए सारांश छोड़ा गया)",
    "[PAN removed]": "[PAN हटाया गया]",
    "Where a calculator or tool has no saved state here, it is left out. Re-run it to add it.":
        "जिस कैलकुलेटर या औज़ार का यहाँ कुछ सहेजा नहीं, वह छोड़ दिया गया है। जोड़ने के लिए उसे फिर से चलाएँ।",
    "Open questions for my CA": "मेरे CA के लिए खुले सवाल",
    "PAN card and Aadhaar": "PAN कार्ड और आधार", "To log in, e-verify and link your return.": "लॉग इन, ई-सत्यापन और रिटर्न जोड़ने के लिए।",
    "Bank account details, with the IFSC code": "बैंक खाते का ब्योरा, IFSC कोड के साथ",
    "For a refund. The account should be validated on the e-filing portal.": "रिफंड के लिए। खाता ई-फ़ाइलिंग पोर्टल पर सत्यापित होना चाहिए।",
    "AIS and Form 26AS from the e-filing portal": "ई-फ़ाइलिंग पोर्टल से AIS और Form 26AS",
    "So the income and tax deducted in your return match what the department holds.": "ताकि रिटर्न की आय और कटा कर विभाग के रिकॉर्ड से मेल खाए।",
    "Form 16 (Form 130 from tax year 2026-27) from each employer": "हर नियोक्ता से Form 16 (कर वर्ष 2026-27 से Form 130)",
    "Salary and TDS for the year. Confirm the form name for your year with your employer.": "साल का वेतन और TDS। अपने साल का फ़ॉर्म नाम नियोक्ता से पक्का करें।",
    "Salary slips, March and one other month": "वेतन पर्चियाँ, मार्च और कोई एक और महीना", "To check allowances and deductions.": "भत्ते और कटौतियाँ जाँचने के लिए।",
    "Bank and post-office interest statements or certificates": "बैंक और डाकघर के ब्याज स्टेटमेंट या प्रमाणपत्र",
    "Interest is income even where no TDS was cut.": "ब्याज आय है, TDS न कटा हो तब भी।",
    "Rent receipts and the rent agreement": "किराये की रसीदें और किरायानामा", "For an HRA claim.": "HRA के दावे के लिए।",
    "Landlord’s name and PAN": "मकान-मालिक का नाम और PAN",
    "Rent above ₹1 lakh a year; the HRA declaration asks for it.": "साल में ₹1 लाख से ज़्यादा किराया; HRA घोषणा में यह माँगा जाता है।",
    "Home-loan interest and principal certificate from the lender": "क़र्ज़ देने वाले से होम लोन के ब्याज और मूलधन का प्रमाणपत्र",
    "For interest and principal claims.": "ब्याज और मूलधन के दावों के लिए।",
    "Sale or possession documents for the house": "मकान की बिक्री या क़ब्ज़े के काग़ज़", "Where a home-loan claim is made.": "जहाँ होम लोन का दावा हो।",
    "Passport pages and travel dates; foreign tax details": "पासपोर्ट के पन्ने और यात्रा की तारीख़ें; विदेशी कर का ब्योरा",
    "To settle residential status and any foreign tax credit.": "निवास की स्थिति और विदेशी कर क्रेडिट तय करने के लिए।",
    "Broker or fund capital-gains statements, with buy and sell dates": "ब्रोकर या फ़ंड के पूँजीगत लाभ स्टेटमेंट, ख़रीद और बिक्री की तारीख़ों के साथ",
    "To work out gains. Property: sale and purchase deeds, and improvement bills.": "लाभ निकालने के लिए। संपत्ति: बिक्री और ख़रीद के दस्तावेज़, और सुधार के बिल।",
    "Printouts of your TDS match from Form 16, Form 26AS and AIS": "Form 16, Form 26AS और AIS से आपके TDS मिलान के प्रिंट",
    "To show how the TDS credit was matched.": "यह दिखाने के लिए कि TDS क्रेडिट कैसे मिलाया गया।",
    "You marked this break as applied.": "आपने इस छूट को “लिया” चिह्नित किया।",
    "Made in the browser from figures saved on this device, with TaxBachat (": "इस डिवाइस पर सहेजे आँकड़ों से, ब्राउज़र में, TaxBachat से बनाया गया (",
    "). Information, not advice. Not an official document: check every figure against your own records and the e-filing portal.":
        ")। यह जानकारी है, सलाह नहीं। यह आधिकारिक दस्तावेज़ नहीं: हर आँकड़ा अपने रिकॉर्ड और ई-फ़ाइलिंग पोर्टल से जाँचें।",
    "(space for your questions)": "(आपके सवालों के लिए जगह)",
    "Information, not advice. Not an official document.": "यह जानकारी है, सलाह नहीं। यह आधिकारिक दस्तावेज़ नहीं।",
    "Item": "मद",
}

P = [
    # ca-handoff-pack (static/t/cap-page.js, static/t/cap-core.js)
    (r"^Your pack has (\d+) sections?$", "आपके पैक में $1 हिस्से हैं"),
    (r"^Profile: ([^<]+)$", "प्रोफ़ाइल: $1"),
    (r"^Regime comparison, tax year (\d{4}-\d{2})$", "व्यवस्थाओं की तुलना, कर वर्ष $1"),
    (r"^(Old regime|New regime), by " + A + r"$", "$1, $2 से"),
    (r"^Worked from the profile only: the standard deduction, ([^<]*)and no other income or deduction\. A chartered accountant will work from your documents\.$",
     "सिर्फ़ प्रोफ़ाइल से निकाला गया: मानक कटौती, $1और कोई दूसरी आय या कटौती नहीं। चार्टर्ड अकाउंटेंट आपके काग़ज़ों से काम करेगा।"),
    (r"^an estimated HRA exemption of " + A + r", ([^<]*)$", "लगभग $1 की HRA छूट, $2"),
    (r"^home-loan interest of " + A + r", ([^<]*)$", "$1 का होम लोन ब्याज, $2"),
    (r"^EPF and loan principal of " + A + r" under 80C \(old regime\), $", "80C में $1 का EPF और लोन मूलधन (पुरानी व्यवस्था), "),
    (r"^Scenario (\d+)$", "परिदृश्य $1"),
    (r"^(\d+) applied, (\d+) interested, (\d+) not applicable\.$", "$1 लिया, $2 रुचि है, $3 लागू नहीं।"),
    (r"^Proof for ([^<]+?)\. You marked this break as applied\.$", "$1 का सबूत। आपने इस छूट को “लिया” चिह्नित किया।"),
    (r"^Proof for ([^<]+)$", "$1 का सबूत"),
    (r"^Made in the browser from figures saved on this device, with TaxBachat \(([^)<]*)\)\. Information, not advice\. Not an official document: check every figure against your own records and the e-filing portal\.$",
     "इस डिवाइस पर सहेजे आँकड़ों से, ब्राउज़र में, TaxBachat ($1) से बनाया गया। यह जानकारी है, सलाह नहीं। यह आधिकारिक दस्तावेज़ नहीं: हर आँकड़ा अपने "
     "रिकॉर्ड और ई-फ़ाइलिंग पोर्टल से जाँचें।"),
]
