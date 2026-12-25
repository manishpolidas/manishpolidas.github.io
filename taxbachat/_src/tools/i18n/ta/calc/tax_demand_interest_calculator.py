"""Tamil page ta/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="வரிக் கோரிக்கை மீதான வட்டி",
    title="வரிக் கோரிக்கை வட்டி கால்குலேட்டர் (பிரிவு 411), தமிழில்" + " | " + C.SITE_NAME,
    desc=f"கோரிக்கை அறிவிப்பு (demand notice) வந்ததா? செலுத்த {_N} நாள் கடைசித் தேதி, அதன் பிறகு மாதம் {_R} வட்டி, தவணை அல்லது வட்டி தள்ளுபடி எப்போது கேட்பது, பாருங்கள்.",
    blurb=f"கோரிக்கை அறிவிப்பின் கடைசித் தேதி, அதன் பிறகு மாதம் {_R} வட்டி, தவணை மற்றும் தள்ளுபடி வழிகள்.",
    h1="வரிக் கோரிக்கை வட்டி கால்குலேட்டர்",
    lede="வருமான வரித் துறையிடமிருந்து கோரிக்கை அறிவிப்பு (notice of demand) வந்திருந்தால். தொகை, அறிவிப்பு கிடைத்த தேதி, நீங்கள் செலுத்தியது ஆகியவற்றைச் சேர்க்கவும். செலுத்தக் கடைசித் தேதி, அதன் பிறகு ஒவ்வொரு மாத வட்டி, தவணை, கூடுதல் நேரம் அல்லது வட்டி தள்ளுபடி எப்போது கேட்கலாம் என்று பாருங்கள்.",
    small="1 ஏப்ரல் 2026 முதல் கிடைத்த கோரிக்கை அறிவிப்புகளுக்கு, வருமான வரிச் சட்டம், 2025-இன் கீழ். ஒவ்வொரு செலுத்துதலும் அறிவிப்புத் தொகையிலிருந்து கழிக்கப்படும், முந்தையது முதலில். இது ஒரு பணித்தாள் (worksheet): செலுத்த வேண்டியது இ-ஃபைலிங் போர்ட்டலில் காட்டப்படும் கோரிக்கை." + " " + SHORT,
    secs=[("சட்டம் என்ன சொல்கிறது", [
        f"அறிவிப்பு கிடைத்த நாளிலிருந்து {_N} நாட்களுக்குள் செலுத்துங்கள், அல்லது அறிவிப்பில் எழுதிய குறைந்த காலத்துக்குள் (பிரிவு 411(1), பழைய 220(1)).",
        f"அதன் பிறகு கடைசித் தேதிக்கு அடுத்த நாள் முதல் செலுத்திய நாள் வரை, ஒவ்வொரு மாதத்துக்கும் அல்லது மாதத்தின் பகுதிக்கும் {_R} தனி வட்டி (பிரிவு 411(3), பழைய 220(2)). மாதத்தின் பகுதி முழு மாதமாகக் கணக்கிடப்படும் (விதி 269(b)), தொகை {_RS}-இன் மடங்குக்குக் குறைக்கப்படும் (விதி 269(c)).",
        "எந்த மாதம் என்பதைச் சட்ட வாசகம் தீர்மானிக்கவில்லை: இந்தப் பக்கம் காலத்தின் தொடக்கத்திலிருந்து மாதங்களை எண்ணுகிறது, நீங்கள் நாட்காட்டி மாதங்களைத் தேர்ந்தெடுக்காவிட்டால், மற்ற முறையின் முடிவையும் காட்டுகிறது. ஒவ்வொரு செலுத்துதலும் அறிவிப்புத் தொகையிலிருந்து கழிக்கப்படும், முந்தையது முதலில்; துறை செலுத்துதலை வரிக்கும் வட்டிக்கும் எப்படிப் பிரிக்கிறது என்பது இங்கு உறுதியில்லை.",
    ]), ("தவணை, தள்ளுபடி, மேல்முறையீடு", [
        "கூடுதல் நேரம் அல்லது தவணை: கடைசித் தேதிக்கு முன் மதிப்பீட்டு அதிகாரியிடம் (Assessing Officer) விண்ணப்பியுங்கள் (பிரிவு 411(5)). பிறகு ஒரு தவணை தவறினால், மீதமுள்ள முழுத் தொகையும் அன்றிலிருந்தே தவறியதாகும் (பிரிவு 411(11)).",
        "வட்டி தள்ளுபடி: மூன்று நிபந்தனைகளும் இருந்தால் விண்ணப்பத்தின் மீது வட்டி குறைக்கப்படலாம் அல்லது தள்ளுபடி செய்யப்படலாம்: செலுத்துவது உண்மையான சிரமம், தாமதம் உங்கள் கட்டுப்பாட்டுக்கு அப்பாற்பட்டது, நீங்கள் மதிப்பீட்டிலும் வசூலிலும் ஒத்துழைத்தீர்கள் (பிரிவு 411(7)). விண்ணப்பம் கிடைத்த மாத இறுதியிலிருந்து 12 மாதங்களுக்குள் உத்தரவு (பிரிவு 411(8)).",
        "மேல்முறையீடு செய்திருந்தால்: மேல்முறையீடு நிலுவையில் இருக்கும்போது சர்ச்சைக்குரிய தொகைக்கு மதிப்பீட்டு அதிகாரி உங்களைத் தவறியவராகக் கருதாமல் இருக்கலாம் (பிரிவு 411(12)); இது வசூலை நிறுத்தும், வட்டியை அல்ல. மேல்முறையீட்டில் கோரிக்கை குறைந்தால் வட்டியும் குறையும், கூடுதலாகச் செலுத்தியது திரும்பக் கிடைக்கும் (பிரிவு 411(6)). பிரிவு 439 அபராதக் கோரிக்கைக்கு மேல்முறையீட்டு உத்தரவுத் தேதி வரை வட்டி இல்லை (பிரிவு 411(3)(b), நிதிச் சட்டம், 2026).",
        "1 ஏப்ரல் 2026-க்கு முன் கிடைத்த அறிவிப்பு 1961 சட்டத்தின் (பிரிவு 220) கீழ் வரும்; அதன் கணக்கு இங்கு இல்லை.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "தொட்ட காலண்டர் மாதங்கள்",
    "months from the start date": "தொடக்கத் தேதியிலிருந்து மாதங்கள்",
    "calendar months": "காலண்டர் மாதங்கள்",
    "months counted from the start date": "தொடக்கத் தேதியிலிருந்து கணக்கிட்ட மாதங்கள்",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "மாதத்தின் ஒரு பகுதியை இப்படிக் கணக்கிடுக",
    "Each calendar month touched":
        "தொட்ட ஒவ்வொரு காலண்டர் மாதமும்",
    "Months from the start date":
        "தொடக்கத் தேதியிலிருந்து மாதங்கள்",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "சட்டம் “ஒவ்வொரு மாதம் அல்லது மாதத்தின் பகுதி” என்கிறது, ஆனால் எந்த வகை மாதம் என்று சொல்லவில்லை. காலண்டர் மாதங்கள் அதே அல்லது அதிகம் தரும்.",
    "The notice of demand":
        "கோரிக்கை அறிவிப்பு",
    "Amount in the notice":
        "அறிவிப்பில் உள்ள தொகை",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "கோரிக்கை அறிவிப்பு கேட்கும் வரி, வட்டி அல்லது அபராதம்",
    "Date the notice was served on you":
        "அறிவிப்பு உங்களுக்குக் கிடைத்த தேதி",
    "The day you received it, not the date printed on it":
        "உங்களுக்குக் கிடைத்த நாள், அதில் அச்சிட்ட தேதி அல்ல",
    "Days allowed to pay":
        "செலுத்த அளிக்கப்பட்ட நாட்கள்",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"காலியாக விட்டால் {_N}. அறிவிப்பில் குறைந்த காலம் இருந்தால் மட்டும் சேர்க்கவும்",
    "What you have paid":
        "நீங்கள் செலுத்தியது",
    "Paid on":
        "செலுத்திய தேதி",
    "Blank if nothing is paid yet":
        "இன்னும் எதுவும் செலுத்தவில்லை என்றால் காலியாக விடுங்கள்",
    "Blank if nothing more was paid":
        "மேலும் எதுவும் செலுத்தவில்லை என்றால் காலியாக விடுங்கள்",
    "Work out interest up to":
        "இந்தத் தேதி வரை வட்டி கணக்கிடுக",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "இன்னும் செலுத்தாத தொகைக்கு: செலுத்த நினைக்கும் நாள். காலியாக விட்டால் இன்று",
    "Appeal, and counting months":
        "மேல்முறையீடு, மாதங்களை எண்ணுதல்",
    "Have you filed an appeal against this demand?":
        "இந்தக் கோரிக்கைக்கு எதிராக மேல்முறையீடு செய்துள்ளீர்களா?",
    "Interest on this demand":
        "இந்தக் கோரிக்கை மீதான வட்டி",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "வட்டியைப் பார்க்க அறிவிப்பில் உள்ள தொகையையும் அது கிடைத்த தேதியையும் சேர்க்கவும்.",
    "Understand the notice":
        "அறிவிப்பைப் புரிந்துகொள்ளுங்கள்",
    "Check a 143(1) intimation":
        "143(1) தகவலைச் சரிபாருங்கள்",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "விகிதங்கள் ஏற்றப்படவில்லை. பக்கத்தை மீண்டும் ஏற்றுங்கள்.",
    "Enter the amount in the notice and the date it was served on you.":
        "அறிவிப்பில் உள்ள தொகையையும் அது உங்களுக்குக் கிடைத்த தேதியையும் சேர்க்கவும்.",
    "The amount can’t be below zero.":
        "தொகை பூஜ்ஜியத்துக்குக் கீழ் இருக்க முடியாது.",
    "A payment can’t be below zero.":
        "செலுத்துதல் பூஜ்ஜியத்துக்குக் கீழ் இருக்க முடியாது.",
    "Each payment needs both an amount and the date it was paid.":
        "ஒவ்வொரு செலுத்துதலுக்கும் தொகையும் செலுத்திய தேதியும் இரண்டும் வேண்டும்.",
    "A payment can’t be dated before the notice was served.":
        "செலுத்திய தேதி அறிவிப்பு கிடைப்பதற்கு முன்பாக இருக்க முடியாது.",
    "The payments add up to more than the amount in the notice.":
        "செலுத்துதல்களின் கூட்டுத்தொகை அறிவிப்புத் தொகையை விட அதிகம்.",
    "The date to work out interest up to can’t be before the notice was served.":
        "வட்டி கணக்கிடும் தேதி அறிவிப்பு கிடைப்பதற்கு முன்பாக இருக்க முடியாது.",
    "As you entered":
        "நீங்கள் சேர்த்தபடி",
    "Last date to pay, section 411(1)":
        "செலுத்தக் கடைசித் தேதி, பிரிவு 411(1)",
    "Paid by the last date: no interest":
        "கடைசித் தேதிக்குள் செலுத்தப்பட்டது: வட்டி இல்லை",
    "Interest in all, section 411(3)":
        "மொத்த வட்டி, பிரிவு 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>மேல்முறையீடு செய்யப்பட்டது.</b> மேல்முறையீடு நிலுவையில் இருக்கும்போது சர்ச்சைக்குரிய தொகைக்கு மதிப்பீட்டு அதிகாரி உங்களைத் தவறியவராகக் கருதாமல் இருக்கலாம் (பிரிவு 411(12)). இது வசூலை நிறுத்தும், ஆனால் வட்டியை நிறுத்தாது. மேல்முறையீட்டில் கோரிக்கை குறைந்தால் வட்டியும் குறையும், கூடுதலாகச் செலுத்தியது திருப்பித் தரப்படும் (பிரிவு 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "இந்தக் கோரிக்கை பிரிவு 439 அபராதத்துக்கானது என்றால், மேல்முறையீட்டு உத்தரவுத் தேதி வரை வட்டி விதிக்கப்படாது (பிரிவு 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>தள்ளுபடி.</b> இந்த வட்டியைச் செலுத்துவது உண்மையான சிரமம் என்றால், தாமதம் உங்கள் கட்டுப்பாட்டுக்கு அப்பாற்பட்டது என்றால், நீங்கள் மதிப்பீட்டிலும் வசூலிலும் ஒத்துழைத்திருந்தால், அதைக் குறைக்க அல்லது தள்ளுபடி செய்ய விண்ணப்பிக்கலாம் (பிரிவு 411(7)).",
    "No interest on these dates.":
        "இந்தத் தேதிகளில் வட்டி இல்லை.",
    "No interest <em>on these dates</em>":
        "<em>இந்தத் தேதிகளில்</em> வட்டி இல்லை",
    "No interest on these dates": "இந்தத் தேதிகளில் வட்டி இல்லை",
    "Last date to pay":
        "செலுத்தக் கடைசித் தேதி",
    "Interest starts":
        "வட்டி தொடக்கம்",
    "Paid":
        "செலுத்தியது",
    "Still unpaid":
        "இன்னும் செலுத்தாதது",
    "Interest":
        "வட்டி",
    "Total with the unpaid amount":
        "செலுத்தாத தொகையுடன் மொத்தம்",
    "Step":
        "படி",
    "How":
        "எப்படி",
    "Amount":
        "தொகை",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "செலுத்துதல் $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "வட்டி: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "செலுத்தக் கடைசித் தேதி: $1. மாதங்கள் $2 என்று கணக்கிடப்பட்டன."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "இது வருமான வரிச் சட்டம், 2025-இன் கீழ் $1 முதல் கிடைத்த அறிவிப்புகளுக்கானது. முந்தைய அறிவிப்புக்கு அந்தத் தேதிக்கு முந்தைய காலத்துக்கு 1961 சட்டம் (பிரிவு 220) பொருந்தும்."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "செலுத்த அளிக்கப்பட்ட நாட்கள் $1-ஐ விட அதிகமாக இருக்க முடியாது (பிரிவு 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 முதல் $1 நாட்கள், அறிவிப்பு கிடைத்த நாள்"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 அன்று $1 செலுத்தப்பட்டது"),
    (r"^Still unpaid: " + A + r"$",
     "இன்னும் செலுத்தாதது: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 அன்று கடைசித் தேதி கடக்கவில்லை: வட்டி இல்லை"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 முதல் $2 வரை: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>எண்ணும் மற்ற முறை.</b> $1 கொண்டு வட்டி $3-க்குப் பதில் $2 ஆகும். எந்த மாதம் என்று சட்டம் சொல்லவில்லை."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "வட்டி கணக்கிடும் முன் ஒவ்வொரு தொகையும் $1-இன் மடங்குக்குக் குறைக்கப்பட்டது (விதி 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>கூடுதல் நேரம் அல்லது தவணை வேண்டுமா?</b> $1-க்கு முன் மதிப்பீட்டு அதிகாரியிடம் (Assessing Officer) விண்ணப்பியுங்கள் (பிரிவு 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>கடைசித் தேதி கடந்துவிட்டது.</b> செலுத்தாத தொகைக்கு மாதம் $1 வட்டி ஓடுகிறது, நீங்கள் தவறியவராகக் (in default) கருதப்படுவீர்கள் (பிரிவு 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "வரிக் கோரிக்கை மீதான வட்டி: $2 அறிவிப்புக்கு $1, செலுத்தக் கடைசித் தேதி $3. TaxBachat-இல் கணக்கிடப்பட்டது; ஆலோசனை அல்ல."),
]
