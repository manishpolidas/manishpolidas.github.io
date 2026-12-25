"""Nepali W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Nepali page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_NE = ["जनवरी", "फेब्रुअरी", "मार्च", "अप्रिल", "मे", "जुन", "जुलाई", "अगस्ट", "सेप्टेम्बर", "अक्टोबर", "नोभेम्बर", "डिसेम्बर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नयाँ", "old": "पुरानो", " and surcharge": " र अधिभार (surcharge)", "": "",
    "basic": "मूल तलब", "the wage ceiling": "तलबको सीमा",
    "month": "महिना", "months": "महिना", "Period": "अवधि", "Row": "पङ्क्ति",
}

STATES = {
    "Andaman and Nicobar Islands": "अन्डमान र निकोबार टापुहरू", "Andhra Pradesh": "आन्ध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "असम", "Bihar": "बिहार", "Chandigarh": "चण्डीगढ",
    "Chhattisgarh": "छत्तीसगढ", "Dadra and Nagar Haveli and Daman and Diu": "दादरा र नगर हवेली तथा दमन र दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मु र कश्मीर", "Jharkhand": "झारखण्ड", "Karnataka": "कर्नाटक", "Kerala": "केरल",
    "Ladakh": "लद्दाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपुर", "Meghalaya": "मेघालय", "Mizoram": "मिजोरम", "Nagaland": "नागाल्यान्ड", "Odisha": "ओडिशा",
    "Puducherry": "पुदुच्चेरी", "Punjab": "पन्जाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्किम",
    "Tamil Nadu": "तमिलनाडु", "Telangana": "तेलङ्गाना", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखण्ड", "West Bengal": "पश्चिम बङ्गाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_NE)))
W.update({
    "Interest": "ब्याज", "Other income": "अन्य आय", "Business or profession": "व्यवसाय वा पेसा", "Dividends": "लाभांश",
    "employer NPS": "रोजगारदाताको NPS", "new regime": "नयाँ व्यवस्था", "old regime": "पुरानो व्यवस्था", "advance and self-assessment tax": "अग्रिम र स्व-निर्धारण कर",
})
