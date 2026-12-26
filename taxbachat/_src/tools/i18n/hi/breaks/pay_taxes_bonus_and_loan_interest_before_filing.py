"""Hindi break page hi/pay-taxes-bonus-and-loan-interest-before-filing/ (chunk breaks_business_1). The words every break
page shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "Some business costs count only in the year they’re paid: taxes and fees, the employer’s PF, superannuation and gratuity contributions, staff bonus, commission and leave encashment, and interest to banks. Paid by your return’s due date, they still count for 2026-27.":
        "कुछ कारोबारी ख़र्च उसी साल गिने जाते हैं जिस साल चुकाए जाएँ: कर और फ़ीस, नियोक्ता का PF, सुपरएनुएशन और ग्रेच्युटी का अंशदान, कर्मचारियों का बोनस, कमीशन और छुट्टी का नक़दीकरण, और बैंकों का ब्याज। रिटर्न की अंतिम तारीख़ तक चुका दिए, तो ये 2026-27 में ही गिने जाते हैं।",
    "Taxes and fees, employer PF, staff bonus, leave encashment and bank interest count only when paid. Paid by your return’s due date, they still count for 2026-27.":
        "कर और फ़ीस, नियोक्ता का PF, कर्मचारियों का बोनस, छुट्टी का नक़दीकरण और बैंक ब्याज चुकाने पर ही गिने जाते हैं। रिटर्न की अंतिम तारीख़ तक चुका दिए, तो 2026-27 में ही गिने जाते हैं।",
    "List what’s unpaid at 31 March": "31 मार्च को जो बकाया है, उसकी सूची बनाएँ",
    "GST, professional tax and other taxes, duties and fees; your contribution as employer to PF, superannuation, gratuity or other staff welfare funds; staff bonus and commission; leave encashment; and interest due to banks, co-operative banks and public financial institutions.":
        "GST, पेशेवर कर और दूसरे कर, शुल्क और फ़ीस; PF, सुपरएनुएशन, ग्रेच्युटी या कर्मचारी कल्याण के दूसरे कोषों में नियोक्ता के रूप में आपका अंशदान; कर्मचारियों का बोनस और कमीशन; छुट्टी का नक़दीकरण; और बैंकों, सहकारी बैंकों और सार्वजनिक वित्तीय संस्थाओं का बकाया ब्याज।",
    "Pay before you file": "रिटर्न भरने से पहले चुकाएँ",
    "Paid by your return’s due date (31 August 2027 with no audit, 31 October 2027 with one), it’s deducted in 2026-27. Paid later, it moves to the year you pay.":
        "रिटर्न की अंतिम तारीख़ (बिना ऑडिट 31 अगस्त 2027, ऑडिट के साथ 31 अक्टूबर 2027) तक चुकाया, तो 2026-27 में घटता है। बाद में चुकाया, तो उस साल में चला जाता है जब चुकाएँ।",
    "Pay interest, don’t roll it into a loan": "ब्याज चुकाएँ, उसे क़र्ज़ में न बदलें",
    "Bank interest converted into a new loan, debenture or other deferred liability doesn’t count as paid.":
        "जो बैंक ब्याज नए क़र्ज़, डिबेंचर या किसी और टाली गई देनदारी में बदल दिया गया, वह चुकाया हुआ नहीं गिना जाता।",
    "Challans and bank statements showing the dates you paid": "चालान और बैंक स्टेटमेंट, जिनमें भुगतान की तारीख़ें दिखें",
    # round-65 unpaid-dues-deduction-checker: section 29(1)(e) as substituted by the Finance Act, 2026
    "Your employees’ own PF and ESI share, deducted from their pay, counts only if it is credited to their fund accounts by your return’s due date (section 29(1)(e), as changed by the Finance Act, 2026); credited later, it is lost for good. The PF and ESI laws keep their own monthly due dates and charges for delay.":
        "कर्मचारियों के वेतन से काटा उनका अपना PF और ESI हिस्सा तभी घटता है जब वह आपके रिटर्न की अंतिम तारीख़ तक उनके कोष खातों में जमा हो जाए (धारा 29(1)(e), वित्त अधिनियम, 2026 से बदली); बाद में जमा हुआ, तो यह कटौती हमेशा के लिए चली जाती है। PF और ESI क़ानूनों की अपनी मासिक अंतिम तारीख़ें और देरी के शुल्क बने रहते हैं।",
    "Bills of micro and small suppliers don’t get this grace: they have to be paid by 31 March (see paying small suppliers within 45 days).":
        "सूक्ष्म और लघु सप्लायरों के बिलों को यह छूट नहीं मिलती: उन्हें 31 मार्च तक चुकाना होता है (देखें: छोटे सप्लायरों को 45 दिन के अंदर भुगतान)।",
    "Income-tax Act, 2025: section 37, deductions on actual payment, and section 29(1)(e), employees’ contributions":
        "आयकर अधिनियम, 2025: धारा 37, असल भुगतान पर कटौतियाँ, और धारा 29(1)(e), कर्मचारियों का अंशदान",
    "Finance Act, 2026: section 39, section 29(1)(e) substituted (credit by the return’s due date)":
        "वित्त अधिनियम, 2026: धारा 39, धारा 29(1)(e) बदली गई (रिटर्न की अंतिम तारीख़ तक जमा)",
}
PAGE.update(law("43B", "37"))

E, W, P = build(PAGE)
