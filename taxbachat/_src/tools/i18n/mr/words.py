"""Marathi W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Marathi page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_MR = ["जानेवारी", "फेब्रुवारी", "मार्च", "एप्रिल", "मे", "जून", "जुलै", "ऑगस्ट", "सप्टेंबर", "ऑक्टोबर", "नोव्हेंबर", "डिसेंबर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नवीन", "old": "जुनी", " and surcharge": " आणि अधिभार (surcharge)", "": "",
    "basic": "मूळ पगार", "the wage ceiling": "पगार मर्यादा",
    "month": "महिना", "months": "महिने", "Period": "कालावधी", "Row": "ओळ",
}

STATES = {
    "Andaman and Nicobar Islands": "अंदमान आणि निकोबार बेटे", "Andhra Pradesh": "आंध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "आसाम", "Bihar": "बिहार", "Chandigarh": "चंदीगड",
    "Chhattisgarh": "छत्तीसगड", "Dadra and Nagar Haveli and Daman and Diu": "दादरा आणि नगर हवेली व दमण आणि दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मू आणि काश्मीर", "Jharkhand": "झारखंड", "Karnataka": "कर्नाटक", "Kerala": "केरळ",
    "Ladakh": "लडाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपूर", "Meghalaya": "मेघालय", "Mizoram": "मिझोराम", "Nagaland": "नागालँड", "Odisha": "ओडिशा",
    "Puducherry": "पुदुच्चेरी", "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्कीम",
    "Tamil Nadu": "तमिळनाडू", "Telangana": "तेलंगणा", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखंड", "West Bengal": "पश्चिम बंगाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_MR)))
W.update({
    "Interest": "व्याज", "Other income": "इतर उत्पन्न", "Business or profession": "व्यवसाय किंवा पेशा", "Dividends": "लाभांश",
    "employer NPS": "नियोक्त्याचे NPS", "new regime": "नवीन करप्रणाली", "old regime": "जुनी करप्रणाली", "advance and self-assessment tax": "आगाऊ आणि स्व-निर्धारण कर",
})
