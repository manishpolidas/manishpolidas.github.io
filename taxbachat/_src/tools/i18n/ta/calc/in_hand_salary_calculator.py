"""Tamil page ta/in-hand-salary-calculator/: PAGE (name, title and desc for search, blurb, and h1, lede, small and secs where the page
is built from the calculator). Its words and patterns are in ui.py and runtime.py, the shared table written
before calc/<slug>.py existed."""
import config as C

from tools.i18n.ta.ui import SHORT

Y = C.TAX_YEAR

PAGE = dict(
    name='கைக்கு வரும் சம்பளம்',
    title=f"கைக்கு வரும் சம்பளம் (in-hand salary) கால்குலேட்டர் தமிழில், {Y} | {C.SITE_NAME}",
    desc='ஆண்டு CTC-ஐ உள்ளிட்டு, PF, தொழில் வரி, வருமான வரி பிடித்த பிறகு ஒவ்வொரு மாதமும் வங்கிக் கணக்கில் எவ்வளவு வரும் என்று இரண்டு வரி முறைகளிலும் பாருங்கள்.',
    blurb='ஆண்டு CTC-இலிருந்து ஒவ்வொரு மாதமும் கைக்கு வரும் சம்பளம், இரண்டு வரி முறைகளிலும்.',
    h1='கைக்கு வரும் சம்பளம் (in-hand salary) கால்குலேட்டர்',
    lede='உங்கள் ஆண்டு CTC-ஐ உள்ளிட்டு, PF, தொழில் வரி, வருமான வரி பிடித்த பிறகு ஒவ்வொரு மாதமும் உங்கள் வங்கிக் கணக்கில் எவ்வளவு வரும் என்று புதிய, பழைய இரண்டு முறைகளிலும் பாருங்கள்.',
    small='உங்கள் வரி, ஆண்டு வரியை 12 மாதங்களுக்குச் சமமாகப் பிரித்து, நிலையான சம்பளத்தில் மட்டும் கணக்கிடப்பட்டுள்ளது. நீங்கள் குடியிருப்பாளர் (resident), 60 வயதுக்குக் குறைவானவர், இந்த வேலையைத் தவிர வேறு வருமானம் இல்லை என்று எடுத்துக்கொள்ளப்படுகிறது. ' + SHORT,
    secs=[('இது எப்படி வேலை செய்கிறது', [
        'CTC என்பது நிறுவனம் ஆண்டு முழுவதும் உங்களுக்காகச் செலவழிக்கும் மொத்தத் தொகை. இதில் முதலாளியின் PF, பணிக்கொடை ஆகியவையும் இருக்கலாம்; அவை உங்கள் கைக்கு வராது.',
        'நிலையான சம்பளத்திலிருந்து உங்கள் சொந்த PF, தொழில் வரி, வருமான வரி (TDS) கழிக்கப்படும்; மீதமிருப்பது மாதக் கைச் சம்பளம்.',
        'மாறும் சம்பளம் (போனஸ், ஊக்கத்தொகை) மாதத் தொகையில் கணக்கிடப்படாது; கிடைக்கும்போது கூடுதலாக வரும்.',
        'இறுதியான கணக்கு உங்கள் சம்பளச் சீட்டு (payslip) தான்: சில மாதங்களில் முதலாளிகள் அதிக TDS பிடிக்கலாம்.'])])

E, W, P = {}, {}, []

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Variable pay, basic pay, PF, rent or the old regime. Open it if any of these apply":
        "மாறும் சம்பளம், அடிப்படைச் சம்பளம், PF, வாடகை அல்லது பழைய முறை. இவற்றில் ஏதாவது பொருந்தினால் திறக்கவும்",
})

# ---- Round 116: the month's figures, taken to the payslip checker
E.update({
    "Compare with my payslip": "என் சம்பளச் சீட்டுடன் (payslip) ஒப்பிடுங்கள்",
})
