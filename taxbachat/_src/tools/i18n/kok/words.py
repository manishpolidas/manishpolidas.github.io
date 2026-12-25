"""Konkani W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Konkani page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_KOK = ["जानेवारी", "फेब्रुवारी", "मार्च", "एप्रील", "मे", "जून", "जुलय", "ऑगस्ट", "सप्टेंबर", "ऑक्टोबर", "नोव्हेंबर", "डिसेंबर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नवी", "old": "पोरणी", " and surcharge": " आनी अधिभार (surcharge)", "": "",
    "basic": "मूळ पगार", "the wage ceiling": "पगार मर्यादा",
    "month": "म्हयनो", "months": "म्हयने", "Period": "काळ", "Row": "वळ",
}

STATES = {
    "Andaman and Nicobar Islands": "अंदमान आनी निकोबार जुंवे", "Andhra Pradesh": "आंध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "आसाम", "Bihar": "बिहार", "Chandigarh": "चंडीगढ",
    "Chhattisgarh": "छत्तीसगढ", "Dadra and Nagar Haveli and Daman and Diu": "दादरा आनी नगर हवेली आनी दमण आनी दीव",
    "Delhi": "दिल्ली", "Goa": "गोंय", "Gujarat": "गुजरात", "Haryana": "हरयाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मू आनी काश्मीर", "Jharkhand": "झारखंड", "Karnataka": "कर्नाटक", "Kerala": "केरळ",
    "Ladakh": "लडाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपूर", "Meghalaya": "मेघालय", "Mizoram": "मिझोराम", "Nagaland": "नागालँड", "Odisha": "ओडिशा",
    "Puducherry": "पुडुचेरी", "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्कीम",
    "Tamil Nadu": "तमिळनाडू", "Telangana": "तेलंगणा", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखंड", "West Bengal": "अस्तंत बंगाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_KOK)))
W.update({
    "Interest": "व्याज", "Other income": "हेर उत्पन्न", "Business or profession": "धंदो वा वेवसाय", "Dividends": "लाभांश",
    "employer NPS": "मालकाचें NPS", "new regime": "नवी पद्दत", "old regime": "पोरणी पद्दत", "advance and self-assessment tax": "आगाव आनी स्व-मूल्यांकन कर",
})
