"""Urdu page hi/rental-income-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rental.py (the form), static/t/rent-let.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="کرائے کی آمدنی پر ٹیکس کیلکولیٹر",
    title=f"کرائے کی آمدنی پر ٹیکس کیلکولیٹر: 30% کٹوتی، سود، TDS، اردو میں، {Y} | {C.SITE_NAME}",
    desc="کرائے پر دیے گھر کا کرایہ اور اخراجات درج کریں: مکان سے آمدنی یا نقصان، 30% کٹوتی، پراپرٹی ٹیکس، قرض کا سود، کرایہ دار کا TDS اور دونوں نظاموں میں ٹیکس۔",
    blurb="کرائے پر دیے گھر کا ٹیکس: 30% کٹوتی، پراپرٹی ٹیکس، قرض کا سود، نقصان، شریک مالک اور TDS، دونوں نظاموں میں۔",
    h1="کرائے کی آمدنی پر ٹیکس کیلکولیٹر",
    lede="کرائے پر دیے گھر کا کرایہ اور اس پر اپنے اخراجات درج کریں۔ آپ کو مکان کی جائیداد سے آمدنی یا نقصان ملے گا، نقصان کا کتنا حصہ ابھی کام آتا ہے، "
         "آپ کا کرایہ دار کتنا TDS کاٹ سکتا ہے، اور پرانے اور نئے نظام میں آپ کا ٹیکس۔",
    small="کرایہ مکان کی جائیداد کی آمدنی مانا گیا ہے۔ مان کر چلا گیا ہے کہ گھر رہائشی ہے، پورے ٹیکس سال کرائے پر رہا جب تک آپ کم مہینے درج نہ کریں، گھر آپ کا ہے، "
          "اور 2% یا 10% TDS کرایہ دار کی قسم پر منحصر ہے۔ بیرونِ ملک ادا کیا سود، گھر کا کاروباری استعمال اور جنس کی صورت میں کرایہ شامل نہیں ہیں۔ " + SHORT,
    secs=[("یہ کیسے کام کرتا ہے", [
        "سالانہ مالیت (annual value): گھر جتنا کرایہ لا سکتا ہے اور جو کرایہ آپ کو ملتا ہے، ان میں سے جو زیادہ ہو۔ سال کے کچھ حصے گھر خالی رہا "
        "اور کرایہ اس سے کم رہا جتنا مل سکتا تھا، تو جو کرایہ ملا وہی۔",
        "پراپرٹی ٹیکس گھٹائیں: سال میں آپ کا ادا کیا میونسپل ٹیکس گھٹتا ہے۔ کرایہ دار کا ادا کیا ٹیکس نہیں۔",
        "30% گھٹائیں: بچے ہوئے حصے کا 30%، مرمت اور دیکھ بھال کے لیے۔ کوئی بل نہیں چاہیے۔",
        "سود گھٹائیں: گھر کے قرض کا پورا سود، کوئی حد نہیں۔ گھر مکمل ہونے سے پہلے کا سود پانچ حصوں میں آتا ہے۔",
        "باقی پر ٹیکس: منافع آپ کی دیگر آمدنی میں جڑتا ہے۔ نقصان پرانے نظام میں ₹2 لاکھ تک گھٹتا ہے، نئے میں بالکل نہیں۔"]),
          ("دھیان رکھیں", [
        "30% میں ہی مرمت، کرایہ وصولی اور دیکھ بھال کا سارا خرچ شامل ہے؛ مرمت الگ سے نہ گھٹائیں۔",
        "TDS کٹا ہو تب بھی پورا کرایہ دکھائیں، پھر Form 26AS سے TDS کا کریڈٹ لیں۔",
        "فرد یا HUF کرایہ دار کرایہ ₹50,000 ماہانہ سے زیادہ ہو تو 2% کاٹتا ہے؛ کمپنی یا فرم عمارت کے لیے 10% (دفعہ 393)۔",
        "نئے نظام میں کرائے کے گھر کا نقصان آپ کی تنخواہ کا ٹیکس نہیں گھٹاتا اور ہمیشہ کے لیے چلا جاتا ہے۔ نقصان بڑا ہو تو دونوں نظاموں کا موازنہ کریں۔",
        "شریک مالکان اپنا اپنا حصہ دکھاتے ہیں، اگر ڈیڈ میں حصے لکھے ہوں اور ہر ایک نے اپنے پیسے سے ادا کیا ہو۔"])])

W = {
    "10%": "10%", "2%": "2%",
}

E = {
    # rental-income-tax-calculator: the form (tools/rental.py)
    "The rent": "کرایہ", "Rent you get each month": "ہر مہینے ملنے والا کرایہ", "From your tenant, before any TDS they cut": "کرایہ دار سے، اس کے کاٹے TDS سے پہلے",
    "Months the home was let out": "کتنے مہینے گھر کرائے پر رہا",
    "Blank means all 12. Fewer means it stood empty for part of the year": "خالی کا مطلب پورے 12۔ کم کا مطلب سال کے کچھ حصے گھر خالی رہا",
    "Rent it could fetch each month": "ہر مہینے یہ کتنا کرایہ لا سکتا ہے",
    "Only if it is more than the rent you get, for example a rent below the market. Blank: the rent you get":
        "صرف اگر یہ آپ کو ملنے والے کرائے سے زیادہ ہو، جیسے بازار سے کم کرایہ۔ خالی: جو کرایہ ملتا ہے",
    "Rent you could not recover this year": "اس سال جو کرایہ وصول نہیں ہو پایا",
    "Rent a tenant never paid, which you tried to recover. See the rules below": "جو کرایہ کرایہ دار نے کبھی نہیں دیا اور آپ نے وصول کرنے کی کوشش کی۔ شرطیں انگریزی صفحے پر ہیں",
    "Your share of the home, %": "گھر میں آپ کا حصہ، %",
    "Co-owners each report their own share. Blank means you own all of it": "ہر شریک مالک اپنا حصہ دکھاتا ہے۔ خالی کا مطلب پورا گھر آپ کا ہے",
    "What you pay": "آپ کیا ادا کرتے ہیں", "Property tax you paid this year": "اس سال آپ کا ادا کیا پراپرٹی ٹیکس",
    "Tax to the municipality, paid by you in this tax year, whatever year it was for": "میونسپلٹی کو اس ٹیکس سال میں آپ کا ادا کیا ٹیکس، چاہے وہ کسی بھی سال کا ہو",
    "Home-loan interest for the year": "سال کا ہوم لون سود",
    "For the whole home; your share is worked out for you. No cap on a let-out home": "پورے گھر کا؛ آپ کا حصہ خود بخود نکلتا ہے۔ کرائے کے گھر پر کوئی حد نہیں",
    "Interest paid before the home was finished": "گھر مکمل ہونے سے پہلے ادا کیا سود",
    "Home finished this year: part 1 of 5": "گھر اس سال مکمل ہوا: 5 میں سے حصہ 1", "Finished last year: part 2 of 5": "پچھلے سال مکمل ہوا: 5 میں سے حصہ 2",
    "Finished 2 years ago: part 3 of 5": "2 سال پہلے مکمل ہوا: 5 میں سے حصہ 3", "Finished 3 years ago: part 4 of 5": "3 سال پہلے مکمل ہوا: 5 میں سے حصہ 4",
    "Finished 4 years ago: part 5 of 5": "4 سال پہلے مکمل ہوا: 5 میں سے حصہ 5",
    "It is claimed in five equal parts from the year the home is finished": "یہ گھر مکمل ہونے والے سال سے پانچ برابر حصوں میں گھٹتا ہے",
    "Total interest paid before it was finished": "مکمل ہونے سے پہلے ادا کیا کل سود", "All of it, from your lender’s certificates": "پورا، آپ کے قرض دہندہ کے سرٹیفکیٹس سے",
    "House property loss brought forward": "آگے لایا گیا مکان کی جائیداد کا نقصان",
    "From earlier tax years, up to 8 years back; used against this year’s rent first": "پچھلے ٹیکس سالوں سے، 8 سال پیچھے تک؛ پہلے اس سال کے کرائے سے گھٹتا ہے",
    "Your tenant": "آپ کا کرایہ دار", "Who pays you rent": "آپ کو کرایہ کون دیتا ہے", "An individual or HUF": "کوئی فرد یا HUF",
    "A company, firm or audited business": "کوئی کمپنی، فرم یا آڈٹ والا کاروبار", "Decides the TDS rate, if any": "اسی سے TDS کی شرح طے ہوتی ہے، اگر لگے",
    "Your other income, to work out the tax": "ٹیکس نکالنے کے لیے آپ کی دیگر آمدنی", "Other income a year": "سال کی دیگر آمدنی",
    "Old-regime deductions": "پرانے نظام کی کٹوتیاں",
    "80C, 80D, NPS and the rest, for the old regime only": "80C، 80D، NPS اور باقی، صرف پرانے نظام کے لیے",
    "80C, 80D, NPS and the rest (now sections 123 to 154), for the old regime only": "80C، 80D، NPS اور باقی (اب دفعہ 123 سے 154)، صرف پرانے نظام کے لیے",  # R62 section numbers: add-only
    # rental-income-tax-calculator: results (static/t/rent-let.js)
    "Enter the rent you get each month.": "ہر مہینے ملنے والا کرایہ درج کریں۔",
    "Your share should be more than 0% and at most 100%.": "آپ کا حصہ 0% سے زیادہ اور زیادہ سے زیادہ 100% ہونا چاہیے۔",
    "Months let out should be between 0 and 12.": "کرائے کے مہینے 0 سے 12 کے درمیان ہونے چاہئیں۔",
    "Enter the monthly rent you get, or the interest and property tax you pay, to see your income from the house.":
        "مکان سے اپنی آمدنی دیکھنے کے لیے ملنے والا ماہانہ کرایہ، یا اپنا ادا کیا سود اور پراپرٹی ٹیکس درج کریں۔",
    "The rent you couldn’t recover is more than the rent for the months it was let. Check the two figures.":
        "جو کرایہ وصول نہیں ہوا وہ کرائے کے مہینوں کے کرائے سے زیادہ ہے۔ دونوں اعداد جانچیں۔",
    "In the new regime the loss can’t reduce your other income, so your tax there is unchanged.":
        "نئے نظام میں نقصان آپ کی دیگر آمدنی نہیں گھٹا سکتا، اس لیے وہاں آپ کا ٹیکس نہیں بدلتا۔",
    "Vacancy relief.": "خالی رہنے کی راحت۔", "The annual value is the higher figure.": "سالانہ مالیت بڑا عدد ہے۔",
    "Your tenant should cut tax.": "آپ کے کرایہ دار کو ٹیکس کاٹنا چاہیے۔",
    "Annual value": "سالانہ مالیت (annual value)", "Annual value, your share": "سالانہ مالیت، آپ کا حصہ",
    "Less property tax you paid": "منہا: آپ کا ادا کیا پراپرٹی ٹیکس", "Less 30% standard deduction": "منہا: 30% معیاری کٹوتی",
    "Less home-loan interest": "منہا: ہوم لون کا سود", "Less loss brought forward": "منہا: آگے لایا گیا نقصان",
    "Loss from house property": "مکان کی جائیداد سے نقصان", "Income or loss from house property": "مکان کی جائیداد سے آمدنی یا نقصان",
    "Carried forward, old regime": "آگے لے جایا گیا، پرانا نظام",
    "Earlier loss still to carry forward": "پہلے کا نقصان جو ابھی آگے جانا ہے", "New regime tax": "نئے نظام کا ٹیکس",
    "TDS your tenant may cut": "کرایہ دار جو TDS کاٹ سکتا ہے",
    "Rent for the year": "سال کا کرایہ", "Less rent you couldn’t recover": "منہا: جو کرایہ وصول نہیں ہوا",
    "Left out if the tenant defaulted and you took the steps the rules ask": "چھوڑا گیا، اگر کرایہ دار نے نہیں دیا اور آپ نے قواعد میں بتائے قدم اٹھائے",
    "Rent it could fetch": "یہ کتنا کرایہ لا سکتا ہے",
    "Empty part of the year and the rent is lower, so the rent received": "سال کے کچھ حصے خالی رہا اور کرایہ کم ہے، اس لیے ملا ہوا کرایہ",
    "The higher of the rent it could fetch and the rent received": "جتنا کرایہ لا سکتا ہے اور جو ملا، ان میں سے زیادہ",
    "Your share": "آپ کا حصہ", "Less property tax paid": "منہا: ادا کیا پراپرٹی ٹیکس",
    "Tax you paid to the local body in the year": "سال میں مقامی ادارے کو آپ کا ادا کیا ٹیکس",
    "Tax you paid to the local body in the year, your share": "سال میں مقامی ادارے کو آپ کا ادا کیا ٹیکس، آپ کا حصہ",
    "Net annual value": "خالص سالانہ مالیت", "Less 30%": "منہا: 30%", "A flat allowance for repairs; no bills needed": "مرمت کی سیدھی چھوٹ؛ کوئی بل نہیں چاہیے",
    "Less interest": "منہا: سود", "In full for a let-out home": "کرائے کے گھر پر پورا", "In full for a let-out home, your share": "کرائے کے گھر پر پورا، آپ کا حصہ",
    "Less pre-construction interest": "منہا: تعمیر سے پہلے کا سود",
    "Set off against house property income only": "صرف مکان کی جائیداد کی آمدنی سے گھٹتا ہے", "A minus sign is a loss": "منفی کا مطلب نقصان",
    "Set off this year, old regime": "اس سال گھٹا، پرانا نظام", "Up to ₹2 lakh against other income (section 109)": "دیگر آمدنی سے ₹2 لاکھ تک (دفعہ 109)",
    "Carried forward": "آگے لے جایا گیا", "Up to 8 years, against house property income (section 110)": "8 سال تک، مکان کی جائیداد کی آمدنی سے (دفعہ 110)",
    "Old regime tax without the house": "مکان کے بغیر پرانے نظام کا ٹیکس", "New regime tax without the house": "مکان کے بغیر نئے نظام کا ٹیکس",
    "A loss can’t reduce other income": "نقصان دیگر آمدنی نہیں گھٹا سکتا",
    "Rent from a shop or office you own is house property income too, unless you run a business from it yourself.":
        "آپ کی دکان یا دفتر کا کرایہ بھی مکان کی جائیداد کی آمدنی ہے، جب تک آپ وہاں خود کاروبار نہ چلائیں۔",
    "To use the old regime a salaried person must file by the due date.":
        "پرانا نظام لینے کے لیے تنخواہ دار کو آخری تاریخ تک ریٹرن بھرنا ہوگا۔",
    "Co-owners each report their own share, if the deed shows the shares and each paid from their own money.":
        "ہر شریک مالک اپنا حصہ دکھاتا ہے، اگر ڈیڈ میں حصے لکھے ہوں اور ہر ایک نے اپنے پیسے سے ادا کیا ہو۔",
    "TDS is tax paid in advance: it is credited against your tax and shows in Form 26AS and your AIS. It is cut on the whole rent, so with co-owners it is split between you.":
        "TDS پہلے سے ادا کیا ٹیکس ہے: یہ آپ کے ٹیکس میں کریڈٹ ہوتا ہے اور Form 26AS اور آپ کے AIS میں دکھتا ہے۔ یہ پورے کرائے پر کٹتا ہے، اس لیے شریک مالکان میں بٹتا ہے۔",
    "Old regime": "پرانا نظام", "New regime": "نیا نظام", "House saves": "مکان سے بچت", "House adds": "مکان سے اضافہ",
    "Loss set off": "گھٹایا گیا نقصان", "Loss used": "کام آیا نقصان",
    "Item": "مد", "Amount": "رقم", "Property tax": "پراپرٹی ٹیکس", "30% deduction": "30% کٹوتی", "Annual value (your share)": "سالانہ مالیت (آپ کا حصہ)",
}

P = [
    # rental-income-tax-calculator
    (r"^Your income from this house: <em>" + A + r"</em>$", "اس مکان سے آپ کی آمدنی: <em>$1</em>"),
    (r"^Your loss from this house: <em>" + A + r"</em>$", "اس مکان سے آپ کا نقصان: <em>$1</em>"),
    (r"^Nothing is taxed on this house: <em>" + A + r"</em>$", "اس مکان پر کچھ قابلِ ٹیکس نہیں: <em>$1</em>"),
    (r"^Add your salary or other income to see the tax it adds\. The house shows (a loss of " + A + r"|income of " + A + r") after the 30% deduction and interest\.$",
     "یہ کتنا ٹیکس جوڑتا ہے، یہ دیکھنے کے لیے اپنی تنخواہ یا دیگر آمدنی درج کریں۔ 30% کی کٹوتی اور سود کے بعد مکان سے $1 ہے۔"),
    (r"^a loss of " + A + r"$", "$1 کا نقصان"),
    (r"^income of " + A + r"$", "$1 کی آمدنی"),
    (r"^(It (?:cuts|doesn’t lower|adds) .+?\.) (In the new regime the loss .+?\.|You pay .+)$", "$1 $2"),
    (r"^(In the new regime the loss can’t reduce your other income, so your tax there is unchanged\.) (You pay .+)$", "$1 $2"),
    (r"^It cuts your tax in the old regime by " + A + r", as up to ₹2 lakh of the loss comes off your other income\.$",
     "پرانے نظام میں یہ آپ کا ٹیکس $1 گھٹاتا ہے، کیونکہ نقصان کا ₹2 لاکھ تک آپ کی دیگر آمدنی سے گھٹتا ہے۔"),
    (r"^It doesn’t lower your tax in the old regime, which is " + A + r" with or without the loss\.$",
     "پرانے نظام میں یہ آپ کا ٹیکس نہیں گھٹاتا، جو نقصان کے ساتھ یا بغیر $1 ہے۔"),
    (r"^It adds " + A + r" to your tax in the old regime and " + A + r" in the new\.$", "یہ پرانے نظام میں آپ کے ٹیکس میں $1 اور نئے میں $2 جوڑتا ہے۔"),
    (r"^You pay " + A + r" in all in the (old|new) regime((?:, " + A + r" less than in the other)?)\.$", "آپ کل $1 ادا کرتے ہیں ($2 نظام)$3۔"),
    (r"^, " + A + r" less than in the other$", "، دوسرے نظام سے $1 کم"),
    (r"^(<b>(?:A loss of|Vacancy relief|The annual value is the higher).+?) (<b>Your tenant should cut tax\.</b>.+)$", "$1 $2"),
    (r"^<b>A loss of " + A + r"\.</b> Old regime: " + A + r" comes off your other income this year((?: and " + A
     + r" carries forward for 8 years, against house property income only)?)\. New regime: none of it can reduce your other income, and the Act treats it as used up, so plan on carrying nothing forward\.$",
     "<b>$1 کا نقصان۔</b> پرانا نظام: اس سال $2 آپ کی دیگر آمدنی سے گھٹتا ہے$3۔ نیا نظام: اس کا کچھ بھی آپ کی دیگر آمدنی نہیں گھٹا سکتا، اور ایکٹ اسے ختم مانتا ہے، "
     "اس لیے کچھ بھی آگے نہ مان کر چلیں۔"),
    (r"^ and " + A + r" carries forward for 8 years, against house property income only$", " اور $1 8 سال آگے جاتا ہے، صرف مکان کی جائیداد کی آمدنی سے گھٹنے کے لیے"),
    (r"^and " + A + r" carries forward for 8 years, against house property income only$", " اور $1 8 سال آگے جاتا ہے، صرف مکان کی جائیداد کی آمدنی سے گھٹنے کے لیے"),
    (r"^A loss of " + A + r"\.$", "$1 کا نقصان۔"),
    (r"^<b>Vacancy relief\.</b> The home stood empty for ([\d.]+) months and the rent fell below what it could fetch, so the annual value is the "
     + A + r" you received, not the " + A + r" it could earn\.$",
     "<b>خالی رہنے کی راحت۔</b> گھر $1 مہینے خالی رہا اور کرایہ اس سے کم رہا جتنا مل سکتا تھا، اس لیے سالانہ مالیت آپ کو ملا $2 ہے، نہ کہ $3 جو یہ کما سکتا تھا۔"),
    (r"^<b>The annual value is the higher figure\.</b> The home could fetch " + A + r", more than the " + A
     + r" you got, and vacancy relief applies only if the home was empty for part of the year\.$",
     "<b>سالانہ مالیت بڑا عدد ہے۔</b> گھر $1 لا سکتا تھا، آپ کو ملے $2 سے زیادہ، اور خالی رہنے کی راحت تبھی ملتی ہے جب گھر سال کے کچھ حصے خالی رہا ہو۔"),
    (r"^<b>Your tenant should cut tax\.</b> Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "<b>آپ کے کرایہ دار کو ٹیکس کاٹنا چاہیے۔</b> مہینے میں ₹50,000 سے زیادہ کرایہ: $2 پر تقریباً $1، جس کا کریڈٹ آپ اپنے ریٹرن میں لیتے ہیں۔"),
    (r"^Rent above ₹50,000 a month: about " + A + r" at (10%|2%), which you claim as credit in your return\.$",
     "مہینے میں ₹50,000 سے زیادہ کرایہ: $2 پر تقریباً $1، جس کا کریڈٹ آپ اپنے ریٹرن میں لیتے ہیں۔"),
    (r"^Less pre-construction interest, part (\d) of 5$", "منہا: تعمیر سے پہلے کا سود، 5 میں سے حصہ $1"),
    (r"^" + A + r" × ([\d.]+) months$", "$1 × $2 مہینے"),
    (r"^([\d.]+%) of the annual value$", "سالانہ مالیت کا $1"),
    (r"^" + A + r" × (10%|2%); the rent is more than ₹50,000 a month$", "$1 × $2؛ کرایہ مہینے میں ₹50,000 سے زیادہ ہے"),
    (r"^My income from a let-out house this year is " + A + r" after the 30% deduction and interest\.$",
     "30% کی کٹوتی اور سود کے بعد اس سال کرائے کے مکان سے میری آمدنی $1 ہے۔"),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Filing late does not by itself cancel a house loss (section 121 does not list it). But a salaried person who files late is taxed in the new regime, where this page treats the loss as not carried forward.":
        "صرف دیر سے ریٹرن بھرنے سے مکان کا نقصان منسوخ نہیں ہوتا (دفعہ 121 میں اس کا ذکر نہیں)۔ مگر دیر سے بھرنے والے تنخواہ دار پر نئے نظام میں ٹیکس لگتا ہے، جہاں یہ صفحہ نقصان کو آگے جاتا نہیں مانتا۔",
    "<b>Check where the earlier loss came from.</b> The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "<b>دیکھیں کہ پہلے کا نقصان کہاں سے آیا۔</b> جس گھر میں آپ خود رہتے ہیں، اس کے قرض کے سود سے ہوا نقصان نئے نظام میں نہیں گھٹتا (دفعہ 202(2)(b))۔ آپ کا نقصان ایسا ہو، تو نئے نظام کا ٹیکس یہاں دکھائے سے زیادہ ہوگا۔",
    "Empty months, co-owners or unpaid rent":
        "خالی مہینے، شریک مالک یا نہ ملا کرایہ",
    "Also a rent below the market":
        "بازار سے کم کرایہ بھی",
    "Earlier interest or loss":
        "پہلے کا سود یا نقصان",
    "Before it was finished":
        "گھر مکمل ہونے سے پہلے کا",
    "Matters above ₹50,000 a month":
        "مہینے میں ₹50,000 سے اوپر ہو تو اہم ہے",
    "Check where the earlier loss came from. The new regime does not allow a loss that came from loan interest on a home you live in (section 202(2)(b)). If yours did, the new-regime tax will be higher than shown here.":
        "دیکھیں کہ پہلے کا نقصان کہاں سے آیا۔ جس گھر میں آپ خود رہتے ہیں، اس کے قرض کے سود سے ہوا نقصان نئے نظام میں نہیں گھٹتا (دفعہ 202(2)(b))۔ آپ کا نقصان ایسا ہو، تو نئے نظام کا ٹیکس یہاں دکھائے سے زیادہ ہوگا۔",
})
P += [
    (r"^<b>Another reading\.</b> Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the (<a [^>]+>)vacancy and unpaid rent checker</a> shows both\.$",
     "<b>ایک اور تشریح۔</b> دفعہ 21(2) یہ راحت تب دیتی ہے جب کرایہ “اس طرح خالی رہنے کی وجہ سے” کم ہو۔ خالی مہینوں کے بغیر بھی آپ کا کرایہ $1 سے کم رہتا، اس لیے افسر کہہ سکتا ہے کہ خالی رہنا وجہ نہیں، اور $2 کو سالانہ مالیت مان سکتا ہے۔ یہ صفحہ آپ کو ملا کرایہ لیتا ہے؛ $3خالی رہنے اور نہ ملے کرائے کی جانچ</a> دونوں دکھاتی ہے۔"),
    (r"^(−?₹[\d,.]+)nother reading\. Section 21\(2\) gives the relief when the rent is lower “owing to such vacancy”\. Your rent would be below (−?₹[\d,.]+) even with no empty months, so an officer could say vacancy isn’t the reason and use (−?₹[\d,.]+) as the annual value\. This page uses the rent you got; the vacancy and unpaid rent checker shows both\.$",
     "ایک اور تشریح۔ دفعہ 21(2) یہ راحت تب دیتی ہے جب کرایہ “اس طرح خالی رہنے کی وجہ سے” کم ہو۔ خالی مہینوں کے بغیر بھی آپ کا کرایہ $1 سے کم رہتا، اس لیے افسر کہہ سکتا ہے کہ خالی رہنا وجہ نہیں، اور $2 کو سالانہ مالیت مان سکتا ہے۔ یہ صفحہ آپ کو ملا کرایہ لیتا ہے؛ خالی رہنے اور نہ ملے کرائے کی جانچ دونوں دکھاتی ہے۔"),
]
