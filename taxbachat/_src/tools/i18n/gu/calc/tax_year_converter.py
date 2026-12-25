"""Gujarati page gu/tax-year-converter/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: static/t/year-labels.js."""
import config as C

from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import D, LNK as _LNK

Y = C.TAX_YEAR

PAGE = dict(
    name="કયું વર્ષ? ટેક્સ વર્ષ અને આકારણી વર્ષ",
    title=f"કયું વર્ષ? ટેક્સ વર્ષ, નાણાકીય વર્ષ અને આકારણી વર્ષ (AY), ગુજરાતીમાં | {C.SITE_NAME}",
    desc="કોઈ તારીખ કે નાણાકીય વર્ષ નાખો: એ આવક કયા વર્ષની છે, તેનું જૂનું આકારણી વર્ષ (AY) કયું છે, અને કયો આવકવેરા અધિનિયમ લાગુ પડે છે.",
    blurb="તારીખ પરથી નાણાકીય વર્ષ, જૂનું આકારણી વર્ષ (AY) અને લાગુ પડતો અધિનિયમ.",
    h1="કયું વર્ષ? ટેક્સ વર્ષ અને આકારણી વર્ષ",
    lede="જે તારીખે આવક થઈ તે નાખો, અથવા કોઈ નાણાકીય વર્ષ. તમને દેખાશે કે આવક કયા વર્ષની છે, તેનું જૂનું આકારણી વર્ષ (assessment year) "
         "હોય તો કયું છે, અને કયો અધિનિયમ લાગુ પડે છે. 1 એપ્રિલ 2026થી આવકવેરા અધિનિયમ, 2025 ફક્ત ટેક્સ વર્ષ (tax year)ની વાત કરે છે: "
         "તેમાં આકારણી વર્ષ નથી.",
    small=f"નાણાકીય વર્ષ 1 એપ્રિલથી 31 માર્ચ સુધી ચાલે છે. આ પેજ 2000-01થી {Y} સુધીનાં વર્ષ બતાવે છે. વર્ષની વચ્ચે શરૂ થયેલા ધંધાનું પહેલું "
          "ટેક્સ વર્ષ ટૂંકું હોય છે, પણ નામ એ જ રહે છે. " + SHORT,
    secs=[("નિયમ", [
        "1 એપ્રિલ 2025થી 31 માર્ચ 2026 સુધીની આવક: નાણાકીય વર્ષ 2025-26 (ગયું વર્ષ, previous year), આકારણી વર્ષ 2026-27, આવકવેરા અધિનિયમ, 1961.",
        "1 એપ્રિલ 2026થી 31 માર્ચ 2027 સુધીની આવક: ટેક્સ વર્ષ 2026-27, કોઈ આકારણી વર્ષ નહીં, આવકવેરા અધિનિયમ, 2025.",
        "1961ના અધિનિયમમાં એક નાણાકીય વર્ષ (ગયા વર્ષ)ની આવક પર પછીના વર્ષે, એટલે કે આકારણી વર્ષમાં ટેક્સ લાગતો: 2025-26ની આવકનું આકારણી વર્ષ 2026-27 છે.",
        "2025નો અધિનિયમ આ બંને શબ્દોની જગ્યાએ ટેક્સ વર્ષ રાખે છે: એ જ નાણાકીય વર્ષ જેમાં આવક થઈ. આવકવેરા વિભાગના FAQ મુજબ "
        "1 એપ્રિલ 2026 પહેલાં શરૂ થયેલાં બધાં ટેક્સ વર્ષ પર 1961ના અધિનિયમની જોગવાઈઓ લાગુ રહેશે."]),
          ("ધ્યાન રાખો", [
        "2026માં 2025-26ની આવકનું રિટર્ન ભરતા હો તો 1961નો અધિનિયમ લાગુ પડે છે: નાણાકીય વર્ષ 2025-26, આકારણી વર્ષ 2026-27.",
        "“ટેક્સ વર્ષ 2026-27” અને “AY 2026-27” એક નથી. AY 2026-27 નાણાકીય વર્ષ 2025-26ની આવકનું જૂનું નામ છે; ટેક્સ વર્ષ 2026-27 "
        "1 એપ્રિલ 2026થી 31 માર્ચ 2027 સુધીની આવક છે.",
        "દરેક વર્ષના રિટર્નની સમય-મર્યાદા હોય છે: પહેલાં મોડું (belated) અને સુધારેલું (revised) રિટર્ન, પછી અપડેટેડ રિટર્ન (ITR-U). "
        "એ વીતી જાય તો એ વર્ષ ફક્ત નોટિસ કે વિલંબ માફી (condonation)થી ખૂલે છે."])])

W = {}

