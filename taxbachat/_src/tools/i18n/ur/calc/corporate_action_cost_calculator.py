"""ur page ur/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='بونس، رائٹس اور ڈی مرجر لاگت کیلکولیٹر',
    title='بونس شیئر، رائٹس ایشو اور ڈی مرجر: لاگت اور رکھنے کی تاریخ' + " | " + C.SITE_NAME,
    desc='بونس ایشو، رائٹس ایشو یا ڈی مرجر کے بعد ہر لاٹ کی لاگت اور رکھنے کی تاریخ، 2025 کے ایکٹ کی دفعہ 90(6)، 73 اور 2(101) کے مطابق۔',
    blurb='بونس شیئر، رائٹس شیئر یا ڈی مرجر سے شیئر ملے؟ ہر لاٹ کی لاگت اور رکھنے کی تاریخ دیکھیں۔',
    h1='بونس، رائٹس اور ڈی مرجر لاگت کیلکولیٹر',
    lede='بونس ایشو، رائٹس ایشو یا ڈی مرجر آپ کے شیئرز کو الگ الگ لاٹ میں بانٹ دیتا ہے، ہر ایک کی اپنی لاگت اور تاریخ۔ آپ کے پاس جو شیئر تھے اور کمپنی کی شرائط درج کریں۔ ہر لاٹ کی لاگت، فی شیئر لاگت، کس تاریخ سے گنا جائے گا اور کب طویل مدتی بنے گا، نظر آئے گا۔',
    small='شیئر کے کسر چھوڑ دیے جاتے ہیں۔ دکھائی گئی تاریخ سے 12 مہینے (لسٹڈ) یا 24 مہینے پورے ہونے کے اگلے دن سے لاٹ طویل مدتی بنتا ہے، اس لیے ٹھیک سالگرہ کے دن بیچنا اب بھی قلیل مدتی ہے۔ اصل اعداد آپ کے کانٹریکٹ نوٹ اور کمپنی کے نوٹس سے طے ہوتے ہیں۔ ' + SHORT,
    secs=[
        ('ہر کارپوریٹ ایکشن کے اصول', [
            'بونس شیئرز کی لاگت صفر ہے اور وہ الاٹمنٹ (allotment) کی تاریخ سے گنے جاتے ہیں (دفعہ 90(6)(d)، پرانی 55(2)(aa)؛ دفعہ 2(101))۔ اصل شیئر اپنی لاگت اور تاریخ رکھتے ہیں۔ لیے گئے رائٹس شیئرز کی لاگت وہی ہے جو آپ نے ادا کی (دفعہ 90(6)(c))، اور وہ الاٹمنٹ کی تاریخ سے گنے جاتے ہیں۔ بیچا یا چھوڑا گیا رائٹس کا حق صفر لاگت کا ہے اور پیشکش کی تاریخ سے گنا جاتا ہے (دفعہ 90(6)(b))۔',
            'ڈی مرجر میں نئی کمپنی کے شیئرز کی لاگت آپ کی اصل لاگت کا A × B ÷ C ہے، باقی اصل شیئرز کے پاس رہتی ہے (دفعہ 73، جدول: سلسلہ نمبر 14 اور 15، پرانی 49(2C) اور (2D))۔ B ڈی مرجر میں منتقل اثاثوں کی خالص بک ویلیو ہے اور C ڈی مرجر سے ٹھیک پہلے کمپنی کی نیٹ ورتھ: ادا شدہ شیئر سرمایہ اور عام ریزرو (دفعہ 73(2)(c))۔ نئی کمپنی ہندوستانی ہو تو اس کے شیئر اصل شیئر خریدنے کی تاریخ سے گنے جاتے ہیں (دفعہ 2(101))۔',
        ]),
        ('قلیل مدتی یا طویل مدتی', [
            'ہندوستان کے اسٹاک ایکسچینج پر لسٹڈ شیئر 12 مہینے سے زیادہ رکھنے پر طویل مدتی ہوتے ہیں؛ اَن لسٹڈ یا غیر ملکی شیئر 24 مہینے سے زیادہ پر (دفعہ 2(101)، پرانی 2(42A))۔ بونس اور رائٹس شیئرز کی گنتی الاٹمنٹ کی تاریخ سے الگ شروع ہوتی ہے، اس لیے اصل شیئر طویل مدتی ہوں تب بھی یہ قلیل مدتی ہو سکتے ہیں۔',
            'شیئر ملنا فروخت نہیں ہے۔ ہماری سمجھ میں ٹیکس صرف بیچنے پر بنتا ہے، اور تب یہی لاگت اور تاریخ کام آتی ہے۔',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'کارپوریٹ ایکشن',
    'What did the company do?':
        'کمپنی نے کیا کیا؟',
    'Bonus issue':
        'بونس ایشو',
    'Rights issue':
        'رائٹس ایشو',
    'Demerger':
        'ڈی مرجر',
    'Are the shares listed on a stock exchange in India?':
        'کیا شیئر ہندوستان کے کسی اسٹاک ایکسچینج پر لسٹڈ ہیں؟',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'لسٹڈ: 12 مہینے بعد طویل مدتی۔ ورنہ 24 مہینے بعد (دفعہ 2(101))',
    'Your shares before it':
        'اس سے پہلے آپ کے شیئر',
    'Number of shares you held':
        'آپ کے پاس کتنے شیئر تھے',
    'Before the bonus, rights or demerger':
        'بونس، رائٹس یا ڈی مرجر سے پہلے',
    'What you paid for them, in all':
        'ان پر کل کتنا ادا کیا',
    '₹, with the charges of buying':
        '₹، خریدنے کے خرچ سمیت',
    'Date you bought them':
        'آپ نے انہیں کب خریدا',
    'Shares bought on different days: one purchase at a time':
        'الگ الگ دن خریدے شیئر: ایک بار میں ایک خریداری',
    'The company’s terms':
        'کمپنی کی شرائط',
    'New shares in the ratio':
        'تناسب میں نئے شیئر',
    'The first number: 1 in a 1:2 ratio':
        'پہلا عدد: 1:2 کے تناسب میں 1',
    'For every this many shares held':
        'ہر اتنے شیئرز پر',
    'The second number: 2 in a 1:2 ratio':
        'دوسرا عدد: 1:2 کے تناسب میں 2',
    'Date of allotment':
        'الاٹمنٹ (allotment) کی تاریخ',
    'For rights you sold, the date of the offer':
        'بیچے گئے رائٹس کے لیے پیشکش کی تاریخ',
    'Did you take the rights shares?':
        'کیا آپ نے رائٹس شیئر لیے؟',
    'Yes, I paid for them':
        'ہاں، میں نے ان کی رقم ادا کی',
    'No, I sold or gave up the right':
        'نہیں، میں نے حق بیچ دیا یا چھوڑ دیا',
    'Price paid per rights share':
        'ہر رائٹس شیئر پر ادا کی گئی قیمت',
    '₹, as in the offer':
        '₹، جیسا پیشکش میں تھا',
    'What did the company publish?':
        'کمپنی نے کیا شائع کیا؟',
    'Net book value and net worth':
        'خالص بک ویلیو اور نیٹ ورتھ',
    'A cost split percentage':
        'لاگت کی تقسیم کا فیصد',
    'Net book value of the assets transferred':
        'ڈی مرجر میں منتقل اثاثوں کی خالص بک ویلیو (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'جیسا کمپنی نے شائع کیا، کسی بھی اکائی میں، جیسے ₹ کروڑ',
    'Net worth of the company before the demerger':
        'ڈی مرجر سے پہلے کمپنی کی نیٹ ورتھ',
    'Paid-up capital plus general reserves, in the same unit':
        'ادا شدہ سرمایہ اور عام ریزرو، اسی اکائی میں',
    'Share of the cost for the new company, in %':
        'نئی کمپنی کے حصے کی لاگت، % میں',
    'From the company’s note to shareholders':
        'شیئر ہولڈرز کے لیے کمپنی کے نوٹ سے',
    'Enter your shares and the company’s terms to see each lot.':
        'ہر لاٹ دیکھنے کے لیے اپنے شیئر اور کمپنی کی شرائط درج کریں۔',
    'Your lots':
        'آپ کے لاٹ',
    'Short-term or long-term on the sale date':
        'فروخت کی تاریخ پر قلیل یا طویل مدتی',
    'Tax on the shares you sell':
        'بیچے گئے شیئرز پر ٹیکس',
    'Check the dates.':
        'تاریخیں جانچیں۔',
    'Enter the number of shares you held and the date you bought them.':
        'آپ کے پاس کتنے شیئر تھے اور انہیں کب خریدا، درج کریں۔',
    'Enter what you paid for the shares.':
        'شیئرز کے لیے آپ نے جو ادا کیا، درج کریں۔',
    'Enter the ratio: new shares for every so many shares held.':
        'تناسب درج کریں: ہر اتنے شیئرز پر کتنے نئے شیئر۔',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'اس تناسب پر آپ کو ایک بھی نیا شیئر نہیں ملتا۔ تناسب اور شیئرز کی تعداد جانچیں۔',
    'Enter the date of the offer.':
        'پیشکش کی تاریخ درج کریں۔',
    'Enter the date of allotment.':
        'الاٹمنٹ کی تاریخ درج کریں۔',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'الاٹمنٹ کی تاریخ شیئر خریدنے کی تاریخ سے پہلے ہے۔ دونوں تاریخیں جانچیں۔',
    'Enter the price you paid per rights share.':
        'ہر رائٹس شیئر پر ادا کی گئی قیمت درج کریں۔',
    'Enter the net book value and the net worth the company published.':
        'کمپنی کی شائع کردہ خالص بک ویلیو اور نیٹ ورتھ درج کریں۔',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'خالص بک ویلیو نیٹ ورتھ سے زیادہ ہے: اس سے نئے شیئرز پر آپ کی پوری لاگت سے بھی زیادہ چلی جائے گی۔ کمپنی کے اعداد جانچیں۔',
    'Lot':
        'لاٹ',
    'Shares':
        'شیئر',
    'Cost per share':
        'فی شیئر لاگت',
    'Held from':
        'کس تاریخ سے',
    'Long-term if sold from':
        'اس تاریخ سے بیچیں تو طویل مدتی',
    'Original shares':
        'اصل شیئر',
    'Original shares, after the demerger':
        'اصل شیئر، ڈی مرجر کے بعد',
    'Bonus shares':
        'بونس شیئر',
    'Rights shares':
        'رائٹس شیئر',
    'Rights entitlement sold':
        'بیچا گیا رائٹس کا حق',
    'New company’s shares':
        'نئی کمپنی کے شیئر',
    'New shares':
        'نئے شیئر',
    'Cost of the bonus shares':
        'بونس شیئرز کی لاگت',
    'Nil (section 90(6)(d))':
        'صفر (دفعہ 90(6)(d))',
    'Cost of the rights shares':
        'رائٹس شیئرز کی لاگت',
    'Cost of the rights entitlement':
        'رائٹس کے حق کی لاگت',
    'Nil (section 90(6)(b))':
        'صفر (دفعہ 90(6)(b))',
    'New company’s share of the cost':
        'نئی کمپنی کے حصے کی لاگت',
    'Left with the original shares':
        'اصل شیئرز کے پاس بچی لاگت',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'رائٹس کا حق 12 مہینے کے اصول کے لیے لسٹڈ مانا جاتا ہے یا نہیں، یہ یہاں طے نہیں۔ زیادہ تر حق پیشکش کے چند ہفتوں میں بک جاتے ہیں، جو دونوں صورتوں میں قلیل مدتی ہے۔',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'ہماری سمجھ میں نئی کمپنی کے شیئر آپ کی خریداری کی تاریخ تبھی رکھتے ہیں جب وہ ہندوستانی کمپنی ہو (دفعہ 2(101))۔ نیٹ ورتھ کا مطلب ہے ڈی مرجر سے ٹھیک پہلے کمپنی کی کتابوں میں ادا شدہ شیئر سرمایہ اور عام ریزرو (دفعہ 73(2)(c))۔ کمپنی کے شائع کردہ اعداد ہی لیں۔',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'شیئر کے کسر چھوڑ دیے گئے ہیں؛ کمپنیاں عام طور پر ان کے بدلے نقد دیتی ہیں۔ اپنے ڈی میٹ کھاتے میں شیئرز کی تعداد جانچیں۔',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 فروری 2018 سے پہلے خریدے گئے لسٹڈ شیئر، یا اس سے پہلے الاٹ ہوئے بونس شیئر، زیادہ لاگت لے سکتے ہیں: 31 جنوری 2018 کی قیمت (دفعہ 90(7))۔ شیئر کیپٹل گینز کیلکولیٹر یہ نکالتا ہے۔',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 اپریل 2001 سے پہلے سے رکھے شیئرز کے لیے آپ لاگت کی جگہ 1 اپریل 2001 کی قیمت لے سکتے ہیں (دفعہ 90(9)(a))۔',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'معلومات، مشورہ نہیں۔ اصل لاگت اور تاریخیں کمپنی کے نوٹس اور آپ کے کانٹریکٹ نوٹ سے طے ہوتی ہیں۔ شیئر ملنا فروخت نہیں: لاگت اور تاریخ بیچتے وقت کام آتی ہیں۔',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 بونس شیئر، $4صفر$5 لاگت پر'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 رائٹس شیئر، لاگت $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'بیچا گیا رائٹس کا حق: لاگت $1صفر$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'آپ کی لاگت میں سے $1$2$3 نئی کمپنی کے شیئرز پر جاتی ہے'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'آپ کے بونس شیئر $1 سے گنے جاتے ہیں، جو الاٹمنٹ کی تاریخ ہے (دفعہ 2(101))۔ اصل شیئر اپنی لاگت اور تاریخ رکھتے ہیں۔'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'آپ کے رائٹس شیئر $1 سے گنے جاتے ہیں، جو الاٹمنٹ کی تاریخ ہے (دفعہ 2(101))۔ اصل شیئر اپنی لاگت اور تاریخ رکھتے ہیں۔'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'حق کے بدلے ملی پوری قیمت، بیچنے کا خرچ گھٹا کر، منافع ہے۔ یہ $1 سے گنا جاتا ہے، جو پیشکش کی تاریخ ہے (دفعہ 2(101))۔'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'دونوں لاٹ $1 سے گنے جاتے ہیں، جب آپ نے اصل شیئر خریدے (دفعہ 2(101))۔ دونوں کی لاگت مل کر آپ کے ادا کیے $2 بنتی ہے۔'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3، صرف پورے شیئر'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (دفعہ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (دفعہ 73، جدول: سلسلہ نمبر 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (دفعہ 73، جدول: سلسلہ نمبر 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (سلسلہ نمبر 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'کمپنی کا دیا فیصد درج کریں، $1 سے زیادہ اور $2 تک۔'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 شیئر، لاگت $2، $3 سے'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
