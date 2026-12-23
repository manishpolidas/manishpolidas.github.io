"""Hindi break page hi/pay-family-for-real-work/ (chunk breaks_business_1). The words every break page shares, and
build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "A parent or adult child who really works in your business can be paid a fair salary: it comes off your business income and is taxed at their own slab, often nil with the ₹12 lakh rebate.":
        "जो माता-पिता या बालिग़ बच्चा सच में आपके कारोबार में काम करता है, उसे उचित वेतन दिया जा सकता है: यह आपकी कारोबारी आय से घटता है और उनके अपने स्लैब पर कर लगता है, जो ₹12 लाख की छूट (rebate) से अक्सर शून्य होता है।",
    "A parent or adult child who really works in your business can be paid a fair salary: it comes off your business income and is taxed at their own slab.":
        "जो माता-पिता या बालिग़ बच्चा सच में आपके कारोबार में काम करता है, उसे उचित वेतन दिया जा सकता है: यह आपकी कारोबारी आय से घटता है और उनके अपने स्लैब पर कर लगता है।",
    "Self-employed, Parent": "स्वरोज़गार, माता-पिता",
    "Give them real work": "उन्हें असली काम दें",
    "Write down the role and the hours, and make sure they actually do it.": "काम और घंटे लिखकर रखें, और पक्का करें कि वे सच में काम करते हैं।",
    "Pay what you’d pay an outsider": "उतना ही दें जितना किसी बाहरी को देते",
    "Pay above the market rate for the work can be disallowed as excessive.": "काम के बाज़ार भाव से ज़्यादा वेतन को बहुत ज़्यादा मानकर नामंज़ूर किया जा सकता है।",
    "Pay by bank every month": "हर महीने बैंक से वेतन दें",
    "Deduct TDS if their pay is above the taxable limit, and file their return.": "वेतन कर योग्य सीमा से ऊपर हो तो TDS काटें, और उनका रिटर्न भरें।",
    "A record of the work and hours": "काम और घंटों का रिकॉर्ड",
    "Bank transfers of the salary": "वेतन के बैंक ट्रांसफ़र",
    "A spouse’s pay is added back to your income unless they have professional or technical qualifications for the job.":
        "पति या पत्नी का वेतन आपकी आय में वापस जुड़ जाता है, जब तक उनके पास उस काम की पेशेवर या तकनीकी योग्यता न हो।",
    "A minor child’s income is usually added to yours, unless it comes from their own manual work or skill.":
        "नाबालिग़ बच्चे की आय आम तौर पर आपकी आय में जुड़ती है, जब तक वह उसके अपने हाथ के काम या हुनर से न हो।",
    "FAQs on clubbing of income under section 99 (Income Tax Department)": "धारा 99 में आय जोड़ने (clubbing) पर FAQs (आयकर विभाग)",
    "Income-tax Act, 2025, as amended by the Finance Act, 2026: sections 36 and 99 (Income Tax Department)":
        "आयकर अधिनियम, 2025, वित्त अधिनियम, 2026 से संशोधित: धाराएँ 36 और 99 (आयकर विभाग)",
    "The self-employed and business owners and parents.": "स्वरोज़गार वाले, कारोबार के मालिक और माता-पिता।",
}
PAGE.update(law("40A(2), 64(1)(ii) and 64(1A)", "36 and 99", "sections", "sections"))

E, W, P = build(PAGE)
