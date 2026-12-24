"""Hindi break page hi/new-employee-deduction/ (chunk breaks_business_1). The words every break page shares, and
build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "A business that needs a tax audit and adds employees earning up to ₹25,000 a month can deduct an extra 30% of their pay for three years, on top of the pay itself, in either regime.":
        "जिस कारोबार का कर ऑडिट ज़रूरी है और जो ₹25,000 महीने तक कमाने वाले नए कर्मचारी जोड़ता है, वह वेतन के ऊपर उनके वेतन का 30% और तीन साल तक घटा सकता है, किसी भी व्यवस्था में।",
    "A business that needs a tax audit and adds employees earning up to ₹25,000 a month can deduct an extra 30% of their pay for three years, in either regime.":
        "जिस कारोबार का कर ऑडिट ज़रूरी है और जो ₹25,000 महीने तक कमाने वाले नए कर्मचारी जोड़ता है, वह तीन साल तक उनके वेतन का 30% अतिरिक्त घटा सकता है, किसी भी व्यवस्था में।",
    "Check you’re covered": "देखें कि आप इसमें आते हैं",
    "The business must be liable to a tax audit under section 63 (the old 44AB), and the new hires must add to your total headcount.":
        "कारोबार का धारा 63 (पुरानी 44AB) में कर ऑडिट ज़रूरी होना चाहिए, और नए कर्मचारियों से आपके कुल कर्मचारियों की गिनती बढ़नी चाहिए।",
    "Count qualifying employees": "योग्य कर्मचारी गिनें",
    "Each must earn ₹25,000 a month or less, work at least 240 days in the year (150 for apparel, footwear and leather) and be in EPF.":
        "हर एक की कमाई ₹25,000 महीना या कम हो, साल में कम से कम 240 दिन काम करे (कपड़ा, जूते-चप्पल और चमड़ा उद्योग में 150) और EPF में हो।",
    "Pay by bank": "बैंक से भुगतान करें",
    "Salaries paid in cash don’t count towards the deduction.": "नक़द में दिया वेतन इस कटौती में नहीं गिना जाता।",
    "Get the accountant’s report": "अकाउंटेंट की रिपोर्ट लें",
    "A CA certifies the claim in Form 34 (the old Form 10DA), filed with the tax audit report by its due date. You claim 30% of the new employees’ pay that year and the two after.":
        "CA इस दावे को Form 34 (पुराना Form 10DA) में प्रमाणित करता है, जो कर ऑडिट रिपोर्ट के साथ उसकी अंतिम तारीख़ तक भरा जाता है। आप नए कर्मचारियों के वेतन का 30% उस साल और अगले दो साल माँगते हैं।",
    "Payroll and EPF records for the new hires": "नए कर्मचारियों के पेरोल और EPF रिकॉर्ड",
    "A CA’s report in Form 34, filed with the tax audit report": "Form 34 में CA की रिपोर्ट, कर ऑडिट रिपोर्ट के साथ भरी हुई",
    "Employees whose EPF is paid entirely by the government don’t count.": "जिन कर्मचारियों का पूरा EPF सरकार भरती है, वे नहीं गिने जाते।",
    "Staff who leave before 240 days don’t count that year.": "240 दिन से पहले छोड़ने वाले कर्मचारी उस साल नहीं गिने जाते।",
    "Section 146 of the Income-tax Act, 2025 (Income Tax Department)": "आयकर अधिनियम, 2025 की धारा 146 (आयकर विभाग)",
    "Form 34 FAQs (Income Tax Department)": "Form 34 FAQs (आयकर विभाग)",
}
PAGE.update(law("80JJAA", "146"))

E, W, P = build(PAGE)
