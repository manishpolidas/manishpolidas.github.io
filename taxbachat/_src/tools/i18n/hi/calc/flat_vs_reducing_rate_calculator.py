"""Hindi page hi/flat-vs-reducing-rate-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/vehicle_basic.py (_flat, the form), static/t/veh-b-flat.js with t/veh-b-lib.js and
t/loan-lib.js. Shared vehicle-loan words and spans are in calc/vehicle_loan_emi_calculator.py."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import VEH_P, untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, RATE as _R

_LK = r"(₹[\d,.]+(?: lakh| crore)?)"
_SP = r"(\d+ years?(?: \d+ months?)?|\d+ months?)"

PAGE = dict(
    name="फ़्लैट बनाम रिड्यूसिंग दर कैलकुलेटर",
    title="फ़्लैट बनाम रिड्यूसिंग ब्याज दर कैलकुलेटर | TaxBachat",
    desc="डीलर की बताई फ़्लैट दर को उसकी असली रिड्यूसिंग दर में बदलें, या उल्टा। साथ में EMI, कुल ब्याज और फ़ीस गिनकर सालाना असली दर (APR) देखें।",
    blurb="डीलर की फ़्लैट दर असल में कितनी रिड्यूसिंग दर है, या उल्टा, साथ में EMI और फ़ीस के बाद की असली दर।",
    h1="फ़्लैट बनाम रिड्यूसिंग दर कैलकुलेटर",
    lede="फ़्लैट दर कम दिखती है, पर पूरी अवधि में पूरे लोन पर ब्याज लेती है। आपको जो दर बताई गई वह डालें और देखें कि घटते बकाये (reducing balance) पर वह "
         "कितनी बनती है, दोनों तरह EMI और ब्याज, और प्रोसेसिंग फ़ीस व बाक़ी चार्ज गिनकर सालाना असली दर।",
    small="रिड्यूसिंग लोन पर ब्याज हर महीने बचे बकाये पर लगाया गया है; आपके बैंक की राउंडिंग से कुछ रुपये का फ़र्क़ हो सकता है। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "फ़्लैट दर से EMI: ब्याज = लोन × फ़्लैट दर × साल। EMI = (लोन + यह ब्याज) ÷ महीने। चुकाते जाने पर भी ब्याज कभी नहीं घटता।",
        "फ़्लैट से रिड्यूसिंग दर: वह सालाना दर r जिस पर वही EMI घटते बकाये पर लोन चुका दे। इसका कोई सीधा सूत्र नहीं, इसलिए इसे आज़माकर (bisection) "
        "दर को तब तक छोटा-बड़ा करके ढूँढा जाता है जब तक EMI मेल न खा जाए।",
        "रिड्यूसिंग से फ़्लैट: सामान्य EMI और कुल ब्याज निकालें, फिर उसे लोन × साल से भाग दें।",
        "फ़ीस के साथ: प्रोसेसिंग फ़ीस और शुरुआती चार्ज से आपके हाथ में आने वाली रकम घटती है। सालाना दर (APR) वह दर है जिस पर असल में मिली रकम उन्हीं EMI से चुकती है। "
        "फ़ीस बैंक की शर्त है: अपना लोन एग्रीमेंट देखें।"]),
          ("एक उदाहरण", [
        "₹8 लाख, 7% फ़्लैट दर पर 5 साल: ब्याज ₹8,00,000 × 7% × 5 = ₹2,80,000।",
        "EMI = (₹8,00,000 + ₹2,80,000) ÷ 60 = ₹18,000।",
        "60 EMI में ₹18,000 से ₹8,00,000 चुकाने वाली रिड्यूसिंग दर 12.50% है। यानी “7%” फ़्लैट, घटते बकाये पर लगभग 12½% है। ये गढ़े गए गोल आँकड़े हैं।"]),
          ("सवाल", [
        "क्या फ़्लैट दर रिड्यूसिंग दर से सस्ती है? तभी जब अंक बहुत कम हों। 2 से 7 साल के लोन पर फ़्लैट दर उसी अंक की रिड्यूसिंग दर से लगभग 1.7 से 1.9 गुना "
        "भारी पड़ती है, इसलिए बदलकर तुलना करें।",
        "किसकी तुलना करें? एक ही अवधि पर फ़ीस समेत सालाना दर (APR) की। इससे हर ऑफ़र एक पैमाने पर आ जाता है।",
        "APR रिड्यूसिंग दर से अलग क्यों है? क्योंकि फ़ीस आपके हाथ आने वाली रकम घटाती है, जबकि EMI वही रहती है।"])])

W = {}

E = {
    # the form (tools/vehicle_basic.py)
    "What you were quoted": "आपको क्या बताया गया", "The rate you have is": "आपकी दर है",
    "Dealers often quote flat; banks quote reducing": "डीलर अक्सर फ़्लैट दर बताते हैं; बैंक रिड्यूसिंग दर",
    "A flat rate": "फ़्लैट दर", "A reducing rate": "रिड्यूसिंग दर",
    "Loan amount": "लोन की रकम", "What you borrow": "जितना आप उधार लेते हैं",
    "Rate, % a year": "दर, % सालाना", "The one number you were quoted": "आपको बताया गया एक अंक",
    "How long you have to repay": "लोन कितने समय में चुकाना है",
    "Fees and upfront charges": "फ़ीस और शुरुआती चार्ज",
    "Other upfront charges": "बाक़ी शुरुआती चार्ज", "Documentation, stamp duty, anything taken at the start": "दस्तावेज़, स्टांप ड्यूटी, शुरू में लिया गया कुछ भी",
    # what static/t/veh-b-flat.js writes
    "Enter the loan amount.": "लोन की रकम डालें।",
    "Enter the rate: the flat rate your dealer quoted, or the reducing rate your lender quoted.": "दर डालें: डीलर की बताई फ़्लैट दर, या बैंक की बताई रिड्यूसिंग दर।",
    "Enter the tenure: how many years (or months) you have to repay.": "अवधि डालें: कितने साल (या महीने) में लोन चुकाना है।",
    "That tenure is under a month: enter at least 1 month.": "यह अवधि एक महीने से कम है: कम से कम 1 महीना डालें।",
    "That rate looks too high: enter the yearly rate in per cent, such as 7.": "यह दर बहुत ज़्यादा लगती है: सालाना दर प्रतिशत में डालें, जैसे 7।",
    "The fees and charges are as large as the loan. Check the amounts.": "फ़ीस और चार्ज लोन जितने बड़े हैं। रकमें जाँचें।",
    "Total paid": "कुल चुकाया", "Total paid in EMIs": "EMI में कुल चुकाया", "Flat rate": "फ़्लैट दर", "Reducing rate": "रिड्यूसिंग दर",
    "Effective yearly rate": "प्रभावी सालाना दर", "Fee and upfront charges": "फ़ीस और शुरुआती चार्ज",
    "Yearly rate including them (APR)": "इन्हें मिलाकर सालाना दर (APR)",
    "Interest at a flat rate": "फ़्लैट दर पर ब्याज", "Equivalent reducing rate": "बराबर की रिड्यूसिंग दर", "Equivalent flat rate": "बराबर की फ़्लैट दर",
    "Standard formula, on the reducing balance": "सामान्य सूत्र, घटते बकाये पर", "Checked": "जाँच",
    "Cash you actually receive": "आपके हाथ में असल में आने वाली रकम", "Yearly rate with fees (APR)": "फ़ीस समेत सालाना दर (APR)",
    "(1 + monthly rate)<sup>12</sup> − 1, with interest compounding monthly": "(1 + महीने की दर)<sup>12</sup> − 1, ब्याज पर हर महीने ब्याज जुड़ते हुए",
    "Dealers often quote a flat rate, where interest is worked on the full loan for the whole tenure. You repay a little each month, so the balance falls and the true yearly cost is much higher than the flat number: often close to double for a multi-year loan.":
        "डीलर अक्सर फ़्लैट दर बताते हैं, जिसमें पूरी अवधि के लिए पूरे लोन पर ब्याज लगता है। आप हर महीने थोड़ा चुकाते हैं, इसलिए बकाया घटता है और असली सालाना लागत "
        "फ़्लैट अंक से बहुत ज़्यादा होती है: कई साल के लोन पर अक्सर लगभग दोगुनी।",
    "The year-by-year table is the reducing-balance view of this loan: how much of each EMI is principal and how much interest. The fee, upfront charges and tenure are your lender’s terms: check your loan agreement.":
        "साल-दर-साल की तालिका इस लोन को घटते बकाये के हिसाब से दिखाती है: हर EMI में कितना मूलधन है और कितना ब्याज। फ़ीस, शुरुआती चार्ज और अवधि आपके बैंक की "
        "शर्तें हैं: अपना लोन एग्रीमेंट देखें।",
}

P = [
    (r"^That is a reducing rate of <em>" + _R + r"</em>$", "यह <em>$1</em> की रिड्यूसिंग दर है"),
    (r"^That is a flat rate of <em>" + _R + r"</em>$", "यह <em>$1</em> की फ़्लैट दर है"),
    (r"^A flat rate of " + _R + r" on " + _LK + r" for " + _SP + r" costs " + _LK + r" of interest\. On a reducing balance that is " + _R
     + r" a year\. With the fee and charges the yearly rate is " + _R + r"\.$",
     "$2 पर $3 के लिए $1 की फ़्लैट दर से $4 ब्याज लगता है। घटते बकाये पर यह $5 सालाना है। फ़ीस और चार्ज मिलाकर सालाना दर $6 है।"),
    (r"^A flat rate of " + _R + r" on " + _LK + r" for " + _SP + r" costs " + _LK + r" of interest\. On a reducing balance that is " + _R + r" a year\.$",
     "$2 पर $3 के लिए $1 की फ़्लैट दर से $4 ब्याज लगता है। घटते बकाये पर यह $5 सालाना है।"),
    (r"^A reducing rate of " + _R + r" on " + _LK + r" for " + _SP + r" costs " + _LK + r" of interest, the same as a flat rate of " + _R
     + r"\. With the fee and charges the yearly rate is " + _R + r"\.$",
     "$2 पर $3 के लिए $1 की रिड्यूसिंग दर से $4 ब्याज लगता है, उतना ही जितना $5 की फ़्लैट दर से। फ़ीस और चार्ज मिलाकर सालाना दर $6 है।"),
    (r"^A reducing rate of " + _R + r" on " + _LK + r" for " + _SP + r" costs " + _LK + r" of interest, the same as a flat rate of " + _R + r"\.$",
     "$2 पर $3 के लिए $1 की रिड्यूसिंग दर से $4 ब्याज लगता है, उतना ही जितना $5 की फ़्लैट दर से।"),
    (r"^As quoted: flat " + _R + r"$", "जैसा बताया: फ़्लैट $1"),
    (r"^If " + _R + r" were a reducing rate$", "अगर $1 रिड्यूसिंग दर होती"),
    (r"^Reducing rate " + _R + r"$", "रिड्यूसिंग दर $1"),
    (r"^Same interest as flat " + _R + r"$", "फ़्लैट $1 जितना ब्याज"),
    (r"^" + A + r" × " + _R + r" × ([\d.]+) years?$", "$1 × $2 × $3 साल"),
    (r"^\(loan \+ interest\) ÷ (\d+) months$", "(लोन + ब्याज) ÷ $1 महीने"),
    (r"^The yearly rate at which (\d+) EMIs of " + A + r" repay " + A + r", found by trial \(bisection\)$",
     "वह सालाना दर जिस पर $2 की $1 EMI से $3 चुकते हैं, आज़माकर (bisection) निकाली गई"),
    (r"^A reducing loan at " + _R + r" has this same EMI: " + A + r"$", "$1 के रिड्यूसिंग लोन की EMI भी यही है: $2"),
    (r"^" + A + r" − fee " + A + r" − other charges " + A + r"$", "$1 − फ़ीस $2 − बाक़ी चार्ज $3"),
    (r"^The rate at which " + A + r" is repaid by the same (\d+) EMIs$", "वह दर जिस पर $1 उन्हीं $2 EMI से चुकते हैं"),
    (r"^" + _R + r" ÷ 12$", "$1 ÷ 12"),
    (r"^" + A + r" × (\d+) − " + A + r"$", "$1 × $2 − $3"),
    (r"^Interest ÷ \(loan × years\): " + A + r" ÷ \(" + A + r" × ([\d.]+)\)$", "ब्याज ÷ (लोन × साल): $1 ÷ ($2 × $3)"),
    (r"^A " + _R + r" reducing rate is a " + _R + r" flat rate on a " + _LK + r" vehicle loan\.$", "$3 के वाहन लोन पर $1 की रिड्यूसिंग दर, $2 की फ़्लैट दर है।"),
    (r"^A " + _R + r" flat rate is a " + _R + r" reducing rate on a " + _LK + r" vehicle loan\.$", "$3 के वाहन लोन पर $1 की फ़्लैट दर, $2 की रिड्यूसिंग दर है।"),
]
P = untag(P) + VEH_P
