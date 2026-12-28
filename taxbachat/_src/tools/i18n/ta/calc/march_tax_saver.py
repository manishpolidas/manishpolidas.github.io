"""Tamil page ta/march-tax-saver/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ta.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='மார்ச் 31-க்கு முன் வரி மிச்சம்',
    title=f"மார்ச் 31-க்கு முன் 80C, வரி மிச்சம், தமிழில் | {C.SITE_NAME}",
    desc='80C, 80D, NPS-இல் இன்னும் எவ்வளவு இடம் உள்ளது, நிரப்பாவிட்டால் எவ்வளவு வரி போகும், நிரப்புவது பழைய முறையில் பயனுள்ளதா என்று பாருங்கள்.',
    blurb='80C, 80D, NPS-இல் மீதமுள்ள இடம், நிரப்பாவிட்டால் வரி இழப்பு.',
    h1='மார்ச் 31-க்கு முன் வரி மிச்சம் (80C உட்பட)',
    lede=f"வரி ஆண்டு {Y}-க்கு ஏற்கனவே முதலீடு செய்ததை உள்ளிடுங்கள். ஒவ்வொரு வரம்பிலும் மீதமுள்ள இடம், ஒவ்வொரு காலி இடத்தாலும் வரும் வரி இழப்பு, இவற்றை நிரப்பினால் பழைய முறை உண்மையில் பயனுள்ளதாகுமா என்பதை இந்தப் பக்கம் காட்டுகிறது.",
    small=f"சம்பள வருமானம் உள்ள குடியிருப்பாளர் (resident) தனிநபருக்கு, வரி ஆண்டு {Y}. நாட்கள் உங்கள் சாதனத்தின் தேதியிலிருந்து கணக்கிடப்படுகின்றன. " + SHORT,
    secs=[('கவனிக்க', [
        '80C வரம்பு ₹1.5 லட்சம்; அதில் EPF, PPF, ELSS, ஆயுள் காப்பீடு, குழந்தைகளின் கல்விக் கட்டணம், வீட்டுக் கடன் அசல் ஆகியவை அடங்கும். 80D, NPS இடம் தனி.',
        'இந்தக் கழிவுகள் அனைத்தும் பழைய முறையில் மட்டுமே கிடைக்கும். புதிய முறை குறைவாக இருந்தால், வரியைச் சேமிக்க மட்டும் முதலீடு செய்வதில் பயன் இல்லை.',
        'வரிக்காக மட்டும், உங்களால் தாங்க முடியாத லாக்-இன் உள்ள முதலீட்டைச் செய்யாதீர்கள்.'])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "HRA, home loan, health premium, NPS, age. Any of these can change the answer":
        "HRA, வீட்டுக் கடன், மருத்துவக் காப்பீட்டு பிரீமியம், NPS, வயது. இவற்றில் எதுவும் முடிவை மாற்றலாம்",
})
