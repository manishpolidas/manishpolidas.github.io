"""Bodo W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Bodo page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_BRX = ["जानुवारी", "फेब्रुवारी", "मार्स", "एप्रिल", "मे", "जुन", "जुलाइ", "आगस्ट", "सेप्टेम्बर", "अक्टोबर", "नभेम्बर", "डिसेम्बर"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "गोदान", "old": "गोजाम", " and surcharge": " आरो सारचार्ज (surcharge)", "": "",
    "basic": "बेसिक दरमाहा", "the wage ceiling": "दरमाहानि सिमा",
    "month": "दान", "months": "दान", "Period": "सम", "Row": "सारि",
}

STATES = {
    "Andaman and Nicobar Islands": "आन्दामान आरो निकोबार द्वीपफोर", "Andhra Pradesh": "आन्ध्र प्रदेश",
    "Arunachal Pradesh": "अरुणाचल प्रदेश", "Assam": "आसाम", "Bihar": "बिहार", "Chandigarh": "चण्डीगढ़",
    "Chhattisgarh": "छत्तीसगढ़", "Dadra and Nagar Haveli and Daman and Diu": "दादरा आरो नगर हवेली आरो दमन आरो दीव",
    "Delhi": "दिल्ली", "Goa": "गोवा", "Gujarat": "गुजरात", "Haryana": "हरियाणा", "Himachal Pradesh": "हिमाचल प्रदेश",
    "Jammu and Kashmir": "जम्मु आरो कश्मीर", "Jharkhand": "झारखण्ड", "Karnataka": "कर्नाटक", "Kerala": "केरेला",
    "Ladakh": "लद्दाख", "Lakshadweep": "लक्षद्वीप", "Madhya Pradesh": "मध्य प्रदेश", "Maharashtra": "महाराष्ट्र",
    "Manipur": "मणिपुर", "Meghalaya": "मेघालय", "Mizoram": "मिजोराम", "Nagaland": "नागालेण्ड", "Odisha": "ओडिशा",
    "Puducherry": "पुडुचेरी", "Punjab": "पंजाब", "Rajasthan": "राजस्थान", "Sikkim": "सिक्किम",
    "Tamil Nadu": "तामिलनाडु", "Telangana": "तेलेंगाना", "Tripura": "त्रिपुरा", "Uttar Pradesh": "उत्तर प्रदेश",
    "Uttarakhand": "उत्तराखण्ड", "West Bengal": "पश्चिम बंगाल",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_BRX)))
W.update({
    "Interest": "सुद", "Other income": "गुबुन आय", "Business or profession": "बेपार एबा पेसा", "Dividends": "डिभिडेन्ड",
    "employer NPS": "हाबा होग्रानि NPS", "new regime": "गोदान बेबस्था", "old regime": "गोजाम बेबस्था", "advance and self-assessment tax": "एडभान्स आरो सेल्फ-एसेसमेन्ट खाजना",
})
