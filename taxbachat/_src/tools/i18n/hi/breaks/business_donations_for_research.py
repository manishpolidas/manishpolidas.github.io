"""Hindi break page hi/business-donations-for-research/ (chunk breaks_business_1). The words every break page shares,
and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "If you have business or professional income, money you give to an approved research association, university, college or institution for scientific, social science or statistical research comes off your business income in full, in the old regime.":
        "अगर आपकी कारोबार या पेशे की आय है, तो वैज्ञानिक, सामाजिक विज्ञान या सांख्यिकीय शोध के लिए किसी मंज़ूर शोध संस्था, विश्वविद्यालय, कॉलेज या संस्थान को दिया पैसा आपकी कारोबारी आय से पूरा घटता है, पुरानी व्यवस्था में।",
    "With business income, money given to an approved research association, university or institution for research comes off that income in full, in the old regime.":
        "कारोबार की आय हो तो शोध के लिए किसी मंज़ूर शोध संस्था, विश्वविद्यालय या संस्थान को दिया पैसा उस आय से पूरा घटता है, पुरानी व्यवस्था में।",
    "Self-employed, I donate": "स्वरोज़गार, दान करने वाले",
    "Check the approval": "मंज़ूरी देखें",
    "The research association, university, college or institution should be approved and notified for scientific research, or for social science or statistical research. A company whose main object is scientific research needs its own approval.":
        "शोध संस्था, विश्वविद्यालय, कॉलेज या संस्थान वैज्ञानिक शोध के लिए, या सामाजिक विज्ञान या सांख्यिकीय शोध के लिए मंज़ूर और अधिसूचित होना चाहिए। जिस कंपनी का मुख्य उद्देश्य वैज्ञानिक शोध है, उसकी अपनी मंज़ूरी चाहिए।",
    "Or fund an approved programme": "या किसी मंज़ूर कार्यक्रम को पैसा दें",
    "Money given to a national laboratory, a university or an IIT, with a direction to use it for a research programme the prescribed authority has approved, also counts.":
        "राष्ट्रीय प्रयोगशाला, विश्वविद्यालय या IIT को दिया पैसा, इस निर्देश के साथ कि उसे तय प्राधिकारी के मंज़ूर शोध कार्यक्रम में लगाया जाए, वह भी गिना जाता है।",
    "Pay by bank before 31 March and get the certificate": "31 मार्च से पहले बैंक से भरें और प्रमाणपत्र लें",
    "An approved association, institution or company gives you a certificate in Form 16 of the 2026 Rules (not the salary one) and reports your PAN in its Form 15 by 31 May.":
        "मंज़ूर संस्था, संस्थान या कंपनी आपको 2026 के नियमों का Form 16 (वेतन वाला नहीं) प्रमाणपत्र देती है और 31 मई तक अपने Form 15 में आपका PAN बताती है।",
    "Claim it against business income": "इसे कारोबार की आय के सामने माँगें",
    "It comes off your business or professional income in an old-regime return.": "यह पुरानी व्यवस्था वाले रिटर्न में आपकी कारोबार या पेशे की आय से घटता है।",
    "The donee’s certificate and its approval": "दान लेने वाले का प्रमाणपत्र और उसकी मंज़ूरी",
    "Proof of payment": "भुगतान का सबूत",
    "With no business income, use the donations deduction for research instead (80GGA, now section 135).":
        "कारोबार की आय न हो, तो इसके बजाय शोध के लिए दान की कटौती लें (80GGA, अब धारा 135)।",
    "The deduction stays even if the donee’s approval is withdrawn after you pay.": "भुगतान के बाद दान लेने वाले की मंज़ूरी वापस हो जाए, तब भी कटौती बनी रहती है।",
    "Income-tax Act, 2025: section 45(3) to (5), payments for scientific research, and section 202(2)(a)(ix)":
        "आयकर अधिनियम, 2025: धारा 45(3) से (5), वैज्ञानिक शोध के लिए भुगतान, और धारा 202(2)(a)(ix)",
    "Income-tax Rules, 2026, rule 31: statement (Form 15) and certificate (Form 16) for research donations":
        "आयकर नियम, 2026, नियम 31: शोध के दान का विवरण (Form 15) और प्रमाणपत्र (Form 16)",
    "Deductions for individuals with business income: 80GGA is not for those with business income (e-filing portal)":
        "कारोबार की आय वाले व्यक्तियों की कटौतियाँ: 80GGA कारोबार की आय वालों के लिए नहीं है (ई-फ़ाइलिंग पोर्टल)",
    "The self-employed and business owners and people who donate.": "स्वरोज़गार वाले, कारोबार के मालिक और दान करने वाले।",
}
PAGE.update(law("35(1)(ii), 35(1)(iia), 35(1)(iii) and 35(2AA)", "45(3)", "sections", "section"))

E, W, P = build(PAGE)
