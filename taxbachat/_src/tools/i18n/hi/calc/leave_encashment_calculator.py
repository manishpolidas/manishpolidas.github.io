"""Hindi page hi/leave-encashment-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/leaving.py (the form, taxbox()), static/t/leave-encash.js and static/t/leave-lib.js."""
import config as C

from tools.i18n.hi.ui import SHORT
from tools.i18n.rx import A, EM, EM2

_N = r"([\d.]+)"

PAGE = dict(
    name="छुट्टी नकदीकरण (leave encashment) कैलकुलेटर",
    title=f"छुट्टी नकदीकरण (leave encashment) कैलकुलेटर, हिन्दी में | {C.SITE_NAME}",
    desc="रिटायरमेंट या इस्तीफ़े पर बची छुट्टियों के बदले मिले पैसे का कितना हिस्सा कर-मुक्त है, और बाकी पर कितना कर लगेगा, देखें।",
    blurb="रिटायरमेंट या इस्तीफ़े पर छुट्टी नकदीकरण का कितना हिस्सा कर-मुक्त है, और बाकी पर कर।",
    h1="छुट्टी नकदीकरण (leave encashment) कैलकुलेटर",
    lede="अपनी छुट्टियाँ, औसत वेतन और सेवा के साल डालें, और देखें कि बची छुट्टियों के बदले मिले पैसे का कितना हिस्सा कर-मुक्त है "
         "और बाकी पर कितना कर लगेगा।",
    small="कर 2026-27 का है, आपके डाले वेतन के ऊपर वेतन की तरह। सिर्फ़ अर्जित (earned) या विशेषाधिकार (privilege) छुट्टी शामिल है; "
          "दूसरी तरह की छुट्टी का नकदीकरण शायद योग्य न हो। " + SHORT,
    secs=[
        ("यह कैसे काम करता है", [
            "<b>नौकरी के दौरान।</b> नौकरी करते हुए नकद की गई छुट्टी वेतन है और पूरी कर योग्य है।",
            "<b>रिटायरमेंट या इस्तीफ़े पर।</b> सरकारी कर्मचारी (केंद्र, राज्य और स्थानीय) इस पर कोई कर नहीं देते। बाकी सब सिर्फ़ नीचे "
            "की सीमा से ऊपर के हिस्से पर कर देते हैं।",
            "<b>चार सीमाएँ।</b> बाकी लोगों के लिए कर-मुक्त रकम इनमें सबसे कम है: मिली नकद रकम; पूरे करियर में ₹25 लाख; 10 महीने का "
            "औसत वेतन; और बची छुट्टी का नकद मूल्य, सेवा के हर साल के ज़्यादा से ज़्यादा 30 दिन गिनकर, पहले ली या नकद की गई छुट्टी घटाकर।",
            "<b>बाकी पर कर।</b> सीमा से ऊपर का हिस्सा साल के वेतन में जुड़ता है और आपके स्लैब की दर से कर लगता है।"]),
        ("नियम एक नज़र में", [
            "<b>ग़ैर-सरकारी कर्मचारियों की करियर सीमा।</b> ₹25 लाख (1 अप्रैल 2023 या उसके बाद नकद की गई छुट्टी के लिए ₹3 लाख से बढ़ी)।",
            "<b>औसत वेतन की अवधि।</b> रिटायरमेंट या इस्तीफ़े से पहले के 10 महीने।",
            "<b>ज़्यादा से ज़्यादा अर्जित छुट्टी।</b> उस नियोक्ता के यहाँ सेवा के हर साल के 30 दिन, पहले ली या नकद की गई छुट्टी घटाकर।",
            "<b>सरकारी कर्मचारी।</b> पूरी कर-मुक्त।",
            "<b>दोनों व्यवस्थाओं में।</b> हाँ, धारा 10(10AA) के तहत, जो अब 2025 के अधिनियम की धारा 19 है।"]),
        ("आम गलतियाँ", [
            "नौकरी करते हुए हर साल छुट्टी नकद कराना और उसे कर-मुक्त मानना। उस पर कर लगता है।",
            "पिछली नौकरी में कुछ हिस्सा इस्तेमाल हुआ हो तो ₹25 लाख की करियर सीमा भूल जाना।",
            "कुल वेतन लेना। सीमा मूल वेतन और DA (और टर्नओवर पर कमीशन) पर चलती है, भत्तों पर नहीं।",
            "यह मानना कि इस्तीफ़ा अलग है। इस्तीफ़ा भी शामिल है, बशर्ते छुट्टी नौकरी छोड़ते समय नकद हो।"]),
        ("सवाल", [
            "<b>इस्तीफ़े पर छुट्टी नकदीकरण पर कर लगता है?</b> सिर्फ़ सीमाओं से ऊपर के हिस्से पर। कम बची छुट्टी वाले कई लोग कोई कर "
            "नहीं देते।",
            "<b>क्या नई व्यवस्था में भी यही नियम है?</b> हाँ। धारा 19 की कटौती दोनों व्यवस्थाओं में मिलती है।",
            "<b>यह कहाँ दिखता है?</b> Form 130 में, यानी वेतन के TDS प्रमाणपत्र में, जिसमें कर-मुक्त हिस्सा अलग दिखना चाहिए।",
            "<b>नियोक्ता हक़ से ज़्यादा दे तो?</b> ज़्यादा वाले हिस्से पर कर लगता है। ऊपर की सीमाएँ आपके हक़ की छुट्टी पर चलती हैं, "
            "नीति जो दे उस पर नहीं।"]),
    ])

