"""Urdu page hi/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="کرپٹو ٹیکس کیلکولیٹر",
    title=f"کرپٹو ٹیکس کیلکولیٹر: 30% ٹیکس، 1% TDS، اردو میں، {Y} | {C.SITE_NAME}",
    desc="کرپٹو کی فروخت درج کریں: ہر منافع پر 30% ٹیکس، صرف لاگت گھٹتی ہے، نقصان کی کوئی ایڈجسٹمنٹ نہیں، 1% TDS کا کریڈٹ، اور اسٹیکنگ، مائننگ، ایئر ڈراپ اور تحفے۔",
    blurb="ہر کرپٹو منافع پر 30%، نقصان کی کوئی ایڈجسٹمنٹ نہیں، 1% TDS کا کریڈٹ، اسٹیکنگ اور تحفے۔",
    h1="کرپٹو ٹیکس کیلکولیٹر",
    lede="کرپٹو اور دیگر ورچوئل ڈیجیٹل اثاثوں (VDA) کے منافع پر سیدھا 30% ٹیکس لگتا ہے، اور صرف خریدنے کی لاگت گھٹتی ہے۔ ایک کوائن کا نقصان "
         "دوسرے کوائن کے منافع سے، یا کسی اور آمدنی سے نہیں گھٹتا۔ اپنی فروخت درج کریں اور دیکھیں کتنا ٹیکس لگتا ہے، کون سا نقصان ضائع جاتا ہے اور کتنے TDS کا کریڈٹ ملتا ہے۔",
    small="ایک مقیم فرد کے لیے جو کرپٹو کو سرمایہ کاری مانتا ہے (منافع پر 30%)۔ اسٹیکنگ، مائننگ اور ایئر ڈراپ کو ملنے والے دن کی قیمت پر "
          "سلیب کی شرح والی آمدنی مانا گیا ہے؛ قانون میں اس کا الگ قاعدہ نہیں ہے اور کوئی CA مائننگ کو کاروبار کی آمدنی مان سکتا ہے۔ 1% TDS کل فروخت پر "
          "اندازاً ہے؛ ایکسچینج ہر سودے پر الگ کاٹتے ہیں۔ " + SHORT,
    secs=[("کرپٹو پر ٹیکس کیسے لگتا ہے", [
        "منافع پر 30%: ورچوئل ڈیجیٹل اثاثے بیچنے کی آمدنی پر 30% ٹیکس (دفعہ 115BBH، نئے ایکٹ میں بھی)، ساتھ میں 4% سیس (cess) اور سرچارج (surcharge) اگر لگے۔ "
        "یہ سلیب میں نہیں جڑتا، اس لیے ₹12 لاکھ تک کی چھوٹ (rebate) اسے نہیں ڈھانپتی۔",
        "صرف لاگت گھٹتی ہے: منافع = جو ملا منہا جو دیا، خریدنے کی فیس لاگت میں شامل۔ بیچنے کی ایکسچینج فیس، گیس فیس، انٹرنیٹ اور بجلی نہیں گھٹتے۔",
        "نقصان ضائع جاتا ہے: کسی سودے کا نقصان کسی دوسری آمدنی سے، یہاں تک کہ دوسرے کرپٹو کے منافع سے بھی نہیں گھٹتا، اور آگے بھی نہیں جاتا۔ ہر فروخت الگ ہے۔",
        "فروخت پر 1% TDS: ایکسچینج، یا براہِ راست سودے میں خریدار، فروخت کی رقم کا 1% کاٹتا ہے (دفعہ 194S، اب 393(1))۔ یہ کریڈٹ ہے، الگ ٹیکس نہیں: "
        "یہ آپ کے ٹیکس سے گھٹتا ہے یا ریفنڈ ہوتا ہے۔",
        "Schedule VDA میں دکھائیں: ITR-2 یا ITR-3 بھریں۔ ہر فروخت کی تاریخیں، لاگت، فروخت کی رقم اور آمدنی بتانی ہوتی ہے۔ ITR-1 اور ITR-4 نہیں چلتے۔"]),
          ("اسٹیکنگ، مائننگ، ایئر ڈراپ اور تحفے", [
        "اسٹیکنگ، مائننگ اور ایئر ڈراپ: ان کا الگ قاعدہ نہیں ہے۔ عام رائے یہ ہے کہ ملنے والے دن کی قیمت سلیب کی شرح پر آمدنی ہے، اور وہی بعد میں بیچنے پر آپ کی لاگت بنتی ہے۔ "
        "رقم بڑی ہو تو CA سے پوچھیں۔",
        "کرپٹو کے تحفے: رشتہ داروں سے ملے تحفوں پر ٹیکس نہیں۔ کسی اور سے ملا کرپٹو دیگر جائیداد (جیسے زیورات یا شیئرز) گنا جاتا ہے: سال میں "
        "ان کا کل ₹50,000 سے اوپر جائے تو پورا سلیب کی شرح پر قابلِ ٹیکس ہے۔ نقد تحفوں کی اپنی ₹50,000 کی حد ہے۔",
        "ایک کوائن کو دوسرے سے بدلنا اس دن کی قیمت پر پہلے کوائن کی فروخت ہے۔",
        "₹50,000 کی TDS حد چھوٹ نہیں ہے: اس کے اوپر ہی ایکسچینج 1% کاٹنا شروع کرتا ہے۔ 30% ٹیکس منافع کے پہلے روپے سے لگتا ہے، چاہے آپ نے ایک دن رکھا ہو یا دس سال۔"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "بیچے گئے، یا دوسرے کوائن سے بدلے گئے، ہر اثاثے کی ایک قطار۔",
    "Add a sale": "فروخت شامل کریں", "Asset": "اثاثہ", "Bitcoin, an NFT or a token. Only for your own reference": "بٹ کوائن، کوئی NFT یا ٹوکن۔ صرف آپ کی پہچان کے لیے",
    "Bought for": "خرید کی رقم", "What you paid for what you sold": "جو بیچا اس کے لیے آپ نے کتنا دیا",
    "Sold for": "فروخت کی رقم", "What you got, before the fee": "آپ کو کتنا ملا، فیس سے پہلے",
    "Fee when buying": "خریدتے وقت کی فیس", "Counts as part of the cost": "لاگت کا حصہ گنی جاتی ہے",
    "Fee when selling": "بیچتے وقت کی فیس", "Not deductible: shown so you can see it is left out": "گھٹتی نہیں: صرف یہ دکھانے کے لیے کہ یہ چھوڑی گئی ہے",
    "Staking, mining, airdrops and gifts": "اسٹیکنگ، مائننگ، ایئر ڈراپ اور تحفے",
    "Staking, mining and airdrop income": "اسٹیکنگ، مائننگ اور ایئر ڈراپ کی آمدنی",
    "The value in rupees on the day you got each reward, added up": "ہر انعام ملنے والے دن کی روپوں میں قیمت، جوڑ کر",
    "Gifts of crypto from people who are not relatives": "غیر رشتہ داروں سے ملے کرپٹو کے تحفے",
    "The value on the day, added up. Gifts from relatives are not taxed": "اس دن کی قیمت، جوڑ کر۔ رشتہ داروں کے تحفوں پر ٹیکس نہیں",
    "Only if you have them": "صرف اگر ہوں", "TDS already deducted": "پہلے ہی کٹا TDS",
    "TDS limit that applies to you": "آپ پر لاگو TDS حد", "₹50,000 a year (most people)": "سال میں ₹50,000 (زیادہ تر لوگ)", "₹10,000 a year": "سال میں ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "بغیر کاروباری آمدنی والے افراد اور HUF، یا ₹1 کروڑ تک ٹرن اوور (پیشے میں ₹50 لاکھ) والوں کے لیے ₹50,000؛ باقی سب کے لیے ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS یا آپ کے AIS میں دکھا TDS", "Blank: 1% of your sales is estimated": "خالی: آپ کی فروخت کا 1% اندازاً لیا جاتا ہے",
    "Your other income": "آپ کی دیگر آمدنی", "For the year, before the standard deduction. Blank if none": "سال کی، معیاری کٹوتی سے پہلے۔ نہ ہو تو خالی",
    "Interest, rent after its 30% deduction, business profit": "سود، 30% کٹوتی کے بعد کرایہ، کاروبار کا منافع",
    "Your regime": "آپ کا نظام", "60 and 80 change the old regime only": "60 اور 80 کی عمر صرف پرانے نظام کو بدلتی ہے",
    "Deductions in the old regime": "پرانے نظام میں کٹوتیاں", "80C, 80D and the rest. Ignored in the new regime": "80C، 80D اور باقی۔ نئے نظام میں نہیں گنی جاتیں", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C، 80D اور باقی (اب دفعہ 123 سے 154)۔ نئے نظام میں نہیں گنی جاتیں",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "یہ جاننے کے لیے کہ آپ کے منافع کس ٹیکس شرح پر آتے ہیں۔ آپ کو بھارت کا مقیم مانا گیا ہے۔",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "ٹیکس دیکھنے کے لیے اپنی کرپٹو فروخت شامل کریں۔",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "تحفے میں ملا کرپٹو دیگر جائیداد گنا جاتا ہے، جیسے زیورات یا شیئرز: غیر رشتہ داروں سے سال میں ₹50,000 یا کم پر ٹیکس نہیں۔ نقد تحفوں کی اپنی "
        "₹50,000 کی حد ہے۔ ٹیکس دیکھنے کے لیے اپنے سودے، یا اسٹیکنگ، مائننگ یا ایئر ڈراپ کی آمدنی درج کریں۔",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "ہر فروخت شامل کریں: آپ نے کتنا دیا اور کتنا ملا۔ جس سودے میں دونوں نہ ہوں، وہ کچھ نہیں جوڑتا۔ آپ اسٹیکنگ، مائننگ یا ایئر ڈراپ کی آمدنی بھی درج کر سکتے ہیں۔",
    "Cost is what you paid. Nothing else is deducted": "لاگت وہی ہے جو آپ نے دی۔ اور کچھ نہیں گھٹتا",
    "Gains that are taxed": "قابلِ ٹیکس منافع", "Every trade that made money, added up. A trade that lost counts as nil": "منافع والا ہر سودا، جوڑ کر۔ نقصان والا سودا صفر گنا جاتا ہے",
    "Losses ignored": "چھوڑے گئے نقصان", "They can’t be set off against any gain or carried forward": "یہ کسی منافع سے نہیں گھٹتے اور آگے بھی نہیں جاتے",
    "Tax on the gains at 30%": "منافع پر 30% ٹیکس", "Flat rate, no slab, no exemption, no rebate": "سیدھی شرح، کوئی سلیب نہیں، کوئی چھوٹ یا rebate نہیں",
    "Tax on staking, mining, airdrops and gifts": "اسٹیکنگ، مائننگ، ایئر ڈراپ اور تحفوں پر ٹیکس",
    "Added to your other income and taxed at your slab rate": "آپ کی دیگر آمدنی میں جڑ کر آپ کی سلیب کی شرح پر ٹیکس",
    "Total extra tax": "کل اضافی ٹیکس",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "کرپٹو کے ساتھ ٹیکس، منہا اس کے بغیر ٹیکس (سرچارج اور 4% سیس سمیت)",
    "Less TDS deducted (from your statement)": "منہا: کٹا ہوا TDS (آپ کے اسٹیٹمنٹ سے)", "Less 1% TDS (estimated)": "منہا: 1% TDS (اندازاً)",
    "As shown in Form 26AS or your AIS": "جیسا Form 26AS یا آپ کے AIS میں دکھا ہے", "Refund due": "ملنے والا ریفنڈ",
    "Losses don’t offset gains.": "نقصان منافع سے نہیں گھٹتے۔", "No tax, and no relief.": "نہ ٹیکس، نہ راحت۔",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>نہ ٹیکس، نہ راحت۔</b> کرپٹو کا نقصان تنخواہ، شیئرز یا دوسرے کرپٹو سے نہیں گھٹتا، اور آگے بھی نہیں جاتا۔",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "کرپٹو کا نقصان تنخواہ، شیئرز یا دوسرے کرپٹو سے نہیں گھٹتا، اور آگے بھی نہیں جاتا۔",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "بیچتے وقت دی گئی فیس نہیں گھٹتی: صرف خرید کی لاگت گنی جاتی ہے۔ TDS فروخت کی رقم پر اور 30% منافع پر ہے۔",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "سودا کرانے والا ایکسچینج 1% TDS کاٹتا ہے اور وہ Form 26AS اور آپ کے AIS میں دکھتا ہے۔ وہیں کا عدد لیں؛ ہر سودے پر الگ سے کٹ سکتا ہے، اس لیے اوپر کا اندازہ موٹا ہے۔",
    "No tax on your crypto this year": "اس سال آپ کے کرپٹو پر کوئی ٹیکس نہیں", "Taxed at your slab rate, not 30%.": "30% پر نہیں، آپ کی سلیب کی شرح پر ٹیکس۔",
    "Advance tax on the gain": "منافع پر پیشگی ٹیکس", "Which ITR form to file": "کون سا ITR فارم بھریں",
    "Tax on more than one house": "ایک سے زیادہ مکانوں پر ٹیکس", "Home loan tax benefit": "ہوم لون سے ٹیکس فائدہ",
    "A rate above 100% is not allowed here, so we used 100%.": "یہاں 100% سے زیادہ کی شرح نہیں چلتی، اس لیے ہم نے 100% لیا۔",
    "Trade": "سودا", "Tax at 30%": "30% پر ٹیکس", "Taxed gains": "قابلِ ٹیکس منافع",
    "Tax on gains": "منافع پر ٹیکس", "Tax on staking, mining, airdrops, gifts": "اسٹیکنگ، مائننگ، ایئر ڈراپ، تحفوں پر ٹیکس", "TDS credit": "TDS کریڈٹ",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 میں بیچا، منہا لاگت $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "لاگت: آپ کا دیا $1 اور خرید کی فیس $2"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "فروخت کی رقم کا 1%، جب سال میں فروخت $1 سے اوپر جائے"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>نقصان منافع سے نہیں گھٹتے۔</b> دوسرے سودوں میں $2 گنوانے کے باوجود آپ $1 کے منافع پر 30% ادا کرتے ہیں۔ نقصان گھٹ سکتا تو آپ $3 ادا کرتے؛ یہ قاعدہ آپ کو $4 کا پڑتا ہے۔"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "دوسرے سودوں میں $2 گنوانے کے باوجود آپ $1 کے منافع پر 30% ادا کرتے ہیں۔ نقصان گھٹ سکتا تو آپ $3 ادا کرتے؛ یہ قاعدہ آپ کو $4 کا پڑتا ہے۔"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "بیچتے وقت دی گئی فیس، یہاں $1، نہیں گھٹتی: صرف خرید کی لاگت گنی جاتی ہے۔ TDS فروخت کی رقم پر اور 30% منافع پر ہے۔"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "غیر رشتہ داروں سے کرپٹو میں ملے $1 کے تحفے سال میں ₹50,000 یا کم ہیں، اس لیے کوئی ٹیکس نہیں۔ کرپٹو دیگر جائیداد گنا جاتا ہے: سال میں ان سے ملے زیورات، "
     "شیئرز یا ایسے تحفے اس جوڑ میں ملائیں؛ نقد تحفوں کی اپنی ₹50,000 کی حد ہے۔ رشتہ داروں کے تحفوں پر کبھی ٹیکس نہیں۔"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "آپ کی کرپٹو آمدنی پر ٹیکس: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "آپ کے کرپٹو پر ٹیکس: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 کے منافع پر 30% ٹیکس$2۔ $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 کے منافع پر 30% ٹیکس$2۔"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", "، اور آپ کی سلیب کی شرح پر $1 کی اسٹیکنگ، مائننگ، ایئر ڈراپ یا تحفوں کی آمدنی پر ٹیکس"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 کے TDS کے بعد آپ $2 ادا کرتے ہیں۔"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 کا TDS ٹیکس سے زیادہ ہے: $2 کا ریفنڈ ملنا چاہیے۔"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 کے لیے میرا کرپٹو ٹیکس: $2 ($3 کے منافع پر 30%)۔"),
]
