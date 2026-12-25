"""Assamese W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Assamese page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_AS = ["জানুৱাৰী", "ফেব্ৰুৱাৰী", "মাৰ্চ", "এপ্ৰিল", "মে", "জুন", "জুলাই", "আগষ্ট", "ছেপ্তেম্বৰ", "অক্টোবৰ", "নৱেম্বৰ", "ডিচেম্বৰ"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "নতুন", "old": "পুৰণি", " and surcharge": " আৰু অধিভাৰ (surcharge)", "": "",
    "basic": "মূল দৰমহা", "the wage ceiling": "মজুৰিৰ ঊৰ্ধ্বসীমা",
    "month": "মাহ", "months": "মাহ", "Period": "সময়সীমা", "Row": "শাৰী",
}

STATES = {
    "Andaman and Nicobar Islands": "আন্দামান আৰু নিকোবৰ দ্বীপপুঞ্জ", "Andhra Pradesh": "অন্ধ্ৰপ্ৰদেশ",
    "Arunachal Pradesh": "অৰুণাচল প্ৰদেশ", "Assam": "অসম", "Bihar": "বিহাৰ", "Chandigarh": "চণ্ডীগড়",
    "Chhattisgarh": "ছত্তীশগড়", "Dadra and Nagar Haveli and Daman and Diu": "দাদৰা আৰু নগৰ হাভেলী আৰু দমন আৰু দিউ",
    "Delhi": "দিল্লী", "Goa": "গোৱা", "Gujarat": "গুজৰাট", "Haryana": "হাৰিয়ানা", "Himachal Pradesh": "হিমাচল প্ৰদেশ",
    "Jammu and Kashmir": "জম্মু আৰু কাশ্মীৰ", "Jharkhand": "ঝাৰখণ্ড", "Karnataka": "কৰ্ণাটক", "Kerala": "কেৰেলা",
    "Ladakh": "লাডাখ", "Lakshadweep": "লাক্ষাদ্বীপ", "Madhya Pradesh": "মধ্যপ্ৰদেশ", "Maharashtra": "মহাৰাষ্ট্ৰ",
    "Manipur": "মণিপুৰ", "Meghalaya": "মেঘালয়", "Mizoram": "মিজোৰাম", "Nagaland": "নাগালেণ্ড", "Odisha": "ওড়িশা",
    "Puducherry": "পুডুচেৰী", "Punjab": "পঞ্জাব", "Rajasthan": "ৰাজস্থান", "Sikkim": "ছিক্কিম",
    "Tamil Nadu": "তামিলনাডু", "Telangana": "তেলেংগানা", "Tripura": "ত্ৰিপুৰা", "Uttar Pradesh": "উত্তৰ প্ৰদেশ",
    "Uttarakhand": "উত্তৰাখণ্ড", "West Bengal": "পশ্চিমবংগ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_AS)))
W.update({
    "Interest": "সুত", "Other income": "অন্যান্য আয়", "Business or profession": "ব্যৱসায় বা বৃত্তি", "Dividends": "লাভাংশ",
    "employer NPS": "নিয়োগকৰ্তাৰ NPS", "new regime": "নতুন ব্যৱস্থা", "old regime": "পুৰণি ব্যৱস্থা", "advance and self-assessment tax": "অগ্ৰিম আৰু স্ব-মূল্যায়ন কৰ",
})
