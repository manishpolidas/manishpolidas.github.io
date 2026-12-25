"""Gujarati page gu/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name="ટેક્સ માંગણી પર વ્યાજ",
    title="ટેક્સ માંગણી વ્યાજ કેલ્ક્યુલેટર (કલમ 411), ગુજરાતીમાં" + " | " + C.SITE_NAME,
    desc=f"માંગણીની નોટિસ (demand notice) આવી? ભરવાની {_N} દિવસની છેલ્લી તારીખ, પછી મહિને {_R} વ્યાજ, અને હપ્તા કે વ્યાજ માફી ક્યારે માંગવી, તે જુઓ.",
    blurb=f"માંગણીની નોટિસની છેલ્લી તારીખ, પછી મહિને {_R} વ્યાજ, અને હપ્તા તથા માફીના રસ્તા.",
    h1="ટેક્સ માંગણી વ્યાજ કેલ્ક્યુલેટર",
    lede="આવકવેરા વિભાગ તરફથી માંગણીની નોટિસ (notice of demand) આવી હોય તો. રકમ, નોટિસ મળ્યાની તારીખ અને જે ભર્યું તે ઉમેરો. ભરવાની છેલ્લી તારીખ, પછી દર મહિનાનું વ્યાજ, અને હપ્તા, વધુ સમય કે વ્યાજ માફી ક્યારે માંગી શકાય, તે જુઓ.",
    small="1 એપ્રિલ 2026થી મળેલી માંગણીની નોટિસ માટે, આવકવેરા કાયદો, 2025 હેઠળ. દરેક ચુકવણી નોટિસની રકમમાંથી બાદ થાય છે, પહેલાંની પહેલાં. આ એક વર્કશીટ (worksheet) છે: ભરવાની રકમ ઈ-ફાઇલિંગ પોર્ટલ પર દેખાતી માંગણી છે." + " " + SHORT,
    secs=[("કાયદો શું કહે છે", [
        f"નોટિસ મળ્યાના દિવસથી {_N} દિવસમાં ભરો, અથવા નોટિસમાં લખેલી ઓછી મુદતમાં (કલમ 411(1), જૂની 220(1)).",
        f"પછી છેલ્લી તારીખના બીજા દિવસથી ભરવાના દિવસ સુધી, દર મહિના કે મહિનાના ભાગનું {_R} સાદું વ્યાજ (કલમ 411(3), જૂની 220(2)). મહિનાનો ભાગ આખો મહિનો ગણાય (નિયમ 269(b)), અને રકમ {_RS}ના ગુણાંકમાં નીચે લવાય (નિયમ 269(c)).",
        "કયો મહિનો, તે કાયદાનું લખાણ નક્કી નથી કરતું: આ પાનું મુદતની શરૂઆતથી મહિના ગણે છે, જો તમે કેલેન્ડર મહિના ન પસંદ કરો, અને બીજી રીતનું પરિણામ પણ બતાવે છે. દરેક ચુકવણી નોટિસની રકમમાંથી બાદ થાય છે, પહેલાંની પહેલાં; વિભાગ ચુકવણીને ટેક્સ અને વ્યાજમાં કેવી રીતે વહેંચે છે, તે અહીં નક્કી નથી.",
    ]), ("હપ્તા, માફી અને અપીલ", [
        "વધુ સમય કે હપ્તા: છેલ્લી તારીખ પહેલાં આકારણી અધિકારી (Assessing Officer)ને અરજી કરો (કલમ 411(5)). પછી કોઈ હપ્તો ચૂક્યા, તો બાકીની આખી રકમ એ જ દિવસથી ડિફૉલ્ટમાં (કલમ 411(11)).",
        "વ્યાજ માફી: ત્રણેય શરતો હોય તો અરજી પર વ્યાજ ઘટાડી કે માફ કરી શકાય: ભરવાથી સાચી મુશ્કેલી, મોડું તમારા હાથ બહાર, અને તમે આકારણી અને વસૂલાતમાં સહકાર આપ્યો (કલમ 411(7)). અરજી મળ્યાના મહિનાના અંતથી 12 મહિનામાં હુકમ (કલમ 411(8)).",
        "અપીલ કરી હોય તો: અપીલ બાકી હોય ત્યારે વિવાદિત રકમ પર આકારણી અધિકારી તમને ડિફૉલ્ટમાં ન ગણી શકે (કલમ 411(12)); તેનાથી વસૂલાત અટકે, વ્યાજ નહીં. અપીલમાં માંગણી ઘટે તો વ્યાજ પણ ઘટે અને વધારાનું પાછું મળે (કલમ 411(6)). કલમ 439ના દંડની માંગણી પર અપીલના હુકમની તારીખ સુધી વ્યાજ નહીં (કલમ 411(3)(b), નાણાં કાયદો, 2026).",
        "1 એપ્રિલ 2026 પહેલાં મળેલી નોટિસ 1961ના કાયદા (કલમ 220) હેઠળ આવે; તેની ગણતરી અહીં નથી.",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "અડેલા કેલેન્ડર મહિના",
    "months from the start date": "શરૂઆતની તારીખથી ગણેલા મહિના",
    "calendar months": "કેલેન્ડર મહિના",
    "months counted from the start date": "શરૂઆતની તારીખથી ગણેલા મહિના",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "મહિનાના ભાગને આ રીતે ગણો",
    "Each calendar month touched":
        "અડેલો દરેક કેલેન્ડર મહિનો",
    "Months from the start date":
        "શરૂઆતની તારીખથી મહિના",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "અધિનિયમ “every month or part of a month” કહે છે પણ કયો મહિનો એ નથી કહેતો. કેલેન્ડર મહિનાથી એટલું કે વધુ આવે છે.",
    "The notice of demand":
        "માંગણીની નોટિસ",
    "Amount in the notice":
        "નોટિસની રકમ",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "માંગણીની નોટિસમાં માંગેલ ટેક્સ, વ્યાજ કે દંડ",
    "Date the notice was served on you":
        "નોટિસ તમને મળ્યાની તારીખ",
    "The day you received it, not the date printed on it":
        "જે દિવસે મળી, તેના પર છાપેલી તારીખ નહીં",
    "Days allowed to pay":
        "ભરવા માટે આપેલા દિવસ",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"ખાલી રાખો તો {_N}. નોટિસમાં ઓછી મુદત આપી હોય તો જ ઉમેરો",
    "What you have paid":
        "તમે શું ભર્યું",
    "Paid on":
        "ભર્યાની તારીખ",
    "Blank if nothing is paid yet":
        "હજુ કશું ન ભર્યું હોય તો ખાલી રાખો",
    "Blank if nothing more was paid":
        "વધુ કશું ન ભર્યું હોય તો ખાલી રાખો",
    "Work out interest up to":
        "આ તારીખ સુધી વ્યાજ ગણો",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "બાકી રકમ માટે: જે દિવસે ભરવાનો વિચાર છે. ખાલી રાખો તો આજ",
    "Appeal, and counting months":
        "અપીલ, અને મહિના કેવી રીતે ગણવા",
    "Have you filed an appeal against this demand?":
        "શું તમે આ માંગણી સામે અપીલ કરી છે?",
    "Interest on this demand":
        "આ માંગણી પર વ્યાજ",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "વ્યાજ જોવા નોટિસની રકમ અને તે મળ્યાની તારીખ ઉમેરો.",
    "Understand the notice":
        "નોટિસ સમજો",
    "Check a 143(1) intimation":
        "143(1)ની સૂચના તપાસો",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "દર લોડ ન થયા. પેજ ફરીથી લોડ કરો.",
    "Enter the amount in the notice and the date it was served on you.":
        "નોટિસની રકમ અને તે તમને મળ્યાની તારીખ ઉમેરો.",
    "The amount can’t be below zero.":
        "રકમ શૂન્યથી ઓછી ન હોઈ શકે.",
    "A payment can’t be below zero.":
        "ચુકવણી શૂન્યથી ઓછી ન હોઈ શકે.",
    "Each payment needs both an amount and the date it was paid.":
        "દરેક ચુકવણીની રકમ અને ભર્યાની તારીખ, બંને જોઈએ.",
    "A payment can’t be dated before the notice was served.":
        "ચુકવણીની તારીખ નોટિસ મળ્યા પહેલાંની ન હોઈ શકે.",
    "The payments add up to more than the amount in the notice.":
        "ચુકવણીઓનો સરવાળો નોટિસની રકમ કરતાં વધુ છે.",
    "The date to work out interest up to can’t be before the notice was served.":
        "જે તારીખ સુધી વ્યાજ ગણવાનું છે, તે નોટિસ મળ્યા પહેલાંની ન હોઈ શકે.",
    "As you entered":
        "તમે ઉમેર્યા મુજબ",
    "Last date to pay, section 411(1)":
        "ભરવાની છેલ્લી તારીખ, કલમ 411(1)",
    "Paid by the last date: no interest":
        "છેલ્લી તારીખ સુધીમાં ભર્યું: વ્યાજ નહીં",
    "Interest in all, section 411(3)":
        "કુલ વ્યાજ, કલમ 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>અપીલ કરી છે.</b> અપીલ બાકી હોય ત્યારે વિવાદિત રકમ પર આકારણી અધિકારી તમને ડિફૉલ્ટમાં ન ગણી શકે (કલમ 411(12)). તેનાથી વસૂલાત અટકે છે, પણ વ્યાજ અટકતું નથી. અપીલમાં માંગણી ઘટે તો વ્યાજ પણ ઘટશે અને વધારાનું ભરેલું પાછું મળશે (કલમ 411(6)).",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "આ માંગણી કલમ 439ના દંડની હોય, તો અપીલના હુકમની તારીખ સુધી કોઈ વ્યાજ લાગતું નથી (કલમ 411(3)(b)).",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>માફી.</b> આ વ્યાજ ભરવાથી સાચી મુશ્કેલી થતી હોય, મોડું તમારા હાથ બહાર હોય, અને તમે આકારણી અને વસૂલાતમાં સહકાર આપ્યો હોય, તો તેને ઘટાડવા કે માફ કરવા અરજી કરી શકો (કલમ 411(7)).",
    "No interest on these dates.":
        "આ તારીખો પર કોઈ વ્યાજ નહીં.",
    "No interest <em>on these dates</em>":
        "<em>આ તારીખો પર</em> કોઈ વ્યાજ નહીં",
    "No interest on these dates": "આ તારીખો પર કોઈ વ્યાજ નહીં",
    "Last date to pay":
        "ભરવાની છેલ્લી તારીખ",
    "Interest starts":
        "વ્યાજ શરૂ",
    "Paid":
        "ભર્યું",
    "Still unpaid":
        "હજુ બાકી",
    "Interest":
        "વ્યાજ",
    "Total with the unpaid amount":
        "બાકી રકમ સાથે કુલ",
    "Step":
        "પગલું",
    "How":
        "કેવી રીતે",
    "Amount":
        "રકમ",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "ચુકવણી $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "વ્યાજ: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "ભરવાની છેલ્લી તારીખ: $1. મહિના ગણવાની રીત: $2."),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "આ આવકવેરા કાયદો, 2025 હેઠળ $1થી મળેલી નોટિસ માટે છે. અગાઉની નોટિસ પર એ તારીખ પહેલાંના સમય માટે 1961નો કાયદો (કલમ 220) લાગુ છે."),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "ભરવા માટે આપેલા દિવસ $1થી વધુ ન હોઈ શકે (કલમ 411(1))."),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2થી $1 દિવસ, જે દિવસે નોટિસ મળી"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2ના રોજ $1 ભર્યા"),
    (r"^Still unpaid: " + A + r"$",
     "હજુ બાકી: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1ના રોજ છેલ્લી તારીખ વીતી નથી: વ્યાજ નહીં"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1થી $2: $3 ($4). $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>ગણવાની બીજી રીત.</b> $1 પ્રમાણે વ્યાજ $3ને બદલે $2 થાય. કાયદો કયો મહિનો કહે છે તે જણાવતો નથી."),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "વ્યાજ ગણતાં પહેલાં દરેક રકમ $1ના ગુણાંકમાં નીચે લવાઈ (નિયમ 269(c))."),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>વધુ સમય કે હપ્તા જોઈએ?</b> $1 પહેલાં આકારણી અધિકારી (Assessing Officer)ને અરજી કરો (કલમ 411(5))."),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>છેલ્લી તારીખ વીતી ગઈ.</b> બાકી રકમ પર મહિને $1 વ્યાજ ચાલે છે, અને તમને ડિફૉલ્ટમાં (in default) ગણવામાં આવે છે (કલમ 411(10))."),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "ટેક્સ માંગણી પર વ્યાજ: $2ની નોટિસ પર $1, ભરવાની છેલ્લી તારીખ $3. TaxBachat પર ગણ્યું; સલાહ નથી."),
]
