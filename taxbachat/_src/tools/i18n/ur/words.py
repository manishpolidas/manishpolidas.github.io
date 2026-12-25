"""Urdu W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Urdu page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_UR = ["جنوری", "فروری", "مارچ", "اپریل", "مئی", "جون", "جولائی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "نیا", "old": "پرانا", " and surcharge": " اور سرچارج (surcharge)", "": "",
    "basic": "بنیادی تنخواہ", "the wage ceiling": "تنخواہ کی حد",
    "month": "مہینہ", "months": "مہینے", "Period": "مدت", "Row": "قطار",
}

STATES = {
    "Andaman and Nicobar Islands": "جزائر انڈمان و نکوبار", "Andhra Pradesh": "آندھرا پردیش",
    "Arunachal Pradesh": "اروناچل پردیش", "Assam": "آسام", "Bihar": "بہار", "Chandigarh": "چندی گڑھ",
    "Chhattisgarh": "چھتیس گڑھ", "Dadra and Nagar Haveli and Daman and Diu": "دادرا و نگر حویلی اور دمن و دیو",
    "Delhi": "دہلی", "Goa": "گوا", "Gujarat": "گجرات", "Haryana": "ہریانہ", "Himachal Pradesh": "ہماچل پردیش",
    "Jammu and Kashmir": "جموں و کشمیر", "Jharkhand": "جھارکھنڈ", "Karnataka": "کرناٹک", "Kerala": "کیرالہ",
    "Ladakh": "لداخ", "Lakshadweep": "لکشدیپ", "Madhya Pradesh": "مدھیہ پردیش", "Maharashtra": "مہاراشٹر",
    "Manipur": "منی پور", "Meghalaya": "میگھالیہ", "Mizoram": "میزورم", "Nagaland": "ناگالینڈ", "Odisha": "اوڈیشہ",
    "Puducherry": "پڈوچیری", "Punjab": "پنجاب", "Rajasthan": "راجستھان", "Sikkim": "سکم",
    "Tamil Nadu": "تمل ناڈو", "Telangana": "تلنگانہ", "Tripura": "تریپورہ", "Uttar Pradesh": "اتر پردیش",
    "Uttarakhand": "اتراکھنڈ", "West Bengal": "مغربی بنگال",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_UR)))
W.update({
    "Interest": "سود", "Other income": "دیگر آمدنی", "Business or profession": "کاروبار یا پیشہ", "Dividends": "ڈیویڈنڈ (منافع منقسمہ)",
    "employer NPS": "آجر کا NPS", "new regime": "نیا نظام", "old regime": "پرانا نظام", "advance and self-assessment tax": "پیشگی اور خود تشخیصی ٹیکس",
})