E = {
    # tax-year-converter (static/t/year-labels.js)
    "When was the income earned?": "આવક ક્યારે થઈ?",
    "Look up by": "શેના પરથી શોધવું", "A date": "એક તારીખ", "A financial year": "એક નાણાકીય વર્ષ",
    "Date the income was earned": "આવક થઈ તે તારીખ",
    "A salary month, a sale date, the day interest was credited": "પગારનો મહિનો, વેચાણની તારીખ, વ્યાજ જમા થયું તે દિવસ",
    "Or a financial year": "અથવા નાણાકીય વર્ષ",
    "Like 2021-22; used when you pick “A financial year”": "જેમ કે 2021-22; “એક નાણાકીય વર્ષ” પસંદ કરો ત્યારે વપરાય છે",
    "Your year": "તમારું વર્ષ",
    "Enter a date or a financial year.": "તારીખ કે નાણાકીય વર્ષ નાખો.",
    "Enter a financial year, like 2021-22.": "નાણાકીય વર્ષ નાખો, જેમ કે 2021-22.",
    "That isn’t a financial year. Type it like 2021-22: two years in a row.": "આ નાણાકીય વર્ષ નથી. એને 2021-22 જેમ લખો: સળંગ બે વર્ષ.",
    "Enter the date the income was earned.": "આવક થઈ તે તારીખ નાખો.",
    "That isn’t a real date. Pick it from the calendar.": "આ સાચી તારીખ નથી. કેલેન્ડરમાંથી પસંદ કરો.",
    "Date or year": "તારીખ કે વર્ષ", "Year": "વર્ષ", "Law": "કાયદો", "Assessment year": "આકારણી વર્ષ",
    "Financial year (previous year)": "નાણાકીય વર્ષ (ગયું વર્ષ)",
    "Income-tax Act, 2025": "આવકવેરા અધિનિયમ, 2025", "Income-tax Act, 1961": "આવકવેરા અધિનિયમ, 1961",
    "None: the 2025 Act dropped the term": "કોઈ નહીં: 2025ના અધિનિયમે આ શબ્દ કાઢી નાખ્યો",
    "The belated and revised windows have closed; an updated return may still be open.":
        "મોડા અને સુધારેલા રિટર્નનો સમય પૂરો થઈ ગયો છે; અપડેટેડ રિટર્ન હજી ખુલ્લું હોઈ શકે.",
}

