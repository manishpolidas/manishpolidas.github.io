"""Manipuri W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Manipuri page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_MNI = ["ꯖꯅꯋꯔꯤ", "ꯐꯦꯕꯔꯨꯋꯔꯤ", "ꯃꯥꯔꯆ", "ꯑꯦꯞꯔꯤꯜ", "ꯃꯦ", "ꯖꯨꯟ", "ꯖꯨꯂꯥꯏ", "ꯑꯒꯁꯠ", "ꯁꯦꯞꯇꯦꯝꯕꯔ", "ꯑꯣꯛꯇꯣꯕꯔ", "ꯅꯣꯚꯦꯝꯕꯔ", "ꯗꯤꯁꯦꯝꯕꯔ"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "ꯑꯅꯧꯕ", "old": "ꯑꯔꯤꯕ", " and surcharge": " ꯑꯃꯁꯨꯡ ꯁꯔꯆꯥꯔꯖ", "": "",
    "basic": "ꯕꯦꯁꯤꯛ ꯄꯦ", "the wage ceiling": "ꯋꯦꯖ ꯁꯤꯂꯤꯡ",
    "month": "ꯊꯥ", "months": "ꯊꯥ", "Period": "ꯃꯇꯝ", "Row": "ꯂꯥꯏꯟ",
}

STATES = {
    "Andaman and Nicobar Islands": "ꯑꯟꯗꯃꯟ ꯑꯃꯁꯨꯡ ꯅꯤꯀꯣꯕꯔ ꯑꯥꯏꯂꯦꯟꯗ", "Andhra Pradesh": "ꯑꯥꯟꯙ꯭ꯔ ꯄ꯭ꯔꯗꯦꯁ",
    "Arunachal Pradesh": "ꯑꯔꯨꯅꯥꯆꯜ ꯄ꯭ꯔꯗꯦꯁ", "Assam": "ꯑꯥꯁꯥꯝ", "Bihar": "ꯕꯤꯍꯥꯔ", "Chandigarh": "ꯆꯟꯗꯤꯒꯔꯍ",
    "Chhattisgarh": "ꯆ꯭ꯍꯠꯇꯤꯁꯒꯔꯍ", "Dadra and Nagar Haveli and Daman and Diu": "ꯗꯥꯗꯔ ꯑꯃꯁꯨꯡ ꯅꯒꯔ ꯍꯚꯦꯂꯤ ꯑꯃꯁꯨꯡ ꯗꯃꯟ ꯑꯃꯁꯨꯡ ꯗꯤꯎ",
    "Delhi": "ꯗꯤꯜꯂꯤ", "Goa": "ꯒꯣꯑꯥ", "Gujarat": "ꯒꯨꯖꯔꯥꯠ", "Haryana": "ꯍꯔꯤꯌꯥꯅꯥ", "Himachal Pradesh": "ꯍꯤꯃꯥꯆꯜ ꯄ꯭ꯔꯗꯦꯁ",
    "Jammu and Kashmir": "ꯖꯝꯃꯨ ꯑꯃꯁꯨꯡ ꯀꯁꯃꯤꯔ", "Jharkhand": "ꯓꯥꯔꯈꯟꯗ", "Karnataka": "ꯀꯔꯅꯥꯇꯛ", "Kerala": "ꯀꯦꯔꯂ",
    "Ladakh": "ꯂꯗꯗꯥꯈ", "Lakshadweep": "ꯂꯛꯁꯗꯋꯤꯞ", "Madhya Pradesh": "ꯃꯙꯌ ꯄ꯭ꯔꯗꯦꯁ", "Maharashtra": "ꯃꯍꯔꯥꯁꯇ꯭ꯔ",
    "Manipur": "ꯃꯅꯤꯄꯨꯔ", "Meghalaya": "ꯃꯦꯘꯥꯂꯌ", "Mizoram": "ꯃꯤꯖꯣꯔꯝ", "Nagaland": "ꯅꯥꯒꯥꯂꯟꯗ", "Odisha": "ꯑꯣꯗꯤꯁꯥ",
    "Puducherry": "ꯄꯨꯗꯨꯆꯆꯦꯔꯤ", "Punjab": "ꯄꯟꯖꯥꯕ", "Rajasthan": "ꯔꯥꯖꯁꯊꯥꯟ", "Sikkim": "ꯁꯤꯛꯀꯤꯝ",
    "Tamil Nadu": "ꯇꯥꯃꯤꯜ ꯅꯥꯗꯨ", "Telangana": "ꯇꯦꯂꯉꯥꯅ", "Tripura": "ꯇ꯭ꯔꯤꯄꯨꯔ", "Uttar Pradesh": "ꯎꯠꯇꯔ ꯄ꯭ꯔꯗꯦꯁ",
    "Uttarakhand": "ꯎꯠꯇꯔꯥꯈꯟꯗ", "West Bengal": "ꯋꯦꯁꯇ ꯕꯦꯉꯜ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_MNI)))
W.update({
    "Interest": "ꯏꯟꯇꯔꯦꯁꯠ", "Other income": "ꯑꯇꯣꯞꯄ ꯏꯟꯀꯝ", "Business or profession": "ꯕꯤꯖꯤꯅꯦꯁ ꯅꯠꯇ꯭ꯔꯒ ꯄ꯭ꯔꯣꯐꯦꯁꯟ", "Dividends": "ꯗꯤꯚꯤꯗꯦꯟꯗ",
    "employer NPS": "ꯑꯦꯝꯄ꯭ꯂꯣꯏꯌꯔꯒꯤ NPS", "new regime": "ꯑꯅꯧꯕ ꯔꯦꯖꯤꯝ", "old regime": "ꯑꯔꯤꯕ ꯔꯦꯖꯤꯝ", "advance and self-assessment tax": "ꯑꯦꯗꯚꯥꯟꯁ ꯑꯃꯁꯨꯡ ꯁꯦꯜꯐ-ꯑꯦꯁꯦꯁꯃꯦꯟꯠ ꯇꯦꯛꯁ",
})
