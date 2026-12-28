"""Urdu page hi/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "پرانے نظام میں "

PAGE = dict(
    name="ہوم لون (home loan) ٹیکس کیلکولیٹر",
    title=f"ہوم لون ٹیکس کیلکولیٹر: سود، اصل رقم، 80EE، 80EEA، اردو میں، {Y} | {C.SITE_NAME}",
    desc="قرض دہندہ کے سرٹیفکیٹ سے سود اور اصل رقم درج کریں: ہوم لون سے دونوں نظاموں میں کتنا ٹیکس بچتا ہے، اپنے یا کرائے کے گھر پر، اکیلے یا شریک مالک کے ساتھ۔",
    blurb="ہوم لون سے دونوں نظاموں میں کتنا ٹیکس بچتا ہے: سود، اصل رقم، کرائے کا گھر، مشترکہ قرض۔",
    h1="ہوم لون (home loan) ٹیکس کیلکولیٹر",
    lede="اپنے قرض دہندہ کے سرٹیفکیٹ سے اس سال کا سود اور اصل رقم درج کریں، اور دیکھیں کہ آپ کا ہوم لون ہر نظام میں کتنا ٹیکس بچاتا ہے، "
         "اپنی رہائش کے گھر کے لیے یا کرائے پر دیے گھر کے لیے، اکیلے یا کسی شریک مالک کے ساتھ۔",
    small="مان کر چلا گیا ہے کہ ایک گھر اور ایک قرض ہے، آپ 60 سے کم عمر کے مقیم ہیں جب تک آپ عمر درج نہ کریں، اور مکان سے کوئی دوسری آمدنی نہیں ہے۔ " + SHORT,
    secs=[("یہ کیسے کام کرتا ہے", [
        "اپنی رہائش کا گھر: پرانے نظام میں سال میں ₹2 لاکھ تک کا سود آپ کی آمدنی سے مکان کی جائیداد کے نقصان کے طور پر گھٹتا ہے۔ قرض مرمت کے لیے ہو، "
        "یا گھر قرض والے سال کے آخر سے پانچ سال بعد مکمل ہوا ہو، تو حد ₹30,000 ہے۔ نئے نظام میں کچھ نہیں ملتا۔",
        "کرائے پر دیا گھر: کرایہ منہا پراپرٹی ٹیکس، منہا 30%، منہا پورا سود۔ دونوں نظاموں میں سود کرائے سے پورا گھٹتا ہے۔ نقصان بچے تو پرانا "
        "نظام اس کا ₹2 لاکھ تک تنخواہ سے گھٹاتا ہے اور باقی 8 سال آگے لے جاتا ہے؛ نیا نظام اسے نہیں گنتا۔",
        "اصل رقم اور اسٹامپ ڈیوٹی: پرانے نظام میں 80C میں، آپ کے EPF، PPF اور بیمے کے ساتھ اسی ₹1.5 لاکھ کے اندر۔ یہ کیلکولیٹر اصل رقم گھر مکمل ہونے کے سال سے گنتا ہے۔",
        "قبضے سے پہلے کا سود: گھر مکمل ہونے والے سال سے پانچ برابر حصوں میں گھٹتا ہے۔ اپنی رہائش کے گھر کے لیے یہ اسی ₹2 لاکھ کی حد میں ہے۔",
        "مشترکہ قرض: ہر شریک مالک جو شریک قرض دار بھی ہے، سود اور اصل رقم کا اپنا حصہ کلیم کرتا ہے، اپنی ₹2 لاکھ اور ₹1.5 لاکھ کی حدوں کے ساتھ۔"]),
          ("قانون اب کہاں ہے", [
        "سود: 1961 کے ایکٹ کی دفعہ 24(b) اب انکم ٹیکس ایکٹ، 2025 کی دفعہ 22 ہے۔ نقصان کی ایڈجسٹمنٹ اور آگے لے جانا: دفعہ 109 اور 110۔",
        "نیا نظام: دفعہ 202 (پرانی 115BAC) اپنی رہائش کے گھر کا سود اور مکان کی جائیداد کا نقصان نہیں گنتی۔",
        "اصل رقم اور اسٹامپ ڈیوٹی: 80C اب دفعہ 123 ہے۔ 80EE اور 80EEA اب دفعہ 130 اور 131 ہیں، پہلے والی تاریخوں اور حدوں کے ساتھ۔"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        "، کیونکہ قرض مرمت کے لیے ہے یا گھر قرض والے سال کے پانچ سال سے زیادہ بعد مکمل ہوا",
    ", after 80EE or 80EEA": "، 80EE یا 80EEA کے بعد", ", inside the same cap": "، اسی حد کے اندر",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "آپ کا ہوم لون", "The home": "گھر",
    "I live in it, or it’s empty": "میں اس میں رہتا ہوں، یا یہ خالی ہے", "It’s let out": "یہ کرائے پر دیا ہے",
    "Interest this year": "اس سال کا سود",
    "From your lender’s certificate, for the whole loan": "قرض دہندہ کے سرٹیفکیٹ سے، پورے قرض کا",
    "Principal repaid this year": "اس سال ادا کی گئی اصل رقم",
    "Your share of the loan and home, %": "قرض اور گھر میں آپ کا حصہ، %",
    "For a joint loan with a co-owner; blank for 100%": "شریک مالک کے ساتھ مشترکہ قرض کے لیے؛ 100% کے لیے خالی چھوڑیں",
    "Rent you receive a year": "سال میں ملنے والا کرایہ", "Your whole home’s rent": "پورے گھر کا کرایہ",
    "Property tax you pay a year": "سال میں ادا کیا پراپرٹی ٹیکس",
    "The loan was to": "قرض کس لیے لیا", "Buy or build": "خریدنے یا بنانے کے لیے", "Repair or renovate": "مرمت یا تزئین کے لیے",
    "Bought under construction, first-home deductions, stamp duty": "زیرِ تعمیر خریداری، پہلے گھر کی کٹوتیاں، اسٹامپ ڈیوٹی",
    "When you got possession": "قبضہ کب ملا", "Or when building was completed": "یا تعمیر کب مکمل ہوئی",
    "Before April 2022, or none": "اپریل 2022 سے پہلے، یا کوئی نہیں", "2026-27, this year": "2026-27، یہ سال",
    "Not finished yet": "ابھی مکمل نہیں ہوا",
    "Interest paid before that year, in total": "اس سال سے پہلے ادا کیا سود، کل",
    "Before possession; it comes off in five parts": "قبضے سے پہلے کا؛ یہ پانچ حصوں میں گھٹتا ہے",
    "Finished more than five years after the year you borrowed": "قرض والے سال کے پانچ سال سے زیادہ بعد مکمل ہوا",
    "The limit for a home you live in drops to ₹30,000": "اپنی رہائش کے گھر کی حد گھٹ کر ₹30,000 ہو جاتی ہے",
    "Extra deduction for a first home": "پہلے گھر کے لیے اضافی کٹوتی",
    "Only if the loan and home meet its conditions": "صرف تب جب قرض اور گھر اس کی شرطیں پوری کریں",
    "No, or not sure": "نہیں، یا یقین نہیں",
    "80EE: loan sanctioned in 2016-17": "80EE: قرض 2016-17 میں منظور ہوا",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: قرض اپریل 2019 سے مارچ 2022 کے درمیان منظور ہوا",
    "Stamp duty and registration paid this year": "اس سال ادا کی گئی اسٹامپ ڈیوٹی اور رجسٹریشن",
    "For 80C, in the year you bought": "80C کے لیے، خریداری والے سال میں",
    "Tax-free HRA you claim": "آپ کا کلیم کیا ہوا ٹیکس سے مستثنیٰ HRA",
    "Old regime only; work it out with the HRA calculator": "صرف پرانا نظام؛ HRA کیلکولیٹر سے نکالیں",
    "Interest and the like": "سود وغیرہ", "Your other old-regime deductions": "پرانے نظام کی آپ کی دیگر کٹوتیاں",
    "Your own EPF a year": "سال میں آپ کا اپنا EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "یہ اصل رقم کے ساتھ 80C کی ₹1.5 لاکھ کی حد میں شریک ہے",
    "Other 80C: PPF, ELSS, insurance, school fees": "دیگر 80C: PPF، ELSS، بیمہ، اسکول فیس",
    "Other deductions: 80D, NPS and the like": "دیگر کٹوتیاں: 80D، NPS وغیرہ",
    "Prepay the loan or not?": "قرض پہلے چکائیں یا نہیں؟",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "آپ کا حصہ 0% سے زیادہ اور زیادہ سے زیادہ 100% ہونا چاہیے۔",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "اپنے قرض دہندہ کے سرٹیفکیٹ سے اس سال ادا کیا سود اور اصل رقم درج کریں۔",
    "The property tax is more than the rent. Check the two figures.": "پراپرٹی ٹیکس کرائے سے زیادہ ہے۔ دونوں اعداد جانچیں۔",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "گھر مکمل ہونے تک گھٹانے کو کچھ نہیں: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "گھر مکمل ہونے تک گھٹانے کو کچھ نہیں: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "قبضے سے پہلے ادا کیا سود گھر مکمل ہونے والے سال سے پانچ برابر حصوں میں گھٹتا ہے، اور یہ کیلکولیٹر 80C کے لیے اصل رقم بھی تبھی سے گنتا ہے۔",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "اس سے کتنا ٹیکس بچتا ہے اور کون سا نظام سستا ہے، یہ دیکھنے کے لیے اپنی تنخواہ یا دیگر آمدنی درج کریں۔",
    "Keep every interest certificate.": "سود کا ہر سرٹیفکیٹ سنبھال کر رکھیں۔",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "گھر مکمل ہونے والے سال سے پہلے کے 31 مارچ تک ادا کیا سود جوڑیں؛ اس سال سے پانچ سال تک ہر سال اس کا پانچواں حصہ گھٹتا ہے۔",
    "The new regime can’t use the loss.": "نیا نظام نقصان کا استعمال نہیں کر سکتا۔",
    "The new regime is still cheaper.": "نیا نظام پھر بھی سستا ہے۔",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "آپ HRA بھی کلیم کرتے ہیں: یہ تبھی چلتا ہے جب آپ کرائے کے گھر میں رہتے ہوں، جیسے اس لیے کہ آپ کا اپنا گھر دوسرے شہر میں ہے یا ابھی بن رہا ہے۔",
    "Your share of the interest": "سود میں آپ کا حصہ", "Rent after property tax": "پراپرٹی ٹیکس کے بعد کرایہ",
    "Less 30% for repairs": "منہا: مرمت کے لیے 30%", "Interest deducted, old regime": "گھٹایا گیا سود، پرانا نظام",
    "Interest above the limit": "حد سے اوپر کا سود", "Principal and stamp duty in 80C": "80C میں اصل رقم اور اسٹامپ ڈیوٹی",
    "Income or loss from the house": "مکان سے آمدنی یا نقصان", "Loss carried forward, old regime": "آگے لے جایا گیا نقصان، پرانا نظام",
    "Loss lost in the new regime": "نئے نظام میں ضائع ہونے والا نقصان", "Old regime tax": "پرانے نظام کا ٹیکس",
    "Your co-owner’s share: interest": "شریک مالک کا حصہ: سود", "Your co-owner’s share: principal": "شریک مالک کا حصہ: اصل رقم",
    "Your share": "آپ کا حصہ", "Rent less property tax": "کرایہ منہا پراپرٹی ٹیکس",
    "Less 30% standard deduction": "منہا: 30% معیاری کٹوتی", "Whatever you spend on repairs": "مرمت پر آپ جو بھی خرچ کریں",
    "Less interest": "منہا: سود", "In full, in both regimes": "پورا، دونوں نظاموں میں", "Interest": "سود",
    "Pre-construction interest": "تعمیر سے پہلے کا سود", "Income from the house": "مکان سے آمدنی",
    "Loss from the house, old regime": "مکان سے نقصان، پرانا نظام", "Negative is a loss": "منفی کا مطلب نقصان",
    "Set off against other income, old regime": "دیگر آمدنی سے ایڈجسٹ، پرانا نظام",
    "Carried forward, old regime": "آگے لے جایا گیا، پرانا نظام",
    "Against house income for up to 8 years": "مکان کی آمدنی کے مقابل 8 سال تک",
    "80C room left": "80C میں باقی جگہ", "Principal and stamp duty used": "استعمال ہوئی اصل رقم اور اسٹامپ ڈیوٹی",
    "Old regime tax without the loan": "قرض کے بغیر پرانے نظام کا ٹیکس",
    "New regime tax without the loan": "قرض کے بغیر نئے نظام کا ٹیکس", "New regime tax with it": "اس کے ساتھ نئے نظام کا ٹیکس",
    "Interest comes off the rent; a loss isn’t set off": "سود کرائے سے گھٹتا ہے؛ نقصان ایڈجسٹ نہیں ہوتا",
    "Nothing for a home you live in": "اپنی رہائش کے گھر کے لیے کچھ نہیں", "Saved": "بچت",
    "Cheaper regime without the loan minus cheaper regime with it": "قرض کے بغیر سستے نظام کا ٹیکس منہا قرض کے ساتھ سستے نظام کا ٹیکس",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "پرانا نظام اپنی رہائش کے گھر کا سود، اصل رقم اور اسٹامپ ڈیوٹی، اور 80EE یا 80EEA گنتا ہے؛ نیا نظام صرف کرائے پر دیے گھر کا سود، اس کے کرائے کے مقابل، گنتا ہے۔",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "پرانا نظام لینے کے لیے ریٹرن آخری تاریخ تک بھرنا ضروری ہے، جو زیادہ تر تنخواہ داروں کے لیے 31 جولائی ہے۔",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE کے لیے قرض 1 اپریل 2016 سے 31 مارچ 2017 کے درمیان منظور ہوا ہو، ₹35 لاکھ تک کا، ₹50 لاکھ تک کے گھر کے لیے، اور تب آپ کے پاس کوئی دوسرا گھر نہ ہو۔",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA کے لیے قرض 1 اپریل 2019 سے 31 مارچ 2022 کے درمیان منظور ہوا ہو، ₹45 لاکھ تک کی اسٹامپ ڈیوٹی ویلیو والے گھر کے لیے، تب کوئی دوسرا گھر نہ ہو، اور 80EE میں کوئی کلیم نہ کیا ہو۔",
    "Interest deducted": "گھٹایا گیا سود", "Principal in 80C": "80C میں اصل رقم", "80EE or 80EEA": "80EE یا 80EEA",
    "Saved by the loan": "قرض سے بچت", "Loss not used": "استعمال نہ ہوا نقصان", "Principal": "اصل رقم",
    "Tax without the loan": "قرض کے بغیر ٹیکس", "Tax with the loan": "قرض کے ساتھ ٹیکس",
    "My home isn’t finished yet, so nothing is deductible this year.": "میرا گھر ابھی مکمل نہیں ہوا، اس لیے اس سال کچھ گھٹایا نہیں جا سکتا۔",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "آپ <em>$1</em> گھٹا سکتے ہیں"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "آپ $1 گھٹا سکتے ہیں"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "آپ کا ہوم لون اس سال <em>$1</em> ٹیکس بچاتا ہے"),
    (r"^Your home loan saves " + A + r" in tax this year$", "آپ کا ہوم لون اس سال $1 ٹیکس بچاتا ہے"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "پرانا نظام: $1 (قرض کے بغیر سے $2 کم)۔ نیا نظام: $3 ($4 کم)۔ $5 نظام $6 سستا ہے۔"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "پرانا نظام: $1 (قرض کے بغیر سے $2 کم)۔ نیا نظام: $3 ($4 کم)۔ $5 نظام سستا ہے۔"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "پرانا نظام: $1 (قرض کے بغیر سے $2 کم)۔ نیا نظام: $3، جس میں اپنی رہائش کے گھر پر کچھ نہیں ملتا۔ $4 نظام $5 سستا ہے۔"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "پرانا نظام: $1 (قرض کے بغیر سے $2 کم)۔ نیا نظام: $3، جس میں اپنی رہائش کے گھر پر کچھ نہیں ملتا۔ $4 نظام سستا ہے۔"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 کے سود پر کوئی کٹوتی نہیں ملتی۔"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "اپنی رہائش کے گھر کے لیے سال میں $1 کی حد ہے$2$3۔ گھر کرائے پر دیا ہوتا تو سارا سود کرائے کے مقابل گنا جاتا۔"),
    (r"^" + A + r" of the loss carries forward\.$", "$1 کا نقصان آگے جاتا ہے۔"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "مکان کی جائیداد کے نقصان کا صرف ₹2 لاکھ اس سال آپ کی دیگر آمدنی سے گھٹتا ہے؛ باقی اگلے 8 سال میں مکان کی جائیداد کی آمدنی سے ایڈجسٹ ہو سکتا ہے۔ "
     "نئے نظام میں $1 کا پورا نقصان ضائع جاتا ہے۔"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "مکان سے آپ کا $1 کا نقصان نئے نظام میں آپ کی تنخواہ یا دیگر آمدنی نہیں گھٹا سکتا، اور آگے بھی نہیں لے جایا جا سکتا۔ پرانے نظام میں یہ پورا اسی سال گھٹتا ہے۔"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "نئے نظام میں اپنی رہائش کے گھر سے کچھ نہیں ملتا، پھر بھی قرض کے ساتھ بھی پرانے نظام میں $1 زیادہ ٹیکس لگتا ہے۔ "
     "سود اور اصل رقم تبھی مدد کرتے ہیں جب پرانے نظام کی آپ کی کٹوتیاں اس سے زیادہ ہوں۔"),
    (r"^Pre-construction interest, part (\d) of 5$", "تعمیر سے پہلے کا سود، 5 میں سے حصہ $1"),
    (r"^(80EEA?) on interest above the limit$", "حد سے اوپر کے سود پر $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "سود $2 اور اصل رقم $3 کا $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "اپنی رہائش کے گھر کے لیے $1 تک محدود، صرف پرانا نظام"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5، 5 میں سے حصہ $2$3"),
    (r"^Up to " + _RS + r" a year$", "سال میں $1 تک"),
    (r"^Interest above the limit, up to " + A + r"$", "حد سے اوپر کا سود، $1 تک"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 منہا EPF $2 اور دیگر 80C $3"),
    (r"^" + A + r" paid$", "$1 ادا کیا"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "ہر شریک مالک جو قرض دار بھی ہے اور اپنے پیسے سے ادا کرتا ہے، اپنے ریٹرن میں اپنا حصہ کلیم کرتا ہے، اپنی $1 اور $2 کی حدوں کے ساتھ۔"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "میرا ہوم لون اس سال میرا $1 ٹیکس بچاتا ہے۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA، EPF، 80C؛ دیگر آمدنی اور عمر بھی",
    "Joint loan, or a loan for repairs":
        "مشترکہ قرض، یا مرمت کے لیے قرض",
    "Can lower what you can claim":
        "آپ جتنا گھٹا سکتے ہیں، وہ اس سے کم ہو سکتا ہے",
})
