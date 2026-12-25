"""Telugu W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Telugu page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_TE = ["జనవరి", "ఫిబ్రవరి", "మార్చి", "ఏప్రిల్", "మే", "జూన్", "జూలై", "ఆగస్టు", "సెప్టెంబర్", "అక్టోబర్", "నవంబర్", "డిసెంబర్"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "కొత్త", "old": "పాత", " and surcharge": " మరియు సర్‌ఛార్జ్ (surcharge)", "": "",
    "basic": "బేసిక్ జీతం", "the wage ceiling": "జీతం పరిమితి",
    "month": "నెల", "months": "నెలలు", "Period": "కాలం", "Row": "వరుస",
}

STATES = {
    "Andaman and Nicobar Islands": "అండమాన్ నికోబార్ దీవులు", "Andhra Pradesh": "ఆంధ్రప్రదేశ్",
    "Arunachal Pradesh": "అరుణాచల్ ప్రదేశ్", "Assam": "అస్సాం", "Bihar": "బీహార్", "Chandigarh": "చండీగఢ్",
    "Chhattisgarh": "ఛత్తీస్‌గఢ్", "Dadra and Nagar Haveli and Daman and Diu": "దాద్రా నగర్ హవేలీ, డామన్ డయ్యూ",
    "Delhi": "ఢిల్లీ", "Goa": "గోవా", "Gujarat": "గుజరాత్", "Haryana": "హర్యానా", "Himachal Pradesh": "హిమాచల్ ప్రదేశ్",
    "Jammu and Kashmir": "జమ్మూ కాశ్మీర్", "Jharkhand": "జార్ఖండ్", "Karnataka": "కర్ణాటక", "Kerala": "కేరళ",
    "Ladakh": "లద్దాఖ్", "Lakshadweep": "లక్షద్వీప్", "Madhya Pradesh": "మధ్యప్రదేశ్", "Maharashtra": "మహారాష్ట్ర",
    "Manipur": "మణిపూర్", "Meghalaya": "మేఘాలయ", "Mizoram": "మిజోరం", "Nagaland": "నాగాలాండ్", "Odisha": "ఒడిశా",
    "Puducherry": "పుదుచ్చేరి", "Punjab": "పంజాబ్", "Rajasthan": "రాజస్థాన్", "Sikkim": "సిక్కిం",
    "Tamil Nadu": "తమిళనాడు", "Telangana": "తెలంగాణ", "Tripura": "త్రిపుర", "Uttar Pradesh": "ఉత్తరప్రదేశ్",
    "Uttarakhand": "ఉత్తరాఖండ్", "West Bengal": "పశ్చిమ బెంగాల్",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_TE)))
W.update({
    "Interest": "వడ్డీ", "Other income": "ఇతర ఆదాయం", "Business or profession": "వ్యాపారం లేదా వృత్తి", "Dividends": "డివిడెండ్లు",
    "employer NPS": "యజమాని NPS", "new regime": "కొత్త విధానం", "old regime": "పాత విధానం", "advance and self-assessment tax": "అడ్వాన్స్, సెల్ఫ్-అసెస్‌మెంట్ పన్ను",
})
