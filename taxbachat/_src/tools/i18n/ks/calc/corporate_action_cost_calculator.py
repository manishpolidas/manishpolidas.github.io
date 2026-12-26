"""ks page ks/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='بونس، رائٹس تہٕ ڈی مرجر لاگت کیلکولیٹر',
    title='بونس شیئر، رائٹس ایشو تہٕ ڈی مرجر: لاگت تہٕ تھاونٕچ تٲریخ' + " | " + C.SITE_NAME,
    desc='بونس ایشو، رائٹس ایشو یا ڈی مرجرٕ پتہٕ پرٛتھ لاٹُک لاگت تہٕ تھاونٕچ تٲریخ، 2025 کِس ایکٹس منٛز دفعہ 90(6)، 73 تہٕ 2(101) مُطٲبِق۔',
    blurb='بونس شیئر، رائٹس شیئر یا ڈی مرجرٕ منٛزٕ شیئر مِلیٚو؟ پرٛتھ لاٹُک لاگت تہٕ تھاونٕچ تٲریخ وُچھِو۔',
    h1='بونس، رائٹس تہٕ ڈی مرجر لاگت کیلکولیٹر',
    lede='بونس ایشو، رائٹس ایشو یا ڈی مرجر چھُ توٚہنٛدۍ شیئر الگ الگ لاٹن منٛز بٲگرٲوان، پرٛتھ اَکِس پنٕنۍ لاگت تہٕ تٲریخ۔ یِم شیئر توٚہہِ اوس تہٕ کمپنی ہٕنٛز شرط لیٚکھِو۔ پرٛتھ لاٹُک لاگت، فی شیئر لاگت، کمہِ تٲریخہِ پؠٹھہٕ گَنٛزرَن تہٕ کر بنہِ لانٛگ ٹرم، یہِ گژھِ نَظرِ۔',
    small='شیئرٕک ٹُکرٕ چھِ ترٲوِتھ۔ ہاونہٕ آمژِ تٲریخہِ پؠٹھہٕ 12 رٮ۪تھ (لِسٹڈ) یا 24 رٮ۪تھ پوٗرٕ گژھنہٕ پتہٕ دوٚیمہِ دۄہہٕ لاٹ بنان لانٛگ ٹرم، امہِ موجوٗب ٹھیک وَرِہہ دۄہ کِنُن چھُ وُنہِ تہِ شارٹ ٹرم۔ اصٕل اعداد چھِ توٚہنٛدِس کانٹریکٹ نوٹس تہٕ کمپنی ہٕنٛدِس نوٹسس پؠٹھ مُنحصر۔ ' + SHORT,
    secs=[
        ('پرٛتھ کارپوریٹ ایکشنٕک اصوٗل', [
            'بونس شیئرن ہُنٛد لاگت چھُ صِفر تہٕ تِم چھِ الاٹمنٹ (allotment) تٲریخہِ پؠٹھہٕ گَنٛزرنہٕ یِوان (دفعہ 90(6)(d)، پرٛون 55(2)(aa)؛ دفعہ 2(101))۔ اصٕل شیئر چھِ پنُن لاگت تہٕ تٲریخ تھاوان۔ ہیٚنہٕ آمتین رائٹس شیئرن ہُنٛد لاگت چھُ سُے یُس توٚہہِ دیُت (دفعہ 90(6)(c))، تہٕ تِم چھِ الاٹمنٹ تٲریخہِ پؠٹھہٕ گَنٛزرنہٕ یِوان۔ کِنٕنہٕ آمُت یا ترٲوِتھ رائٹسُک حق چھُ صِفر لاگتُک تہٕ آفرٕچ تٲریخہِ پؠٹھہٕ گَنٛزرنہٕ یِوان (دفعہ 90(6)(b))۔',
            'ڈی مرجرس منٛز نٔوِس کمپنی ہٕنٛدین شیئرن ہُنٛد لاگت چھُ توٚہنٛدِس اصٕل لاگتُک A × B ÷ C، باقی روزان اصٕل شیئرن نِش (دفعہ 73، جدول: سلسلہ نمبر 14 تہٕ 15، پرٛون 49(2C) تہٕ (2D))۔ B چھُ ڈی مرجرس منٛز منتقل اثاثن ہُنٛد خالِص بُک ویلیو تہٕ C ڈی مرجرٕ برونٛہہ کمپنی ہُنٛد نیٹ ورتھ: ادا کرنہٕ آمُت شیئر سرمایہ تہٕ عام ریزرو (دفعہ 73(2)(c))۔ نوٚو کمپنی ییٚلہِ ہِندوستٲنۍ آسہِ، تمہٕ کۍ شیئر چھِ اصٕل شیئر ہیٚنٕچ تٲریخہِ پؠٹھہٕ گَنٛزرنہٕ یِوان (دفعہ 2(101))۔',
        ]),
        ('شارٹ ٹرم یا لانٛگ ٹرم', [
            'ہِندوستانٕکِس اسٹاک ایکسچینجس پؠٹھ لِسٹڈ شیئر 12 رٮ۪تھن کھوتہٕ زیادٕ تھاونہٕ سٟتۍ لانٛگ ٹرم؛ اَن لِسٹڈ یا بیرونی شیئر 24 رٮ۪تھن کھوتہٕ زیادٕ (دفعہ 2(101)، پرٛون 2(42A))۔ بونس تہٕ رائٹس شیئرن ہُنٛد گَنٛزرُن چھُ الاٹمنٹ تٲریخہِ پؠٹھہٕ الگ شروٗع گژھان، امہِ موجوٗب ہیٚکن یِم شارٹ ٹرم ٲسِتھ ییٚلہِ اصٕل شیئر لانٛگ ٹرم آسن۔',
            'شیئر مِلُن چھُنہٕ کِنُن۔ سانہِ سمجِ مُطٲبِق چھُ ٹیکس صِرف کِننہٕ وِزِ لگان، تہٕ تمہِ وِزِ چھُ یہِ لاگت تہٕ تٲریخ کامِ یِوان۔',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'کارپوریٹ ایکشن',
    'What did the company do?':
        'کمپنی کٔرٕ کیاہ؟',
    'Bonus issue':
        'بونس ایشو',
    'Rights issue':
        'رائٹس ایشو',
    'Demerger':
        'ڈی مرجر',
    'Are the shares listed on a stock exchange in India?':
        'کیا شیئر چھِ ہِندوستانٕکِس کُنہِ اسٹاک ایکسچینجس پؠٹھ لِسٹڈ؟',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'لِسٹڈ: 12 رٮ۪تھن پتہٕ لانٛگ ٹرم۔ نتہٕ 24 رٮ۪تھن پتہٕ (دفعہ 2(101))',
    'Your shares before it':
        'امہِ برونٛہہ توٚہنٛدۍ شیئر',
    'Number of shares you held':
        'توٚہہِ کوٚتاہ شیئر ٲسۍ',
    'Before the bonus, rights or demerger':
        'بونس، رائٹس یا ڈی مرجرٕ برونٛہہ',
    'What you paid for them, in all':
        'تِمن خٲطرٕ کُل کوٚتاہ دیُت',
    '₹, with the charges of buying':
        '₹، ہیٚنٕکۍ خرچ شٲمِل',
    'Date you bought them':
        'توٚہہِ کر ہیوٚتۍ تِم',
    'Shares bought on different days: one purchase at a time':
        'الگ الگ دۄہ ہیوٚتمٕتۍ شیئر: اَکہِ لٹہِ اَکھ خرید',
    'The company’s terms':
        'کمپنی ہٕنٛز شرط',
    'New shares in the ratio':
        'تناسبس منٛز نٔوۍ شیئر',
    'The first number: 1 in a 1:2 ratio':
        'گۄڈنیُک عدد: 1:2 تناسبس منٛز 1',
    'For every this many shares held':
        'پرٛتھ یوٗتین شیئرن پؠٹھ',
    'The second number: 2 in a 1:2 ratio':
        'دوٚیِم عدد: 1:2 تناسبس منٛز 2',
    'Date of allotment':
        'الاٹمنٹ (allotment) تٲریخ',
    'For rights you sold, the date of the offer':
        'کِنٕنہٕ آمتین رائٹسن خٲطرٕ آفرٕچ تٲریخ',
    'Did you take the rights shares?':
        'کیا توٚہہِ ہیوٚتۍ رائٹس شیئر؟',
    'Yes, I paid for them':
        'آ، مےٚ دِتۍ تِہنٛدۍ پونٛسہٕ',
    'No, I sold or gave up the right':
        'نہٕ، مےٚ کوٚر حق کِنِتھ یا ترٲوِم',
    'Price paid per rights share':
        'پرٛتھ رائٹس شیئرس پؠٹھ دِژمٕژ قیمت',
    '₹, as in the offer':
        '₹، یِتھہٕ پٲٹھۍ آفرس منٛز اوس',
    'What did the company publish?':
        'کمپنی کٔر کیاہ شٲیع؟',
    'Net book value and net worth':
        'خالِص بُک ویلیو تہٕ نیٹ ورتھ',
    'A cost split percentage':
        'لاگت بٲگرٲونٕچ فیصد',
    'Net book value of the assets transferred':
        'ڈی مرجرس منٛز منتقل اثاثن ہُنٛد خالِص بُک ویلیو (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'یِتھہٕ کمپنی شٲیع کوٚر، کُنہِ تہِ اکایہِ منٛز، مثلاً ₹ کروڑ',
    'Net worth of the company before the demerger':
        'ڈی مرجرٕ برونٛہہ کمپنی ہُنٛد نیٹ ورتھ',
    'Paid-up capital plus general reserves, in the same unit':
        'ادا کرنہٕ آمُت سرمایہ تہٕ عام ریزرو، تٔتھۍ اکایہِ منٛز',
    'Share of the cost for the new company, in %':
        'نٔوِس کمپنی ہٕنٛدِس حِصس ہُنٛد لاگت، % منٛز',
    'From the company’s note to shareholders':
        'شیئر ہولڈرن خٲطرٕ کمپنی ہٕنٛدِس نوٹس منٛزٕ',
    'Enter your shares and the company’s terms to see each lot.':
        'پرٛتھ لاٹ وُچھنہٕ خٲطرٕ لیٚکھِو پنٕنۍ شیئر تہٕ کمپنی ہٕنٛز شرط۔',
    'Your lots':
        'توٚہنٛدۍ لاٹ',
    'Short-term or long-term on the sale date':
        'کِننٕچ تٲریخہِ پؠٹھ ژوٚٹ یا لانٛگ ٹرم',
    'Tax on the shares you sell':
        'کِنٕنہٕ آمتین شیئرن پؠٹھ ٹیکس',
    'Check the dates.':
        'تٲریخ جانٛچِو۔',
    'Enter the number of shares you held and the date you bought them.':
        'توٚہہِ کوٚتاہ شیئر ٲسۍ تہٕ تِم کر ہیوٚتۍ، لیٚکھِو۔',
    'Enter what you paid for the shares.':
        'شیئرن خٲطرٕ یُس توٚہہِ دیُت، سُہ لیٚکھِو۔',
    'Enter the ratio: new shares for every so many shares held.':
        'تناسب لیٚکھِو: پرٛتھ یوٗتین شیئرن پؠٹھ کوٚتاہ نٔوۍ شیئر۔',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'یتھ تناسبس پؠٹھ چھُنہٕ توٚہہِ اَکھ تہِ نوٚو شیئر مِلان۔ تناسب تہٕ شیئرن ہُنٛد تعداد جانٛچِو۔',
    'Enter the date of the offer.':
        'آفرٕچ تٲریخ لیٚکھِو۔',
    'Enter the date of allotment.':
        'الاٹمنٹ تٲریخ لیٚکھِو۔',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'الاٹمنٹ تٲریخ چھےٚ شیئر ہیٚنٕچ تٲریخہِ برونٛہہ۔ دۄشوَے تٲریخ جانٛچِو۔',
    'Enter the price you paid per rights share.':
        'پرٛتھ رائٹس شیئرس پؠٹھ دِژمٕژ قیمت لیٚکھِو۔',
    'Enter the net book value and the net worth the company published.':
        'کمپنی ہُنٛد شٲیع کوٚرمُت خالِص بُک ویلیو تہٕ نیٹ ورتھ لیٚکھِو۔',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'خالِص بُک ویلیو چھُ نیٹ ورتھس کھوتہٕ زیادٕ: امہِ سٟتۍ گژھِ نٔوین شیئرن پؠٹھ توٚہنٛدِس پوٗرِس لاگتس کھوتہٕ تہِ زیادٕ۔ کمپنی ہٕنٛدۍ اعداد جانٛچِو۔',
    'Lot':
        'لاٹ',
    'Shares':
        'شیئر',
    'Cost per share':
        'فی شیئر لاگت',
    'Held from':
        'کمہِ تٲریخہِ پؠٹھہٕ',
    'Long-term if sold from':
        'یتھ تٲریخہِ پؠٹھہٕ کِنِو تہٕ لانٛگ ٹرم',
    'Original shares':
        'اصٕل شیئر',
    'Original shares, after the demerger':
        'اصٕل شیئر، ڈی مرجرٕ پتہٕ',
    'Bonus shares':
        'بونس شیئر',
    'Rights shares':
        'رائٹس شیئر',
    'Rights entitlement sold':
        'کِنٕنہٕ آمُت رائٹسُک حق',
    'New company’s shares':
        'نٔوِس کمپنی ہٕنٛدۍ شیئر',
    'New shares':
        'نٔوۍ شیئر',
    'Cost of the bonus shares':
        'بونس شیئرن ہُنٛد لاگت',
    'Nil (section 90(6)(d))':
        'صِفر (دفعہ 90(6)(d))',
    'Cost of the rights shares':
        'رائٹس شیئرن ہُنٛد لاگت',
    'Cost of the rights entitlement':
        'رائٹسٕکِس حقُک لاگت',
    'Nil (section 90(6)(b))':
        'صِفر (دفعہ 90(6)(b))',
    'New company’s share of the cost':
        'نٔوِس کمپنی ہٕنٛدِس حِصس ہُنٛد لاگت',
    'Left with the original shares':
        'اصٕل شیئرن نِش بچیومُت لاگت',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'رائٹسُک حق چھا 12 رٮ۪تھن ہٕنٛدِس اصوٗلس خٲطرٕ لِسٹڈ مانٕنہٕ یِوان کِنہٕ نہٕ، یہِ چھُنہٕ یتہِ طے۔ زیادٕ تر حق چھِ آفرٕ پتہٕ کینژن ہفتن منٛز کِنٕنہٕ یِوان، یُس دۄشوَنۍ صورتن منٛز شارٹ ٹرم چھُ۔',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'سانہِ سمجِ مُطٲبِق چھِ نٔوِس کمپنی ہٕنٛدۍ شیئر توٚہنٛز خریدٕچ تٲریخ تیٚلۍ تھاوان ییٚلہِ سۄ ہِندوستٲنۍ کمپنی آسہِ (دفعہ 2(101))۔ نیٹ ورتھ چھُ ڈی مرجرٕ برونٛہہ کمپنی ہٕنٛدین کتابن منٛز ادا کرنہٕ آمُت شیئر سرمایہ تہٕ عام ریزرو (دفعہ 73(2)(c))۔ کمپنی ہٕنٛدۍ شٲیع کرنہٕ آمتۍ اعدادٕے ورتٲوِو۔',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'شیئرٕک ٹُکرٕ چھِ ترٲوِتھ؛ کمپنیہٕ چھےٚ عام طورٕ تِہنٛدِ بدلہٕ نقد دِوان۔ پنٕنِس ڈی میٹ کھاتس منٛز شیئرن ہُنٛد تعداد جانٛچِو۔',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 فروری 2018 برونٛہہ ہیوٚتمٕتۍ لِسٹڈ شیئر، یا امہِ برونٛہہ الاٹ کرنہٕ آمتۍ بونس شیئر، ہیٚکن زیادٕ لاگت ہیٚتھ: 31 جنوری 2018 کٕچ قیمت (دفعہ 90(7))۔ شیئر کیپٹل گینز کیلکولیٹر چھُ یہِ کڈان۔',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 اپریل 2001 برونٛہہ پؠٹھہٕ تھاونہٕ آمتین شیئرن خٲطرٕ ہیٚکِو توٚہۍ لاگتٕچ جاے 1 اپریل 2001 کٕچ قیمت ہیٚتھ (دفعہ 90(9)(a))۔',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'یہِ چھےٚ معلومات، مشورٕ نہٕ۔ اصٕل لاگت تہٕ تٲریخ چھِ کمپنی ہٕنٛدِس نوٹسس تہٕ توٚہنٛدِس کانٹریکٹ نوٹس پؠٹھ مُنحصر۔ شیئر مِلُن چھُنہٕ کِنُن: لاگت تہٕ تٲریخ چھِ کِننہٕ وِزِ کامِ یِوان۔',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 بونس شیئر، $4صِفر$5 لاگتس پؠٹھ'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 رائٹس شیئر، لاگت $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'کِنٕنہٕ آمُت رائٹسُک حق: لاگت $1صِفر$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'توٚہنٛدِس لاگتس منٛزٕ چھُ $1$2$3 نٔوِس کمپنی ہٕنٛدین شیئرن پؠٹھ گژھان'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'توٚہنٛدۍ بونس شیئر چھِ $1 پؠٹھہٕ گَنٛزرنہٕ یِوان، یۄسہٕ الاٹمنٹ تٲریخ چھےٚ (دفعہ 2(101))۔ اصٕل شیئر چھِ پنُن لاگت تہٕ تٲریخ تھاوان۔'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'توٚہنٛدۍ رائٹس شیئر چھِ $1 پؠٹھہٕ گَنٛزرنہٕ یِوان، یۄسہٕ الاٹمنٹ تٲریخ چھےٚ (دفعہ 2(101))۔ اصٕل شیئر چھِ پنُن لاگت تہٕ تٲریخ تھاوان۔'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'حقٕچ بدلہٕ مِژمٕژ پوٗرٕ قیمت، کِننُک خرچ کم کٔرِتھ، چھےٚ مُنافع۔ یہِ چھُ $1 پؠٹھہٕ گَنٛزرنہٕ یِوان، یۄسہٕ آفرٕچ تٲریخ چھےٚ (دفعہ 2(101))۔'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'دۄشوَے لاٹ چھِ $1 پؠٹھہٕ گَنٛزرنہٕ یِوان، ییٚلہِ توٚہہِ اصٕل شیئر ہیوٚتۍ (دفعہ 2(101))۔ دۄشوٚنۍ ہُنٛد لاگت مِلٲوِتھ چھُ توٚہنٛد دیُتمُت $2۔'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3، صِرف پوٗرۍ شیئر'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (دفعہ 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (دفعہ 73، جدول: سلسلہ نمبر 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (دفعہ 73، جدول: سلسلہ نمبر 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (سلسلہ نمبر 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'کمپنی ہُنٛد دیُتمُت فیصد لیٚکھِو، $1 کھوتہٕ زیادٕ تہٕ $2 تام۔'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 شیئر، لاگت $2، $3 پؠٹھہٕ'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
