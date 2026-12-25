"""Hindi page hi/vehicle-loan-balance-transfer-calculator/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/vehicle_moves.py (_bt, the form), static/t/veh-m-bt.js with
t/veh-m-lib.js and t/loan-lib.js. Spans and "Year 1" are in calc/vehicle_loan_emi_calculator.py; "Month 3" and the
form words shared with the prepayment page are in calc/vehicle_loan_prepayment_calculator.py."""
from tools.i18n.hi.calc.vehicle_loan_emi_calculator import VEH_P, untag
from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, LNK as _LNK, RATE as _R

_SP = r"(\d+ years?(?: \d+ months?)?|\d+ months?)"
_CHECK = "अपना लोन एग्रीमेंट देखें।"
_GAP = r" With these costs and this tenure, the new rate must be about <b>" + _R + r" lower</b> than your " + _R + r" for the move to save anything\."

PAGE = dict(
    name="वाहन लोन बैलेंस ट्रांसफ़र कैलकुलेटर",
    title="वाहन लोन बैलेंस ट्रांसफ़र कैलकुलेटर",
    desc="देखें कि कार, दोपहिया या कमर्शियल गाड़ी का लोन कम दर पर दूसरे बैंक में ले जाना फ़ीस और चार्ज के बाद फ़ायदेमंद है या नहीं: महीने की बचत और break-even।",
    blurb="वाहन लोन दूसरे बैंक में ले जाना फ़ीस और चार्ज के बाद फ़ायदेमंद है या नहीं: महीने और कुल बचत, break-even और ज़रूरी दर का अंतर।",
    h1="वाहन लोन बैलेंस ट्रांसफ़र कैलकुलेटर",
    lede="अपना बकाया और नया ऑफ़र डालें। फ़ोरक्लोज़र चार्ज, फ़ीस और GST के बाद महीने और कुल बचत देखें, किस महीने बचत ख़र्च वसूल कर लेती है, "
         "और फ़ायदे के लिए नई दर कितनी कम होनी चाहिए।",
    small="दोनों दरें तय मानी गई हैं, नया लोन तुरंत शुरू होता है, और पैसे की समय के साथ बदलती क़ीमत नहीं गिनी गई। " + SHORT,
    secs=[("यह कैसे निकाला जाता है", [
        "वहीं रहें: आपके बकाये, दर और बचे महीनों पर सामान्य सूत्र से EMI, गुणा बचे महीने: जो आपको अभी और देना है।",
        "बदलें: पुराने लोन पर फ़ोरक्लोज़र चार्ज और नए पर प्रोसेसिंग फ़ीस, दोनों पर GST, और बाक़ी ख़र्च, अभी दिए जाते हैं या नए लोन में जोड़े जाते हैं। "
        "नई EMI नए लोन, दर और अवधि से निकलती है।",
        "बचत और break-even: कुल बचत = जो अभी और देना है, घटा बदलने के बाद जो देंगे (ख़र्च समेत)। Break-even वह महीना है जिसके बाद अब तक की बचत ख़र्च से ऊपर रहती है।",
        "दर का अंतर: हम नई दर घटाते जाते हैं जब तक कुल बचत बस सकारात्मक न हो जाए: तालिका कई अंतर और ज़रूरी अंतर दिखाती है।"]),
          ("जानने लायक बातें", [
        "लंबी अवधि से घटी EMI बचत नहीं है। लोन खींचने से EMI घटती है पर ब्याज के महीने बढ़ते हैं। कैलकुलेटर उसी अवधि पर EMI भी दिखाता है, जो बराबर की तुलना है।",
        "फ़ीस बैंक तय करते हैं। फ़ोरक्लोज़र चार्ज, प्रोसेसिंग फ़ीस, उन पर GST और बाक़ी ख़र्च आपके डाले आँकड़े हैं: " + _CHECK + " और नए ऑफ़र का पत्र पढ़ें।",
        "लोन के आख़िर में बदलना कम ही फ़ायदेमंद होता है: ज़्यादातर ब्याज चुक चुका होता है, इसलिए छोटे बकाये पर तय ख़र्च के मुक़ाबले बचत कम रहती है।",
        "गाड़ी के काग़ज़ भी बदलते हैं: रजिस्ट्रेशन से पुराने बैंक का हाइपोथिकेशन हटता है और नए का दर्ज होता है, जिसमें समय और फ़ीस लग सकती है: अपने राज्य के नियम देखें।",
        "दूसरे रास्ते भी देखें: बचत से कुछ हिस्सा पहले चुकाना (प्रीपेमेंट कैलकुलेटर में) बिना बैंक बदले ब्याज घटा सकता है।"]),
          ("सवाल", [
        "बैलेंस ट्रांसफ़र कब समझदारी है? जब नई दर काफ़ी कम हो, बकाया और बचे महीने काफ़ी हों, और हर ख़र्च के बाद कुल बचत साफ़ तौर पर सकारात्मक हो। दर के अंतर की तालिका यही दिखाती है।",
        "EMI नहीं, कुल क्यों देखें? अवधि बढ़ने पर EMI हमेशा घटती है, दर वही रहे तब भी। सिर्फ़ सारे भुगतानों का जोड़, ख़र्च समेत, बताता है कि फ़ायदा है या नहीं।",
        "क्या फ़ोरक्लोज़र चार्ज और फ़ीस तय होते हैं? नहीं। ये बैंक और लोन के हिसाब से बदलते हैं: अपने एग्रीमेंट और नए ऑफ़र से लें।"])])

