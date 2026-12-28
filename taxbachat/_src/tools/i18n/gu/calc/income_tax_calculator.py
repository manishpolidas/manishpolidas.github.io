"""Gujarati page gu/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.gu.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="ઇન્કમ ટેક્સ કેલ્ક્યુલેટર",
    title=f"ઇન્કમ ટેક્સ કેલ્ક્યુલેટર ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="પગાર અને બીજી આવક નાખો: જૂની અને નવી, બંને વ્યવસ્થામાં તમારો ટેક્સ, કઈ સસ્તી છે અને TDS પછી કેટલું ભરવાનું બાકી છે.",
    blurb="દરેક પ્રકારની આવક પર બંને વ્યવસ્થામાં તમારો ટેક્સ, અને હજી કેટલું ભરવાનું બાકી છે.",
    h1="ઇન્કમ ટેક્સ કેલ્ક્યુલેટર",
    lede="તમારો પગાર અને બાકીની આવક નાખો, અને વર્ષનો ટેક્સ નવી અને જૂની વ્યવસ્થામાં સાથે-સાથે જુઓ: કઈ સસ્તી છે, કેમ, અને TDS પછી હજી કેટલું ભરવાનું બાકી છે. 2023-24થી 2026-27 સુધી માટે.",
    small="એક વ્યક્તિ માટે, આખા વર્ષના આંકડા સાથે. કેપિટલ ગેઇન આ વર્ષના નુકસાન પછીનો છે. મોડું ભરવાનું વ્યાજ, આગળ લઈ જવાયેલું નુકસાન અને ખેતીની આવક સામેલ નથી. " + SHORT,
    secs=[("આ કેવી રીતે કામ કરે છે", [
        "તમે નાખેલા આંકડા પરથી ટેક્સ બંને વ્યવસ્થામાં અલગ-અલગ ગણાય છે, અને જેમાં ઓછો હોય તે સૌથી ઉપર દેખાય છે.",
        "નવી વ્યવસ્થામાં ₹75,000નું સ્ટાન્ડર્ડ ડિડક્શન અને ₹12 લાખ સુધીની કરપાત્ર આવક પર રિબેટ (rebate) મળે છે; HRA અને 80C જેવી મોટા ભાગની કપાતો મળતી નથી.",
        "જૂની વ્યવસ્થામાં HRA, 80C, 80D અને હોમ લોનનું વ્યાજ જેવી કપાતો મળે છે.",
        "નીચેના હિસાબમાં દરેક પગલું દેખાય છે, જેથી તમે તમારા Form 16 સાથે મેળવી શકો."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "એમ્પ્લોયર 12 મહિનામાં વહેંચે તો દર મહિને લગભગ આટલો TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "એમ્પ્લોયર 12 મહિનામાં વહેંચે તો દર મહિને લગભગ આટલો TDS (અને તમે તેમને જણાવ્યું છે કે તમને જૂની વ્યવસ્થા જોઈએ)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "તમારી ઉંમર 60 કે વધુ હોય, તમે બિન-નિવાસી હો, કે બીજું વર્ષ જોઈએ તો ખોલો",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "તમારા શેરના વેચાણ પરથી ગણો",
    "Use this in the income tax calculator":
        "આને ઇન્કમ ટેક્સ કેલ્ક્યુલેટરમાં વાપરો",
    "Filled in from the other calculator.":
        "બીજા કેલ્ક્યુલેટરમાંથી ભરેલું છે.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "આ ખાનામાં પહેલેથી એક આંકડો હતો, એટલે અમે તે રહેવા દીધો. આ નફો જાતે ઉમેરો:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 પાછા મેળવવા $1 સુધીમાં રિટર્ન ભરો."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "હવે કંઈ ભરવાનું બાકી નથી. $1 સુધીમાં રિટર્ન ભરો."),
]
