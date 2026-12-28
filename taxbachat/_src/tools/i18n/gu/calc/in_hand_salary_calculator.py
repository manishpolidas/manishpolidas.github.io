"""Gujarati page gu/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.gu.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name="હાથમાં આવતો પગાર",
    title=f"ઇન-હેન્ડ પગાર કેલ્ક્યુલેટર ગુજરાતીમાં, {Y} | {C.SITE_NAME}",
    desc="વાર્ષિક CTC નાખો અને જુઓ કે PF, પ્રોફેશનલ ટેક્સ અને ઇન્કમ ટેક્સ કપાયા પછી દર મહિને બેંક ખાતામાં કેટલું આવશે, બંને ટેક્સ વ્યવસ્થામાં.",
    blurb="વાર્ષિક CTC પરથી દર મહિને હાથમાં આવતો પગાર, બંને ટેક્સ વ્યવસ્થામાં.",
    h1="ઇન-હેન્ડ પગાર કેલ્ક્યુલેટર",
    lede="તમારો વાર્ષિક CTC નાખો, અને જુઓ કે PF, પ્રોફેશનલ ટેક્સ અને ઇન્કમ ટેક્સ કપાયા પછી દર મહિને તમારા બેંક ખાતામાં કેટલું આવશે, નવી અને જૂની, બંને વ્યવસ્થામાં.",
    small="તમારો ટેક્સ વર્ષના ટેક્સને 12 મહિનામાં સરખો વહેંચીને ગણ્યો છે, ફક્ત ફિક્સ પગાર પર. ધારી લીધું છે કે તમે નિવાસી છો, 60થી ઓછી ઉંમરના છો, અને આ નોકરી સિવાય કોઈ આવક નથી. " + SHORT,
    secs=[("આ કેવી રીતે કામ કરે છે", [
        "CTC એટલે કંપની વર્ષ દરમિયાન તમારી પાછળ જે કુલ રકમ ખર્ચે છે. તેમાં એમ્પ્લોયરનો PF અને ગ્રેચ્યુઇટી પણ હોઈ શકે, જે તમારા હાથમાં આવતાં નથી.",
        "ફિક્સ પગારમાંથી તમારો પોતાનો PF, પ્રોફેશનલ ટેક્સ અને ઇન્કમ ટેક્સ (TDS) કપાય છે, અને જે બચે તે મહિનાનો ઇન-હેન્ડ પગાર છે.",
        "વેરિયેબલ પગાર (બોનસ, ઇન્સેન્ટિવ) મહિનાના આંકડામાં ગણાતો નથી; એ મળે ત્યારે ઉપરથી આવે છે.",
        "છેલ્લો શબ્દ તમારી પગાર સ્લિપ (payslip)નો છે: એમ્પ્લોયર અમુક મહિનામાં વધુ TDS કાપી શકે."])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "વેરિએબલ પગાર, મૂળ પગાર, PF, ભાડું કે જૂની વ્યવસ્થા. આમાંથી કંઈ લાગુ પડે તો ખોલો",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "મારી પગાર સ્લિપ (payslip) સાથે સરખાવો",
})