W = {}

E = {
    # the form (tools/vehicle_moves.py)
    "Your loan now": "आपका अभी का लोन", "Vehicle": "गाड़ी", "Only changes the notes, not the sums": "सिर्फ़ नोट बदलते हैं, हिसाब नहीं",
    "Commercial vehicle": "कमर्शियल गाड़ी", "Used vehicle": "पुरानी गाड़ी",
    "What you still owe": "आप पर अभी कितना बकाया है", "The outstanding principal on your latest statement": "आपके ताज़ा स्टेटमेंट में बकाया मूलधन",
    "Interest rate now, % a year": "अभी की ब्याज दर, % सालाना", "Reducing-balance rate": "घटते बकाये (reducing balance) वाली दर",
    "Months left": "बचे महीने", "EMIs still to pay": "अभी चुकानी बाक़ी EMI",
    "The new offer": "नया ऑफ़र", "New interest rate, % a year": "नई ब्याज दर, % सालाना",
    "New tenure, months": "नई अवधि, महीने", "Blank keeps the months you have left": "खाली छोड़ें तो बचे महीने ही रहेंगे",
    "Processing fee, % of the amount moved": "प्रोसेसिंग फ़ीस, ले जाई गई रकम का %", "Check the offer letter": "ऑफ़र का पत्र देखें",
    "Costs of moving": "बदलने का ख़र्च", "Foreclosure charge on the old loan, %": "पुराने लोन पर फ़ोरक्लोज़र चार्ज, %",
    "Of what you owe. Check your loan agreement.": "आपके बकाये का। " + _CHECK,
    "GST on the fees, %": "फ़ीस पर GST, %", "Usually charged on such fees: 18 here, but edit it to match": "ऐसी फ़ीस पर आम तौर पर लगता है: यहाँ 18, पर अपने हिसाब से बदलें",
    "Other costs": "बाक़ी ख़र्च", "Valuation, stamping, papers and the like": "मूल्यांकन, स्टांप, काग़ज़ात वग़ैरह",
    "You pay the costs": "ख़र्च आप कैसे देंगे", "Now, from your pocket": "अभी, अपनी जेब से", "By adding them to the new loan": "नए लोन में जोड़कर",
    # what static/t/veh-m-bt.js writes
    "Enter what you still owe, the months left and your current rate, then the new offer.": "आप पर अभी कितना बकाया है, बचे महीने और अभी की दर डालें, फिर नया ऑफ़र।",
    "Enter your current interest rate, such as 11.": "अपनी अभी की ब्याज दर डालें, जैसे 11।",
    "Enter the months left on your loan, between 2 and 240.": "अपने लोन के बचे महीने डालें, 2 से 240 के बीच।",
    "Enter the new lender’s rate, such as 9.5.": "नए बैंक की दर डालें, जैसे 9.5।",
    "A rate looks too high: enter the yearly rate in per cent, such as 9.5.": "कोई दर बहुत ज़्यादा लगती है: सालाना दर प्रतिशत में डालें, जैसे 9.5।",
    "Enter the new loan’s tenure in months, between 2 and 240, or leave it blank to keep the months left.":
        "नए लोन की अवधि महीनों में डालें, 2 से 240 के बीच, या बचे महीने रखने के लिए खाली छोड़ें।",
    "A charge looks too high: enter processing fee and foreclosure charge as a percentage, such as 1 or 3.":
        "कोई चार्ज बहुत ज़्यादा लगता है: प्रोसेसिंग फ़ीस और फ़ोरक्लोज़र चार्ज प्रतिशत में डालें, जैसे 1 या 3।",
    "No difference.": "कोई फ़र्क़ नहीं।",
    "Stay: what you pay": "वहीं रहें: आप कितना देंगे", "Move: what you pay": "बदलें: आप कितना देंगे", "Months": "महीने",
    "Monthly saving (EMI now less new EMI)": "महीने की बचत (अभी की EMI घटा नई EMI)", "Monthly saving at the same tenure": "उसी अवधि पर महीने की बचत",
    "Total saving": "कुल बचत", "Break-even": "ख़र्च वसूल (break-even)", "Never": "कभी नहीं",
    "Rate gap needed to make it worth it": "फ़ायदे के लिए ज़रूरी दर का अंतर", "None at these costs": "इन ख़र्चों पर कोई नहीं",
    "Year": "साल", "Paid, old loan": "चुकाया, पुराना लोन", "Interest, old": "ब्याज, पुराना", "Left, old": "बचा, पुराना",
    "Paid, new loan": "चुकाया, नया लोन", "Interest, new": "ब्याज, नया", "Left, new": "बचा, नया",
    "How much lower must the new rate be?": "नई दर कितनी कम होनी चाहिए?",
    "New rate": "नई दर", "Monthly saving": "महीने की बचत", "Verdict": "नतीजा", "Worth it": "फ़ायदेमंद", "Not worth it": "फ़ायदेमंद नहीं",
    "Your EMI now": "अभी आपकी EMI", "What you would still pay": "जो आपको अभी और देना है", "Foreclosure charge on the old loan": "पुराने लोन पर फ़ोरक्लोज़र चार्ज",
    "Processing fee on the new loan": "नए लोन पर प्रोसेसिंग फ़ीस", "Costs, paid now": "ख़र्च, अभी दिए गए", "Costs, added to the new loan": "ख़र्च, नए लोन में जोड़े गए",
    "New loan": "नया लोन", "What you would pay": "जो आप देंगे", "What you would still pay, less what you would pay": "जो अभी और देना है, घटा जो आप देंगे",
    "Foreclosure charges, processing fees and other costs are set by the lenders: check your loan agreement and the new offer’s sanction letter. The percentages and GST here are your inputs, not rates we know.":
        "फ़ोरक्लोज़र चार्ज, प्रोसेसिंग फ़ीस और बाक़ी ख़र्च बैंक तय करते हैं: अपना लोन एग्रीमेंट और नए ऑफ़र का मंज़ूरी पत्र (sanction letter) देखें। यहाँ के प्रतिशत और GST "
        "आपके डाले आँकड़े हैं, हमें पता दरें नहीं।",
    "We treat both rates as fixed for the rest of the loan, and ignore the value of money over time: a saving later is worth a little less than a saving now.":
        "दोनों दरें बाक़ी लोन के लिए तय मानी गई हैं, और पैसे की समय के साथ बदलती क़ीमत नहीं गिनी गई: बाद की बचत की क़ीमत आज की बचत से थोड़ी कम होती है।",
}

