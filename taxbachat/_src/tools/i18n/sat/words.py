"""Santali W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state
names, in Ol Chiki. Generated from a romanized draft; see REVIEW.md."""
from tools.i18n.rx import MONTHS

MONTHS_SAT = ['ᱡᱟᱱᱣᱟᱨᱤ', 'ᱯᱮᱵᱨᱩᱣᱟᱨᱤ', 'ᱢᱟᱨᱪ', 'ᱮᱯᱨᱤᱞ', 'ᱢᱮ', 'ᱡᱩᱱ', 'ᱡᱩᱞᱟᱭ', 'ᱚᱜᱚᱥᱴ', 'ᱥᱮᱯᱴᱮᱢᱵᱚᱨ', 'ᱚᱠᱴᱳᱵᱚᱨ', 'ᱱᱳᱵᱷᱮᱢᱵᱚᱨ', 'ᱰᱤᱥᱮᱢᱵᱚᱨ']

STATES = {
    'Andaman and Nicobar Islands': 'ᱟᱬᱰᱟᱢᱟᱱ ᱟᱨ ᱱᱤᱠᱳᱵᱟᱨ ᱫᱤᱯ',
    'Andhra Pradesh': 'ᱟᱱᱫᱷᱨᱟ ᱯᱨᱚᱫᱮᱥ',
    'Arunachal Pradesh': 'ᱚᱨᱩᱬᱟᱪᱚᱞ ᱯᱨᱚᱫᱮᱥ',
    'Assam': 'ᱟᱥᱟᱢ',
    'Bihar': 'ᱵᱤᱦᱟᱨ',
    'Chandigarh': 'ᱪᱟᱬᱰᱤᱜᱟᱲᱷ',
    'Chhattisgarh': 'ᱪᱷᱚᱛᱤᱥᱜᱟᱲᱷ',
    'Dadra and Nagar Haveli and Daman and Diu': 'ᱫᱟᱫᱨᱟ ᱟᱨ ᱱᱟᱜᱟᱨ ᱦᱟᱵᱮᱞᱤ ᱟᱨ ᱫᱚᱢᱚᱱ ᱟᱨ ᱫᱤᱩ',
    'Delhi': 'ᱫᱤᱞᱞᱤ',
    'Goa': 'ᱜᱳᱟ',
    'Gujarat': 'ᱜᱩᱡᱨᱟᱛ',
    'Haryana': 'ᱦᱚᱨᱤᱭᱟᱱᱟ',
    'Himachal Pradesh': 'ᱦᱤᱢᱟᱪᱚᱞ ᱯᱨᱚᱫᱮᱥ',
    'Jammu and Kashmir': 'ᱡᱚᱢᱢᱩ ᱟᱨ ᱠᱟᱥᱢᱤᱨ',
    'Jharkhand': 'ᱡᱷᱟᱨᱠᱷᱚᱬᱰ',
    'Karnataka': 'ᱠᱚᱨᱱᱟᱴᱚᱠ',
    'Kerala': 'ᱠᱮᱨᱚᱞ',
    'Ladakh': 'ᱞᱟᱫᱫᱟᱠᱷ',
    'Lakshadweep': 'ᱞᱟᱠᱷᱟᱫᱤᱯ',
    'Madhya Pradesh': 'ᱢᱚᱫᱷᱭᱟ ᱯᱨᱚᱫᱮᱥ',
    'Maharashtra': 'ᱢᱟᱦᱟᱨᱟᱥᱴᱨᱟ',
    'Manipur': 'ᱢᱟᱬᱤᱯᱩᱨ',
    'Meghalaya': 'ᱢᱮᱜᱷᱟᱞᱳᱭ',
    'Mizoram': 'ᱢᱤᱡᱳᱨᱟᱢ',
    'Nagaland': 'ᱱᱟᱜᱟᱞᱮᱬᱰ',
    'Odisha': 'ᱳᱰᱤᱥᱟ',
    'Puducherry': 'ᱯᱩᱫᱩᱪᱪᱮᱨᱤ',
    'Punjab': 'ᱯᱚᱱᱡᱟᱵ',
    'Rajasthan': 'ᱨᱟᱡᱟᱥᱛᱷᱟᱱ',
    'Sikkim': 'ᱥᱤᱠᱤᱢ',
    'Tamil Nadu': 'ᱛᱟᱢᱤᱞ ᱱᱟᱰᱩ',
    'Telangana': 'ᱛᱮᱞᱚᱝᱜᱟᱱᱟ',
    'Tripura': 'ᱛᱨᱤᱯᱩᱨᱟ',
    'Uttar Pradesh': 'ᱩᱛᱛᱚᱨ ᱯᱨᱚᱫᱮᱥ',
    'Uttarakhand': 'ᱩᱛᱛᱚᱨᱟᱠᱷᱚᱬᱰ',
    'West Bengal': 'ᱯᱚᱪᱷᱤᱢ ᱵᱚᱝᱜᱟᱞ',
}

W = {
    'new': 'ᱱᱟᱣᱟ',
    'old': 'ᱢᱟᱨᱮ',
    ' and surcharge': ' ᱟᱨ ᱥᱚᱨᱪᱟᱨᱡ (surcharge)',
    '': '',
    'basic': 'ᱢᱩᱞ ᱫᱚᱨᱢᱟᱦᱟ',
    'the wage ceiling': 'ᱫᱚᱨᱢᱟᱦᱟ ᱥᱤᱢᱟ',
    'month': 'ᱪᱟᱸᱫᱚ',
    'months': 'ᱪᱟᱸᱫᱚ',
    'Period': 'ᱚᱠᱛᱮ',
    'Row': 'ᱥᱟᱨ',
    'Interest': 'ᱥᱩᱫ',
    'Other income': 'ᱮᱴᱟᱜ ᱟᱨᱡᱟᱣ',
    'Business or profession': 'ᱵᱮᱯᱟᱨ ᱥᱮ ᱯᱮᱥᱟ',
    'Dividends': 'ᱰᱤᱵᱷᱤᱰᱮᱱᱰ',
    'employer NPS': 'ᱢᱟᱞᱤᱠ ᱨᱮᱭᱟᱜ NPS',
    'new regime': 'ᱱᱟᱣᱟ ᱨᱤᱡᱤᱢ',
    'old regime': 'ᱢᱟᱨᱮ ᱨᱤᱡᱤᱢ',
    'advance and self-assessment tax': 'ᱞᱟᱦᱟ ᱴᱮᱠᱥ ᱟᱨ ᱟᱪᱛᱮ ᱞᱮᱠᱷᱟ ᱴᱮᱠᱥ',
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_SAT)))
