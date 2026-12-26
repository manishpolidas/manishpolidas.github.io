"""ks page ks/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='تعمیل جُرمانہٕ ژھانڈن وول',
    title='رٔژمٕژ فائلنگ پیٹھ اِنکم ٹیکس فیس تہٕ جُرمانہٕ: رقم تہٕ زیادٕ کھوتہٕ زیادٕ حد' + " | " + C.SITE_NAME,
    desc='ریٹرن، TDS سٹیٹمنٹ، ٹیکس آڈٹ، SFT یا نوٹس رُود؟ اِنکم ٹیکس ایکٹ، 2025 تحت فیس یا جُرمانہٕ، اَمیُک زیادٕ کھوتہٕ زیادٕ حد تہٕ دفعہ۔',
    blurb='ریٹرن، TDS سٹیٹمنٹ، ٹیکس آڈٹ یا نوٹس رُود؟ فیس یا جُرمانہٕ، تہٕ سُہ زیادٕ کھوتہٕ زیادٕ کوتاہ ہیٚکہِ ٲسِتھ۔',
    h1='تعمیل جُرمانہٕ ژھانڈن وول',
    lede='ژارِو کیاہ رُود تہٕ کوتاہ دیر گیہِ۔ توٚہۍ وُچھِو یہِ چھا فیس یا جُرمانہٕ، رقم، زیادٕ کھوتہٕ زیادٕ حد تہٕ دفعہ۔ یتہِ بیاکھ کیلکولیٹر پوٗرٕ حساب کران چھُ، تتہِ میلہِ تَمیُک لِنک۔',
    small='ٹیکس آڈٹ تہٕ دفعہ 172 رپورٹٕچ فیس منٛز چھےٚ 30 دۄہن تام دیر “اکھ رٮ۪تھ تام” مانٕنہٕ آمٕژ۔ یہِ چھُ قانوٗنٕچ رقمہٕ ہاوان؛ کینٛژن جُرمانن منٛز ہیٚکہِ افسر کم لاگِتھ، یا جٲیز وجہ آسنہٕ پیٹھ کینٛہہ نہٕ۔ ' + SHORT,
    secs=[
        ('فیس تہٕ جُرمانہٕ اَکہِ نظرِ منٛز', [
            'دیرِ سان ریٹرن: کُل آمدنی ₹5,00,000 تام آسنہٕ پیٹھ فیس ₹1,000، نتہٕ ₹5,000 (دفعہ 428(a)، پرٲنۍ 234F)؛ نَو رٮ۪تہٕ پتہٕ ترمیم شُدہ ریٹرنس پیٹھ تہِ یٕہَے فیس (دفعہ 428(b))۔ دیرِ سان TDS یا TCS سٹیٹمنٹ: پرتھ دۄہ ₹200، سٹیٹمنٹٕک TDS تام (دفعہ 427(1)، پرٲنۍ 234E)؛ اَکہِ رٮ۪تہٕ کھوتہٕ زیادٕ دیرِ پیٹھ ₹10,000 پیٹھہٕ ₹1,00,000 تام جُرمانہٕ تہِ (دفعہ 461)۔',
            'ٹیکس آڈٹ رپورٹ: اکھ رٮ۪تھ تام دیرِ پیٹھ ₹75,000، پتہٕ ₹1,50,000 (دفعہ 428(c)، پرٲنۍ 271B)۔ دفعہ 172 رپورٹ: ₹50,000 تہٕ ₹1,00,000 (دفعہ 428(d))۔ SFT: پرتھ دۄہ ₹200، زیادٕ کھوتہٕ زیادٕ ₹1,00,000 (دفعہ 427(3))؛ نوٹسہٕ پتہٕ تہِ نہٕ بٔرِتھ پرتھ دۄہ ₹1,000، زیادٕ کھوتہٕ زیادٕ ₹1,00,000 (دفعہ 454)۔',
            'آدھار-PAN دیرِ سان جوڑُن: ₹1,000 (دفعہ 430، قاعدٕ 158(10))۔ حسابٕچ کتابہٕ نہٕ تھاوُن: ₹25,000 (دفعہ 441)۔ دفعہ 268(1) کِس نوٹسس جواب نہٕ دِیُن: پرتھ کوتاہی پیٹھ ₹10,000 (دفعہ 465(1)(d))۔ TDS نہٕ ژٹُن: تَتھ ٹیکسس برابر (دفعہ 448)۔ حدٕ کھوتہٕ زیادٕ نقد لین دین: تَتھ رقمہِ برابر (دفعہ 450، 451، 453)۔ کم آمدنی ہاوُن: تَتھ پیٹھ ٹیکسُک 50%، غلط معلوماتس پیٹھ 200% (دفعہ 439)۔',
        ]),
        ('فیس یا جُرمانہٕ؟', [
            'فیس (دفعہ 427 پیٹھہٕ 430) چھےٚ دیر سپدتے قانوٗنہٕ سان لاگو گژھان تہٕ فائل کرنہٕ برونٛہہ چھےٚ بَرٕنۍ پیوان۔ دفعہ 470 ہٕنٛز جٲیز وجہ وٲلۍ رعایت چھےٚ جُرمانن خٲطرٕ، فیسہٕ خٲطرٕ نہٕ، یہِ چھِ اَسۍ ایکٹ پٔرِتھ سمجھان۔ جُرمانہٕ چھُ شنوٲیی پتہٕ حُکمہٕ سان لگان (دفعہ 471)۔ فنانس ایکٹ، 2026 کٔر ٹیکس آڈٹ، دفعہ 172 رپورٹ تہٕ دیرِ سان SFT ہٕنٛد پرٲنۍ جُرمانہٕ ٹیکس ؤری 2026-27 پیٹھہٕ مقرر فیس۔',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'کیاہ سپُد',
    'What did you miss?':
        'کیاہ رُود؟',
    'Income tax return filed after the due date':
        'مقرر تٲریخہِ پتہٕ اِنکم ٹیکس ریٹرن بٔرِتھ',
    'Revised return filed more than nine months after the tax year':
        'ٹیکس ؤری پتہٕ نَو رٮ۪تہٕ کھوتہٕ زیادٕ پتہٕ ترمیم شُدہ ریٹرن',
    'TDS or TCS statement filed late':
        'TDS یا TCS سٹیٹمنٹ دیرِ سان بٔرِتھ',
    'TDS not deducted or not paid':
        'TDS چھُ نہٕ ژٹمُت یا جمع کوٚرمُت',
    'Tax audit report late or not filed':
        'ٹیکس آڈٹ رپورٹ دیرِ سان یا چھےٚ نہٕ بٔرمٕژ',
    'Section 172 accountant’s report late (transfer pricing)':
        'دفعہ 172 اکاؤنٹنٹ رپورٹ دیرِ سان (ٹرانسفر پرائسنگ)',
    'Statement of financial transactions (SFT) filed late':
        'مٲلی لین دینُک سٹیٹمنٹ (SFT) دیرِ سان بٔرِتھ',
    'SFT still not filed after a notice':
        'نوٹسہٕ پتہٕ تہِ SFT چھُ نہٕ بٔرمُت',
    'Aadhaar not linked to PAN in time':
        'آدھار چھُ نہٕ وقتس پیٹھ PAN سٕتۍ جوڑمُت',
    'Books of account not kept':
        'حسابٕچ کتابہٕ چھےٚ نہٕ تھٲوِمٕژ',
    'Notice under section 268(1) not answered':
        'دفعہ 268(1) کِس نوٹسس چھُ نہٕ جواب دِیُتمُت',
    'Cash loan, receipt or repayment over the limit':
        'حدٕ کھوتہٕ زیادٕ نقد قرض، وصوٗلی یا واپسی',
    'Income under-reported in the return':
        'ریٹرنس منٛز کم آمدنی ہٲوِمٕژ',
    'Days late':
        'دیرِ ہٕنٛدۍ دۄہ',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ٹیکس آڈٹ رپورٹ، دفعہ 172 رپورٹ تہٕ SFT خٲطرٕ: مقرر تٲریخہِ پیٹھہٕ (یا نوٹسٕچ مدت ختم سپدنہٕ پیٹھہٕ) فائل کرنہٕ کِس دۄہس تام دۄہ',
    'Amount involved':
        'متعلقہ رقم',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'دیرِ سان ترمیم شُدہ ریٹرنس خٲطرٕ کُل آمدنی؛ TDS خٲطرٕ نہٕ ژٹمُت یا نہٕ جمع کوٚرمُت ٹیکس؛ نقد قرض، وصوٗلی یا واپسی خٲطرٕ نقد رقم',
    'Fee or penalty':
        'فیس یا جُرمانہٕ',
    'Pick what you missed.':
        'ژارِو کیاہ رُود۔',
    'Days and amounts can’t be below zero.':
        'دۄہ تہٕ رقمہٕ ہیٚکن نہٕ صفرٕ کھوتہٕ کم ٲسِتھ۔',
    'Enter the number of days late.':
        'دیرِ ہٕنٛدۍ دۄہ درج کٔرِو۔',
    'Enter your total income for the year.':
        'ؤری ہٕنٛز کُل آمدنی درج کٔرِو۔',
    'Enter the tax not deducted or not paid.':
        'نہٕ ژٹمُت یا نہٕ جمع کوٚرمُت ٹیکس درج کٔرِو۔',
    'Enter the cash amount.':
        'نقد رقم درج کٔرِو۔',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'لگ بگ اکھ رٮ۪تھ: یہِ صفحہٕ چھُ 30 دۄہن تام اکھ رٮ۪تھ مانان۔ 28 پیٹھہٕ 31 دۄہن ہٕنٛز دیر ہیٚکہِ رٮ۪تہٕ مطابق کُنہِ تہِ طرفہٕ پٮ۪تھ۔',
    'Fixed amount':
        'مقرر رقم',
    'The TDS or TCS in the statement':
        'سٹیٹمنٹُک TDS یا TCS',
    'The tax not deducted or not paid':
        'نہٕ ژٹمُت یا نہٕ جمع کوٚرمُت ٹیکس',
    'Fixed amount for each default':
        'پرتھ کوتاہی پیٹھ مقرر رقم',
    'The amount in cash':
        'نقد رقم',
    'Set by the tax on the under-reported income':
        'کم ہٲوِمژِ آمدنی پیٹھ ٹیکسہٕ مطابق',
    'Equal to the tax not deducted or not paid':
        'نہٕ ژٹمتِس یا نہٕ جمع کوٚرمتِس ٹیکسس برابر',
    'Equal to the amount taken, received or repaid in cash':
        'نقدس منٛز ہیٚژمٕژ، میٚلمٕژ یا واپس دِژمٕژ رقمہِ برابر',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'اگر توٚہیہِ ریٹرن بَرُن لازمی ٲسۍ نہٕ، تیٚلہِ چھےٚ نہٕ کانٛہہ فیس۔ بقایا ٹیکسس پیٹھ رٮ۪تہٕ وار 1% سوٗد الگ (دفعہ 423)۔',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'یہِ چھےٚ ٹیکس ؤری ختم سپدنہٕ پتہٕ نَو رٮ۪تہٕ کھوتہٕ زیادٕ پتہٕ بٔرمتِس ترمیم شُدہ ریٹرنس پیٹھ لگان۔ دفعہ 263(5) چھُ ترمیم شُدہ ریٹرن باہ رٮ۪تہٕ تام بَرنُک اجازت دِوان۔',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'نہٕ ژٹمتِس یا دیرِ سان جمع کوٚرمتِس TDS پیٹھ چھُ سوٗد تہِ لگان (دفعہ 398(3))۔',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'فنانس ایکٹ، 2026 کوٚر یہِ جُرمانہٕ ٹیکس ؤری 2026-27 پیٹھہٕ مقرر فیس۔',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'دفعہ 508(7) کِس نوٹسہٕ پتہٕ تہِ نہٕ بٔرِتھ ہیٚکہِ دفعہ 454 ہُک جُرمانہٕ تہِ لگِتھ: سُہ وُچھنہٕ خٲطرٕ ژارِو سُہ اختیار۔',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'اِنکم ٹیکس قاعدٕ، 2026 ہُک قاعدٕ 158(10) چھُ یہِ فیس مقرر کران۔ فیس بٔرِتھ آدھار جوڑنَس تام روزِ توٚہُنٛد PAN غیر فعال (قاعدٕ 162)۔',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'دیر گژھنہٕ باوجوٗد دِیِو نوٹسس جواب، تہٕ جوابُک ثبوت تھٲوِو۔',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'نقد حد چھا لاگو یا نہٕ، یہِ چھُ رقمہِ، شخصس تہٕ پونٛسن ہٕنٛزِ قسمہِ پیٹھ منحصر: برونٛہہ پکنہٕ برونٛہہ جانٛچِو۔',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'اگر توٚہۍ ٹیکس، سوٗد تہٕ اضافی اِنکم ٹیکس بٔرِو تہٕ اپیل نہٕ کٔرِو، تیٚلہِ چھُ مٲفی ہُند وَتھ کھُلہٕ (دفعہ 440)۔',
    'Fee':
        'فیس',
    'Penalty':
        'جُرمانہٕ',
    'Penalty that can be imposed':
        'لگنہٕ وول جُرمانہٕ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'بۄنہٕ لِنک کوٚرمُت کیلکولیٹر چھُ پوٗرٕ حساب کران، یتہِ لاگو چھُ تتہِ سوٗدس سٕتۍ۔',
    'A fee is due by law once you are late, and is paid before you file.':
        'دیر سپدتے چھےٚ فیس قانوٗنہٕ سان لاگو گژھان، تہٕ فائل کرنہٕ برونٛہہ چھےٚ بَرٕنۍ پیوان۔',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'جُرمانہٕ چھُ شنوٲیی پتہٕ حُکمہٕ سان لگان (دفعہ 471)۔ جٲیز وجہ ہاونہٕ پیٹھ چھُ نہٕ لگان (دفعہ 470)۔',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'جُرمانہٕ چھُ شنوٲیی پتہٕ حُکمہٕ سان لگان (دفعہ 471)۔ دفعہ 470 ہٕنٛز جٲیز وجہ وٲلۍ رعایت چھےٚ نہٕ اَتھ پیٹھ لاگو۔',
    'Section (Income-tax Act, 2025)':
        'دفعہ (اِنکم ٹیکس ایکٹ، 2025)',
    'Old section (1961 Act)':
        'پرٲنۍ دفعہ (1961 ایکٹ)',
    'Rule':
        'اصوٗل',
    'Most it can be':
        'زیادٕ کھوتہٕ زیادٕ',
    'Total income':
        'کُل آمدنی',
    'Amount':
        'رقم',
    'Worked out on another calculator':
        'حساب بیٚیس کیلکولیٹرس پیٹھ',
    'Work out the full sum:':
        'پوٗرٕ حساب کٔرِو:',
    'Late filing fee and interest calculator':
        'دیرِ سان ریٹرنٕچ فیس تہٕ سوٗد کیلکولیٹر',
    'Revised return checker':
        'ترمیم شُدہ ریٹرن جانٛچ',
    'TDS late interest and fee calculator':
        'TDS دیرِ ہُند سوٗد تہٕ فیس کیلکولیٹر',
    'Tax audit checker':
        'ٹیکس آڈٹ جانٛچ',
    'Books of account checker':
        'حسابٕچ کتابن ہٕنٛز جانٛچ',
    'Cash rules checker':
        'نقد قاعدن ہٕنٛز جانٛچ',
    'Penalty and waiver calculator':
        'جُرمانہٕ تہٕ مٲفی کیلکولیٹر',
    'Item':
        'مد',
    'Value':
        'قٲمت',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'کُل آمدنی $2 تام آسنہٕ پیٹھ $1، نتہٕ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'سٹیٹمنٹٕچ دیرِ ہٕنٛدِس پرتھ دۄہس $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'اَکہِ رٮ۪تہٕ کھوتہٕ زیادٕ دیر سپدِ یا بٔرِتھے نہٕ، تیٚلہِ ہیٚکہِ $1 پیٹھہٕ $2 تام جُرمانہٕ تہِ لگِتھ (دفعہ 461)۔'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'اکھ رٮ۪تھ تام دیرِ پیٹھ $1، پتہٕ $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'نوٹسٕچ مدت ختم سپدنہٕ پتہٕ پرتھ دۄہ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'مقرر $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'پرتھ کوتاہی پیٹھ $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'کم ہٲوِمژِ آمدنی پیٹھ ٹیکسُک $1، غلط معلومات آسنہٕ پیٹھ $2'),
    ('^(\\d+) days?$',
     '$1 دۄہ'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
