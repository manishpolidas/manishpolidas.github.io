"""Hindi page hi/bulk-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/pro_tools.py (the bulk form), static/t/pt-bulk.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE

Y = C.TAX_YEAR

PAGE = dict(
    name="HR और CA के लिए बल्क कर कैलकुलेटर",
    title=f"बल्क कर कैलकुलेटर हिन्दी में: पूरे payroll का कर एक साथ, {Y} | {C.SITE_NAME}",
    desc="वेतनों की CSV चिपकाएँ या लोड करें और हर कर्मचारी का दोनों व्यवस्थाओं में कर, बेहतर व्यवस्था और हर महीने का TDS देखें।",
    blurb="वेतनों की CSV चिपकाएँ या लोड करें: हर कर्मचारी का दोनों व्यवस्थाओं में कर, बेहतर व्यवस्था और महीने का TDS।",
    h1="बल्क कर कैलकुलेटर: पूरा payroll एक साथ",
    lede="वेतनों की तालिका चिपकाएँ या CSV फ़ाइल लोड करें, और हर व्यक्ति का पुरानी और नई व्यवस्था में कर, कौन-सी सस्ती है, कितनी बचत होती है और हर महीने का TDS देखें। "
         "फिर नतीजे CSV या Excel में डाउनलोड करें। सब कुछ आपके ब्राउज़र में ही रहता है।",
    small=f"सिर्फ़ वेतन की आय, निवासियों के लिए, कर वर्ष {Y}। सीमाएँ और दरें {Y} में लागू वाली हैं। " + SHORT,
    secs=[("कॉलम", [
        "हर कर्मचारी के लिए एक पंक्ति, और सबसे ऊपर कॉलम के नामों वाली पंक्ति (header)। कॉलम के नाम अंग्रेज़ी में रहते हैं, जैसे name, gross salary, basic, HRA received, rent, 80C, 80D, age।",
        "मिलते-जुलते नाम (जैसे “employee id”, “basic pay”) भी पहचाने जाते हैं। रकमें पूरे साल की हैं; खाली खाना शून्य गिना जाता है।",
        "gross salary ज़रूरी है और इसमें नियोक्ता का NPS योगदान शामिल है।"]),
          ("गणना क्या मानती है", [
        "आयकर उसी इंजन से है जिससे पुरानी बनाम नई व्यवस्था का कैलकुलेटर चलता है: स्लैब, छूट (rebate), सरचार्ज, मार्जिनल रिलीफ़ और उपकर।",
        "आय सिर्फ़ वेतन है: दूसरी आय, पूंजीगत लाभ, दूसरा नियोक्ता और अनुलाभ यहाँ नहीं हैं।",
        "नई व्यवस्था: मानक कटौती और नियोक्ता का NPS योगदान। पुरानी व्यवस्था: मानक कटौती, HRA छूट, 80C, 80D, NPS, नियोक्ता का NPS और होम लोन ब्याज, हर एक अपनी सीमा में।",
        "महीने का TDS सस्ती व्यवस्था का कर ÷ 12 है। असली TDS हर कर्मचारी की चुनी व्यवस्था, जुड़ने के महीने और बोनस पर निर्भर है।",
        "डेटा कहीं नहीं भेजा जाता: फ़ाइल ब्राउज़र में ही पढ़ी जाती है, और पंक्तियाँ न सहेजी जाती हैं न शेयर लिंक में जाती हैं।"])])

W = {}

_LBL = {"Parents’ 80D": "माता-पिता का 80D", "Gross salary": "कुल वेतन", "Basic": "मूल वेतन", "HRA received": "मिला HRA", "Rent": "किराया",
        "80C": "80C", "80D": "80D", "NPS employee": "कर्मचारी का NPS", "Employer NPS": "नियोक्ता का NPS", "Home loan interest": "होम लोन ब्याज"}
_NOTE = r"(?:Parents’ 80D capped|80C capped|80D capped|NPS over|NPS capped|Employer NPS above|Loan interest capped|No rent given|No basic pay given|Metro not given|Age not given)"
_PROB = (r"(?:More columns than|(?:" + "|".join(_LBL) + r") is (?:not a number|negative|larger)|Gross salary is|Basic is more|HRA is more|Employer NPS is more|Age is not|Age should"
         r"|Parent 60 or older should|Metro should|A quote was opened)")

E = {
    # bulk-tax-calculator: the form (tools/pro_tools.py bulk)
    "Paste your rows": "अपनी पंक्तियाँ चिपकाएँ",
    "First row is the column names. Commas, tabs (straight from Excel) and quoted numbers like \"12,50,000\" all work. Up to 2,000 rows.":
        "पहली पंक्ति में कॉलम के नाम हों (अंग्रेज़ी में, जैसे नमूने में)। कॉमा, टैब (सीधे Excel से) और कोटेशन में लिखी संख्याएँ, जैसे \"12,50,000\", सब चलते हैं। 2,000 पंक्तियों तक।",
    "First row is the column names. Commas, tabs (straight from Excel) and quoted numbers like “12,50,000” all work. Up to 2,000 rows.":
        "पहली पंक्ति में कॉलम के नाम हों (अंग्रेज़ी में, जैसे नमूने में)। कॉमा, टैब (सीधे Excel से) और कोटेशन में लिखी संख्याएँ, जैसे “12,50,000”, सब चलते हैं। 2,000 पंक्तियों तक।",
    "Or pick a CSV file": "या CSV फ़ाइल चुनें",
    "Fill with sample rows": "नमूने की पंक्तियाँ भरें",
    "Download sample CSV": "नमूने की CSV डाउनलोड करें",
    "The file is read in your browser. Nothing is uploaded, saved or sent anywhere, and the rows are forgotten when you close the page. In Excel, use File, Save As, CSV.":
        "फ़ाइल आपके ब्राउज़र में ही पढ़ी जाती है। कुछ भी अपलोड, सेव या कहीं भेजा नहीं जाता, और पन्ना बंद करते ही पंक्तियाँ भुला दी जाती हैं। Excel में File, Save As, CSV चुनें।",
    "Sort the results by": "नतीजे किस क्रम में दिखें",
    "Order in your file": "आपकी फ़ाइल का क्रम",
    "Name, A to Z": "नाम, A से Z",
    "Gross salary, highest first": "कुल वेतन, सबसे ज़्यादा पहले",
    "Tax payable, highest first": "देय कर, सबसे ज़्यादा पहले",
    "Saving from the better regime, highest first": "बेहतर व्यवस्था से बचत, सबसे ज़्यादा पहले",
    "Monthly TDS, highest first": "महीने का TDS, सबसे ज़्यादा पहले",
    # bulk-tax-calculator: what static/t/pt-bulk.js writes
    "Add your rows (paste them in) to see the results.": "नतीजे देखने के लिए अपनी पंक्तियाँ चिपकाएँ।",
    "I could not find a gross salary column. Name it “gross salary” in the first row.": "कुल वेतन का कॉलम नहीं मिला। पहली पंक्ति में उसका नाम “gross salary” रखें।",
    "The first row should be the column names, such as name, gross salary, basic. Use “Download sample CSV” for the layout.":
        "पहली पंक्ति में कॉलम के नाम होने चाहिए, जैसे name, gross salary, basic। ढाँचे के लिए “नमूने की CSV डाउनलोड करें” इस्तेमाल करें।",
    "No rows found under the column names.": "कॉलम के नामों के नीचे कोई पंक्ति नहीं मिली।",
    "These rows are left out of the figures above. Fix them in your file and paste again.": "ये पंक्तियाँ ऊपर के आँकड़ों में शामिल नहीं हैं। अपनी फ़ाइल में ठीक करके फिर चिपकाएँ।",
    "Row in file": "फ़ाइल में पंक्ति", "Name": "नाम", "Problem": "दिक़्क़त",
    "No row could be calculated": "किसी पंक्ति का हिसाब नहीं लग सका",
    "Row": "पंक्ति", "Gross salary": "कुल वेतन", "New regime": "नई व्यवस्था", "Old regime": "पुरानी व्यवस्था", "Better": "बेहतर", "Saves": "बचत",
    "Monthly TDS": "महीने का TDS", "Notes": "टिप्पणियाँ",
    "Old": "पुरानी", "New": "नई", "Same": "बराबर",
    "Everyone in the new regime": "सब नई व्यवस्था में", "Everyone in the old regime": "सब पुरानी व्यवस्था में",
    "Each person picks the cheaper": "हर व्यक्ति सस्ती व्यवस्था चुने", "Per month": "हर महीने",
    "No rent given, so no HRA exemption": "किराया नहीं दिया, इसलिए HRA छूट नहीं",
    "No basic pay given, so no HRA exemption": "मूल वेतन नहीं दिया, इसलिए HRA छूट नहीं",
    "Metro not given: treated as no": "मेट्रो नहीं बताया: ‘नहीं’ माना गया",
    "Age not given: treated as under 60": "उम्र नहीं दी: 60 से कम मानी गई",
    "More columns than the header. Put numbers with commas, like “12,50,000”, in quotes": "हेडर से ज़्यादा कॉलम। कॉमा वाली संख्याएँ, जैसे “12,50,000”, कोटेशन में रखें",
    "Gross salary is missing": "कुल वेतन नहीं है", "Gross salary is zero": "कुल वेतन शून्य है",
    "Basic is more than gross salary": "मूल वेतन कुल वेतन से ज़्यादा है", "HRA is more than gross salary": "HRA कुल वेतन से ज़्यादा है",
    "Employer NPS is more than gross salary": "नियोक्ता का NPS कुल वेतन से ज़्यादा है",
    "Age should be between 18 and 100": "उम्र 18 और 100 के बीच होनी चाहिए",
    "A quote was opened and never closed, so the last row may be wrong": "एक कोटेशन खुला पर बंद नहीं हुआ, इसलिए आख़िरी पंक्ति ग़लत हो सकती है",
    "End of data": "डेटा का अंत",
    "Bulk tax calculator for HR teams and CAs: tax for a whole payroll in both regimes.": "HR टीमों और CA के लिए बल्क कर कैलकुलेटर: पूरे payroll का दोनों व्यवस्थाओं में कर।",
}
for _k, _v in _LBL.items():
    E[_k + " is negative"] = _v + " ऋणात्मक है"
    E[_k + " is larger than we can work with (more than 10,000 crore)"] = _v + " हमारी सीमा से बड़ा है (10,000 करोड़ से ज़्यादा)"

P = [
    (r"^Worked on tax year (\d{4}-\d{2})\. (https?://\S+)$", "कर वर्ष $1 के हिसाब से। $2"),
    # bulk-tax-calculator: what static/t/pt-bulk.js writes
    (r"^Tax year (\d{4}-\d{2}), every row$", "कर वर्ष $1, हर पंक्ति"),
    (r"^(" + _NOTE + r"[^;]*); (.+)$", "$1; $2"),
    (r"^Parents’ 80D capped at " + A + r"$", "माता-पिता का 80D $1 तक सीमित"),
    (r"^80C capped at " + A + r"$", "80C $1 तक सीमित"),
    (r"^80D capped at " + A + r"$", "80D $1 तक सीमित"),
    (r"^NPS over " + A + r": " + A + r" counted under 80CCD\(1\), within the 80C limit$", "$1 से ऊपर NPS: $2 80CCD(1) में, 80C सीमा के भीतर गिना गया"),
    (r"^NPS capped at " + A + r"$", "NPS $1 तक सीमित"),
    (r"^Employer NPS above " + RATE + r" of basic in the old regime and " + RATE + r" in the new$", "नियोक्ता का NPS पुरानी व्यवस्था में मूल वेतन के $1 और नई में $2 से ज़्यादा"),
    (r"^Employer NPS above " + RATE + r" of basic in the old regime$", "नियोक्ता का NPS पुरानी व्यवस्था में मूल वेतन के $1 से ज़्यादा"),
    (r"^Loan interest capped at " + A + r"$", "लोन ब्याज $1 तक सीमित"),
    (r"^(" + _PROB + r"[^.]*?)\. (.+)$", "$1। $2"),
    (r"^(" + "|".join(_LBL) + r") is not a number: “(.*)”$", "$1 संख्या नहीं है: “$2”"),
    (r"^Age is not a number: “(.*)”$", "उम्र संख्या नहीं है: “$1”"),
    (r"^Parent 60 or older should be yes or no, not “(.*)”$", "‘माता-पिता 60 या ज़्यादा’ में yes या no लिखें, “$1” नहीं"),
    (r"^Metro should be yes or no, not “(.*)”$", "मेट्रो में yes या no लिखें, “$1” नहीं"),
    (r"^That file is over 25 MB\. Split it into smaller files, or use the first few thousand rows \(this page reads 2,000 rows\)\.$",
     "यह फ़ाइल 25 MB से बड़ी है। इसे छोटी फ़ाइलों में बाँटें, या शुरू की कुछ हज़ार पंक्तियाँ लें (यह पन्ना 2,000 पंक्तियाँ पढ़ता है)।"),
    (r"^(\d+) rows? needs? fixing$", "$1 पंक्तियों को ठीक करना है"),
    (r"^<b>Only the first ([\d,]+) rows were calculated\.</b> ([\d,]+) more were left out\. Split the file to do the rest\.$",
     "<b>सिर्फ़ पहली $1 पंक्तियों का हिसाब लगा।</b> $2 और छोड़ दी गईं। बाक़ी के लिए फ़ाइल बाँटें।"),
    (r"^Only the first ([\d,]+) rows were calculated\.$", "सिर्फ़ पहली $1 पंक्तियों का हिसाब लगा।"),
    (r"^([\d,]+) more were left out\. Split the file to do the rest\.$", "$1 और छोड़ दी गईं। बाक़ी के लिए फ़ाइल बाँटें।"),
    (r"^Columns not used: (.+?) and (\d+) more\.$", "इस्तेमाल न हुए कॉलम: $1 और $2 और।"),
    (r"^Columns not used: (.+)\.$", "इस्तेमाल न हुए कॉलम: $1।"),
    (r"^(\d+) rows have a problem\. They are listed below\.$", "$1 पंक्तियों में दिक़्क़त है। वे नीचे दी गई हैं।"),
    (r"^Total, (\d+) employees?$", "कुल, $1 कर्मचारी"),
    (r"^(\d+) old, (\d+) new$", "$1 पुरानी, $2 नई"),
    (r"^(\d+) of (\d+) are better off in the old regime and (\d+) in the new, and (\d+) pay the same either way\. Choosing well saves " + A + r" compared with putting everyone in the new regime\.$",
     "$2 में से $1 पुरानी व्यवस्था में और $3 नई में फ़ायदे में हैं, और $4 का कर दोनों में बराबर है। सही चुनाव से, सबको नई व्यवस्था में रखने के मुक़ाबले $5 बचते हैं।"),
    (r"^(\d+) of (\d+) are better off in the old regime and (\d+) in the new\. Choosing well saves " + A + r" compared with putting everyone in the new regime\.$",
     "$2 में से $1 पुरानी व्यवस्था में और $3 नई में फ़ायदे में हैं। सही चुनाव से, सबको नई व्यवस्था में रखने के मुक़ाबले $4 बचते हैं।"),
    (r"^Tax of " + _EM + A + _EM2 + r" for (\d+) employees? \(first ([\d,]+) rows only; ([\d,]+) more left out\), with each in the cheaper regime$",
     "$4 कर्मचारियों पर $1$2$3 कर (सिर्फ़ पहली $5 पंक्तियाँ; $6 और छोड़ी गईं), हर एक सस्ती व्यवस्था में"),
    (r"^Tax of " + _EM + A + _EM2 + r" for (\d+) employees?, with each in the cheaper regime$", "$4 कर्मचारियों पर $1$2$3 कर, हर एक सस्ती व्यवस्था में"),
    (r"^Bulk tax, tax year (\d{4}-\d{2}): (\d+) employees, total tax " + A + r" in the cheaper regime for each; monthly TDS " + A + r"\.$",
     "बल्क कर, कर वर्ष $1: $2 कर्मचारी, हर एक की सस्ती व्यवस्था में कुल कर $3; महीने का TDS $4।"),
]
