"""Urdu page ur/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="ٹیکس ڈیمانڈ پر سود",
    title="ٹیکس ڈیمانڈ سود کیلکولیٹر (دفعہ 411)، اردو میں" + " | " + C.SITE_NAME,
    desc=f"ڈیمانڈ نوٹس ملا؟ ادائیگی کی {_N} دن کی آخری تاریخ، اس کے بعد ماہانہ {_R} سود، اور قسطیں یا سود کی معافی کب مانگیں، دیکھیں۔",
    blurb=f"ڈیمانڈ نوٹس کی آخری تاریخ، اس کے بعد ماہانہ {_R} سود، اور قسطوں اور معافی کے راستے۔",
    h1="ٹیکس ڈیمانڈ سود کیلکولیٹر",
    lede="انکم ٹیکس محکمے سے ڈیمانڈ نوٹس (notice of demand) ملا ہو تو۔ رقم، نوٹس ملنے کی تاریخ اور جو ادا کیا ہے وہ درج کریں۔ ادائیگی کی آخری تاریخ، اس کے بعد ہر مہینے کا سود، اور قسطیں، زیادہ وقت یا سود کی معافی کب مانگ سکتے ہیں، دیکھیں۔",
    small="1 اپریل 2026 سے ملے ڈیمانڈ نوٹس کے لیے، انکم ٹیکس ایکٹ، 2025 کے تحت۔ ہر ادائیگی نوٹس کی رقم سے گھٹتی ہے، پہلی والی پہلے۔ یہ ایک ورک شیٹ (worksheet) ہے: ادا کرنے والی رقم ای فائلنگ پورٹل پر دکھائی گئی ڈیمانڈ ہے۔" + " " + SHORT,
    secs=[("ایکٹ کیا کہتا ہے", [
        f"نوٹس ملنے کے دن سے {_N} دن کے اندر ادا کریں، یا نوٹس میں لکھی کم مدت میں (دفعہ 411(1)، پرانی 220(1))۔",
        f"اس کے بعد آخری تاریخ کے اگلے دن سے ادائیگی کے دن تک، ہر مہینے یا مہینے کے حصے کا {_R} سادہ سود (دفعہ 411(3)، پرانی 220(2))۔ مہینے کا حصہ پورا مہینہ گنا جاتا ہے (قاعدہ 269(b))، اور رقم {_RS} کے گنا تک نیچے کی جاتی ہے (قاعدہ 269(c))۔",
        "کون سا مہینہ، یہ ایکٹ کا متن طے نہیں کرتا: یہ صفحہ مدت کے شروع سے مہینے گنتا ہے، جب تک آپ کیلنڈر مہینے نہ چنیں، اور دوسرے طریقے کا نتیجہ بھی دکھاتا ہے۔ ہر ادائیگی نوٹس کی رقم سے گھٹتی ہے، پہلی والی پہلے؛ محکمہ ادائیگی کو ٹیکس اور سود میں کیسے بانٹتا ہے، یہ یہاں پکا نہیں۔",
    ]), ("قسطیں، معافی اور اپیل", [
        "زیادہ وقت یا قسطیں: آخری تاریخ سے پہلے اسیسنگ آفیسر (Assessing Officer) کو درخواست دیں (دفعہ 411(5))۔ پھر کوئی قسط چھوٹی تو باقی پوری رقم اسی دن سے ڈیفالٹ میں (دفعہ 411(11))۔",
        "سود کی معافی: تینوں شرطیں ہوں تو درخواست پر سود گھٹایا یا معاف کیا جا سکتا ہے: ادائیگی سے حقیقی مشکل، تاخیر آپ کے بس سے باہر، اور آپ نے اسیسمنٹ اور وصولی میں تعاون کیا (دفعہ 411(7))۔ درخواست ملنے کے مہینے کے آخر سے 12 مہینے کے اندر حکم (دفعہ 411(8))۔",
        "اپیل کی ہو تو: اپیل زیر التوا ہونے تک متنازع رقم پر اسیسنگ آفیسر آپ کو ڈیفالٹر نہ ماننے کا فیصلہ کر سکتا ہے (دفعہ 411(12))؛ اس سے وصولی رکتی ہے، سود نہیں۔ اپیل میں ڈیمانڈ گھٹی تو سود بھی گھٹتا ہے اور زیادہ ادا کیا واپس ملتا ہے (دفعہ 411(6))۔ دفعہ 439 کے جرمانے کی ڈیمانڈ پر اپیل کے حکم کی تاریخ تک سود نہیں (دفعہ 411(3)(b)، فنانس ایکٹ، 2026)۔",
        "1 اپریل 2026 سے پہلے ملا نوٹس 1961 کے ایکٹ (دفعہ 220) کے تحت آتا ہے؛ اس کا حساب یہاں نہیں۔",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "چھوئے گئے کیلنڈر مہینے",
    "months from the start date": "شروع کی تاریخ سے گنے مہینے",
    "calendar months": "کیلنڈر مہینوں",
    "months counted from the start date": "شروع کی تاریخ سے گنے مہینوں",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "مہینے کے حصے کو کیسے گنیں",
    "Each calendar month touched":
        "چھوا گیا ہر کیلنڈر مہینہ",
    "Months from the start date":
        "شروع کی تاریخ سے مہینے",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ایکٹ “every month or part of a month” کہتا ہے، لیکن یہ نہیں کہ کون سا مہینہ۔ کیلنڈر مہینوں سے اتنا ہی یا زیادہ بنتا ہے۔",
    "The notice of demand":
        "ڈیمانڈ نوٹس",
    "Amount in the notice":
        "نوٹس کی رقم",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "ڈیمانڈ نوٹس میں مانگا گیا ٹیکس، سود یا جرمانہ",
    "Date the notice was served on you":
        "نوٹس آپ کو ملنے کی تاریخ",
    "The day you received it, not the date printed on it":
        "جس دن آپ کو ملا، اس پر چھپی تاریخ نہیں",
    "Days allowed to pay":
        "ادائیگی کے لیے دیے گئے دن",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"خالی چھوڑیں تو {_N}۔ کم مدت تبھی درج کریں جب نوٹس میں دی گئی ہو",
    "What you have paid":
        "آپ نے کیا ادا کیا",
    "Paid on":
        "ادائیگی کی تاریخ",
    "Blank if nothing is paid yet":
        "ابھی کچھ ادا نہیں کیا تو خالی چھوڑیں",
    "Blank if nothing more was paid":
        "مزید کچھ ادا نہیں کیا تو خالی چھوڑیں",
    "Work out interest up to":
        "اس تاریخ تک سود نکالیں",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "باقی رقم کے لیے: جس دن ادا کرنے کا ارادہ ہے۔ خالی چھوڑیں تو آج",
    "Appeal, and counting months":
        "اپیل، اور مہینے کیسے گنیں",
    "Have you filed an appeal against this demand?":
        "کیا آپ نے اس ڈیمانڈ کے خلاف اپیل کی ہے؟",
    "Interest on this demand":
        "اس ڈیمانڈ پر سود",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "سود دیکھنے کے لیے نوٹس کی رقم اور اس کے ملنے کی تاریخ درج کریں۔",
    "Understand the notice":
        "نوٹس کو سمجھیں",
    "Check a 143(1) intimation":
        "143(1) کی اطلاع جانچیں",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "شرحیں لوڈ نہیں ہوئیں۔ صفحہ دوبارہ کھولیں۔",
    "Enter the amount in the notice and the date it was served on you.":
        "نوٹس کی رقم اور اس کے آپ کو ملنے کی تاریخ درج کریں۔",
    "The amount can’t be below zero.":
        "رقم صفر سے کم نہیں ہو سکتی۔",
    "A payment can’t be below zero.":
        "ادائیگی صفر سے کم نہیں ہو سکتی۔",
    "Each payment needs both an amount and the date it was paid.":
        "ہر ادائیگی کی رقم اور ادائیگی کی تاریخ، دونوں چاہئیں۔",
    "A payment can’t be dated before the notice was served.":
        "ادائیگی کی تاریخ نوٹس ملنے سے پہلے کی نہیں ہو سکتی۔",
    "The payments add up to more than the amount in the notice.":
        "ادائیگیوں کا جوڑ نوٹس کی رقم سے زیادہ ہے۔",
    "The date to work out interest up to can’t be before the notice was served.":
        "جس تاریخ تک سود نکالنا ہے، وہ نوٹس ملنے سے پہلے کی نہیں ہو سکتی۔",
    "As you entered":
        "جیسا آپ نے درج کیا",
    "Last date to pay, section 411(1)":
        "ادائیگی کی آخری تاریخ، دفعہ 411(1)",
    "Paid by the last date: no interest":
        "آخری تاریخ تک ادا کیا: کوئی سود نہیں",
    "Interest in all, section 411(3)":
        "کل سود، دفعہ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>اپیل کی ہے۔</b> اپیل زیر التوا ہونے تک متنازع رقم پر اسیسنگ آفیسر آپ کو ڈیفالٹر نہ ماننے کا فیصلہ کر سکتا ہے (دفعہ 411(12))۔ اس سے وصولی رکتی ہے، مگر سود نہیں رکتا۔ اپیل میں ڈیمانڈ گھٹی تو سود بھی گھٹے گا اور زیادہ ادا کیا واپس ملے گا (دفعہ 411(6))۔",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "یہ ڈیمانڈ دفعہ 439 کے جرمانے کی ہے تو اپیل کے حکم کی تاریخ تک کوئی سود نہیں لگتا (دفعہ 411(3)(b))۔",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>معافی۔</b> یہ سود ادا کرنے سے حقیقی مشکل ہو، تاخیر آپ کے بس سے باہر رہی ہو، اور آپ نے اسیسمنٹ اور وصولی میں تعاون کیا ہو، تو اسے گھٹانے یا معاف کرنے کی درخواست دے سکتے ہیں (دفعہ 411(7))۔",
    "No interest on these dates.":
        "ان تاریخوں پر کوئی سود نہیں۔",
    "No interest <em>on these dates</em>":
        "<em>ان تاریخوں پر</em> کوئی سود نہیں",
    "No interest on these dates": "ان تاریخوں پر کوئی سود نہیں",
    "Last date to pay":
        "ادائیگی کی آخری تاریخ",
    "Interest starts":
        "سود شروع",
    "Paid":
        "ادا کیا گیا",
    "Still unpaid":
        "ابھی باقی",
    "Interest":
        "سود",
    "Total with the unpaid amount":
        "باقی رقم سمیت کل",
    "Step":
        "قدم",
    "How":
        "کیسے",
    "Amount":
        "رقم",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ادائیگی $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "سود: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ادائیگی کی آخری تاریخ: $1۔ مہینے گننے کا طریقہ: $2۔"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "یہ انکم ٹیکس ایکٹ، 2025 کے تحت $1 سے ملے نوٹس کے لیے ہے۔ پہلے کے نوٹس پر اس تاریخ سے پہلے کے وقت کے لیے 1961 کا ایکٹ (دفعہ 220) لاگو ہے۔"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ادائیگی کے لیے دیے گئے دن $1 سے زیادہ نہیں ہو سکتے (دفعہ 411(1))۔"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 سے $1 دن، جس دن نوٹس ملا"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 کو $1 ادا کیے"),
    (r"^Still unpaid: " + A + r"$",
     "ابھی باقی: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 کو آخری تاریخ نہیں گزری: کوئی سود نہیں"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 سے $2 تک: $3 ($4)۔ $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>گننے کا دوسرا طریقہ۔</b> $1 سے سود $3 کی جگہ $2 بنتا ہے۔ ایکٹ یہ نہیں بتاتا کہ کون سا مہینہ مراد ہے۔"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "سود نکالنے سے پہلے ہر رقم $1 کے گنا تک نیچے کی گئی (قاعدہ 269(c))۔"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>زیادہ وقت یا قسطیں چاہئیں؟</b> $1 سے پہلے اسیسنگ آفیسر (Assessing Officer) کو درخواست دیں (دفعہ 411(5))۔"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>آخری تاریخ گزر گئی۔</b> باقی رقم پر ہر مہینے $1 سود چلتا ہے، اور آپ کو ڈیفالٹر (in default) مانا جاتا ہے (دفعہ 411(10))۔"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ٹیکس ڈیمانڈ پر سود: $2 کے نوٹس پر $1، ادائیگی کی آخری تاریخ $3۔ TaxBachat پر نکالا گیا؛ مشورہ نہیں۔"),
]
