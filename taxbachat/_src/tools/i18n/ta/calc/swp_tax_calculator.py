"""Tamil page ta/swp-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/swp_tax.py (the form; the person fields are tools/equity.py person(), already in
share_capital_gains_calculator.py), static/t/swp-tax.js with t/eq-common.js. The rates and the ₹1.25 lakh limit in
PAGE are read from static/tax.js (taxjs.F), not typed."""
import config as C
import taxjs

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, EM as _EM, EM2 as _EM2, RATE, RS, SM as _SM

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:g}%"


_F = taxjs.F
_EX = taxjs.rupees(_F.L["ltcgExempt"]).replace("lakh", 'லட்சம்')   # ₹1.25 லட்சம்
_ST, _LT = _pc(_F.special["stcg111a"]), _pc(_F.special["ltcg112a"])   # 20%, 12.5%

PAGE = dict(
    name='SWP வரி கால்குலேட்டர்',
    title=f"SWP வரி கால்குலேட்டர்: நிதியிலிருந்து மாதாந்திரப் பணம் எடுத்தலுக்கு வரி | {C.SITE_NAME}",
    desc='மியூச்சுவல் ஃபண்டிலிருந்து மாதாந்திரப் பணம் எடுத்தலில் (SWP) ஆதாயத்துக்கு மட்டுமே வரி. ஒவ்வொரு ஆண்டின் ஆதாயம், வரி, கையில் மீதமுள்ள பணம் ஆகியவற்றை FD ஒப்பீட்டுடன் பாருங்கள்.',
    blurb='SWP-இன் ஒவ்வொரு பணம் எடுத்தலிலும் ஆதாயம், குறுகிய கால அல்லது நீண்ட கால, வரி, ஒவ்வொரு ஆண்டும் கையில் மீதம், FD ஒப்பீட்டுடன்.',
    h1='SWP வரி கால்குலேட்டர்',
    lede='முறையான பணம் எடுக்கும் திட்டத்தில் (SWP) முழுப் பணம் எடுத்தலுக்கும் அல்ல, அதற்குள் உள்ள ஆதாயத்துக்கு மட்டுமே வரி. முதலீட்டுத் தொகை, மாதாந்திரப் பணம் எடுத்தல், எதிர்பார்க்கும் வருமானம் ஆகியவற்றை உள்ளிட்டு, திட்டம் முடியும் வரை அல்லது பணம் தீரும் வரை ஆண்டு வாரியாக ஆதாயம், வரி, கைக்கு வந்த பணம் ஆகியவற்றைப் பாருங்கள்.',
    small=f"வருமானம் உங்கள் அனுமானம். உண்மையான நிதியின் NAV தினமும் மாறும், எனவே ஒவ்வொரு பணம் எடுத்தலின் ஆதாயமும் வரியும் வேறுபடும். {Y}-க்குப் பிறகான ஆண்டுகள் {Y} விகிதங்களில் கணக்கிடப்பட்டுள்ளன; உங்கள் பிற வருமானம் ஒவ்வொரு ஆண்டும் ஒன்றே என்று எடுத்துக்கொள்ளப்படுகிறது. வெளியேற்றக் கட்டணம் (exit load), STT சேர்க்கப்படவில்லை. " + SHORT,
    secs=[('SWP-க்கு வரி எப்படி விதிக்கப்படுகிறது', [
        'ஒவ்வொரு பணம் எடுத்தலும் ஒரு விற்பனை (redemption): உங்களுக்குப் பணம் தர, நிதி அந்த நாளின் NAV-இல் தேவையான யூனிட்களை விற்கிறது. யூனிட்கள் × NAV = உங்களுக்குக் கிடைத்த தொகை.',
        'பழைய யூனிட்கள் முதலில் விற்கப்படும், அதாவது முதலில் வாங்கியது முதலில் விற்கப்படும் (வருமான வரிச் சட்டம், 2025-இன் பிரிவு 67(7)(c)). SIP-இல் ஒவ்வொரு தவணையும் தனித் தொகுதி.',
        'ஒவ்வொரு பணம் எடுத்தலிலும் விற்ற யூனிட்களின் அடக்கவிலை திரும்ப வரும் உங்கள் சொந்தப் பணம்; அதற்கு வரி இல்லை. மீதிப் பகுதி மட்டுமே மூலதன ஆதாயம் (capital gain).',
        'பங்குச் சார்ந்த நிதிகள்: 12 மாதங்களுக்கு மேல் வைத்திருந்த யூனிட்கள் நீண்ட காலம். பிற ஹைப்ரிட் நிதிகள்: 24 மாதங்களுக்கு மேல். 1 ஏப்ரல் 2023 முதல் வாங்கிய கடன் நிதி யூனிட்கள்: எவ்வளவு காலம் வைத்திருந்தாலும் குறுகிய காலம் (பிரிவு 76).',
        f"ஆண்டின் எல்லா ஆதாயங்களையும் சேர்த்து உங்கள் பிற வருமானத்துக்கு மேல் வரி: பங்கு நிதிகளில் குறுகிய கால ஆதாயத்துக்கு {_ST}, நீண்ட கால ஆதாயத்துக்கு ஆண்டுக்கு {_EX}-க்கு மேல் {_LT}; பிற ஹைப்ரிட் நிதிகளுக்கு உங்கள் அடுக்கு விகிதம் அல்லது {_LT}; கடன் நிதிகளுக்கு உங்கள் அடுக்கு விகிதம்."]),
          ('SWP-க்கு ஏன் வரி குறைவாக இருக்கலாம்', [
        'தொடக்கப் பணம் எடுத்தல்களில் பெரும்பாலும் உங்கள் சொந்தப் பணமே: யூனிட்கள் அதிகம் வளராத நிலையில், ஒவ்வொரு பணம் எடுத்தலின் பெரும்பகுதி விற்ற யூனிட்களின் அடக்கவிலை, அதற்கு வரி இல்லை.',
        f"{_EX} வரம்பு ஆண்டு முழுவதற்குமானது: பங்கு நிதிகள், பட்டியலிடப்பட்ட பங்குகளின் நீண்ட கால ஆதாயங்கள், சேர்த்து, ஆண்டுக்கு {_EX} வரை வரி இல்லாதவை. 12 பணம் எடுத்தல்களாகப் பிரிந்த சிறிய SWP இதற்குள் இருக்கலாம்.",
        'FD-இன் முழு வட்டிக்கும் ஒவ்வொரு ஆண்டும் உங்கள் அடுக்கு விகிதத்தில் வரி, நீங்கள் எடுத்தாலும் எடுக்காவிட்டாலும். SWP-இல் எடுத்த தொகையின் ஆதாயத்துக்கு மட்டுமே வரி.',
        f"பங்கு நிதியின் முதல் 12 மாதங்கள் செலவானவை: 12 மாதம் அல்லது குறைவாக வைத்திருந்த யூனிட்களின் ஆதாயத்துக்கு {_ST} வரி. முதலீடு செய்து 12 மாதங்களுக்குப் பிறகு SWP தொடங்கினால் இது தவிர்க்கப்படும்."]),
          ('இதில் என்ன சேர்க்கப்படவில்லை', [
        'உண்மையான NAV தினமும் மாறும்; இங்கே வருமானம் உங்கள் அனுமானம், ஒவ்வொரு ஆண்டும் ஒன்றே.',
        f"{Y}-க்குப் பிறகான வரி விதிகள் இன்னும் தெரியாது; பிந்தைய ஆண்டுகள் {Y} அடுக்குகள், விகிதங்களில் கணக்கிடப்பட்டுள்ளன.",
        'வெளியேற்றக் கட்டணம் (exit load), STT, முத்திரைக் கட்டணம், முந்தைய ஆண்டுகளிலிருந்து கொண்டு வந்த நஷ்டம்.',
        '1 பிப்ரவரி 2018-க்கு முன் வாங்கிய யூனிட்கள் (31 ஜனவரி 2018 மதிப்பு விதி), 1 ஏப்ரல் 2023-க்கு முன் வாங்கி நீண்ட காலம் வைத்திருந்த கடன் யூனிட்கள்: இவற்றுக்கு ஆங்கிலப் பக்கத்தின் மியூச்சுவல் ஃபண்ட் வரி கால்குலேட்டரைப் பாருங்கள்.',
        'TDS: குடியிருப்பாளரின் விற்பனையில் ஃபண்ட் நிறுவனம் வரி பிடிக்காது; குடியிருப்பாளர் அல்லாதவரின் (non-resident) விற்பனையில் மூலத்தில் வரி பிடிக்கப்படும்.'])])

