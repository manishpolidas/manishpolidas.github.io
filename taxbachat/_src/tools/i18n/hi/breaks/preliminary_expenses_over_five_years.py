"""Hindi break page hi/preliminary-expenses-over-five-years/ (chunk breaks_business_1). The words every break page
shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "A resident setting up a business, extending one or adding a new unit can deduct a fifth of the cost of feasibility and project reports, market surveys, engineering services and legal drafting each year for five years, within 5% of the project cost, in both regimes.":
        "कारोबार शुरू करने, बढ़ाने या नई इकाई जोड़ने वाला निवासी व्यवहार्यता (feasibility) और प्रोजेक्ट रिपोर्ट, बाज़ार सर्वे, इंजीनियरिंग सेवाओं और क़ानूनी दस्तावेज़ बनवाने के ख़र्च का पाँचवाँ हिस्सा हर साल, पाँच साल तक, घटा सकता है, प्रोजेक्ट की लागत के 5% के अंदर, दोनों व्यवस्थाओं में।",
    "Setting up or extending a business? Deduct a fifth of the cost of project reports, market surveys, engineering and legal drafting each year for five years.":
        "कारोबार शुरू कर रहे हैं या बढ़ा रहे हैं? प्रोजेक्ट रिपोर्ट, बाज़ार सर्वे, इंजीनियरिंग और क़ानूनी दस्तावेज़ों के ख़र्च का पाँचवाँ हिस्सा हर साल, पाँच साल तक, घटाएँ।",
    "List the qualifying costs": "योग्य ख़र्चों की सूची बनाएँ",
    "Feasibility and project reports, market or other surveys the business needs, engineering services, and legal fees for drafting agreements to set up or run the business.":
        "व्यवहार्यता और प्रोजेक्ट रिपोर्ट, कारोबार के लिए ज़रूरी बाज़ार या दूसरे सर्वे, इंजीनियरिंग सेवाएँ, और कारोबार शुरू करने या चलाने के समझौते बनवाने की क़ानूनी फ़ीस।",
    "Mind the 5% cap": "5% की सीमा का ध्यान रखें",
    "The total that qualifies is capped at 5% of the cost of the project: the fixed assets, such as land, buildings, plant and machinery, in the books at the end of the year the business or new unit starts.":
        "योग्य कुल रकम प्रोजेक्ट की लागत के 5% तक सीमित है: यानी स्थायी संपत्तियाँ, जैसे ज़मीन, इमारतें, प्लांट और मशीनरी, जो कारोबार या नई इकाई शुरू होने वाले साल के आख़िर में खातों में हैं।",
    "Get the accounts audited": "खातों का ऑडिट करवाएँ",
    "Anyone other than a company or co-operative needs the accounts for the year of the spending audited by a CA by the tax audit date, with the report in Form 6 of the 2026 Rules for the first year of the claim.":
        "कंपनी या सहकारी संस्था के अलावा हर किसी को ख़र्च वाले साल के खातों का ऑडिट कर ऑडिट की तारीख़ तक CA से करवाना होता है, और दावे के पहले साल के लिए रिपोर्ट 2026 के नियमों के Form 6 में होती है।",
    "File Form 5 and claim a fifth a year": "Form 5 भरें और हर साल पाँचवाँ हिस्सा माँगें",
    "File the statement in Form 5 one month before your return’s due date, and deduct one fifth each year for five years from the year the business or new unit starts.":
        "रिटर्न की अंतिम तारीख़ से एक महीना पहले Form 5 में विवरण भरें, और कारोबार या नई इकाई शुरू होने वाले साल से पाँच साल तक हर साल पाँचवाँ हिस्सा घटाएँ।",
    "Invoices for the reports, surveys and legal work": "रिपोर्ट, सर्वे और क़ानूनी काम के इनवॉइस",
    "The project cost from your books, and the CA’s audit report": "आपके खातों से प्रोजेक्ट की लागत, और CA की ऑडिट रिपोर्ट",
    "The same cost can’t also be claimed under another section.": "वही ख़र्च किसी दूसरी धारा में भी नहीं माँगा जा सकता।",
    "Company formation costs, such as registration fees and share issue costs, count only for companies.":
        "कंपनी बनाने के ख़र्च, जैसे पंजीकरण फ़ीस और शेयर जारी करने का ख़र्च, सिर्फ़ कंपनियों के लिए गिने जाते हैं।",
    "Income-tax Act, 2025: section 44, amortisation of preliminary expenses": "आयकर अधिनियम, 2025: धारा 44, शुरुआती ख़र्चों का किस्तों में घटाना (amortisation)",
    "Income-tax Rules, 2026: rules 27 and 28 (Forms 5 and 6)": "आयकर नियम, 2026: नियम 27 और 28 (Forms 5 और 6)",
}
PAGE.update(law("35D", "44"))

E, W, P = build(PAGE)
