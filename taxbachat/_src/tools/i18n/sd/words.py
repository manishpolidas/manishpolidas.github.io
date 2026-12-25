"""Sindhi W: fragments a P regex captures inside a sentence ("new", a month, a state), and the month and state names.
Shared by every Sindhi page; a calculator's own fragments are in calc/<slug>.py."""
from tools.i18n.rx import MONTHS

MONTHS_SD = ["جنوري", "فيبروري", "مارچ", "اپريل", "مئي", "جون", "جولاءِ", "آگسٽ", "سيپٽمبر", "آڪٽوبر", "نومبر", "ڊسمبر"]

# Pieces that appear inside a sentence: a captured "new" or "old", and the like.
W = {
    "new": "نئين", "old": "پراڻي", " and surcharge": " ۽ سرچارج (surcharge)", "": "",
    "basic": "بنيادي پگهار", "the wage ceiling": "اجرت جي حد",
    "month": "مهينو", "months": "مهينا", "Period": "عرصو", "Row": "قطار",
}

STATES = {
    "Andaman and Nicobar Islands": "انڊمان ۽ نڪوبار ٻيٽ", "Andhra Pradesh": "آنڌرا پرديش",
    "Arunachal Pradesh": "اروناچل پرديش", "Assam": "آسام", "Bihar": "بهار", "Chandigarh": "چنڊي ڳڙهه",
    "Chhattisgarh": "ڇتيس ڳڙهه", "Dadra and Nagar Haveli and Daman and Diu": "دادرا ۽ نگر حويلي ۽ دمن ۽ ديو",
    "Delhi": "دهلي", "Goa": "گوا", "Gujarat": "گجرات", "Haryana": "هريانا", "Himachal Pradesh": "هماچل پرديش",
    "Jammu and Kashmir": "جمون ۽ ڪشمير", "Jharkhand": "جهارکنڊ", "Karnataka": "ڪرناٽڪ", "Kerala": "ڪيرالا",
    "Ladakh": "لداخ", "Lakshadweep": "لکشديپ", "Madhya Pradesh": "مڌيه پرديش", "Maharashtra": "مهاراشٽر",
    "Manipur": "منيپور", "Meghalaya": "ميگهاليه", "Mizoram": "ميزورم", "Nagaland": "ناگالينڊ", "Odisha": "اوڊيشا",
    "Puducherry": "پڊوچيري", "Punjab": "پنجاب", "Rajasthan": "راجستان", "Sikkim": "سڪم",
    "Tamil Nadu": "تامل ناڊو", "Telangana": "تلنگانا", "Tripura": "تريپورا", "Uttar Pradesh": "اتر پرديش",
    "Uttarakhand": "اتراکنڊ", "West Bengal": "اولهه بنگال",
}
W.update(STATES)
W.update(dict(zip(MONTHS, MONTHS_SD)))
W.update({
    "Interest": "وياج", "Other income": "ٻي آمدني", "Business or profession": "ڪاروبار يا پيشو", "Dividends": "ڊيويڊنڊ",
    "employer NPS": "آجر جو NPS", "new regime": "نئون نظام", "old regime": "پراڻو نظام", "advance and self-assessment tax": "اڳواٽ ۽ سيلف اسيسمينٽ ٽيڪس",
})