_SD = r"(\d{1,2} " + _SM + r" \d{4})"   # a date as the page writes it: 1 Apr 2026 (translated by the share page's pattern)
_Y2 = r"(\d{4}-\d{2})"

W = {
    " FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out.":
        ' FD: நீங்கள் உள்ளிட்ட விகிதத்தில் மாதந்தோறும் வட்டி சேர்க்கப்பட்டு, ஒவ்வொரு ஆண்டும் உங்கள் அடுக்கு விகிதத்தில் வரி; TDS சேர்க்கப்படவில்லை.',
}

E = {
    # swp-tax-calculator: the form (tools/swp_tax.py)
    "Your investment": 'உங்கள் முதலீடு', "Amount you invested": 'நீங்கள் முதலீடு செய்த தொகை',
    "The total you put in, in rupees": 'நீங்கள் போட்ட மொத்தம், ரூபாயில்',
    "How you put it in": 'எப்படி முதலீடு செய்தீர்கள்', "All at once": 'ஒரே தவணையில்', "Monthly SIP": 'மாதாந்திர SIP',
    "A SIP splits the amount into equal monthly instalments": 'SIP தொகையைச் சம மாதத் தவணைகளாகப் பிரிக்கிறது',
    "Invested on": 'முதலீடு செய்த நாள்', "For a SIP, the date of the first instalment": 'SIP-க்கு, முதல் தவணையின் தேதி',
    "SIP instalments": 'SIP தவணைகள்', "Only for a SIP: how many months it ran (1 to 120)": 'SIP-க்கு மட்டும்: எத்தனை மாதங்கள் நடந்தது (1 முதல் 120)',
    "Type of fund": 'நிதியின் வகை',
    "Check the fund’s factsheet: the law goes by what it holds, not its name":
        'நிதியின் ஃபேக்ட்ஷீட்டைப் பாருங்கள்: சட்டம் பெயரைப் பார்க்காது, அது எதில் முதலீடு செய்துள்ளது என்பதையே பார்க்கும்',
    "Equity-oriented fund: 65% or more in Indian shares (equity, index, aggressive hybrid)":
        'பங்குச் சார்ந்த நிதி: இந்தியப் பங்குகளில் 65% அல்லது அதற்கு மேல் (equity, index, aggressive hybrid)',
    "Debt fund: more than 65% in debt and money market (a specified mutual fund)":
        'கடன் நிதி (debt fund): கடன், பணச் சந்தையில் 65%-க்கு மேல் (குறிப்பிட்ட மியூச்சுவல் ஃபண்ட்)',
    "Other hybrid: less than 65% in Indian shares and not more than 65% in debt":
        'பிற ஹைப்ரிட்: இந்தியப் பங்குகளில் 65%-க்குக் குறைவு, கடனில் 65%-க்கு மேல் இல்லை',
    "The withdrawals": 'பணம் எடுத்தல்', "First withdrawal on": 'முதல் பணம் எடுக்கும் நாள்',
    "Withdrawals then come on the same day every month. Blank: the 1st of next month.":
        'பிறகு ஒவ்வொரு மாதமும் அதே நாளில் பணம் எடுக்கப்படும். காலியாக விட்டால்: அடுத்த மாதம் 1-ஆம் தேதி.',
    "Monthly withdrawal": 'மாதாந்திரப் பணம் எடுத்தல்', "₹ taken out each month": 'ஒவ்வொரு மாதமும் எடுக்கும் ₹',
    "For how many years": 'எத்தனை ஆண்டுகளுக்கு', "Up to 40": '40 வரை',
    "Assumed return a year, %": 'எதிர்பார்க்கும் ஆண்டு வருமானம், %',
    "An assumption, not a forecast: fund values rise and fall. 0 is allowed; above 50 is capped.":
        'இது ஒரு அனுமானம், கணிப்பு அல்ல: நிதி மதிப்புகள் ஏறி இறங்கும். 0 அனுமதிக்கப்படும்; 50-க்கு மேல் இருந்தால் 50 ஆகக் கட்டுப்படுத்தப்படும்.',
    "Compare with a fixed deposit": 'நிலை வைப்புடன் (FD) ஒப்பிடுங்கள்', "FD interest rate, % a year": 'FD வட்டி விகிதம், ஆண்டுக்கு %',
    "The fund’s value on the first withdrawal date put in an FD, with the same monthly withdrawal":
        'முதல் பணம் எடுக்கும் நாளில் நிதியின் மதிப்பை FD-இல் போட்டு, அதே மாதாந்திரப் பணம் எடுத்தலுடன்',
    "Your SWP, year by year": 'உங்கள் SWP, ஆண்டு வாரியாக',
    "Tax on a one-off redemption": 'ஒரே முறை மீட்பதற்கான (redemption) வரி',
    "FD, debt fund or arbitrage fund after tax": 'வரிக்குப் பிறகு FD, கடன் நிதி அல்லது ஆர்பிட்ரேஜ் நிதி',
    "Advance tax on the gains": 'ஆதாயங்களுக்கு முன்கூட்டிய வரி',
    # swp-tax-calculator: results (static/t/swp-tax.js)
    "Enter the amount you invested.": 'நீங்கள் முதலீடு செய்த தொகையை உள்ளிடுங்கள்.',
    "Add the date you invested (for a SIP, the first instalment).": 'நீங்கள் முதலீடு செய்த தேதியைச் சேர்க்கவும் (SIP என்றால், முதல் தவணை).',
    "Enter the monthly withdrawal.": 'மாதாந்திரப் பணம் எடுத்தலை உள்ளிடுங்கள்.',
    "Enter for how many years you will withdraw.": 'எத்தனை ஆண்டுகள் பணம் எடுப்பீர்கள் என்று உள்ளிடுங்கள்.',
    "Enter how many monthly SIP instalments you made.": 'எத்தனை மாதாந்திர SIP தவணைகள் கட்டினீர்கள் என்று உள்ளிடுங்கள்.',
    "Purchases before 1 February 2018 are not covered here: the 31 January 2018 value rule applies to them. Use the mutual fund tax calculator for those units.":
        '1 பிப்ரவரி 2018-க்கு முன் வாங்கியவை இங்கே சேர்க்கப்படவில்லை: அவற்றுக்கு 31 ஜனவரி 2018 மதிப்பு விதி பொருந்தும். அந்த யூனிட்களுக்கு மியூச்சுவல் ஃபண்ட் வரி கால்குலேட்டரைப் பயன்படுத்துங்கள்.',
    "The first withdrawal must come after the date you invested.": 'முதல் பணம் எடுத்தல் நீங்கள் முதலீடு செய்த தேதிக்குப் பிறகு இருக்க வேண்டும்.',
    "The first withdrawal is before 23 July 2024, when today’s capital gains rates began. This calculator covers withdrawals from that date.":
        'முதல் பணம் எடுத்தல், இன்றைய மூலதன ஆதாய விகிதங்கள் தொடங்கிய 23 ஜூலை 2024-க்கு முன் உள்ளது. இந்தக் கால்குலேட்டர் அந்தத் தேதியிலிருந்தான பணம் எடுத்தல்களுக்கு மட்டும்.',
    "<em>No tax</em> on these withdrawals": 'இந்தப் பணம் எடுத்தல்களுக்கு <em>வரி இல்லை</em>',
    "No tax on these withdrawals": 'இந்தப் பணம் எடுத்தல்களுக்கு வரி இல்லை',
    "SWP from the fund: tax": 'நிதியிலிருந்து SWP: வரி', "Taken out": 'எடுத்தது', "Left at the end": 'இறுதியில் மீதம்',
    "Tax on interest": 'வட்டிக்கு வரி',
    "Withdrawals made": 'செய்த பணம் எடுத்தல்கள்', "Total withdrawn": 'மொத்தம் எடுத்தது', "Of which your money back": 'அதில் உங்கள் பணம் திரும்ப',
    "Of which gain": 'அதில் ஆதாயம்', "Short-term gains, all years": 'குறுகிய கால ஆதாயங்கள், எல்லா ஆண்டுகளும்', "Long-term gains, all years": 'நீண்ட கால ஆதாயங்கள், எல்லா ஆண்டுகளும்',
    "Tax, all years": 'வரி, எல்லா ஆண்டுகளும்', "In hand after tax": 'வரிக்குப் பிறகு கையில்', "Left in the fund at the end": 'இறுதியில் நிதியில் மீதம்',
    "Withdrawn": 'எடுத்தது', "Your money back": 'உங்கள் பணம் திரும்ப', "Short-term gain": 'குறுகிய கால ஆதாயம்', "Long-term gain": 'நீண்ட கால ஆதாயம்',
    "FD: tax on interest": 'FD: வட்டிக்கு வரி',
    "NAV path": 'NAV போக்கு', "Units bought": 'வாங்கிய யூனிட்கள்', "Value on the first withdrawal date": 'முதல் பணம் எடுக்கும் நாளில் மதிப்பு',
    "Withdrawals": 'பணம் எடுத்தல்கள்', "Less your money back": 'கழிக்க: உங்கள் பணம் திரும்ப', "What the units sold cost": 'விற்ற யூனிட்களின் அடக்கவிலை',
    "Gains": 'ஆதாயங்கள்',
    "Extra tax on these gains on top of your other income, cess included": 'உங்கள் பிற வருமானத்துக்கு மேல் இந்த ஆதாயங்களுக்கான கூடுதல் வரி, செஸ் உட்பட',
    "With a 0% return there is no gain: every withdrawal is your own money back, so there is no tax.":
        '0% வருமானத்தில் ஆதாயம் இல்லை: ஒவ்வொரு பணம் எடுத்தலும் உங்கள் சொந்தப் பணம் திரும்ப வருவதே, எனவே வரி இல்லை.',
    "<b>Debt fund units bought from 1 April 2023</b> are taxed at your slab rate however long you hold them (section 76 of the Income-tax Act, 2025).":
        '<b>1 ஏப்ரல் 2023 முதல் வாங்கிய கடன் நிதி யூனிட்களுக்கு</b> எவ்வளவு காலம் வைத்திருந்தாலும் உங்கள் அடுக்கு விகிதத்தில் வரி (வருமான வரிச் சட்டம், 2025-இன் பிரிவு 76).',
}

