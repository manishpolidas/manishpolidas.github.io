"""Kashmiri page ks/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="کرِپٹو ٹیکس کیلکولیٹر",
    title=f"کرِپٹو ٹیکس کیلکولیٹر: 30% ٹیکس، 1% TDS، کٲشرِس منٛز، {Y} | {C.SITE_NAME}",
    desc="کرِپٹو کِنِتھ درج کٔرِو: پرٛتھ مُنافعس پؠٹھ 30% ٹیکس، صرف لاگت کم گژھان، نُقصانُک کانٛہہ سیٹ آف نہٕ، 1% TDS ہُنٛد کریڈٹ، تہٕ سٹیکنگ، مائننگ، ایئر ڈراپ تہٕ تحفہٕ۔",
    blurb="پرٛتھ کرِپٹو مُنافعس پؠٹھ 30%، نُقصانُک کانٛہہ سیٹ آف نہٕ، 1% TDS ہُنٛد کریڈٹ، سٹیکنگ تہٕ تحفہٕ۔",
    h1="کرِپٹو ٹیکس کیلکولیٹر",
    lede="کرِپٹو تہٕ باقی ورچوئل ڈِجیٹل اثاثن (VDA) ہٕنٛدِس مُنافعس پؠٹھ چھُ سیٚدھ 30% ٹیکس لگان، تہٕ صرف ہیٚنُک لاگت چھُ کم گژھان۔ اَکِس کوائنُک نُقصان چھُنہٕ بیٚیِس کوائنس ہٕنٛدِس مُنافعس منٛزٕ، یا کُنہِ بیٚیہِ آمدنی منٛزٕ کم گژھان۔ پنٕنۍ کِنِتھ درج کٔرِو تہٕ ؤچھِو کوٗتاہ ٹیکس لگان چھُ، کُس نُقصان بیکار گژھان چھُ تہٕ کوٗتاہ TDS ہُنٛد کریڈٹ مِلان چھُ۔",
    small="اَکِس رہائشی فردس خٲطرٕ یُس کرِپٹو سرمایہٕ کٲری مانان چھُ (مُنافعس پؠٹھ 30%)۔ سٹیکنگ، مائننگ تہٕ ایئر ڈراپ چھِ مِلنہٕ دۄہُک قیمتس پؠٹھ سلیب شرحٕچ آمدنی مانِتھ؛ قانونس منٛز چھُنہٕ امیُک الگ قاعدٕ تہٕ کانٛہہ CA ہیٚکہِ مائننگ کاروبٲری آمدنی مانِتھ۔ 1% TDS چھُ کُل کِنِتھ پؠٹھ اندازٕ؛ ایکسچینج چھِ پرٛتھ سودس پؠٹھ الگ کٹان۔ " + SHORT,
    secs=[("کرِپٹو پؠٹھ ٹیکس کِتھٕ پٲٹھۍ لگان چھُ", [
        "مُنافعس پؠٹھ 30%: ورچوئل ڈِجیٹل اثاثہٕ کِنِتھ آمدنی پؠٹھ 30% ٹیکس (سیکشن 115BBH، نٔوِس ایکٹس منٛز تہِ)، سٟتۍ 4% سیس (cess) تہٕ سرچارج (surcharge) اگر لگہِ۔ یہِ چھُنہٕ سلیبس منٛز جمع گژھان، امہِ کِنۍ چھُنہٕ ₹12 لَچھ تام رِبیٹ (rebate) امہِ پوٗرٕ کران۔",
        "صرف لاگت چھےٚ کم گژھان: مُنافع = یُس مِلیوٚو منٛزٕ یُس دیوٚت کم، ہیٚنُک فیس لاگتس منٛز شٲمِل۔ کِننُک ایکسچینج فیس، گیس فیس، انٹرنیٹ تہٕ بِجلی چھِ نہٕ کم گژھان۔",
        "نُقصان چھُ بیکار گژھان: کُنہِ سودُک نُقصان چھُنہٕ کُنہِ بیٚیہِ آمدنی منٛزٕ، یہاں تام زِ بیٚیہِ کرِپٹو ہٕنٛدِس مُنافعس منٛزٕ تہِ کم گژھان، تہٕ نہٕ برونٛہہ نِنہٕ یِوان۔ پرٛتھ کِنِتھ چھےٚ الگ۔",
        "کِنِتھ پؠٹھ 1% TDS: ایکسچینج، یا سیٚدِس سودس منٛز ہیٚنہٕ وول، چھُ کِنِتھ رقمہِ ہُنٛد 1% کٹان (سیکشن 194S، وۄنۍ 393(1))۔ یہِ چھُ کریڈٹ، الگ ٹیکس نہٕ: یہِ چھُ تُہٕنٛدِ ٹیکسہٕ منٛزٕ کم گژھان یا ریفنڈ مِلان۔",
        "Schedule VDA منٛز ہٲوِو: ITR-2 یا ITR-3 بَرِو۔ پرٛتھ کِنِتھ ہٕنٛز تٲریخہٕ، لاگت، کِنِتھ رقم تہٕ آمدنی چھےٚ وَنٕنۍ۔ ITR-1 تہٕ ITR-4 چلن نہٕ۔"]),
          ("سٹیکنگ، مائننگ، ایئر ڈراپ تہٕ تحفہٕ", [
        "سٹیکنگ، مائننگ تہٕ ایئر ڈراپ: یِہُنٛد چھُنہٕ الگ قاعدٕ۔ عام رائے چھےٚ زِ مِلنہٕ دۄہُک قیمت چھےٚ سلیب شرحہِ پؠٹھ آمدنی، تہٕ سۄے بنہِ پتہٕ کِننہٕ وِزِ تُہُنٛد لاگت۔ رقم بٔڈ آسہِ تیٚلہِ پرٛژھِو CA یَس۔",
        "کرِپٹو ہٕنٛدۍ تحفہٕ: رِشتہٕ دارن پؠٹھٕ مِلمتٮ۪ن تحفن پؠٹھ ٹیکس نہٕ۔ کُنہِ بیٚیہِ پؠٹھٕ مِلمُت کرِپٹو چھُ باقی جایداد (یِتھہٕ زیوَر یا شیئر) گٔنٛزرنہٕ یِوان: ؤرِیس یِہُنٛد کُل ₹50,000 کھوتہٕ زیادٕ گژھہِ تیٚلہِ چھُ سورُے سلیب شرحہِ پؠٹھ ٹیکس لایق۔ پونٛسن ہٕنٛدٮ۪ن تحفن ہٕنٛز پنٕنۍ ₹50,000 حد چھےٚ۔",
        "اَکھ کوائن بیٚیہِ سٟتۍ بدلاوُن چھُ تَمہِ دۄہُک قیمتس پؠٹھ گۄڈنِکِس کوائنُک کِنِتھ۔",
        "₹50,000 ہٕنٛز TDS حد چھےٚ نہٕ چھوٗٹ: امہِ پؠٹھٕ چھُ ایکسچینج 1% کٹُن شروٗع کران۔ 30% ٹیکس چھُ مُنافعُک گۄڈنِکِس روپیس پؠٹھٕ لگان، توٚہۍ تھٲوِو اَکھ دُہ یا دٔہ ؤری۔"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "پرٛتھ اثاثس خٲطرٕ اَکھ قطار یُس توٚہۍ کوٚن یا بیٚیہِ کوائنہٕ سٟتۍ بدلوو۔",
    "Add a sale": "اَکھ کِنِتھ ژٕھنِو", "Asset": "اثاثہٕ", "Bitcoin, an NFT or a token. Only for your own reference": "بِٹ کوائن، NFT یا ٹوکن۔ صرف تُہٕنٛدِ پنٕنِس حوالس خٲطرٕ",
    "Bought for": "ہیوٚتمُت", "What you paid for what you sold": "یُس کوٚنمُت چھُ تمہِ خٲطرٕ توٚہۍ کیاہ دیوٚت",
    "Sold for": "کوٚنمُت", "What you got, before the fee": "یُس مِلیوٚو، فیس برونٛہہ",
    "Fee when buying": "ہیٚنہٕ وِزِ فیس", "Counts as part of the cost": "لاگتُک حصہٕ گٔنٛزرنہٕ یِوان",
    "Fee when selling": "کِننہٕ وِزِ فیس", "Not deductible: shown so you can see it is left out": "کٹوتی لایق نہٕ: ہاونہٕ آمُت تاکہ ؤچھِو یہِ چھُ ترٛاوِتھ",
    "Staking, mining, airdrops and gifts": "سٹیکنگ، مائننگ، ایئر ڈراپ تہٕ تحفہٕ",
    "Staking, mining and airdrop income": "سٹیکنگ، مائننگ تہٕ ایئر ڈراپ آمدنی",
    "The value in rupees on the day you got each reward, added up": "پرٛتھ انعام مِلنہٕ دۄہُک روپین منٛز قیمت، جمع کٔرِتھ",
    "Gifts of crypto from people who are not relatives": "غٲر رِشتہٕ دارن پؠٹھٕ کرِپٹو ہٕنٛدۍ تحفہٕ",
    "The value on the day, added up. Gifts from relatives are not taxed": "تَمہِ دۄہُک قیمت، جمع کٔرِتھ۔ رِشتہٕ دارن ہٕنٛدٮ۪ن تحفن پؠٹھ ٹیکس نہٕ",
    "Only if you have them": "صرف اگر یِم آسن", "TDS already deducted": "پہلے کٹمُت TDS",
    "TDS limit that applies to you": "TDS حد یۄس تُہٕنٛدِ پؠٹھ لاگوٗ چھےٚ", "₹50,000 a year (most people)": "ؤرِیس ₹50,000 (زیادٕ تر لوکھ)", "₹10,000 a year": "ؤرِیس ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "کاروبٲری آمدنی بغٲر فردن تہٕ HUF خٲطرٕ، یا ₹1 کروڑ تام کاروبٲری ٹرن اوور (پیشہٕ ₹50 لَچھ) سٟتۍ ₹50,000؛ باقین خٲطرٕ ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS یا تُہٕنٛدِس AIS منٛز ہاومُت TDS", "Blank: 1% of your sales is estimated": "خٲلی: تُہٕنٛدِ کِنِتھ ہُنٛد 1% اندازٕ",
    "Your other income": "تُہٕنٛز باقی آمدنی", "For the year, before the standard deduction. Blank if none": "ؤرِیہِ خٲطرٕ، سٹینڈرڈ کٹوتی برونٛہہ۔ نہٕ آسہِ تیٚلہِ خٲلی",
    "Interest, rent after its 30% deduction, business profit": "سوٗد، 30% کٹوتی پتہٕ کرایہٕ، کاروبٲری مُنافع",
    "Your regime": "تُہُنٛد نظام", "60 and 80 change the old regime only": "60 تہٕ 80 چھِ صرف پرون نظام بدلان",
    "Deductions in the old regime": "پرٲنِس نظامس منٛز کٹوتیہٕ", "80C, 80D and the rest. Ignored in the new regime": "80C، 80D تہٕ باقی۔ نٔوِس نظامس منٛز چھِ نظر انداز", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C، 80D تہٕ باقی (وۄنۍ سیکشن 123 پؠٹھٕ 154)۔ نٔوِس نظامس منٛز چھِ نظر انداز",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "تُہٕنٛدٮ۪ن گینن پؠٹھ لگن وٲلۍ ٹیکس شرح ژھانڈنہٕ خٲطرٕ ورتاونہٕ آمُت۔ توٚہۍ چھِو ہِندوستانُک رہائشی مانِتھ۔",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ٹیکس وُچھنہٕ خٲطرٕ ژٕھنِو پنٕنۍ کرِپٹو کِنِتھ۔",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "تحفہٕ بٔنِتھ مِلمُت کرِپٹو چھُ باقی جایداد گٔنٛزرنہٕ یِوان، یِتھہٕ زیوَر یا شیئر: غٲر رِشتہٕ دارن پؠٹھٕ ؤرِیس ₹50,000 یا کم پؠٹھ ٹیکس نہٕ۔ پونٛسن ہٕنٛدٮ۪ن تحفن ہٕنٛز پنٕنۍ ₹50,000 حد چھےٚ۔ ٹیکس وُچھنہٕ خٲطرٕ ژٕھنِو پنٕنۍ سودٕ، یا سٹیکنگ، مائننگ یا ایئر ڈراپ آمدنی۔",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "پرٛتھ کِنِتھ ژٕھنِو: یُس توٚہۍ دیوٚت تہٕ یُس مِلیوٚو۔ یَتھ سودس منٛز دۄشوٕنی منٛزٕ کیہہ نہٕ آسہِ، سُہ چھُنہٕ کیہہ جمع کران۔ توٚہۍ ہیٚکِو سٹیکنگ، مائننگ یا ایئر ڈراپ آمدنی تہِ درج کٔرِتھ۔",
    "Cost is what you paid. Nothing else is deducted": "لاگت چھُ سُہ یُس توٚہۍ دیوٚت۔ بیٚیہ کیہہ چھُنہٕ کم گژھان",
    "Gains that are taxed": "یِمن گینن پؠٹھ ٹیکس لگان چھُ", "Every trade that made money, added up. A trade that lost counts as nil": "پرٛتھ سودٕ یَتھ منٛز مُنافع گوٚو، جمع کٔرِتھ۔ نُقصان وول سودٕ چھُ صِفر گٔنٛزرنہٕ یِوان",
    "Losses ignored": "نظر انداز کٔرمٕتۍ نُقصان", "They can’t be set off against any gain or carried forward": "یِمن ہیٚکہِ نہٕ کُنہِ گینس منٛزٕ سیٹ آف یا برونٛہہ نِنہٕ یِتھ",
    "Tax on the gains at 30%": "گینن پؠٹھ 30% ٹیکس", "Flat rate, no slab, no exemption, no rebate": "فلیٹ شرح، سلیب نہٕ، چھوٗٹ نہٕ، رِبیٹ نہٕ",
    "Tax on staking, mining, airdrops and gifts": "سٹیکنگ، مائننگ، ایئر ڈراپ تہٕ تحفن پؠٹھ ٹیکس",
    "Added to your other income and taxed at your slab rate": "تُہٕنٛزِ باقی آمدنی منٛز جمع کٔرِتھ تہٕ تُہٕنٛزِ سلیب شرحہِ پؠٹھ ٹیکس",
    "Total extra tax": "کُل اِضٲفی ٹیکس",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "کرِپٹو سٟتۍ ٹیکس منٛزٕ امہِ بغٲر ٹیکس کم کٔرِتھ (سرچارج تہٕ 4% سیس شٲمِل)",
    "Less TDS deducted (from your statement)": "کٹمُت TDS کم کٔرِتھ (تُہٕنٛدِ سٹیٹمنٹہٕ پؠٹھٕ)", "Less 1% TDS (estimated)": "1% TDS کم کٔرِتھ (اندازٕ)",
    "As shown in Form 26AS or your AIS": "یِتھہٕ پٲٹھۍ Form 26AS یا تُہٕنٛدِس AIS منٛز ہاومُت", "Refund due": "مِلنہٕ وول ریفنڈ",
    "Losses don’t offset gains.": "نُقصان چھِ نہٕ گینن منٛزٕ کم گژھان۔", "No tax, and no relief.": "ٹیکس نہٕ، تہٕ راحت تہِ نہٕ۔",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>ٹیکس نہٕ، تہٕ راحت تہِ نہٕ۔</b> کرِپٹو نُقصان ہیٚکہِ نہٕ تنخواہ، شیئرن یا بیٚیہِ کرِپٹو منٛزٕ سیٹ آف گٔژِتھ، تہٕ نہٕ برونٛہہ نِنہٕ یِتھ۔",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "کرِپٹو نُقصان ہیٚکہِ نہٕ تنخواہ، شیئرن یا بیٚیہِ کرِپٹو منٛزٕ سیٹ آف گٔژِتھ، تہٕ نہٕ برونٛہہ نِنہٕ یِتھ۔",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "کِننہٕ وِزِ دِتمٕژ فیس چھےٚ نہٕ کم گژھان: صرف ہیٚنُک لاگت چھُ گٔنٛزرنہٕ یِوان۔ TDS تہٕ 30% چھِ کِنِتھ قیمتس تہٕ مُنافعس پؠٹھ۔",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "یُس ایکسچینج سودٕ کران چھُ سُہ چھُ 1% TDS کٹان تہٕ Form 26AS تہٕ تُہٕنٛدِس AIS منٛز ہاوان۔ تتیٚک عدد ورتٲوِو؛ پرٛتھ سودٕ ہیٚکہِ الگ کٹنہٕ یِتھ، امہِ کِنۍ چھُ پؠٹھِم اندازٕ موٹہٕ پٲٹھۍ۔",
    "No tax on your crypto this year": "یِمہِ ؤرِیہِ تُہٕنٛدِس کرِپٹوس پؠٹھ ٹیکس نہٕ", "Taxed at your slab rate, not 30%.": "تُہٕنٛزِ سلیب شرحہِ پؠٹھ ٹیکس، 30% نہٕ۔",
    "Advance tax on the gain": "گینس پؠٹھ اؠڈوانس ٹیکس", "Which ITR form to file": "کُس ITR فارم بَرُن",
    "Tax on more than one house": "اَکہِ کھوتہٕ زیادٕ گرن پؠٹھ ٹیکس", "Home loan tax benefit": "گرٕ قرضُک ٹیکس فایدٕ",
    "A rate above 100% is not allowed here, so we used 100%.": "100% کھوتہٕ زیادٕ شرح چھےٚ نہٕ یتیٚن اجازت، امہِ کِنۍ ورتوو اَسہِ 100%۔",
    "Trade": "سودٕ", "Tax at 30%": "30% پؠٹھ ٹیکس", "Taxed gains": "یِمن گینن پؠٹھ ٹیکس لگان چھُ",
    "Tax on gains": "گینن پؠٹھ ٹیکس", "Tax on staking, mining, airdrops, gifts": "سٹیکنگ، مائننگ، ایئر ڈراپ، تحفن پؠٹھ ٹیکس", "TDS credit": "TDS کریڈٹ",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 منٛز کوٚن، لاگت $3 کم"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "لاگت چھُ یُس توٚہۍ دیوٚت $1 تہٕ ہیٚنہٕ وِزِ $2 فیس"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "یُس توٚہۍ کوٚن تمیُک 1%، ییٚلہِ کِنِتھ ؤرِیس $1 کھوتہٕ ہیٚچھ گژھہِ"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>نُقصان چھِ نہٕ گینن منٛزٕ کم گژھان۔</b> توٚہۍ چھِو $1 گینن پؠٹھ 30% بَران حالانکہ بیٚیٮ۪ن سودن منٛز گوٚو تُہٕنٛدِ $2 نُقصان۔ اگر نُقصان سیٹ آف گژھہٕ ہَن، توٚہۍ بَرِہِو $3؛ یہِ قاعدٕ چھُ تُہٕنٛدِ $4 زیادٕ لاگان۔"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "توٚہۍ چھِو $1 گینن پؠٹھ 30% بَران حالانکہ بیٚیٮ۪ن سودن منٛز گوٚو تُہٕنٛدِ $2 نُقصان۔ اگر نُقصان سیٹ آف گژھہٕ ہَن، توٚہۍ بَرِہِو $3؛ یہِ قاعدٕ چھُ تُہٕنٛدِ $4 زیادٕ لاگان۔"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "کِننہٕ وِزِ دِتمٕژ فیس، یتیٚن $1، چھےٚ نہٕ کم گژھان: صرف ہیٚنُک لاگت چھُ گٔنٛزرنہٕ یِوان۔ TDS تہٕ 30% چھِ کِنِتھ قیمتس تہٕ مُنافعس پؠٹھ۔"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "غٲر رِشتہٕ دارن پؠٹھٕ کرِپٹو منٛز $1 ہٕنٛدۍ تحفہٕ چھِ ؤرِیس ₹50,000 یا کم، امہِ کِنۍ ٹیکس نہٕ۔ کرِپٹو چھُ باقی جایداد گٔنٛزرنہٕ یِوان: تِمن پؠٹھٕ ؤرِیس مِلمٕتۍ زیوَر، شیئر یا تِتھۍ تحفہٕ تہِ ژٕھنِو یَتھ جوڑس منٛز؛ پونٛسن ہٕنٛدٮ۪ن تحفن ہٕنٛز پنٕنۍ ₹50,000 حد چھےٚ۔ رِشتہٕ دارن ہٕنٛدٮ۪ن تحفن پؠٹھ چھُنہٕ کُنہِ تہِ ٹیکس۔"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "تُہٕنٛزِ کرِپٹو آمدنی پؠٹھ ٹیکس: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "تُہٕنٛدِس کرِپٹوس پؠٹھ ٹیکس: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 ہٕنٛدٮ۪ن گینن پؠٹھ 30% ٹیکس$2۔ $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 ہٕنٛدٮ۪ن گینن پؠٹھ 30% ٹیکس$2۔"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", "، تہٕ $1 سٹیکنگ، مائننگ، ایئر ڈراپ یا تحفن پؠٹھ تُہٕنٛزِ سلیب شرحہِ پؠٹھ"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS پتہٕ چھِو توٚہۍ $2 بَران۔"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 ہُنٛد TDS چھُ ٹیکسہٕ کھوتہٕ زیادٕ: $2 ریفنڈ مِلنُک اُمید۔"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 خٲطرٕ میٲنۍ کرِپٹو ٹیکس: $2 ($3 گینن پؠٹھ 30%)۔"),
]
