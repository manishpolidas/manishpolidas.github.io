"""Hindi break page hi/presumptive-tax-for-small-business/ (chunk breaks_business_1). The words every break page shares,
and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import ITR4_EN, ITR4_HI, build, law

PAGE = {
    "Under section 44AD (now section 58), a resident individual, HUF or partnership firm (not an LLP) running a business declares 6% of turnover received by bank or digital means and 8% of the rest as profit, or more if it really earned more, and skips books of account and the tax audit. It works in both regimes.":
        "धारा 44AD (अब धारा 58) में, कारोबार चलाने वाला निवासी व्यक्ति, HUF या साझेदारी फ़र्म (LLP नहीं) बैंक या डिजिटल तरीक़े से मिले टर्नओवर का 6% और बाक़ी का 8% मुनाफ़ा घोषित करता है, या असल में ज़्यादा कमाया हो तो ज़्यादा, और उसे खाते-बही और कर ऑडिट (tax audit) की ज़रूरत नहीं पड़ती। यह दोनों व्यवस्थाओं में चलता है।",
    "Check you qualify": "देखें कि आप इसके हक़दार हैं",
    "Resident individuals, HUFs and partnership firms (not LLPs) running a business. Listed professions, commission, brokerage and agency income are left out.":
        "कारोबार चलाने वाले निवासी व्यक्ति, HUF और साझेदारी फ़र्में (LLP नहीं)। सूचीबद्ध पेशे, कमीशन, दलाली और एजेंसी की आय इसमें नहीं आती।",
    "Check your turnover": "अपना टर्नओवर देखें",
    "Up to ₹3 crore if no more than 5% of receipts came in cash, otherwise up to ₹2 crore.":
        "₹3 करोड़ तक, अगर प्राप्तियों का 5% से ज़्यादा नक़द में नहीं आया; वरना ₹2 करोड़ तक।",
    "Declare 6% or 8% as profit": "6% या 8% मुनाफ़ा घोषित करें",
    "6% of turnover received by bank, UPI or card during the year or by the return’s due date, and 8% of the rest. Show more if you really earned more.":
        "साल में या रिटर्न की अंतिम तारीख़ तक बैंक, UPI या कार्ड से मिले टर्नओवर का 6%, और बाक़ी का 8%। असल में ज़्यादा कमाया हो तो ज़्यादा दिखाएँ।",
    "Pay advance tax by 15 March and file": "15 मार्च तक अग्रिम कर भरें और रिटर्न भरें",
    f"One advance tax payment by 15 March covers the year. File by 31 August 2027, as no audit is needed, {ITR4_EN}.":
        f"15 मार्च तक अग्रिम कर की एक किस्त पूरे साल के लिए काफ़ी है। ऑडिट ज़रूरी नहीं, इसलिए 31 अगस्त 2027 तक रिटर्न भरें, {ITR4_HI}।",
    "Turnover for the year, split between digital and cash receipts": "साल का टर्नओवर, डिजिटल और नक़द प्राप्तियों में बँटा हुआ",
    "GST returns, if you’re registered, so the turnover matches": "GST रिटर्न, अगर आप पंजीकृत हैं, ताकि टर्नओवर मेल खाए",
    "Use it one year and leave it in any of the next five, and you can’t come back to it for five years after that.":
        "एक साल इसे अपनाएँ और अगले पाँच में से किसी साल छोड़ दें, तो उसके बाद पाँच साल तक इसमें लौट नहीं सकते।",
    "Declaring less than 6% or 8% with income above the basic exemption needs books and a tax audit.":
        "आय मूल छूट से ऊपर हो और 6% या 8% से कम घोषित करें, तो खाते-बही और कर ऑडिट ज़रूरी है।",
    "A small business with turnover up to ₹3 crore (₹2 crore if over 5% is cash) can declare 6% of digital and 8% of cash receipts as profit, with no books or audit.":
        "₹3 करोड़ तक के टर्नओवर (5% से ज़्यादा नक़द हो तो ₹2 करोड़) वाला छोटा कारोबार डिजिटल प्राप्तियों का 6% और नक़द का 8% मुनाफ़ा घोषित कर सकता है, बिना खाते-बही या ऑडिट के।",
}
PAGE.update(law("44AD", "58"))

E, W, P = build(PAGE)
