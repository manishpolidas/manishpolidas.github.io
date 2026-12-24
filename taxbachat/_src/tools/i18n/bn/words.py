"""Bengali W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Bengali page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_BN = ["জানুয়ারি", "ফেব্রুয়ারি", "মার্চ", "এপ্রিল", "মে", "জুন", "জুলাই", "আগস্ট", "সেপ্টেম্বর", "অক্টোবর", "নভেম্বর", "ডিসেম্বর"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "নতুন", "old": "পুরনো", " and surcharge": " আর সারচার্জ (surcharge)", "": "",
    "basic": "মূল বেতন", "the wage ceiling": "বেতনের সীমা",
    "month": "মাস", "months": "মাস", "Period": "সময়কাল", "Row": "সারি",
}

STATES = {
    "Andaman and Nicobar Islands": "আন্দামান ও নিকোবর দ্বীপপুঞ্জ", "Andhra Pradesh": "অন্ধ্রপ্রদেশ",
    "Arunachal Pradesh": "অরুণাচল প্রদেশ", "Assam": "অসম", "Bihar": "বিহার", "Chandigarh": "চণ্ডীগড়",
    "Chhattisgarh": "ছত্তিশগড়", "Dadra and Nagar Haveli and Daman and Diu": "দাদরা ও নগর হাভেলি এবং দমন ও দিউ",
    "Delhi": "দিল্লি", "Goa": "গোয়া", "Gujarat": "গুজরাট", "Haryana": "হরিয়ানা", "Himachal Pradesh": "হিমাচল প্রদেশ",
    "Jammu and Kashmir": "জম্মু ও কাশ্মীর", "Jharkhand": "ঝাড়খণ্ড", "Karnataka": "কর্ণাটক", "Kerala": "কেরল",
    "Ladakh": "লাদাখ", "Lakshadweep": "লাক্ষাদ্বীপ", "Madhya Pradesh": "মধ্যপ্রদেশ", "Maharashtra": "মহারাষ্ট্র",
    "Manipur": "মণিপুর", "Meghalaya": "মেঘালয়", "Mizoram": "মিজোরাম", "Nagaland": "নাগাল্যান্ড", "Odisha": "ওড়িশা",
    "Puducherry": "পুদুচেরি", "Punjab": "পাঞ্জাব", "Rajasthan": "রাজস্থান", "Sikkim": "সিকিম",
    "Tamil Nadu": "তামিলনাড়ু", "Telangana": "তেলেঙ্গানা", "Tripura": "ত্রিপুরা", "Uttar Pradesh": "উত্তরপ্রদেশ",
    "Uttarakhand": "উত্তরাখণ্ড", "West Bengal": "পশ্চিমবঙ্গ",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_BN)))
W.update({
    "Interest": "সুদ", "Other income": "অন্য আয়", "Business or profession": "ব্যবসা বা পেশা", "Dividends": "ডিভিডেন্ড",
    "employer NPS": "নিয়োগকর্তার NPS", "new regime": "নতুন ব্যবস্থা", "old regime": "পুরনো ব্যবস্থা", "advance and self-assessment tax": "অগ্রিম আর সেলফ-অ্যাসেসমেন্ট কর",
})
