"""Sanskrit W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Sanskrit page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_SA = ["जनवरी", "फरवरी", "मार्च", "अप्रैल", "मई", "जून", "जुलाई", "अगस्त", "सितंबर", "अक्टूबर", "नवंबर", "दिसंबर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "नूतन", "old": "पुरातन", " and surcharge": " अधिभारः (surcharge) च", "": "",
    "basic": "मूलवेतनम्", "the wage ceiling": "वेतनसीमा",
    "month": "मासः", "months": "मासाः", "Period": "अवधिः", "Row": "पङ्क्तिः",
}

STATES = {
    "Andaman and Nicobar Islands": "अण्डमान-निकोबार-द्वीपसमूह", "Andhra Pradesh": "आन्ध्रप्रदेश",
    "Arunachal Pradesh": "अरुणाचलप्रदेश", "Assam": "असम", "Bihar": "बिहार", "Chandigarh": "चण्डीगढ",
    "Chhattisgarh": "छत्तीसगढ", "Dadra and Nagar Haveli and Daman and Diu": "दादरा-नगरहवेली-दमन-दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचलप्रदेश",
    "Jammu and Kashmir": "जम्मू-कश्मीर", "Jharkhand": "झारखण्ड", "Karnataka": "कर्णाटक", "Kerala": "केरल",
    "Ladakh": "लद्दाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्यप्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपुर", "Meghalaya": "मेघालय", "Mizoram": "मिजोरम", "Nagaland": "नागालैण्ड", "Odisha": "ओडिशा",
    "Puducherry": "पुदुच्चेरी", "Punjab": "पञ्जाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्किम",
    "Tamil Nadu": "तमिलनाडु", "Telangana": "तेलङ्गाना", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तरप्रदेश",
    "Uttarakhand": "उत्तराखण्ड", "West Bengal": "पश्चिमबङ्ग",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_SA)))
W.update({
    "Interest": "व्याजः", "Other income": "अन्यः आयः", "Business or profession": "व्यापारः वृत्तिः वा", "Dividends": "लाभांशः",
    "employer NPS": "नियोक्तुः NPS", "new regime": "नूतनव्यवस्था", "old regime": "पुरातनव्यवस्था", "advance and self-assessment tax": "अग्रिमकरः स्वमूल्याङ्कनकरः च",
})
