"""Kashmiri page ks/home-loan-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/allowances.py (the form), static/t/allow-home.js with t/allow-common.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, RS as _RS

Y = C.TAX_YEAR
_HL = "پرٲنِس نظامس منٛز "

PAGE = dict(
    name="گرٕ قرضہٕ (home loan) ٹیکس کیلکولیٹر",
    title=f"گرٕ قرضہٕ ٹیکس کیلکولیٹر: سوٗد، اصل، 80EE، 80EEA، کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="قرضہٕ دِنہٕ وٲلِس ہٕنٛزِ سند (certificate) پؠٹھٕ سوٗد تہٕ اصل درج کٔرِو: گرٕ قرضہٕ چھُ دۄشوٕنی نظامن منٛز کوٗتاہ ٹیکس بچاوان، پنٕنِس یا کرایہٕ پؠٹھ دِتمتِس گرس پؠٹھ، کُنُے یا شریک مالکس سٟتۍ۔",
    blurb="گرٕ قرضہٕ سٟتۍ دۄشوٕنی نظامن منٛز کوٗتاہ ٹیکس بچان چھُ: سوٗد، اصل، کرایہٕ گرٕ، مُشترکہ قرضہٕ۔",
    h1="گرٕ قرضہٕ (home loan) ٹیکس کیلکولیٹر",
    lede="پنٕنِس قرضہٕ دِنہٕ وٲلِس ہٕنٛزِ سند پؠٹھٕ یِمہِ ؤرِیُک سوٗد تہٕ اصل درج کٔرِو، تہٕ ؤچھِو تُہُنٛد گرٕ قرضہٕ پرٛتھ نظامس منٛز کوٗتاہ ٹیکس بچاوان چھُ، پنٕنِس رہنہٕ گرٕ خٲطرٕ یا کرایہٕ پؠٹھ دِتمتِس گرٕ خٲطرٕ، کُنُے یا کُنہِ شریک مالکس سٟتۍ۔",
    small="یہِ چھُ مانان زِ اَکھ گرٕ تہٕ اَکھ قرضہٕ چھُ، توٚہۍ چھِو 60 کھوتہٕ کم عمرِ ہٕنٛدۍ رہائشی یَتھ تام توٚہۍ عمر درج کٔرِو نہٕ، تہٕ گرٕ پؠٹھٕ چھُنہٕ کانٛہہ باقی آمدنی۔ " + SHORT,
    secs=[("یہِ کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "پنُن رہنہٕ گرٕ: پرٲنِس نظامس منٛز چھُ ؤرِیس ₹2 لَچھ تام سوٗد تُہٕنٛزِ آمدنی منٛزٕ گرٕ جایدادِ ہٕنٛدِس نُقصانس بٔنِتھ کم گژھان۔ اگر قرضہٕ مرمتہِ خٲطرٕ آسہِ، یا گرٕ قرضہٕ ہیٚنہٕ وٲلِس ؤرِیہِ ہٕنٛدِ آخرٕ پؠٹھٕ پانٛژن ؤرِیَن پتہٕ تیار گوٚمُت آسہِ، تیٚلہِ چھےٚ حد ₹30,000۔ نٔوِس نظامس منٛز چھُنہٕ کیہہ مِلان۔",
        "کرایہٕ پؠٹھ دِتمُت گرٕ: کرایہٕ منٛزٕ پراپرٹی ٹیکس کم، 30% کم، پوٗرٕ سوٗد کم۔ دۄشوٕنی نظامن منٛز چھُ سوٗد کرایہٕ منٛزٕ پوٗرٕ کم گژھان۔ نُقصان بچہِ تیٚلہِ چھُ پرون نظام امیُک ₹2 لَچھ تام تنخواہِ منٛزٕ کم کران تہٕ باقی 8 ؤری برونٛہہ نِوان؛ نۆو نظام چھُ نہٕ امہِ گٔنٛزران۔",
        "اصل تہٕ سٹامپ ڈیوٹی: پرٲنِس نظامس منٛز 80C منٛز، تُہٕنٛدِس EPF، PPF تہٕ بیمس سٟتۍ تَمی ₹1.5 لَچھ حدِ اَندر۔ یہِ کیلکولیٹر چھُ اصل گرٕ تیار گژھنہٕ وٲلِس ؤرِیہِ پؠٹھٕ گٔنٛزران۔",
        "قبضہٕ برونٛہہ ہُنٛد سوٗد: گرٕ تیار گژھنہٕ وٲلِس ؤرِیہِ پؠٹھٕ پانٛژن برابر حصن منٛز کم گژھان۔ پنٕنِس رہنہٕ گرٕ خٲطرٕ چھُ یہِ تَمی ₹2 لَچھ حدِ منٛز۔",
        "مُشترکہ قرضہٕ: پرٛتھ شریک مالِک یُس شریک قرضدار تہِ چھُ، چھُ سوٗد تہٕ اصلُک پنُن حصہٕ کلیم کران، پنٕنٮ۪ن ₹2 لَچھ تہٕ ₹1.5 لَچھ حدن سٟتۍ۔"]),
          ("قانون وۄنۍ کتہِ چھُ", [
        "سوٗد: 1961 کِس ایکٹُک سیکشن 24(b) چھُ وۄنۍ انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 22۔ نُقصانُک سیٹ آف تہٕ برونٛہہ نیُن: سیکشن 109 تہٕ 110۔",
        "نۆو نظام: سیکشن 202 (پرون 115BAC) چھُ نہٕ پنٕنِس رہنہٕ گرٕچ سوٗد تہٕ گرٕ جایدادِ ہُنٛد نُقصان گٔنٛزران۔",
        "اصل تہٕ سٹامپ ڈیوٹی: 80C چھُ وۄنۍ سیکشن 123۔ 80EE تہٕ 80EEA چھِ وۄنۍ سیکشن 130 تہٕ 131، برونٛہِمٮ۪ن تٲریخن تہٕ حدن سٟتۍ۔"])])

W = {
    # home loan
    " because the loan is for repairs or the home was finished more than five years after the year you borrowed":
        " کیازِ قرضہٕ چھُ مرمتہِ خٲطرٕ یا گرٕ گوٚو قرضہٕ ہیٚنہٕ وٲلِس ؤرِیہِ پتہٕ پانٛژن ؤرِیَن کھوتہٕ زیادٕ پتہٕ تیار",
    ", after 80EE or 80EEA": "، 80EE یا 80EEA پتہٕ", ", inside the same cap": "، تَتھی حدِ اَندر",
}

E = {
    # home-loan-tax-calculator: the form (tools/allowances.py)
    "Your home loan": "تُہُنٛد گرٕ قرضہٕ", "The home": "گرٕ",
    "I live in it, or it’s empty": "بہٕ چھُس اَتھ منٛز روزان، یا چھُ خٲلی", "It’s let out": "یہِ چھُ کرایہٕ پؠٹھ دِتمُت",
    "Interest this year": "یِمہِ ؤرِیہِ سوٗد",
    "From your lender’s certificate, for the whole loan": "قرضہٕ دِنہٕ وٲلِس ہٕنٛزِ سند پؠٹھٕ، پوٚرٕ قرضہٕ خٲطرٕ",
    "Principal repaid this year": "یِمہِ ؤرِیہِ واپس کوٚرمُت اصل",
    "Your share of the loan and home, %": "قرضہٕ تہٕ گرس منٛز تُہُنٛد حصہٕ، %",
    "For a joint loan with a co-owner; blank for 100%": "شریک مالکس سٟتۍ مُشترکہ قرضہٕ خٲطرٕ؛ 100% خٲطرٕ خٲلی",
    "Rent you receive a year": "ؤرِیس مِلنہٕ وول کرایہٕ", "Your whole home’s rent": "تُہٕنٛدِ پوٚرٕ گرٕچ کرایہٕ",
    "Property tax you pay a year": "ؤرِیس یُس پراپرٹی ٹیکس توٚہۍ بَران چھِو",
    "The loan was to": "قرضہٕ اوس", "Buy or build": "ہیٚنُن یا بناوُن", "Repair or renovate": "مرمت یا تجدید",
    "Bought under construction, first-home deductions, stamp duty": "تعمیرس دوران ہیوٚتمُت، گۄڈنِکِس گرس خٲطرٕ کٹوتی، سٹامپ ڈیوٹی",
    "When you got possession": "قبضہٕ کر مِلیوٚو", "Or when building was completed": "یا ییٚلہِ تعمیر پوٗرٕ گیہٕ",
    "Before April 2022, or none": "اپریل 2022 برونٛہہ، یا کانٛہہ نہٕ", "2026-27, this year": "2026-27، یہِ ؤری",
    "Not finished yet": "وُنہِ تیار نہٕ",
    "Interest paid before that year, in total": "تَمہِ ؤرِیہِ برونٛہہ بوٚرمُت سوٗد، کُل",
    "Before possession; it comes off in five parts": "قبضہٕ برونٛہہ؛ یہِ چھُ پانٛژن حصن منٛز کم گژھان",
    "Finished more than five years after the year you borrowed": "قرضہٕ ہیٚنہٕ وٲلِس ؤرِیہِ پتہٕ پانٛژن ؤرِیَن کھوتہٕ زیادٕ پتہٕ تیار",
    "The limit for a home you live in drops to ₹30,000": "رہنہٕ گرٕ خٲطرٕ چھےٚ حد ₹30,000 گژھان",
    "Extra deduction for a first home": "گۄڈنِکِس گرس خٲطرٕ اِضٲفی کٹوتی",
    "Only if the loan and home meet its conditions": "صرف اگر قرضہٕ تہٕ گرٕ امہِ کِس شرطن پوٗرٕ آسن",
    "No, or not sure": "نہٕ، یا یقین نہٕ",
    "80EE: loan sanctioned in 2016-17": "80EE: 2016-17 منٛز منظور قرضہٕ",
    "80EEA: loan sanctioned April 2019 to March 2022": "80EEA: اپریل 2019 پؠٹھٕ مارٕچ 2022 تام منظور قرضہٕ",
    "Stamp duty and registration paid this year": "یِمہِ ؤرِیہِ بوٚرمٕژ سٹامپ ڈیوٹی تہٕ رجسٹریشن",
    "For 80C, in the year you bought": "80C خٲطرٕ، ہیٚنہٕ وٲلِس ؤرِیس منٛز",
    "Tax-free HRA you claim": "ٹیکس فری HRA یُس توٚہۍ کلیم کران چھِو",
    "Old regime only; work it out with the HRA calculator": "صرف پرون نظام؛ HRA کیلکولیٹرس سٟتۍ کٔرِو حساب",
    "Interest and the like": "سوٗد تہٕ تِتھۍ", "Your other old-regime deductions": "تُہٕنٛز پرٲنِس نظامٕچ باقی کٹوتیہٕ",
    "Your own EPF a year": "ؤرِیس تُہُنٛد پنُن EPF",
    "It shares the ₹1.5 lakh 80C limit with the principal": "یہِ چھُ اصلس سٟتۍ ₹1.5 لَچھ کِس 80C حدس منٛز شریک",
    "Other 80C: PPF, ELSS, insurance, school fees": "باقی 80C: PPF، ELSS، بیمہٕ، سکوٗل فیس",
    "Other deductions: 80D, NPS and the like": "باقی کٹوتیہٕ: 80D، NPS تہٕ تِتھۍ",
    "Prepay the loan or not?": "قرضہٕ پہلے واپس کرُن کِنہٕ نہٕ؟",
    # home-loan-tax-calculator: results (static/t/allow-home.js)
    "Your share should be more than 0% and at most 100%.": "تُہُنٛد حصہٕ گژھہِ 0% کھوتہٕ زیادٕ تہٕ زیادٕ کھوتہٕ زیادٕ 100% آسُن۔",
    "Enter the interest and principal you pay this year, from your lender’s certificate.":
        "یِمہِ ؤرِیہِ یُس سوٗد تہٕ اصل توٚہۍ بَران چھِو، سُہ کٔرِو قرضہٕ دِنہٕ وٲلِس ہٕنٛزِ سند پؠٹھٕ درج۔",
    "The property tax is more than the rent. Check the two figures.": "پراپرٹی ٹیکس چھُ کرایہٕ کھوتہٕ زیادٕ۔ دۄشوٕنی عدد جانٛچِو۔",
    "Nothing to deduct until the home is finished: <em>₹0</em>": "گرٕ تیار گژھنس تام کم کرنہٕ خٲطرٕ کیہہ نہٕ: <em>₹0</em>",
    "Nothing to deduct until the home is finished: ₹0": "گرٕ تیار گژھنس تام کم کرنہٕ خٲطرٕ کیہہ نہٕ: ₹0",
    "Interest you pay before possession is deducted in five equal parts from the year the home is completed, and this calculator counts principal for 80C only from then.":
        "قبضہٕ برونٛہہ بوٚرمُت سوٗد چھُ گرٕ تیار گژھنہٕ وٲلِس ؤرِیہِ پؠٹھٕ پانٛژن برابر حصن منٛز کم گژھان، تہٕ یہِ کیلکولیٹر چھُ 80C خٲطرٕ اصل صرف تَمہِ پؠٹھٕ گٔنٛزران۔",
    "Add your salary or other income to see what that saves in tax, and which regime is cheaper.":
        "ٹیکسس منٛز امہِ سٟتۍ کیاہ بچان چھُ تہٕ کُس نظام سستہٕ چھُ، وُچھنہٕ خٲطرٕ ژٕھنِو پنٕنۍ تنخواہ یا باقی آمدنی۔",
    "Keep every interest certificate.": "پرٛتھ سوٗدٕچ سند تھٲوِو سنبھٲلِتھ۔",
    "Add up the interest paid until 31 March before the year of completion; one fifth of it comes off each year for five years from then.":
        "تیار گژھنہٕ وٲلِس ؤرِیہِ برونٛہہ 31 مارٕچ تام بوٚرمُت سوٗد کٔرِو جمع؛ امیُک اَکھ پانٛژِم حصہٕ چھُ تَمہِ پؠٹھٕ پانٛژن ؤرِیَن پرٛتھ ؤری کم گژھان۔",
    "The new regime can’t use the loss.": "نۆو نظام ہیٚکہِ نہٕ نُقصان ورتٲوِتھ۔",
    "The new regime is still cheaper.": "نۆو نظام چھُ وُنہِ تہِ سستہٕ۔",
    "You claim HRA too: that works only if you live in the rented home, for example because the home you own is in another city or still being built.":
        "توٚہۍ چھِو HRA تہِ کلیم کران: یہِ چلہِ صرف تیٚلہِ ییٚلہِ توٚہۍ کرایہٕ گرس منٛز روزان آسِو، مثلاً کیازِ تُہُنٛد پنُن گرٕ چھُ بیٚیِس شہرس منٛز یا وُنہِ بنان۔",
    "Your share of the interest": "سوٗدس منٛز تُہُنٛد حصہٕ", "Rent after property tax": "پراپرٹی ٹیکسہٕ پتہٕ کرایہٕ",
    "Less 30% for repairs": "مرمتہِ خٲطرٕ 30% کم کٔرِتھ", "Interest deducted, old regime": "کم کوٚرمُت سوٗد، پرون نظام",
    "Interest above the limit": "حدٕ کھوتہٕ زیادٕ سوٗد", "Principal and stamp duty in 80C": "80C منٛز اصل تہٕ سٹامپ ڈیوٹی",
    "Income or loss from the house": "گرٕ پؠٹھٕ آمدنی یا نُقصان", "Loss carried forward, old regime": "برونٛہہ نیوٚمُت نُقصان، پرون نظام",
    "Loss lost in the new regime": "نٔوِس نظامس منٛز ضایع نُقصان", "Old regime tax": "پرٲنِس نظامس منٛز ٹیکس",
    "Your co-owner’s share: interest": "تُہٕنٛدِ شریک مالکُک حصہٕ: سوٗد", "Your co-owner’s share: principal": "تُہٕنٛدِ شریک مالکُک حصہٕ: اصل",
    "Your share": "تُہُنٛد حصہٕ", "Rent less property tax": "کرایہٕ منٛزٕ پراپرٹی ٹیکس کم کٔرِتھ",
    "Less 30% standard deduction": "30% سٹینڈرڈ کٹوتی کم کٔرِتھ", "Whatever you spend on repairs": "مرمتس پؠٹھ یُس تہِ خرچ کٔرِو",
    "Less interest": "سوٗد کم کٔرِتھ", "In full, in both regimes": "پوٗرٕ، دۄشوٕنی نظامن منٛز", "Interest": "سوٗد",
    "Pre-construction interest": "تعمیر برونٛہہ ہُنٛد سوٗد", "Income from the house": "گرٕ جایداد (house property)",
    "Loss from the house, old regime": "گرٕ پؠٹھٕ نُقصان، پرون نظام", "Negative is a loss": "منفی مطلب نُقصان",
    "Set off against other income, old regime": "باقی آمدنی منٛزٕ سیٹ آف، پرون نظام",
    "Carried forward, old regime": "برونٛہہ نیوٚمُت، پرون نظام",
    "Against house income for up to 8 years": "8 ؤری تام گرٕچ آمدنی منٛزٕ",
    "80C room left": "80C منٛز باقی گنجٲیش", "Principal and stamp duty used": "ورتاومُت اصل تہٕ سٹامپ ڈیوٹی",
    "Old regime tax without the loan": "قرضہٕ بغٲر پرٲنِس نظامس منٛز ٹیکس",
    "New regime tax without the loan": "قرضہٕ بغٲر نٔوِس نظامس منٛز ٹیکس", "New regime tax with it": "امہِ سٟتۍ نٔوِس نظامس منٛز ٹیکس",
    "Interest comes off the rent; a loss isn’t set off": "سوٗد چھُ کرایہٕ منٛزٕ کم گژھان؛ نُقصان چھُنہٕ سیٹ آف گژھان",
    "Nothing for a home you live in": "رہنہٕ گرٕ خٲطرٕ کیہہ نہٕ", "Saved": "بچیوٚمُت",
    "Cheaper regime without the loan minus cheaper regime with it": "قرضہٕ بغٲر سستہٕ نظام منٛزٕ امہِ سٟتۍ سستہٕ نظام کم کٔرِتھ",
    "The old regime counts the interest on a home you live in, principal and stamp duty, and 80EE or 80EEA; the new regime counts interest only on a home you let out, against its rent.":
        "پرون نظام چھُ رہنہٕ گرٕچ سوٗد، اصل تہٕ سٹامپ ڈیوٹی، تہٕ 80EE یا 80EEA گٔنٛزران؛ نۆو نظام چھُ صرف کرایہٕ پؠٹھ دِتمتِس گرٕچ سوٗد امہِ کِس کرایس منٛزٕ گٔنٛزران۔",
    "To use the old regime you must file your return by the due date, 31 July for most salaried people.":
        "پرون نظام ورتاونہٕ خٲطرٕ چھُ تُہٕنٛدِ رِٹَرن آخری تٲریخ تام فائل کرُن، زیادٕ تر تنخواہ دارن خٲطرٕ 31 جوٗلایی۔",
    "80EE needs a loan sanctioned from 1 April 2016 to 31 March 2017, of up to ₹35 lakh, for a home worth up to ₹50 lakh, and no other home owned then.":
        "80EE خٲطرٕ چھُ 1 اپریل 2016 پؠٹھٕ 31 مارٕچ 2017 تام منظور قرضہٕ ضروری، ₹35 لَچھ تام، ₹50 لَچھ تام قیمتُک گرٕ، تہٕ تَمہِ وِزِ کانٛہہ بیٚیہ گرٕ نہٕ۔",
    "80EEA needs a loan sanctioned from 1 April 2019 to 31 March 2022, for a home with a stamp duty value up to ₹45 lakh, no other home owned then, and no claim under 80EE.":
        "80EEA خٲطرٕ چھُ 1 اپریل 2019 پؠٹھٕ 31 مارٕچ 2022 تام منظور قرضہٕ ضروری، ₹45 لَچھ تام سٹامپ ڈیوٹی قیمتُک گرٕ، تَمہِ وِزِ کانٛہہ بیٚیہ گرٕ نہٕ، تہٕ 80EE تحت کانٛہہ کلیم نہٕ۔",
    "Interest deducted": "کم کوٚرمُت سوٗد", "Principal in 80C": "80C منٛز اصل", "80EE or 80EEA": "80EE یا 80EEA",
    "Saved by the loan": "قرضہٕ سٟتۍ بچیوٚمُت", "Loss not used": "نہٕ ورتاومُت نُقصان", "Principal": "اصل",
    "Tax without the loan": "قرضہٕ بغٲر ٹیکس", "Tax with the loan": "قرضہٕ سٟتۍ ٹیکس",
    "My home isn’t finished yet, so nothing is deductible this year.": "میٲنۍ گرٕ چھُ نہٕ وُنہِ تیار، امہِ کِنۍ چھُ نہٕ یِمہِ ؤرِیہِ کیہہ کم گژھان۔",
}

P = [
    # home-loan-tax-calculator
    (r"^You can deduct <em>" + A + r"</em> in the old regime$", _HL + "توٚہۍ ہیٚکِو <em>$1</em> کم کٔرِتھ"),
    (r"^You can deduct " + A + r" in the old regime$", _HL + "توٚہۍ ہیٚکِو $1 کم کٔرِتھ"),
    (r"^Your home loan saves <em>" + A + r"</em> in tax this year$", "تُہُنٛد گرٕ قرضہٕ چھُ یِمہِ ؤرِیہِ <em>$1</em> ٹیکس بچاوان"),
    (r"^Your home loan saves " + A + r" in tax this year$", "تُہُنٛد گرٕ قرضہٕ چھُ یِمہِ ؤرِیہِ $1 ٹیکس بچاوان"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper by " + A + r"\.$",
     "پرون نظام: $1 (قرضہٕ بغٲر کھوتہٕ $2 کم)۔ نۆو نظام: $3 ($4 کم)۔ $5 نظام چھُ $6 سستہٕ۔"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r" \(" + A + r" less\)\. The (new|old) regime is cheaper\.$",
     "پرون نظام: $1 (قرضہٕ بغٲر کھوتہٕ $2 کم)۔ نۆو نظام: $3 ($4 کم)۔ $5 نظام چھُ سستہٕ۔"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper by " + A + r"\.$",
     "پرون نظام: $1 (قرضہٕ بغٲر کھوتہٕ $2 کم)۔ نۆو نظام: $3، یَتھ منٛز رہنہٕ گرس کیہہ نہٕ مِلان۔ $4 نظام چھُ $5 سستہٕ۔"),
    (r"^Old regime: " + A + r" \(" + A + r" less than without the loan\)\. New regime: " + A + r", where a home you live in gets nothing\. The (new|old) regime is cheaper\.$",
     "پرون نظام: $1 (قرضہٕ بغٲر کھوتہٕ $2 کم)۔ نۆو نظام: $3، یَتھ منٛز رہنہٕ گرس کیہہ نہٕ مِلان۔ $4 نظام چھُ سستہٕ۔"),
    (r"^(.+\.) (You claim HRA too: .+)$", "$1 $2"),
    (r"^" + A + r" of interest gets no deduction\.$", "$1 سوٗدس پؠٹھ چھےٚ نہٕ کانٛہہ کٹوتی۔"),
    (r"^A home you live in is capped at " + A + r" a year in the old regime(.*?)(, after 80EE or 80EEA|)\. Letting the home out would make all the interest count against the rent\.$",
     _HL + "رہنہٕ گرٕ خٲطرٕ چھےٚ ؤرِیس $1 ہٕنٛز حد$2$3۔ گرٕ کرایہٕ پؠٹھ دِنہٕ سٟتۍ گژھِہ سورُے سوٗد کرایہٕ منٛزٕ گٔنٛزرنہٕ۔"),
    (r"^" + A + r" of the loss carries forward\.$", "نُقصانُک $1 چھُ برونٛہہ نِنہٕ یِوان۔"),
    (r"^In the old regime only ₹2 lakh of a house property loss comes off your other income this year; the rest can be set off against income from house property in the next 8 years\. In the new regime the whole loss of "
     + A + r" is lost\.$",
     _HL + "گرٕ جایدادِ ہٕنٛدِ نُقصانُک صرف ₹2 لَچھ چھُ یِمہِ ؤرِیہِ تُہٕنٛزِ باقی آمدنی منٛزٕ کم گژھان؛ باقی ہیٚکہِ یِنہٕ وٲلٮ۪ن 8 ؤرِیَن منٛز گرٕ جایدادِ ہٕنٛزِ آمدنی منٛزٕ سیٹ آف گٔژِتھ۔ نٔوِس نظامس منٛز گژھہِ $1 ہُنٛد سورُے نُقصان ضایع۔"),
    (r"^Your " + A + r" loss from the house can’t reduce your salary or other income in the new regime, and it can’t be carried forward\. In the old regime all of it comes off this year\.$",
     "گرٕ پؠٹھٕ تُہُنٛد $1 نُقصان ہیٚکہِ نہٕ نٔوِس نظامس منٛز تُہٕنٛز تنخواہ یا باقی آمدنی کم کٔرِتھ، تہٕ نہٕ برونٛہہ نِنہٕ یِتھ۔ پرٲنِس نظامس منٛز چھُ سورُے یِمہِ ؤرِیہِ کم گژھان۔"),
    (r"^A home you live in gives nothing in the new regime, yet the old regime costs you " + A
     + r" more even with the loan\. Interest and principal help only if your old-regime deductions add up to more\.$",
     "نٔوِس نظامس منٛز چھُنہٕ رہنہٕ گرس کیہہ مِلان، پھِرِ تہِ چھُ پرون نظام قرضہٕ سٟتۍ تہِ $1 زیادٕ مہنگ۔ سوٗد تہٕ اصل چھِ صرف تیٚلہِ مدد کران ییٚلہِ تُہٕنٛز پرٲنِس نظامٕچ کٹوتیہٕ زیادٕ آسن۔"),
    (r"^Pre-construction interest, part (\d) of 5$", "تعمیر برونٛہہ ہُنٛد سوٗد، 5 منٛزٕ حصہٕ $1"),
    (r"^(80EEA?) on interest above the limit$", "حدٕ کھوتہٕ زیادٕ سوٗدس پؠٹھ $1"),
    (r"^([\d.]+%) of the interest " + A + r" and principal " + A + r"$", "سوٗد $2 تہٕ اصل $3 ہُنٛد $1"),
    (r"^Capped at " + A + r" for a home you live in, old regime only$", "رہنہٕ گرٕ خٲطرٕ $1 تام محدود، صرف پرون نظام"),
    (r"^" + A + r" ÷ 5, part (\d) of 5(, inside the same cap|)$", "$1 ÷ 5، 5 منٛزٕ حصہٕ $2$3"),
    (r"^Up to " + _RS + r" a year$", "ؤرِیس $1 تام"),
    (r"^Interest above the limit, up to " + A + r"$", "حدٕ کھوتہٕ زیادٕ سوٗد، $1 تام"),
    (r"^" + A + r" less EPF " + A + r" and other 80C " + A + r"$", "$1 منٛزٕ EPF $2 تہٕ باقی 80C $3 کم کٔرِتھ"),
    (r"^" + A + r" paid$", "$1 بوٚرمُت"),
    (r"^Each co-owner who is also a borrower and pays from their own money claims their own share in their own return, with their own "
     + _RS + r" and " + _RS + r" limits\.$",
     "پرٛتھ شریک مالِک یُس قرضدار تہِ چھُ تہٕ پنٕنۍ پونٛسہٕ بَران چھُ، چھُ پنُن حصہٕ پنٕنِس رِٹَرنس منٛز کلیم کران، پنٕنٮ۪ن $1 تہٕ $2 حدن سٟتۍ۔"),
    (r"^My home loan saves me " + A + r" in tax this year\.$", "میٲنۍ گرٕ قرضہٕ چھُ یِمہِ ؤرِیہِ $1 ٹیکس بچاوان۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, EPF, 80C; also other income and age":
        "HRA، EPF، 80C؛ باقی آمدنی تہٕ وٲنٛس تہِ",
    "Joint loan, or a loan for repairs":
        "مُشترکہ قرضہٕ، یا مرمت خٲطرٕ قرضہٕ",
    "Can lower what you can claim":
        "یوٗت توٚہۍ کلیم کٔرِتھ ہیٚکِو، سُہ ہیٚکہِ امہِ سٟتۍ کم گژھِتھ",
})