P = [
    # tax-year-converter
    (r"^Financial year (\d{4}-\d{2})$", "નાણાકીય વર્ષ $1"),
    (r"^Earned on " + D + r"$", "$1ના રોજ થયેલી આવક"),
    (r"^Tax year (\d{4}-\d{2}): <em>not added yet</em>$", "ટેક્સ વર્ષ $1: <em>હજી ઉમેર્યું નથી</em>"),
    (r"^This site covers income up to tax year (\d{4}-\d{2}) \(to " + D + r"\)\. Rates and dates for (\d{4}-\d{2}) will be added once they are announced\.$",
     "આ સાઇટ ટેક્સ વર્ષ $1 સુધીની આવક ($2 સુધી) આવરી લે છે. $3ના દર અને તારીખો જાહેર થયા પછી ઉમેરાશે."),
    (r"^Financial year (\d{4}-\d{2}): <em>older than this page covers</em>$", "નાણાકીય વર્ષ $1: <em>આ પેજ આવરી લે તેનાથી જૂનું</em>"),
    (r"^This page goes back to (\d{4}-\d{2})\. Under the 1961 Act the assessment year is the next year: (\d{4}-\d{2})\.$",
     "આ પેજ $1 સુધી પાછળ જાય છે. 1961ના અધિનિયમમાં આકારણી વર્ષ પછીનું વર્ષ છે: $2."),
    (r"^Tax year <em>(\d{4}-\d{2})</em>, under the Income-tax Act, 2025$", "ટેક્સ વર્ષ <em>$1</em>, આવકવેરા અધિનિયમ, 2025 હેઠળ"),
    (r"^The 2025 Act has no assessment year: income earned from " + D + r" to " + D + r" is tax year (\d{4}-\d{2}), and that is the label on its return\.$",
     "2025ના અધિનિયમમાં આકારણી વર્ષ નથી: $1થી $2 સુધી થયેલી આવક ટેક્સ વર્ષ $3 છે, અને તેના રિટર્ન પર એ જ લખાય છે."),
    (r"^Tax year (\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "ટેક્સ વર્ષ $1 ($2થી $3)"),
    (r"^(\d{4}-\d{2}) \(" + D + r" to " + D + r"\)$", "$1 ($2થી $3)"),
    (r"^The return for (\d{4}-\d{2}) is due by " + D + r" for most people\.$", "મોટા ભાગના લોકો માટે $1નું રિટર્ન $2 સુધીમાં ભરવાનું છે."),
    (r"^Work out the tax: the " + _LNK + r"income tax calculator(</a>), " + _LNK + r"old or new regime(</a>) and the " + _LNK + r"advance tax calculator(</a>)\.$",
     "ટેક્સ ગણો: $1ઇન્કમ ટેક્સ કેલ્ક્યુલેટર$2, $3જૂની કે નવી વ્યવસ્થા$4 અને $5એડવાન્સ ટેક્સ કેલ્ક્યુલેટર$6."),
    (r"^Financial year (\d{4}-\d{2}): <em>assessment year (\d{4}-\d{2})</em>, under the Income-tax Act, 1961$",
     "નાણાકીય વર્ષ $1: <em>આકારણી વર્ષ $2</em>, આવકવેરા અધિનિયમ, 1961 હેઠળ"),
    (r"^Income of a financial year before 2026-27 is taxed under the 1961 Act, in the next year, the assessment year\. Returns and notices for it say AY (\d{4}-\d{2}), even when they are filed or sent after 1 April 2026\.$",
     "2026-27 પહેલાંના નાણાકીય વર્ષની આવક પર 1961ના અધિનિયમ હેઠળ, પછીના વર્ષે, એટલે કે આકારણી વર્ષમાં ટેક્સ લાગે છે. તેનાં રિટર્ન અને નોટિસમાં AY $1 લખાય છે, ભલે એ 1 એપ્રિલ 2026 પછી ભરાય કે મોકલાય."),
    (r"^A belated 2025-26 return is open until " + D + r"; a filed one can be revised until " + D + r"\.$",
     "2025-26નું મોડું રિટર્ન $1 સુધી ખુલ્લું છે; ભરેલું રિટર્ન $2 સુધી સુધારી શકાય."),
    (r"^The belated window closed on " + D + r"; a filed return can be revised until " + D + r"\.$",
     "મોડા રિટર્નનો સમય $1ના રોજ પૂરો થયો; ભરેલું રિટર્ન $2 સુધી સુધારી શકાય."),
    (r"^See " + _LNK + r"your 2025-26 options today(</a>)\.$", "$1આજે 2025-26 માટે તમારા વિકલ્પો$2 જુઓ."),
    (r"^Belated and revised returns for (\d{4}-\d{2}) have closed\. An updated return \(ITR-U\) is open until " + D + r", at extra tax\.$",
     "$1 માટે મોડું અને સુધારેલું રિટર્ન બંધ થઈ ગયાં છે. અપડેટેડ રિટર્ન (ITR-U) $2 સુધી ખુલ્લું છે, વધારાના ટેક્સ સાથે."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated \(ITR-U, which ran until " + D + r"\)\.$",
     "$1નું રિટર્ન ભરવાનો કે બદલવાનો સમય પૂરો થઈ ગયો છે: મોડું, સુધારેલું અને અપડેટેડ (ITR-U, જે $2 સુધી ખુલ્લું હતું)."),
    (r"^The windows to file or change a (\d{4}-\d{2}) return have closed: belated, revised and updated return\.$",
     "$1નું રિટર્ન ભરવાનો કે બદલવાનો સમય પૂરો થઈ ગયો છે: મોડું, સુધારેલું અને અપડેટેડ રિટર્ન."),
    (r"^See the " + _LNK + r"revised return checker(</a>) and the " + _LNK + r"updated return calculator(</a>)\.$",
     "$1સુધારેલા રિટર્નનું ચેકર$2 અને $3અપડેટેડ રિટર્ન કેલ્ક્યુલેટર$4 જુઓ."),
    (r"^For a notice about this year, see the " + _LNK + r"notice explainer(</a>)\.$", "આ વર્ષ વિશેની નોટિસ માટે $1નોટિસ સમજૂતી$2 જુઓ."),
    (r"^Checked as on " + D + r"\. Information, not advice\.$", "$1ના રોજ ચકાસ્યું. આ માહિતી છે, સલાહ નથી."),
    (r"^Financial year (\d{4}-\d{2}) is assessment year (\d{4}-\d{2}) \(Income-tax Act, 1961\)\.$", "નાણાકીય વર્ષ $1 એટલે આકારણી વર્ષ $2 (આવકવેરા અધિનિયમ, 1961)."),
    (r"^Income from " + D + r" is tax year (\d{4}-\d{2}) \(Income-tax Act, 2025, no assessment year\)\.$",
     "$1થી થયેલી આવક ટેક્સ વર્ષ $2 છે (આવકવેરા અધિનિયમ, 2025, કોઈ આકારણી વર્ષ નહીં)."),
]
