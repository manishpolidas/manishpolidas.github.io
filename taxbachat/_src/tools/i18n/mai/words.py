"""Maithili W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Maithili page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_MAI = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितम्बर", "अक्टूबर", "नवम्बर", "दिसम्बर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नव", "old": "पुरान", " and surcharge": " आ अधिभार (surcharge)", "": "",
    "basic": "मूल दरमाहा", "the wage ceiling": "दरमाहा सीमा",
    "month": "मास", "months": "मास", "Period": "अवधि", "Row": "पंक्ति",
}

STATES = {
    "Andaman and Nicobar Islands": "अंडमान आ निकोबार द्वीप समूह", "Andhra Pradesh": "आंध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "असम", "Bihar": "बिहार", "Chandigarh": "चंडीगढ़",
    "Chhattisgarh": "छत्तीसगढ़", "Dadra and Nagar Haveli and Daman and Diu": "दादरा आ नगर हवेली तथा दमन आ दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मू आ कश्मीर", "Jharkhand": "झारखंड", "Karnataka": "कर्नाटक", "Kerala": "केरल",
    "Ladakh": "लद्दाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपुर", "Meghalaya": "मेघालय", "Mizoram": "मिजोरम", "Nagaland": "नागालैंड", "Odisha": "ओडिशा",
    "Puducherry": "पुदुच्चेरी", "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्किम",
    "Tamil Nadu": "तमिलनाडु", "Telangana": "तेलंगाना", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखंड", "West Bengal": "पश्चिम बंगाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_MAI)))
W.update({
    "Interest": "सूद", "Other income": "आन आय", "Business or profession": "कारोबार वा पेशा", "Dividends": "लाभांश",
    "employer NPS": "नियोक्ताक NPS", "new regime": "नव व्यवस्था", "old regime": "पुरान व्यवस्था", "advance and self-assessment tax": "अग्रिम आ स्व-आकलन कर",
})
W.update({"Sukanya": "सुकन्या", "PPF": "PPF"})
