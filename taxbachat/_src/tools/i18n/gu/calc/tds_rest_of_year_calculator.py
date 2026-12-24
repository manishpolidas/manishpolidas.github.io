"""Gujarati page gu/tds-rest-of-year-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/tds-rest.js. E opens with the share-link banner (tools.js, shared by every page), first added with this page."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, MON as _MON, N_MONTHS as _N, SPAN as _SPAN, LNK as _LNK

Y = C.TAX_YEAR
_TYP = "સામાન્ય રીતે આવું થાય છે; તમારા એમ્પ્લોયરનું પેરોલ જુદું હોઈ શકે."

PAGE = dict(
    name="બાકીના વર્ષનો TDS",
    title=f"બાકીના વર્ષનો TDS: જાન્યુઆરીથી માર્ચની પગાર સ્લિપ, ગુજરાતીમાં | {C.SITE_NAME}",
    desc="વર્ષનો ટેક્સ અને અત્યાર સુધી કપાયેલો TDS નાખો: માર્ચ સુધીના બાકી મહિનામાં દર મહિને પગારમાંથી કેટલો TDS કપાશે, અને શું તમે પહેલેથી વધુ ભરી દીધો છે.",
    blurb="માર્ચ સુધીના બાકી મહિનામાં તમારી પગાર સ્લિપમાંથી દર મહિને કેટલો TDS કપાશે.",
    h1="બાકીના વર્ષનો TDS",
    lede="વર્ષનો તમારો ટેક્સ અને એમ્પ્લોયરે અત્યાર સુધી કાપેલો TDS નાખો. જુઓ કે પગારમાંથી હજી કેટલો ટેક્સ કપાવાનો છે, માર્ચ સુધી દર મહિને "
         "એ કેટલો થાય છે, અને શું તમે પહેલેથી જરૂર કરતાં વધુ ભરી દીધો છે.",
    small=f"એક એમ્પ્લોયર પાસેથી પગાર મેળવતા નિવાસી માટે, ટેક્સ વર્ષ {Y}. બાકીનો ટેક્સ બાકી મહિનામાં સરખો વહેંચ્યો છે, નજીકના રૂપિયા સુધી, "
          "અને બચેલા એક-બે રૂપિયા છેલ્લા મહિનામાં જાય છે. સામાન્ય રીતે આવું જ થાય છે; તમારા એમ્પ્લોયરનું પેરોલ જુદું હોઈ શકે, "
          "જેમ કે બોનસ, મોડી આપેલી જાહેરાત કે સ્વીકારાયા ન હોય તેવા પુરાવા પછી. " + SHORT,
    secs=[("આ કેવી રીતે કામ કરે છે", [
        "એમ્પ્લોયર પગાર આપતી વખતે TDS કાપે છે (આવકવેરા અધિનિયમ, 2025ની કલમ 392(1)), વર્ષની અંદાજિત આવક, કપાતો અને વ્યવસ્થાના આધારે.",
        "દર મહિને પેરોલ આખા વર્ષનો ટેક્સ ગણે છે, અત્યાર સુધી કપાયેલો TDS બાદ કરે છે અને બાકીને બાકી મહિનાથી ભાગે છે. આ પેજ તમારા આંકડા પરથી આ જ કરે છે.",
        "આ મહિનો પણ ગણાય છે: જાન્યુઆરીમાં 3 મહિના બાકી રહે છે (જાન્યુઆરી, ફેબ્રુઆરી, માર્ચ), ફેબ્રુઆરીમાં 2 અને માર્ચમાં 1. એપ્રિલથી ડિસેમ્બર સુધી, "
        "માર્ચ સુધીના મહિના, આ મહિનો મળીને: એપ્રિલમાં 12, ડિસેમ્બરમાં 4. તારીખ ભારતની ગણાય છે.",
        "અત્યાર સુધીનો TDS વર્ષના ટેક્સ કરતાં વધુ હોય તો પેરોલ સામાન્ય રીતે બીજું કંઈ કાપતું નથી. વધુ કપાયેલા પૈસા રિટર્ન ભરો ત્યારે રિફંડ તરીકે પાછા મળે છે.",
        "કોઈ મહિનો બાકી ન હોય તો બાકીનો ટેક્સ આ વર્ષના પગારમાંથી કપાઈ શકતો નથી: રિટર્ન ભરતાં પહેલાં તે જાતે ભરો."])])

W = {}

E = {
    # shared: the banner when a page opens from a share link (tools.js)
    "These figures came from a link, so they are not saved and your own saved figures are untouched.":
        "આ આંકડા એક લિંક પરથી આવ્યા છે, એટલે સચવાયા નથી અને તમારા પોતાના સાચવેલા આંકડા બદલાયા નથી.",
    "Keep these": "આ રાખો",
    "March": "માર્ચ", "Information, not advice.": "આ માહિતી છે, સલાહ નથી.",
    # tds-rest-of-year-calculator (static/t/tds-rest.js)
    "Your tax and TDS": "તમારો ટેક્સ અને TDS",
    "Tax for the year, estimated": "વર્ષનો ટેક્સ, અંદાજિત",
    "TDS deducted so far": "અત્યાર સુધી કપાયેલો TDS",
    "Add up the TDS on your payslips from April, or read it from your last payslip":
        "એપ્રિલથી તમારી પગાર સ્લિપ પરનો TDS ઉમેરો, અથવા છેલ્લી પગાર સ્લિપમાંથી વાંચો",
    "Months left, this month included": "બાકી મહિના, આ મહિનો મળીને",
    "Blank counts from today’s date in India: January 3, February 2, March 1; April to December, the months to March with this one included":
        "ખાલી રાખો તો ભારતની આજની તારીખ પરથી ગણાય: જાન્યુઆરી 3, ફેબ્રુઆરી 2, માર્ચ 1; એપ્રિલથી ડિસેમ્બર, માર્ચ સુધીના મહિના આ મહિનો મળીને",
    "Your TDS to March": "માર્ચ સુધીનો તમારો TDS",
    "Enter your tax for the year to see the months left.": "બાકી મહિના જોવા વર્ષનો તમારો ટેક્સ નાખો.",
    "Check your figures": "તમારા આંકડા ચકાસો",
    "The tax for the year and the TDS so far can’t be below zero.": "વર્ષનો ટેક્સ અને અત્યાર સુધીનો TDS શૂન્યથી ઓછા ન હોઈ શકે.",
    "Check the months left": "બાકી મહિના ચકાસો",
    "Months left is a whole number from 0 to 12. Leave it blank to count from today’s date in India.":
        "બાકી મહિના 0થી 12 વચ્ચેની પૂર્ણ સંખ્યા છે. ભારતની આજની તારીખ પરથી ગણવા માટે ખાલી રાખો.",
    "No months are left in this tax year": "આ ટેક્સ વર્ષમાં કોઈ મહિનો બાકી નથી",
    "The TDS so far matches the tax for the year.": "અત્યાર સુધીનો TDS વર્ષના ટેક્સ જેટલો જ છે.",
    "No more TDS is needed": "હવે વધુ TDS જરૂરી નથી", "Nothing to deduct": "કાપવાનું કંઈ નથી",
    "Your employer may still deduct if its own figure for the year is higher. If you think it is too high, ask payroll for its working.":
        "એમ્પ્લોયરનો પોતાનો વર્ષનો આંકડો વધુ હોય તો તે હજી કાપી શકે. તમને એ વધુ લાગે તો પેરોલ પાસે તેની ગણતરી માગો.",
    "Tax for the year": "વર્ષનો ટેક્સ", "Paid over the tax for the year": "વર્ષના ટેક્સ કરતાં વધુ ભર્યું",
    "Tax left": "બાકી ટેક્સ", "Months left": "બાકી મહિના", "TDS each month from now": "હવેથી દર મહિને TDS",
    "In March, with the rupees left over": "માર્ચમાં, બચેલા રૂપિયા સાથે", "Average a month so far": "અત્યાર સુધી મહિનાની સરેરાશ",
    "Refund when you file, on these figures": "આ આંકડા પર, રિટર્ન ભરો ત્યારે રિફંડ",
    "As you entered": "તમે નાખ્યા મુજબ", "Less TDS so far": "બાદ: અત્યાર સુધીનો TDS", "Paid over": "વધુ ભર્યું",
    "TDS so far minus the tax for the year": "અત્યાર સુધીનો TDS બાદ વર્ષનો ટેક્સ",
    "Tax for the year minus TDS so far": "વર્ષનો ટેક્સ બાદ અત્યાર સુધીનો TDS",
    "Each month": "દર મહિને", "Average so far": "અત્યાર સુધીની સરેરાશ", "Each month from now": "હવેથી દર મહિને",
    "Information, not advice. The even spread is the usual payroll method; your employer works the final TDS from its own records, the proofs it accepted and any bonus.":
        "આ માહિતી છે, સલાહ નથી. સરખું વહેંચવું એ પેરોલની સામાન્ય રીત છે; તમારા એમ્પ્લોયર છેલ્લો TDS પોતાના રેકોર્ડ, સ્વીકારેલા પુરાવા અને કોઈ બોનસ પરથી ગણે છે.",
    "Months left, this month included: January 3, February 2, March 1; April to December, the months to March. Rounded to the nearest rupee; the last month takes what is left over.":
        "બાકી મહિના, આ મહિનો મળીને: જાન્યુઆરી 3, ફેબ્રુઆરી 2, માર્ચ 1; એપ્રિલથી ડિસેમ્બર, માર્ચ સુધીના મહિના. નજીકના રૂપિયા સુધી રાઉન્ડ કર્યું; છેલ્લા મહિનામાં બચેલું જાય છે.",
    "I worked out my TDS for the rest of the year.": "મેં બાકીના વર્ષનો મારો TDS ગણ્યો.",
    "Cut the tax before 31 March": "31 માર્ચ પહેલાં ટેક્સ ઘટાડો",
    "Check your declaration and proofs": "તમારી જાહેરાત અને પુરાવા ચકાસો",
}

P = [
    # tds-rest-of-year-calculator
    (r"^(\d+) (months?)$", "$1 $2"),
    (r"^(" + _MON + r") to March$", "$1થી માર્ચ"),
    (r"^Your whole tax for tax year (\d{4}-\d{2}), cess included$", "ટેક્સ વર્ષ $1 માટે તમારો આખો ટેક્સ, સેસ સહિત"),
    (r"^Don’t know your tax for the year\? Work it out on the " + _LNK + r"income tax calculator(</a>) and come back\.$",
     "વર્ષનો તમારો ટેક્સ ખબર નથી? $1ઇન્કમ ટેક્સ કેલ્ક્યુલેટર$2 પર ગણો અને પાછા આવો."),
    (r"^" + A + r" of tax is still due\. It can no longer come out of this year’s salary: pay it yourself before you file your return\.$",
     "$1 ટેક્સ હજી ભરવાનો બાકી છે. એ હવે આ વર્ષના પગારમાંથી કપાઈ શકે નહીં: રિટર્ન ભરતાં પહેલાં જાતે ભરો."),
    (r"^You have paid " + A + r" more than the tax for the year\. It comes back as a refund when you file your return\.$",
     "તમે વર્ષના ટેક્સ કરતાં $1 વધુ ભર્યા છે. રિટર્ન ભરો ત્યારે એ રિફંડ તરીકે પાછા મળે છે."),
    (r"^No more TDS: you are <em>" + A + r"</em> over$", "હવે TDS નહીં: તમે <em>$1</em> વધુ ભર્યા છે"),
    (r"^TDS so far is more than the tax for the year, so payroll typically deducts nothing more from " + _SPAN + r"\. The " + A
     + r" extra comes back as a refund when you file your return\. Typical; your employer’s payroll may differ\.$",
     "અત્યાર સુધીનો TDS વર્ષના ટેક્સ કરતાં વધુ છે, એટલે પેરોલ સામાન્ય રીતે $1 સુધી બીજું કંઈ કાપતું નથી. વધુ કપાયેલા $2 રિટર્ન ભરો ત્યારે રિફંડ તરીકે પાછા મળે છે. " + _TYP),
    (r"^The TDS so far already covers the tax for the year, so payroll typically deducts nothing from " + _SPAN + r"\. Typical; your employer’s payroll may differ\.$",
     "અત્યાર સુધીનો TDS વર્ષનો ટેક્સ પહેલેથી પૂરો કરે છે, એટલે પેરોલ સામાન્ય રીતે $1 સુધી કંઈ કાપતું નથી. " + _TYP),
    (r"^With no tax for the year, there is no TDS to deduct from " + _SPAN + r"\.$", "વર્ષનો કોઈ ટેક્સ નથી, એટલે $1 સુધી કાપવાનો કોઈ TDS નથી."),
    (r"^About <em>" + A + r"</em> a month in TDS, " + _SPAN + r"$", "$2, દર મહિને આશરે <em>$1</em> TDS"),
    (r"^About <em>" + A + r"</em> a month in TDS in March$", "માર્ચમાં આશરે <em>$1</em> TDS"),
    (r"^Tax left " + A + r" spread evenly over " + _N + r", with " + A + r" in March\. Typical; your employer’s payroll may differ\.$",
     "બાકી ટેક્સ $1, $2માં સરખો વહેંચ્યો, માર્ચમાં $3. " + _TYP),
    (r"^Tax left " + A + r" spread evenly over " + _N + r"\. Typical; your employer’s payroll may differ\.$", "બાકી ટેક્સ $1, $2માં સરખો વહેંચ્યો. " + _TYP),
    (r"^<b>More than before:</b> " + A + r" a month above your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>પહેલાં કરતાં વધુ:</b> અત્યાર સુધીની તમારી $2ની સરેરાશ કરતાં મહિને $1 વધુ ($4માં $3)."),
    (r"^<b>Less than before:</b> " + A + r" a month below your average so far of " + A + r" \(" + A + r" over " + _N + r"\)\.$",
     "<b>પહેલાં કરતાં ઓછું:</b> અત્યાર સુધીની તમારી $2ની સરેરાશ કરતાં મહિને $1 ઓછું ($4માં $3)."),
    (r"^The same as your average so far of " + A + r" a month\.$", "અત્યાર સુધીની તમારી મહિને $1ની સરેરાશ જેટલું જ."),
    (r"^" + _N + r" as you entered$", "$1, તમે નાખ્યા મુજબ"),
    (r"^" + _N + r" from today’s date in India \((\d{4}-\d{2}-\d{2})\)$", "ભારતની આજની તારીખ ($2) પરથી $1"),
    (r"^" + A + r" ÷ (\d+), rounded to the nearest rupee$", "$1 ÷ $2, નજીકના રૂપિયા સુધી રાઉન્ડ કરીને"),
    (r"^" + A + r" ÷ " + _N + r"$", "$1 ÷ $2"),
    (r"^My TDS for " + _SPAN + r": about " + A + r" a month\.$", "$1 માટે મારો TDS: મહિને આશરે $2."),
]
