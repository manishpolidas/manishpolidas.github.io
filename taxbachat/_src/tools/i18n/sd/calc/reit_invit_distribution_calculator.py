"""Sindhi page sd/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT ۽ InvIT جي ادائگي تي ٽيڪس',
    title='REIT ۽ InvIT ادائگي ٽيڪس ڪيلڪيوليٽر: ٽيڪس لائق، ڇوٽ وارو حصو ۽ نئين لاڳت، سنڌي ۾' + " | " + C.SITE_NAME,
    desc='REIT يا InvIT جي ادائگي کي وياج، ڊيويڊنڊ، ڪرايي ۽ واپسي ۾ ورهايو: ڪنهن تي ٽيڪس آهي، ڇا ڇوٽ وارو آهي، TDS ۽ هر يونٽ جي نئين لاڳت ڏسو.',
    blurb='REIT يا InvIT جي ادائگي ورهايو: ٽيڪس لائق حصو، ڇوٽ وارو حصو، TDS ۽ هر يونٽ جي نئين لاڳت.',
    h1='REIT ۽ InvIT جي ادائگي: ڪنهن تي ٽيڪس آهي ۽ ڪنهن تي نه',
    lede='REIT يا InvIT توهان کي حصن ۾ پئسا ڏئي ٿو: وياج، ڊيويڊنڊ، ڪرايو ۽ قرض جي واپسي. هر حصو اها ئي نوعيت رکي ٿو جيڪا ٽرسٽ ۾ هئي، تنهنڪري ڪجهه تي ٽيڪس لڳي ٿو ۽ ڪجهه تي نه. ٽرسٽ جي اسٽيٽمينٽ مان حصا لکو ۽ ٽيڪس لائق ۽ ڇوٽ واري رقم، TDS، اضافي ٽيڪس ۽ هر يونٽ جي نئين لاڳت ڏسو.',
    small='هر حصو اها ئي نوعيت رکي ٿو جيڪا ٽرسٽ ۾ هئي (انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 223(1)). ٽيڪس لائق حصا ٻين ذريعن مان آمدني آهن، توهان جي سليب جي شرح تي؛ اضافي ٽيڪس انهن سان ۽ انهن کان سواءِ سال جي ٽيڪس جو فرق آهي، سيس سميت. رهاڪو لاءِ، 2026-27 جي شرحن تي.' + " " + SHORT,
    secs=[
        ('حساب ڪيئن ٿئي ٿو', [
            'ادائگي جو هر حصو اها ئي نوعيت رکي ٿو جيڪا ٽرسٽ ۾ هئي (انڪم ٽيڪس ايڪٽ، 2025 جو سيڪشن 223(1)). ٽرسٽ کي پنهنجين پروجيڪٽ ڪمپنين مان مليل وياج، REIT کي سڌو پنهنجي ملڪيت مان مليل ڪرايو، ۽ سيڪشن 200 جي گهٽ شرح چونڊيندڙ ڪمپني جو ڊيويڊنڊ توهان جي سليب جي شرح تي ٽيڪس لائق آهن. باقي ڇوٽ وارو آهي (Schedule V, Sl. 5).',
            'قرض يا سرمائي جي واپسي شروع ۾ آمدني ناهي: اها هر يونٽ جي توهان جي لاڳت مان گهٽجي ٿي (سيڪشن 72(4)). جڏهن يونٽ جاري ٿيڻ کان وٺي واپسي ان جي جاري قيمت کان اڳتي نڪري وڃي، ته مٿيون حصو ٽيڪس لائق آهي: سيڪشن 92(2)(k) جي مخصوص رقم A − B − C.',
            'ٽرسٽ رهاڪو جي وياج، ڪرايي ۽ ٽيڪس لائق ڊيويڊنڊ تي {T}% TDS ڪٽي ٿو (سيڪشن 393(1)، Table Sl. 4(ii)). اضافي ٽيڪس ٽيڪس لائق حصن سان ۽ انهن کان سواءِ سال جي توهان جي ٽيڪس جو فرق آهي.'.format(**_F),
        ]),
        ('هي جانچيو', [
            'ٽرسٽ جي اسٽيٽمينٽ (Form 77) يا پنهنجي AIS جي ورهاست استعمال ڪريو؛ هي صفحو فقط ان تي ضابطا لاڳو ڪري ٿو. جيڪڏهن جاري ٿيڻ کان وٺي هر يونٽ تي واپسي معلوم ناهي ته ٽرسٽ کان پڇو.',
            'جيڪڏهن جنهن واپسي تي ٽيڪس نه لڳو اها توهان جي لاڳت کان وڌيڪ آهي ته هي صفحو صفر ڏيکاري ٿو؛ باقي جو ڇا ٿئي ٿو هتي طي ناهي. هي صفحو رهاڪن لاءِ آهي؛ غير رهاڪو تي ٻيون شرحون لڳن ٿيون.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'هن سال جون ادائگيون، توهان جي سڀني يونٽن تي',
    'Interest':
        'وياج',
    'From the trust’s statement (Form 77) or your AIS':
        'ٽرسٽ جي اسٽيٽمينٽ (Form 77) يا توهان جي AIS مان',
    'Dividend':
        'ڊيويڊنڊ (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ڇا ڊيويڊنڊ ڏيندڙ ڪمپني سيڪشن 200 جي گهٽ ٽيڪس شرح چونڊي آهي؟',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ڊيويڊنڊ ٽيڪس لائق آهي يا ڇوٽ وارو، اهو ٽرسٽ جي اسٽيٽمينٽ ۾ لکيل هوندو آهي',
    'Rent':
        'ڪرايو',
    'REIT only: rent from property the trust owns directly':
        'فقط REIT: ٽرسٽ جي سڌي پنهنجي ملڪيت جو ڪرايو',
    'Other income, exempt':
        'ٻي آمدني، ڇوٽ واري',
    'Income the trust has already paid tax on':
        'اها آمدني جنهن تي ٽرسٽ اڳ ۾ ئي ٽيڪس ڀري چڪو آهي',
    'Repayment of debt or capital':
        'قرض يا سرمائي جي واپسي',
    'Also called return of capital or capital reduction':
        'ان کي سرمائي جي واپسي (return of capital) يا سرمائي ۾ گهٽتائي به چوندا آهن',
    'Your units':
        'توهان جا يونٽ',
    'Number of units':
        'يونٽن جو تعداد',
    'Issue price per unit':
        'هر يونٽ جي جاري قيمت',
    'The price at which the trust first issued the unit (in the offer document)':
        'اها قيمت جنهن تي ٽرسٽ يونٽ پهريون ڀيرو جاري ڪيو (آڇ جي دستاويز ۾)',
    'Repaid per unit in earlier years':
        'پوئين سالن ۾ هر يونٽ تي واپسي',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'يونٽ جاري ٿيڻ کان وٺي هر يونٽ تي قرض يا سرمائي جي واپسي، توهان کي يا اڳين مالڪن کي',
    'Taxed per unit in earlier years':
        'پوئين سالن ۾ هر يونٽ تي ٽيڪس لڳل رقم',
    'Specified sum on each unit already taxed in an earlier year':
        'هر يونٽ جي مخصوص رقم (specified sum) جنهن تي ڪنهن پوئين سال ٽيڪس لڳي چڪو',
    'Your cost per unit now':
        'هاڻي هر يونٽ جي توهان جي لاڳت',
    'What you paid, less repayments already taken off it':
        'جيڪو توهان ڏنو، ان مان اڳ ۾ گهٽيل واپسي ڪٽي',
    'Your other income':
        'توهان جي ٻي آمدني',
    'Other income for the year, after deductions':
        'سال جي ٻي آمدني، ڪٽوتين کان پوءِ',
    'Salary after the standard deduction, interest and the rest':
        'اسٽينڊرڊ ڊيڊڪشن کان پوءِ پگهار، وياج ۽ باقي',
    'Your payout, part by part':
        'توهان جي ادائگي، حصي حصي ۾',
    'Enter the parts of your payout from the trust’s statement.':
        'ٽرسٽ جي اسٽيٽمينٽ مان پنهنجي ادائگي جا حصا لکو.',
    'Tax on dividends from companies':
        'ڪمپنين جي ڊيويڊنڊ تي ٽيڪس',
    'Short-term or long-term gain when you sell':
        'وڪڻڻ تي نفعو مختصر مدي جو آهي يا ڊگهي مدي جو',
    'The rules did not load. Reload the page.':
        'ضابطا لوڊ نه ٿيا. صفحو ٻيهر کوليو.',
    'The amount can’t be below zero.':
        'رقم صفر کان گهٽ نٿي ٿي سگهي.',
    'Enter the number of units you hold.':
        'توهان وٽ ڪيترا يونٽ آهن، لکو.',
    'Enter the issue price per unit.':
        'هر يونٽ جي جاري قيمت لکو.',
    'Dividend, taxable':
        'ڊيويڊنڊ، ٽيڪس لائق',
    'Dividend, exempt':
        'ڊيويڊنڊ، ڇوٽ وارو',
    'Repayment taxed as specified sum':
        'مخصوص رقم (specified sum) طور ٽيڪس لائق واپسي',
    'Repayment that cuts your cost':
        'واپسي جيڪا توهان جي لاڳت گهٽائي ٿي',
    'Taxable in your hands':
        'توهان جي هٿ ۾ ٽيڪس لائق',
    'Exempt':
        'ڇوٽ وارو',
    'TDS by the trust':
        'ٽرسٽ جو ڪٽيل TDS',
    'Extra tax, new regime':
        'اضافي ٽيڪس، نئون نظام',
    'Extra tax, old regime':
        'اضافي ٽيڪس، پراڻو نظام',
    'Repaid per unit, earlier years and this year (A)':
        'هر يونٽ تي واپسي، پوئين سال ۽ هي سال (A)',
    'Issue price per unit (B)':
        'هر يونٽ جي جاري قيمت (B)',
    'Taxed per unit in earlier years (C)':
        'پوئين سالن ۾ هر يونٽ تي ٽيڪس لڳل رقم (C)',
    'Specified sum per unit (A − B − C)':
        'هر يونٽ جي مخصوص رقم (A − B − C)',
    'Cost per unit, before':
        'هر يونٽ جي لاڳت، اڳ ۾',
    'Cost per unit, after':
        'هر يونٽ جي لاڳت، پوءِ',
    'Tax for the year':
        'سال جو ٽيڪس',
    'Without the payout':
        'ادائگي کان سواءِ',
    'With the payout':
        'ادائگي سان گڏ',
    'Extra tax':
        'اضافي ٽيڪس',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'جنهن واپسي تي ٽيڪس نه لڳو اها توهان جي لاڳت کان وڌيڪ آهي، تنهنڪري نئين لاڳت صفر ڏيکاري وئي آهي. باقي رقم جو ڇا ٿئي ٿو، اهو هن سائيٽ تي طي ناهي.',
    'Enter your cost per unit to see the new cost.':
        'نئين لاڳت ڏسڻ لاءِ هر يونٽ جي پنهنجي لاڳت لکو.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'ڊيويڊنڊ ڇوٽ وارو آهي ڇو ته ڪمپني سيڪشن 200 نه چونڊي. ان تي TDS نٿو ڪٽجي.',
    'The dividend is taxed because the company chose section 200.':
        'ڊيويڊنڊ تي ٽيڪس لڳي ٿو ڇو ته ڪمپني سيڪشن 200 چونڊي آهي.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'هر يونٽ تي واپسي اڃا ان جي جاري قيمت اندر آهي، تنهنڪري هن سال جي واپسي تي ٽيڪس نٿو لڳي. اها توهان جي لاڳت مان گهٽجي ٿي.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'هر يونٽ تي واپسي ان جي جاري قيمت کان اڳتي نڪري وئي آهي. ان کان مٿيون حصو ٻين ذريعن مان آمدني طور ٽيڪس لائق آهي (سيڪشن 92(2)(k))؛ ايڪٽ جي TDS جدول ۾ ان جي ڪا قطار ناهي.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'توهان جي هٿ ۾ ٽيڪس لائق: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'ڇوٽ وارو: $1. توهان جي لاڳت گهٽجي ٿي: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'ڇوٽ وارو: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'وياج، ڪرايي ۽ ٽيڪس لائق ڊيويڊنڊ تي $1 TDS (سيڪشن 393(1)، Table Sl. 4(ii))، رهاڪو لاءِ. اهو پنهنجي رٽرن ۾ ڪليم ڪريو.'),
]