W = {
    "the cash received": "मिली नकद रकम", "the ₹25 lakh career limit": "₹25 लाख की करियर सीमा",
    "10 months’ average salary": "10 महीने का औसत वेतन", "the leave you are entitled to": "आपके हक़ की छुट्टी",
}

E = {
    # the form (tools/leaving.py)
    "When and who": "कब और कौन", "When is the leave encashed": "छुट्टी कब नकद हो रही है",
    "Leave cashed while you carry on working is fully taxed.": "नौकरी करते हुए नकद की गई छुट्टी पर पूरा कर लगता है।",
    "At retirement or resignation": "रिटायरमेंट या इस्तीफ़े पर", "While still working": "नौकरी करते हुए",
    "Employer": "नियोक्ता", "Your leave": "आपकी छुट्टी",
    "Average monthly salary, last 10 months": "पिछले 10 महीनों का औसत मासिक वेतन",
    "Basic pay plus DA, and commission paid as a fixed percentage of turnover. The average of the 10 months before you leave.":
        "मूल वेतन और DA, और टर्नओवर के तय प्रतिशत पर मिला कमीशन। नौकरी छोड़ने से पहले के 10 महीनों का औसत।",
    "Years of service with this employer": "इस नियोक्ता के यहाँ सेवा के साल", "Decimals are fine: 12.5": "दशमलव चलेगा: 12.5",
    "Leave at credit when you leave, in days": "नौकरी छोड़ते समय बची छुट्टी, दिनों में",
    "Or the days you are encashing while working": "या नौकरी करते हुए जितने दिन नकद करा रहे हैं",
    "Leave your employer gives you each year, in days": "नियोक्ता हर साल जितनी छुट्टी देता है, दिनों में",
    "The law counts at most 30 days a year": "क़ानून साल में ज़्यादा से ज़्यादा 30 दिन गिनता है",
    "Leave already taken or encashed in earlier years, in days": "पिछले सालों में ली या नकद की गई छुट्टी, दिनों में",
    "Counted against the 30 days a year": "साल के 30 दिनों में से घटाई जाती है",
    "Amount you received or will receive": "जो रकम मिली या मिलेगी",
    "Leave blank to use days at credit × average salary ÷ 30": "खाली छोड़ें तो बचे दिन × औसत वेतन ÷ 30 लिया जाएगा",
    "Leave encashment already treated as tax-free earlier": "पहले से कर-मुक्त माना गया छुट्टी नकदीकरण",
    "From earlier employers; ₹25 lakh is for your whole career": "पिछले नियोक्ताओं से; ₹25 लाख पूरे करियर के लिए है",
    "Gross salary from all employers this tax year, before the standard deduction, not counting the leave encashment. Include pay for the months you already worked.":
        "इस कर वर्ष में सभी नियोक्ताओं से कुल वेतन, मानक कटौती से पहले, छुट्टी नकदीकरण के बिना। जिन महीनों में काम कर चुके हैं उनका वेतन भी जोड़ें।",
    "Gratuity calculator": "ग्रेच्युटी कैलकुलेटर",
    # the result (static/t/leave-encash.js)
    "Enter your average monthly salary (basic pay plus DA) for the last 10 months.": "पिछले 10 महीनों का अपना औसत मासिक वेतन (मूल वेतन और DA) डालें।",
    "Enter the days of leave at credit, or the amount you received.": "बची छुट्टी के दिन डालें, या मिली रकम।",
    "Enter your years of service. The limit on leave you are entitled to counts 30 days for each year, so it can’t be worked out without it.":
        "सेवा के साल डालें। हक़ की छुट्टी की सीमा हर साल के 30 दिन गिनती है, इसलिए इसके बिना यह नहीं निकल सकती।",
    "Government employees pay no tax on leave encashment at retirement or resignation.":
        "सरकारी कर्मचारी रिटायरमेंट या इस्तीफ़े पर छुट्टी नकदीकरण पर कोई कर नहीं देते।",
    "Leave encashed while you are still working is fully taxed.": "नौकरी करते हुए नकद की गई छुट्टी पर पूरा कर लगता है।",
    "Leave encashed": "नकद की गई छुट्टी", "The amount you entered": "आपकी डाली रकम",
    "Limit 1: cash received": "सीमा 1: मिली नकद रकम", "Limit 2: career limit": "सीमा 2: करियर सीमा",
    "Limit 3: 10 months’ average salary": "सीमा 3: 10 महीने का औसत वेतन", "Limit 4: leave you are entitled to": "सीमा 4: आपके हक़ की छुट्टी",
    "Not applied: you did not enter days of leave at credit. Check your leave record, as the cash value of leave at credit can lower the tax-free part":
        "लागू नहीं की: आपने बची छुट्टी के दिन नहीं डाले। अपना छुट्टी रिकॉर्ड देखें, क्योंकि बची छुट्टी का नकद मूल्य कर-मुक्त हिस्सा घटा सकता है",
    "All of it": "पूरा", "The lowest of the four limits": "चारों सीमाओं में सबसे कम", "None while you are working": "नौकरी के दौरान कुछ नहीं",
    "Tax with it less tax without it, cess included": "इसके साथ कर घटा इसके बिना कर, उपकर (cess) समेत",
    "The four limits": "चार सीमाएँ", "Cash received": "मिली नकद रकम", "Career limit left": "बची करियर सीमा",
    "10 months’ average salary": "10 महीने का औसत वेतन", "Leave you are entitled to": "आपके हक़ की छुट्टी",
    "<b>Leave at credit not entered.</b> We applied three limits only. Add your days of leave at credit, since the cash value of that leave (at most 30 days a year of service) can lower the tax-free part.":
        "<b>बची छुट्टी नहीं डाली।</b> हमने सिर्फ़ तीन सीमाएँ लगाईं। बची छुट्टी के दिन डालें, क्योंकि उस छुट्टी का नकद मूल्य (सेवा के हर "
        "साल के ज़्यादा से ज़्यादा 30 दिन) कर-मुक्त हिस्सा घटा सकता है।",
    "₹25 lakh": "₹25 लाख",
}

