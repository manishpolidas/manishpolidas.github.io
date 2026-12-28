"""ur page ur/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='اپیل کی آخری تاریخ اور فیس',
    title='انکم ٹیکس اپیل کی آخری تاریخ اور فیس: کمشنر (اپیل) اور ٹریبونل' + " | " + C.SITE_NAME,
    desc='انکم ٹیکس کے حکم کے خلاف اپیل کی آخری تاریخ، فیس، فارم (Form 35 / 99 یا Form 36 / 115) اور پہلے بھرنے والا ٹیکس، دفعہ 358 اور 362 کے مطابق۔',
    blurb='انکم ٹیکس کے حکم کے خلاف اپیل کی آخری تاریخ، فیس، فارم، اور اپیل سے پہلے بھرنے والا ٹیکس۔',
    h1='اپیل کی آخری تاریخ اور فیس',
    lede='ٹیکس کا تعین، جرمانہ یا کوئی اور حکم غلط لگتا ہے؟ وہ آپ کو جس تاریخ کو ملا، ڈالیں۔ آپ کو اپیل کی آخری تاریخ، فیس، فارم، پہلی اپیل سے پہلے بھرنے والا ٹیکس، اور یہ نظر آئے گا کہ کیا درستگی (rectification) آسان رہے گی۔',
    small='تیس دن حکم ملنے کے اگلے دن سے گنے جاتے ہیں، جیسا عام طور پر ہوتا ہے؛ چھٹی پر پڑنے والا آخری دن آگے نہیں کیا جاتا۔ یہ مدتوں کی رہنمائی ہے، آپ کے معاملے کا فیصلہ نہیں۔ ' + SHORT,
    secs=[
        ('مدت، فیس اور فارم', [
            'پہلی اپیل: کمشنر (اپیل) یا جوائنٹ کمشنر (اپیل) کے پاس Form 35 / 99 پر (قاعدہ 167)، ای فائلنگ پورٹل پر، مطالبے کا نوٹس یا حکم ملنے سے 30 دن کے اندر (انکم ٹیکس ایکٹ، 2025 کی دفعہ 358(3)؛ پرانی 249)۔ فیس (دفعہ 358(2)): کل آمدنی ₹1,00,000 تک ₹250، ₹2,00,000 تک ₹500، اس سے اوپر ₹1,000؛ کل آمدنی کے بارے میں نہ ہو تو ₹250۔',
            'اپیلیٹ ٹریبونل: Form 36 / 115 (قاعدہ 193)، حکم ملنے والے مہینے کے آخر سے دو مہینے کے اندر (دفعہ 362(3)؛ پرانی 253)۔ فیس (دفعہ 362(6)): ₹500، ₹1,500، یا متعین آمدنی کا 1%، زیادہ سے زیادہ ₹10,000؛ باقی معاملوں میں ₹500۔ دیر سے اپیل صرف معقول وجہ پر مانی جاتی ہے (دفعہ 358(5)، 362(5))۔',
        ]),
        ('پہلے ٹیکس بھریں، اور معافی کی درخواست', [
            'پہلی اپیل تبھی مانی جاتی ہے جب اپنے ریٹرن کی آمدنی پر ٹیکس بھر دیا گیا ہو (دفعہ 358(6)(a))؛ ریٹرن نہ ہو تو واجب ایڈوانس ٹیکس کے برابر رقم، جس سے کمشنر (اپیل) چھوٹ دے سکتے ہیں (دفعہ 358(7))۔',
            'دفعہ 440 کے تحت اپیل کی جگہ جرمانے کی معافی مانگی جا سکتی ہے (فنانس ایکٹ، 2026 نے دفعہ 440 بدلی ہے)۔ نامنظور ہونے پر درخواست سے نامنظوری تک کے دن تیس دنوں میں نہیں گنے جاتے (دفعہ 358(4))؛ منظور ہونے پر اپیل نہیں ہو سکتی۔ یہ فیصلہ چارٹرڈ اکاؤنٹنٹ کے ساتھ کریں۔',
        ]),
        ('درستگی یا اپیل؟', [
            'درستگی (rectification) (دفعہ 287، پرانی 154) ریکارڈ پر صاف غلطی ٹھیک کرتی ہے، جیسے چھوٹا ہوا TDS کریڈٹ۔ کوئی فیس نہیں؛ حکم کے مالی سال کے آخر سے چار سال تک مانگی جا سکتی ہے (دفعہ 287(8))۔',
            'اپیل اختلاف کے لیے ہے۔ ہماری سمجھ میں درستگی مانگنے سے اپیل کا وقت نہیں رکتا، اس لیے ضرورت ہو تو وقت پر اپیل بھی کریں۔',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'حکم',
    'Where does the appeal go?':
        'اپیل کہاں جائے گی؟',
    'Commissioner (Appeals)':
        'کمشنر (اپیل)',
    'Appellate Tribunal':
        'اپیلیٹ ٹریبونل',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'اسیسنگ آفیسر کے حکم کے خلاف پہلی اپیل کمشنر (اپیل) یا جوائنٹ کمشنر (اپیل) کے پاس جاتی ہے۔ ان کے حکم کے خلاف اپیل اپیلیٹ ٹریبونل کے پاس جاتی ہے۔',
    'What is the order?':
        'حکم کس قسم کا ہے؟',
    'Assessment or reassessment':
        'ٹیکس کا تعین یا دوبارہ تعین',
    'Penalty order':
        'جرمانے کا حکم',
    'Intimation that changed your return':
        'اطلاع جس نے آپ کا ریٹرن بدلا',
    'Rectification order':
        'درستگی (rectification) کا حکم',
    'TDS or TCS order':
        'TDS یا TCS کا حکم',
    'Other order':
        'کوئی اور حکم',
    'Used for an appeal to the Commissioner (Appeals)':
        'کمشنر (اپیل) کے پاس اپیل کے لیے',
    'Date you received it':
        'آپ کو ملنے کی تاریخ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'تعین یا جرمانے کے لیے، مطالبے کا نوٹس (notice of demand) ملنے کی تاریخ؛ کسی اور حکم کے لیے، حکم ملنے کی تاریخ',
    'Check as on':
        'اس تاریخ پر جانچیں',
    'Blank is today':
        'خالی چھوڑیں تو آج کی تاریخ',
    'Fee':
        'فیس',
    'Total income in the order':
        'حکم میں کل آمدنی',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'جیسی اسیسنگ آفیسر نے نکالی۔ اپیل کل آمدنی کے بارے میں نہ ہو تو خالی چھوڑیں',
    'Tax to pay before a first appeal':
        'پہلی اپیل سے پہلے بھرنے والا ٹیکس',
    'Did you file a return for that year?':
        'کیا آپ نے اس سال کا ریٹرن بھرا تھا؟',
    'Tax due on the income in your return':
        'آپ کے ریٹرن کی آمدنی پر بنتا ٹیکس',
    'Tax on the income you returned, before TDS and other payments':
        'آپ کی بتائی آمدنی پر ٹیکس، TDS اور دوسری ادائیگیوں سے پہلے',
    'Tax already paid for that year':
        'اس سال کا پہلے سے بھرا ٹیکس',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS، TCS، ایڈوانس ٹیکس اور سیلف اسیسمنٹ ٹیکس',
    'Waiver application (section 440)':
        'معافی کی درخواست (دفعہ 440)',
    'Date you applied for the waiver':
        'معافی کے لیے درخواست کی تاریخ',
    'Date the rejection reached you':
        'نامنظوری ملنے کی تاریخ',
    'Blank if there is no decision yet':
        'ابھی فیصلہ نہ ہوا ہو تو خالی چھوڑیں',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'صرف تب، جب آپ نے اسیسنگ آفیسر سے جرمانے کی معافی مانگی ہو',
    'Your appeal':
        'آپ کی اپیل',
    'Enter the date you received the order.':
        'حکم ملنے کی تاریخ ڈالیں۔',
    'Check the dates.':
        'تاریخیں جانچیں۔',
    'Enter the date you applied for the waiver as well.':
        'معافی کی درخواست کی تاریخ بھی ڈالیں۔',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'تاریخیں جانچیں: معافی کی درخواست حکم کے بعد آتی ہے، اور نامنظوری درخواست کے بعد۔',
    'Amounts can’t be below zero.':
        'رقمیں صفر سے کم نہیں ہو سکتیں۔',
    'Appeal not about total income':
        'اپیل کل آمدنی کے بارے میں نہیں',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'آپ کی معافی کی درخواست تیس دن ختم ہونے کے بعد دی گئی، اس لیے کوئی وقت نہیں چھوٹتا۔',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'دفعہ 440 کی معافی کی درخواست صرف تعین یا جرمانے کے حکم پر وقت روکتی ہے، اس لیے اس کی تاریخیں یہاں نہیں لی گئیں۔',
    'Time paused while your waiver application is pending':
        'معافی کی درخواست زیرِ غور ہے، تب تک وقت رکا ہوا ہے',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'اگر درخواست نامنظور ہوئی تو باقی دن نامنظوری ملنے کے اگلے دن سے پھر گنے جائیں گے (دفعہ 358(4))۔',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ای فائلنگ پورٹل پر کمشنر (اپیل) کے پاس Form 35 / 99 بھریں۔',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'اپیلیٹ ٹریبونل کے پاس Form 36 / 115 بھریں۔',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'تاخیر معاف کرنے کی درخواست کے ساتھ آپ اب بھی اپیل کر سکتے ہیں۔ یہ صرف معقول وجہ ہونے پر مانی جاتی ہے (دفعہ 358(5))۔',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'تاخیر معاف کرنے کی درخواست کے ساتھ آپ اب بھی اپیل کر سکتے ہیں۔ یہ صرف معقول وجہ ہونے پر مانی جاتی ہے (دفعہ 362(5))۔',
    'Appeal to':
        'اپیل کس کے پاس',
    'Form':
        'فارم',
    'Time limit':
        'مدت',
    '30 days, section 358(3)':
        '30 دن، دفعہ 358(3)',
    'Two months, section 362(3)':
        'دو مہینے، دفعہ 362(3)',
    'Days left once the rejection reaches you':
        'نامنظوری ملنے کے بعد باقی دن',
    'Last date':
        'آخری تاریخ',
    'Days left':
        'باقی دن',
    'Days late':
        'تاخیر کے دن',
    'Waiver application days left out (section 358(4))':
        'معافی کی درخواست کے نہ گنے گئے دن (دفعہ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'معافی کی درخواست کی آخری تاریخ (دفعہ 440(2))',
    'Appeal fee':
        'اپیل کی فیس',
    'Pay before filing (section 358(6))':
        'اپیل سے پہلے بھریں (دفعہ 358(6))',
    'Advance tax due':
        'واجب ایڈوانس ٹیکس',
    'Rectification open until (section 287(8))':
        'درستگی اس تاریخ تک کھلی (دفعہ 287(8))',
    'Form 35 / 99':
        'فارم 35 / 99',
    'Form 36 / 115':
        'فارم 36 / 115',
    'As you entered':
        'جیسا آپ نے ڈالا',
    'Less tax already paid':
        'منفی: پہلے سے بھرا ٹیکس',
    'TDS, TCS, advance and self-assessment tax':
        'TDS، TCS، ایڈوانس اور سیلف اسیسمنٹ ٹیکس',
    'Pay before filing':
        'اپیل سے پہلے بھریں',
    'Not less than zero':
        'صفر سے کم نہیں',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'آپ نے ریٹرن نہیں بھرا، اس لیے اپیل سے پہلے اس سال کے واجب ایڈوانس ٹیکس کے برابر رقم بھریں، یا کمشنر (اپیل) سے اس کی چھوٹ مانگیں (دفعہ 358(7))۔',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'درستگی ریکارڈ پر صاف نظر آنے والی غلطی کے لیے ہے، اور چار سال اس مالی سال کے آخر سے گنے جاتے ہیں جس میں حکم جاری ہوا: اوپر کی تاریخ اسے وہ سال مانتی ہے جس میں حکم آپ کو ملا۔',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'تیس دن یا دو مہینے حکم ملنے کے اگلے دن سے گنے گئے ہیں۔ آخری دن اتوار یا چھٹی ہو تو اس سے پہلے اپیل کریں۔',
    'Before you file':
        'اپیل سے پہلے',
    'Keep the order, the notice of demand and the date each reached you.':
        'حکم، مطالبے کا نوٹس اور ہر ایک کے ملنے کی تاریخ سنبھال کر رکھیں۔',
    'Pay the tax on your own return first, and keep the challan.':
        'پہلے اپنے ریٹرن کا ٹیکس بھریں، اور چالان رکھیں۔',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'کمشنر (اپیل) کا حکم اور اپنی Form 35 / 99 والی اپیل رکھیں۔',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'اپیل کی بنیادیں (grounds of appeal) لکھیں: جس بات سے اختلاف ہے، ہر ایک الگ سطر میں۔',
    'Value':
        'قدر',
    'Notice explainer':
        'نوٹس سمجھیں',
    'Revised return checker':
        'ترمیم شدہ ریٹرن جانچ',
    'Intimation checker':
        'اطلاع (intimation) جانچ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپیل کی آخری تاریخ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپیل کا وقت $1$2$3 کو ختم ہو گیا'),
    ('^(\\d+) days?$',
     '$1 دن'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'کل آمدنی $1 تک'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'کل آمدنی $1 سے زیادہ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'کل آمدنی کا $1، زیادہ سے زیادہ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'کل آمدنی کا $1، اگلے پورے روپے تک'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ٹریبونل سے مطالبے پر روک (stay of demand) مانگنے کی فیس $1 اور ہے (دفعہ 362(8))۔ دفعہ 358(6) کے تحت اپیل سے پہلے اپنے ریٹرن کا ٹیکس بھرنا ہوتا ہے: یہ پہلی اپیل میں ہو چکا تھا۔'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 فیس بھریں اور ای فائلنگ پورٹل پر Form 35 / 99 بھریں۔'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 فیس بھریں اور ٹریبونل کے پاس Form 36 / 115 بھریں۔'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'کیا نوٹس وقت پر آیا؟'})
# ---- END round-64 tax-time-limits-checker
