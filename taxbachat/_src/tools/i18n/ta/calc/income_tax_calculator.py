"""Tamil page ta/income-tax-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ta.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='வருமான வரி கால்குலேட்டர்',
    title=f"வருமான வரி கால்குலேட்டர் தமிழில், {Y} | {C.SITE_NAME}",
    desc='சம்பளம், பிற வருமானத்தை உள்ளிடுங்கள்: பழைய, புதிய இரண்டு முறைகளிலும் உங்கள் வரி, எது குறைவு, TDS-க்குப் பிறகு இன்னும் எவ்வளவு கட்ட வேண்டும்.',
    blurb='எல்லா வகை வருமானத்திலிருந்தும் இரண்டு முறைகளிலும் உங்கள் வரி, இன்னும் எவ்வளவு கட்ட வேண்டும்.',
    h1='வருமான வரி கால்குலேட்டர்',
    lede='உங்கள் சம்பளத்தையும் பிற வருமானத்தையும் உள்ளிட்டு, ஆண்டு வரியைப் புதிய, பழைய முறைகளில் அருகருகே பாருங்கள்: எது குறைவு, ஏன், TDS-க்குப் பிறகு இன்னும் எவ்வளவு கட்ட வேண்டும். 2023-24 முதல் 2026-27 வரை.',
    small='ஒரு தனிநபருக்கு, முழு ஆண்டுத் தொகைகளுடன். மூலதன ஆதாயங்கள் இந்த ஆண்டின் நஷ்டங்களுக்குப் பிறகானவை. தாமதக் கட்டண வட்டி, கொண்டு வரப்பட்ட நஷ்டங்கள், விவசாய வருமானம் சேர்க்கப்படவில்லை. ' + SHORT,
    secs=[('இது எப்படி வேலை செய்கிறது', [
        'நீங்கள் உள்ளிட்ட தொகைகளிலிருந்து இரண்டு முறைகளிலும் தனித்தனியாக வரி கணக்கிடப்படுகிறது; குறைவாக வருவது மேலே காட்டப்படும்.',
        'புதிய முறையில் ₹75,000 நிலையான கழிவும், ₹12 லட்சம் வரையிலான வரிக்குட்பட்ட வருமானத்துக்குத் தள்ளுபடியும் (rebate) கிடைக்கும்; HRA, 80C போன்ற பெரும்பாலான கழிவுகள் கிடைக்காது.',
        'பழைய முறையில் HRA, 80C, 80D, வீட்டுக் கடன் வட்டி போன்ற கழிவுகள் கிடைக்கும்.',
        'கீழே உள்ள கணக்கில் ஒவ்வொரு படியும் காட்டப்படுகிறது, உங்கள் Form 16 உடன் ஒப்பிட்டுப் பார்க்கலாம்.'])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "About this much TDS a month, if your employer spreads it over 12 months":
        "முதலாளி இதை 12 மாதங்களுக்குப் பிரித்தால், மாதம் சுமார் இவ்வளவு TDS",
    "About this much TDS a month, if your employer spreads it over 12 months and you have told them you want the old regime":
        "முதலாளி இதை 12 மாதங்களுக்குப் பிரித்தால், மாதம் சுமார் இவ்வளவு TDS (பழைய முறை வேண்டும் என்று அவரிடம் சொல்லியிருந்தால்)",
    "Open if you are 60 or older, a non-resident, or want another year":
        "உங்களுக்கு 60 அல்லது அதற்கு மேல் வயது, நீங்கள் குடியிருப்பாளர் அல்லாதவர், அல்லது வேறு ஆண்டு வேண்டும் என்றால் திறக்கவும்",
})

# ---- Round 116: boxes worked out on another calculator (static/t/give-back.js), and the one next action (static/t/itax-income.js)
E.update({
    "Work it out from your share sales":
        "உங்கள் பங்கு விற்பனைகளிலிருந்து கணக்கிடுங்கள்",
    "Use this in the income tax calculator":
        "இதை வருமான வரி கால்குலேட்டரில் பயன்படுத்துங்கள்",
    "Filled in from the other calculator.":
        "மற்ற கால்குலேட்டரிலிருந்து நிரப்பப்பட்டது.",
    "This box already had a figure, so we left it. Add this gain yourself:":
        "இந்தப் பெட்டியில் ஏற்கெனவே ஒரு தொகை இருந்தது, எனவே அதை அப்படியே விட்டோம். இந்த ஆதாயத்தை நீங்களே சேருங்கள்:",
})
from tools.i18n.rx import A, D  # noqa: E402

P += [
    (r"^File your return by " + D + r" to get " + A + r" back\.$", "$2 திரும்பப் பெற $1-க்குள் ரிட்டர்ன் தாக்கல் செய்யுங்கள்."),
    (r"^Nothing more to pay\. File your return by " + D + r"\.$", "இனி எதுவும் கட்ட வேண்டியதில்லை. $1-க்குள் ரிட்டர்ன் தாக்கல் செய்யுங்கள்."),
]
