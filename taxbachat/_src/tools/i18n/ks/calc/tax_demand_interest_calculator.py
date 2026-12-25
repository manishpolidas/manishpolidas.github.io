"""Kashmiri page ks/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="ٹیکس ڈیمانڈ پؠٹھ سوٗد",
    title="ٹیکس ڈیمانڈ سوٗد کیلکولیٹر (سیکشن 411)، کٲشرِس منٛز" + " | " + C.SITE_NAME,
    desc=f"ڈیمانڈ نوٹس آو؟ اداییگی ہٕنٛز {_N} دۄہن ہٕنٛز آخری تٲریخ، پتہٕ رٮ۪تس {_R} سوٗد، تہٕ قسطہٕ یا سوٗد معٲفی کر مَنٛگِو، ؤچھِو۔",
    blurb=f"ڈیمانڈ نوٹسٕچ آخری تٲریخ، پتہٕ رٮ۪تس {_R} سوٗد، تہٕ قسطن تہٕ معٲفی ہٕنٛدۍ وَتہٕ۔",
    h1="ٹیکس ڈیمانڈ سوٗد کیلکولیٹر",
    lede="اگر انکم ٹیکس محکمہٕ پؠٹھٕ ڈیمانڈ نوٹس (notice of demand) آمُت چھُ۔ رقم، نوٹس مِلنٕچ تٲریخ تہٕ یُس توٚہۍ بوٚر، یہِ درج کٔرِو۔ اداییگی ہٕنٛز آخری تٲریخ، پتہٕ پرٛتھ رٮ۪تس ہُنٛد سوٗد، تہٕ قسطہٕ، زیادٕ وقت یا سوٗد معٲفی کر مَنٛگِتھ ہیٚکِو، ؤچھِو۔",
    small="1 اپریل 2026 پؠٹھٕ مِلمٕتِس ڈیمانڈ نوٹسس خٲطرٕ، انکم ٹیکس ایکٹ، 2025 تحت۔ پرٛتھ اداییگی چھےٚ نوٹسٕچِ رقمہِ منٛزٕ کم گژھان، گۄڈنِچ گۄڈٕ۔ یہِ چھُ اَکھ ورک شیٹ (worksheet): دِنہٕ وٲلۍ رقم چھےٚ ای فائلنگ پورٹلس پؠٹھ ہاوٕنہٕ آمٕژ ڈیمانڈ۔" + " " + SHORT,
    secs=[("ایکٹ کیاہ چھُ وَنان", [
        f"نوٹس مِلنہٕ کِس دۄہس پؠٹھٕ {_N} دۄہن اَندر بَرِو، یا نوٹسس منٛز لیٚکھمٕژِ کم مدتہِ اَندر (سیکشن 411(1)، پرون 220(1))۔",
        f"پتہٕ آخری تٲریخہِ پتہٕ دۄہہ پؠٹھٕ بَرنہٕ دۄہس تام، پرٛتھ رٮ۪تس یا رٮ۪تٕکِس حصس {_R} سادٕ سوٗد (سیکشن 411(3)، پرون 220(2))۔ رٮ۪تُک حصہٕ چھُ پوٚرٕ رٮ۪تھ گٔنٛزرنہٕ یِوان (رول 269(b))، تہٕ رقم چھےٚ {_RS} کِس گُنس تام بۄن کرنہٕ یِوان (رول 269(c))۔",
        "کُس رٮ۪تھ، یہِ چھُنہٕ ایکٹُک متن مقرر کران: یہِ صفحہٕ چھُ مدتٕچ شروٗعات پؠٹھٕ رٮ۪تھ گٔنٛزران، یوٗت تام توٚہۍ کیلنڈر رٮ۪تھ ژٲرِو نہٕ، تہٕ بیٚیِس طریقس ہُنٛد نتیجہ تہِ ہاوان۔ پرٛتھ اداییگی چھےٚ نوٹسٕچِ رقمہِ منٛزٕ کم گژھان، گۄڈنِچ گۄڈٕ؛ محکمہٕ کِتھہٕ پٲٹھۍ چھُ اداییگی ٹیکس تہٕ سوٗدس منٛز بٲگرٲوان، یہِ چھُنہٕ یتھ پکہٕ۔",
    ]), ("قسطہٕ، معٲفی تہٕ اپیل", [
        "زیادٕ وقت یا قسطہٕ: آخری تٲریخہِ برونٛہہ اسیسنگ آفیسر (Assessing Officer) سُنٛد درخواست دِیِو (سیکشن 411(5))۔ پتہٕ اگر کانٛہہ قسط روٗز، باقی پوٚرٕ رقم چھےٚ تمہِ دۄہہ پؠٹھٕ ڈیفالٹس منٛز (سیکشن 411(11))۔",
        "سوٗد معٲفی: ترٛینَوے شرطہٕ آسن تیٚلہِ ہیٚکہِ درخواستِ پؠٹھ سوٗد کم یا معاف گٔژِھتھ: بَرنس منٛز حقیقی مُشکِل، دیر تُہٕنٛدِ اختیارٕ نیٚبر، تہٕ توٚہۍ کوٚر اسیسمنٹ تہٕ وصوٗلی منٛز تعاوُن (سیکشن 411(7))۔ درخواست مِلنہٕ کِس رٮ۪تس ختم گژھنہٕ پؠٹھٕ 12 رٮ۪تن اَندر حُکم (سیکشن 411(8))۔",
        "اگر اپیل کٔرمٕژ چھےٚ: اپیل التوا منٛز آسنہٕ وِزِ ہیٚکہِ اسیسنگ آفیسر تنازعہٕ وٲلِس رقمہِ پؠٹھ توٚہۍ ڈیفالٹر نہٕ مٲنِتھ (سیکشن 411(12))؛ امہِ سٟتۍ چھےٚ وصوٗلی رُکان، سوٗد نہٕ۔ اپیلہِ منٛز ڈیمانڈ کم گٔیہِ، سوٗد تہِ چھُ کم گژھان تہٕ زیادٕ بوٚرمُت واپس یِوان (سیکشن 411(6))۔ سیکشن 439 کِس جُرمانہٕ کِس ڈیمانڈس پؠٹھ اپیلہِ ہٕنٛدِس حُکمٕچ تٲریخ تام سوٗد نہٕ (سیکشن 411(3)(b)، فنانس ایکٹ، 2026)۔",
        "1 اپریل 2026 برونٛہہ مِلمُت نوٹس چھُ 1961 کِس ایکٹس (سیکشن 220) تحت یِوان؛ تمیُک حساب چھُنہٕ یتھ۔",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "ژھۄپمٕتۍ کیلنڈر رٮ۪تھ",
    "months from the start date": "شروٗعٲتی تٲریخہِ پؠٹھٕ رٮ۪تھ",
    "calendar months": "کیلنڈر رٮ۪تھ",
    "months counted from the start date": "شروٗعٲتی تٲریخہِ پؠٹھٕ گٔنٛزرمٕتۍ رٮ۪تھ",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "رٮ۪تُک حصہٕ گٔنٛزرِو",
    "Each calendar month touched":
        "پرٛتھ ژھۄپمُت کیلنڈر رٮ۪تھ",
    "Months from the start date":
        "شروٗعٲتی تٲریخہِ پؠٹھٕ رٮ۪تھ",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ایکٹ چھُ وَنان “every month or part of a month” مگر یہِ نہٕ زِ کُس قسمُک رٮ۪تھ۔ کیلنڈر رٮ۪تھ چھِ برابر یا زیادٕ دِوان۔",
    "The notice of demand":
        "ڈیمانڈ نوٹس",
    "Amount in the notice":
        "نوٹسٕچ رقم",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ڈیمانڈ نوٹسس منٛز مَنٛگنہٕ آمُت ٹیکس، سوٗد یا جُرمانہٕ",
    "Date the notice was served on you":
        "نوٹس تُہیٚ مِلنٕچ تٲریخ",
    "The day you received it, not the date printed on it":
        "یَتھ دۄہہ مۄل، تتھ پؠٹھ چھاپنہٕ آمٕژ تٲریخ نہٕ",
    "Days allowed to pay":
        "بَرنہٕ خٲطرٕ دِنہٕ آمٕتۍ دۄہ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"خٲلی: {_N}۔ کم مدت صرف تیٚلہِ درج کٔرِو ییٚلہِ نوٹسس منٛز دِنہٕ آمٕژ آسہِ",
    "What you have paid":
        "توٚہۍ کیاہ بوٚر",
    "Paid on":
        "بَرنٕچ تٲریخ",
    "Blank if nothing is paid yet":
        "اگر وُنہِ کینٛہہ بوٚرمُت چھُنہٕ، خٲلی تھٲوِو",
    "Blank if nothing more was paid":
        "اگر بیٚیہِ کینٛہہ بوٚرمُت چھُنہٕ، خٲلی تھٲوِو",
    "Work out interest up to":
        "یَتھ تٲریخہِ تام سوٗد کَڈِو",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "باقی رقمہِ خٲطرٕ: یَتھ دۄہہ بَرنُک ارادٕ چھُ۔ خٲلی: از",
    "Appeal, and counting months":
        "اپیل، تہٕ رٮ۪تھ کِتھہٕ پٲٹھۍ گٔنٛزرُن",
    "Have you filed an appeal against this demand?":
        "کیاہ توٚہۍ کٔرمٕژ چھےٚ یَتھ ڈیمانڈِ خلاف اپیل؟",
    "Interest on this demand":
        "یَتھ ڈیمانڈِ پؠٹھ سوٗد",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "سوٗد وُچھنہٕ خٲطرٕ نوٹسٕچ رقم تہٕ تمہِ مِلنٕچ تٲریخ درج کٔرِو۔",
    "Understand the notice":
        "نوٹس سمجِھو",
    "Check a 143(1) intimation":
        "143(1) ہٕنٛز اطلاع جانٛچِو",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "شرحہٕ آیہٕ نہٕ لوڈ۔ صفحہٕ دوبارٕ لوڈ کٔرِو۔",
    "Enter the amount in the notice and the date it was served on you.":
        "نوٹسٕچ رقم تہٕ تُہیٚ مِلنٕچ تٲریخ درج کٔرِو۔",
    "The amount can’t be below zero.":
        "رقم ہیٚکہِ نہٕ صِفرٕ کھوتہٕ کم آسِتھ۔",
    "A payment can’t be below zero.":
        "اداییگی ہیٚکہِ نہٕ صِفرٕ کھوتہٕ کم آسِتھ۔",
    "Each payment needs both an amount and the date it was paid.":
        "پرٛتھ اداییگی ہٕنٛز رقم تہٕ بَرنٕچ تٲریخ، دۄنوَے چھےٚ ضروٗری۔",
    "A payment can’t be dated before the notice was served.":
        "اداییگی ہٕنٛز تٲریخ ہیٚکہِ نہٕ نوٹس مِلنہٕ برونٛہہ آسِتھ۔",
    "The payments add up to more than the amount in the notice.":
        "اداییگین ہُنٛد جوڑ چھُ نوٹسٕچِ رقمہِ کھوتہٕ زیادٕ۔",
    "The date to work out interest up to can’t be before the notice was served.":
        "یَتھ تٲریخہِ تام سوٗد کَڈُن چھُ، سۄ ہیٚکہِ نہٕ نوٹس مِلنہٕ برونٛہہ آسِتھ۔",
    "As you entered":
        "یِتھہٕ پٲٹھۍ توٚہۍ درج کوٚر",
    "Last date to pay, section 411(1)":
        "بَرنٕچ آخری تٲریخ، سیکشن 411(1)",
    "Paid by the last date: no interest":
        "آخری تٲریخ تام بوٚر: سوٗد نہٕ",
    "Interest in all, section 411(3)":
        "کُل سوٗد، سیکشن 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>اپیل کٔرمٕژ۔</b> اپیل التوا منٛز آسنہٕ وِزِ ہیٚکہِ اسیسنگ آفیسر تنازعہٕ وٲلِس رقمہِ پؠٹھ توٚہۍ ڈیفالٹر نہٕ مٲنِتھ (سیکشن 411(12))۔ امہِ سٟتۍ چھےٚ وصوٗلی رُکان، مگر سوٗد چھُنہٕ رُکان۔ اپیلہِ منٛز ڈیمانڈ کم گٔیہِ، سوٗد تہِ گژھہِ کم تہٕ زیادٕ بوٚرمُت یِیہِ واپس (سیکشن 411(6))۔",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "اگر یہِ ڈیمانڈ سیکشن 439 کِس جُرمانس ہٕنٛز چھےٚ، اپیلہِ ہٕنٛدِس حُکمٕچ تٲریخ تام چھُنہٕ کانٛہہ سوٗد لگان (سیکشن 411(3)(b))۔",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>معٲفی۔</b> اگر یہِ سوٗد بَرنس منٛز حقیقی مُشکِل چھےٚ، دیر تُہٕنٛدِ اختیارٕ نیٚبر اوس، تہٕ توٚہۍ کوٚر اسیسمنٹ تہٕ وصوٗلی منٛز تعاوُن، توٚہۍ ہیٚکِو امیُک کم یا معاف کرنُک درخواست دِتھ (سیکشن 411(7))۔",
    "No interest on these dates.":
        "یِمن تٲریخن پؠٹھ سوٗد نہٕ۔",
    "No interest <em>on these dates</em>":
        "<em>یِمن تٲریخن پؠٹھ</em> سوٗد نہٕ",
    "No interest on these dates": "یِمن تٲریخن پؠٹھ سوٗد نہٕ",
    "Last date to pay":
        "بَرنٕچ آخری تٲریخ",
    "Interest starts":
        "سوٗد شروٗع",
    "Paid":
        "بوٚرمُت",
    "Still unpaid":
        "وُنہِ باقی",
    "Interest":
        "سوٗد",
    "Total with the unpaid amount":
        "باقی رقمہِ سان کُل",
    "Step":
        "قدم",
    "How":
        "کِتھہٕ پٲٹھۍ",
    "Amount":
        "رقم",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "اداییگی $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "سوٗد: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "بَرنٕچ آخری تٲریخ: $1۔ رٮ۪تھ گٔنٛزرنہٕ آمٕتۍ: $2۔"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "یہِ چھُ انکم ٹیکس ایکٹ، 2025 تحت $1 پؠٹھٕ مِلمٕتِس نوٹسس خٲطرٕ۔ برونٛہِمِس نوٹسس پؠٹھ چھُ تمہِ تٲریخہِ برونٛہِمِس وقتس خٲطرٕ 1961 ہُنٛد ایکٹ (سیکشن 220) لاگوٗ۔"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "بَرنہٕ خٲطرٕ دِنہٕ آمٕتۍ دۄہ ہیٚکن نہٕ $1 کھوتہٕ زیادٕ آسِتھ (سیکشن 411(1))۔"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 پؠٹھٕ $1 دۄہ، یَتھ دۄہہ نوٹس مۄل"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 بوٚر $1"),
    (r"^Still unpaid: " + A + r"$",
     "وُنہِ باقی: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 آخری تٲریخ گٔیہِ نہٕ پار: سوٗد نہٕ"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 پؠٹھٕ $2 تام: $3 ($4)۔ $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>گٔنٛزرنُک بیٚیہِ طریقہٕ۔</b> $1 سٟتۍ چھُ سوٗد $3 بجاے $2 بنان۔ ایکٹ چھُنہٕ وَنان زِ کُس رٮ۪تھ مُراد چھُ۔"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "سوٗد کَڈنہٕ برونٛہہ آیہٕ پرٛتھ رقم $1 کِس گُنس تام بۄن کرنہٕ (رول 269(c))۔"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>زیادٕ وقت یا قسطہٕ گژھن؟</b> $1 برونٛہہ اسیسنگ آفیسر (Assessing Officer) سُنٛد درخواست دِیِو (سیکشن 411(5))۔"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>آخری تٲریخ گٔیہِ پار۔</b> باقی رقمہِ پؠٹھ چھُ پرٛتھ رٮ۪تس $1 سوٗد چلان، تہٕ توٚہۍ چھِو ڈیفالٹر (in default) مانٕنہٕ یِوان (سیکشن 411(10))۔"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ٹیکس ڈیمانڈ پؠٹھ سوٗد: $2 کِس نوٹسس پؠٹھ $1، بَرنٕچ آخری تٲریخ $3۔ TaxBachat پؠٹھ حساب کوٚرمُت؛ مشورٕ نہٕ۔"),
]
