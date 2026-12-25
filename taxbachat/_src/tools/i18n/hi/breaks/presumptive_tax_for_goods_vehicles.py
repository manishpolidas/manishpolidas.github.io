"""Hindi break page hi/presumptive-tax-for-goods-vehicles/ (chunk breaks_business_1). The words every break page
shares, and build(), are in presumptive_tax_for_professionals.py."""
from tools.i18n.hi.breaks.presumptive_tax_for_professionals import ITR4_EN, ITR4_HI, build, law

PAGE = {
    "Under section 44AE (now section 58), anyone who owns no more than 10 goods vehicles at any time in the year declares a fixed profit for each vehicle and month, or more if they really earn more, and skips books of account and the tax audit for that business. It works in both regimes.":
        "धारा 44AE (अब धारा 58) में, जिसके पास साल में कभी भी 10 से ज़्यादा माल गाड़ियाँ नहीं होतीं, वह हर गाड़ी और हर महीने के लिए तय मुनाफ़ा घोषित करता है, या असल में ज़्यादा कमाए तो ज़्यादा, और उस कारोबार के लिए उसे खाते-बही और कर ऑडिट (tax audit) की ज़रूरत नहीं पड़ती। यह दोनों व्यवस्थाओं में चलता है।",
    "Count your vehicles": "अपनी गाड़ियाँ गिनें",
    "You must not own more than 10 goods carriages at any time in the year, counting any you are buying on hire purchase or instalments.":
        "साल में कभी भी आपके पास 10 से ज़्यादा माल गाड़ियाँ नहीं होनी चाहिए, जिनमें हायर-परचेज़ या किस्तों पर ख़रीदी जा रही गाड़ियाँ भी गिनी जाती हैं।",
    "Work out the deemed profit": "माना गया मुनाफ़ा निकालें",
    "Heavy goods vehicles (over 12,000 kg gross weight): ₹1,000 a tonne of gross vehicle weight for each month or part month owned. Others: ₹7,500 a month or part month.":
        "भारी माल गाड़ियाँ (12,000 किलो से ज़्यादा कुल वज़न): मालिकाना हक़ के हर महीने या महीने के हिस्से के लिए कुल वाहन वज़न का ₹1,000 प्रति टन। बाक़ी: हर महीने या महीने के हिस्से के लिए ₹7,500।",
    "Declare it in your return": "इसे अपने रिटर्न में घोषित करें",
    f"Show at least that profit and file by 31 August 2027 (no books or audit are needed) {ITR4_EN}.":
        f"कम से कम इतना मुनाफ़ा दिखाएँ और 31 अगस्त 2027 तक रिटर्न भरें (खाते-बही या ऑडिट की ज़रूरत नहीं), {ITR4_HI}।",
    "Registration certificates showing each vehicle’s gross weight": "पंजीकरण प्रमाणपत्र (RC), जिन पर हर गाड़ी का कुल वज़न लिखा हो",
    "The months you owned each vehicle in the year": "साल में हर गाड़ी कितने महीने आपकी रही",
    "Taxis, buses and other passenger vehicles aren’t covered.": "टैक्सी, बसें और दूसरी सवारी गाड़ियाँ इसमें नहीं आतीं।",
    "Own an eleventh goods vehicle even for a day and the scheme is off for that year.":
        "एक दिन के लिए भी ग्यारहवीं माल गाड़ी आपकी हुई, तो उस साल यह योजना नहीं मिलेगी।",
    "Own up to 10 goods vehicles? Profit is taken as ₹1,000 a tonne a month for each heavy vehicle and ₹7,500 a month for each other one, with no books or audit.":
        "10 तक माल गाड़ियाँ हैं? मुनाफ़ा हर भारी गाड़ी के लिए हर महीने ₹1,000 प्रति टन और बाक़ी हर गाड़ी के लिए हर महीने ₹7,500 माना जाता है, बिना खाते-बही या ऑडिट के।",
}
PAGE.update(law("44AE", "58"))

E, W, P = build(PAGE)
