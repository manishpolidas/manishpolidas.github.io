"""Kashmiri W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Kashmiri page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_KS = ["جنوری", "فروری", "مارٕچ", "اپریل", "مئی", "جوٗن", "جوٗلایی", "اگست", "ستمبر", "اکتوبر", "نومبر", "دسمبر"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "نۆو", "old": "پرون", " and surcharge": " تہٕ سرچارج (surcharge)", "": "",
    "basic": "بُنیٲدی تنخواہ (basic pay)", "the wage ceiling": "ویج سیلِنگ",
    "month": "رٮ۪تھ", "months": "رٮ۪تھ", "Period": "مُدت", "Row": "قطار",
}

STATES = {
    "Andaman and Nicobar Islands": "انڈمان تہٕ نِکوبار جزیرٕ", "Andhra Pradesh": "آندھرا پردیش",
    "Arunachal Pradesh": "اروناچل پردیش", "Assam": "آسام", "Bihar": "بِہار", "Chandigarh": "چنڈی گڑھ",
    "Chhattisgarh": "چھتیس گڑھ", "Dadra and Nagar Haveli and Daman and Diu": "دادرا تہٕ نگر حویلی تہٕ دمن تہٕ دیو",
    "Delhi": "دِلّی", "Goa": "گوا", "Gujarat": "گُجرات", "Haryana": "ہریانہ", "Himachal Pradesh": "ہِماچل پردیش",
    "Jammu and Kashmir": "جموٗں تہٕ کٔشیر", "Jharkhand": "جھارکھنڈ", "Karnataka": "کرناٹک", "Kerala": "کیرالہ",
    "Ladakh": "لداخ", "Lakshadweep": "لکشدیپ", "Madhya Pradesh": "مدھیہ پردیش", "Maharashtra": "مہاراشٹر",
    "Manipur": "منی پور", "Meghalaya": "میگھالیہ", "Mizoram": "میزورم", "Nagaland": "ناگالینڈ", "Odisha": "اوڈیشہ",
    "Puducherry": "پُڈوچیری", "Punjab": "پنجاب", "Rajasthan": "راجستھان", "Sikkim": "سِکم",
    "Tamil Nadu": "تمل ناڈو", "Telangana": "تلنگانہ", "Tripura": "تریپورہ", "Uttar Pradesh": "اُتر پردیش",
    "Uttarakhand": "اُتراکھنڈ", "West Bengal": "مغربی بنگال",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_KS)))
W.update({
    "Interest": "سوٗد", "Other income": "باقی آمدنی", "Business or profession": "کاروبار یا پیشہٕ", "Dividends": "ڈِوِڈینڈ",
    "employer NPS": "آجِر سُنٛد NPS", "new regime": "نۆو نظام", "old regime": "پرون نظام", "advance and self-assessment tax": "اؠڈوانس تہٕ سیلف اسیسمنٹ ٹیکس",
})
