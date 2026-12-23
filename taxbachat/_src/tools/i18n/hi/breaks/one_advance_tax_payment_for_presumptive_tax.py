"""Hindi break page hi/one-advance-tax-payment-for-presumptive-tax/ (chunk breaks_business_1). The words every break
page shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import build, law

PAGE = {
    "On presumptive tax for a business or profession (the old 44AD and 44ADA, now section 58), you can pay the whole year’s advance tax in one instalment by 15 March instead of four, with no interest for the earlier dates.":
        "कारोबार या पेशे पर अनुमानित कर (पुरानी 44AD और 44ADA, अब धारा 58) में आप पूरे साल का अग्रिम कर चार किस्तों के बजाय 15 मार्च तक एक ही किस्त में भर सकते हैं, और पहले की तारीख़ों का कोई ब्याज नहीं लगता।",
    "On presumptive tax for a business or profession (section 58), pay the whole year’s advance tax in one instalment by 15 March instead of four, with no interest.":
        "कारोबार या पेशे पर अनुमानित कर (धारा 58) में पूरे साल का अग्रिम कर चार किस्तों के बजाय 15 मार्च तक एक ही किस्त में भरें, बिना ब्याज के।",
    "Estimate the year’s tax": "साल के कर का अंदाज़ा लगाएँ",
    "Work out tax on your presumptive profit plus any other income, less TDS already deducted.":
        "अपने अनुमानित मुनाफ़े और बाक़ी आय पर कर निकालें, और पहले से कटा TDS घटा दें।",
    "Pay by 15 March": "15 मार्च तक भरें",
    "Use e-Pay Tax on the e-filing portal and choose advance tax for tax year 2026-27.":
        "ई-फ़ाइलिंग पोर्टल पर e-Pay Tax से भरें और कर वर्ष 2026-27 के लिए अग्रिम कर चुनें।",
    "Top up before 31 March if you fell short": "कम पड़ा हो तो 31 मार्च से पहले बाक़ी भर दें",
    "Tax paid by 31 March still counts as advance tax, though 1% interest applies for the shortfall at 15 March.":
        "31 मार्च तक भरा कर भी अग्रिम कर ही गिना जाता है, हालाँकि 15 मार्च की कमी पर 1% ब्याज लगता है।",
    "An estimate of the year’s income": "साल की आय का अंदाज़ा",
    "Net banking, UPI or a debit card for e-Pay Tax": "e-Pay Tax के लिए नेट बैंकिंग, UPI या डेबिट कार्ड",
    "If your tax after TDS is under ₹10,000, no advance tax is needed at all.":
        "TDS के बाद आपका कर ₹10,000 से कम हो, तो अग्रिम कर भरने की ज़रूरत ही नहीं।",
    "Miss 31 March and interest of 1% a month runs until you pay.": "31 मार्च चूक गए, तो भरने तक हर महीने 1% ब्याज लगता रहता है।",
    "Tax payments FAQs: advance tax under the Income-tax Act, 2025 (e-filing portal)":
        "कर भुगतान FAQs: आयकर अधिनियम, 2025 में अग्रिम कर (ई-फ़ाइलिंग पोर्टल)",
    "15 March 2027, the last advance tax instalment.": "15 मार्च 2027, अग्रिम कर की आख़िरी किस्त।",
    "15 March 2027, the last advance tax instalment for 2026-27, has passed. The same steps apply for 2027-28, by 15 March 2028.":
        "15 मार्च 2027, 2026-27 के अग्रिम कर की आख़िरी किस्त, निकल चुकी है। 2027-28 के लिए भी यही क़दम हैं, 15 मार्च 2028 तक।",
    "Last advance tax instalment by 15 March": "अग्रिम कर की आख़िरी किस्त 15 मार्च तक",
}
PAGE.update(law("211", "408"))

E, W, P = build(PAGE)
