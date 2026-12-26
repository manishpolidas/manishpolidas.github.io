"""sd page sd/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 جو ريٽرن: رستا، في ۽ وياج',
    title='2026-27 جو ريٽرن رهجي ويو يا غلط؟ رستا، في ۽ وياج' + " | " + C.SITE_NAME,
    desc='2026-27 جو ريٽرن رهجي ويو يا غلط آهي؟ ڪنهن تاريخ تي ڏسو: آخري تاريخ، دير سان، نظرثاني ٿيل ۽ تازو ڪيل ريٽرن جي مدت، ليٽ في ۽ وياج.',
    blurb='2026-27 جو ريٽرن ڀرڻ رهجي ويو يا ان ۾ غلطي ملي؟ اپريل 2027 کان ڪنهن تاريخ تي کليل رستا: دير سان، نظرثاني ٿيل يا تازو ڪيل ريٽرن، في ۽ وياج.',
    h1='2026-27 جو ريٽرن رهجي ويو يا غلط؟ توهان جا رستا، في ۽ وياج',
    lede='ٽيڪس سال 2026-27 انڪم ٽيڪس ايڪٽ، 2025 هيٺ پهريون سال آهي، ۽ ان جو ريٽرن اپريل 2027 کان ڀري سگهبو. ٻڌايو ته توهان جي آمدني ڪهڙي قسم جي آهي، ريٽرن ڀريو آهي يا نه، ۽ ان ۾ تبديلي گهرجي يا نه. توهان کي ان تاريخ تي کليل رستو، ان جي آخري تاريخ، في ۽ نه ڀريل ٽيڪس تي وياج نظر ايندو.',
    small='رڳو ٽيڪس سال 2026-27 ۽ عام معاملن لاءِ: اهڙو سال نه جنهن جو تعين (assessment)، تلاشي يا سروي هلي رهيو هجي، ۽ ٽرانسفر پرائسنگ رپورٽ وارو معاملو نه. ' + SHORT,
    secs=[
        ('2026-27 جا رستا ۽ تاريخون', [
            'اصل ريٽرن (دفعو 263(1)): 31 جولاءِ 2027 تائين؛ آڊٽ کان سواءِ ڪاروباري آمدني هجي ته 31 آگسٽ 2027، آڊٽ هجي ته 31 آڪٽوبر 2027. ڪا في ناهي.',
            'دير سان ريٽرن (دفعو 263(4)): 31 ڊسمبر 2027 تائين، يعني ٽيڪس سال ختم ٿيڻ جي نون مهينن اندر. ليٽ في: ڪل آمدني ₹5 لک تائين هجي ته ₹1,000، ان کان وڌيڪ ₹5,000 (دفعو 428(a))، گڏ نه ڀريل ٽيڪس تي مهيني جو 1% وياج (دفعو 423).',
            'نظرثاني ٿيل ريٽرن (دفعو 263(5)، فنانس ايڪٽ، 2026 سان بدليل): 31 مارچ 2028 تائين، يعني ٽيڪس سال ختم ٿيڻ جي ٻارهن مهينن اندر. 31 ڊسمبر 2027 کان پوءِ اها ئي في لڳي ٿي (دفعو 428(b)).',
            'تازو ڪيل ريٽرن (دفعو 263(6)): 31 مارچ 2032 تائين، ايندڙ مالي سال جي پڄاڻي کان 48 مهينا، ٽيڪس ۽ وياج جي 25% کان 70% تائين اضافي ٽيڪس سان.',
        ]),
        ('ڪيئن استعمال ڪجي', [
            'پنهنجي آمدني جو قسم چونڊيو، ٻڌايو ته ريٽرن ڀريو آهي يا نه ۽ ان ۾ تبديلي گهرجي يا نه.',
            'چاهيو ته ڪل آمدني ۽ نه ڀريل ٽيڪس وجهو: آمدني سان في طئي ٿئي ٿي، بقايا ٽيڪس سان وياج.',
            'تاريخ خالي ڇڏيو ته ڀارت جي اڄ جي تاريخ ورتي وڃي ٿي؛ 31 مارچ 2027 کان پوءِ جي ڪا تاريخ چونڊي ڏسو ته تڏهن ڇا کليل هوندو.',
        ]),
        ('ڌيان رکو', [
            '2026-27 جو ريٽرن ٽيڪس سال ختم ٿيڻ (31 مارچ 2027) کان پوءِ ئي ڀري سگهجي ٿو. 25 ڊسمبر 2026 تائين پورٽل تي 2026-27 جا فارم نه آيا هئا: ڀرڻ کان اڳ تاريخون ۽ في اتي جانچي وٺو.',
            'اهي تاريخون ۽ رقمون ايڪٽ کي اسان جي سمجهه مطابق پڙهي ڏنيون ويون آهن. ڪو به ريٽرن 30 ڏينهن اندر اي ويريفائي ٿيڻ تي ئي ڳڻيو ويندو آهي.',
            'هي صفحو ڪجهه به فائل نٿو ڪري، دير جي معافي جو فيصلو نٿو ڪري، ۽ 30 نومبر وارا ٽرانسفر پرائسنگ معاملا نٿو ڏسي.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'توهان جو 2026-27 جو ريٽرن',
    'Your income':
        'توهان جي آمدني',
    'Salary, pension or other income':
        'پگهار، پينشن يا ٻي آمدني',
    'Business, no audit':
        'ڪاروبار، آڊٽ ناهي',
    'Accounts audited':
        'حسابن جو آڊٽ ٿئي ٿو',
    'Filed your 2026-27 return?':
        '2026-27 جو ريٽرن ڀريو آهي؟',
    'Not yet':
        'اڃا نه',
    'If filed: need to change something?':
        'ڀريو آهي ته: ڪجهه بدلائڻو آهي؟',
    'Correct a mistake or add income':
        'غلطي درست ڪرڻي آهي يا آمدني ملائڻي آهي',
    'Fee and interest':
        'في ۽ وياج',
    'Total income for 2026-27':
        '2026-27 جي ڪل آمدني',
    'Tax unpaid at the due date':
        'آخري تاريخ تي نه ڀريل ٽيڪس',
    'Your tax less TDS and advance tax':
        'توهان جو ٽيڪس، TDS ۽ اڳواٽ ٽيڪس گهٽائي',
    'Check another date':
        'ڪا ٻي تاريخ جانچيو',
    'Blank is today; pick a date to plan ahead':
        'خالي ڇڏيو ته اڄ جي تاريخ؛ اڳتي جي رٿابندي لاءِ تاريخ چونڊيو',
    'Your routes':
        'توهان جا رستا',
    'Choose whether you filed your 2026-27 return.':
        'چونڊيو ته توهان 2026-27 جو ريٽرن ڀريو آهي يا نه.',
    'Work out the late fee and interest':
        'ليٽ في ۽ وياج ڳڻيو',
    'Work out the tax on an updated return':
        'تازو ڪيل ريٽرن تي ٽيڪس ڳڻيو',
    '1 day left':
        '1 ڏينهن باقي',
    'today is the last day':
        'اڄ آخري ڏينهن آهي',
    'Every window for 2026-27 has closed.':
        '2026-27 جا سڀ رستا بند ٿي ويا آهن.',
    'Enter the tax unpaid at the due date to see the interest.':
        'وياج ڏسڻ لاءِ آخري تاريخ تي نه ڀريل ٽيڪس وجهو.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'تازو ڪيل ريٽرن رڳو آمدني يا ٽيڪس وڌائي سگهي ٿو. جنهن غلطي سان توهان جو ٽيڪس گهٽجي ها، اها هن طرح درست نٿي ٿي سگهي.',
    'Route':
        'رستو',
    'On this date':
        'هن تاريخ تي',
    'Cost':
        'خرچ',
    'Original return':
        'اصل ريٽرن',
    'Belated return (not filed)':
        'دير سان ريٽرن (نه ڀريل)',
    'Revised return (filed)':
        'نظرثاني ٿيل ريٽرن (ڀريل)',
    'Updated return':
        'تازو ڪيل ريٽرن',
    'No fee':
        'ڪا في ناهي',
    'Fee by income':
        'آمدني مطابق في',
    'Fee by income, plus interest':
        'آمدني مطابق في، گڏ وياج',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'ان سان طئي ٿئي ٿو ته في $1 ٿيندي يا $2'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 تائين آمدني تي $1 ۽ ان کان وڌيڪ تي $3 (جيڪڏهن ريٽرن ڀرڻ لازمي نه هو ته ڪا في ناهي)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 تائين آمدني تي $1 ۽ ان کان وڌيڪ تي $3'),
    ('^(\\d+) days left$',
     '$1 ڏينهن باقي'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'ڪجهه ڀرڻو ناهي: $1توهان جو ريٽرن جيئن آهي تيئن رهندو$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27 جا سڀ رستا بند ٿي ويا آهن: $1چارٽرڊ اڪائونٽنٽ سان ڳالهايو$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'ٽيڪس سال 2026-27 $1 تي ختم ٿئي ٿو: $2توهان جو ريٽرن $3 تائين ڀرڻو آهي$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'توهان جو ريٽرن $1 تائين ڀرڻو آهي: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'دير سان ريٽرن $1 تائين کليل آهي: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'دير سان ريٽرن جي مدت $1 تي ختم ٿي: $2تازو ڪيل ريٽرن يا دير جي معافي$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'پنهنجي ريٽرن ۾ نظرثاني ڪريو: $1$2 تائين کليل$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'نظرثاني جي مدت $1 تي ختم ٿي: $2تازو ڪيل ريٽرن$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 جو ريٽرن ٽيڪس سال ختم ٿيڻ کان پوءِ ئي، اي فائلنگ پورٽل تي ان جا فارم اچڻ تي ڀري سگهجي ٿو. $1 تائين ڀريو ته نه ليٽ في لڳندي، نه دير جو وياج.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1 تائين ڀريو ته نه ليٽ في لڳندي، نه دير جو وياج.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'آخري تاريخ $1 هئي. هاڻي ڀريل ريٽرن تي $2 ليٽ في (دفعو 428(a)) لڳي ٿي، ۽ آخري تاريخ تي نه ڀريل ٽيڪس تي هر مهيني يا ان جي حصي لاءِ $3 وياج (دفعو 423). $4ليٽ فائلنگ في ڪيلڪيوليٽر$5 ڏسو.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 جو تازو ڪيل ريٽرن (دفعو 263(6)) $1 تائين کليل آهي. ان ۾ ٽيڪس وڌڻ گهرجي: اهو توهان جو ٽيڪس گهٽائي يا رقم واپسي وڌائي نٿو سگهي، ۽ سال ۾ هڪ ئي ٿيندو آهي. $2 تائين ڀريو ته ٽيڪس ۽ وياج جو $3 اضافي ٽيڪس لڳي ٿو (دفعو 267(5)). $4تازو ڪيل ريٽرن ڪيلڪيوليٽر$5 ڏسو.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'دير جي معافي کان پوءِ ريٽرن: رقم واپسي وٺڻي هجي يا نقصان اڳتي کڻي وڃڻو هجي، ۽ حقيقي مجبوري هجي، ته توهان دير جي معافي (condonation) گهري سگهو ٿا ۽ منظوري کان پوءِ ئي ريٽرن ڀري سگهو ٿا. ريٽرن فائلنگ گائيڊ ۾ $1دير جي معافي کان پوءِ فائلنگ$2 ڏسو.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 تائين نظرثاني ڪريو ته ڪا في ناهي؛ اها ٽيڪس سال ختم ٿيڻ جي نون مهينن بعد جي تاريخ آهي. ان کان پوءِ في $2 آهي (دفعو 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1 کان پوءِ، يعني ٽيڪس سال ختم ٿيڻ جي نون مهينن بعد، نظرثاني ٿيل ريٽرن تي $2 في لڳي ٿي (دفعو 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'نظرثاني ٿيل ريٽرن توهان جي ڀريل ريٽرن جي جاءِ وٺي ٿو: آمدني، ڪٽوتيون، TDS ڪريڊٽ يا تفصيل. $1نظرثاني ٿيل ريٽرن جي جانچ$2 ڏسو.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ڪا غلطي ملي ته نظرثاني ٿيل ريٽرن $1 تائين کليل آهي. $2نظرثاني ٿيل ريٽرن جي جانچ$3 ڏسو.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'نظرثاني جي مدت $1 تي ختم ٿي. ڪا رهجي ويل آمدني ملي ته تازو ڪيل ريٽرن $2 تائين کليل آهي.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'تازو ڪيل ريٽرن جي مدت $1 تائين هئي. ان کان پوءِ به کاتو ٻيهر تعين ڪري سگهي ٿو.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'تاريخ گذري وئي ته دير سان ريٽرن $1 تائين کليل آهي، $2 ليٽ في (دفعو 428(a)) ۽ نه ڀريل ٽيڪس تي مهيني جي $3 وياج (دفعو 423) سان.'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 بقايا ٽيڪس تي وياج: $4 تائين $3 مهينن جو $2، ۽ $6 تي ڀريو ته $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 تائين کليل (ڀريل ريٽرن کان پوءِ شايد $2 جي ٻئي ڏينهن کان ئي: پورٽل تي جانچيو)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 تائين کليل'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 کان بند'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 جي ٻئي ڏينهن کان'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 في، گڏ وياج'),
    ('^(₹[\\d,]+) fee$',
     '$1 في'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 تائين ڪا في ناهي'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 کان $2 تائين اضافي ٽيڪس'),
    ('^(\\d+%) more tax$',
     '$1 اضافي ٽيڪس'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 جي تاريخ تي جانچيو ويو. ڪو به ريٽرن $2 ڏينهن اندر اي ويريفائي ڪريو، نه ته اهو نه ڀريل سمجهيو ويندو آهي. هي معلومات آهي، صلاح ناهي: جنهن سال جو تعين هلي رهيو هجي، ان لاءِ چارٽرڊ اڪائونٽنٽ کان پڇو.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 جي ريٽرن لاءِ منهنجا رستا: $1'),
]
