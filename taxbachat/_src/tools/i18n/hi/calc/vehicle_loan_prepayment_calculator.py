"""Hindi page hi/vehicle-loan-prepayment-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator
writes. Sources of the English: tools/vehicle_moves.py (_prepay, the form), static/t/veh-m-prepay.js with t/veh-m-lib.js
and t/loan-lib.js. Spans ("1 year 6 months") and "Year 1" are in calc/vehicle_loan_emi_calculator.py."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import VEH_P, untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, LNK as _LNK, RATE as _R

_SP = r"(\d+ years?(?: \d+ months?)?|\d+ months?)"
_CHECK = "अपना लोन एग्रीमेंट देखें।"

PAGE = dict(
    name="वाहन लोन प्रीपेमेंट कैलकुलेटर",
    title="वाहन लोन प्रीपेमेंट और फ़ोरक्लोज़र कैलकुलेटर",
    desc="कार, दोपहिया या कमर्शियल गाड़ी का लोन पहले चुकाने या बंद करने से चार्ज के बाद कितना बचता है, नई EMI या अवधि, और क्या निवेश करना बेहतर है।",
    blurb="वाहन लोन का कुछ हिस्सा पहले चुकाने या उसे बंद करने से चार्ज के बाद कितनी बचत, नई EMI या अवधि, और प्रीपेमेंट बनाम निवेश।",
    h1="वाहन लोन प्रीपेमेंट कैलकुलेटर",
    lede="बकाया लोन और कुछ हिस्सा पहले चुकाने (part-payment) की रकम डालें, या वह महीना जब आप लोन बंद करेंगे। देखें बचा ब्याज, चार्ज और उन पर GST, "
         "आपकी नई EMI या अवधि, किस महीने ख़र्च वसूल होता है (break-even), और दोनों हिसाब साथ-साथ।",
    small="दर तय (fixed) मानी गई है, चार्ज पहले चुकाई गई हर रकम का प्रतिशत माना गया है, और महीने आज से गिने गए हैं। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "आप पर कितना बकाया है: मूल लोन दिया हो तो चुकाई गई EMI के बाद घटते बकाये पर बचा हिस्सा निकाला जाता है; बकाया दिया हो तो वही लिया जाता है।",
        "पहले जैसी EMI: बचे लोन, दर और बचे महीनों पर सामान्य EMI सूत्र, हर महीने बचे बकाये पर ब्याज।",
        "प्रीपेमेंट के साथ: हर रकम लॉक-इन के बाद सीधे बकाये से घटती है। EMI वही रखें तो लोन जल्दी ख़त्म होता है; आख़िरी तारीख़ वही रखें तो EMI घटती है। "
        "फ़ोरक्लोज़र में उस महीने बचा पूरा लोन चुकाया जाता है।",
        "चार्ज और break-even: चार्ज और उस पर GST पहले चुकाई गई हर रकम पर लगता है। Break-even वह पहला महीना है जब तक बचा ब्याज अब तक के चार्ज के बराबर हो जाता है।",
        "प्रीपेमेंट या निवेश: वही पैसा दोनों रास्तों पर लोन के मूल अंत तक चलाया जाता है: प्रीपेमेंट करें और जो EMI अब नहीं देनी उसे निवेश करें, या लोन रखें और "
        "प्रीपेमेंट की रकम आपके डाले रिटर्न पर निवेश करें।"]),
          ("जानने लायक बातें", [
        "चार्ज बैंक तय करता है। प्रीपेमेंट या फ़ोरक्लोज़र चार्ज, उस पर GST और कोई लॉक-इन आपके लोन एग्रीमेंट में हैं। " + _CHECK
        + " यहाँ के आँकड़े बदले जा सकने वाले उदाहरण हैं, हमें पता दरें नहीं।",
        "फ़्लोटिंग या फ़िक्स्ड: रिज़र्व बैंक के निर्देशों के तहत व्यक्ति को गैर-कारोबारी इस्तेमाल के लिए दिए गए फ़्लोटिंग दर वाले लोन पर प्रीपेमेंट चार्ज नहीं लगता। "
        "कई वाहन लोन फ़िक्स्ड दर के होते हैं, जिन पर चार्ज लग सकता है: देखें आपका कौन सा है।",
        "चार्ज बचत खा सकता है: लोन के आख़िर में छोटे प्रीपेमेंट पर 4% चार्ज और GST, बचे ब्याज से ज़्यादा पड़ सकता है। Break-even यह दिखाता है।",
        "Part-payment या फ़ोरक्लोज़र: part-payment से EMI या अवधि घटती है; फ़ोरक्लोज़र लोन बंद करता है। बैंक से लिखकर बताएँ कि आप क्या चाहते हैं, और आख़िरी "
        "भुगतान के बाद नो-ड्यूज़ पत्र (no-dues letter) और रजिस्ट्रेशन से हाइपोथिकेशन हटवाना माँगें।",
        "गाड़ी कमाई में इस्तेमाल होती है? तो ब्याज कारोबारी ख़र्च हो सकता है: कार लोन टैक्स कैलकुलेटर (car loan tax calculator) देखें।"]),
          ("सवाल", [
        "अवधि घटाऊँ या EMI? अवधि घटाने से ज़्यादा ब्याज बचता है क्योंकि लोन जल्दी ख़त्म होता है। महीने का बोझ कम चाहिए तो EMI घटाएँ।",
        "क्या जल्दी प्रीपेमेंट बेहतर है? हाँ। शुरू में हर EMI का बड़ा हिस्सा ब्याज होता है, इसलिए तब पहले चुकाया एक रुपया ज़्यादा समय तक ब्याज रोकता है। लॉक-इन इसे टालता है।",
        "निवेश की तुलना कैसे होती है? जो EMI अब नहीं देनी, या लोन रखें तो प्रीपेमेंट की रकम, आपके डाले टैक्स-बाद रिटर्न पर निवेश की जाती है। रिटर्न अनुमान है, भविष्यवाणी नहीं।",
        "क्या निवेश के रिटर्न पर टैक्स लगता है? यह इस पर निर्भर है कि आप कहाँ निवेश करते हैं। जमा के ब्याज और ज़्यादातर डेट फ़ंड के लाभ पर आपकी स्लैब दर से टैक्स लगता है; "
        "इक्विटी फ़ंड पर अलग नियम हैं। नियम और दरें बदलती हैं: टैक्स के बाद का रिटर्न डालें और मौजूदा नियम जाँचें।"])])

W = {}

E = {
    # the form (tools/vehicle_moves.py)
    "Your loan": "आपका लोन", "Vehicle": "गाड़ी", "Only changes the notes, not the sums": "सिर्फ़ नोट बदलते हैं, हिसाब नहीं",
    "Commercial vehicle": "कमर्शियल गाड़ी", "Used vehicle": "पुरानी गाड़ी",
    "You know": "आपको पता है", "What you still owe": "आप पर अभी कितना बकाया है", "The original loan": "मूल लोन",
    "The outstanding principal on your latest statement": "आपके ताज़ा स्टेटमेंट में बकाया मूलधन",
    "Months left": "बचे महीने", "EMIs still to pay": "अभी चुकानी बाक़ी EMI",
    "Loan you took": "आपने कितना लोन लिया", "The amount borrowed": "उधार ली गई रकम",
    "Tenure, months": "अवधि, महीने", "As in your loan agreement": "जैसा आपके लोन एग्रीमेंट में है",
    "EMIs paid so far": "अब तक चुकाई गई EMI", "We work out what you owe from this": "इससे हम आपका बकाया निकालते हैं",
    "A reducing-balance rate; a flat rate is not the same, see the offer comparison": "घटते बकाये (reducing balance) वाली दर; फ़्लैट दर इससे अलग है, ऑफ़र की तुलना देखें",
    "Your prepayment": "आपका प्रीपेमेंट", "One-time prepayment": "एक बार का प्रीपेमेंट", "Paid after the EMI number below": "नीचे लिखी EMI संख्या के बाद दिया गया",
    "Paid after EMI number": "किस EMI संख्या के बाद दिया", "0 means now, before your next EMI": "0 का मतलब अभी, अगली EMI से पहले",
    "Extra every month": "हर महीने अतिरिक्त", "Added to each EMI": "हर EMI में जोड़ा गया",
    "Extra every year": "हर साल अतिरिक्त", "Paid after every 12th EMI from now": "अब से हर 12वीं EMI के बाद दिया गया",
    "Or close the loan after EMI number": "या इस EMI संख्या के बाद लोन बंद करें",
    "Pays everything left in that month; blank means no foreclosure": "उस महीने बचा सब चुका देता है; खाली छोड़ें तो फ़ोरक्लोज़र नहीं",
    "Use part-payments to": "Part-payment से क्या घटाएँ", "Lenders usually cut the tenure unless you ask": "आप न कहें तो बैंक आम तौर पर अवधि घटाते हैं",
    "Cut the tenure": "अवधि घटाएँ", "Cut the EMI": "EMI घटाएँ",
    "Charges": "चार्ज", "Prepayment or foreclosure charge, %": "प्रीपेमेंट या फ़ोरक्लोज़र चार्ज, %",
    "Of each amount prepaid. Check your loan agreement.": "पहले चुकाई गई हर रकम का। " + _CHECK,
    "GST on the charge, %": "चार्ज पर GST, %",
    "Usually charged on such fees: 18 here, but edit it to match your statement": "ऐसी फ़ीस पर आम तौर पर लगता है: यहाँ 18, पर अपने स्टेटमेंट के हिसाब से बदलें",
    "Lock-in left, months": "बचा लॉक-इन, महीने",
    "No prepayment before this many months from now. Check your loan agreement.": "अब से इतने महीने तक प्रीपेमेंट नहीं। " + _CHECK,
    "Compare with investing": "निवेश से तुलना करें", "What investing would earn, % a year after tax": "निवेश से कमाई, टैक्स के बाद % सालाना",
    "An assumption, not a forecast; blank means 7": "अनुमान है, भविष्यवाणी नहीं; खाली छोड़ें तो 7",
    # what static/t/veh-m-prepay.js writes
    "Enter the loan’s interest rate, such as 10 (0 for an interest-free loan).": "लोन की ब्याज दर डालें, जैसे 10 (बिना ब्याज के लोन के लिए 0)।",
    "That rate looks too high: enter the yearly rate in per cent, such as 10.": "यह दर बहुत ज़्यादा लगती है: सालाना दर प्रतिशत में डालें, जैसे 10।",
    "Enter the loan you took, its tenure in months and how many EMIs you have paid.": "आपने जो लोन लिया, उसकी अवधि महीनों में और कितनी EMI चुका दी हैं, डालें।",
    "Enter the loan’s tenure in months, between 2 and 240.": "लोन की अवधि महीनों में डालें, 2 से 240 के बीच।",
    "EMIs paid must be fewer than the tenure, or there is nothing left to prepay.": "चुकाई गई EMI अवधि से कम होनी चाहिए, वरना पहले चुकाने को कुछ नहीं बचता।",
    "Enter what you still owe, the months left and the rate, then a prepayment.": "आप पर अभी कितना बकाया है, बचे महीने और दर डालें, फिर प्रीपेमेंट।",
    "Enter the months left on the loan, between 1 and 240.": "लोन के बचे महीने डालें, 1 से 240 के बीच।",
    "What you still owe is under ₹1,000: there is little left to prepay.": "आपका बकाया ₹1,000 से कम है: पहले चुकाने को बहुत कम बचा है।",
    "Enter a prepayment: a one-time amount, an extra amount each month or year, or the month you will close the loan.":
        "प्रीपेमेंट डालें: एक बार की रकम, हर महीने या साल की अतिरिक्त रकम, या वह महीना जब आप लोन बंद करेंगे।",
    "Enter the prepayment charge as a percentage, such as 3.": "प्रीपेमेंट चार्ज प्रतिशत में डालें, जैसे 3।",
    "Nothing is prepaid: the lock-in or the timing falls after the loan would end.": "कुछ भी पहले नहीं चुकाया जाता: लॉक-इन या समय लोन ख़त्म होने के बाद पड़ता है।",
    "Your loan ends on time.": "आपका लोन समय पर ही ख़त्म होता है।",
    "Interest as planned": "पहले जैसा ब्याज", "Interest after prepaying": "प्रीपेमेंट के बाद ब्याज", "EMIs left": "बची EMI",
    "Interest saved": "बचा ब्याज", "Charges and GST on them": "चार्ज और उन पर GST", "Net saving": "शुद्ध बचत", "Break-even": "ख़र्च वसूल (break-even)",
    "Investing beats prepaying above": "इससे ऊपर निवेश प्रीपेमेंट से बेहतर", "Less than ₹1": "₹1 से कम", "None": "कोई नहीं",
    "Never: charges are more than the interest saved": "कभी नहीं: चार्ज बचे ब्याज से ज़्यादा हैं", "At once": "तुरंत", "No charge to recoup": "वसूलने को कोई चार्ज नहीं",
    "Month": "महीना", "EMI as planned": "पहले जैसी EMI", "Loan left as planned": "पहले जैसा बचा लोन", "EMI after": "बाद की EMI", "Prepaid": "पहले चुकाया",
    "Interest after": "बाद का ब्याज", "Loan left after": "बाद में बचा लोन",
    "Your EMI now": "अभी आपकी EMI", "Interest if you don’t prepay": "प्रीपेमेंट न करें तो ब्याज", "One-time prepayment": "एक बार का प्रीपेमेंट",
    "Extra each month": "हर महीने अतिरिक्त", "Extra each year": "हर साल अतिरिक्त", "After every 12th EMI": "हर 12वीं EMI के बाद",
    "Close the loan": "लोन बंद करें", "Total prepaid": "कुल पहले चुकाया", "All the extra payments added up": "सारे अतिरिक्त भुगतान जोड़कर",
    "Lower EMI, same end date": "कम EMI, वही आख़िरी तारीख़",
    "Prepay, then invest what it frees": "प्रीपेमेंट करें, फिर बचा पैसा निवेश करें", "Invest instead": "इसके बजाय निवेश करें",
    "Prepayment charges, lock-in periods and whether you can reduce the EMI or the tenure are set by your lender: check your loan agreement. The charge and the GST on it are your inputs here, not a rate we know.":
        "प्रीपेमेंट चार्ज, लॉक-इन की अवधि और आप EMI घटा सकते हैं या अवधि, ये बैंक तय करता है: अपना लोन एग्रीमेंट देखें। चार्ज और उस पर GST यहाँ आपके डाले आँकड़े हैं, हमें पता दर नहीं।",
    "We treat the charge as a percentage of each amount prepaid and the loan’s rate as fixed. Many vehicle loans are fixed-rate; a floating-rate loan to an individual for non-business use carries no prepayment charge under the Reserve Bank’s directions, so check which yours is.":
        "चार्ज को पहले चुकाई गई हर रकम का प्रतिशत और लोन की दर को तय माना गया है। कई वाहन लोन फ़िक्स्ड दर के होते हैं; रिज़र्व बैंक के निर्देशों के तहत व्यक्ति को "
        "गैर-कारोबारी इस्तेमाल के लिए दिए गए फ़्लोटिंग दर वाले लोन पर प्रीपेमेंट चार्ज नहीं लगता, इसलिए देखें आपका कौन सा है।",
    "How the return is taxed depends on what you invest in: deposit interest and most debt-fund gains are taxed at your slab rate, equity funds on a different footing. Rules and rates change; enter the return after tax and check the current rules.":
        "रिटर्न पर टैक्स इस पर निर्भर है कि आप कहाँ निवेश करते हैं: जमा के ब्याज और ज़्यादातर डेट फ़ंड के लाभ पर आपकी स्लैब दर से टैक्स लगता है, इक्विटी फ़ंड पर अलग नियम हैं। "
        "नियम और दरें बदलती हैं; टैक्स के बाद का रिटर्न डालें और मौजूदा नियम जाँचें।",
}

_RACE = " पहले चुकाना लोन की दर जितना पक्का रिटर्न है; निवेश का रिटर्न सिर्फ़ अनुमान है।"

P = [
    (r"^Closing the loan early saves <em>" + A + r"</em> after charges$", "लोन जल्दी बंद करने से चार्ज के बाद <em>$1</em> बचते हैं"),
    (r"^Prepaying saves <em>" + A + r"</em> after charges$", "प्रीपेमेंट से चार्ज के बाद <em>$1</em> बचते हैं"),
    (r"^Prepaying costs <em>" + A + r"</em> more in charges than it saves$", "प्रीपेमेंट में चार्ज, बचत से <em>$1</em> ज़्यादा पड़ते हैं"),
    (r"^Interest saved " + A + r", less " + A + r" of charges\.( Nothing is prepaid before month (\d+), your lock-in\.)?$", "बचा ब्याज $1, घटा $2 चार्ज।$3"),
    (r"^Your loan ends " + _SP + r" sooner: (\d+) more EMIs instead of (\d+)\.$", "आपका लोन $1 पहले ख़त्म होता है: $3 के बजाय $2 और EMI।"),
    (r"^Your loan ends " + _SP + r" sooner: (\d+) more EMIs instead of (\d+)\. Nothing is prepaid before month (\d+), your lock-in\.$",
     "आपका लोन $1 पहले ख़त्म होता है: $3 के बजाय $2 और EMI। आपके लॉक-इन की वजह से महीना $4 से पहले कुछ नहीं चुकाया जाता।"),
    (r"^Your loan ends on time\. Nothing is prepaid before month (\d+), your lock-in\.$", "आपका लोन समय पर ही ख़त्म होता है। आपके लॉक-इन की वजह से महीना $1 से पहले कुछ नहीं चुकाया जाता।"),
    (r"^Your EMI falls from " + A + r" to " + A + r"(, and keeps falling with each extra payment)?\.( Nothing is prepaid before month (\d+), your lock-in\.)?$",
     "आपकी EMI $1 से घटकर $2 हो जाती है$3।$4"),
    (r"^, and keeps falling with each extra payment$", ", और हर अतिरिक्त भुगतान के साथ घटती रहती है"),
    (r"^ ?Nothing is prepaid before month (\d+), your lock-in\.$", " आपके लॉक-इन की वजह से महीना $1 से पहले कुछ नहीं चुकाया जाता।"),
    (r"^Month (\d+)$", "महीना $1"),
    (r"^" + _R + r" a year after tax$", "$1 सालाना, टैक्स के बाद"),
    (r"^<b>Prepay or invest\?</b> At " + _R + r" a year after tax, prepaying leaves you " + A + r" better off by the time the loan would have ended, " + _SP
     + r" from now\. ((?:[^<]|</?b>)+?) Prepaying is a sure return equal to the loan’s rate; an investment return is an assumption\.$",
     "<b>प्रीपेमेंट या निवेश?</b> टैक्स के बाद $1 सालाना पर, लोन के मूल अंत तक (अब से $3) प्रीपेमेंट से आप $2 बेहतर रहते हैं। $4" + _RACE),
    (r"^<b>Prepay or invest\?</b> At " + _R + r" a year after tax, investing the money leaves you " + A + r" better off by the time the loan would have ended, " + _SP
     + r" from now\. ((?:[^<]|</?b>)+?) Prepaying is a sure return equal to the loan’s rate; an investment return is an assumption\.$",
     "<b>प्रीपेमेंट या निवेश?</b> टैक्स के बाद $1 सालाना पर, लोन के मूल अंत तक (अब से $3) पैसा निवेश करने से आप $2 बेहतर रहते हैं। $4" + _RACE),
    (r"^Investing wins at any return above 0%\.$", "0% से ऊपर किसी भी रिटर्न पर निवेश जीतता है।"),
    (r"^Prepaying wins unless your investments earn over 50% a year after tax\.$", "जब तक निवेश टैक्स के बाद 50% सालाना से ज़्यादा न कमाए, प्रीपेमेंट जीतता है।"),
    (r"^Investing wins only if it earns more than <b>" + _R + r" a year after tax</b>\.$", "निवेश तभी जीतता है जब वह <b>टैक्स के बाद $1 सालाना</b> से ज़्यादा कमाए।"),
    # the working
    (r"^Your " + A + r" loan after (\d+) of (\d+) EMIs, on the reducing balance at " + _R + r"$", "आपका $1 का लोन, $3 में से $2 EMI के बाद, $4 पर घटते बकाये से"),
    (r"^" + A + r" over (\d+) months at " + _R + r": the standard EMI formula$", "$1, $2 महीनों के लिए $3 पर: सामान्य EMI सूत्र"),
    (r"^(\d+) EMIs, interest each month on what is left$", "$1 EMI, हर महीने बचे बकाये पर ब्याज"),
    (r"^After EMI (\d+) \(now\), capped at what you owe$", "EMI $1 के बाद (अभी), बकाये तक सीमित"),
    (r"^After EMI (\d+) \(now\)$", "EMI $1 के बाद (अभी)"),
    (r"^After EMI (\d+), capped at what you owe$", "EMI $1 के बाद, बकाये तक सीमित"),
    (r"^After EMI (\d+)$", "EMI $1 के बाद"),
    (r"^From EMI (\d+) until the loan ends$", "EMI $1 से लोन ख़त्म होने तक"),
    (r"^Pay what is left after EMI (\d+)$", "EMI $1 के बाद बचा सब चुकाएँ"),
    (r"^Same EMI, (\d+) EMIs$", "वही EMI, $1 EMI"),
    (r"^" + _R + r" of each amount prepaid, plus GST at " + _R + r" on the charge$", "पहले चुकाई गई हर रकम का $1, साथ में चार्ज पर $2 GST"),
    (r"^EMIs you no longer pay, invested at " + _R + r" a year after tax until the original end$", "जो EMI अब नहीं देनी, वह टैक्स के बाद $1 सालाना पर मूल अंत तक निवेश"),
    (r"^The prepayments invested at " + _R + r" a year after tax for the same time$", "प्रीपेमेंट की रकम उतने ही समय टैक्स के बाद $1 सालाना पर निवेश"),
    (r"^If the vehicle earns you income, the loan’s interest may be a business expense: see the " + _LNK + r"car loan tax calculator(</a>)\. Related: the "
     + _LNK + r"balance transfer calculator(</a>)\.$",
     "गाड़ी से आपकी कमाई होती है तो लोन का ब्याज कारोबारी ख़र्च हो सकता है: $1कार लोन टैक्स कैलकुलेटर$2 देखें। इससे जुड़ा: $3बैलेंस ट्रांसफ़र कैलकुलेटर$4।"),
    (r"^The loan ends after (\d+) more EMIs: pick a closing month before that\.$", "लोन $1 और EMI के बाद ख़त्म होता है: उससे पहले का महीना चुनें।"),
    (r"^Prepaying my vehicle loan saves " + A + r" after charges and " + _SP + r" of EMIs\.$", "वाहन लोन का प्रीपेमेंट चार्ज के बाद मेरे $1 और $2 की EMI बचाता है।"),
    (r"^Prepaying my vehicle loan saves " + A + r" after charges\.$", "वाहन लोन का प्रीपेमेंट चार्ज के बाद मेरे $1 बचाता है।"),
    # "Copy result" lines "label: value"
    (r"^(Break-even|Investing beats prepaying above|Charges and GST on them): ([^<]+)$", "$1: $2"),
]
P = untag(P) + VEH_P
