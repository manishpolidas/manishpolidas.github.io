"""ur page ur/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='نقص والا ریٹرن (defective return) جانچ',
    title='نقص والا ریٹرن جانچ: دفعہ 263(7) اور قاعدہ 166، اسے کیسے ٹھیک کریں' + " | " + C.SITE_NAME,
    desc='قاعدہ 166 کے چار نقائص میں سے کون سا آپ کے ریٹرن پر لاگو ہے، اسے کیسے ٹھیک کریں، نوٹس کے جواب کے 15 دن اور ناقابلِ قبول ریٹرن کا مطلب۔',
    blurb='نقص والے ریٹرن کا نوٹس ملا؟ دیکھیں چار شرطوں میں سے کون سی لاگو ہے، اسے کیسے ٹھیک کریں اور کس تاریخ تک۔',
    h1='نقص والا ریٹرن (defective return) جانچ',
    lede='نوٹس آیا ہے کہ آپ کے انکم ٹیکس ریٹرن میں نقص ہے، یا اس سے بچنا چاہتے ہیں؟ چند سوالوں کے جواب دیں۔ آپ کو نظر آئے گا کہ قاعدہ 166 کی کون سی شرط لاگو ہے، اسے کیسے ٹھیک کریں، نوٹس کے جواب کی آخری تاریخ، اور ٹھیک نہ کرنے پر کیا ہوتا ہے۔',
    small='پندرہ دن نوٹس کی تاریخ کے اگلے دن سے گنے جاتے ہیں، اور چھٹی پر پڑنے والا آخری دن آگے نہیں کیا جاتا۔ آپ کی تاریخ نوٹس ہی طے کرتا ہے۔ یہ رہنمائی ہے، آپ کے ریٹرن کا فیصلہ نہیں۔ ' + SHORT,
    secs=[
        ('قاعدہ 166 کی چار شرطیں', [
            'انکم ٹیکس قواعد، 2026 کے قاعدہ 166(1) کے مطابق ریٹرن میں نقص تب ہے جب: (a) آپ پر لاگو کوئی حصہ، شیڈول یا کالم خالی ہو، جس میں ہر مد کی آمدنی، کل مجموعی آمدنی اور کل آمدنی شامل ہے؛ (b) کھاتوں کا ٹیکس آڈٹ ضروری ہو (دفعہ 63، پرانی 44AB) مگر آڈٹ رپورٹ ریٹرن سے پہلے داخل نہ ہوئی ہو؛ (c) اپڈیٹڈ ریٹرن (دفعہ 263(6)) میں دفعہ 267 کے تحت ادا کیے گئے ٹیکس کی تفصیل نہ ہو؛ (d) آگے لایا گیا MAT یا AMT کریڈٹ آپ کے پچھلے ریٹرن میں آگے لے جائے گئے اور منظور کریڈٹ سے میل نہ کھائے۔',
            'مرکزی براہِ راست ٹیکس بورڈ کچھ لوگوں کے لیے کوئی شرط ہٹا یا بدل سکتا ہے (قاعدہ 166(2))۔ یہ صفحہ ایسی اطلاعات نہیں جانچتا۔',
        ]),
        ('دفعہ 263(7) کیا کہتی ہے', [
            'اسیسنگ آفیسر نقص بتا کر اسے ٹھیک کرنے کے لیے نوٹس کی تاریخ سے پندرہ دن دے سکتا ہے، اور درخواست پر مزید وقت (دفعہ 263(7)(a)، پرانی 139(9))۔ وقت پر ٹھیک نہ ہو تو ریٹرن ناقابلِ قبول مانا جاتا ہے، جیسے بھرا ہی نہیں (دفعہ 263(7)(b))۔ ہماری سمجھ میں تب دیر سے یا نہ بھرے ریٹرن کا سود (دفعہ 423، پرانی 234A) لگ سکتا ہے اور اس ریٹرن کا نقصان آگے نہیں لے جایا جا سکتا (دفعہ 121، پرانی 80)۔',
            'دیر سے مگر تشخیص سے پہلے ٹھیک کریں تو آفیسر تاخیر معاف کر کے ریٹرن کو درست مان سکتا ہے (دفعہ 263(7)(c))۔ پورٹل کے e-Proceedings FAQ میں نوٹس ملنے سے 15 دن لکھا ہے؛ نوٹس میں دی گئی تاریخ مانیں اور جلد جواب دیں۔',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'آپ کا ریٹرن',
    'Which return is it?':
        'یہ کون سا ریٹرن ہے؟',
    'Original, late or revised':
        'اصل، دیر سے بھرا یا ترمیم شدہ',
    'Updated return':
        'اپڈیٹڈ ریٹرن',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'اپڈیٹڈ ریٹرن وہ ہے جو اضافی ٹیکس کے ساتھ دفعہ 263(6) (پرانی 139(8A)) کے تحت بھرا جاتا ہے',
    'Is any part of the return that applies to you left blank?':
        'کیا ریٹرن کا کوئی حصہ، جو آپ پر لاگو ہے، خالی رہ گیا ہے؟',
    'Not sure':
        'یقین نہیں',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'کوئی شیڈول، حصہ، گوشوارہ یا کالم، جس میں ہر مد کی آمدنی، کل مجموعی آمدنی اور کل آمدنی شامل ہیں',
    'Audit, tax paid and MAT credit':
        'آڈٹ، ادا کیا ٹیکس اور MAT کریڈٹ',
    'Do your accounts need a tax audit under section 63?':
        'کیا آپ کے کھاتوں کا دفعہ 63 کے تحت ٹیکس آڈٹ ضروری ہے؟',
    'Old section 44AB':
        'پرانی دفعہ 44AB',
    'Was the audit report filed before the return?':
        'کیا آڈٹ رپورٹ ریٹرن سے پہلے داخل ہوئی تھی؟',
    'Only if your accounts are audited':
        'صرف اگر آپ کے کھاتوں کا آڈٹ ہوتا ہے',
    'Are the details of the tax you paid filled in?':
        'کیا آپ کے ادا کیے ٹیکس کی تفصیل ریٹرن میں بھری ہے؟',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'صرف اپڈیٹڈ ریٹرن کے لیے: دفعہ 267 (پرانی 140B) کے تحت ادا کیا ٹیکس، سود، فیس اور اضافی ٹیکس',
    'Do you claim MAT or AMT credit brought forward?':
        'کیا آپ پچھلے برسوں کا MAT یا AMT کریڈٹ لے رہے ہیں؟',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'پچھلے برسوں میں ادا کیا گیا کم از کم متبادل ٹیکس (MAT) یا متبادل کم از کم ٹیکس (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'کیا یہ آپ کے پچھلے ریٹرن میں آگے لے جائے گئے اور منظور کریڈٹ سے میل کھاتا ہے؟',
    'Only if you claim MAT or AMT credit':
        'صرف اگر آپ MAT یا AMT کریڈٹ لے رہے ہیں',
    'The defect notice':
        'نقص کا نوٹس',
    'Date of the defect notice':
        'نقص کے نوٹس کی تاریخ',
    'Blank if you have not had one':
        'نوٹس نہ آیا ہو تو خالی چھوڑیں',
    'Check as on':
        'اس تاریخ پر جانچیں',
    'Blank is today':
        'خالی چھوڑیں تو آج کی تاریخ',
    'Answer the questions to see the result.':
        'نتیجہ دیکھنے کے لیے سوالوں کے جواب دیں۔',
    'Check the dates.':
        'تاریخیں جانچیں۔',
    'Parts left blank (rule 166(1)(a))':
        'خالی حصے (قاعدہ 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ریٹرن کے بعد آڈٹ رپورٹ (قاعدہ 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'ادا کیے ٹیکس کی تفصیل کے بغیر اپڈیٹڈ ریٹرن (قاعدہ 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT یا AMT کریڈٹ میل نہیں کھاتا (قاعدہ 166(1)(d))',
    'Parts of the return left blank':
        'ریٹرن کے خالی رہ گئے حصے',
    'Audit report not filed before the return':
        'آڈٹ رپورٹ ریٹرن سے پہلے داخل نہیں ہوئی',
    'Tax paid details missing in the updated return':
        'اپڈیٹڈ ریٹرن میں ادا کیے ٹیکس کی تفصیل نہیں',
    'MAT or AMT credit does not match':
        'MAT یا AMT کریڈٹ میل نہیں کھاتا',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'فارم میں آپ کی آمدنی کے لیے دکھنے والا ہر شیڈول، حصہ اور کالم بھریں، ہر مد کی آمدنی، کل مجموعی آمدنی اور کل آمدنی سمیت۔ پھر درست کیا ہوا ریٹرن اپلوڈ کریں۔',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'پہلے اپنے چارٹرڈ اکاؤنٹنٹ سے پورٹل پر ٹیکس آڈٹ رپورٹ داخل کروائیں۔ پھر درست کیا ہوا ریٹرن اپلوڈ کریں، تاکہ وہ رپورٹ کے بعد آئے۔',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'اپڈیٹڈ ریٹرن میں ٹیکس، سود، فیس اور اضافی ٹیکس کا ہر چالان درج کریں۔ یہ اپڈیٹڈ ریٹرن بھرنے سے پہلے ہی ادا کرنے ہوتے ہیں (دفعہ 267(1))۔',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'صرف وہی کریڈٹ لیں جو آپ کے پچھلے ریٹرن میں آگے لے جایا گیا اور محکمے کی کسی تبدیلی کے بعد منظور ہے، اور رقم درست کریں۔',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'یقین نہیں: فارم میں آپ کی آمدنی کے لیے دکھنے والا ہر شیڈول دیکھیں، اور جانچیں کہ کل مجموعی آمدنی اور کل آمدنی بھری ہیں۔',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'یقین نہیں: جو کریڈٹ آپ لے رہے ہیں، اسے پچھلے ریٹرن میں آگے لے جائے گئے کریڈٹ سے ملائیں، محکمے کی کسی تبدیلی کے بعد۔',
    'Applies':
        'لاگو ہے',
    'Does not apply':
        'لاگو نہیں',
    'Not relevant':
        'متعلق نہیں',
    'Last date to fix (15 days, section 263(7)(a))':
        'ٹھیک کرنے کی آخری تاریخ (15 دن، دفعہ 263(7)(a))',
    'Days left':
        'باقی دن',
    'Days late':
        'تاخیر کے دن',
    'If not fixed in time':
        'وقت پر ٹھیک نہ ہو تو',
    'Invalid return':
        'ناقابلِ قبول ریٹرن',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'اگر ترمیم شدہ ریٹرن کا وقت ابھی کھلا ہے تو ابھی اس سے ٹھیک کریں، یا نقص کا نوٹس آنے پر پندرہ دن کے اندر (دفعہ 263(7)(a))۔',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'ریٹرن میں نقص صرف قاعدہ 166(1) کی چار شرطوں سے ہوتا ہے۔ نیچے نشان والی جانچیں۔',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'پھر بھی نوٹس آیا ہو تو اس میں لکھا نقص پڑھیں اور ریٹرن کا وہ حصہ جانچیں: قاعدہ 166(1) میں صرف یہی چار شرطیں ہیں۔',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'وقت پر نقص ٹھیک نہ ہو تو ریٹرن ناقابلِ قبول مانا جاتا ہے، جیسے آپ نے بھرا ہی نہیں (دفعہ 263(7)(b))۔ ہماری سمجھ میں تب دیر سے یا نہ بھرے ریٹرن کا سود لگ سکتا ہے (دفعہ 423)، اور اس ریٹرن کا نقصان آگے نہیں لے جایا جا سکتا (دفعہ 121)۔',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'پندرہ دن کے بعد مگر تشخیص سے پہلے ٹھیک کیا تو اسیسنگ آفیسر تاخیر معاف کر سکتا ہے (دفعہ 263(7)(c))۔',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'پندرہ دن نوٹس کی تاریخ کے اگلے دن سے گنے گئے ہیں۔ پورٹل کا FAQ انہیں نوٹس ملنے کے دن سے گنتا ہے: اپنے نوٹس کی تاریخ مانیں، اور ضرورت ہو تو وقت ختم ہونے سے پہلے مزید وقت مانگیں۔',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'بورڈ کچھ لوگوں کے لیے کوئی شرط ہٹا یا بدل سکتا ہے (قاعدہ 166(2))۔ یہ صفحہ ایسی اطلاعات نہیں جانچتا۔',
    'How to answer the notice':
        'نوٹس کا جواب کیسے دیں',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'ای فائلنگ پورٹل پر: Pending Actions، پھر e-Proceedings، پھر View Notice۔',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree چن کر درست کیا ہوا ریٹرن اپلوڈ کریں، یا Disagree چن کر لکھیں کہ ریٹرن میں نقص کیوں نہیں۔',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID سنبھال کر رکھیں، اور درست کیے ہوئے ریٹرن کی ای ویریفکیشن کریں۔',
    'Value':
        'قدر',
    'Notice explainer':
        'نوٹس سمجھیں',
    'Revised return checker':
        'ترمیم شدہ ریٹرن جانچ',
    'Tax audit checker':
        'ٹیکس آڈٹ جانچ',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'آپ کے ریٹرن میں $1نقص$2 لگتا ہے'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'آپ کے ریٹرن میں $3 جگہ $1نقص$2 لگتا ہے'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     'جن حصوں کے بارے میں $1یقین نہیں$2، انہیں جانچیں'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'چار میں سے کوئی شرط $1لاگو نہیں$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1 تک ٹھیک کریں: ای فائلنگ پورٹل پر درست کیے ہوئے ریٹرن کے ساتھ نوٹس کا جواب دیں۔'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'پندرہ دن $1 کو ختم ہو گئے۔ پھر بھی ٹھیک کریں: تشخیص سے پہلے اسیسنگ آفیسر ریٹرن کو درست مان سکتا ہے (دفعہ 263(7)(c))۔'),
    ('^(\\d+) days?$',
     '$1 دن'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
