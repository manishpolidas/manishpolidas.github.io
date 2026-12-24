"""Kannada W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Kannada page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_KN = ["ಜನವರಿ", "ಫೆಬ್ರವರಿ", "ಮಾರ್ಚ್", "ಏಪ್ರಿಲ್", "ಮೇ", "ಜೂನ್", "ಜುಲೈ", "ಆಗಸ್ಟ್", "ಸೆಪ್ಟೆಂಬರ್", "ಅಕ್ಟೋಬರ್", "ನವೆಂಬರ್", "ಡಿಸೆಂಬರ್"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "ಹೊಸ", "old": "ಹಳೆಯ", " and surcharge": " ಮತ್ತು ಸರ್‌ಚಾರ್ಜ್ (surcharge)", "": "",
    "basic": "ಮೂಲ ವೇತನದ", "the wage ceiling": "ವೇತನ ಮಿತಿಯ",
    "month": "ತಿಂಗಳು", "months": "ತಿಂಗಳುಗಳು", "Period": "ಅವಧಿ", "Row": "ಸಾಲು",
}

STATES = {
    "Andaman and Nicobar Islands": "ಅಂಡಮಾನ್ ಮತ್ತು ನಿಕೋಬಾರ್ ದ್ವೀಪಗಳು", "Andhra Pradesh": "ಆಂಧ್ರ ಪ್ರದೇಶ",
    "Arunachal Pradesh": "ಅರುಣಾಚಲ ಪ್ರದೇಶ", "Assam": "ಅಸ್ಸಾಂ", "Bihar": "ಬಿಹಾರ", "Chandigarh": "ಚಂಡೀಗಢ",
    "Chhattisgarh": "ಛತ್ತೀಸ್‌ಗಢ", "Dadra and Nagar Haveli and Daman and Diu": "ದಾದ್ರಾ ಮತ್ತು ನಗರ ಹವೇಲಿ ಮತ್ತು ದಮನ್ ಮತ್ತು ದಿಯು",
    "Delhi": "ದೆಹಲಿ", "Goa": "ಗೋವಾ", "Gujarat": "ಗುಜರಾತ್", "Haryana": "ಹರಿಯಾಣ", "Himachal Pradesh": "ಹಿಮಾಚಲ ಪ್ರದೇಶ",
    "Jammu and Kashmir": "ಜಮ್ಮು ಮತ್ತು ಕಾಶ್ಮೀರ", "Jharkhand": "ಜಾರ್ಖಂಡ್", "Karnataka": "ಕರ್ನಾಟಕ", "Kerala": "ಕೇರಳ",
    "Ladakh": "ಲಡಾಖ್", "Lakshadweep": "ಲಕ್ಷದ್ವೀಪ", "Madhya Pradesh": "ಮಧ್ಯ ಪ್ರದೇಶ", "Maharashtra": "ಮಹಾರಾಷ್ಟ್ರ",
    "Manipur": "ಮಣಿಪುರ", "Meghalaya": "ಮೇಘಾಲಯ", "Mizoram": "ಮಿಜೋರಾಂ", "Nagaland": "ನಾಗಾಲ್ಯಾಂಡ್", "Odisha": "ಒಡಿಶಾ",
    "Puducherry": "ಪುದುಚೇರಿ", "Punjab": "ಪಂಜಾಬ್", "Rajasthan": "ರಾಜಸ್ಥಾನ", "Sikkim": "ಸಿಕ್ಕಿಂ",
    "Tamil Nadu": "ತಮಿಳುನಾಡು", "Telangana": "ತೆಲಂಗಾಣ", "Tripura": "ತ್ರಿಪುರಾ", "Uttar Pradesh": "ಉತ್ತರ ಪ್ರದೇಶ",
    "Uttarakhand": "ಉತ್ತರಾಖಂಡ", "West Bengal": "ಪಶ್ಚಿಮ ಬಂಗಾಳ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_KN)))
W.update({
    "Interest": "ಬಡ್ಡಿ", "Other income": "ಇತರ ಆದಾಯ", "Business or profession": "ವ್ಯಾಪಾರ ಅಥವಾ ವೃತ್ತಿ", "Dividends": "ಲಾಭಾಂಶಗಳು",
    "employer NPS": "ಉದ್ಯೋಗದಾತರ NPS", "new regime": "ಹೊಸ ಪದ್ಧತಿ", "old regime": "ಹಳೆಯ ಪದ್ಧತಿ", "advance and self-assessment tax": "ಮುಂಗಡ ಮತ್ತು ಸ್ವ-ನಿರ್ಧಾರಣಾ ತೆರಿಗೆ",
})
