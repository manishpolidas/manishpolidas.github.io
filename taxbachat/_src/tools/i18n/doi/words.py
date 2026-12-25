"""Dogri W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Dogri page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_DOI = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नमीं", "old": "परानी", " and surcharge": " ते अधिभार (surcharge)", "": "",
    "basic": "मूल तनखाह", "the wage ceiling": "तनखाह सीमा",
    "month": "म्हीना", "months": "म्हीने", "Period": "अवधि", "Row": "पंक्ति",
}

STATES = {
    "Andaman and Nicobar Islands": "अंडमान ते निकोबार द्वीप समूह", "Andhra Pradesh": "आंध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "असम", "Bihar": "बिहार", "Chandigarh": "चंडीगढ़",
    "Chhattisgarh": "छत्तीसगढ़", "Dadra and Nagar Haveli and Daman and Diu": "दादरा ते नगर हवेली ते दमन ते दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मू ते कश्मीर", "Jharkhand": "झारखंड", "Karnataka": "कर्नाटक", "Kerala": "केरल",
    "Ladakh": "लद्दाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपुर", "Meghalaya": "मेघालय", "Mizoram": "मिजोरम", "Nagaland": "नागालैंड", "Odisha": "ओडिशा",
    "Puducherry": "पुदुच्चेरी", "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्किम",
    "Tamil Nadu": "तमिलनाडु", "Telangana": "तेलंगाना", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखंड", "West Bengal": "पश्चिम बंगाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_DOI)))
W.update({
    "Interest": "ब्याज", "Other income": "अन्य आमदनी", "Business or profession": "व्यवसाय जां पेशा", "Dividends": "लाभांश",
    "employer NPS": "नियोक्ता दा NPS", "new regime": "नमीं व्यवस्था", "old regime": "परानी व्यवस्था", "advance and self-assessment tax": "अग्रिम ते स्व-आकलन टैक्स",
})
