"""Kashmiri page ks/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.ks.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "لَچھ")   # ₹1.25 लाख
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ٹیکس کیلکولیٹر",
    title=f"SWP ٹیکس کیلکولیٹر: فنڈٕ پؠٹھٕ پرٛتھ رٮ۪تھ نِکاسی پؠٹھ ٹیکس | {C.SITE_NAME}",
    desc="میوچوئل فنڈٕ پؠٹھٕ پرٛتھ رٮ۪تھ نِکاسی (SWP) منٛز چھُ صرف مُنافعس پؠٹھ ٹیکس لگان۔ پرٛتھ ؤرِیُک مُنافع، ٹیکس تہٕ اَتھس منٛز بچمُت پونٛسہٕ ؤچھِو، FD سٟتۍ مقابلہٕ سان۔",
    blurb="SWP ہٕنٛزِ پرٛتھ نِکاسی منٛز مُنافع، شارٹ ٹرم یا لانٛگ ٹرم، ٹیکس تہٕ پرٛتھ ؤری اَتھس منٛز بچمُت پونٛسہٕ، FD سٟتۍ مقابلہٕ سان۔",
    h1="SWP ٹیکس کیلکولیٹر",
    lede="سِسٹمیٹک وِدڈرال پلان (SWP) منٛز چھُ پوٚرٕ نِکاسی پؠٹھ نہٕ، صرف امہِ اَندرٕکِس مُنافعس پؠٹھ ٹیکس لگان۔ لگوومٕژ رقم، پرٛتھ رٮ۪تھ نِکاسی تہٕ اَکھ اندازٕ رِٹَرن درج کٔرِو، تہٕ ؤرِیہِ ؤرِیہِ مُنافع، ٹیکس تہٕ اَتھس منٛز آمُت پونٛسہٕ ؤچھِو، پلان ختم گژھنس یا پونٛسہٕ ختم گژھنس تام۔",
    small=f"رِٹَرن چھُ تُہُنٛد اندازٕ۔ اصل فنڈٕچ NAV چھےٚ پرٛتھ دۄہ بدلان، امہِ کِنۍ آسہِ پرٛتھ نِکاسی ہُنٛد مُنافع تہٕ ٹیکس الگ۔ {Y} پتہٕ کِس ؤرِیہِ چھِ {Y} ہٕنٛدٮ۪ن شرحن پؠٹھ گٔنٛزرنہٕ آمٕتۍ، تہٕ تُہٕنٛز باقی آمدنی چھےٚ پرٛتھ ؤری اَکُے مانِنہٕ آمٕژ۔ ایگزِٹ لوڈ تہٕ STT چھِ نہٕ شٲمِل۔ " + SHORT,
    secs=[("SWP پؠٹھ ٹیکس کِتھٕ پٲٹھۍ لگان چھُ", [
        "پرٛتھ نِکاسی چھےٚ اَکھ کِنِتھ (redemption): تُہٕنٛدِ پونٛسہٕ دِنہٕ خٲطرٕ چھُ فنڈ تَمہِ دۄہُک NAV پؠٹھ ضروری یونِٹ کِنان۔ یونِٹ × NAV = تُہٕنٛدِ مِلمٕژ رقم۔",
        "سارِوٕے کھوتہٕ پرٲنۍ یونِٹ چھِ گۄڈٕ کِننہٕ یِوان، یعنی یُس گۄڈٕ ہیوٚت، سُہ گۄڈٕ کوٚن (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 67(7)(c))۔ SIP منٛز چھےٚ پرٛتھ قسط اَکھ الگ کھیپ۔",
        "پرٛتھ نِکاسی منٛز کوٚنمتٮ۪ن یونِٹن ہُنٛد لاگت چھُ تُہُنٛد پنُن پونٛسہٕ یُس واپس یِوان چھُ؛ امہِ پؠٹھ ٹیکس نہٕ۔ صرف باقی حصہٕ چھُ کیپٹل گین (capital gain)۔",
        "ایکویٹی فنڈ: 12 رٮ۪تن کھوتہٕ زیادٕ تھوٚومٕتۍ یونِٹ لانٛگ ٹرم۔ باقی ہائبرڈ فنڈ: 24 رٮ۪تن کھوتہٕ زیادٕ۔ 1 اپریل 2023 پؠٹھٕ ہیوٚتمٕتۍ ڈیٹ فنڈ یونِٹ: کوٚتاہ تہِ وقت تھٲوِو، شارٹ ٹرم (سیکشن 76)۔",
        f"ؤرِیہِ کِس سارِنی گینن جمع کٔرِتھ چھُ تُہٕنٛزِ باقی آمدنی پؠٹھ ٹیکس لگان: ایکویٹی فنڈن پؠٹھ شارٹ ٹرم گین {_ST}، لانٛگ ٹرم گین ؤرِیس {_EX} کھوتہٕ زیادٕ پؠٹھ {_LT}؛ باقی ہائبرڈ فنڈن پؠٹھ تُہٕنٛز سلیب شرح یا {_LT}؛ ڈیٹ فنڈن پؠٹھ تُہٕنٛز سلیب شرح۔"]),
          ("SWP پؠٹھ ٹیکس کیازِ ہیٚکہِ کم آسِتھ", [
        "شروٗعٲتی نِکاسین منٛز چھُ زیادٕ تر تُہُنٛد پنُن پونٛسہٕ: یونِٹ کم بٔڑۍ آسن تیٚلہِ چھُ پرٛتھ نِکاسی ہُنٛد بوڈ حصہٕ کوٚنمتٮ۪ن یونِٹن ہُنٛد لاگت، یَتھ پؠٹھ ٹیکس نہٕ۔",
        f"{_EX} ہٕنٛز حد چھےٚ پوٚرٕ ؤرِیہِ ہٕنٛز: ایکویٹی فنڈن تہٕ لِسٹڈ شیئرن پؠٹھ لانٛگ ٹرم گین، مِلٲوِتھ، چھِ ؤرِیس {_EX} تام ٹیکس فری۔ 12 نِکاسین منٛز بٲگرِتھ ہیٚکہِ لۄکٕٹ SWP امہِ اَندر روٗزِتھ۔",
        "FD ہُنٛد پوٗرٕ سوٗد چھُ پرٛتھ ؤری تُہٕنٛزِ سلیب شرحہِ پؠٹھ ٹیکس لایق، توٚہۍ کڈِو یا نہٕ۔ SWP منٛز چھُ صرف کڈمٕژِ رقمہِ ہٕنٛدِس مُنافعس پؠٹھ ٹیکس۔",
        f"ایکویٹی فنڈن ہٕنٛدۍ گۄڈنِکۍ 12 رٮ۪تھ چھِ مہنگ: 12 رٮ۪تھ یا کم تھوٚومتٮ۪ن یونِٹن ہٕنٛدِس مُنافعس پؠٹھ {_ST} ٹیکس۔ لگاونہٕ 12 رٮ۪تن پتہٕ SWP شروٗع کرنہٕ سٟتۍ چھُ یہِ بچان۔"]),
          ("یَتھ منٛز کیاہ شٲمِل چھُنہٕ", [
        "اصل NAV چھےٚ پرٛتھ دۄہ بدلان؛ یتیٚن چھُ رِٹَرن تُہُنٛد اندازٕ تہٕ پرٛتھ ؤری اَکُے۔",
        f"{Y} پتہٕ کِس ٹیکس قاعدن ہُنٛد چھُنہٕ وُنہِ پتہٕ؛ پتہٕ کِس ؤرِیہِ چھِ {Y} ہٕنٛدٮ۪ن سلیبن تہٕ شرحن پؠٹھ گٔنٛزرنہٕ آمٕتۍ۔",
        "ایگزِٹ لوڈ، STT تہٕ سٹامپ ڈیوٹی، تہٕ پتمٮ۪ن ؤرِیَن پؠٹھٕ برونٛہہ اَنمُت نُقصان۔",
        "1 فروری 2018 برونٛہہ ہیوٚتمٕتۍ یونِٹ (31 جنوری 2018 ہٕنٛزِ قیمتہِ ہُنٛد قاعدٕ)، تہٕ 1 اپریل 2023 برونٛہہ ہیوٚتمٕتۍ، لانٛگ ٹرم تھوٚومٕتۍ ڈیٹ یونِٹ: یِمن خٲطرٕ ؤچھِو انگریزی صفحُک میوچوئل فنڈ ٹیکس کیلکولیٹر۔",
        "TDS: رہائشی سٕنٛزِ کِنِتھ پؠٹھ چھُنہٕ فنڈ ہاؤس ٹیکس کٹان؛ غٲر رہائشی (non-resident) سٕنٛزِ کِنِتھ پؠٹھ چھُ ذٔریعس پؠٹھ ٹیکس کٹنہٕ یِوان۔"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: تُہٕنٛدِ درج کٔرمٕژِ شرحہِ پؠٹھ رٮ۪تھٕک سوٗد جمع تہٕ پرٛتھ ؤری تُہٕنٛزِ سلیب شرحہِ پؠٹھ ٹیکس؛ TDS چھُ ترٛاوِتھ۔",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "تُہٕنٛز سرمایہٕ کٲری", "Amount you invested": "لگوومٕژ رقم",
    "The total you put in, in rupees": "کُل رقم یۄس توٚہۍ ژٕھنٕو، روپین منٛز",
    "How you put it in": "توٚہۍ کِتھٕ پٲٹھۍ ژٕھنٕو", "All at once": "سورُے اَکہِ لٹہِ", "Monthly SIP": "رٮ۪تھٕک SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP چھُ رقم رٮ۪تھٕکٮ۪ن برابر قسطن منٛز بٲگران",
    "Invested on": "لگوومُت تٲریخ", "For a SIP, the date of the first instalment": "SIP خٲطرٕ، گۄڈنِچ قسطٕچ تٲریخ",
    "SIP instalments": "SIP قسطہٕ", "Only for a SIP: how many months it ran (1 to 120)": "صرف SIP خٲطرٕ: یہِ کوٚتؠن رٮ۪تن چلیوٚو (1 پؠٹھٕ 120)",
    "Type of fund": "فنڈُک قسم",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "فنڈُک فیکٹ شیٹ جانٛچِو: قانون چھُ امہِ کِس اَندرٕکِس مالس پؠٹھ چلان، ناوس پؠٹھ نہٕ",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ایکویٹی فنڈ: 65% یا زیادٕ ہِندوستانی شیئرن منٛز (ایکویٹی، اِنڈیکس، ایگریسِو ہائبرڈ)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ڈیٹ فنڈ: 65% کھوتہٕ زیادٕ ڈیٹ تہٕ منی مارکیٹس منٛز (specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "باقی ہائبرڈ: 65% کھوتہٕ کم ہِندوستانی شیئرن منٛز تہٕ 65% کھوتہٕ زیادٕ ڈیٹس منٛز نہٕ",
    "The withdrawals": "نِکاسی", "First withdrawal on": "گۄڈنِچ نِکاسی",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "پتہٕ چھےٚ نِکاسی پرٛتھ رٮ۪تھ تَتھی دۄہ یِوان۔ خٲلی: یِنہٕ وٲلِس رٮ۪تس 1 تٲریخ۔",
    "Monthly withdrawal": "رٮ۪تھٕچ نِکاسی", "₹ taken out each month": "پرٛتھ رٮ۪تھ کڈمُت ₹",
    "For how many years": "کوٚتؠن ؤرِیَن", "Up to 40": "40 تام",
    "Assumed return a year, %": "ؤرِیُک اندازٕ رِٹَرن، %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "اندازٕ، پیشن گوئی نہٕ: فنڈن ہٕنٛز قیمت چھےٚ ہُران تہٕ وَسان۔ 0 چھُ جایز؛ 50 کھوتہٕ زیادٕ چھُ محدود۔",
    "Compare with a fixed deposit": "فکسڈ ڈپازٹس سٟتۍ مقابلہٕ کٔرِو", "FD interest rate, % a year": "FD سوٗدٕچ شرح، ؤرِیس %",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "گۄڈنِچ نِکاسی ہٕنٛزِ تٲریخہِ پؠٹھ فنڈٕچ قیمت FD منٛز، تَتھی رٮ۪تھٕچ نِکاسی سٟتۍ",
    "Your SWP, year by year": "تُہُنٛد SWP، ؤرِیہِ ؤرِیہِ",
    "Tax on a one-off redemption": "اَکہِ لٹہِ کِنِتھ پؠٹھ ٹیکس",
    "FD, debt fund or arbitrage fund after tax": "ٹیکسہٕ پتہٕ FD، ڈیٹ فنڈ یا آربٹریج فنڈ",
    "Advance tax on the gains": "گینس پؠٹھ اؠڈوانس ٹیکس",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "لگوومٕژ رقم درج کٔرِو۔",
    "Add the date you invested (for a SIP, the first instalment).": "لگاونٕچ تٲریخ ژٕھنِو (SIP خٲطرٕ، گۄڈنِچ قسط)۔",
    "Enter the monthly withdrawal.": "رٮ۪تھٕچ نِکاسی درج کٔرِو۔",
    "Enter for how many years you will withdraw.": "کوٚتؠن ؤرِیَن توٚہۍ کڈِو، سُہ درج کٔرِو۔",
    "Enter how many monthly SIP instalments you made.": "کوٚتؠن رٮ۪تھٕکۍ SIP قسطہٕ توٚہۍ بٔرۍ، سُہ درج کٔرِو۔",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 فروری 2018 برونٛہہ ہٕنٛز خرید چھےٚ نہٕ یتیٚن شٲمِل: تِمن پؠٹھ چھُ 31 جنوری 2018 ہٕنٛزِ قیمتہِ ہُنٛد قاعدٕ لاگوٗ۔ تِمن یونِٹن خٲطرٕ ورتٲوِو میوچوئل فنڈ ٹیکس کیلکولیٹر۔",
    "The first withdrawal must come after the date you invested.": "گۄڈنِچ نِکاسی گژھہِ لگاونٕچِ تٲریخہِ پتہٕ آسٕنۍ۔",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "گۄڈنِچ نِکاسی چھےٚ 23 جوٗلایی 2024 برونٛہہ، ییٚلہِ اَزٕچ کیپٹل گین شرحہٕ شروٗع گیہٕ۔ یہِ کیلکولیٹر چھُ تَمہِ تٲریخہِ پؠٹھٕ نِکاسی گٔنٛزران۔",
    "<em>No tax</em> on these withdrawals": "یِمن نِکاسین پؠٹھ <em>ٹیکس نہٕ</em>",
    "No tax on these withdrawals": "یِمن نِکاسین پؠٹھ ٹیکس نہٕ",
    "SWP from the fund: tax": "فنڈٕ پؠٹھٕ SWP: ٹیکس", "Taken out": "کڈمُت", "Left at the end": "آخرس پؠٹھ بچمُت",
    "Tax on interest": "سوٗدس پؠٹھ ٹیکس",
    "Withdrawals made": "کٔرمٕژ نِکاسی", "Total withdrawn": "کُل کڈمُت", "Of which your money back": "امہِ منٛزٕ تُہُنٛد پونٛسہٕ واپس",
    "Of which gain": "امہِ منٛزٕ مُنافع", "Short-term gains, all years": "شارٹ ٹرم گین، سٲری ؤری", "Long-term gains, all years": "لانٛگ ٹرم گین، سٲری ؤری",
    "Tax, all years": "ٹیکس، سٲری ؤری", "In hand after tax": "ٹیکسہٕ پتہٕ اَتھس منٛز", "Left in the fund at the end": "آخرس پؠٹھ فنڈس منٛز بچمُت",
    "Withdrawn": "کڈمُت", "Your money back": "تُہُنٛد پونٛسہٕ واپس", "Short-term gain": "شارٹ ٹرم گین", "Long-term gain": "لانٛگ ٹرم گین",
    "FD: tax on interest": "FD: سوٗدس پؠٹھ ٹیکس",
    "NAV path": "NAV ہُنٛد سفر", "Units bought": "ہیوٚتمٕتۍ یونِٹ", "Value on the first withdrawal date": "گۄڈنِچ نِکاسی ہٕنٛزِ تٲریخہِ پؠٹھ قیمت",
    "Withdrawals": "نِکاسی", "Less your money back": "تُہُنٛد پونٛسہٕ واپس کم کٔرِتھ", "What the units sold cost": "کوٚنمتٮ۪ن یونِٹن ہُنٛد لاگت",
    "Gains": "گین",
    "Extra tax on these gains on top of your other income, cess included": "تُہٕنٛزِ باقی آمدنی پؠٹھ یِمن گینن پؠٹھ اِضٲفی ٹیکس، سیس شٲمِل",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% رِٹَرنس سٟتۍ چھُنہٕ کانٛہہ مُنافع: پرٛتھ نِکاسی چھےٚ تُہُنٛد پنُن پونٛسہٕ واپس، امہِ کِنۍ ٹیکس نہٕ۔",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 اپریل 2023 پؠٹھٕ ہیوٚتمٕتۍ ڈیٹ فنڈ یونِٹ</b> چھِ تُہٕنٛزِ سلیب شرحہِ پؠٹھ ٹیکس لایق، کوٚتاہ تہِ وقت تھٲوِو (انکم ٹیکس ایکٹ، 2025 ہُنٛد سیکشن 76)۔",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat پؠٹھٕ: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "تُہٕنٛزِ نِکاسی پؠٹھ ٹیکس: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "توٚہۍ کڈِو $2 نِکاسین منٛز $1؛ امہِ منٛزٕ چھُ $3 تُہُنٛد پنُن پونٛسہٕ واپس تہٕ $4 مُنافع۔"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ٹیکس چھُ تُہٕنٛدِ کڈمتِس پونٛسس ہُنٛد $1۔"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "پونٛسہٕ چھُ $1 کِس نِکاسی سٟتۍ ختم گژھان۔"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "آخری نِکاسی پتہٕ، $1، روزِ فنڈس منٛز تقریباً $2 باقی۔"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 رٮ۪تھ)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 رٮ۪تھ)"),
    (r"^FD at " + RATE + r": tax$", "$1 پؠٹھ FD: ٹیکس"),
    (r"^(\d+) \(money runs out\)$", "$1 (پونٛسہٕ گوٚو ختم)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 نِکاسی چھےٚ 12 رٮ۪تھ یا کم تھوٚومٕتۍ یونِٹ کِنان</b>، $2 پؠٹھ ٹیکس۔ 12 رٮ۪تن کھوتہٕ زیادٕ تھوٚومٕتۍ یونِٹ چھِ لانٛگ ٹرم۔"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 نِکاسی چھےٚ 24 رٮ۪تھ یا کم تھوٚومٕتۍ یونِٹ کِنان</b>، تُہٕنٛزِ سلیب شرحہِ پؠٹھ ٹیکس۔ زیادٕ کال تھٲوِتھ چھُ گینس پؠٹھ $2 ٹیکس۔"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ایکویٹی فنڈن تہٕ لِسٹڈ شیئرن پؠٹھ ؤرِیس $1 تام لانٛگ ٹرم گین چھِ، مِلٲوِتھ، ٹیکس فری۔ تَتھی ؤرِیہِ کوٚنمتٮ۪ن شیئرن یا باقی فنڈن ہٕنٛدۍ گین چھِ تَتھی حدِ منٛزٕ ورتاونہٕ یِوان۔"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>یتیٚن چھُ FD پؠٹھ کم ٹیکس۔</b> FD سوٗدس پؠٹھ چھُ سلیب شرحن پؠٹھ ٹیکس، یتیٚن بُنیٲدی چھوٗٹ تہٕ رِبیٹ (سیکشن 156، برونٛہہ 87A) امہِ ختم ہیٚکن کٔرِتھ؛ نٔوِس نظامس منٛز چھُ رِبیٹ سلیب شرحن ہٕنٛدِس ٹیکسس تام محدود (سیکشن 156(3))، امہِ کِنۍ چھُنہٕ یہِ $1 تہٕ $2 پؠٹھ گینن ہُنٛد ٹیکس پوٗرٕ کران۔"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "نِکاسی چھےٚ $1 ؤرِیَن خٲطرٕ حساب کرنہٕ آمٕژ، یوٗت یہِ کیلکولیٹر زیادٕ کھوتہٕ زیادٕ گٔنٛزران چھُ۔"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "ؤرِیس $1% کھوتہٕ زیادٕ رِٹَرن چھُنہٕ حقیقی؛ $2% چھُ ورتاونہٕ آمُت۔"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 قسطن تام SIP چھُ شٲمِل؛ $2 چھِ ورتاونہٕ آمٕتۍ۔"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "گۄڈنِچ نِکاسی ہٕنٛز تٲریخ دِژ نہٕ: $1 چھےٚ ورتاونہٕ آمٕژ۔"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "گۄڈنِچ نِکاسی گژھہِ SIP کِس آخری قسطہِ ($1) پتہٕ آسٕنۍ۔"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 پؠٹھ اَکِس یونِٹس $1 پؠٹھٕ شروٗع تہٕ ؤرِیس $3 ہُران، دۄہہ دۄہہ"),
    (r"^All on " + _SD + r"$", "سورُے $1"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 ہٕنٛز $1 قسطہٕ، $3 پؠٹھٕ رٮ۪تھس اَکھ"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$2 تام ہٕنٛز $1، سارِوٕے کھوتہٕ پرٲنۍ یونِٹ گۄڈٕ کوٚنمٕتۍ"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "شارٹ ٹرم $1، لانٛگ ٹرم $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 خٲطرٕ ٹیکس"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 ہٕنٛدٮ۪ن سلیبن تہٕ شرحن سٟتۍ۔ تُہٕنٛزِ باقی آمدنی پؠٹھ یِمن گینن پؠٹھ اِضٲفی ٹیکس، سیس شٲمِل"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "رِٹَرن چھُ تُہُنٛد اندازٕ: اصل فنڈٕچ NAV چھےٚ پرٛتھ دۄہ بدلان، امہِ کِنۍ آسن گین تہٕ ٹیکس الگ۔ $1 پتہٕ کِس ؤرِیہِ چھِ $2 ہٕنٛدۍ سلیب تہٕ شرحہٕ ورتاوان، تہٕ تُہٕنٛز باقی آمدنی چھےٚ پرٛتھ ؤری اَکُے مانِنہٕ آمٕژ۔$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "میٲنۍ SWP: $1 کڈمُت، 1 ٹیکس ؤرِیس منٛز $2 ٹیکس۔"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "میٲنۍ SWP: $1 کڈمُت، $3 ٹیکس ؤرِیَن منٛز $2 ٹیکس۔"),
]
