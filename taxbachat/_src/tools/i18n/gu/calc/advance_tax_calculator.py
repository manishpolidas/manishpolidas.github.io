"""Gujarati page gu/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.gu.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="એડવાન્સ ટેક્સ કેલ્ક્યુલેટર",
    title=f"એડવાન્સ ટેક્સ કેલ્ક્યુલેટર ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="વર્ષનો ટેક્સ નાખો અને જુઓ કે એડવાન્સ ટેક્સ (advance tax)નો દરેક હપ્તો ક્યારે અને કેટલો ભરવાનો છે, અને મોડું થાય તો 234Cનું વ્યાજ કેટલું થશે.",
    blurb="એડવાન્સ ટેક્સનો દરેક હપ્તો, તેની તારીખ અને મોડું થાય તો વ્યાજ.",
    h1="એડવાન્સ ટેક્સ કેલ્ક્યુલેટર",
    lede="વર્ષનો તમારો ટેક્સ નાખો, કે આવક પરથી ગણો, અને જુઓ કે એડવાન્સ ટેક્સનો દરેક હપ્તો ક્યારે અને કેટલો ભરવાનો છે, અત્યાર સુધી કેટલું ભર્યું છે, અને મોડું થાય તો વ્યાજ કેટલું થશે.",
    small="ધારી લીધું છે કે વર્ષના ટેક્સનો તમારો અંદાજ સાચો છે; આવક બદલાય તો ફરીથી ગણો અને આગલો હપ્તો બદલો. " + SHORT,
    secs=[("હપ્તા અને તારીખો", [
        "જેમનો TDS અને TCS પછી વર્ષનો ટેક્સ ₹10,000 કે વધુ થાય, તેમણે એડવાન્સ ટેક્સ ભરવાનો હોય છે.",
        "હપ્તા 15 જૂન (15%), 15 સપ્ટેમ્બર (45%), 15 ડિસેમ્બર (75%) અને 15 માર્ચ (100%) સુધીમાં છે.",
        "60 કે વધુ વર્ષના નિવાસી, જેમની ધંધાની કોઈ આવક નથી, તેમણે એડવાન્સ ટેક્સ ભરવો પડતો નથી.",
        "અંદાજિત (presumptive) આવકવાળા આખો એડવાન્સ ટેક્સ 15 માર્ચ સુધીમાં એક સાથે ભરી શકે છે."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "આવકવેરાના ઈ-ફાઇલિંગ પોર્ટલ પર e-Pay Tax ખોલો.",
    "Pay, then keep the challan: you enter it in your return.":
        "ભરો, પછી ચલણ સાચવી રાખો: તે તમારે રિટર્નમાં લખવાનું છે.",
    "300, self-assessment tax":
        "300, સેલ્ફ-એસેસમેન્ટ ટેક્સ (self-assessment tax)",
    "100, advance tax":
        "100, એડવાન્સ ટેક્સ (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 કેવી રીતે ભરવા"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "ચલણ ITNS 280N, ટેક્સ વર્ષ $1 અને માઇનર હેડ (minor head) $2 પસંદ કરો."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "ચલણ ITNS 280N, ટેક્સ વર્ષ $1 અને માઇનર હેડ (minor head) $2 પસંદ કરો. વ્યાજ $3 ઉમેરો: કુલ $4."),
]
