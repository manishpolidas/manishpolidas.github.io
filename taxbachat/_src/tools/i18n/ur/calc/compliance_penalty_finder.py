"""ur page ur/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='تعمیل جرمانہ تلاش',
    title='چھوٹی ہوئی فائلنگ پر انکم ٹیکس فیس اور جرمانے: رقم اور زیادہ سے زیادہ حد' + " | " + C.SITE_NAME,
    desc='ریٹرن، TDS اسٹیٹمنٹ، ٹیکس آڈٹ، SFT یا نوٹس چھوٹ گیا؟ انکم ٹیکس ایکٹ، 2025 کے تحت فیس یا جرمانہ، اس کی زیادہ سے زیادہ حد اور دفعہ۔',
    blurb='ریٹرن، TDS اسٹیٹمنٹ، ٹیکس آڈٹ یا نوٹس چھوٹ گیا؟ فیس یا جرمانہ، اور وہ زیادہ سے زیادہ کتنا ہو سکتا ہے۔',
    h1='تعمیل جرمانہ تلاش',
    lede='چنیں کہ کیا چھوٹا اور کتنی دیر ہوئی۔ آپ دیکھیں گے کہ یہ فیس ہے یا جرمانہ، رقم، زیادہ سے زیادہ حد اور دفعہ۔ جہاں کوئی دوسرا کیلکولیٹر پورا حساب کرتا ہے، وہاں اس کا لنک ملے گا۔',
    small='ٹیکس آڈٹ اور دفعہ 172 رپورٹ کی فیس میں 30 دن تک کی تاخیر کو “ایک مہینے تک” مانا گیا ہے۔ یہ قانون کی رقمیں دکھاتا ہے؛ کچھ جرمانوں میں افسر کم لگا سکتا ہے، یا معقول وجہ ہو تو کچھ نہیں۔ ' + SHORT,
    secs=[
        ('فیس اور جرمانے ایک نظر میں', [
            'دیر سے ریٹرن: کل آمدنی ₹5,00,000 تک ہو تو فیس ₹1,000، ورنہ ₹5,000 (دفعہ 428(a)، پرانی 234F)؛ نو مہینے بعد ترمیم شدہ ریٹرن پر بھی یہی فیس (دفعہ 428(b))۔ دیر سے TDS یا TCS اسٹیٹمنٹ: روزانہ ₹200، اسٹیٹمنٹ کے TDS تک (دفعہ 427(1)، پرانی 234E)؛ ایک مہینے سے زیادہ دیر پر ₹10,000 سے ₹1,00,000 تک جرمانہ بھی (دفعہ 461)۔',
            'ٹیکس آڈٹ رپورٹ: ایک مہینے تک دیر پر ₹75,000، اس کے بعد ₹1,50,000 (دفعہ 428(c)، پرانی 271B)۔ دفعہ 172 رپورٹ: ₹50,000 اور ₹1,00,000 (دفعہ 428(d))۔ SFT: روزانہ ₹200، زیادہ سے زیادہ ₹1,00,000 (دفعہ 427(3))؛ نوٹس کے بعد بھی نہ بھرا ہو تو روزانہ ₹1,000، زیادہ سے زیادہ ₹1,00,000 (دفعہ 454)۔',
            'آدھار-PAN دیر سے جوڑنا: ₹1,000 (دفعہ 430، قاعدہ 158(10))۔ حساب کی کتابیں نہ رکھنا: ₹25,000 (دفعہ 441)۔ دفعہ 268(1) کے نوٹس کا جواب نہ دینا: ہر کوتاہی پر ₹10,000 (دفعہ 465(1)(d))۔ TDS نہ کاٹنا: اس ٹیکس کے برابر (دفعہ 448)۔ حد سے زیادہ نقد لین دین: اس رقم کے برابر (دفعہ 450، 451، 453)۔ کم آمدنی دکھانا: اس پر ٹیکس کا 50%، غلط معلومات پر 200% (دفعہ 439)۔',
        ]),
        ('فیس یا جرمانہ؟', [
            'فیس (دفعہ 427 سے 430) دیر ہوتے ہی قانون سے بنتی ہے اور فائل کرنے سے پہلے بھرنی ہوتی ہے۔ دفعہ 470 کی معقول وجہ والی رعایت جرمانوں کے لیے ہے، فیس کے لیے نہیں، ایسا ہم ایکٹ پڑھ کر سمجھتے ہیں۔ جرمانہ سماعت کے بعد حکم سے لگتا ہے (دفعہ 471)۔ فنانس ایکٹ، 2026 نے ٹیکس آڈٹ، دفعہ 172 رپورٹ اور دیر سے SFT کے پرانے جرمانوں کو ٹیکس سال 2026-27 سے مقررہ فیس بنا دیا۔',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'کیا ہوا',
    'What did you miss?':
        'کیا چھوٹ گیا؟',
    'Income tax return filed after the due date':
        'مقررہ تاریخ کے بعد انکم ٹیکس ریٹرن بھرا',
    'Revised return filed more than nine months after the tax year':
        'ٹیکس سال کے نو مہینے سے زیادہ بعد ترمیم شدہ ریٹرن',
    'TDS or TCS statement filed late':
        'TDS یا TCS اسٹیٹمنٹ دیر سے بھرا',
    'TDS not deducted or not paid':
        'TDS نہیں کاٹا یا جمع نہیں کیا',
    'Tax audit report late or not filed':
        'ٹیکس آڈٹ رپورٹ دیر سے یا نہیں بھری',
    'Section 172 accountant’s report late (transfer pricing)':
        'دفعہ 172 کی اکاؤنٹنٹ رپورٹ دیر سے (ٹرانسفر پرائسنگ)',
    'Statement of financial transactions (SFT) filed late':
        'مالی لین دین کا اسٹیٹمنٹ (SFT) دیر سے بھرا',
    'SFT still not filed after a notice':
        'نوٹس کے بعد بھی SFT نہیں بھرا',
    'Aadhaar not linked to PAN in time':
        'آدھار وقت پر PAN سے نہیں جوڑا',
    'Books of account not kept':
        'حساب کی کتابیں نہیں رکھیں',
    'Notice under section 268(1) not answered':
        'دفعہ 268(1) کے نوٹس کا جواب نہیں دیا',
    'Cash loan, receipt or repayment over the limit':
        'حد سے زیادہ نقد قرض، وصولی یا واپسی',
    'Income under-reported in the return':
        'ریٹرن میں آمدنی کم دکھائی',
    'Days late':
        'تاخیر کے دن',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'ٹیکس آڈٹ رپورٹ، دفعہ 172 رپورٹ اور SFT کے لیے: مقررہ تاریخ سے (یا نوٹس کی مدت ختم ہونے سے) فائل کرنے کے دن تک کے دن',
    'Amount involved':
        'متعلقہ رقم',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'دیر سے ترمیم شدہ ریٹرن کے لیے کل آمدنی؛ TDS کے لیے نہ کاٹا یا نہ جمع کیا ٹیکس؛ نقد قرض، وصولی یا واپسی کے لیے نقد رقم',
    'Fee or penalty':
        'فیس یا جرمانہ',
    'Pick what you missed.':
        'چنیں کہ کیا چھوٹا۔',
    'Days and amounts can’t be below zero.':
        'دن اور رقمیں صفر سے کم نہیں ہو سکتیں۔',
    'Enter the number of days late.':
        'تاخیر کے دن ڈالیں۔',
    'Enter your total income for the year.':
        'سال کی کل آمدنی ڈالیں۔',
    'Enter the tax not deducted or not paid.':
        'نہ کاٹا یا نہ جمع کیا ٹیکس ڈالیں۔',
    'Enter the cash amount.':
        'نقد رقم ڈالیں۔',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'تقریباً ایک مہینہ: یہ صفحہ 30 دن تک کو ایک مہینہ مانتا ہے۔ 28 سے 31 دن کی تاخیر مہینے کے حساب سے کسی بھی طرف پڑ سکتی ہے۔',
    'Fixed amount':
        'مقررہ رقم',
    'The TDS or TCS in the statement':
        'اسٹیٹمنٹ کا TDS یا TCS',
    'The tax not deducted or not paid':
        'نہ کاٹا یا نہ جمع کیا ٹیکس',
    'Fixed amount for each default':
        'ہر کوتاہی پر مقررہ رقم',
    'The amount in cash':
        'نقد رقم',
    'Set by the tax on the under-reported income':
        'کم دکھائی آمدنی پر ٹیکس سے طے',
    'Equal to the tax not deducted or not paid':
        'نہ کاٹے یا نہ جمع کیے ٹیکس کے برابر',
    'Equal to the amount taken, received or repaid in cash':
        'نقد میں لی، ملی یا لوٹائی رقم کے برابر',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'اگر آپ کے لیے ریٹرن بھرنا لازمی ہی نہیں تھا تو کوئی فیس نہیں۔ بقایا ٹیکس پر 1% ماہانہ سود الگ (دفعہ 423)۔',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'یہ ٹیکس سال ختم ہونے کے نو مہینے سے زیادہ بعد بھرے ترمیم شدہ ریٹرن پر لگتی ہے۔ دفعہ 263(5) ترمیم شدہ ریٹرن بارہ مہینے تک بھرنے دیتی ہے۔',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'نہ کاٹے یا دیر سے جمع TDS پر سود بھی لگتا ہے (دفعہ 398(3))۔',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'فنانس ایکٹ، 2026 نے اس جرمانے کو ٹیکس سال 2026-27 سے مقررہ فیس بنا دیا۔',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'دفعہ 508(7) کے نوٹس کے بعد بھی نہ بھرا ہو تو دفعہ 454 کا جرمانہ بھی لگ سکتا ہے: اسے دیکھنے کے لیے وہ اختیار چنیں۔',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'انکم ٹیکس قواعد، 2026 کا قاعدہ 158(10) یہ فیس طے کرتا ہے۔ فیس بھر کر آدھار جوڑنے تک آپ کا PAN غیر فعال رہتا ہے (قاعدہ 162)۔',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'دیر ہو گئی ہو تب بھی نوٹس کا جواب دیں، اور جواب کا ثبوت رکھیں۔',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'نقد حد لاگو ہوتی ہے یا نہیں، یہ رقم، شخص اور پیسے کی قسم پر منحصر ہے: آگے بڑھنے سے پہلے جانچ لیں۔',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'اگر آپ ٹیکس، سود اور اضافی انکم ٹیکس بھر دیں اور اپیل نہ کریں تو معافی کا راستہ کھلا ہے (دفعہ 440)۔',
    'Fee':
        'فیس',
    'Penalty':
        'جرمانہ',
    'Penalty that can be imposed':
        'لگ سکنے والا جرمانہ',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'نیچے لنک کیا گیا کیلکولیٹر پورا حساب کرتا ہے، جہاں لاگو ہو وہاں سود سمیت۔',
    'A fee is due by law once you are late, and is paid before you file.':
        'دیر ہوتے ہی فیس قانون سے بنتی ہے، اور فائل کرنے سے پہلے بھرنی ہوتی ہے۔',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'جرمانہ سماعت کے بعد حکم سے لگتا ہے (دفعہ 471)۔ معقول وجہ دکھانے پر نہیں لگتا (دفعہ 470)۔',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'جرمانہ سماعت کے بعد حکم سے لگتا ہے (دفعہ 471)۔ دفعہ 470 کی معقول وجہ والی رعایت اس پر لاگو نہیں۔',
    'Section (Income-tax Act, 2025)':
        'دفعہ (انکم ٹیکس ایکٹ، 2025)',
    'Old section (1961 Act)':
        'پرانی دفعہ (1961 ایکٹ)',
    'Rule':
        'اصول',
    'Most it can be':
        'زیادہ سے زیادہ',
    'Total income':
        'کل آمدنی',
    'Amount':
        'رقم',
    'Worked out on another calculator':
        'حساب دوسرے کیلکولیٹر پر',
    'Work out the full sum:':
        'پورا حساب کریں:',
    'Late filing fee and interest calculator':
        'دیر سے ریٹرن کی فیس اور سود کیلکولیٹر',
    'Revised return checker':
        'ترمیم شدہ ریٹرن جانچ',
    'TDS late interest and fee calculator':
        'TDS تاخیر سود اور فیس کیلکولیٹر',
    'Tax audit checker':
        'ٹیکس آڈٹ جانچ',
    'Books of account checker':
        'حساب کی کتابوں کی جانچ',
    'Cash rules checker':
        'نقد قواعد جانچ',
    'Penalty and waiver calculator':
        'جرمانہ اور معافی کیلکولیٹر',
    'Item':
        'مد',
    'Value':
        'قدر',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'کل آمدنی $2 تک ہو تو $1، ورنہ $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'اسٹیٹمنٹ کی تاخیر کے ہر دن $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ایک مہینے سے زیادہ دیر ہو یا اسٹیٹمنٹ بھرا ہی نہ ہو، تو $1 سے $2 تک جرمانہ بھی لگ سکتا ہے (دفعہ 461)۔'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ایک مہینے تک دیر پر $1، اس کے بعد $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'نوٹس کی مدت ختم ہونے کے بعد روزانہ $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'مقررہ $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ہر کوتاہی پر $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'کم دکھائی آمدنی پر ٹیکس کا $1، غلط معلومات ہو تو $2'),
    ('^(\\d+) days?$',
     '$1 دن'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
