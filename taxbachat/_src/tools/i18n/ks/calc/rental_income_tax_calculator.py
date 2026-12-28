"""Kashmiri page ks/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="کرایہٕ آمدنی پؠٹھ ٹیکس کیلکولیٹر",
    title=f"کرایہٕ آمدنی پؠٹھ ٹیکس کیلکولیٹر: 30% کٹوتی، سوٗد، TDS، کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="کرایہٕ پؠٹھ دِتمتِس گرٕچ کرایہٕ تہٕ خرچ درج کٔرِو: گرٕ پؠٹھٕ آمدنی یا نُقصان، 30% کٹوتی، پراپرٹی ٹیکس، قرضُک سوٗد، کرایہٕ دارُن TDS تہٕ دۄشوٕنی نظامن منٛز ٹیکس۔",
    blurb="کرایہٕ پؠٹھ دِتمتِس گرٕچ ٹیکس: 30% کٹوتی، پراپرٹی ٹیکس، قرضُک سوٗد، نُقصان، شریک مالِک تہٕ TDS، دۄشوٕنی نظامن منٛز۔",
    h1="کرایہٕ آمدنی پؠٹھ ٹیکس کیلکولیٹر",
    lede="کرایہٕ پؠٹھ دِتمتِس گرٕچ کرایہٕ تہٕ امہِ پؠٹھ تُہُنٛد خرچ درج کٔرِو۔ توٚہۍ مِلیہِ گرٕ جایدادِ پؠٹھٕ آمدنی یا نُقصان، نُقصانُک کوٗتاہ حصہٕ وۄنۍ کٲمہِ یِوان چھُ، تُہُنٛد کرایہٕ دار کوٗتاہ TDS کٹِتھ ہیٚکہِ، تہٕ پرٲنِس تہٕ نٔوِس نظامس منٛز تُہُنٛد ٹیکس۔",
    small="کرایہٕ چھُ گرٕ جایدادِ ہٕنٛز آمدنی مانِنہٕ آمُت۔ مانِتھ چھُ زِ گرٕ چھُ رہائشی، پوٚرٕ ٹیکس ؤرِیہِ کرایہٕ پؠٹھ روٗد یَتھ تام نہٕ توٚہۍ کم رٮ۪تھ درج کٔرِو، گرٕ چھُ تُہُنٛد، تہٕ 2% یا 10% TDS چھُ کرایہٕ دارٕ سٕنٛدِس قسمس پؠٹھ مُنحصر۔ بیرونِ ملک بوٚرمُت سوٗد، گرٕچ کاروبٲری ورتاو تہٕ چیزن ہٕنٛدِس صورتس منٛز کرایہٕ چھِ نہٕ شٲمِل۔ " + SHORT,
    secs=[("یہِ کِتھٕ پٲٹھۍ کٲم کران چھُ", [
        "ؤرِیُک قیمت (annual value): گرٕ یوٗت کرایہٕ اَنِتھ ہیٚکہِ تہٕ یُس کرایہٕ توٚہۍ مِلان چھُ، یِمن منٛزٕ یُس زیادٕ آسہِ۔ ؤرِیہِ ہُنٛد کیہہ حصہٕ گرٕ خٲلی روٗد تہٕ کرایہٕ روٗد امہِ کھوتہٕ کم یوٗت مِلِتھ ہیٚکہِ ہے، تیٚلہِ یُس کرایہٕ مِلیوٚو سُے۔",
        "پراپرٹی ٹیکس کم کٔرِو: ؤرِیس منٛز تُہُنٛد بوٚرمُت میونسپل ٹیکس چھُ کم گژھان۔ کرایہٕ دارن بوٚرمُت ٹیکس نہٕ۔",
        "30% کم کٔرِو: بچمتِس حصس ہُنٛد 30%، مرمت تہٕ دیکھ ریکھ خٲطرٕ۔ کانٛہہ بِل ضروری نہٕ۔",
        "سوٗد کم کٔرِو: گرٕ قرضُک پوٗرٕ سوٗد، کانٛہہ حد نہٕ۔ گرٕ تیار گژھنہٕ برونٛہہ ہُنٛد سوٗد چھُ پانٛژن حصن منٛز یِوان۔",
        "بچمتِس پؠٹھ ٹیکس: مُنافع چھُ تُہٕنٛزِ باقی آمدنی منٛز جمع گژھان۔ نُقصان چھُ پرٲنِس نظامس منٛز ₹2 لَچھ تام کم گژھان، نٔوِس منٛز بِلکُل نہٕ۔"]),
          ("یاد تھٲوِو", [
        "30% منٛزٕے چھُ مرمت، کرایہٕ وصول کرنُک تہٕ دیکھ ریکھُک سورُے خرچ شٲمِل؛ مرمت مَہ کٔرِو الگ کم۔",
        "TDS کٹمُت آسہِ تیٚلہِ تہِ ہٲوِو پوٗرٕ کرایہٕ، پتہٕ نِیِو Form 26AS پؠٹھٕ TDS ہُنٛد کریڈٹ۔",
        "فرد یا HUF کرایہٕ دار چھُ کرایہٕ رٮ۪تھس ₹50,000 کھوتہٕ زیادٕ آسنہٕ پؠٹھ 2% کٹان؛ کمپنی یا فرم عمارتہِ خٲطرٕ 10% (سیکشن 393)۔",
        "نٔوِس نظامس منٛز چھُنہٕ کرایہٕ گرٕچ نُقصان تُہُنٛد تنخواہ ٹیکس کم کران تہٕ چھُ ہمیشہ خٲطرٕ ضایع گژھان۔ نُقصان بوڈ آسہِ تیٚلہِ کٔرِو دۄشوٕنی نظامن ہُنٛد مقابلہٕ۔",
        "شریک مالِک چھِ پنُن پنُن حصہٕ ہاوان، اگر ڈیڈس منٛز حصہٕ لیٚکھِتھ آسن تہٕ پرٛتھ اَکھ پنٕنہِ پونٛسہٕ بوٚرمُت آسہِ۔"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "کرایہٕ", "Rent you get each month": "پرٛتھ رٮ۪تھ مِلنہٕ وول کرایہٕ", "From your tenant, before any TDS they cut": "کرایہٕ دارٕ سٕنٛدِ طرفہٕ، کُنہِ تہِ TDS کٹنہٕ برونٛہہ",
    "Months the home was let out": "یِمن رٮ۪تن گرٕ کرایہٕ پؠٹھ اوس",
    "Blank means all 12. Fewer means it stood empty for part of the year": "خٲلی مطلب سٲری 12۔ کم مطلب ؤرِیہِ ہُنٛد کیہہ حصہٕ روٗد خٲلی",
    "Rent it could fetch each month": "پرٛتھ رٮ۪تھ یوٗت کرایہٕ اَنِتھ ہیٚکہِ",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "صرف اگر یہِ تُہٕنٛدِ مِلنہٕ وٲلِس کرایس کھوتہٕ زیادٕ آسہِ، مثلاً بازرٕ کھوتہٕ کم کرایہٕ۔ خٲلی: یُس کرایہٕ مِلان چھُ",
    "Rent you could not recover this year": "یِمہِ ؤرِیہِ نہٕ وصول گوٚمُت کرایہٕ",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "کرایہٕ یُس کرایہٕ دارن کُنہِ تہِ نہٕ دیوٚت، یُس توٚہۍ وصول کرنُک کوشش کوٚر۔ بۄنِم قاعدٕ ؤچھِو",
    "Your share of the home, %": "گرس منٛز تُہُنٛد حصہٕ، %",
    "Co-owners each report their own share. Blank means you own all of it": "شریک مالِک چھِ پنُن پنُن حصہٕ ہاوان۔ خٲلی مطلب سورُے چھُ تُہُنٛد",
    "What you pay": "یُس توٚہۍ بَران چھِو", "Property tax you paid this year": "یِمہِ ؤرِیہِ بوٚرمُت پراپرٹی ٹیکس",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "میونسپلٹی ٹیکس، یِمہِ ٹیکس ؤرِیہِ توٚہۍ بوٚرمُت، کُنہِ تہِ ؤرِیہِ خٲطرٕ آسہِ",
    "Home-loan interest for the year": "ؤرِیہِ ہُنٛد گرٕ قرضُک سوٗد",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "پوٚرٕ گرٕ خٲطرٕ؛ تُہُنٛد حصہٕ چھُ پانہٕ حساب گژھان۔ کرایہٕ پؠٹھ دِتمتِس گرس پؠٹھ کانٛہہ حد نہٕ",
    "Interest paid before the home was finished": "گرٕ تیار گژھنہٕ برونٛہہ بوٚرمُت سوٗد",
    "Home finished this year: part 1 of 5": "گرٕ گوٚو یِمہِ ؤرِیہِ تیار: 5 منٛزٕ حصہٕ 1", "Finished last year: part 2 of 5": "پتمہِ ؤرِیہِ تیار: 5 منٛزٕ حصہٕ 2",
    "Finished 2 years ago: part 3 of 5": "2 ؤری برونٛہہ تیار: 5 منٛزٕ حصہٕ 3", "Finished 3 years ago: part 4 of 5": "3 ؤری برونٛہہ تیار: 5 منٛزٕ حصہٕ 4",
    "Finished 4 years ago: part 5 of 5": "4 ؤری برونٛہہ تیار: 5 منٛزٕ حصہٕ 5",
    "It is claimed in five equal parts from the year the home is finished": "یہِ چھُ گرٕ تیار گژھنہٕ وٲلِس ؤرِیہِ پؠٹھٕ پانٛژن برابر حصن منٛز کلیم گژھان",
    "Total interest paid before it was finished": "تیار گژھنہٕ برونٛہہ بوٚرمُت کُل سوٗد", "All of it, from your lender’s certificates": "سورُے، قرضہٕ دِنہٕ وٲلِس ہٕنٛدٮ۪ن سندن پؠٹھٕ",
    "House property loss brought forward": "برونٛہہ اَنمُت گرٕ جایدادُک نُقصان",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "برونٛہِمٮ۪ن ٹیکس ؤرِیَن پؠٹھٕ، 8 ؤری پتہٕ تام؛ گۄڈٕ یِمہِ ؤرِیہِ کِس کرایس منٛزٕ ورتاونہٕ یِوان",
    "Your tenant": "تُہُنٛد کرایہٕ دار", "Who pays you rent": "توٚہۍ کُس کرایہٕ دِوان چھُ", "An individual or HUF": "فرد یا HUF",
    "A company, firm or audited business": "کمپنی، فرم یا آڈٹ وول کاروبار", "Decides the TDS rate, if any": "TDS شرح، اگر آسہِ، چھےٚ امہِ پؠٹھ مُنحصر",
    "Your other income, to work out the tax": "تُہٕنٛز باقی آمدنی، ٹیکس حساب کرنہٕ خٲطرٕ", "Other income a year": "ؤرِیس باقی آمدنی",
    "Old-regime deductions": "پرٲنِس نظامٕچ کٹوتیہٕ",
    "80C, 80D, NPS and the rest, for the old regime only": "80C، 80D، NPS تہٕ باقی، صرف پرٲنِس نظامس خٲطرٕ",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C، 80D، NPS تہٕ باقی (وۄنۍ سیکشن 123 پؠٹھٕ 154)، صرف پرٲنِس نظامس خٲطرٕ",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "پرٛتھ رٮ۪تھ مِلنہٕ وول کرایہٕ درج کٔرِو۔",
    "Your share should be more than 0% and at most 100%.": "تُہُنٛد حصہٕ گژھہِ 0% کھوتہٕ زیادٕ تہٕ زیادٕ کھوتہٕ زیادٕ 100% آسُن۔",
    "Months let out should be between 0 and 12.": "کرایہٕ پؠٹھ دِتمٕتۍ رٮ۪تھ گژھن 0 تہٕ 12 درمیان آسٕنۍ۔",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "گرٕ پؠٹھٕ تُہٕنٛز آمدنی وُچھنہٕ خٲطرٕ درج کٔرِو رٮ۪تھٕک مِلنہٕ وول کرایہٕ، یا یُس سوٗد تہٕ پراپرٹی ٹیکس توٚہۍ بَران چھِو۔",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "نہٕ وصول گوٚمُت کرایہٕ چھُ کرایہٕ پؠٹھ دِتمٕتٮ۪ن رٮ۪تن ہٕنٛدِس کرایس کھوتہٕ زیادٕ۔ دۄشوٕنی عدد جانٛچِو۔",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "نٔوِس نظامس منٛز ہیٚکہِ نہٕ نُقصان تُہٕنٛز باقی آمدنی کم کٔرِتھ، امہِ کِنۍ چھُ تتہِ تُہُنٛد ٹیکس بدلان نہٕ۔",
    "Vacancy relief.": "خٲلی آسنُک راحت۔", "The annual value is the higher figure.": "ؤرِیُک قیمت چھُ زیادٕ عدد۔",
    "Your tenant should cut tax.": "تُہٕنٛدِس کرایہٕ دارس پَزِ ٹیکس کٹُن۔",
    "Annual value": "ؤرِیُک قیمت", "Annual value, your share": "ؤرِیُک قیمت، تُہُنٛد حصہٕ",
    "Less property tax you paid": "بوٚرمُت پراپرٹی ٹیکس کم کٔرِتھ", "Less 30% standard deduction": "30% سٹینڈرڈ کٹوتی کم کٔرِتھ",
    "Less home-loan interest": "گرٕ قرضُک سوٗد کم کٔرِتھ", "Less loss brought forward": "برونٛہہ اَنمُت نُقصان کم کٔرِتھ",
    "Loss from house property": "گرٕ جایدادِ پؠٹھٕ نُقصان", "Income or loss from house property": "گرٕ جایدادِ پؠٹھٕ آمدنی یا نُقصان",
    "Carried forward, old regime": "برونٛہہ نیوٚمُت، پرون نظام",
    "Earlier loss still to carry forward": "برونٛہِم نُقصان یُس وُنہِ برونٛہہ نیُن چھُ", "New regime tax": "نٔوِس نظامس منٛز ٹیکس",
    "TDS your tenant may cut": "TDS یُس تُہُنٛد کرایہٕ دار کٹِتھ ہیٚکہِ",
    "Rent for the year": "ؤرِیہِ ہُنٛد کرایہٕ", "Less rent you couldn’t recover": "نہٕ وصول گوٚمُت کرایہٕ کم کٔرِتھ",
    "Left out if the tenant defaulted and you took the steps the rules ask": "ترٛاوِتھ اگر کرایہٕ دارن ڈیفالٹ کوٚر تہٕ توٚہۍ قاعدن ہٕنٛدۍ قدم تُل",
    "Rent it could fetch": "یوٗت کرایہٕ اَنِتھ ہیٚکہِ",
    "Empty part of the year and the rent is lower, so the rent received": "ؤرِیہِ ہُنٛد کیہہ حصہٕ خٲلی تہٕ کرایہٕ کم، امہِ کِنۍ مِلمُت کرایہٕ",
    "The higher of the rent it could fetch and the rent received": "یوٗت کرایہٕ اَنِتھ ہیٚکہِ تہٕ مِلمُت کرایہٕ، یِمن منٛزٕ زیادٕ",
    "Your share": "تُہُنٛد حصہٕ", "Less property tax paid": "بوٚرمُت پراپرٹی ٹیکس کم کٔرِتھ",
    "Tax you paid to the local body in the year": "ؤرِیس منٛز مقامی اِدارس بوٚرمُت ٹیکس",
    "Tax you paid to the local body in the year, your share": "ؤرِیس منٛز مقامی اِدارس بوٚرمُت ٹیکس، تُہُنٛد حصہٕ",
    "Net annual value": "خالص ؤرِیُک قیمت", "Less 30%": "30% کم کٔرِتھ", "A flat allowance for repairs; no bills needed": "مرمتہِ خٲطرٕ فلیٹ رقم؛ بِل ضروری نہٕ",
    "Less interest": "سوٗد کم کٔرِتھ", "In full for a let-out home": "کرایہٕ پؠٹھ دِتمتِس گرس خٲطرٕ پوٗرٕ", "In full for a let-out home, your share": "کرایہٕ پؠٹھ دِتمتِس گرس خٲطرٕ پوٗرٕ، تُہُنٛد حصہٕ",
    "Less pre-construction interest": "تعمیر برونٛہہ ہُنٛد سوٗد کم کٔرِتھ",
    "Set off against house property income only": "صرف گرٕ جایدادِ ہٕنٛزِ آمدنی منٛزٕ سیٹ آف", "A minus sign is a loss": "منفی مطلب نُقصان",
    "Set off this year, old regime": "یِمہِ ؤرِیہِ سیٹ آف، پرون نظام", "Up to ₹2 lakh against other income (section 109)": "باقی آمدنی منٛزٕ ₹2 لَچھ تام (سیکشن 109)",
    "Carried forward": "برونٛہہ نیوٚمُت", "Up to 8 years, against house property income (section 110)": "8 ؤری تام، گرٕ جایدادِ ہٕنٛزِ آمدنی منٛزٕ (سیکشن 110)",
    "Old regime tax without the house": "گرٕ بغٲر پرٲنِس نظامس منٛز ٹیکس", "New regime tax without the house": "گرٕ بغٲر نٔوِس نظامس منٛز ٹیکس",
    "A loss can’t reduce other income": "نُقصان ہیٚکہِ نہٕ باقی آمدنی کم کٔرِتھ",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "پنٕنہِ دُکانہِ یا دفترٕچ کرایہٕ تہِ چھےٚ گرٕ جایدادِ ہٕنٛز آمدنی، اگر توٚہۍ تتہِ پانہٕ کاروبار چلاوان آسِو نہٕ۔",
    "To use the old regime a salaried person must file by the due date.":
        "پرون نظام ورتاونہٕ خٲطرٕ چھُ تنخواہ دارس آخری تٲریخ تام فائل کرُن۔",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "شریک مالِک چھِ پنُن پنُن حصہٕ ہاوان، اگر ڈیڈس منٛز حصہٕ ہاونہٕ آمٕتۍ آسن تہٕ پرٛتھ اَکھ پنٕنہِ پونٛسہٕ بوٚرمُت آسہِ۔",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS چھُ پہلے بوٚرمُت ٹیکس: یہِ چھُ تُہٕنٛدِس ٹیکسس منٛز کریڈٹ گژھان تہٕ Form 26AS تہٕ تُہٕنٛدِس AIS منٛز ہاونہٕ یِوان۔ یہِ چھُ پوٚرٕ کرایس پؠٹھ کٹنہٕ یِوان، امہِ کِنۍ شریک مالکن سٟتۍ چھُ یہِ تُہٕنٛدٮ۪ن درمیان بٲگرنہٕ یِوان۔",
    "Old regime": "پرون نظام", "New regime": "نۆو نظام", "House saves": "گرٕ چھُ بچاوان", "House adds": "گرٕ چھُ جمع کران",
    "Loss set off": "سیٹ آف نُقصان", "Loss used": "ورتاومُت نُقصان",
    "Item": "مد", "Amount": "رقم", "Property tax": "پراپرٹی ٹیکس", "30% deduction": "30% کٹوتی", "Annual value (your share)": "ؤرِیُک قیمت (تُہُنٛد حصہٕ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "یَتھ گرٕ پؠٹھٕ تُہٕنٛز آمدنی: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "یَتھ گرٕ پؠٹھٕ تُہُنٛد نُقصان: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "یَتھ گرس پؠٹھ چھُنہٕ کیہہ ٹیکس: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "یہِ کیاہ ٹیکس جمع کران چھُ، وُچھنہٕ خٲطرٕ ژٕھنِو پنٕنۍ تنخواہ یا باقی آمدنی۔ 30% کٹوتی تہٕ سوٗدٕ پتہٕ چھُ گرٕ $1 ہاوان۔"),
    (r"^a loss of " + A + r"$", "$1 نُقصان"),
    (r"^income of " + A + r"$", "$1 آمدنی"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "یہِ چھُ پرٲنِس نظامس منٛز تُہُنٛد ٹیکس $1 کم کران، کیازِ نُقصانُک ₹2 لَچھ تام چھُ تُہٕنٛزِ باقی آمدنی منٛزٕ کم گژھان۔"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "یہِ چھُنہٕ پرٲنِس نظامس منٛز تُہُنٛد ٹیکس کم کران، یُس نُقصانس سٟتۍ یا بغٲر $1 چھُ۔"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "یہِ چھُ تُہٕنٛدِس ٹیکسس منٛز پرٲنِس نظامس منٛز $1 تہٕ نٔوِس منٛز $2 جمع کران۔"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "توٚہۍ چھِو $2 نظامس منٛز کُل $1 بَران$3۔"),
    (r"^, " + A + r" less than in the other$", "، بیٚیِس کھوتہٕ $1 کم"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 نُقصان۔</b> پرون نظام: یِمہِ ؤرِیہِ چھُ تُہٕنٛزِ باقی آمدنی منٛزٕ $2 کم گژھان$3۔ نۆو نظام: امہِ منٛزٕ ہیٚکہِ نہٕ کیہہ تہِ تُہٕنٛز باقی آمدنی کم کٔرِتھ، تہٕ ایکٹ چھُ امہِ ختم مانان، امہِ کِنۍ مَہ تھٲوِو کیہہ برونٛہہ نِنُک اُمید۔"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " تہٕ $1 چھُ 8 ؤری تام برونٛہہ گژھان، صرف گرٕ جایدادِ ہٕنٛزِ آمدنی منٛزٕ"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " تہٕ $1 چھُ 8 ؤری تام برونٛہہ گژھان، صرف گرٕ جایدادِ ہٕنٛزِ آمدنی منٛزٕ"),
    (r"^A loss of " + A + r"\.$", "$1 نُقصان۔"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>خٲلی آسنُک راحت۔</b> گرٕ روٗد $1 رٮ۪تھ خٲلی تہٕ کرایہٕ پیوٚو امہِ کھوتہٕ کم یوٗت یہِ اَنِتھ ہیٚکہِ ہے، امہِ کِنۍ چھُ ؤرِیُک قیمت سُہ $2 یُس توٚہۍ مِلیوٚو، سُہ $3 نہٕ یُس یہِ کمٲوِتھ ہیٚکہِ ہے۔"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>ؤرِیُک قیمت چھُ زیادٕ عدد۔</b> گرٕ ہیٚکہِ ہے $1 اَنِتھ، یُس تُہٕنٛدِ مِلمتِس $2 کھوتہٕ زیادٕ چھُ، تہٕ خٲلی آسنُک راحت چھُ صرف تیٚلہِ ییٚلہِ گرٕ ؤرِیہِ ہُنٛد کیہہ حصہٕ خٲلی روٗد۔"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>تُہٕنٛدِس کرایہٕ دارس پَزِ ٹیکس کٹُن۔</b> رٮ۪تھس ₹50,000 کھوتہٕ زیادٕ کرایہٕ: $2 پؠٹھ تقریباً $1، یُس توٚہۍ پنٕنِس رِٹَرنس منٛز کریڈٹ کلیم کٔرِو۔"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "رٮ۪تھس ₹50,000 کھوتہٕ زیادٕ کرایہٕ: $2 پؠٹھ تقریباً $1، یُس توٚہۍ پنٕنِس رِٹَرنس منٛز کریڈٹ کلیم کٔرِو۔"),
    (r"^Less pre-construction interest, part (\d) of 5$", "تعمیر برونٛہہ ہُنٛد سوٗد کم کٔرِتھ، 5 منٛزٕ حصہٕ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 رٮ۪تھ"),
    (r"^([\d.]+%) of the annual value$", "ؤرِیہِ کِس قیمتُک $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2؛ کرایہٕ چھُ رٮ۪تھس ₹50,000 کھوتہٕ زیادٕ"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "یِمہِ ؤرِیہِ کرایہٕ پؠٹھ دِتمتِس گرٕ پؠٹھٕ میٲنۍ آمدنی چھےٚ 30% کٹوتی تہٕ سوٗدٕ پتہٕ $1۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "صرف ژیٖرۍ فائل کرنہٕ سٟتۍ چھُنہٕ گرُک نُقصان منسوخ گژھان (سیکشن 121 منٛز چھُنہٕ امیُک ذِکِر)۔ مگر ژیٖرۍ فائل کرن وٲلِس تنخواہ دارس پؠٹھ چھُ نۆو نظامَس منٛز ٹیکس لگان، یَتہِ یہِ صَفہٕ نُقصان برونٛہہ گژھان چھُنہٕ مانان۔",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>وُچھِو زِ برونٛہُک نُقصان کتہِ پؠٹھٕ آو۔</b> یتھ گرس منٛز توٚہۍ پانہٕ روزان چھِو، تمِہ کِس قرضہٕ کِس سوٗدس سٟتۍ گوٚمُت نُقصان چھُنہٕ نۆو نظام منٛز کم گژھان (سیکشن 202(2)(b))۔ اگر تُہُنٛد نُقصان یُتھ آسہِ، نۆو نظامُک ٹیکس آسہِ یَتہِ ہاوَنہٕ آمتہِ کھوتہٕ زیادٕ۔",
    "Empty months, co-owners or unpaid rent":
        "خٲلی رٮ۪تھ، شریک مٲلِک یا نہٕ مِلیوٚومُت کرایہٕ",
    "Also a rent below the market":
        "بازرٕ کھوتہٕ کم کرایہٕ تہِ",
    "Earlier interest or loss":
        "برونٛہُک سوٗد یا نُقصان",
    "Before it was finished":
        "گرٕ تیار گژھنہٕ برونٛہُک",
    "Matters above ₹50,000 a month":
        "رٮ۪تھس ₹50,000 کھوتہٕ زیادٕ آسہِ تیٚلہِ چھُ اَہم",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "وُچھِو زِ برونٛہُک نُقصان کتہِ پؠٹھٕ آو۔ یتھ گرس منٛز توٚہۍ پانہٕ روزان چھِو، تمِہ کِس قرضہٕ کِس سوٗدس سٟتۍ گوٚمُت نُقصان چھُنہٕ نۆو نظام منٛز کم گژھان (سیکشن 202(2)(b))۔ اگر تُہُنٛد نُقصان یُتھ آسہِ، نۆو نظامُک ٹیکس آسہِ یَتہِ ہاوَنہٕ آمتہِ کھوتہٕ زیادٕ۔",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>بیٚاکھ مطلب۔</b> سیکشن 21(2) چھُ یہِ راحت تیٚلہِ دِوان یٚلہِ کرایہٕ “امہِ آیہِ خٲلی آسنہٕ کِنۍ” کم آسہِ۔ خٲلی رٮ۪تھ نہٕ آسنہٕ پتہٕ تہِ آسہِ ہے تُہُنٛد کرایہٕ $1 کھوتہٕ کم، امہِ کِنۍ ہیٚکہِ افسر ؤنِتھ زِ خٲلی آسُن چھُنہٕ وَجہ، تہٕ $2 ہیٚکہِ ؤرِیُک قیمت مٲنِتھ۔ یہِ صَفہٕ چھُ توٚہہِ مِلیوٚومُت کرایہٕ نِوان؛ $3خٲلی گرٕ تہٕ نہٕ مِلیوٚومتہِ کرایچ جانچ</a> چھےٚ دۄشوَے ہاوان۔"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "بیٚاکھ مطلب۔ سیکشن 21(2) چھُ یہِ راحت تیٚلہِ دِوان یٚلہِ کرایہٕ “امہِ آیہِ خٲلی آسنہٕ کِنۍ” کم آسہِ۔ خٲلی رٮ۪تھ نہٕ آسنہٕ پتہٕ تہِ آسہِ ہے تُہُنٛد کرایہٕ $1 کھوتہٕ کم، امہِ کِنۍ ہیٚکہِ افسر ؤنِتھ زِ خٲلی آسُن چھُنہٕ وَجہ، تہٕ $2 ہیٚکہِ ؤرِیُک قیمت مٲنِتھ۔ یہِ صَفہٕ چھُ توٚہہِ مِلیوٚومُت کرایہٕ نِوان؛ خٲلی گرٕ تہٕ نہٕ مِلیوٚومتہِ کرایچ جانچ چھےٚ دۄشوَے ہاوان۔"),
]
