"""Tamil page ta/advance-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ta.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='முன்கூட்டிய வரி கால்குலேட்டர்',
    title=f"முன்கூட்டிய வரி (advance tax) கால்குலேட்டர் தமிழில், {Y} | {C.SITE_NAME}",
    desc='ஆண்டு வரியை உள்ளிட்டு, முன்கூட்டிய வரியின் (advance tax) ஒவ்வொரு தவணையையும் எப்போது, எவ்வளவு கட்ட வேண்டும், தாமதமானால் 234C வட்டி எவ்வளவு ஆகும் என்று பாருங்கள்.',
    blurb='முன்கூட்டிய வரியின் ஒவ்வொரு தவணை, அதன் தேதி, தாமதமானால் வட்டி.',
    h1='முன்கூட்டிய வரி கால்குலேட்டர்',
    lede='ஆண்டுக்கான உங்கள் வரியை உள்ளிடுங்கள், அல்லது வருமானத்திலிருந்து கணக்கிடுங்கள். முன்கூட்டிய வரியின் ஒவ்வொரு தவணையையும் எப்போது, எவ்வளவு கட்ட வேண்டும், இதுவரை எவ்வளவு கட்டியிருக்கிறீர்கள், தாமதமானால் வட்டி எவ்வளவு ஆகும் என்று பாருங்கள்.',
    small='ஆண்டு வரி பற்றிய உங்கள் கணிப்பு சரி என்று எடுத்துக்கொள்ளப்படுகிறது; வருமானம் மாறினால் மீண்டும் கணக்கிட்டு அடுத்த தவணையை மாற்றுங்கள். ' + SHORT,
    secs=[('தவணைகளும் தேதிகளும்', [
        'TDS, TCS கழித்த பிறகு ஆண்டு வரி ₹10,000 அல்லது அதற்கு மேல் வருபவர்கள் முன்கூட்டிய வரி கட்ட வேண்டும்.',
        'தவணைகள்: ஜூன் 15 (15%), செப்டம்பர் 15 (45%), டிசம்பர் 15 (75%), மார்ச் 15 (100%) வரை.',
        'வணிக வருமானம் இல்லாத 60 வயது அல்லது அதற்கு மேற்பட்ட குடியிருப்பாளர்கள் (resident) முன்கூட்டிய வரி கட்டத் தேவையில்லை.',
        'அனுமான (presumptive) வருமானம் உள்ளவர்கள் முழு முன்கூட்டிய வரியையும் மார்ச் 15-க்குள் ஒரே தவணையில் கட்டலாம்.'])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Open e-Pay Tax on the income tax e-filing portal.":
        "வருமான வரி e-filing போர்ட்டலில் e-Pay Tax-ஐத் திறக்கவும்.",
    "Pay, then keep the challan: you enter it in your return.":
        "கட்டிவிட்டு, சலானை வைத்திருங்கள்: அதை உங்கள் வருமான வரிக் கணக்கில் குறிப்பிட வேண்டும்.",
    "300, self-assessment tax":
        "300, சுய மதிப்பீட்டு வரி (self-assessment tax)",
    "100, advance tax":
        "100, முன்கூட்டிய வரி (advance tax)",
})
P += [
    (r"^How to pay (−?₹[\d,.]+)$",
     "$1 கட்டுவது எப்படி"),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\.$",
     "சலான் ITNS 280N, வரி ஆண்டு $1, மைனர் ஹெட் (minor head) $2 ஆகியவற்றைத் தேர்ந்தெடுக்கவும்."),
    (r"^Choose challan ITNS 280N, tax year (\d{4}-\d{2}) and minor head (300, self-assessment tax|100, advance tax)\. Add the interest, (−?₹[\d,.]+): (−?₹[\d,.]+) in all\.$",
     "சலான் ITNS 280N, வரி ஆண்டு $1, மைனர் ஹெட் (minor head) $2 ஆகியவற்றைத் தேர்ந்தெடுக்கவும். வட்டி $3 சேர்க்கவும்: மொத்தம் $4."),
]