P = [
    (r"^Moving saves <em>" + A + r"</em> over the loan$", "बदलने से पूरे लोन में <em>$1</em> बचते हैं"),
    (r"^Moving costs <em>" + A + r"</em> more than staying$", "बदलने में वहीं रहने से <em>$1</em> ज़्यादा लगते हैं"),
    (r"^The saving has paid back the " + A + r" of costs by month (\d+)\.$", "महीना $2 तक बचत $1 का ख़र्च वसूल कर लेती है।"),
    (r"^The costs of " + A + r" or the longer tenure outweigh the lower rate\.$", "$1 का ख़र्च या लंबी अवधि कम दर के फ़ायदे पर भारी पड़ती है।"),
    (r"^" + _R + r" lower \(" + _R + r"\)$", "$1 कम ($2)"),
    # the hint: one of three openings, then the rate gap when there is one
    (r"^<b>A lower EMI is not a saving\.</b> The new loan runs " + _SP + r" longer, which lowers the EMI to " + A
     + r" but means more months of interest\. At the same (\d+) months the EMI would be " + A + r" \(" + A
     + r" a month less than now\)\. Judge the move by the total saving, " + A + r"\." + _GAP + r"$",
     "<b>कम EMI बचत नहीं है।</b> नया लोन $1 ज़्यादा चलता है, जिससे EMI घटकर $2 होती है पर ब्याज के महीने बढ़ते हैं। उन्हीं $3 महीनों पर EMI $4 होती "
     "(अभी से महीने में $5 कम)। फ़ैसला कुल बचत, $6, से करें। इन ख़र्चों और इस अवधि पर फ़ायदे के लिए नई दर आपकी $8 से लगभग <b>$7 कम</b> होनी चाहिए।"),
    (r"^<b>A lower EMI is not a saving\.</b> The new loan runs " + _SP + r" longer, which lowers the EMI to " + A
     + r" but means more months of interest\. At the same (\d+) months the EMI would be " + A + r" \(" + A
     + r" a month less than now\)\. Judge the move by the total saving, " + A + r"\.$",
     "<b>कम EMI बचत नहीं है।</b> नया लोन $1 ज़्यादा चलता है, जिससे EMI घटकर $2 होती है पर ब्याज के महीने बढ़ते हैं। उन्हीं $3 महीनों पर EMI $4 होती "
     "(अभी से महीने में $5 कम)। फ़ैसला कुल बचत, $6, से करें।"),
    (r"^<b>The EMI is lower but the move still loses\.</b> Costs of " + A + r" are more than the " + A + r" the lower rate saves\." + _GAP + r"$",
     "<b>EMI कम है, फिर भी बदलना घाटे का है।</b> $1 का ख़र्च कम दर से होने वाली $2 की बचत से ज़्यादा है। इन ख़र्चों और इस अवधि पर फ़ायदे के लिए नई दर आपकी $4 से लगभग <b>$3 कम</b> होनी चाहिए।"),
    (r"^<b>The EMI is lower but the move still loses\.</b> Costs of " + A + r" are more than the " + A + r" the lower rate saves\.$",
     "<b>EMI कम है, फिर भी बदलना घाटे का है।</b> $1 का ख़र्च कम दर से होने वाली $2 की बचत से ज़्यादा है।"),
    (r"^<b>A lower EMI is not by itself a saving\.</b> Check the total: a longer tenure can lower the EMI and still cost more\." + _GAP + r"$",
     "<b>सिर्फ़ कम EMI बचत नहीं है।</b> कुल देखें: लंबी अवधि EMI घटाकर भी ज़्यादा महँगी पड़ सकती है। इन ख़र्चों और इस अवधि पर फ़ायदे के लिए नई दर आपकी $2 से लगभग <b>$1 कम</b> होनी चाहिए।"),
    (r"^<b>A lower EMI is not by itself a saving\.</b> Check the total: a longer tenure can lower the EMI and still cost more\.$",
     "<b>सिर्फ़ कम EMI बचत नहीं है।</b> कुल देखें: लंबी अवधि EMI घटाकर भी ज़्यादा महँगी पड़ सकती है।"),
    # the working
    (r"^" + A + r" over (\d+) months at " + _R + r": the standard EMI formula$", "$1, $2 महीनों के लिए $3 पर: सामान्य EMI सूत्र"),
    (r"^Your EMI times (\d+) months$", "आपकी EMI गुणा $1 महीने"),
    (r"^" + _R + r" of " + A + r", plus GST at " + _R + r" \(your inputs: check your loan agreement\)$", "$2 का $1, साथ में $3 GST (आपके डाले आँकड़े: अपना लोन एग्रीमेंट देखें)"),
    (r"^" + _R + r" of " + A + r", plus GST at " + _R + r"$", "$2 का $1, साथ में $3 GST"),
    (r"^" + A + r" over (\d+) months at " + _R + r"$", "$1, $2 महीनों के लिए $3 पर"),
    (r"^New EMI times (\d+) months, plus the costs paid now$", "नई EMI गुणा $1 महीने, साथ में अभी दिया ख़र्च"),
    (r"^New EMI times (\d+) months$", "नई EMI गुणा $1 महीने"),
    (r"^Some lenders do not refinance older vehicles or small balances\. If yours won’t, " + _LNK + r"prepaying(</a>) from savings may be the other way to cut interest\.$",
     "कुछ बैंक पुरानी गाड़ियों या छोटे बकाये को रीफ़ाइनेंस नहीं करते। आपका न करे तो बचत से $1प्रीपेमेंट$2 ब्याज घटाने का दूसरा रास्ता हो सकता है।"),
    (r"^Compare more than one new offer in the " + _LNK + r"vehicle loan offer comparison(</a>)\.$", "एक से ज़्यादा नए ऑफ़र की तुलना $1वाहन लोन ऑफ़र तुलना$2 में करें।"),
    (r"^Moving my vehicle loan saves " + A + r" after costs\.$", "वाहन लोन बदलने से ख़र्च के बाद मेरे $1 बचते हैं।"),
    (r"^Moving my vehicle loan does not pay after costs\.$", "ख़र्च के बाद वाहन लोन बदलना मेरे लिए फ़ायदेमंद नहीं।"),
    # "Copy result" lines "label: value"
    (r"^(Rate gap needed to make it worth it|Break-even): ([^<]+)$", "$1: $2"),
]
P = untag(P) + VEH_P
