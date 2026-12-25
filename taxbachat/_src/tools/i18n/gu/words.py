"""Gujarati W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state
names. Shared by every Gujarati page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_GU = ["જાન્યુઆરી", "ફેબ્રુઆરી", "માર્ચ", "એપ્રિલ", "મે", "જૂન", "જુલાઈ", "ઑગસ્ટ", "સપ્ટેમ્બર", "ઑક્ટોબર", "નવેમ્બર",
             "ડિસેમ્બર"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "નવી", "old": "જૂની", " and surcharge": " અને સરચાર્જ (surcharge)", "": "",
    "basic": "બેઝિક પગાર", "the wage ceiling": "વેતન મર્યાદા",
    "month": "મહિનો", "months": "મહિના", "Period": "સમયગાળો", "Row": "હરોળ",
}

STATES = {
    "Andaman and Nicobar Islands": "આંદામાન અને નિકોબાર ટાપુઓ", "Andhra Pradesh": "આંધ્ર પ્રદેશ",
    "Arunachal Pradesh": "અરુણાચલ પ્રદેશ", "Assam": "આસામ", "Bihar": "બિહાર", "Chandigarh": "ચંડીગઢ",
    "Chhattisgarh": "છત્તીસગઢ", "Dadra and Nagar Haveli and Daman and Diu": "દાદરા અને નગર હવેલી તથા દમણ અને દીવ",
    "Delhi": "દિલ્હી", "Goa": "ગોવા", "Gujarat": "ગુજરાત", "Haryana": "હરિયાણા", "Himachal Pradesh": "હિમાચલ પ્રદેશ",
    "Jammu and Kashmir": "જમ્મુ અને કાશ્મીર", "Jharkhand": "ઝારખંડ", "Karnataka": "કર્ણાટક", "Kerala": "કેરળ",
    "Ladakh": "લદ્દાખ", "Lakshadweep": "લક્ષદ્વીપ", "Madhya Pradesh": "મધ્ય પ્રદેશ", "Maharashtra": "મહારાષ્ટ્ર",
    "Manipur": "મણિપુર", "Meghalaya": "મેઘાલય", "Mizoram": "મિઝોરમ", "Nagaland": "નાગાલેન્ડ", "Odisha": "ઓડિશા",
    "Puducherry": "પુડુચેરી", "Punjab": "પંજાબ", "Rajasthan": "રાજસ્થાન", "Sikkim": "સિક્કિમ",
    "Tamil Nadu": "તમિલનાડુ", "Telangana": "તેલંગાણા", "Tripura": "ત્રિપુરા", "Uttar Pradesh": "ઉત્તર પ્રદેશ",
    "Uttarakhand": "ઉત્તરાખંડ", "West Bengal": "પશ્ચિમ બંગાળ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_GU)))
W.update({
    "Interest": "વ્યાજ", "Other income": "બીજી આવક", "Business or profession": "ધંધો કે વ્યવસાય", "Dividends": "ડિવિડન્ડ",
    "employer NPS": "એમ્પ્લોયરનું NPS", "new regime": "નવી વ્યવસ્થા", "old regime": "જૂની વ્યવસ્થા",
    "advance and self-assessment tax": "એડવાન્સ અને સેલ્ફ-એસેસમેન્ટ ટેક્સ",
})
