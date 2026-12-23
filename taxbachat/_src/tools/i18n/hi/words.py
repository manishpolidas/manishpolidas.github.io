"""Hindi W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Hindi page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_HI = ["जनवरी", "फ़रवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नई", "old": "पुरानी", " and surcharge": " और अधिभार (surcharge)", "": "",
    "basic": "मूल वेतन", "the wage ceiling": "वेतन सीमा",
    "month": "महीना", "months": "महीने", "Period": "अवधि", "Row": "पंक्ति",
}

STATES = {
    "Andaman and Nicobar Islands": "अंडमान और निकोबार द्वीप समूह", "Andhra Pradesh": "आंध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "असम", "Bihar": "बिहार", "Chandigarh": "चंडीगढ़",
    "Chhattisgarh": "छत्तीसगढ़", "Dadra and Nagar Haveli and Daman and Diu": "दादरा और नगर हवेली तथा दमन और दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मू और कश्मीर", "Jharkhand": "झारखंड", "Karnataka": "कर्नाटक", "Kerala": "केरल",
    "Ladakh": "लद्दाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपुर", "Meghalaya": "मेघालय", "Mizoram": "मिज़ोरम", "Nagaland": "नागालैंड", "Odisha": "ओडिशा",
    "Puducherry": "पुदुच्चेरी", "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्किम",
    "Tamil Nadu": "तमिलनाडु", "Telangana": "तेलंगाना", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखंड", "West Bengal": "पश्चिम बंगाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_HI)))
W.update({
    "Interest": "ब्याज", "Other income": "अन्य आय", "Business or profession": "व्यवसाय या पेशा", "Dividends": "लाभांश",
    "employer NPS": "नियोक्ता का NPS", "new regime": "नई व्यवस्था", "old regime": "पुरानी व्यवस्था", "advance and self-assessment tax": "अग्रिम और स्व-आकलन कर",
})
