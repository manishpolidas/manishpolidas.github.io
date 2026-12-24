"""Hindi break page hi/pay-msme-suppliers-within-45-days/ (chunk breaks_business_1). The words every break page
shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "Pay registered micro and small suppliers within the agreed time, at most 45 days (15 with no written agreement); a bill unpaid and overdue at 31 March isn’t deductible until the year you pay it.":
        "पंजीकृत सूक्ष्म और लघु (micro and small) सप्लायरों को तय समय में भुगतान करें, ज़्यादा से ज़्यादा 45 दिन (लिखित समझौता न हो तो 15); 31 मार्च को बकाया और समय से ज़्यादा पुराना बिल तब तक नहीं घटता जब तक आप उसे चुका न दें।",
    "Pay registered micro and small suppliers within 45 days at most (15 with no written agreement); a bill overdue at 31 March isn’t deductible until you pay it.":
        "पंजीकृत सूक्ष्म और लघु सप्लायरों को ज़्यादा से ज़्यादा 45 दिन में भुगतान करें (लिखित समझौता न हो तो 15); 31 मार्च को समय से ज़्यादा बकाया बिल चुकाने तक नहीं घटता।",
    "Work out your MSME payment deadlines": "अपनी MSME भुगतान की अंतिम तारीख़ें निकालें",
    "Find your MSME suppliers": "अपने MSME सप्लायर पहचानें",
    "Ask suppliers for their Udyam registration. The rule covers micro and small enterprises, not medium ones.":
        "सप्लायरों से उनका उद्यम (Udyam) पंजीकरण माँगें। यह नियम सूक्ष्म और लघु उद्यमों पर लागू है, मध्यम उद्यमों पर नहीं।",
    "Pay within the time": "समय के अंदर भुगतान करें",
    "Within the agreed time up to 45 days, or 15 days with no written agreement, from accepting the goods or services.":
        "माल या सेवा स्वीकार करने से 45 दिन तक के तय समय में, या लिखित समझौता न हो तो 15 दिन में।",
    "Clear overdue bills before 31 March": "बकाया बिल 31 मार्च से पहले चुका दें",
    "Paid late but in the same year, the expense stays deductible this year. Unpaid at 31 March, it moves to the year you pay.":
        "देर से सही, उसी साल में चुकाया तो ख़र्च इसी साल घटता है। 31 मार्च तक नहीं चुकाया, तो वह उस साल में चला जाता है जब आप चुकाते हैं।",
    "Suppliers’ Udyam registration details": "सप्लायरों के उद्यम (Udyam) पंजीकरण का ब्योरा",
    "Invoice and acceptance dates for each bill": "हर बिल की इनवॉइस और स्वीकार करने की तारीख़",
    "Paying after 31 March but before you file doesn’t save it, unlike taxes, PF and the other items in the same rule (section 37, the old 43B).":
        "31 मार्च के बाद पर रिटर्न भरने से पहले चुकाने से यह नहीं बचता, जबकि उसी नियम (धारा 37, पुरानी 43B) की बाक़ी चीज़ों, जैसे कर और PF, में बच जाता है।",
    "Suppliers who are traders aren’t covered, even with Udyam registration.": "व्यापारी (trader) सप्लायर इसमें नहीं आते, चाहे उनका उद्यम पंजीकरण हो।",
    "Presumptive taxpayers aren’t affected, since they don’t claim expenses.": "अनुमानित कर वालों पर इसका असर नहीं, क्योंकि वे ख़र्च नहीं माँगते।",
    "Income-tax Act, 2025, as amended by the Finance Act, 2026: section 37 (Income Tax Department)":
        "आयकर अधिनियम, 2025, वित्त अधिनियम, 2026 से संशोधित: धारा 37 (आयकर विभाग)",
    "31 March 2027, the last day of tax year 2026-27. A bill from a micro or small supplier still unpaid after its due time on that day loses its deduction for the year.":
        "31 मार्च 2027, कर वर्ष 2026-27 का आख़िरी दिन। सूक्ष्म या लघु सप्लायर का जो बिल उस दिन तक तय समय के बाद भी बकाया है, उसकी उस साल की कटौती चली जाती है।",
}
PAGE.update(law("43B(h)", "37(2)(g)"))

E, W, P = build(PAGE)
