"""Tamil W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Tamil page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_TA = ['ஜனவரி', 'பிப்ரவரி', 'மார்ச்', 'ஏப்ரல்', 'மே', 'ஜூன்', 'ஜூலை', 'ஆகஸ்ட்', 'செப்டம்பர்', 'அக்டோபர்', 'நவம்பர்', 'டிசம்பர்']

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": 'புதிய', "old": 'பழைய', " and surcharge": ', கூடுதல் கட்டணம் (surcharge)', "": "",
    "basic": 'அடிப்படைச் சம்பளம்', "the wage ceiling": 'ஊதிய உச்சவரம்பு',
    "month": 'மாதம்', "months": 'மாதங்கள்', "Period": 'காலம்', "Row": 'வரிசை',
}

STATES = {
    "Andaman and Nicobar Islands": 'அந்தமான் நிக்கோபார் தீவுகள்', "Andhra Pradesh": 'ஆந்திரப் பிரதேசம்',
    "Arunachal Pradesh": 'அருணாச்சலப் பிரதேசம்', "Assam": 'அசாம்', "Bihar": 'பீகார்', "Chandigarh": 'சண்டிகர்',
    "Chhattisgarh": 'சத்தீஸ்கர்', "Dadra and Nagar Haveli and Daman and Diu": 'தாத்ரா நகர் ஹவேலி, டாமன் டையூ',
    "Delhi": 'டெல்லி', "Goa": 'கோவா', "Gujarat": 'குஜராத்', "Haryana": 'ஹரியானா', "Himachal Pradesh": 'இமாச்சலப் பிரதேசம்',
    "Jammu and Kashmir": 'ஜம்மு காஷ்மீர்', "Jharkhand": 'ஜார்க்கண்ட்', "Karnataka": 'கர்நாடகா', "Kerala": 'கேரளா',
    "Ladakh": 'லடாக்', "Lakshadweep": 'லட்சத்தீவு', "Madhya Pradesh": 'மத்தியப் பிரதேசம்', "Maharashtra": 'மகாராஷ்டிரா',
    "Manipur": 'மணிப்பூர்', "Meghalaya": 'மேகாலயா', "Mizoram": 'மிசோரம்', "Nagaland": 'நாகாலாந்து', "Odisha": 'ஒடிசா',
    "Puducherry": 'புதுச்சேரி', "Punjab": 'பஞ்சாப்', "Rajasthan": 'ராஜஸ்தான்', "Sikkim": 'சிக்கிம்',
    "Tamil Nadu": 'தமிழ்நாடு', "Telangana": 'தெலங்கானா', "Tripura": 'திரிபுரா', "Uttar Pradesh": 'உத்தரப் பிரதேசம்',
    "Uttarakhand": 'உத்தராகண்ட்', "West Bengal": 'மேற்கு வங்காளம்',
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_TA)))
W.update({
    "Interest": 'வட்டி', "Other income": 'பிற வருமானம்', "Business or profession": 'வணிகம் அல்லது தொழில்', "Dividends": 'ஈவுத்தொகை',
    "employer NPS": 'முதலாளியின் NPS', "new regime": 'புதிய முறை', "old regime": 'பழைய முறை', "advance and self-assessment tax": 'முன்கூட்டிய வரியும் சுய மதிப்பீட்டு வரியும்',
})