P = [
    (r"^" + EM + A + EM2 + r" of your " + A + r" is tax-free$", "आपके $4 में से $1$2$3 कर-मुक्त है"),
    (r"^All " + EM + A + EM2 + r" is tax-free$", "पूरे $1$2$3 कर-मुक्त हैं"),
    (r"^" + A + r" is taxed as salary, costing about " + A + r"\. (.+)$", "$1 पर वेतन की तरह कर लगता है, लगभग $2। $3"),
    (r"^You pay no tax on it\. (.+)$", "इस पर आपको कोई कर नहीं देना। $1"),
    (r"^The lowest of the four limits is (.+)\.$", "चारों सीमाओं में सबसे कम है $1।"),
    (r"^" + _N + r" days ÷ 30 × " + A + r"$", "$1 दिन ÷ 30 × $2"),
    (r"^" + _N + r" days ÷ 30 × " + A + r" \(at most " + _N + r" days × " + _N + r" years, less " + _N + r" days used = " + _N + r" days\)$",
     "$1 दिन ÷ 30 × $2 (ज़्यादा से ज़्यादा $3 दिन × $4 साल, घटा $5 इस्तेमाल हुए दिन = $6 दिन)"),
    (r"^₹25 lakh less " + A + r" used earlier$", "₹25 लाख, घटा पहले इस्तेमाल हुए $1"),
    (r"^10 × " + A + r"$", "10 × $1"),
    (r"^(.+) \(lowest\)$", "$1 (सबसे कम)"),
    (r"^<b>More leave than the law counts\.</b> You have " + _N + r" days at credit, but only " + _N + r" days count for the tax-free limit \(" + _N + r" days a year of service, less leave used\)\.$",
     "<b>क़ानून जितनी गिनता है उससे ज़्यादा छुट्टी।</b> आपके पास $1 दिन बचे हैं, पर कर-मुक्त सीमा के लिए सिर्फ़ $2 दिन गिने जाते हैं "
     "(सेवा के हर साल के $3 दिन, ली गई छुट्टी घटाकर)।"),
    (r"^Rules: section 10\(10AA\) of the old Act, now section 19 of the Income-tax Act, 2025, for (\d{4}-\d{2})\.$",
     "नियम: पुराने अधिनियम की धारा 10(10AA), अब आयकर अधिनियम, 2025 की धारा 19, $1 के लिए।"),
    (r"^Of my leave encashment of " + A + r", " + A + r" is tax-free\.$", "मेरे $1 के छुट्टी नकदीकरण में से $2 कर-मुक्त है।"),
]
