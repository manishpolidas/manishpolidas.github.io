"""Gujarati page gu/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.gu.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="31 માર્ચ પહેલાં ટેક્સ બચત",
    title=f"31 માર્ચ પહેલાં 80C અને ટેક્સ બચત, ગુજરાતીમાં | {C.SITE_NAME}",
    desc="જુઓ કે 80C, 80D અને NPSમાં હજી કેટલી જગ્યા બાકી છે, ન ભરવાથી કેટલો ટેક્સ જાય છે, અને ભરવું જૂની વ્યવસ્થામાં ફાયદાકારક છે કે નહીં.",
    blurb="80C, 80D અને NPSમાં બાકી જગ્યા, અને ન ભરવાથી ટેક્સનું નુકસાન.",
    h1="31 માર્ચ પહેલાંની ટેક્સ બચત (80C સહિત)",
    lede=f"ટેક્સ વર્ષ {Y} માટે જે પહેલેથી રોક્યું છે તે નાખો. આ પેજ દરેક મર્યાદામાં બાકી જગ્યા, દરેક ખાલી જગ્યાથી ટેક્સનું નુકસાન, અને એ ભરવાથી જૂની વ્યવસ્થા ખરેખર ફાયદામાં આવે છે કે નહીં તે બતાવે છે.",
    small=f"પગારની આવકવાળા નિવાસી વ્યક્તિ માટે, ટેક્સ વર્ષ {Y}. ગણતરી તમારા ડિવાઇસની તારીખ પરથી થાય છે. " + SHORT,
    secs=[("ધ્યાન રાખો", [
        "80Cની મર્યાદા ₹1.5 લાખ છે અને તેમાં EPF, PPF, ELSS, જીવન વીમો, બાળકોની ટ્યૂશન ફી અને હોમ લોનની મુદ્દલ ગણાય છે. 80D અને NPSની જગ્યા અલગ છે.",
        "આ બધી કપાતો ફક્ત જૂની વ્યવસ્થામાં મળે છે. નવી વ્યવસ્થા સસ્તી હોય તો ફક્ત ટેક્સ બચાવવા રોકાણ કરવાનો કોઈ ફાયદો નથી.",
        "ફક્ત ટેક્સ માટે એવું રોકાણ ન કરો જેનો લૉક-ઇન તમે સહન ન કરી શકો."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, હોમ લોન, હેલ્થ પ્રીમિયમ, NPS, ઉંમર. આમાંથી કોઈ પણ જવાબ બદલી શકે",
})