P = [
    # swp-tax-calculator (static/t/swp-tax.js). The hints are joined with <br>: each part is translated on its own.
    (r"^((?:<b>\d+ withdrawals? sells?|<b>Debt fund units|Long-term gains on equity funds|<b>Here the FD|With a 0% return|Withdrawals are worked out|A return above|A SIP of up to|No first withdrawal date)[\s\S]+?)<br>([\s\S]+)$",
     "$1<br>$2"),
    # "Copy result" on a page with no tax-year line (tools.js)
    (r"^From TaxBachat: (.+)$", 'TaxBachat-இலிருந்து: $1'),
    (r"^Tax on your withdrawals: " + _EM + A + _EM2 + r"$", 'உங்கள் பணம் எடுத்தல்களுக்கு வரி: $1$2$3'),
    (r"^(You take out .+? is gain\.) (.+)$", "$1 $2"),
    (r"^(The tax is [\d.]+% of what you take out\.) (.+)$", "$1 $2"),
    (r"^You take out " + A + r" in (\d+) withdrawals?; " + A + r" of it is your own money back and " + A + r" is gain\.$",
     '$1 பணம் எடுத்தல்களில் $2 எடுக்கிறீர்கள்; அதில் $3 உங்கள் சொந்தப் பணம் திரும்ப, $4 ஆதாயம்.'),
    (r"^The tax is " + RATE + r" of what you take out\.$", 'வரி நீங்கள் எடுப்பதில் $1.'),
    (r"^The money runs out with the withdrawal on " + _SD + r"\.$", '$1 அன்று பணம் எடுப்பதோடு பணம் தீர்ந்துவிடும்.'),
    (r"^After the last withdrawal, on " + _SD + r", about " + A + r" is left in the fund\.$",
     '$1 அன்று கடைசிப் பணம் எடுத்தலுக்குப் பிறகு, நிதியில் சுமார் $2 மீதம் இருக்கும்.'),
    (r"^" + _Y2 + r" \(1 month\)$", '$1 (1 மாதம்)'),
    (r"^" + _Y2 + r" \((\d+) months\)$", '$1 ($2 மாதங்கள்)'),
    (r"^FD at " + RATE + r": tax$", '$1 விகிதத்தில் FD: வரி'),
    (r"^(\d+) \(money runs out\)$", '$1 (பணம் தீர்கிறது)'),
    (r"^<b>(\d+) withdrawals? sells? units held 12 months or less</b>, taxed at " + RATE + r"\. Units held more than 12 months are long-term\.$",
     '<b>$1 பணம் எடுத்தல்(கள்) 12 மாதம் அல்லது குறைவாக வைத்திருந்த யூனிட்களை விற்கின்றன</b>, $2 வரி. 12 மாதங்களுக்கு மேல் வைத்திருந்த யூனிட்கள் நீண்ட காலம்.'),
    (r"^<b>(\d+) withdrawals? sells? units held 24 months or less</b>, taxed at your slab rate\. Held longer, the gain is taxed at " + RATE + r"\.$",
     '<b>$1 பணம் எடுத்தல்(கள்) 24 மாதம் அல்லது குறைவாக வைத்திருந்த யூனிட்களை விற்கின்றன</b>, உங்கள் அடுக்கு விகிதத்தில் வரி. அதிக காலம் வைத்திருந்தால் ஆதாயத்துக்கு $2 வரி.'),
    (r"^Long-term gains on equity funds and listed shares up to " + RS + r" a year are tax-free, together\. Gains on shares or other funds you sell in the same year use up the same limit\.$",
     'பங்கு நிதிகள், பட்டியலிடப்பட்ட பங்குகளின் நீண்ட கால ஆதாயங்கள் ஆண்டுக்கு $1 வரை, சேர்த்து, வரி இல்லாதவை. அதே ஆண்டில் நீங்கள் விற்கும் பங்குகள் அல்லது பிற நிதிகளின் ஆதாயங்களும் அதே வரம்பைப் பயன்படுத்தும்.'),
    (r"^<b>Here the FD costs less tax\.</b> FD interest is taxed at slab rates, where the basic exemption and the rebate \(section 156, once 87A\) can wipe it out; in the new regime the rebate is limited to tax at slab rates \(section 156\(3\)\), so it does not cover tax on gains at "
     + RATE + r" and " + RATE + r"\.$",
     '<b>இங்கே FD-க்கு வரி குறைவு.</b> FD வட்டிக்கு அடுக்கு விகிதங்களில் வரி, அங்கே அடிப்படை விலக்கும் தள்ளுபடியும் (பிரிவு 156, முன்பு 87A) அதை முழுவதும் நீக்கலாம்; புதிய முறையில் தள்ளுபடி அடுக்கு விகித வரிக்கு மட்டுமே (பிரிவு 156(3)), எனவே $1, $2 விகித ஆதாய வரியை அது ஈடுசெய்யாது.'),
    (r"^Withdrawals are worked out for (\d+) years, the most this calculator covers\.$", 'இந்தக் கால்குலேட்டர் அதிகபட்சமாகக் கணக்கிடும் $1 ஆண்டுகளுக்குப் பணம் எடுத்தல்கள் கணக்கிடப்பட்டுள்ளன.'),
    (r"^A return above (\d+)% a year is not realistic; (\d+)% is used\.$", 'ஆண்டுக்கு $1%-க்கு மேலான வருமானம் நடைமுறைக்கு ஒத்ததல்ல; $2% பயன்படுத்தப்படுகிறது.'),
    (r"^A SIP of up to (\d+) instalments is covered; (\d+) are used\.$", '$1 தவணைகள் வரையிலான SIP கணக்கிடப்படும்; $2 பயன்படுத்தப்படுகின்றன.'),
    (r"^No first withdrawal date given: " + _SD + r" is used\.$", 'முதல் பணம் எடுக்கும் தேதி கொடுக்கப்படவில்லை: $1 பயன்படுத்தப்படுகிறது.'),
    (r"^The first withdrawal must come after the last SIP instalment \(" + _SD + r"\)\.$", 'முதல் பணம் எடுத்தல் கடைசி SIP தவணைக்கு ($1) பிறகு இருக்க வேண்டும்.'),
    (r"^Starts at " + A + r" a unit on " + _SD + r" and grows " + RATE + r" a year, by the day$",
     '$2 அன்று ஒரு யூனிட் $1 இல் தொடங்கி, நாள்தோறும் கணக்கிட்டு ஆண்டுக்கு $3 வளர்கிறது'),
    (r"^All on " + _SD + r"$", 'முழுவதும் $1 அன்று'),
    (r"^(\d+) instalments of " + A + r", one a month from " + _SD + r"$", '$1 தவணைகள், ஒவ்வொன்றும் $2, $3 முதல் மாதம் ஒன்று'),
    (r"^(\d+) of up to " + A + r", units sold oldest first$", '$1, ஒவ்வொன்றும் $2 வரை, பழைய யூனிட்கள் முதலில் விற்கப்படும்'),
    (r"^Short-term " + A + r", long-term " + A + r"$", 'குறுகிய கால $1, நீண்ட கால $2'),
    (r"^Tax for " + _Y2 + r"$", '$1-க்கான வரி'),
    (r"^With the " + _Y2 + r" slabs and rates\. Extra tax on these gains on top of your other income, cess included$",
     '$1 அடுக்குகள், விகிதங்களுடன். உங்கள் பிற வருமானத்துக்கு மேல் இந்த ஆதாயங்களுக்கான கூடுதல் வரி, செஸ் உட்பட'),
    (r"^The return is your assumption: a real fund’s NAV moves every day, so the gains and the tax will differ\. Years after " + _Y2
     + r" use the " + _Y2 + r" slabs and rates, and your other income is taken as the same every year\.( FD: interest added monthly at the rate you entered and taxed each year at your slab rate; TDS is left out\.|)$",
     'வருமானம் உங்கள் அனுமானம்: உண்மையான நிதியின் NAV தினமும் மாறும், எனவே ஆதாயங்களும் வரியும் வேறுபடும். $1-க்குப் பிறகான ஆண்டுகள் $2 அடுக்குகள், விகிதங்களைப் பயன்படுத்துகின்றன; உங்கள் பிற வருமானம் ஒவ்வொரு ஆண்டும் ஒன்றே என்று எடுத்துக்கொள்ளப்படுகிறது.$3'),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over 1 tax year\.$", 'என் SWP: $1 எடுத்தது, 1 வரி ஆண்டில் $2 வரி.'),
    (r"^My SWP: " + A + r" taken out, " + A + r" tax over (\d+) tax years?\.$", 'என் SWP: $1 எடுத்தது, $2 வரி ஆண்டுகளில் $3 வரி.'),
]
