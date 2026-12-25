"""Sindhi page sd/business-limits-meter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/business_limits.py (the form) and static/t/biz-limits.js (round-64).
Every figure in the result comes from the English text through P; section numbers stay as in English."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, RATE, EM, EM2

Y = C.TAX_YEAR

PAGE = dict(
    name='ڪاروبار جي حدن جو ميٽر',
    title=f'ڪاروبار جي حدن جو ميٽر: آڊٽ، حساب ڪتاب، GST، اندازي وارو ٽيڪس، سنڌي ۾، {Y}' + f" | {C.SITE_NAME}",
    desc='هيستائين ۽ متوقع وصولي داخل ڪريو: اندازي واري ٽيڪس اسڪيم، ٽيڪس آڊٽ، حساب ڪتاب ۽ GST رجسٽريشن جي حدن کان اڳ ڪيتري گنجائش باقي آهي.',
    blurb='هن سال توهان جي ڪاروبار ڪهڙيون حدون پار ڪيون، ۽ ڪيتري گنجائش باقي آهي.',
    h1='ڪاروبار جي حدن جو ميٽر',
    lede='هن سال هيستائين وصولي ۽ باقي سال ۾ متوقع وصولي داخل ڪريو. ڏسو ته اندازي واري ٽيڪس اسڪيم، ٽيڪس آڊٽ، حساب ڪتاب ۽ GST رجسٽريشن جي حدن کان اڳ ڪيتري گنجائش باقي آهي، ۽ ڪهڙيون حدون توهان پار ڪري چڪا آهيو.',
    small=f'رهاڪو فرد يا HUF لاءِ، ٽيڪس سال {Y}، نئين نظام جي بنيادي ڇوٽ سان. انگ صرف ڪاروبار يا پيشي جا.' + " " + SHORT,
    secs=[('حدون', [
        'اندازي واري ٽيڪس اسڪيم (سيڪشن 58): ٽرن اوور ₹2 ڪروڙ تائين، يا ₹3 ڪروڙ جيڪڏهن نقد وصولي جو 5% يا گهٽ هجي؛ سيڪشن 62(4) جي لسٽ واري پيشي لاءِ ₹50 لک يا ₹75 لک.',
        'ٽيڪس آڊٽ (سيڪشن 63): ٽرن اوور ₹1 ڪروڙ کان وڌيڪ، يا ₹10 ڪروڙ جيڪڏهن نقد وصولي ۽ نقد ادائگي ٻئي 5% يا گهٽ هجن؛ پيشي ۾ ₹50 لک کان وڌيڪ. اسڪيم جي حد اندر ورتل نفعو ظاهر ڪريو ته آڊٽ ناهي.',
        'حساب ڪتاب (سيڪشن 62): گذريل ٽن مان ڪنهن سال آمدني ₹2,50,000 کان يا ٽرن اوور ₹25 لک کان وڌيڪ هجي؛ سيڪشن 62(4) جي لسٽ واري پيشي لاءِ هميشه.',
        'GST رجسٽريشن: سامان لاءِ ₹40 لک کان، خدمتن لاءِ ₹20 لک کان وڌيڪ ٽرن اوور، ڪجهه رياستن ۾ گهٽ. پار ٿيڻ جي 30 ڏينهن ۾ رجسٽريشن ڪرايو.',
    ]), ('ميٽر ڪيئن ڪم ڪري ٿو', [
        'سال جو توهان جو انگ = هيستائين مليل رقم ۽ 31 مارچ 2027 تائين متوقع رقم؛ باقي گنجائش هر حد تائين جو فاصلو آهي.',
        'بنيادي ڇوٽ کان وڌيڪ آمدني سان ورتل نفعي کان گهٽ ظاهر ڪرڻ تي هن ئي سال حساب ڪتاب ۽ آڊٽ ضروري آهن (سيڪشن 58(3) ۽ 62(2)(c)).',
        'هي معلومات آهي، صلاح ناهي. ضابطا اهي ئي آهن جيڪي ٽيڪس آڊٽ، حساب ڪتاب ۽ GST رجسٽريشن چيڪر ۾ آهن.',
    ])])

W = {}

E = {
    'Your business':
        'توهان جو ڪاروبار',
    'Your work':
        'توهان جو ڪم',
    'The section 62(4) list: legal, medical, engineering, architecture, accountancy, technical consultancy, interior decoration, information technology, company secretary':
        'سيڪشن 62(4) جي لسٽ: قانوني، طبي، انجنيئرنگ، آرڪيٽيڪچر، اڪائونٽنسي، فني صلاح، انٽيريئر ڊيڪوريشن، انفارميشن ٽيڪنالاجي (IT)، ڪمپني سيڪريٽري',
    'A business selling goods':
        'سامان وڪڻڻ وارو ڪاروبار',
    'A business selling services':
        'خدمتون ڏيڻ وارو ڪاروبار',
    'A business selling goods and services':
        'سامان ۽ خدمتون، ٻنهي وارو ڪاروبار',
    'A profession on the section 62(4) list':
        'سيڪشن 62(4) جي لسٽ وارو پيشو',
    'Another profession or freelancing':
        'ٻيو پيشو يا فري لانسنگ',
    'Pick your state':
        'پنهنجي رياست چونڊيو',
    'Your state or union territory':
        'توهان جي رياست يا مرڪزي علائقو',
    'For the GST limit, which is lower in some states':
        'GST جي حد لاءِ، جيڪا ڪجهه رياستن ۾ گهٽ آهي',
    'Receipts for 2026-27':
        '2026-27 جي وصولي',
    'Receipts so far':
        'هيستائين وصولي',
    'Sales or fees since 1 April 2026':
        '1 اپريل 2026 کان وڪرو يا في',
    'Expected for the rest of the year':
        'باقي سال ۾ متوقع',
    'Up to 31 March 2027':
        '31 مارچ 2027 تائين',
    'Share received in cash (%)':
        'نقد ۾ مليل حصو (%)',
    'Cash, and cheques or drafts that are not account payee':
        'نقد، ۽ چيڪ يا ڊرافٽ جيڪي اڪائونٽ پيئي ناهن',
    'More than 5% of my payments are in cash':
        'منهنجون 5% کان وڌيڪ ادائگيون نقد ۾ ٿين ٿيون',
    'Then the audit limit is ₹1 crore, not ₹10 crore':
        'تڏهن آڊٽ جي حد ₹10 ڪروڙ نه، ₹1 ڪروڙ آهي',
    'Profit and other income':
        'نفعو ۽ ٻي آمدني',
    'Profit you will declare for the year':
        'سال جو نفعو جيڪو توهان ظاهر ڪندا',
    'Blank: the presumptive profit (6% or 8%, or 50%)':
        'خالي: ورتل نفعو (6% يا 8%، يا 50%)',
    'Other income':
        'ٻي آمدني',
    'Salary after the standard deduction, interest, rent and the rest':
        'معياري ڪٽوتي کان پوءِ پگهار، سود، ڪرايو وغيره',
    'I used the presumptive scheme in any of the last five years':
        'گذريل پنجن سالن مان ڪنهن سال مون اندازي واري ٽيڪس اسڪيم ورتي هئي',
    'Declaring less now brings books and an audit (section 58(7) and (8))':
        'هاڻي گهٽ ظاهر ڪرڻ تي حساب ڪتاب ۽ آڊٽ ضروري (سيڪشن 58(7) ۽ (8))',
    'Do you need a tax audit?':
        'ڇا توهان کي ٽيڪس آڊٽ گهرجي؟',
    'Do you need books of account?':
        'ڇا توهان کي حساب ڪتاب رکڻا پوندا؟',
    'Do you need GST registration?':
        'ڇا توهان کي GST رجسٽريشن گهرجي؟',
    'Presumptive tax':
        'اندازي وارو ٽيڪس',
    'Assumes you are a resident individual or HUF, the figures are for the business or profession alone, and the basic exemption is the new regime’s.':
        'مڃيو ويو آهي ته توهان رهاڪو فرد يا HUF آهيو، انگ صرف ڪاروبار يا پيشي جا آهن، ۽ بنيادي ڇوٽ نئين نظام جي آهي.',
    'Enter your receipts so far this year and what you expect for the rest of it.':
        'هن سال هيستائين وصولي ۽ باقي سال ۾ متوقع وصولي داخل ڪريو.',
    'Within':
        'حد اندر',
    'Close: within 10%':
        'ويجهو: 10% اندر',
    'Crossed already: out of the scheme':
        'پار ٿي چڪي: اسڪيم کان ٻاهر',
    'Expected to cross: out of the scheme':
        'پار ٿيڻ جي اميد: اسڪيم کان ٻاهر',
    'Audit needed':
        'آڊٽ ضروري',
    'Audit probably needed':
        'آڊٽ شايد ضروري',
    'Over, but excused while you declare the presumptive profit':
        'پار، پر ورتل نفعو ظاهر ڪندا رهو ته ڇوٽ',
    'Always needed for a profession on the section 62(4) list':
        'سيڪشن 62(4) جي لسٽ واري پيشي لاءِ هميشه ضروري',
    'Probably needed: the Act doesn’t clearly excuse the presumptive scheme':
        'شايد ضروري: ايڪٽ اندازي واري ٽيڪس اسڪيم کي صاف ڇوٽ نٿو ڏئي',
    'Crossed: books from 2027-28':
        'پار: 2027-28 کان حساب ڪتاب',
    'Crossed: books probably needed from 2027-28':
        'پار: 2027-28 کان حساب ڪتاب شايد ضروري',
    'Enter your profit to check':
        'جانچڻ لاءِ پنهنجو نفعو داخل ڪريو',
    'Needed: you declare less than the presumptive profit':
        'ضروري: توهان ورتل نفعي کان گهٽ ظاهر ڪريو ٿا',
    'Crossed already: register within 30 days':
        'پار ٿي چڪي: 30 ڏينهن ۾ رجسٽريشن ڪرايو',
    'Expected to cross: register within 30 days of crossing':
        'پار ٿيڻ جي اميد: پار ٿيڻ جي 30 ڏينهن ۾ رجسٽريشن ڪرايو',
    'Not open to this work':
        'هن ڪم لاءِ موجود ناهي',
    'Presumptive scheme (section 58)':
        'اندازي واري ٽيڪس اسڪيم (سيڪشن 58)',
    'Tax audit (section 63)':
        'ٽيڪس آڊٽ (سيڪشن 63)',
    'Books of account (section 62)':
        'حساب ڪتاب (سيڪشن 62)',
    'Books: turnover (section 62)':
        'حساب ڪتاب: ٽرن اوور (سيڪشن 62)',
    'Books: income (section 62)':
        'حساب ڪتاب: آمدني (سيڪشن 62)',
    'Books this year (section 62(2)(c))':
        'هن سال حساب ڪتاب (سيڪشن 62(2)(c))',
    'GST registration (CGST Act section 22)':
        'GST رجسٽريشن (CGST ايڪٽ جو سيڪشن 22)',
    '<em>No</em> limit crossed':
        '<em>ڪا به</em> حد پار ناهي',
    'Receipts for the year':
        'سال جي وصولي',
    'Next limit':
        'ايندڙ حد',
    'Room left before it':
        'ان کان اڳ باقي گنجائش',
    'Limit':
        'حد',
    'Limit amount':
        'حد جي رقم',
    'Room left':
        'باقي گنجائش',
    'Your figure':
        'توهان جو انگ',
    'Status':
        'حالت',
    '<b>Read two ways.</b> Declaring less than the presumptive profit, with income above the basic exemption, brings books and an audit under section 58(3) on a plain reading; some read it as only for those who used the scheme in the last five years. Check with a CA.':
        '<b>ٻن طريقن سان پڙهيو وڃي ٿو.</b> بنيادي ڇوٽ کان وڌيڪ آمدني سان ورتل نفعي کان گهٽ ظاهر ڪرڻ تي، سڌو پڙهڻ سان سيڪشن 58(3) ۾ حساب ڪتاب ۽ آڊٽ ضروري آهن؛ ڪي ماڻهو ان کي صرف انهن لاءِ مڃين ٿا جن گذريل پنجن سالن ۾ اسڪيم ورتي هئي. ڪنهن CA کان پڇو.',
    '<b>Your state has a lower GST limit.</b> The lower figure is used here; confirm it with your state’s GST office.':
        '<b>توهان جي رياست ۾ GST جي حد گهٽ آهي.</b> هتي گهٽ رقم ورتي وئي آهي؛ پنهنجي رياست جي GST آفيس کان تصديق ڪريو.',
    '<b>Choose your state.</b> Some states have lower GST limits; until you do, the general limit is used.':
        '<b>پنهنجي رياست چونڊيو.</b> ڪجهه رياستن ۾ GST جي حد گهٽ آهي؛ تيستائين عام حد ورتي وئي آهي.',
    'Room left is the limit minus this year’s figure (receipts so far plus what you expect); a minus figure means you are over it.':
        'باقي گنجائش = حد منفي هن سال جو انگ (هيستائين ۽ متوقع وصولي)؛ منفي انگ جو مطلب آهي ته توهان حد پار ڪري چڪا آهيو.',
    'Crossing a books limit this year brings books for the next three years (section 62(2)(a)); declaring less than the presumptive profit brings them this year (section 62(2)(c)).':
        'هن سال حساب ڪتاب جي ڪا حد پار ٿئي ته ايندڙ ٽن سالن تائين حساب ڪتاب رکڻا پوندا (سيڪشن 62(2)(a))؛ ورتل نفعي کان گهٽ ظاهر ڪرڻ تي هن ئي سال (سيڪشن 62(2)(c)).',
    'GST turnover counts every supply under your PAN across India, exempt ones and exports included, and some cases need registration from the first rupee, such as selling goods to another state.':
        'GST جي ٽرن اوور ۾ توهان جي PAN هيٺ سڄي ڀارت جي هر سپلاءِ ڳڻي وڃي ٿي، ڇوٽ واري ۽ برآمد به؛ ڪجهه حالتن ۾ پهرين روپئي کان رجسٽريشن ضروري آهي، جيئن ٻي رياست ۾ سامان وڪڻڻ.',
    'A cheque or draft that is not account payee counts as cash (sections 58(9) and 63(5)(b)).':
        'جيڪو چيڪ يا ڊرافٽ اڪائونٽ پيئي ناهي، اهو نقد ڳڻيو وڃي ٿو (سيڪشن 58(9) ۽ 63(5)(b)).',
    'So far plus expected':
        'هيستائين ۽ متوقع',
    'Received in cash':
        'نقد ۾ مليل',
    'Presumptive profit':
        'ورتل نفعو',
    '6% of receipts by bank or UPI, 8% of cash':
        'بئنڪ يا UPI ذريعي مليل وصولي جو 6%، نقد جو 8%',
    'Profit for the year':
        'سال جو نفعو',
    'As you entered':
        'جيئن توهان داخل ڪيو',
    'Taken as the presumptive profit':
        'ورتل نفعو ورتو ويو',
    'Total income':
        'ڪل آمدني',
    'Profit plus other income':
        'نفعو ۽ ٻي آمدني',
    'Basic exemption':
        'بنيادي ڇوٽ',
    'New regime':
        'نئون نظام',
    'Result':
        'نتيجو',
    'No limit crossed':
        'ڪا به حد پار ناهي',
}

P = [
    (r"^" + EM + r"(\d+) of (\d+)" + EM2 + r" limits crossed$",
     '$3 مان $1$2$4 حدون پار'),
    (r"^Receipts for 2026-27: " + A + r" \(" + A + r" so far and " + A + r" expected\), " + RATE + r" in cash\.$",
     '2026-27 جي وصولي: $1 (هيستائين $2 ۽ متوقع $3)، $4 نقد ۾.'),
    (r"^" + RATE + r" of receipts$",
     'وصولي جو $1'),
    (r"^Business limits for 2026-27: (\d+) of (\d+) crossed\.$",
     '2026-27 ۾ ڪاروبار جون حدون: $2 مان $1 پار.'),
]
