"""Tamil page ta/rent-arrears-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/rent_arrears.py (the form and the page; the 30% of section 23(3) in RATES, read here too),
static/t/rent-arrears.js (the results). Generated for round 64 from one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.rent_arrears import RATES

_P = f"{RATES['ded'] * 100:g}%"            # 30%: section 23(3)
_K = f"{100 - RATES['ded'] * 100:g}%"      # 70%: the part taxed

PAGE = dict(
    name="வாடகை நிலுவைக்கு வரி".format(P=_P, K=_K),
    title="வாடகை நிலுவை வரி கால்குலேட்டர் (பிரிவு 23, பழைய 25A), தமிழில்".format(P=_P, K=_K) + " | " + C.SITE_NAME,
    desc="பழைய வாடகை நிலுவை அல்லது வராத வாடகை கிடைத்ததா? {P} கழிவுக்குப் பின் வரிக்குட்பட்ட {K} பங்கையும் இரு முறைகளின் கூடுதல் வரியையும் பாருங்கள்.".format(P=_P, K=_K),
    blurb="பழைய வாடகை நிலுவை அல்லது வராத வாடகை கிடைத்ததா? {P} கழித்து வரிக்குட்பட்ட பங்கையும் ஒவ்வொரு முறையிலும் கூடுதல் வரியையும் பாருங்கள்.".format(P=_P, K=_K),
    h1="வாடகை நிலுவை வரி கால்குலேட்டர்".format(P=_P, K=_K),
    lede="பழைய வாடகையைத் தாமதமாகப் பெறும் வீட்டு உரிமையாளர்களுக்கு: வாடகை உயர்வு அல்லது தகராறுக்குப் பின் வந்த நிலுவை, அல்லது வராது என விட்டுவிட்டுப் பின்னர் வசூலான வாடகை. தொகையையும் உங்கள் பிற வருமானத்தையும் உள்ளிட்டு, எவ்வளவுக்கு வரி என்பதையும் ஒவ்வொரு முறையிலும் கூடுதல் வரியையும் பாருங்கள்.".format(P=_P, K=_K),
    small="பணம் கிடைத்த வரி ஆண்டிலேயே இந்தத் தொகைக்கு வரி, வீட்டுச் சொத்திலிருந்து வருமானமாக, நேரடி {P} கழிவுக்குப் பின் (பிரிவு 23). கூடுதல் வரி என்பது இந்தத் தொகையுடனும் இல்லாமலும் உங்கள் வரியின் வேறுபாடு, தள்ளுபடி (rebate), கூடுதல் கட்டணம் (surcharge), செஸ் உட்பட.".format(P=_P, K=_K) + " " + SHORT,
    secs=[
        ("கணக்கு எப்படி", [
            "வாடகை நிலுவை, அல்லது பின்னர் வசூலான வராத வாடகை, பணம் கிடைத்த வரி ஆண்டின் வருமானம், வாடகை எந்த ஆண்டுக்கானதோ அந்த ஆண்டின் வருமானம் அல்ல (வருமான வரிச் சட்டம், 2025, பிரிவு 23(1), பழைய 25A).".format(P=_P, K=_K),
            "எந்த ரசீதும் இல்லாமல் {P} கழிக்கப்படும் (பிரிவு 23(3)); வேறு எதுவும் கழிக்கப்படாது, கடன் வட்டியோ நகராட்சி வரியோ இல்லை. மீதி {K}-க்கு உங்கள் அடுக்கு விகிதங்களில் வரி.".format(P=_P, K=_K),
            "சொத்து இப்போது உங்களுடையதாக இல்லாவிட்டாலும் வரி உங்கள் மீதே (பிரிவு 23(2)). {P} கழிவு புதிய முறையிலும் உண்டு: பிரிவு 202(2) அதை நீக்கவில்லை.".format(P=_P, K=_K),
        ]),
        ("சரிபார்க்க வேண்டியவை", [
            "கிடைக்காத வாடகை அந்த ஆண்டின் வருமானத்திலிருந்து விலக்கப்படுவது வருமான வரி விதிகள், 2026-இன் விதி 21 நிபந்தனைகள் நிறைவேறினால் மட்டுமே: உண்மையான குத்தகை, குடியிருப்பவர் காலி செய்துவிட்டார் அல்லது காலி செய்ய நடவடிக்கை எடுக்கப்பட்டது, வசூலுக்குச் சட்ட நடவடிக்கை எடுக்கப்பட்டது அல்லது அது பயனற்றது. அப்போதே வரி விதிக்கப்பட்ட வாடகையை மீண்டும் கணக்கிட வேண்டாம்.".format(P=_P, K=_K),
            "இந்தத் தொகையை ரிட்டர்னின் Schedule HP-இல் காட்டுங்கள்; குடியிருப்பவர் செலுத்திய பதிவுகள், நீதிமன்ற அல்லது சமரச ஆவணங்களை வைத்திருங்கள்.".format(P=_P, K=_K),
        ]),
    ])

W = {}

E = {
    "The rent you got late":
        "தாமதமாகக் கிடைத்த வாடகை",
    "Arrears of rent received":
        "கிடைத்த வாடகை நிலுவை",
    "Rent for an earlier period that the tenant paid you late, such as back rent after a rent rise":
        "குடியிருப்பவர் தாமதமாகச் செலுத்திய முந்தைய காலத்து வாடகை, எடுத்துக்காட்டாக வாடகை உயர்வுக்குப் பிந்தைய நிலுவை",
    "Unpaid rent recovered":
        "வசூலான வராத வாடகை",
    "Rent you left out of an earlier year’s income as lost, and have now got back":
        "முந்தைய ஆண்டு வருமானத்திலிருந்து வராது என விலக்கி, இப்போது திரும்பக் கிடைத்த வாடகை",
    "Do you still own the property?":
        "சொத்து இன்னும் உங்களுடையதா?",
    "Sold or gifted it? The amount is still taxed in your hands.":
        "விற்றுவிட்டீர்களா அல்லது பரிசாகக் கொடுத்தீர்களா? அப்போதும் இந்தத் தொகைக்கு வரி உங்கள் மீதே.",
    "Tax on rent received late":
        "தாமதமாகக் கிடைத்த வாடகைக்கு வரி",
    "Enter the arrears or the unpaid rent you got to see the tax.":
        "வரியைப் பார்க்க, கிடைத்த வாடகை நிலுவை அல்லது வராத வாடகையை உள்ளிடுங்கள்.",
    "Tax on this year’s rent":
        "இந்த ஆண்டு வாடகைக்கு வரி",
    "With this rent, your tax for the year is the same in both regimes.":
        "இந்த வாடகையுடன், ஆண்டுக்கான உங்கள் வரி இரு முறைகளிலும் சமம்.",
    "You no longer own the property, but the amount is still your income (section 23(2)).":
        "சொத்து இப்போது உங்களுடையதல்ல, ஆனாலும் இந்தத் தொகை உங்கள் வருமானமே (பிரிவு 23(2)).",
    "Nothing else comes off this amount: not loan interest, not municipal tax.":
        "இந்தத் தொகையிலிருந்து வேறு எதுவும் கழிக்கப்படாது: கடன் வட்டியோ நகராட்சி வரியோ இல்லை.",
    "Count unpaid rent here only if it was left out of an earlier year’s income under rule 21. If it was taxed then, do not count it again.":
        "வராத வாடகையை இங்கே சேர்க்கவும், அது விதி 21-இன் கீழ் முந்தைய ஆண்டு வருமானத்திலிருந்து விலக்கப்பட்டிருந்தால் மட்டும். அப்போதே வரி விதிக்கப்பட்டிருந்தால் மீண்டும் சேர்க்க வேண்டாம்.",
    "Received":
        "கிடைத்தது",
    "Arrears and unpaid rent recovered":
        "நிலுவை மற்றும் வசூலான வராத வாடகை",
    "Section 23(3), no bills needed":
        "பிரிவு 23(3), ரசீது தேவையில்லை",
    "Taxed as income from house property":
        "வீட்டுச் சொத்திலிருந்து வருமானமாக வரிக்குட்பட்டது",
    "Extra tax, new regime":
        "கூடுதல் வரி, புதிய முறை",
    "Extra tax, old regime":
        "கூடுதல் வரி, பழைய முறை",
    "Without this rent":
        "இந்த வாடகை இல்லாமல்",
    "With this rent":
        "இந்த வாடகையுடன்",
}

P = [
    (r"^Less " + RATE + r"$",
     "$1 கழிவு"),
    (r"^Taxed as income from house property: " + EM + A + EM2 + r"$",
     "வீட்டுச் சொத்திலிருந்து வருமானமாக வரிக்குட்பட்டது: $1$2$3"),
    (r"^" + A + r" received in tax year (\d{4}-\d{2}), less " + RATE + r" \(section 23\(3\)\)\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     "வரி ஆண்டு $2-இல் $1 கிடைத்தது, $3 கழித்து (பிரிவு 23(3)). கூடுதல் வரி: புதிய முறையில் $4, பழைய முறையில் $5."),
    (r"^With this rent, your tax for the year is lower in the new regime, by " + A + r"\.$",
     "இந்த வாடகையுடன், ஆண்டுக்கான உங்கள் வரி புதிய முறையில் $1 குறைவு."),
    (r"^With this rent, your tax for the year is lower in the old regime, by " + A + r"\.$",
     "இந்த வாடகையுடன், ஆண்டுக்கான உங்கள் வரி பழைய முறையில் $1 குறைவு."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\.$",
     "வருமான வரிச் சட்டம், 2025, பிரிவு 23 இந்தத் தொகைக்கு அது கிடைத்த வரி ஆண்டில் வரி விதிக்கிறது, வீட்டுச் சொத்திலிருந்து வருமானமாக, நேரடி $1 கழிவுக்குப் பின்."),
    (r"^Section 23 of the Income-tax Act, 2025 taxes this amount in the tax year you get it, as income from house property, less a flat " + RATE + r"\. For a tax year before 2026-27 the same rule is in section 25A of the Income-tax Act, 1961\.$",
     "வருமான வரிச் சட்டம், 2025, பிரிவு 23 இந்தத் தொகைக்கு அது கிடைத்த வரி ஆண்டில் வரி விதிக்கிறது, வீட்டுச் சொத்திலிருந்து வருமானமாக, நேரடி $1 கழிவுக்குப் பின். 2026-27-க்கு முந்தைய வரி ஆண்டுக்கு இதே விதி வருமான வரிச் சட்டம், 1961, பிரிவு 25A-இல் உள்ளது."),
    (r"^Added to your income for tax year (\d{4}-\d{2})$",
     "வரி ஆண்டு $1-இன் உங்கள் வருமானத்தில் சேர்க்கப்பட்டது"),
    (r"^Tax with it " + A + r", without it " + A + r"$",
     "இதனுடன் வரி $1, இல்லாமல் $2"),
    (r"^Rent received late " + A + r" in tax year (\d{4}-\d{2}): " + A + r" taxed after " + RATE + r"\. Extra tax " + A + r" \(new regime\), " + A + r" \(old regime\)\.$",
     "தாமதமாகக் கிடைத்த வாடகை $1, வரி ஆண்டு $2: $4 கழித்து $3-க்கு வரி. கூடுதல் வரி $5 (புதிய முறை), $6 (பழைய முறை)."),
]
