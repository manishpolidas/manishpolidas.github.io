"""ur page ur/property-buyer-checklist/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/property_buyer.py (the form) and static/t/property-buyer.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='جائیداد خریدار کی ٹیکس چیک لسٹ',
    title='گھر خریدتے وقت ٹیکس کی چیک لسٹ: TDS، اسٹامپ ڈیوٹی ویلیو اور نقد' + " | " + C.SITE_NAME,
    desc='گھر، فلیٹ یا پلاٹ خرید رہے ہیں؟ کاٹنے والا TDS اور جمع کرنے کی تاریخ، اسٹامپ ڈیوٹی ویلیو کا فرق، نقد کی حد اور NRI بیچنے والے کا اصول دیکھیں۔',
    blurb='گھر یا پلاٹ خرید رہے ہیں: کاٹنے والا TDS اور جمع کرنے کی تاریخ، اسٹامپ ڈیوٹی ویلیو کا فرق، نقد کی حد اور NRI بیچنے والے کا اصول۔',
    h1='جائیداد خریدار کی ٹیکس چیک لسٹ',
    lede='گھر، فلیٹ یا پلاٹ خرید رہے ہیں؟ قیمت، اسٹامپ ڈیوٹی ویلیو اور ادائیگی کی تاریخ ڈالیں۔ کتنا TDS کاٹنا ہے اور کب تک جمع کرنا ہے، اسٹامپ ڈیوٹی ویلیو کا فرق آپ کی آمدنی ہے یا نہیں، نقد چل سکتا ہے یا نہیں، اور بیچنے والا غیر مقیم ہو تو کیا بدلتا ہے، نظر آئے گا۔',
    small='اس فرد کے لیے جو 1 اپریل 2026 سے کسی دوسرے فرد سے زمین یا عمارت (زرعی زمین نہیں) خریدتا ہے۔ TDS، فرق اور نقد کا اصول اس سائٹ کے جائیداد TDS، NRI جائیداد TDS، اسٹامپ ڈیوٹی ویلیو فرق اور نقد اصول کیلکولیٹر سے نکالے جاتے ہیں۔' + ' ' + SHORT,
    secs=[
        ('چیک لسٹ کیسے بنتی ہے', [
            'پہلے بیچنے والے کا PAN لیں۔ PAN نہ ہو تو TDS کم از کم 20% (دفعہ 397(2))۔ مقیم بیچنے والا: قیمت یا اسٹامپ ڈیوٹی ویلیو میں سے جو زیادہ ہو اس کا 1%، جب ان میں سے کوئی ₹50 لاکھ یا زیادہ ہو (دفعہ 393(1)، جدول نمبر 3(i)، پرانی 194-IA؛ Note 3، فنانس ایکٹ، 2026 کے مطابق بدلا ہوا)۔',
            'کٹوتی کا مہینہ ختم ہونے سے تیس دن کے اندر ای فائلنگ پورٹل پر Form 141 سے TDS جمع کریں (قاعدہ 218(3))، اور اس کے پندرہ دن کے اندر بیچنے والے کو Form 132 دیں۔ TAN کی ضرورت نہیں۔ غیر مقیم بیچنے والا: پوری قیمت پر سرمائے کے منافع کی شرح، سرچارج اور سیس کے ساتھ، ₹50 لاکھ کی کوئی حد نہیں (دفعہ 393(2)، پرانی 195)۔',
        ]),
        ('اسٹامپ ڈیوٹی ویلیو کا فرق اور نقد', [
            'اسٹامپ ڈیوٹی ویلیو قیمت سے، ₹50,000 اور قیمت کے 10% میں سے جو زیادہ ہو اس سے بھی زیادہ ہو، تو پورا فرق آپ کی دیگر ذرائع سے آمدنی ہے (دفعہ 92(2)(m)، پرانی 56(2)(x))۔ رشتہ دار سے خریداری پر یہ اصول لاگو نہیں۔',
            'بیچنے والا کسی جائیداد کے لیے ₹20,000 یا زیادہ نقد نہیں لے سکتا، پیشگی بھی (دفعہ 185؛ دفعہ 189(c) میں “specified sum”)، ورنہ اس پر اتنا ہی جرمانہ ہو سکتا ہے (دفعہ 450)۔ اکاؤنٹ پے یی چیک، ڈرافٹ یا بینک ٹرانسفر سے ادا کریں۔',
        ]),
        ('مثال', [
            'آشا ایک مقیم سے ₹80,00,000 میں فلیٹ خریدتی ہے اور 20 اگست 2026 کو رجسٹری کراتی ہے۔ اسٹامپ ڈیوٹی ویلیو ₹92,00,000 ہے۔ TDS زیادہ رقم کا 1%: ₹92,000؛ بیچنے والے کو ₹79,08,000۔ Form 141 سے 30 ستمبر 2026 تک جمع، Form 132 15 اکتوبر 2026 تک۔ فرق ₹12,00,000، ₹8,00,000 سے زیادہ: یہ 2026-27 میں اس کی آمدنی ہے۔',
        ]),
    ],
)

W = {}

E = {
    'The deal':
        'سودا',
    'The seller is':
        'بیچنے والا ہے',
    'Resident in India':
        'ہندوستان کا مقیم',
    'Non-resident (NRI)':
        'غیر مقیم (NRI)',
    'For tax, not citizenship. A non-resident seller means a different TDS':
        'ٹیکس کے لحاظ سے، شہریت نہیں۔ بیچنے والا غیر مقیم ہو تو TDS الگ',
    'Price you pay':
        'آپ جو قیمت دیتے ہیں',
    'All of it: the token, the advances and the rest':
        'پوری: ٹوکن، پیشگیاں اور باقی',
    'Stamp duty value':
        'اسٹامپ ڈیوٹی ویلیو',
    'The circle rate or ready reckoner value the registrar adopts. Blank if the same as the price':
        'رجسٹرار جو سرکل ریٹ یا سرکاری قیمت لیتا ہے۔ قیمت کے برابر ہو تو خالی چھوڑیں',
    'Date you pay':
        'ادائیگی کی تاریخ',
    'The registration date, or the day you pay most of the price':
        'رجسٹری کی تاریخ، یا جس دن قیمت کا زیادہ حصہ دیتے ہیں',
    'The seller has not given me a PAN':
        'بیچنے والے نے مجھے PAN نہیں دیا',
    'Paid in cash':
        'نقد دیا',
    'Any part of the price, the token or an advance, in cash':
        'قیمت، ٹوکن یا پیشگی کا کوئی بھی حصہ، نقد میں',
    'Agreement signed before registration':
        'رجسٹری سے پہلے ہونے والا معاہدہ',
    'The agreement fixing the price was signed on an earlier date than the registration':
        'قیمت طے کرنے والا معاہدہ رجسٹری سے پہلے کی تاریخ کو ہوا تھا',
    'Part of the price was paid on or before the agreement date by account payee cheque, draft or bank transfer':
        'قیمت کا کچھ حصہ معاہدے کی تاریخ کو یا اس سے پہلے اکاؤنٹ پے یی چیک، ڈرافٹ یا بینک ٹرانسفر سے دیا گیا تھا',
    'Stamp duty value on the agreement date':
        'معاہدے کی تاریخ پر اسٹامپ ڈیوٹی ویلیو',
    'Used instead of the value above when both boxes are ticked':
        'دونوں خانوں پر نشان ہو تو اوپر والی قیمت کی جگہ یہ لی جاتی ہے',
    'You and the seller':
        'آپ اور بیچنے والا',
    'I am buying from a relative':
        'میں کسی رشتہ دار سے خرید رہا/رہی ہوں',
    'Your other taxable income this year':
        'اس سال آپ کی دیگر قابلِ ٹیکس آمدنی',
    'After deductions. Only to estimate the tax on a stamp duty value gap':
        'کٹوتیوں کے بعد۔ صرف اسٹامپ ڈیوٹی ویلیو کے فرق پر ٹیکس کے اندازے کے لیے',
    'A non-resident seller has owned it':
        'غیر مقیم بیچنے والے کے پاس یہ کتنے عرصے سے ہے',
    'More than 24 months':
        '24 مہینوں سے زیادہ',
    '24 months or less':
        '24 مہینے یا کم',
    'Your purchase':
        'آپ کی خریداری',
    'Enter the price you pay to see your checklist.':
        'اپنی چیک لسٹ دیکھنے کے لیے آپ جو قیمت دیتے ہیں، وہ ڈالیں۔',
    'TDS on each payment, with joint buyers or sellers':
        'ہر ادائیگی پر TDS، مشترکہ خریداروں یا بیچنے والوں کے ساتھ',
    'Check the date you pay.':
        'ادائیگی کی تاریخ جانچیں۔',
    'Seller':
        'بیچنے والا',
    'The seller has not given a PAN: a higher rate can apply unless they give you the details in rule 217. Ask for them in writing.':
        'بیچنے والے نے PAN نہیں دیا: قاعدہ 217 والی تفصیلات نہ دے تو زیادہ شرح لگ سکتی ہے۔ یہ تحریری طور پر مانگیں۔',
    'Check the seller’s PAN before the first payment.':
        'پہلی ادائیگی سے پہلے بیچنے والے کا PAN جانچ لیں۔',
    'TDS is on the stamp duty value, as it is higher than the price.':
        'TDS اسٹامپ ڈیوٹی ویلیو پر ہے، کیونکہ وہ قیمت سے زیادہ ہے۔',
    'TDS rate':
        'TDS کی شرح',
    'TDS to deduct':
        'کاٹنے والا TDS',
    'You pay the seller':
        'آپ بیچنے والے کو دیتے ہیں',
    'Deposit the TDS by':
        'TDS جمع کرنے کی آخری تاریخ',
    'Give the seller Form 132 by':
        'بیچنے والے کو Form 132 دینے کی آخری تاریخ',
    'File Form 144 by':
        'Form 144 بھرنے کی آخری تاریخ',
    'Give the seller Form 131 by':
        'بیچنے والے کو Form 131 دینے کی آخری تاریخ',
    'Enter the date you pay to see the deposit dates.':
        'جمع کرنے کی تاریخیں دیکھنے کے لیے ادائیگی کی تاریخ ڈالیں۔',
    'Bought from a relative: a stamp duty value gap is not your income (section 92(3)).':
        'رشتہ دار سے خریداری: اسٹامپ ڈیوٹی ویلیو کا فرق آپ کی آمدنی نہیں (دفعہ 92(3))۔',
    'Ask the registrar for the stamp duty value: if it is more than the price by more than the limit, the gap is your income.':
        'رجسٹرار سے اسٹامپ ڈیوٹی ویلیو پوچھیں: اگر یہ قیمت سے حد سے زیادہ اوپر ہے، تو فرق آپ کی آمدنی ہے۔',
    'The stamp duty value on the agreement date is used: the agreement was signed earlier and part paid through a bank.':
        'معاہدے کی تاریخ والی اسٹامپ ڈیوٹی ویلیو لی گئی ہے: معاہدہ پہلے ہوا اور کچھ ادائیگی بینک سے ہوئی۔',
    'The stamp duty value is not above the price: no income to declare.':
        'اسٹامپ ڈیوٹی ویلیو قیمت سے زیادہ نہیں: بتانے کے لیے کوئی آمدنی نہیں۔',
    'Stamp duty value above the price':
        'قیمت سے زیادہ اسٹامپ ڈیوٹی ویلیو',
    'Limit for the gap':
        'فرق کی حد',
    'Income to declare':
        'بتانے والی آمدنی',
    'Estimated extra tax, with cess':
        'اندازاً اضافی ٹیکس، سیس کے ساتھ',
    'The extra tax is an estimate at slab rates, from the other income you entered.':
        'اضافی ٹیکس آپ کی ڈالی ہوئی دیگر آمدنی سے سلیب کی شرحوں پر ایک اندازہ ہے۔',
    'Cash limit (section 185)':
        'نقد کی حد (دفعہ 185)',
    'The cash is more than the price: check the figures.':
        'نقد قیمت سے زیادہ ہے: اعداد جانچیں۔',
    'TDS is deducted from each payment. The dates above are for a payment on the date you entered; a token or instalment paid in another month has its own dates.':
        'TDS ہر ادائیگی سے کٹتا ہے۔ اوپر کی تاریخیں آپ کی ڈالی ہوئی تاریخ کی ادائیگی کی ہیں؛ کسی اور مہینے میں دیے گئے ٹوکن یا قسط کی اپنی تاریخیں ہوتی ہیں۔',
    'A lower deduction certificate (Form 128) that the seller gets before the sale can cut this TDS.':
        'بیچنے والا فروخت سے پہلے کم کٹوتی کا سرٹیفکیٹ (Form 128) لے لے تو یہ TDS گھٹ سکتا ہے۔',
    'Figures are worked out by the site’s TDS, stamp duty value and cash rules calculators. Information, not advice.':
        'اعداد اس سائٹ کے TDS، اسٹامپ ڈیوٹی ویلیو اور نقد اصول کیلکولیٹر سے نکالے گئے ہیں۔ یہ معلومات ہیں، مشورہ نہیں۔',
    'Your checklist':
        'آپ کی چیک لسٹ',
    'Download calendar file (.ics)':
        'کیلنڈر فائل (.ics) ڈاؤن لوڈ کریں',
    'No TDS to deduct':
        'کوئی TDS نہیں کاٹنا',
}

P = [
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|), deposit by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     'کاٹنے والا TDS: $1$2$3، $4 تک جمع کریں'),
    ('^TDS to deduct: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'کاٹنے والا TDS: $1$2$3'),
    ('^You pay the seller (−?₹[\\d,.]+)\\.$',
     'آپ بیچنے والے کو $1 دیتے ہیں۔'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. One more point needs action: see the checklist\\.$',
     'آپ بیچنے والے کو $1 دیتے ہیں۔ ایک اور بات پر قدم اٹھانا ہے: چیک لسٹ دیکھیں۔'),
    ('^You pay the seller (−?₹[\\d,.]+)\\. Two more points need action: see the checklist\\.$',
     'آپ بیچنے والے کو $1 دیتے ہیں۔ دو اور باتوں پر قدم اٹھانا ہے: چیک لسٹ دیکھیں۔'),
    ('^This checklist follows the Income-tax Act, 2025, for payments from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'یہ چیک لسٹ انکم ٹیکس ایکٹ، 2025 کے مطابق $1 سے ہونے والی ادائیگیوں کے لیے ہے۔'),
    ('^The seller has not given a PAN, so TDS is (\\d+%) \\(section 397\\(2\\)\\)\\. Ask for it before you pay\\.$',
     'بیچنے والے نے PAN نہیں دیا، اس لیے TDS $1 ہے (دفعہ 397(2))۔ ادائیگی سے پہلے PAN مانگیں۔'),
    ('^Deduct (−?₹[\\d,.]+) as TDS from what you pay, the token and advances included\\.$',
     'جو آپ دیتے ہیں اس میں سے $1 TDS کاٹیں، ٹوکن اور پیشگیوں سمیت۔'),
    ('^No TDS: the price and the stamp duty value are both under (₹[\\d,.]+ lakh)\\.$',
     'کوئی TDS نہیں: قیمت اور اسٹامپ ڈیوٹی ویلیو دونوں $1 سے کم ہیں۔'),
    ('^Deduct (−?₹[\\d,.]+) as TDS \\(([\\d.]+%) of the whole price\\): the seller is a non-resident, so the capital gains rate applies, not (\\d+%)\\.$',
     '$1 TDS کاٹیں (پوری قیمت کا $2): بیچنے والا غیر مقیم ہے، اس لیے $3 نہیں، سرمائے کے منافع کی شرح لگتی ہے۔'),
    ('^Pay the TDS with Form 141 \\(Schedule E\\) on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'ای فائلنگ پورٹل پر Form 141 (Schedule E) سے $1 تک TDS جمع کریں۔'),
    ('^Pay the TDS with Form 141 on the e-filing portal by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. No TAN is needed\\.$',
     'ای فائلنگ پورٹل پر Form 141 سے $1 تک TDS جمع کریں۔ TAN کی ضرورت نہیں۔'),
    ('^Give the seller Form 132 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 تک بیچنے والے کو Form 132 دیں۔'),
    ('^Get a TAN, deposit the TDS by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and file Form 144 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'TAN لیں، $1 تک TDS جمع کریں اور $2 تک Form 144 بھریں۔'),
    ('^Give the seller Form 131 by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 تک بیچنے والے کو Form 131 دیں۔'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, more than the limit of (−?₹[\\d,.]+): declare (−?₹[\\d,.]+) as income from other sources in your return for (\\d{4}-\\d{2}) \\(section 92\\(2\\)\\(m\\)\\)\\.$',
     'اسٹامپ ڈیوٹی ویلیو قیمت سے $1 زیادہ ہے، $2 کی حد سے زیادہ: $4 کے ریٹرن میں $3 دیگر ذرائع سے آمدنی کے طور پر بتائیں (دفعہ 92(2)(m))۔'),
    ('^When you sell, your cost is the stamp duty value, (−?₹[\\d,.]+)\\.$',
     'بیچتے وقت آپ کی لاگت اسٹامپ ڈیوٹی ویلیو ہوگی، $1۔'),
    ('^Return due (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): report the gap as income from other sources\\.$',
     'ریٹرن کی آخری تاریخ $1: فرق کو دیگر ذرائع سے آمدنی کے طور پر بتائیں۔'),
    ('^The stamp duty value is (−?₹[\\d,.]+) above the price, within the limit of (−?₹[\\d,.]+): no income to declare\\.$',
     'اسٹامپ ڈیوٹی ویلیو قیمت سے $1 زیادہ ہے، $2 کی حد کے اندر: بتانے کے لیے کوئی آمدنی نہیں۔'),
    ('^(−?₹[\\d,.]+) in cash is under (−?₹[\\d,.]+) \\(section 185\\)\\. Pay the rest by account payee cheque, draft or bank transfer\\.$',
     '$1 نقد، $2 سے کم ہے (دفعہ 185)۔ باقی اکاؤنٹ پے یی چیک، ڈرافٹ یا بینک ٹرانسفر سے دیں۔'),
    ('^(−?₹[\\d,.]+) in cash is not allowed: the seller may not take (−?₹[\\d,.]+) or more in cash for a property, the advance included \\(section 185\\)\\. Pay by account payee cheque, draft or bank transfer\\.$',
     '$1 نقد کی اجازت نہیں: بیچنے والا کسی جائیداد کے لیے $2 یا زیادہ نقد نہیں لے سکتا، پیشگی بھی (دفعہ 185)۔ اکاؤنٹ پے یی چیک، ڈرافٹ یا بینک ٹرانسفر سے دیں۔'),
    ('^Pay by account payee cheque, draft or bank transfer: the seller may not take (−?₹[\\d,.]+) or more in cash for a property \\(section 185\\)\\.$',
     'اکاؤنٹ پے یی چیک، ڈرافٹ یا بینک ٹرانسفر سے دیں: بیچنے والا کسی جائیداد کے لیے $1 یا زیادہ نقد نہیں لے سکتا (دفعہ 185)۔'),
    ('^(Seller|TDS rate|TDS to deduct|You pay the seller|Deposit the TDS by|Give the seller Form 132 by|File Form 144 by|Give the seller Form 131 by|Stamp duty value above the price|Limit for the gap|Income to declare|Estimated extra tax, with cess|Paid in cash|Cash limit \\(section 185\\)): (.+)$',
     '$1: $2'),
]
