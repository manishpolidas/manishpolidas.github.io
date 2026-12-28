"""Tamil page ta/hra-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ta.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='HRA கால்குலேட்டர்',
    title=f"HRA கால்குலேட்டர் தமிழில், {Y} | {C.SITE_NAME}",
    desc='வீட்டு வாடகைப் படியின் (HRA) வரி இல்லாத பகுதியைக் கணக்கிடுங்கள்: மூன்று வரம்புகளில் மிகக் குறைவானது, பழைய, புதிய முறைகளில் அதன் விளைவு.',
    blurb='வீட்டு வாடகைப் படியின் (HRA) வரி இல்லாத பகுதி, அதனால் எவ்வளவு வரி மிச்சம்.',
    h1='HRA கால்குலேட்டர்',
    lede='அடிப்படைச் சம்பளம், HRA, வாடகை ஆகியவற்றை உள்ளிட்டு, உங்கள் வீட்டு வாடகைப் படியில் எவ்வளவு வரி இல்லாதது, பழைய முறையில் அதனால் எவ்வளவு வரி மிச்சம் என்று பாருங்கள்.',
    small='நீங்கள் கொடுத்த மாதங்களில் சம்பளம், HRA, வாடகை சமமாகப் பிரிக்கப்பட்டுள்ளன என்றும், நீங்கள் குடியிருப்பாளர் (resident) என்றும் எடுத்துக்கொள்ளப்படுகிறது. ' + SHORT,
    secs=[('மூன்று வரம்புகள்', [
        'வரி இல்லாத HRA இந்த மூன்றில் மிகக் குறைவானது: உங்களுக்குக் கிடைத்த HRA; வாடகை கழித்தல் அடிப்படைச் சம்பளம், DA-வில் 10%; அடிப்படைச் சம்பளம், DA-வில் 50% (மும்பை, டெல்லி, கொல்கத்தா, சென்னை, பெங்களூரு, ஹைதராபாத், புனே, அகமதாபாத்தில்) அல்லது 40% (மற்ற இடங்களில்).',
        'HRA-வின் இந்த விலக்கு பழைய முறையில் மட்டுமே கிடைக்கும்.',
        'ஆண்டு வாடகை ₹1 லட்சத்துக்கு மேல் இருந்தால், வீட்டு உரிமையாளரின் PAN-ஐ முதலாளியிடம் கொடுக்க வேண்டும்.',
        'வாடகை ஒப்பந்தம் (rent agreement), வாடகை ரசீதுகள் அல்லது வங்கிப் பதிவுகளைப் பத்திரமாக வையுங்கள்.'])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Compare the old and new regime":
        "பழைய முறையையும் புதிய முறையையும் ஒப்பிடுங்கள்",
    "Needs your gross salary":
        "உங்கள் மொத்தச் சம்பளம் தேவை",
    "DA, rent that changed or part of the year, and who your landlord is, for a proof list":
        "DA, மாறிய அல்லது ஆண்டின் ஒரு பகுதிக்கான வாடகை, வீட்டு உரிமையாளர் யார் என்பது, சான்றுகளின் பட்டியலுக்கு",
})
