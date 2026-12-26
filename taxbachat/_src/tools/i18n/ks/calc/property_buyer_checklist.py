"""ks page ks/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='جایداد ہیٚنہٕ وٲلِس ہٕنٛز ٹیکس چیک لِسٹ',
    title='گرٕ ہیٚنہٕ وِزِ ٹیکسٕچ چیک لِسٹ: TDS، سٹامپ ڈیوٹی قیمت تہٕ نقد' + " | " + C.SITE_NAME,
    desc='گرٕ، فلیٹ یا پلاٹ ہیوان چھِو؟ کٹنُک TDS تہٕ جمع کرنٕچ تٲریخ، سٹامپ ڈیوٹی قیمتُک فرق، نقدٕچ حد تہٕ NRI کِننہٕ وٲلِس ہُنٛد قاعدٕ وُچھِو۔',
    blurb='گرٕ یا پلاٹ ہیوان چھِو: کٹنُک TDS تہٕ جمع کرنٕچ تٲریخ، سٹامپ ڈیوٹی قیمتُک فرق، نقدٕچ حد تہٕ NRI کِننہٕ وٲلِس ہُنٛد قاعدٕ۔',
    h1='جایداد ہیٚنہٕ وٲلِس ہٕنٛز ٹیکس چیک لِسٹ',
    lede='گرٕ، فلیٹ یا پلاٹ ہیوان چھِو؟ قیمت، سٹامپ ڈیوٹی قیمت تہٕ اداییگی ہٕنٛز تٲریخ درج کٔرِو۔ کوٚتاہ TDS کٹُن چھُ تہٕ کر تام جمع کرُن چھُ، سٹامپ ڈیوٹی قیمتُک فرق چھا توٚہنٛز آمدنی، نقد ہیٚکہِ چلِتھ کہِ نہٕ، تہٕ اگر کِننہٕ وول غٲر رہائشی آسہِ تیٚلہِ کیاہ بدلان چھُ، یہِ یِیہِ نظرِ۔',
    small='تمہِ شخصٕ خٲطرٕ یُس 1 اپریل 2026 پؠٹھٕ بیٚیہِ شخصہٕ نِشہِ زمین یا عمارت (زرٲعتی زمین نہٕ) ہیوان چھُ۔ TDS، فرق تہٕ نقدُک قاعدٕ چھِ یتھ سایٹس پؠٹھ جایداد TDS، NRI جایداد TDS، سٹامپ ڈیوٹی قیمت فرق تہٕ نقد قاعدٕ کیلکولیٹرو سٍتۍ کڈنہٕ یِوان۔' + ' ' + SHORT,
    secs=[
        ('چیک لِسٹ کِتھہٕ پٲٹھۍ چھےٚ بَنان', [
            'گۄڈٕ نِیِو کِننہٕ وٲلِس ہُنٛد PAN۔ PAN نہٕ آسنہٕ کِنۍ چھُ TDS کم از کم 20% (دفعہ 397(2))۔ رہائشی کِننہٕ وول: قیمت یا سٹامپ ڈیوٹی قیمتہِ منٛزٕ یُس زیادٕ آسہِ تمیُک 1%، ییٚلہِ یِمَو منٛزٕ کانٛہہ ₹50 لَچھ یا زیادٕ آسہِ (دفعہ 393(1)، جدول نمبر 3(i)، پرون 194-IA؛ Note 3، فنانس ایکٹ، 2026 مطٲبق بدلیومُت)۔',
            'کٹوتی ہُنٛد رٮ۪تھ ختم گژھنہٕ پؠٹھٕ ترٛٲہن دۄہن اَندر ای فائلنگ پورٹلس پؠٹھ Form 141 ذٔریعہٕ جمع کٔرِو TDS (قاعدٕ 218(3))، تہٕ امہِ پتہٕ پانٛژٕہن دۄہن اَندر دِیِو کِننہٕ وٲلِس Form 132۔ TAN چھُنہٕ ضروری۔ غٲر رہائشی کِننہٕ وول: پوٗرِس قیمتس پؠٹھ کیپٹل گینٕچ شرح، سرچارج تہٕ سیس سٍتۍ، ₹50 لَچھٕچ کانٛہہ حد نہٕ (دفعہ 393(2)، پرون 195)۔',
        ]),
        ('سٹامپ ڈیوٹی قیمتُک فرق تہٕ نقد', [
            'اگر سٹامپ ڈیوٹی قیمت قیمتہِ کھوتہٕ، ₹50,000 تہٕ قیمتہِ ہٕنٛدِس 10% منٛزٕ یُس زیادٕ آسہِ تمہِ کھوتہٕ تہِ زیادٕ آسہِ، تیٚلہِ چھُ سورُے فرق توٚہنٛز بیٚیَن ذٔریعَن نِشہِ آمدنی (دفعہ 92(2)(m)، پرون 56(2)(x))۔ رِشتہٕ دارٕ سٕنٛزِ خریدارۍ پؠٹھ چھُنہٕ یہِ قاعدٕ لاگوٗ۔',
            'کِننہٕ وول ہیٚکہِ نہٕ جایدادِ خٲطرٕ ₹20,000 یا زیادٕ نقد ہٮ۪تھ، ایڈوانس تہِ نہٕ (دفعہ 185؛ دفعہ 189(c) منٛز “specified sum”)، نتہٕ ہیٚکہِ تس پؠٹھ تیوٗت جُرمانہٕ لٔگِتھ (دفعہ 450)۔ اکاؤنٹ پیئی چیک، ڈرافٹ یا بینک ٹرانسفر سٍتۍ دِیِو۔',
        ]),
        ('مِثال', [
            'آشا چھےٚ اکھ رہائشی سٕنٛدِ نِشہِ ₹80,00,000 منٛز فلیٹ ہیوان تہٕ 20 اگست 2026 رجسٹری کران۔ سٹامپ ڈیوٹی قیمت چھےٚ ₹92,00,000۔ TDS زیادٕ رقمہِ ہُنٛد 1%: ₹92,000؛ کِننہٕ وٲلِس ₹79,08,000۔ Form 141 سٍتۍ 30 ستمبر 2026 تام جمع، Form 132 15 اکتوبر 2026 تام۔ فرق ₹12,00,000، ₹8,00,000 کھوتہٕ زیادٕ: یہِ چھےٚ 2026-27 منٛز تمِہٕنٛز آمدنی۔',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'سودا',
    'The seller is':
        'کِننہٕ وول چھُ',
    'Resident in India':
        'ہِندوستانُک رہائشی',
    'Non-resident (NRI)':
        'غٲر رہائشی (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ٹیکسٕکہِ لِحاظہٕ، شہریت نہٕ۔ کِننہٕ وول غٲر رہائشی آسنہٕ کِنۍ TDS الگ',
    'Price you pay':
        'یۄس قیمت توٚہۍ دِوان چھِو',
    'All of it: the token, the advances and the rest':
        'پوٗرٕ: ٹوکن، ایڈوانس تہٕ باقی',
    'Stamp duty value':
        'سٹامپ ڈیوٹی قیمت',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'رجسٹرار یۄس سرکٲری قیمت نیوان چھُ۔ قیمتہِ برابر آسہِ تیٚلہِ تھٲوِو خٲلی',
    'Date you pay':
        'اداییگی ہٕنٛز تٲریخ',
    'The registration date, or the day you pay most of the price':
        'رجسٹری ہٕنٛز تٲریخ، یا یتھ دۄہ قیمتُک زیادٕ حصہٕ دِوان چھِو',
    'The seller has not given me a PAN':
        'کِننہٕ وٲلۍ چھُنہٕ مےٚ PAN دیوٚت',
    'Paid in cash':
        'نقد دِتمُت',
    'Any part of the price, the token or an advance, in cash':
        'قیمت، ٹوکن یا ایڈوانسُک کانٛہہ تہِ حصہٕ، نقد',
    'Agreement signed before registration':
        'رجسٹری برونٛہہ گومُت معاہدٕ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'قیمت مقرر کرن وول معاہدٕ اوس رجسٹری برونٛہٕم تٲریخِ گومُت',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'قیمتُک کینٛہہ حصہٕ اوس معاہدٕچہِ تٲریخِ یا برونٛہہ اکاؤنٹ پیئی چیک، ڈرافٹ یا بینک ٹرانسفر سٍتۍ دِنہٕ آمُت',
    'Stamp duty value on the agreement date':
        'معاہدٕچہِ تٲریخِ سٹامپ ڈیوٹی قیمت',
    'Used instead of the value above when both boxes are ticked':
        'دۄشوٕنی خانن پؠٹھ نِشان آسنہٕ کِنۍ چھُ ہیٚرِمہِ قیمتہِ بدلہٕ یہِ نِنہٕ یِوان',
    'You and the seller':
        'توٚہۍ تہٕ کِننہٕ وول',
    'I am buying from a relative':
        'بہٕ چھُس/چھیس کانٛسہِ رِشتہٕ دارٕ نِشہِ ہیوان',
    'Your other taxable income this year':
        'یَتھ ؤری توٚہنٛز باقی ٹیکس لایق آمدنی',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'کٹوتیو پتہٕ۔ صرف سٹامپ ڈیوٹی قیمتہِ ہٕنٛدِس فرقس پؠٹھ ٹیکسُک اَندازٕ لاگنہٕ خٲطرٕ',
    'A non-resident seller has owned it':
        'غٲر رہائشی کِننہٕ وٲلِس نِشہِ کوٚتہٕ کالہٕ پؠٹھٕ چھےٚ یہِ',
    'More than 24 months':
        '24 رٮ۪تَو کھوتہٕ زیادٕ',
    '24 months or less':
        '24 رٮ۪تھ یا کم',
    'Your purchase':
        'توٚہنٛز خریداری',
    'Enter the price you pay to see your checklist.':
        'پنٕنۍ چیک لِسٹ وُچھنہٕ خٲطرٕ یۄس قیمت توٚہۍ دِوان چھِو سۄ درج کٔرِو۔',
    'TDS on each payment, with joint buyers or sellers':
        'پرٛتھ اداییگی پؠٹھ TDS، شریک ہیٚنہٕ وٲلۍ یا کِننہٕ وٲلۍ سٍتۍ',
    'Check the date you pay.':
        'اداییگی ہٕنٛز تٲریخ جانٛچِو۔',
    'Seller':
        'کِننہٕ وول',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'کِننہٕ وٲلۍ چھُنہٕ PAN دیوٚت: قاعدٕ 217 کۍ تفصیل نہٕ دِنہٕ کِنۍ ہیٚکہِ زیادٕ شرح لٔگِتھ۔ یِم مَنٛگِو لیوٚکھِتھ۔',
    'Check the seller’s PAN before the first payment.':
        'گۄڈنِچ اداییگی برونٛہہ جانٛچِو کِننہٕ وٲلِس ہُنٛد PAN۔',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS چھُ سٹامپ ڈیوٹی قیمتہِ پؠٹھ، کیازِ سۄ چھےٚ قیمتہِ کھوتہٕ زیادٕ۔',
    'TDS rate':
        'TDS شرح',
    'TDS to deduct':
        'کٹنُک TDS',
    'You pay the seller':
        'توٚہۍ دِوان چھِو کِننہٕ وٲلِس',
    'Deposit the TDS by':
        'TDS جمع کرنٕچ آخری تٲریخ',
    'Give the seller Form 132 by':
        'کِننہٕ وٲلِس Form 132 دِنٕچ آخری تٲریخ',
    'File Form 144 by':
        'Form 144 بَرنٕچ آخری تٲریخ',
    'Give the seller Form 131 by':
        'کِننہٕ وٲلِس Form 131 دِنٕچ آخری تٲریخ',
    'Enter the date you pay to see the deposit dates.':
        'جمع کرنٕچہٕ تٲریخہٕ وُچھنہٕ خٲطرٕ درج کٔرِو اداییگی ہٕنٛز تٲریخ۔',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'رِشتہٕ دارٕ نِشہِ خریداری: سٹامپ ڈیوٹی قیمتُک فرق چھُنہٕ توٚہنٛز آمدنی (دفعہ 92(3))۔',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'رجسٹرارس نِشہِ پرٛژھِو سٹامپ ڈیوٹی قیمت: اگر یہِ قیمتہِ کھوتہٕ حدٕ کھوتہٕ زیادٕ ہیٚور آسہِ، تیٚلہِ چھُ فرق توٚہنٛز آمدنی۔',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'معاہدٕچہِ تٲریخِ ہٕنٛز سٹامپ ڈیوٹی قیمت چھےٚ نِنہٕ آمٕژ: معاہدٕ اوس برونٛہہ گومُت تہٕ کینٛہہ اداییگی آیہِ بینکہٕ ذٔریعہٕ۔',
    'The stamp duty value is not above the price: no income to declare.':
        'سٹامپ ڈیوٹی قیمت چھُنہٕ قیمتہِ کھوتہٕ زیادٕ: ہاونہٕ خٲطرٕ کانٛہہ آمدنی نہٕ۔',
    'Stamp duty value above the price':
        'قیمتہِ کھوتہٕ زیادٕ سٹامپ ڈیوٹی قیمت',
    'Limit for the gap':
        'فرقٕچ حد',
    'Income to declare':
        'ہاونٕچ آمدنی',
    'Estimated extra tax, with cess':
        'اَندازاً اِضٲفی ٹیکس، سیس سٍتۍ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'اِضٲفی ٹیکس چھُ توٚہنٛزِ درج کرنہٕ آمژِ باقی آمدنی پؠٹھٕ سلیب شرحن پؠٹھ اکھ اَندازٕ۔',
    'Cash limit (section 185)':
        'نقدٕچ حد (دفعہ 185)',
    'The cash is more than the price: check the figures.':
        'نقد چھُ قیمتہِ کھوتہٕ زیادٕ: اعداد جانٛچِو۔',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS چھُ پرٛتھ اداییگی منٛزٕ کٹنہٕ یِوان۔ ہیٚرِمہٕ تٲریخہٕ چھےٚ توٚہنٛزِ درج کرنہٕ آمژِ تٲریخِ ہٕنٛزِ اداییگی خٲطرٕ؛ بیٚیِس رٮ۪تس منٛز دِنہٕ آمتس ٹوکنس یا قسطِ چھےٚ پنٕنۍ تٲریخہٕ۔',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'اگر کِننہٕ وول کِنٕنہٕ برونٛہہ کم کٹوتی ہٕنٛز سند (Form 128) نِیہِ، تیٚلہِ ہیٚکہِ یہِ TDS کم گٔژھِتھ۔',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'اعداد چھِ یتھ سایٹس پؠٹھ TDS، سٹامپ ڈیوٹی قیمت تہٕ نقد قاعدٕ کیلکولیٹرو سٍتۍ کڈنہٕ آمٕتۍ۔ یہِ چھےٚ معلومات، مشورٕ نہٕ۔',
    'Your checklist':
        'توٚہنٛز چیک لِسٹ',
    'Download calendar file (.ics)':
        'کیلنڈر فائل (.ics) ڈاؤن لوڈ کٔرِو',
    'No TDS to deduct':
        'کانٛہہ TDS کٹُن نہٕ',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'کٹنُک TDS: $1$2$3، $4 تام جمع کٔرِو'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'کٹنُک TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'توٚہۍ چھِو کِننہٕ وٲلِس $1 دِوان۔'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'توٚہۍ چھِو کِننہٕ وٲلِس $1 دِوان۔ اَکہِ بیٚیہِ کتھِ پؠٹھ چھُ قدم تُلُن: چیک لِسٹ وُچھِو۔'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'توٚہۍ چھِو کِننہٕ وٲلِس $1 دِوان۔ زٕ بیٚیہِ کتھَن پؠٹھ چھُ قدم تُلُن: چیک لِسٹ وُچھِو۔'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'یہِ چیک لِسٹ چھےٚ انکم ٹیکس ایکٹ، 2025 مطٲبق $1 پؠٹھٕ سپدن وٲلِس اداییگیو خٲطرٕ۔'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'کِننہٕ وٲلۍ چھُنہٕ PAN دیوٚت، امہِ موجوٗب چھُ TDS $1 (دفعہ 397(2))۔ اداییگی برونٛہہ مَنٛگِو PAN۔'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'یہِ توٚہۍ دِوان چھِو تمہِ منٛزٕ کٹِو $1 TDS، ٹوکن تہٕ ایڈوانس شٲمِل۔'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'TDS نہٕ: قیمت تہٕ سٹامپ ڈیوٹی قیمت دۄشوٕنی چھےٚ $1 کھوتہٕ کم۔'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS کٹِو (پوٗرِس قیمتس ہُنٛد $2): کِننہٕ وول چھُ غٲر رہائشی، امہِ موجوٗب $3 نہٕ، کیپٹل گینٕچ شرح چھےٚ لگان۔'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ای فائلنگ پورٹلس پؠٹھ Form 141 (Schedule E) ذٔریعہٕ $1 تام کٔرِو TDS جمع۔'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ای فائلنگ پورٹلس پؠٹھ Form 141 ذٔریعہٕ $1 تام کٔرِو TDS جمع۔ TAN چھُنہٕ ضروری۔'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 تام دِیِو کِننہٕ وٲلِس Form 132۔'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN نِیِو، $1 تام کٔرِو TDS جمع تہٕ $2 تام بَرِو Form 144۔'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 تام دِیِو کِننہٕ وٲلِس Form 131۔'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'سٹامپ ڈیوٹی قیمت چھےٚ قیمتہِ کھوتہٕ $1 زیادٕ، $2 حدٕ کھوتہٕ زیادٕ: $4 کِس ریٹرنس منٛز ہٲوِو $3 بیٚیَن ذٔریعَن نِشہِ آمدنی ہِشہِ (دفعہ 92(2)(m))۔'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'کِنٕنہٕ وِزِ آسہِ توٚہنٛز لاگت سٹامپ ڈیوٹی قیمت، $1۔'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ریٹرنٕچ آخری تٲریخ $1: فرق ہٲوِو بیٚیَن ذٔریعَن نِشہِ آمدنی ہِشہِ۔'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'سٹامپ ڈیوٹی قیمت چھےٚ قیمتہِ کھوتہٕ $1 زیادٕ، $2 حدٕ اَندر: ہاونہٕ خٲطرٕ کانٛہہ آمدنی نہٕ۔'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 نقد، $2 کھوتہٕ کم (دفعہ 185)۔ باقی دِیِو اکاؤنٹ پیئی چیک، ڈرافٹ یا بینک ٹرانسفر سٍتۍ۔'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 نقدٕچ اِجازَت نہٕ: کِننہٕ وول ہیٚکہِ نہٕ جایدادِ خٲطرٕ $2 یا زیادٕ نقد ہٮ۪تھ، ایڈوانس تہِ نہٕ (دفعہ 185)۔ اکاؤنٹ پیئی چیک، ڈرافٹ یا بینک ٹرانسفر سٍتۍ دِیِو۔'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'اکاؤنٹ پیئی چیک، ڈرافٹ یا بینک ٹرانسفر سٍتۍ دِیِو: کِننہٕ وول ہیٚکہِ نہٕ جایدادِ خٲطرٕ $1 یا زیادٕ نقد ہٮ۪تھ (دفعہ 185)۔'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
