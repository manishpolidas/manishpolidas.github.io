"""Hindi break page hi/business-expenses/ (chunk breaks_business_1). The words every break page shares, and build(),
are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "Keep books instead of using presumptive tax, and every expense laid out wholly for the business comes off its income: rent, staff, internet, software, travel, professional fees and more.":
        "अनुमानित कर के बजाय खाते-बही रखें, तो पूरी तरह कारोबार के लिए किया हर ख़र्च उसकी आय से घटता है: किराया, कर्मचारी, इंटरनेट, सॉफ़्टवेयर, यात्रा, पेशेवर फ़ीस वग़ैरह।",
    "Keep books instead of using presumptive tax, and every expense laid out wholly for the business comes off its income: rent, staff, internet, software, travel.":
        "अनुमानित कर के बजाय खाते-बही रखें, तो पूरी तरह कारोबार के लिए किया हर ख़र्च उसकी आय से घटता है: किराया, कर्मचारी, इंटरनेट, सॉफ़्टवेयर, यात्रा।",
    "Keep books and bills": "खाते-बही और बिल रखें",
    "Record every receipt and payment, and keep invoices, bank statements and GST invoices for purchases.":
        "हर आमदनी और भुगतान दर्ज करें, और इनवॉइस, बैंक स्टेटमेंट और ख़रीद के GST इनवॉइस सँभालकर रखें।",
    "Separate personal from business": "निजी और कारोबारी ख़र्च अलग रखें",
    "Only the business share of a phone, car or home counts. A separate bank account makes this easy.":
        "फ़ोन, कार या घर का सिर्फ़ कारोबार वाला हिस्सा गिना जाता है। अलग बैंक खाता रखने से यह आसान हो जाता है।",
    "Pay by bank above ₹10,000": "₹10,000 से ऊपर बैंक से भुगतान करें",
    "Cash paid to one person in a day over ₹10,000 isn’t deductible (₹35,000 for payments to transporters).":
        "एक व्यक्ति को एक दिन में ₹10,000 से ज़्यादा नक़द दिया, तो वह नहीं घटता (ट्रांसपोर्टरों को भुगतान में ₹35,000)।",
    "Deduct TDS where the law asks": "जहाँ क़ानून कहे, TDS काटें",
    "If you should have deducted TDS on a payment and didn’t, 30% of it is disallowed until you pay the TDS.":
        "किसी भुगतान पर TDS काटना था और नहीं काटा, तो उसका 30% तब तक नहीं घटता जब तक आप TDS जमा न करें।",
    "Invoices and bank records for every expense": "हर ख़र्च के इनवॉइस और बैंक रिकॉर्ड",
    "Books of account once your income or turnover crosses the limits": "आय या टर्नओवर सीमा पार करे तो खाते-बही",
    "Personal spending, fines and penalties never count.": "निजी ख़र्च, जुर्माने और दंड कभी नहीं गिने जाते।",
    "Business turnover above ₹1 crore (₹10 crore if cash receipts and payments are each 5% or less), or professional receipts above ₹50 lakh, need a tax audit, now reported in Form 26 instead of Forms 3CA, 3CB and 3CD.":
        "₹1 करोड़ से ऊपर का कारोबारी टर्नओवर (नक़द प्राप्तियाँ और भुगतान दोनों 5% या कम हों तो ₹10 करोड़), या ₹50 लाख से ऊपर की पेशे की प्राप्तियाँ हों तो कर ऑडिट ज़रूरी है, जिसकी रिपोर्ट अब Forms 3CA, 3CB और 3CD की जगह Form 26 में होती है।",
    "Income-tax Act, 2025, as amended by the Finance Act, 2026: sections 28 to 37 and 63 (Income Tax Department)":
        "आयकर अधिनियम, 2025, वित्त अधिनियम, 2026 से संशोधित: धाराएँ 28 से 37 और 63 (आयकर विभाग)",
    "Form 26, the tax audit report (Income Tax Department)": "Form 26, कर ऑडिट रिपोर्ट (आयकर विभाग)",
}
PAGE.update(law("30-37", "28-34"))

E, W, P = build(PAGE)
