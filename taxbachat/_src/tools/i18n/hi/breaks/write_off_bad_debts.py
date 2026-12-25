"""Hindi break page hi/write-off-bad-debts/ (chunk breaks_business_1). The words every break page shares, and build(),
are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "Money a customer owes you that was already counted in your income, and that you can’t recover, comes off your business income in the year you write it off in your books as irrecoverable, in both regimes.":
        "ग्राहक पर आपका जो पैसा बकाया है, जो पहले ही आपकी आय में गिना जा चुका है और वसूल नहीं हो सकता, वह उस साल आपकी कारोबारी आय से घटता है जिस साल आप उसे अपने खातों में न वसूल होने वाला (irrecoverable) मानकर बट्टे खाते में डालते हैं, दोनों व्यवस्थाओं में।",
    "Money a customer owes you that was counted in your income and can’t be recovered comes off your business income in the year you write it off, in both regimes.":
        "ग्राहक पर बकाया जो पैसा आपकी आय में गिना जा चुका है और वसूल नहीं हो सकता, वह उस साल आपकी कारोबारी आय से घटता है जिस साल आप उसे बट्टे खाते में डालते हैं, दोनों व्यवस्थाओं में।",
    "Check it was income first": "पहले देखें कि यह आय में गिना गया था",
    "The debt must have been counted in your income for this or an earlier year, like an unpaid sales invoice or professional fee. Money lent in a banking or money-lending business also counts.":
        "यह बकाया इस या किसी पिछले साल आपकी आय में गिना गया होना चाहिए, जैसे बिक्री का बिना चुकाया इनवॉइस या पेशेवर फ़ीस। बैंकिंग या साहूकारी के कारोबार में दिया क़र्ज़ भी गिना जाता है।",
    "Write it off in your books": "इसे अपने खातों में बट्टे खाते में डालें",
    "Record it as irrecoverable in the year’s accounts. A provision for doubtful debts isn’t enough.":
        "साल के खातों में इसे न वसूल होने वाला दर्ज करें। संदिग्ध बकाये के लिए सिर्फ़ प्रावधान (provision) काफ़ी नहीं।",
    "Keep the record of chasing it": "वसूली की कोशिशों का रिकॉर्ड रखें",
    "Reminders, legal notices, or a note of why it can’t be recovered.": "याद दिलाने के पत्र, क़ानूनी नोटिस, या यह नोट कि यह क्यों वसूल नहीं हो सकता।",
    "Tax what comes back later": "बाद में जो वापस आए, उस पर कर",
    "Anything you recover after the write-off is income in the year it comes in.": "बट्टे खाते में डालने के बाद जो भी वसूल हो, वह उस साल की आय है जिस साल आए।",
    "The invoice and the customer’s ledger account": "इनवॉइस और ग्राहक का लेजर खाता",
    "Letters or notices showing you tried to recover it": "पत्र या नोटिस, जिनसे दिखे कि आपने वसूली की कोशिश की",
    "On presumptive tax (section 58) there’s no separate claim: the deemed profit covers everything.":
        "अनुमानित कर (धारा 58) में अलग से दावा नहीं होता: माने गए मुनाफ़े में सब शामिल है।",
    "A personal loan to a friend or relative isn’t a business debt, so writing it off saves no tax.":
        "दोस्त या रिश्तेदार को दिया निजी क़र्ज़ कारोबारी बकाया नहीं है, इसलिए उसे बट्टे खाते में डालने से कोई कर नहीं बचता।",
    "Income-tax Act, 2025: section 31(2) and (3), bad debts, and section 38, recovery taxed":
        "आयकर अधिनियम, 2025: धारा 31(2) और (3), डूबा हुआ बकाया (bad debts), और धारा 38, वसूली पर कर",
}
PAGE.update(law("36(1)(vii)", "31(2)"))

E, W, P = build(PAGE)
