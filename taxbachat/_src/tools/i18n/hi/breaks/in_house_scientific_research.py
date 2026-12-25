"""Hindi break page hi/in-house-scientific-research/ (chunk breaks_business_1). The words every break page shares, and
build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "A business doing scientific research related to its own work deducts the full cost in the year it’s spent, research equipment included but not land, instead of depreciating it, in both regimes. Research costs in the three years before the business starts count in its first year.":
        "अपने काम से जुड़ा वैज्ञानिक शोध करने वाला कारोबार उसका पूरा ख़र्च उसी साल घटाता है जिस साल ख़र्च हो, शोध के उपकरण समेत पर ज़मीन नहीं, मूल्यह्रास (depreciation) के बजाय, दोनों व्यवस्थाओं में। कारोबार शुरू होने से पहले के तीन सालों का शोध ख़र्च उसके पहले साल में गिना जाता है।",
    "A business doing scientific research related to its own work deducts the full cost in the year it’s spent, equipment included but not land, in both regimes.":
        "अपने काम से जुड़ा वैज्ञानिक शोध करने वाला कारोबार उसका पूरा ख़र्च उसी साल घटाता है जिस साल ख़र्च हो, उपकरण समेत पर ज़मीन नहीं, दोनों व्यवस्थाओं में।",
    "Check the research is tied to your business": "देखें कि शोध आपके कारोबार से जुड़ा है",
    "Scientific research related to the business you carry on, such as developing or testing your products.":
        "आपके चलाए कारोबार से जुड़ा वैज्ञानिक शोध, जैसे अपने उत्पाद बनाना या परखना।",
    "Keep research costs separate": "शोध का ख़र्च अलग रखें",
    "Salaries of research staff, materials used in research, and research equipment, each in their own account heads.":
        "शोध कर्मचारियों का वेतन, शोध में लगा सामान, और शोध के उपकरण, हर एक अपने अलग खाते में।",
    "Claim equipment in full": "उपकरण पूरे घटाएँ",
    "Capital spent on research, other than on land, comes off in full in the year, and that asset then gets no depreciation.":
        "ज़मीन के अलावा शोध पर लगी पूँजी उसी साल पूरी घटती है, और फिर उस संपत्ति पर मूल्यह्रास नहीं मिलता।",
    "Count costs from before you started": "शुरू करने से पहले के ख़र्च भी गिनें",
    "Research capital spending in the three years before the business began counts in the year it begins, and so do research salaries and materials to the extent the prescribed authority certifies them.":
        "कारोबार शुरू होने से पहले के तीन सालों का शोध पर पूँजीगत ख़र्च शुरू होने वाले साल में गिना जाता है, और शोध का वेतन और सामान भी, जितना तय प्राधिकारी (prescribed authority) प्रमाणित करे।",
    "Invoices and payroll records for the research": "शोध के इनवॉइस और पेरोल रिकॉर्ड",
    "A note of what research was done and how it relates to the business": "क्या शोध हुआ और वह कारोबार से कैसे जुड़ा है, इसका एक नोट",
    "The separate deduction for an approved in-house R&D facility (section 45(2)) is only for companies.":
        "मंज़ूर इन-हाउस R&D सुविधा की अलग कटौती (धारा 45(2)) सिर्फ़ कंपनियों के लिए है।",
    "Capital research spending larger than your profit carries forward like unabsorbed depreciation.":
        "मुनाफ़े से ज़्यादा का शोध पर पूँजीगत ख़र्च बिना समायोजित मूल्यह्रास (unabsorbed depreciation) की तरह आगे ले जाया जाता है।",
    "Income-tax Act, 2025: section 45(1), (6) and (7), expenditure on scientific research; section 202(2)(a)(ix) leaves out only section 45(3)":
        "आयकर अधिनियम, 2025: धारा 45(1), (6) और (7), वैज्ञानिक शोध पर ख़र्च; धारा 202(2)(a)(ix) सिर्फ़ धारा 45(3) को बाहर रखती है",
}
PAGE.update(law("35(1)(i) and 35(1)(iv)", "45(1)", "sections", "section"))

E, W, P = build(PAGE)
