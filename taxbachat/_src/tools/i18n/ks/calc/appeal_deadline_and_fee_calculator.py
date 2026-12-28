"""ks page ks/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='اپیلٕچ آخری تٲریخ تہٕ فیس',
    title='انکم ٹیکس اپیلٕچ آخری تٲریخ تہٕ فیس: کمشنر (اپیل) تہٕ ٹریبونل' + " | " + C.SITE_NAME,
    desc='انکم ٹیکس حُکمس خلاف اپیلٕچ آخری تٲریخ، فیس، فارم (Form 35 / 99 یا Form 36 / 115) تہٕ گۄڈٕ بَرنُک ٹیکس، دفعہ 358 تہٕ 362 مُطٲبِق۔',
    blurb='انکم ٹیکس حُکمس خلاف اپیلٕچ آخری تٲریخ، فیس، فارم، تہٕ اپیلہٕ برونٛہہ بَرنُک ٹیکس۔',
    h1='اپیلٕچ آخری تٲریخ تہٕ فیس',
    lede='ٹیکسُک تعیُن، جُرمانہٕ یا بیٛاکھ کانٛہہ حُکم چھُ غلط باسان؟ سُہ یَتھ تٲریخِ توٚہہِ میوٗل، تِم درج کٔرِو۔ توٚہہِ یِیہِ اپیلٕچ آخری تٲریخ، فیس، فارم، گۄڈنِکہِ اپیلہٕ برونٛہہ بَرنُک ٹیکس، تہٕ یہِ نَظرِ زِ کیا دُرستی (rectification) آسہِ آسان۔',
    small='ترٕہ دۄہ چھِ حُکم مِلنہٕ پَتہٕ دۄیِمہِ دۄہہٕ پؠٹھہٕ گَنٛزرَنہٕ یِوان، یِتھہٕ پٲٹھۍ عام پٲٹھۍ گَژھان چھُ؛ چھُٹی پؠٹھ پیوٚن وول آخری دۄہ چھُ نہٕ برونٛہہ کَرنہٕ یِوان۔ یہِ چھےٚ مُدتَن ہٕنٛز رَہنُمٲیی، توٚہنٛدِس معاملس پؠٹھ فیصلہٕ نہٕ۔ ' + SHORT,
    secs=[
        ('مُدَت، فیس تہٕ فارم', [
            'گۄڈنیُک اپیل: کمشنر (اپیل) یا جوائنٹ کمشنر (اپیل) نِش Form 35 / 99 پؠٹھ (قاعدٕ 167)، ای فائلنگ پورٹلس پؠٹھ، مطالبٕچ نوٹِس یا حُکم مِلنہٕ پَتہٕ 30 دۄہن اَندر (انکم ٹیکس ایکٹ، 2025 ہُک دفعہ 358(3)؛ پرون 249)۔ فیس (دفعہ 358(2)): کُل آمدنی ₹1,00,000 تام ₹250، ₹2,00,000 تام ₹500، تَمہِ کھۄتہٕ زیادٕ ₹1,000؛ کُل آمدنی ہِنٛدِ بابت نہٕ آسہِ تہٕ ₹250۔',
            'اپیلیٹ ٹریبونل: Form 36 / 115 (قاعدٕ 193)، حُکم مِلنٕکہِ رٮ۪تہٕ کہِ آخرٕ پؠٹھہٕ زٕ رٮ۪تھ اَندر (دفعہ 362(3)؛ پرون 253)۔ فیس (دفعہ 362(6)): ₹500، ₹1,500، یا متعیٚن آمدنی ہُنٛد 1%، زیادٕ کھۄتہٕ زیادٕ ₹10,000؛ باقی معاملن منٛز ₹500۔ دیرِ سان اپیل چھُ صِرف معقول وجہ پؠٹھ مانٛنہٕ یِوان (دفعہ 358(5)، 362(5))۔',
        ]),
        ('گۄڈٕ ٹیکس بٔرِو، تہٕ مٲفی ہٕنٛز درخواست', [
            'گۄڈنیُک اپیل چھُ تیلہِ مانٛنہٕ یِوان یَلہِ پنُن ریٹرنہٕ کہِ آمدنی ہُنٛد ٹیکس بَرنہٕ آمُت آسہِ (دفعہ 358(6)(a))؛ ریٹرن نہٕ آسہِ تہٕ واجب اؠڈوانس ٹیکس یوٚت رَقم، یَتھ منٛز کمشنر (اپیل) چھوٗٹ دِتھ ہیٚکہِ (دفعہ 358(7))۔',
            'دفعہ 440 تحت ہیٚکہِ اپیلہٕ بَدلہٕ جُرمانٕچ مٲفی مَنٛگنہٕ یِتھ (فائنانس ایکٹ، 2026 کوٚر دفعہ 440 تبدیل)۔ نامنظور گژھنہٕ پؠٹھ چھِ نہٕ درخواستہِ پؠٹھہٕ نامنظوری تام دۄہ ترٕہن دۄہن منٛز گَنٛزرَنہٕ یِوان (دفعہ 358(4))؛ منظور گژھنہٕ پؠٹھ ہیٚکہِ نہٕ اپیل گَژھِتھ۔ یہِ فیصلہٕ کٔرِو چارٹرڈ اکاؤنٹنٹس سٕتۍ۔',
        ]),
        ('دُرستی یا اپیل؟', [
            'دُرستی (rectification) (دفعہ 287، پرون 154) چھےٚ ریکارڈس پؠٹھ صاف غلطی ٹھیک کران، مِثالے ژَھٹِتھ گومُت TDS کریڈٹ۔ کانٛہہ فیس نہٕ؛ حُکمہٕ کہِ مالی ؤرِیُک آخرٕ پؠٹھہٕ ژور ؤری تام ہیٚکہِ مَنٛگنہٕ یِتھ (دفعہ 287(8))۔',
            'اپیل چھُ اِختلافہٕ خٲطرٕ۔ سانٛہِ سمجھہِ مُطٲبِق چھُ نہٕ دُرستی مَنٛگنہٕ سٕتۍ اپیلُک وَقت رۄکان، تَوے ضرورت آسہِ تہٕ کٔرِو وَقتس پؠٹھ اپیل تہِ۔',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'حُکم',
    'Where does the appeal go?':
        'اپیل کَتھ گَژھہِ؟',
    'Commissioner (Appeals)':
        'کمشنر (اپیل)',
    'Appellate Tribunal':
        'اپیلیٹ ٹریبونل',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'اسیسنگ آفیسرٕ سٕندِس حُکمس خلاف گۄڈنیُک اپیل گَژھان کمشنر (اپیل) یا جوائنٹ کمشنر (اپیل) نِش۔ تِہندِس حُکمس خلاف اپیل گَژھان اپیلیٹ ٹریبونل نِش۔',
    'What is the order?':
        'حُکم کُس قٕسمُک چھُ؟',
    'Assessment or reassessment':
        'ٹیکسُک تعیُن یا دوبارٕ تعیُن',
    'Penalty order':
        'جُرمانُک حُکم',
    'Intimation that changed your return':
        'اِطلاع یَمہِ توٚہنٛد ریٹرن بَدلوو',
    'Rectification order':
        'دُرستی (rectification) ہُک حُکم',
    'TDS or TCS order':
        'TDS یا TCS ہُک حُکم',
    'Other order':
        'بیٛاکھ کانٛہہ حُکم',
    'Used for an appeal to the Commissioner (Appeals)':
        'کمشنر (اپیل) نِش اپیل خٲطرٕ',
    'Date you received it':
        'توٚہہِ مِلنٕچ تٲریخ',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'تعیُن یا جُرمانہٕ خٲطرٕ، مطالبٕچ نوٹِس (notice of demand) مِلنٕچ تٲریخ؛ بیٛاکھ حُکمہٕ خٲطرٕ، حُکم مِلنٕچ تٲریخ',
    'Check as on':
        'یِمہِ تٲریخِ پؠٹھ جانٛچِو',
    'Blank is today':
        'خٲلی ترٲوِو تہٕ اَزٕچ تٲریخ',
    'Fee':
        'فیس',
    'Total income in the order':
        'حُکمس منٛز کُل آمدنی',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'یِتھہٕ پٲٹھۍ اسیسنگ آفیسرَن کٔڑ۔ اپیل کُل آمدنی ہِنٛدِ بابت نہٕ آسہِ تہٕ خٲلی ترٲوِو',
    'Tax to pay before a first appeal':
        'گۄڈنِکہِ اپیلہٕ برونٛہہ بَرنُک ٹیکس',
    'Did you file a return for that year?':
        'کیا توٚہۍ بٔرۍ تَمہِ ؤرِیُک ریٹرن؟',
    'Tax due on the income in your return':
        'توٚہنٛدِس ریٹرنس منٛز آمدنی پؠٹھ بنان ٹیکس',
    'Tax on the income you returned, before TDS and other payments':
        'توٚہہِ ہاونہٕ آمٕژ آمدنی پؠٹھ ٹیکس، TDS تہٕ باقی ادائیگی برونٛہہ',
    'Tax already paid for that year':
        'تَمہِ ؤرِیُک گۄڈے بٔرِتھ ٹیکس',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS، TCS، اؠڈوانس ٹیکس تہٕ سیلف اسیسمنٹ ٹیکس',
    'Waiver application (section 440)':
        'مٲفی ہٕنٛز درخواست (دفعہ 440)',
    'Date you applied for the waiver':
        'مٲفی خٲطرٕ درخواست ہٕنٛز تٲریخ',
    'Date the rejection reached you':
        'نامنظوری مِلنٕچ تٲریخ',
    'Blank if there is no decision yet':
        'وۄنۍ تام فیصلہٕ نہٕ آسہِ گوٚمُت تہٕ خٲلی ترٲوِو',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'صِرف تیلہِ، یَدٕوے توٚہۍ اسیسنگ آفیسرَس نِشہِ جُرمانٕچ مٲفی مَنٛگ',
    'Your appeal':
        'توٚہنٛد اپیل',
    'Enter the date you received the order.':
        'حُکم مِلنٕچ تٲریخ درج کٔرِو۔',
    'Check the dates.':
        'تٲریخ جانٛچِو۔',
    'Enter the date you applied for the waiver as well.':
        'مٲفی ہٕنٛز درخواست ہٕنٛز تٲریخ تہِ درج کٔرِو۔',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'تٲریخ جانٛچِو: مٲفی ہٕنٛز درخواست چھےٚ حُکمہٕ پَتہٕ یِوان، تہٕ نامنظوری درخواستہِ پَتہٕ۔',
    'Amounts can’t be below zero.':
        'رَقم ہیٚکہِ نہٕ صِفرٕ کھۄتہٕ کم آسِتھ۔',
    'Appeal not about total income':
        'اپیل چھےٚ نہٕ کُل آمدنی ہِنٛدِ بابت',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'توٚہنٛز مٲفی ہٕنٛز درخواست آیہِ ترٕہن دۄہن پَتہٕ دِنہٕ، تَوے چھُ نہٕ کانٛہہ وَقت ترٲونہٕ یِوان۔',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'دفعہ 440 ہٕنٛز مٲفی ہٕنٛز درخواست چھےٚ صِرف تعیُن یا جُرمانُک حُکم آسنہٕ پؠٹھ وَقت روٗکان، تَوے آیہِ نہٕ تٔمِچ تٲریخ یتھ نِنہٕ۔',
    'Time paused while your waiver application is pending':
        'مٲفی ہٕنٛز درخواست زیرِ غور آسنہٕ تام چھُ وَقت رۄکِتھ',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'یَدٕوے درخواست نامنظور گَژھہِ، تہٕ باقی دۄہ گَنٛزرَنہٕ یِن نامنظوری مِلنہٕ پَتہٕ دۄیِمہِ دۄہہٕ پؠٹھہٕ دوبارٕ (دفعہ 358(4))۔',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ای فائلنگ پورٹلس پؠٹھ کمشنر (اپیل) نِش Form 35 / 99 بٔرِو۔',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'اپیلیٹ ٹریبونل نِش Form 36 / 115 بٔرِو۔',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'دیر مٲف کرنٕچ درخواست سٕتۍ ہیٚکِو توٚہۍ وۄنۍ تہِ اپیل کٔرِتھ۔ یہِ چھےٚ صِرف معقول وجہ آسنہٕ پؠٹھ مانٛنہٕ یِوان (دفعہ 358(5))۔',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'دیر مٲف کرنٕچ درخواست سٕتۍ ہیٚکِو توٚہۍ وۄنۍ تہِ اپیل کٔرِتھ۔ یہِ چھےٚ صِرف معقول وجہ آسنہٕ پؠٹھ مانٛنہٕ یِوان (دفعہ 362(5))۔',
    'Appeal to':
        'اپیل کٔمِس نِش',
    'Form':
        'فارم',
    'Time limit':
        'مُدَت',
    '30 days, section 358(3)':
        '30 دۄہ، دفعہ 358(3)',
    'Two months, section 362(3)':
        'زٕ رٮ۪تھ، دفعہ 362(3)',
    'Days left once the rejection reaches you':
        'نامنظوری مِلنہٕ پَتہٕ باقی دۄہ',
    'Last date':
        'آخری تٲریخ',
    'Days left':
        'باقی دۄہ',
    'Days late':
        'دیرِ ہٕنٛدۍ دۄہ',
    'Waiver application days left out (section 358(4))':
        'مٲفی ہٕنٛز درخواستُک نہٕ گَنٛزرَنہٕ آمٕتۍ دۄہ (دفعہ 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'مٲفی ہٕنٛز درخواست ہٕنٛز آخری تٲریخ (دفعہ 440(2))',
    'Appeal fee':
        'اپیلٕچ فیس',
    'Pay before filing (section 358(6))':
        'اپیلہٕ برونٛہہ بٔرِو (دفعہ 358(6))',
    'Advance tax due':
        'واجب اؠڈوانس ٹیکس',
    'Rectification open until (section 287(8))':
        'دُرستی یِمہِ تٲریخِ تام کھۄلِتھ (دفعہ 287(8))',
    'Form 35 / 99':
        'فارم 35 / 99',
    'Form 36 / 115':
        'فارم 36 / 115',
    'As you entered':
        'یِتھہٕ پٲٹھۍ توٚہۍ درج کوٚر',
    'Less tax already paid':
        'کم: گۄڈے بٔرِتھ ٹیکس',
    'TDS, TCS, advance and self-assessment tax':
        'TDS، TCS، اؠڈوانس تہٕ سیلف اسیسمنٹ ٹیکس',
    'Pay before filing':
        'اپیلہٕ برونٛہہ بٔرِو',
    'Not less than zero':
        'صِفرٕ کھۄتہٕ کم نہٕ',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'توٚہۍ بٔرۍ نہٕ ریٹرن، تَوے بٔرِو اپیلہٕ برونٛہہ تَمہِ ؤرِیُک واجب اؠڈوانس ٹیکس یوٚت رَقم، یا مَنٛگِو کمشنر (اپیل) نِشہِ چھوٗٹ (دفعہ 358(7))۔',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'دُرستی چھےٚ ریکارڈس پؠٹھ صاف نَظر یِنہٕ وٲلِس غلطی خٲطرٕ، تہٕ ژور ؤری چھِ گَنٛزرَنہٕ یِوان تَمہِ مالی ؤرِیُک آخرٕ پؠٹھہٕ یَتھ منٛز حُکم آو: پؠٹھِم تٲریخ چھےٚ تَتھ سُہ ؤری مانان یَتھ منٛز حُکم توٚہہِ میوٗل۔',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'ترٕہ دۄہ یا زٕ رٮ۪تھ چھِ حُکم مِلنہٕ پَتہٕ دۄیِمہِ دۄہہٕ پؠٹھہٕ گَنٛزرَنہٕ آمٕتۍ۔ آخری دۄہ آتھوار یا چھُٹی آسہِ تہٕ کٔرِو تَمہِ برونٛہہ اپیل۔',
    'Before you file':
        'اپیلہٕ برونٛہہ',
    'Keep the order, the notice of demand and the date each reached you.':
        'حُکم، مطالبٕچ نوٹِس تہٕ پرٛٮ۪تھ اَکِس مِلنٕچ تٲریخ رٹِو حِفاظتہٕ سان۔',
    'Pay the tax on your own return first, and keep the challan.':
        'گۄڈٕ بٔرِو پنُن ریٹرنُک ٹیکس، تہٕ تھٲوِو چالان۔',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'کمشنر (اپیل) سُنٛد حُکم تہٕ پنُن Form 35 / 99 وول اپیل تھٲوِو۔',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'اپیلٕچ بُنیاد (grounds of appeal) لیٛکھِو: یَتھ کتھہِ سٕتۍ اِختلاف چھُ، پرٛٮ۪تھ اَکھ اَلگ سٕطرس منٛز۔',
    'Value':
        'قٲمت',
    'Notice explainer':
        'نوٹِس سمجھِو',
    'Revised return checker':
        'ترمیم شُدہ ریٹرن جانٛچ',
    'Intimation checker':
        'اِطلاع (intimation) جانٛچ',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپیلٕچ آخری تٲریخ: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'اپیلُک وَقت گوٚو $1$2$3 ختم'),
    ('^(\\d+) days?$',
     '$1 دۄہ'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'کُل آمدنی $1 تام'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'کُل آمدنی $1 کھۄتہٕ زیادٕ'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'کُل آمدنی ہُنٛد $1، زیادٕ کھۄتہٕ زیادٕ $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'کُل آمدنی ہُنٛد $1، نیٚبرِم پوٗرٕ روپیہِ تام'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'ٹریبونلس نِشہِ مطالبس پؠٹھ روک (stay of demand) مَنٛگنٕچ فیس چھےٚ $1 بیٚیہِ (دفعہ 362(8))۔ دفعہ 358(6) تحت چھُ اپیلہٕ برونٛہہ پنُن ریٹرنُک ٹیکس بَرُن پَزان: سُہ گوٚو گۄڈنِکہِ اپیلہِ منٛزے۔'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 فیس بٔرِو تہٕ ای فائلنگ پورٹلس پؠٹھ Form 35 / 99 بٔرِو۔'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 فیس بٔرِو تہٕ ٹریبونل نِش Form 36 / 115 بٔرِو۔'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'کیا نوٹِس آو وَقتس پیٚٹھ؟'})
# ---- END round-64 tax-time-limits-checker
