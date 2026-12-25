"""Punjabi W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Punjabi page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_PA = ["ਜਨਵਰੀ", "ਫ਼ਰਵਰੀ", "ਮਾਰਚ", "ਅਪ੍ਰੈਲ", "ਮਈ", "ਜੂਨ", "ਜੁਲਾਈ", "ਅਗਸਤ", "ਸਤੰਬਰ", "ਅਕਤੂਬਰ", "ਨਵੰਬਰ", "ਦਸੰਬਰ"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "ਨਵੀਂ", "old": "ਪੁਰਾਣੀ", " and surcharge": " ਅਤੇ ਸਰਚਾਰਜ (surcharge)", "": "",
    "basic": "ਮੂਲ ਤਨਖਾਹ", "the wage ceiling": "ਤਨਖਾਹ ਹੱਦ",
    "month": "ਮਹੀਨਾ", "months": "ਮਹੀਨੇ", "Period": "ਮਿਆਦ", "Row": "ਕਤਾਰ",
}

STATES = {
    "Andaman and Nicobar Islands": "ਅੰਡੇਮਾਨ ਅਤੇ ਨਿਕੋਬਾਰ ਟਾਪੂ", "Andhra Pradesh": "ਆਂਧਰਾ ਪ੍ਰਦੇਸ਼",
    "Arunachal Pradesh": "ਅਰੁਣਾਚਲ ਪ੍ਰਦੇਸ਼", "Assam": "ਅਸਾਮ", "Bihar": "ਬਿਹਾਰ", "Chandigarh": "ਚੰਡੀਗੜ੍ਹ",
    "Chhattisgarh": "ਛੱਤੀਸਗੜ੍ਹ", "Dadra and Nagar Haveli and Daman and Diu": "ਦਾਦਰਾ ਅਤੇ ਨਗਰ ਹਵੇਲੀ ਅਤੇ ਦਮਨ ਅਤੇ ਦੀਵ",
    "Delhi": "ਦਿੱਲੀ", "Goa": "ਗੋਆ", "Gujarat": "ਗੁਜਰਾਤ", "Haryana": "ਹਰਿਆਣਾ", "Himachal Pradesh": "ਹਿਮਾਚਲ ਪ੍ਰਦੇਸ਼",
    "Jammu and Kashmir": "ਜੰਮੂ ਅਤੇ ਕਸ਼ਮੀਰ", "Jharkhand": "ਝਾਰਖੰਡ", "Karnataka": "ਕਰਨਾਟਕ", "Kerala": "ਕੇਰਲ",
    "Ladakh": "ਲੱਦਾਖ", "Lakshadweep": "ਲਕਸ਼ਦੀਪ", "Madhya Pradesh": "ਮੱਧ ਪ੍ਰਦੇਸ਼", "Maharashtra": "ਮਹਾਰਾਸ਼ਟਰ",
    "Manipur": "ਮਣੀਪੁਰ", "Meghalaya": "ਮੇਘਾਲਿਆ", "Mizoram": "ਮਿਜ਼ੋਰਮ", "Nagaland": "ਨਾਗਾਲੈਂਡ", "Odisha": "ਓਡੀਸ਼ਾ",
    "Puducherry": "ਪੁਡੂਚੇਰੀ", "Punjab": "ਪੰਜਾਬ", "Rajasthan": "ਰਾਜਸਥਾਨ", "Sikkim": "ਸਿੱਕਮ",
    "Tamil Nadu": "ਤਾਮਿਲਨਾਡੂ", "Telangana": "ਤੇਲੰਗਾਨਾ", "Tripura": "ਤ੍ਰਿਪੁਰਾ", "Uttar Pradesh": "ਉੱਤਰ ਪ੍ਰਦੇਸ਼",
    "Uttarakhand": "ਉੱਤਰਾਖੰਡ", "West Bengal": "ਪੱਛਮੀ ਬੰਗਾਲ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_PA)))
W.update({
    "Interest": "ਵਿਆਜ", "Other income": "ਹੋਰ ਆਮਦਨ", "Business or profession": "ਕਾਰੋਬਾਰ ਜਾਂ ਪੇਸ਼ਾ", "Dividends": "ਲਾਭਅੰਸ਼",
    "employer NPS": "ਰੁਜ਼ਗਾਰਦਾਤਾ ਦਾ NPS", "new regime": "ਨਵੀਂ ਪ੍ਰਣਾਲੀ", "old regime": "ਪੁਰਾਣੀ ਪ੍ਰਣਾਲੀ", "advance and self-assessment tax": "ਅਗਾਊਂ ਅਤੇ ਸਵੈ-ਮੁਲਾਂਕਣ ਟੈਕਸ",
})
