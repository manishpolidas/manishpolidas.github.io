"""Gujarati page gu/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.gu.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = " થોડા દિવસ વહેલા ભરો: 31 માર્ચ પછી કરેલી જમા આગલા ટેક્સ વર્ષમાં ગણાય છે."

PAGE = dict(
    name="PPF અને સુકન્યા ખાતું ચાલુ રાખો",
    title=f"PPF અને સુકન્યા સમૃદ્ધિ: 31 માર્ચ પહેલાં ઓછામાં ઓછી જમા, ગુજરાતીમાં | {C.SITE_NAME}",
    desc="PPF કે સુકન્યા સમૃદ્ધિ ખાતું બંધ ન થાય તે માટે 31 માર્ચ સુધીમાં ઓછામાં ઓછું કેટલું જમા કરવાનું છે, અને અટકેલું ખાતું ફરી ચાલુ કરવામાં કેટલું થશે.",
    blurb="31 માર્ચ સુધીમાં PPF અને સુકન્યામાં ઓછામાં ઓછી જમા, અને અટકેલું ખાતું ફરી ચાલુ કરવાનો ખર્ચ.",
    h1="31 માર્ચ પહેલાં તમારું PPF અને સુકન્યા સમૃદ્ધિ ખાતું ચાલુ રાખો",
    lede=f"PPF ખાતામાં દર ટેક્સ વર્ષે ઓછામાં ઓછા {_inr(_KP['min'])} અને સુકન્યા સમૃદ્ધિ ખાતામાં ઓછામાં ઓછા {_inr(_KS['min'])} જમા થવા જોઈએ, "
         "નહીંતર ખાતું અટકી જાય છે. તમારાં ખાતાં પસંદ કરો અને ચૂકી ગયેલાં વર્ષ નાખો: તમને આ વર્ષની ઓછામાં ઓછી જમા, ખાતું ફરી ચાલુ કરવાનો ખર્ચ, "
         "અને 31 માર્ચનું કેલેન્ડર રિમાઇન્ડર દેખાશે.",
    small="જે આખાં ટેક્સ વર્ષ (એપ્રિલથી માર્ચ)માં ઓછામાં ઓછી રકમથી ઓછું જમા થયું તે ગણ્યાં છે. આંકડા યોજનાઓના પ્રકાશિત નિયમો પરથી છે; સાચી રકમ "
          "અરજી કરો ત્યારે તમારી પોસ્ટ ઓફિસ કે બેંક ગણે છે. 31 માર્ચ સુધીના દિવસ ભારતની આજની તારીખ પરથી ગણાય છે. " + SHORT,
    secs=[("આ પેજના નિયમ", [
        f"ઓછામાં ઓછી જમા, દર ટેક્સ વર્ષે: PPF {_inr(_KP['min'])}, સુકન્યા સમૃદ્ધિ {_inr(_KS['min'])}. એક ટેક્સ વર્ષમાં વધુમાં વધુ: PPF {_inr(_KP['max'])}, સુકન્યા {_inr(_KS['max'])}.",
        "ઓછામાં ઓછી જમા ચૂકી જાઓ તો PPF ખાતું “બંધ” (discontinued) થઈ જાય છે: ફરી ચાલુ થાય ત્યાં સુધી ન લોન, ન આંશિક ઉપાડ. સુકન્યા ખાતું “ડિફૉલ્ટમાં” (under default) જાય છે.",
        f"PPFને પાકતા પહેલાં ફરી ચાલુ કરો: દરેક ચૂકેલા વર્ષના {_inr(_KP['min'])}, અને {_inr(_KP['fee'])}ની ફી.",
        f"સુકન્યાને ખાતું ખૂલ્યાના {_KS['payYears']} વર્ષની અંદર નિયમિત (regularise) કરો: દરેક ચૂકેલા વર્ષના {_inr(_KS['min'])} અને દરેક ચૂકેલા વર્ષનો "
        f"{_inr(_KS['penalty'])} દંડ.",
        f"એમ જ છોડી દો તો પણ જમા રકમ પર વ્યાજ મળતું રહે છે. પણ PPF પાકીને બંધ થાય ત્યાં સુધી તમે બીજું PPF ખાતું ખોલી શકતા નથી, અને સુકન્યા "
        f"{_KS['payYears']} વર્ષ પછી નિયમિત થઈ શકતું નથી."]),
          ("PPFની ₹50ની ફી એક વાર કે દર વર્ષે?", [
        "PPF યોજના, 2019 કહે છે કે બંધ ખાતું પાકવાના સમયગાળામાં પચાસ રૂપિયાની ફી અને દરેક ડિફૉલ્ટ વર્ષની પાંચસો રૂપિયાની ઓછામાં ઓછી જમાની બાકી રકમ સાથે ફરી ચાલુ થઈ શકે.",
        f"દરેક ચૂકેલા વર્ષના {_inr(_KP['min'])} સ્પષ્ટ છે. શબ્દોથી સ્પષ્ટ નથી કે {_inr(_KP['fee'])}ની ફી એક વાર છે કે દર વર્ષે, એટલે આ પેજ ચૂકેલી જમા બતાવે છે "
        "પણ PPFનો કુલ નહીં: ફી તમારી પોસ્ટ ઓફિસ કે બેંકને પૂછો.",
        "સુકન્યા સમૃદ્ધિનો પાઠ સ્પષ્ટ છે: દરેક ડિફૉલ્ટ વર્ષનો પચાસ રૂપિયા દંડ, એટલે તેનો કુલ બતાવાય છે.",
        "પૈસા એ જ પોસ્ટ ઓફિસ કે બેંકમાં ભરો જ્યાં ખાતું છે, લેખિત અરજી સાથે. ભરતાં પહેલાં તેમની પાસેથી રકમ પાકી કરી લો."])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": "ફરી ચાલુ કરવા જેવું કંઈ નથી. "}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": "મારું PPF ખાતું છે",
    "PPF: tax years with no deposit": "PPF: જમા વિનાનાં ટેક્સ વર્ષ",
    "Sukanya Samriddhi": "સુકન્યા સમૃદ્ધિ",
    "I have a Sukanya Samriddhi account": "મારું સુકન્યા સમૃદ્ધિ ખાતું છે",
    "Sukanya: tax years with no deposit": "સુકન્યા: જમા વિનાનાં ટેક્સ વર્ષ",
    "Full years since the account was opened": "ખાતું ખૂલ્યાને થયેલાં આખાં વર્ષ",
    "From the passbook. Needed if you missed a year": "પાસબુકમાંથી. કોઈ વર્ષ ચૂક્યા હો તો જરૂરી",
    "What to pay by 31 March": "31 માર્ચ સુધીમાં શું ભરવું",
    "PPF calculator": "PPF કેલ્ક્યુલેટર", "Sukanya Samriddhi calculator": "સુકન્યા સમૃદ્ધિ કેલ્ક્યુલેટર",
    "Track when each account matures": "દરેક ખાતું ક્યારે પાકે છે તેનો ટ્રેક રાખો",
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": "શરૂ કરવા PPF કે સુકન્યા સમૃદ્ધિ પસંદ કરો.",
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        "સુકન્યા: ચૂકેલાં વર્ષ ખાતું ખૂલ્યાને થયેલાં આખાં વર્ષથી વધુ ન હોઈ શકે.",
    "PPF: revival fee": "PPF: ફરી ચાલુ કરવાની ફી", "PPF: total to revive": "PPF: ફરી ચાલુ કરવાનો કુલ",
    "Ask your post office or bank": "તમારી પોસ્ટ ઓફિસ કે બેંકને પૂછો",
    "Sukanya: to regularise": "સુકન્યા: નિયમિત કરવા",
    "Sukanya: deposits": "સુકન્યા: જમા", "Sukanya: missed years": "સુકન્યા: ચૂકેલાં વર્ષ",
    "Can’t be regularised now": "હવે નિયમિત થઈ શકે નહીં",
    "PPF missed deposits": "PPFની ચૂકેલી જમા", "Sukanya missed deposits": "સુકન્યાની ચૂકેલી જમા", "Sukanya penalty": "સુકન્યાનો દંડ",
    "To regularise": "નિયમિત કરવા", "Missed deposits + penalty": "ચૂકેલી જમા + દંડ",
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        "તમે અરજી કરો ત્યારે તમારી પોસ્ટ ઓફિસ કે બેંક ચોક્કસ રકમ ગણે છે; ભરતાં પહેલાં તેમને પૂછો.",
    "Add a 31 March reminder to my calendar": "31 માર્ચનું રિમાઇન્ડર મારા કેલેન્ડરમાં ઉમેરો",
    "Nothing to revive.": "ફરી ચાલુ કરવા જેવું કંઈ નથી.",
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     "ગયાં વર્ષ (એપ્રિલથી માર્ચ) જેમાં $1થી ઓછું જમા થયું. ન હોય તો 0. આ વર્ષ ન ગણો"),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", "ગયાં વર્ષ જેમાં $1થી ઓછું જમા થયું. ન હોય તો 0"),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", "$1 સુધીમાં: $2; $3."),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", "$1 સુધીમાં: $2; $3"),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", "$1 સુધીમાં: $2."),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", "$1 સુધીમાં: $2"),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", "PPF: ઓછામાં ઓછા $1$2$3"),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     "PPF: આ વર્ષના $1$2$3, અને ખાતું ફરી ચાલુ કરવા $4ની ચૂકેલી જમા અને ફી"),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", "સુકન્યા: ઓછામાં ઓછા $1$2$3"),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", "સુકન્યા: $1$2$3, જેનાથી ચૂકેલાં $4 નિયમિત થાય છે"),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", "સુકન્યા: ચૂકેલાં $1 $2હવે નિયમિત થઈ શકે નહીં$3"),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", "સુકન્યા: $1કંઈ ભરવાનું નથી$2, જમાનો સમય પૂરો થઈ ગયો છે"),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1એ તારીખને $2 દિવસ બાકી છે." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1એ તારીખ કાલે છે." + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     "$1એ તારીખ આજે છે." + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", "PPF: $1 માટે ઓછામાં ઓછી"),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", "સુકન્યા: $1 માટે ઓછામાં ઓછી"),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", "PPF: ચૂકેલી જમા, $1 × $2"),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", "સુકન્યા: ચૂકેલી જમા, $1 × $2"),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", "સુકન્યા: દંડ, $1 × $2"),
    (r"^Sukanya: total by " + D + r"$", "સુકન્યા: $1 સુધીમાં કુલ"),
    (r"^Total by " + D + r"$", "$1 સુધીમાં કુલ"),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", "નિયમિત કરવા + $2 માટે $1"),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     "$1, એક વાર કે દરેક ચૂકેલા વર્ષ માટે: તમારી પોસ્ટ ઓફિસ કે બેંક પાસે ચકાસો"),
    (r"^None: deposits stop (\d+) years after opening$", "કોઈ નહીં: ખાતું ખૂલ્યાનાં $1 વર્ષ પછી જમા બંધ થાય છે"),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     "PPF: યોજના કહે છે કે ખાતું ફરી ચાલુ કરવા “પચાસ રૂપિયાની ફી, અને દરેક ડિફૉલ્ટ વર્ષની પાંચસો રૂપિયાની ઓછામાં ઓછી જમાની બાકી રકમ” લાગે છે. "
     "એમાં સ્પષ્ટ કહ્યું નથી કે $1 એક વાર છે કે દર વર્ષે, એટલે અહીં PPFનો કુલ બતાવ્યો નથી. તમારી પોસ્ટ ઓફિસ કે બેંકને પૂછો, અને ખાતું પાકે તે પહેલાં તેને ફરી ચાલુ કરો."),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     "સુકન્યામાં જમા ખાતું ખૂલ્યાથી $1 વર્ષ સુધી લેવાય છે; ચૂકેલું વર્ષ એ $2 વર્ષની અંદર જ નિયમિત થઈ શકે."),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     "ડિફૉલ્ટમાં ગયેલું સુકન્યા ખાતું ખૂલ્યાના $1 વર્ષની અંદર નિયમિત ન થાય તો પછી નિયમિત થઈ શકતું નથી. આખી રકમ, ડિફૉલ્ટ પહેલાંની જમા સહિત, ખાતું બંધ થાય ત્યાં સુધી યોજનાના દરે વ્યાજ કમાતી રહે છે."),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     "દરેક ટેક્સ વર્ષનો કુલ, ચૂકેલાં વર્ષની જમા સહિત, દરેક યોજના માટે $1ની અંદર રહે છે."),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", "PPF: ચૂકેલાં ટેક્સ વર્ષ 0થી $1 વચ્ચેની પૂર્ણ સંખ્યામાં નાખો."),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", "સુકન્યા: ચૂકેલાં ટેક્સ વર્ષ 0થી $1 વચ્ચેની પૂર્ણ સંખ્યામાં નાખો."),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", "સુકન્યા: ખાતું ખૂલ્યાને થયેલાં આખાં વર્ષ નાખો, 0થી $1."),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     "સુકન્યા: ખાતું ખૂલ્યાને થયેલાં આખાં વર્ષ નાખો. ચૂકેલું વર્ષ ખાતું ખૂલ્યાના $1 વર્ષની અંદર જ સુધારી શકાય."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: અત્યાર સુધી જમા",
    "PPF: still due":
        "PPF: હજી જમા કરવાના બાકી",
    "Sukanya: paid in so far":
        "સુકન્યા: અત્યાર સુધી જમા",
    "Sukanya: still due":
        "સુકન્યા: હજી જમા કરવાના બાકી",
})
