"""Odia W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Odia page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_OR = ["ଜାନୁଆରୀ", "ଫେବୃଆରୀ", "ମାର୍ଚ୍ଚ", "ଏପ୍ରିଲ", "ମେ", "ଜୁନ", "ଜୁଲାଇ", "ଅଗଷ୍ଟ", "ସେପ୍ଟେମ୍ବର", "ଅକ୍ଟୋବର", "ନଭେମ୍ବର", "ଡିସେମ୍ବର"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "ନୂଆ", "old": "ପୁରୁଣା", " and surcharge": " ଓ ସରଚାର୍ଜ (surcharge)", "": "",
    "basic": "ମୂଳ ଦରମା", "the wage ceiling": "ଦରମା ସୀମା",
    "month": "ମାସ", "months": "ମାସ", "Period": "ଅବଧି", "Row": "ଧାଡ଼ି",
}

STATES = {
    "Andaman and Nicobar Islands": "ଆଣ୍ଡାମାନ ଓ ନିକୋବର ଦ୍ୱୀପପୁଞ୍ଜ", "Andhra Pradesh": "ଆନ୍ଧ୍ର ପ୍ରଦେଶ",
    "Arunachal Pradesh": "ଅରୁଣାଚଳ ପ୍ରଦେଶ", "Assam": "ଆସାମ", "Bihar": "ବିହାର", "Chandigarh": "ଚଣ୍ଡୀଗଡ଼",
    "Chhattisgarh": "ଛତିଶଗଡ଼", "Dadra and Nagar Haveli and Daman and Diu": "ଦାଦ୍ରା ଓ ନଗର ହାଭେଲି ଏବଂ ଦମନ ଓ ଦିଉ",
    "Delhi": "ଦିଲ୍ଲୀ", "Goa": "ଗୋଆ", "Gujarat": "ଗୁଜରାଟ", "Haryana": "ହରିୟାଣା", "Himachal Pradesh": "ହିମାଚଳ ପ୍ରଦେଶ",
    "Jammu and Kashmir": "ଜମ୍ମୁ ଓ କାଶ୍ମୀର", "Jharkhand": "ଝାଡ଼ଖଣ୍ଡ", "Karnataka": "କର୍ଣ୍ଣାଟକ", "Kerala": "କେରଳ",
    "Ladakh": "ଲଦାଖ", "Lakshadweep": "ଲକ୍ଷଦ୍ୱୀପ", "Madhya Pradesh": "ମଧ୍ୟ ପ୍ରଦେଶ", "Maharashtra": "ମହାରାଷ୍ଟ୍ର",
    "Manipur": "ମଣିପୁର", "Meghalaya": "ମେଘାଳୟ", "Mizoram": "ମିଜୋରାମ", "Nagaland": "ନାଗାଲାଣ୍ଡ", "Odisha": "ଓଡ଼ିଶା",
    "Puducherry": "ପୁଦୁଚେରୀ", "Punjab": "ପଞ୍ଜାବ", "Rajasthan": "ରାଜସ୍ଥାନ", "Sikkim": "ସିକ୍କିମ",
    "Tamil Nadu": "ତାମିଲନାଡୁ", "Telangana": "ତେଲଙ୍ଗାନା", "Tripura": "ତ୍ରିପୁରା", "Uttar Pradesh": "ଉତ୍ତର ପ୍ରଦେଶ",
    "Uttarakhand": "ଉତ୍ତରାଖଣ୍ଡ", "West Bengal": "ପଶ୍ଚିମ ବଙ୍ଗ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_OR)))
W.update({
    "Interest": "ସୁଧ", "Other income": "ଅନ୍ୟ ଆୟ", "Business or profession": "ବ୍ୟବସାୟ ବା ବୃତ୍ତି", "Dividends": "ଡିଭିଡେଣ୍ଡ",
    "employer NPS": "ନିଯୁକ୍ତିଦାତାଙ୍କ NPS", "new regime": "ନୂଆ ବ୍ୟବସ୍ଥା", "old regime": "ପୁରୁଣା ବ୍ୟବସ୍ଥା", "advance and self-assessment tax": "ଅଗ୍ରିମ ଓ ସ୍ୱ-ମୂଲ୍ୟାଙ୍କନ ଟିକସ",
})
