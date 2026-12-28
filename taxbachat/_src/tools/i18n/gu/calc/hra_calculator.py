"""Gujarati page gu/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.gu.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="HRA કેલ્ક્યુલેટર",
    title=f"HRA કેલ્ક્યુલેટર ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="ઘરભાડા ભથ્થા (HRA)નો ટેક્સ-ફ્રી ભાગ ગણો: ત્રણ મર્યાદામાંથી જે સૌથી ઓછી હોય, અને જૂની અને નવી વ્યવસ્થામાં તેની અસર.",
    blurb="ઘરભાડા ભથ્થા (HRA)નો ટેક્સ-ફ્રી ભાગ, અને તેનાથી કેટલો ટેક્સ બચે છે.",
    h1="HRA કેલ્ક્યુલેટર",
    lede="બેઝિક પગાર, HRA અને ભાડું નાખો, અને જુઓ કે તમારા ઘરભાડા ભથ્થાનો કેટલો ભાગ ટેક્સ-ફ્રી છે, અને જૂની વ્યવસ્થામાં તેનાથી કેટલો ટેક્સ બચે છે.",
    small="ધારી લીધું છે કે પગાર, HRA અને ભાડું તમે આપેલા મહિનાઓમાં સરખાં વહેંચાયેલાં છે, અને તમે નિવાસી છો. " + SHORT,
    secs=[("ત્રણ મર્યાદા", [
        "ટેક્સ-ફ્રી HRA આ ત્રણેયમાં સૌથી ઓછું હોય છે: તમને મળેલું HRA; ભાડું બાદ બેઝિક પગાર અને DAના 10%; અને બેઝિક પગાર અને DAના 50% (મુંબઈ, દિલ્હી, કોલકાતા, ચેન્નઈ, બેંગલુરુ, હૈદરાબાદ, પુણે, અમદાવાદમાં) કે 40% (બાકી બધે).",
        "HRAની આ મુક્તિ ફક્ત જૂની વ્યવસ્થામાં મળે છે.",
        "વર્ષે ₹1 લાખથી વધુ ભાડું હોય તો એમ્પ્લોયરને મકાનમાલિકનો PAN આપવો પડે છે.",
        "ભાડા કરાર (rent agreement) અને ભાડાની રસીદો કે બેંકના રેકોર્ડ સાચવી રાખો."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "જૂની અને નવી વ્યવસ્થા સરખાવો",
    "Needs your gross salary":
        "તમારો કુલ પગાર જોઈએ",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, બદલાયેલું કે વર્ષના અમુક ભાગનું ભાડું, અને મકાનમાલિક કોણ છે, પુરાવાની યાદી માટે",
})
