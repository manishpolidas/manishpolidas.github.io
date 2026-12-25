"""Urdu page hi/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.ur.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", "لاکھ")   # ₹1.25 لاکھ
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name="SWP ٹیکس کیلکولیٹر",
    title=f"SWP ٹیکس کیلکولیٹر: فنڈ سے ہر مہینے کی نکاسی پر ٹیکس | {C.SITE_NAME}",
    desc="میوچل فنڈ سے ہر مہینے کی نکاسی (SWP) میں صرف منافع پر ٹیکس لگتا ہے۔ ہر سال کا منافع، ٹیکس اور ہاتھ میں بچا پیسہ "
         "دیکھیں، FD سے موازنے کے ساتھ۔",
    blurb="SWP کی ہر نکاسی میں منافع، قلیل مدتی یا طویل مدتی، ٹیکس اور ہر سال ہاتھ میں بچا پیسہ، FD سے موازنے کے ساتھ۔",
    h1="SWP ٹیکس کیلکولیٹر",
    lede="سسٹمیٹک وِدڈرال پلان (SWP) میں پوری نکاسی پر نہیں، صرف اس کے اندر کے منافع پر ٹیکس لگتا ہے۔ لگائی رقم، ہر مہینے کی "
         "نکاسی اور ایک اندازاً ریٹرن درج کریں، اور سال بہ سال منافع، ٹیکس اور ہاتھ میں آیا پیسہ دیکھیں، پلان ختم ہونے یا پیسہ ختم "
         "ہونے تک۔",
    small=f"ریٹرن آپ کا اندازہ ہے۔ اصل فنڈ کا NAV ہر دن بدلتا ہے، اس لیے ہر نکاسی کا منافع اور ٹیکس مختلف ہوگا۔ {Y} کے بعد کے سال "
          f"{Y} کی شرحوں پر گنے گئے ہیں، اور آپ کی دیگر آمدنی ہر سال ایک جیسی مانی گئی ہے۔ ایگزٹ لوڈ اور STT شامل نہیں ہیں۔ " + SHORT,
    secs=[("SWP پر ٹیکس کیسے لگتا ہے", [
        "ہر نکاسی ایک فروخت (redemption) ہے: آپ کو پیسہ دینے کے لیے فنڈ اس دن کے NAV پر ضروری یونٹ بیچتا ہے۔ یونٹ × NAV "
        "= آپ کو ملی رقم۔",
        "سب سے پرانے یونٹ پہلے بکتے ہیں، یعنی جو پہلے خریدا، وہ پہلے بکا (انکم ٹیکس ایکٹ، 2025 کی دفعہ 67(7)(c))۔ SIP میں ہر "
        "قسط ایک الگ کھیپ ہے۔",
        "ہر نکاسی میں بکے یونٹوں کی لاگت آپ کا اپنا پیسہ ہے جو لوٹ رہا ہے؛ اس پر ٹیکس نہیں۔ صرف باقی حصہ کیپیٹل گین "
        "(capital gain) ہے۔",
        "ایکویٹی پر مبنی فنڈ: 12 مہینے سے زیادہ رکھے یونٹ طویل مدتی۔ دیگر ہائبرڈ فنڈ: 24 مہینے سے زیادہ۔ 1 اپریل 2023 "
        "سے خریدے ڈیٹ فنڈ یونٹ: کتنے بھی وقت رکھیں، قلیل مدتی (دفعہ 76)۔",
        f"سال کے سارے منافع جوڑ کر آپ کی دیگر آمدنی کے اوپر ٹیکس لگتا ہے: ایکویٹی فنڈ پر قلیل مدتی منافع {_ST}، طویل مدتی منافع سال میں "
        f"{_EX} سے اوپر {_LT}؛ دیگر ہائبرڈ فنڈ پر آپ کی سلیب کی شرح یا {_LT}؛ ڈیٹ فنڈ پر آپ کی سلیب کی شرح۔"]),
          ("SWP پر ٹیکس کم کیوں لگ سکتا ہے", [
        "شروع کی نکاسیوں میں زیادہ تر آپ کا اپنا پیسہ ہوتا ہے: یونٹ کم بڑھے ہوں تو ہر نکاسی کا بڑا حصہ بکے یونٹوں کی "
        "لاگت ہے، جس پر ٹیکس نہیں۔",
        f"{_EX} کی حد سال بھر کی ہے: ایکویٹی فنڈز اور لسٹڈ شیئرز پر طویل مدتی منافع، ملا کر، سال میں {_EX} تک ٹیکس سے مستثنیٰ ہیں۔ "
        "12 نکاسیوں میں بٹ کر ایک چھوٹا SWP اس کے اندر رہ سکتا ہے۔",
        "FD کا پورا سود ہر سال آپ کی سلیب کی شرح پر قابلِ ٹیکس ہے، آپ نکالیں یا نہیں۔ SWP میں صرف نکالی گئی رقم کے منافع پر ٹیکس لگتا ہے۔",
        f"ایکویٹی فنڈ کے پہلے 12 مہینے مہنگے ہیں: 12 مہینے یا کم رکھے یونٹوں کے منافع پر {_ST} ٹیکس۔ سرمایہ کاری کے 12 مہینے بعد SWP شروع کرنے "
        "سے یہ بچتا ہے۔"]),
          ("اس میں کیا شامل نہیں", [
        "اصل NAV ہر دن بدلتا ہے؛ یہاں ریٹرن آپ کا اندازہ ہے اور ہر سال ایک جیسا۔",
        f"{Y} کے بعد کے ٹیکس قواعد ابھی معلوم نہیں؛ بعد کے سال {Y} کی سلیب اور شرحوں پر گنے گئے ہیں۔",
        "ایگزٹ لوڈ، STT اور اسٹامپ ڈیوٹی، اور پچھلے سالوں سے آگے لایا گیا نقصان۔",
        "1 فروری 2018 سے پہلے خریدے یونٹ (31 جنوری 2018 کی مالیت کا قاعدہ)، اور 1 اپریل 2023 سے پہلے خریدے، طویل مدت تک رکھے "
        "ڈیٹ یونٹ: ان کے لیے انگریزی صفحے کا میوچل فنڈ ٹیکس کیلکولیٹر دیکھیں۔",
        "TDS: مقیم شخص کی فروخت پر فنڈ ہاؤس ٹیکس نہیں کاٹتا؛ غیر مقیم (non-resident) کی فروخت پر ذریعے پر ٹیکس کٹتا ہے۔"])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        " FD: سود ہر مہینے آپ کی درج کی ہوئی شرح پر جڑتا ہے اور ہر سال آپ کی سلیب کی شرح پر قابلِ ٹیکس ہے؛ TDS شامل نہیں۔",
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": "آپ کی سرمایہ کاری", "Amount you invested": "آپ نے کتنا لگایا",
    "The total you put in, in rupees": "آپ کی لگائی کل رقم، روپوں میں",
    "How you put it in": "کیسے لگایا", "All at once": "ایک ساتھ", "Monthly SIP": "ہر مہینے SIP",
    "A SIP splits the amount into equal monthly instalments": "SIP میں رقم ہر مہینے کی برابر قسطوں میں بٹتی ہے",
    "Invested on": "سرمایہ کاری کی تاریخ", "For a SIP, the date of the first instalment": "SIP کے لیے، پہلی قسط کی تاریخ",
    "SIP instalments": "SIP کی قسطیں", "Only for a SIP: how many months it ran (1 to 120)": "صرف SIP کے لیے: کتنے مہینے چلی (1 سے 120)",
    "Type of fund": "فنڈ کی قسم",
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        "فنڈ کی فیکٹ شیٹ دیکھیں: قانون فنڈ کے نام سے نہیں، اس میں رکھی چیزوں سے چلتا ہے",
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        "ایکویٹی پر مبنی فنڈ: 65% یا زیادہ بھارتی شیئرز میں (ایکویٹی، انڈیکس، ایگریسو ہائبرڈ)",
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        "ڈیٹ فنڈ: 65% سے زیادہ ڈیٹ اور منی مارکیٹ میں (مخصوص میوچل فنڈ، specified mutual fund)",
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        "دیگر ہائبرڈ: 65% سے کم بھارتی شیئرز میں اور 65% سے زیادہ ڈیٹ میں نہیں",
    "The withdrawals": "نکاسیاں", "First withdrawal on": "پہلی نکاسی کی تاریخ",
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        "اس کے بعد ہر مہینے اسی دن نکاسی ہوتی ہے۔ خالی چھوڑیں تو اگلے مہینے کی 1 تاریخ۔",
    "Monthly withdrawal": "ہر مہینے کی نکاسی", "₹ taken out each month": "ہر مہینے نکالے گئے ₹",
    "For how many years": "کتنے سال تک", "Up to 40": "40 تک",
    "Assumed return a year, %": "اندازاً سالانہ ریٹرن، %",
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        "یہ اندازہ ہے، پیش گوئی نہیں: فنڈ کی مالیت گھٹتی بڑھتی ہے۔ 0 چل سکتا ہے؛ 50 سے اوپر 50 ہی مانا جاتا ہے۔",
    "Compare with a fixed deposit": "فکسڈ ڈپازٹ (FD) سے موازنہ کریں", "FD interest rate, % a year": "FD کی سود کی شرح، % سالانہ",
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        "پہلی نکاسی کی تاریخ پر فنڈ کی مالیت FD میں، ہر مہینے اتنی ہی نکاسی کے ساتھ",
    "Your SWP, year by year": "آپ کا SWP، سال بہ سال",
    "Tax on a one-off redemption": "ایک بار کی فروخت (redemption) پر ٹیکس",
    "FD, debt fund or arbitrage fund after tax": "ٹیکس کے بعد FD، ڈیٹ فنڈ یا آربٹراج فنڈ",
    "Advance tax on the gains": "منافع پر پیشگی ٹیکس",
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": "لگائی گئی رقم درج کریں۔",
    "Add the date you invested (for a SIP, the first instalment).": "سرمایہ کاری کی تاریخ درج کریں (SIP کے لیے، پہلی قسط کی)۔",
    "Enter the monthly withdrawal.": "ہر مہینے کی نکاسی درج کریں۔",
    "Enter for how many years you will withdraw.": "کتنے سال تک نکاسی کریں گے، یہ درج کریں۔",
    "Enter how many monthly SIP instalments you made.": "SIP کی کتنی ماہانہ قسطیں بھریں، یہ درج کریں۔",
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        "1 فروری 2018 سے پہلے کی خریداری یہاں شامل نہیں: ان پر 31 جنوری 2018 کی مالیت کا قاعدہ لگتا ہے۔ ان یونٹوں کے لیے میوچل فنڈ "
        "ٹیکس کیلکولیٹر استعمال کریں۔",
    "The first withdrawal must come after the date you invested.": "پہلی نکاسی سرمایہ کاری کی تاریخ کے بعد ہونی چاہیے۔",
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        "پہلی نکاسی 23 جولائی 2024 سے پہلے ہے، جب کیپیٹل گین کی آج کی شرحیں شروع ہوئیں۔ یہ کیلکولیٹر اس تاریخ سے کی گئی نکاسی کے لیے ہے۔",
    "<em>No tax</em> on these withdrawals": "ان نکاسیوں پر <em>کوئی ٹیکس نہیں</em>",
    "No tax on these withdrawals": "ان نکاسیوں پر کوئی ٹیکس نہیں",
    "SWP from the fund: tax": "فنڈ سے SWP: ٹیکس", "Taken out": "نکالا", "Left at the end": "آخر میں بچا",
    "Tax on interest": "سود پر ٹیکس",
    "Withdrawals made": "کتنی بار نکاسی ہوئی", "Total withdrawn": "کل نکاسی", "Of which your money back": "اس میں آپ کا اپنا پیسہ واپس",
    "Of which gain": "اس میں منافع", "Short-term gains, all years": "قلیل مدتی منافع، تمام سال", "Long-term gains, all years": "طویل مدتی منافع، تمام سال",
    "Tax, all years": "ٹیکس، تمام سال", "In hand after tax": "ٹیکس کے بعد ہاتھ میں", "Left in the fund at the end": "آخر میں فنڈ میں بچا",
    "Withdrawn": "نکالا", "Your money back": "آپ کا پیسہ واپس", "Short-term gain": "قلیل مدتی منافع", "Long-term gain": "طویل مدتی منافع",
    "FD: tax on interest": "FD: سود پر ٹیکس",
    "NAV path": "NAV کی چال", "Units bought": "خریدے گئے یونٹ", "Value on the first withdrawal date": "پہلی نکاسی کی تاریخ پر مالیت",
    "Withdrawals": "نکاسی", "Less your money back": "منہا: آپ کا پیسہ واپس", "What the units sold cost": "بکے یونٹوں کی لاگت",
    "Gains": "منافع",
    "Extra tax on these gains on top of your other income, cess included": "آپ کی دیگر آمدنی کے اوپر ان منافعوں پر اضافی ٹیکس، سیس (cess) سمیت",
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        "0% ریٹرن پر کوئی منافع نہیں: ہر نکاسی آپ کا اپنا پیسہ ہے جو لوٹ رہا ہے، اس لیے کوئی ٹیکس نہیں۔",
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        "<b>1 اپریل 2023 سے خریدے ڈیٹ فنڈ یونٹوں</b> پر، کتنے بھی وقت رکھیں، آپ کی سلیب کی شرح سے ٹیکس لگتا ہے (انکم ٹیکس ایکٹ، 2025 کی دفعہ 76)۔",
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", "TaxBachat سے: $1"),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", "آپ کی نکاسی پر ٹیکس: $1$2$3"),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     "آپ $2 بار میں کل $1 نکالتے ہیں؛ اس میں $3 آپ کا اپنا پیسہ واپس ہے اور $4 منافع ہے۔"),
    (r"^The tax is " + RATE + r" of what you take out\.$", "ٹیکس آپ کی نکالی گئی رقم کا $1 ہے۔"),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", "$1 کی نکاسی کے ساتھ پیسہ ختم ہو جاتا ہے۔"),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     "$1 کی آخری نکاسی کے بعد فنڈ میں تقریباً $2 بچتا ہے۔"),
    (r"^" + _Y2 + r" \(1 month\)$", "$1 (1 مہینہ)"),
    (r"^" + _Y2 + r" \((\d+) months\)$", "$1 ($2 مہینے)"),
    (r"^FD at " + RATE + r": tax$", "$1 پر FD: ٹیکس"),
    (r"^(\d+) \(money runs out\)$", "$1 (پیسہ ختم)"),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     "<b>$1 بار کی نکاسی میں 12 مہینے یا کم رکھے یونٹ بکتے ہیں</b>، جن پر $2 ٹیکس لگتا ہے۔ 12 مہینے سے زیادہ رکھے یونٹ طویل مدتی ہیں۔"),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     "<b>$1 بار کی نکاسی میں 24 مہینے یا کم رکھے یونٹ بکتے ہیں</b>، جن پر آپ کی سلیب کی شرح سے ٹیکس لگتا ہے۔ زیادہ وقت رکھیں تو منافع پر $2 ٹیکس۔"),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     "ایکویٹی فنڈز اور لسٹڈ شیئرز پر طویل مدتی منافع، ملا کر، سال میں $1 تک ٹیکس سے مستثنیٰ ہیں۔ اسی سال بیچے گئے شیئرز یا دیگر فنڈز کے منافع بھی اسی حد میں گنے جاتے ہیں۔"),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     "<b>یہاں FD پر ٹیکس کم ہے۔</b> FD کا سود سلیب کی شرحوں پر قابلِ ٹیکس ہے، جہاں بنیادی چھوٹ اور چھوٹ (rebate؛ دفعہ 156، پہلے 87A) اسے ختم کر سکتی ہیں؛ "
     "نئے نظام میں چھوٹ صرف سلیب کی شرحوں والے ٹیکس تک ہے (دفعہ 156(3))، اس لیے یہ $1 اور $2 والے منافع کے ٹیکس پر نہیں لگتی۔"),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", "نکاسی $1 سال تک گنی گئی ہے، جتنا یہ کیلکولیٹر گنتا ہے۔"),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", "سال میں $1% سے زیادہ ریٹرن حقیقت پسندانہ نہیں؛ $2% لیا گیا ہے۔"),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", "$1 قسطوں تک کی SIP گنی جاتی ہے؛ $2 لی گئی ہیں۔"),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", "پہلی نکاسی کی تاریخ نہیں دی: $1 لی گئی ہے۔"),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", "پہلی نکاسی SIP کی آخری قسط ($1) کے بعد ہونی چاہیے۔"),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     "$2 کو $1 فی یونٹ سے شروع، ہر دن کے حساب سے سال میں $3 بڑھتا ہے"),
    (r"^All on " + _SD + r"$", "سب $1 کو"),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", "$2 کی $1 قسطیں، $3 سے ہر مہینے ایک"),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", "$1 نکاسیاں، ہر ایک $2 تک، سب سے پرانے یونٹ پہلے بکے"),
    (r"^Short-term " + A + r", long-term " + A + r"$", "قلیل مدتی $1، طویل مدتی $2"),
    (r"^Tax for " + _Y2 + r"$", "$1 کا ٹیکس"),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     "$1 کی سلیب اور شرحوں سے۔ آپ کی دیگر آمدنی کے اوپر ان منافعوں پر اضافی ٹیکس، سیس (cess) سمیت"),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     "ریٹرن آپ کا اندازہ ہے: اصل فنڈ کا NAV ہر دن بدلتا ہے، اس لیے منافع اور ٹیکس مختلف ہوں گے۔ $1 کے بعد کے سال $2 کی سلیب اور شرحوں پر گنے گئے ہیں، "
     "اور آپ کی دیگر آمدنی ہر سال ایک جیسی مانی گئی ہے۔$3"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", "میرا SWP: $1 نکالا، 1 ٹیکس سال میں $2 ٹیکس۔"),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", "میرا SWP: $1 نکالا، $3 ٹیکس سالوں میں $2 ٹیکس۔"),
]
