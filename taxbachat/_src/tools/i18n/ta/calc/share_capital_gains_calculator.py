"""Tamil page ta/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ('<b>வாரிசுரிமை அல்லது பரிசு.</b> உங்கள் அடக்கவிலை முந்தைய உரிமையாளர் கொடுத்தது, அவர் வைத்திருந்த காலமும் உங்களுடையதாகக் கணக்கிடப்படும் (வருமான வரிச் சட்டம், 2025, பிரிவு 73(1), அட்டவணை வரிசை 1; பிரிவுகள் 2(101)(c), 90(9)-(10); பழைய பிரிவுகள் 49(1), 2(42A)). 31 ஜனவரி 2018 விதி முந்தைய உரிமையாளர் வாங்கிய தேதியிலிருந்து பொருந்தும்.')
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on ta/<slug>/ only advance-tax-calculator has a Tamil page, so the other two go up a level.
_NEXT_HI = ('<b>அடுத்து என்ன செய்வது:</b> <a href="../advance-tax-calculator/">ஆதாயத்துக்கு முன்கூட்டிய வரி வரலாம்</a> · <a hreflang="en-IN" href="../../which-itr-form/">எந்த ITR படிவம்? (குறுகிய கால ஆதாயம், அல்லது ₹1.25 லட்சத்துக்கு மேல் நீண்ட கால ஆதாயம் இருந்தால் பொதுவாக ITR-2)</a> · <a hreflang="en-IN" href="../../capital-gains-statement-analyser/">ப்ரோக்கர் அறிக்கை உள்ளதா?</a>')

PAGE = dict(
    name='பங்கு மூலதன ஆதாய (capital gains) கால்குலேட்டர்',
    title=f"பங்கு மூலதன ஆதாய கால்குலேட்டர்: STCG, LTCG, ₹1.25 லட்சம் விலக்கு, தமிழில், {Y} | {C.SITE_NAME}",
    desc='விற்ற பங்குகளை உள்ளிடுங்கள்: ஒவ்வொரு விற்பனையின் ஆதாயம் அல்லது நஷ்டம், குறுகிய கால அல்லது நீண்ட கால, ₹1.25 லட்சம் வரி இல்லாத வரம்பு, 2018 அடக்கவிலை விதி, உங்கள் பிற வருமானத்துக்கு மேல் வரும் வரி.',
    blurb='விற்ற பங்குகளின் ஆதாயம் அல்லது நஷ்டம், குறுகிய கால அல்லது நீண்ட கால, ₹1.25 லட்சம் விலக்கு, வரி.',
    h1='பங்கு மூலதன ஆதாய (capital gains) கால்குலேட்டர்',
    lede='நீங்கள் விற்ற பங்குகளை உள்ளிடுங்கள்: எப்போது வாங்கினீர்கள், எப்போது விற்றீர்கள், எத்தனை, இரண்டு விலைகளும். ஒவ்வொரு விற்பனையின் ஆதாயம் அல்லது நஷ்டம், அது குறுகிய காலமா நீண்ட காலமா, அதில் எவ்வளவு வரி இல்லாதது, உங்கள் பிற வருமானத்துக்கு மேல் அதற்கு எவ்வளவு வரி என்று தெரியும்.',
    small='பங்குகள் இந்திய எக்ஸ்சேஞ்சில் STT கட்டி விற்கப்பட்டன, நீங்கள் அவற்றை வர்த்தகராக அல்ல, முதலீட்டாளராக வைத்திருக்கிறீர்கள், உங்கள் எல்லா விற்பனைகளும் ஒரே வரி ஆண்டில் உள்ளன என்று எடுத்துக்கொள்ளப்படுகிறது. விகிதங்கள் 23 ஜூலை 2024 முதலான விற்பனைகளுக்கு. ' + SHORT,
    secs=[('பங்குகளுக்கு வரி எப்படிக் கணக்கிடப்படுகிறது', [
        'ஆதாயம்: விற்பனைத் தொகை, கழித்தல் விற்கும்போது தரகு, பிற கட்டணங்கள், கழித்தல் பங்குகளின் அடக்கவிலை (வாங்கும் கட்டணங்கள் உட்பட). STT கழிக்கப்படாது.',
        'எத்தனை மாதங்கள் வைத்திருந்தீர்கள்: பட்டியலிடப்பட்ட (listed) பங்குகளை 12 மாதங்களுக்கு மேல் வைத்திருந்தால் நீண்ட காலம், பட்டியலிடப்படாதவை (unlisted) 24 மாதங்களுக்கு மேல். காலத்தின் சரியான கடைசி நாளில் விற்பது இன்னும் குறுகிய காலமே.',
        '2018 விதி: 1 பிப்ரவரி 2018-க்கு முன் வாங்கிய பட்டியலிடப்பட்ட பங்குகளின் அடக்கவிலை, நீங்கள் கொடுத்த விலை, (31 ஜனவரி 2018 விலை, விற்ற விலை இவற்றில் குறைவானது) ஆகிய இரண்டில் அதிகமானது.',
        'நஷ்டச் சரிக்கட்டல்: குறுகிய கால நஷ்டம் எந்த ஆதாயத்திலிருந்தும் கழிக்கப்படும், நீண்ட கால நஷ்டம் நீண்ட கால ஆதாயத்திலிருந்து மட்டும். மீதமுள்ள நஷ்டம், ரிட்டர்ன் உரிய நேரத்தில் தாக்கல் செய்யப்பட்டிருந்தால், 8 ஆண்டுகள் வரை கொண்டு செல்லப்படும்.',
        '₹1.25 லட்சம் விலக்கு: பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளின் நீண்ட கால ஆதாயத்தில் முதல் ₹1,25,000-க்கு ஒவ்வொரு ஆண்டும் வரி இல்லை. இது ஆண்டின் எல்லா விற்பனைகளுக்கும் நிதிகளுக்கும் ஒரே வரம்பு.',
        'வரி: பட்டியலிடப்பட்ட பங்குகளின் குறுகிய கால ஆதாயத்துக்கு 20%, நீண்ட கால ஆதாயத்துக்கு 12.5%. பட்டியலிடப்படாத பங்குகளின் குறுகிய கால ஆதாயம் உங்கள் வருமானத்துடன் சேர்ந்து அடுக்கு விகிதத்தில். பிறகு கூடுதல் கட்டணம் (surcharge), இந்த ஆதாயங்களுக்கு 15% வரை, 4% செஸ் (cess).']),
          ('கவனிக்க', [
        '₹1.25 லட்சம், 2018 விதி, கூடுதல் கட்டணத்தின் 15% வரம்பு ஆகியவை பழைய, புதிய இரண்டு முறைகளிலும் ஒன்றே. புதிய முறையில் 87A தள்ளுபடி (rebate) இந்த ஆதாயங்களின் வரியைக் குறைக்காது.',
        'குடியிருப்பாளரின் பிற வருமானம் அடிப்படை விலக்கு வரம்புக்குக் குறைவாக இருந்தால், மீதமுள்ள பகுதி முதலில் ஆதாயத்திலிருந்து கழிக்கப்படும்.',
        'டீமேட் கணக்கின் பங்குகள் வாங்கிய வரிசையிலேயே விற்கப்பட்டதாகக் கருதப்படும் (முதலில் வந்தது, முதலில் போகும்). பல நாட்களில் வாங்கியிருந்தால் ஒவ்வொரு தொகுதிக்கும் தனி வரிசை உள்ளிடுங்கள்.',
        'வாரிசுரிமை அல்லது பரிசாகக் கிடைத்த பங்குகள்: முந்தைய உரிமையாளரின் அடக்கவிலையும் அவர் வைத்திருந்த காலமும் உங்களுடையதாகக் கணக்கிடப்படும்.',
        'இன்ட்ராடே, F&O வர்த்தகங்கள் வணிக வருமானம், மூலதன ஆதாயம் அல்ல. 2026-27 முதல் கம்பெனியின் பங்குத் திரும்பவாங்கலும் (buyback) மூலதன ஆதாயமே: அதைத் திரும்பவாங்கல் விலையில் விற்பனையாக உள்ளிடுங்கள்.'])])

W = {
    "Jan": 'ஜன', "Feb": 'பிப்', "Mar": 'மார்', "Apr": 'ஏப்', "Jun": 'ஜூன்', "Jul": 'ஜூலை', "Aug": 'ஆக',
    "Sep": 'செப்', "Oct": 'அக்', "Nov": 'நவ', "Dec": 'டிச',
    "the purchase date": 'வாங்கிய தேதி', "the sale date": 'விற்ற தேதி', "the quantity": 'எண்ணிக்கை',
    "the buy price": 'வாங்கிய விலை', "the sell price": 'விற்ற விலை',
    "long-term, 12.5% over ₹1.25 lakh": 'நீண்ட கால, ₹1.25 லட்சத்துக்கு மேல் 12.5%', "short-term, 20%": 'குறுகிய கால, 20%',
    "long-term, 12.5%": 'நீண்ட கால, 12.5%', "short-term, slab rate": 'குறுகிய கால, அடுக்கு விகிதம்',
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": 'அவை உங்களுக்கு எப்படிக் கிடைத்தன',
    "Did you buy the shares you sold, or inherit them?": 'நீங்கள் விற்ற பங்குகளை வாங்கினீர்களா, அல்லது வாரிசுரிமையில் பெற்றீர்களா?',
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        '<b>வாங்கினேன்</b>: உங்கள் சொந்த வாங்கிய தேதியையும் விலையையும் உள்ளிடுங்கள். <b>வாரிசுரிமை, பரிசு அல்லது உயில் மூலம் கிடைத்தது</b>: முந்தைய உரிமையாளரின் வாங்கிய தேதியையும் அடக்கவிலையையும் உள்ளிடுங்கள், ஏனெனில் அவர் வைத்திருந்த காலமும் அடக்கவிலையும் உங்களுடையதாகக் கணக்கிடப்படும்.',
    "Bought them": 'வாங்கினேன்', "Inherited, or got by gift or will": 'வாரிசுரிமை, பரிசு அல்லது உயில் மூலம் கிடைத்தது',
    "Your sales": 'உங்கள் விற்பனைகள்', "Sale": 'விற்பனை',
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        'நீங்கள் விற்ற ஒவ்வொரு வாங்குதலுக்கும் ஒரு வரிசை. வெவ்வேறு நாட்களில் வாங்கிய பங்குகளை விற்றீர்களா? ஒவ்வொரு நாளுக்கும் ஒரு வரிசை சேர்க்கவும்.',
    "Share name": 'பங்கின் பெயர்', "Optional, to tell the sales apart": 'விருப்பத்தேர்வு, விற்பனைகளை வேறுபடுத்திப் பார்க்க',
    "Kind of share": 'பங்கின் வகை', "Listed share, bought and sold on an exchange": 'பட்டியலிடப்பட்ட பங்கு, எக்ஸ்சேஞ்சில் வாங்கி விற்றது',
    "Listed share, STT not paid when you bought it": 'பட்டியலிடப்பட்ட பங்கு, வாங்கும்போது STT கட்டப்படவில்லை', "Unlisted share": 'பட்டியலிடப்படாத பங்கு',
    "Bought on": 'வாங்கிய நாள்', "Sold on": 'விற்ற நாள்', "Quantity": 'எண்ணிக்கை', "Number of shares sold": 'விற்ற பங்குகளின் எண்ணிக்கை',
    "Buy price a share": 'ஒரு பங்கின் வாங்கிய விலை', "₹, without charges. 0 for bonus shares.": '₹, கட்டணங்கள் இல்லாமல். போனஸ் பங்குகளுக்கு 0.',
    "Sell price a share": 'ஒரு பங்கின் விற்ற விலை', "₹, without charges": '₹, கட்டணங்கள் இல்லாமல்',
    "Charges and the 2018 price": 'கட்டணங்களும் 2018 விலையும்',
    "Charges when buying": 'வாங்கும்போது கட்டணங்கள்', "Brokerage, stamp duty, GST on them. Leave out STT.": 'தரகு (brokerage), முத்திரைக் கட்டணம், அவற்றின் மீதான GST. STT-ஐச் சேர்க்க வேண்டாம்.',
    "Charges when selling": 'விற்கும்போது கட்டணங்கள்', "Brokerage, DP charges, GST on them. Leave out STT.": 'தரகு, DP கட்டணங்கள், அவற்றின் மீதான GST. STT-ஐச் சேர்க்க வேண்டாம்.',
    "Price on 31 January 2018 a share": '31 ஜனவரி 2018 அன்று ஒரு பங்கின் விலை',
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        '1 பிப்ரவரி 2018-க்கு முன் வாங்கிய பட்டியலிடப்பட்ட பங்குகளுக்கு மட்டும்: அன்று குறிப்பிடப்பட்ட அதிகபட்ச விலை',
    "Add another sale": 'மற்றொரு விற்பனையைச் சேர்க்கவும்',
    "Your income": 'உங்கள் வருமானம்', "Your other taxable income this year": 'இந்த ஆண்டு உங்கள் பிற வரிக்குட்பட்ட வருமானம்',
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        'கழிவுகளுக்குப் பிறகு சம்பளம், வட்டி, வாடகை போன்றவை, இந்த ஆதாயங்கள் இல்லாமல். இல்லையெனில் 0.',
    "Tax regime": 'வரி முறை',     "Where you live for tax": 'வரிக்காக நீங்கள் எங்கே வசிக்கிறீர்கள்',
    "The rest of your year": 'உங்கள் ஆண்டின் மீதி',
    "Other long-term gains on listed shares and equity funds this year": 'இந்த ஆண்டு பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளில் பிற நீண்ட கால ஆதாயங்கள்',
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": 'வேறு இடத்தில் விற்றவை. ₹1.25 லட்சம் வரி இல்லாத வரம்பு இவை அனைத்துக்கும் பொதுவானது.',
    "Other short-term gains on listed shares and equity funds this year": 'இந்த ஆண்டு பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளில் பிற குறுகிய கால ஆதாயங்கள்',
    "Taxed at 20%": '20% வரி',
    "Long-term capital losses brought forward": 'கொண்டு வந்த நீண்ட கால மூலதன நஷ்டங்கள்',
    "From returns for the last 8 years, filed on time": 'கடந்த 8 ஆண்டுகளில் உரிய நேரத்தில் தாக்கல் செய்த ரிட்டர்ன்களிலிருந்து',
    "Short-term capital losses brought forward": 'கொண்டு வந்த குறுகிய கால மூலதன நஷ்டங்கள்',
    "Can meet any capital gain": 'எந்த மூலதன ஆதாயத்துக்கு எதிராகவும் சரிக்கட்டலாம்',
    "Previous owner’s purchase date": 'முந்தைய உரிமையாளர் வாங்கிய தேதி', "Previous owner’s cost a share": 'முந்தைய உரிமையாளரின் ஒரு பங்கு அடக்கவிலை',
    "Previous owner’s charges when buying": 'முந்தைய உரிமையாளர் வாங்கும்போது கட்டணங்கள்',
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": 'ஆதாயத்தையும் வரியையும் பார்க்க ஒரு விற்பனையைச் சேர்க்கவும்.',
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": 'ஒரு விற்பனையைச் சேர்க்கவும்: வாங்கிய, விற்ற தேதிகள், எண்ணிக்கை, இரண்டு விலைகள்.',
    "No tax": 'வரி இல்லை', "<em>No tax</em> on these sales": 'இந்த விற்பனைகளுக்கு <em>வரி இல்லை</em>',
    "Losses cancel the gains.": 'நஷ்டங்கள் ஆதாயங்களைச் சரிசெய்துவிடுகின்றன.',
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        'இந்த ஆதாயங்கள் பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளின் நீண்ட கால ஆதாயங்கள், ஆண்டுக்கு வரி இல்லாத ₹1.25 லட்சத்துக்குள்.',
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        'உங்கள் பிற வருமானம் குறைவாக இருப்பதால், பயன்படுத்தப்படாத அடிப்படை விலக்கு அல்லது தள்ளுபடி வரியை ஈடுசெய்கிறது.',
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        'பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளில் உங்கள் நீண்ட கால ஆதாயங்கள் ₹1.25 லட்சம் வரி இல்லாத வரம்புக்குள் உள்ளன.',
    "Held": 'வைத்திருந்த காலம்', "Taxed as": 'வரி வகை', "Cost": 'அடக்கவிலை', "Sale value less charges": 'விற்பனை மதிப்பு கழித்தல் கட்டணங்கள்', "Gain or loss": 'ஆதாயம் அல்லது நஷ்டம்',
    "Short-term, listed shares (20%)": 'குறுகிய கால, பட்டியலிடப்பட்ட பங்குகள் (20%)', "Short-term, unlisted shares (your slab rate)": 'குறுகிய கால, பட்டியலிடப்படாத பங்குகள் (உங்கள் அடுக்கு விகிதம்)',
    "Long-term, listed shares": 'நீண்ட கால, பட்டியலிடப்பட்ட பங்குகள்', "Long-term, unlisted shares (12.5%)": 'நீண்ட கால, பட்டியலிடப்படாத பங்குகள் (12.5%)',
    "Long-term, 12.5% over ₹1.25 lakh": 'நீண்ட கால, ₹1.25 லட்சத்துக்கு மேல் 12.5%', "Short-term, 20%": 'குறுகிய கால, 20%',
    "Long-term, 12.5%": 'நீண்ட கால, 12.5%', "Short-term, slab rate": 'குறுகிய கால, அடுக்கு விகிதம்',
    "Of which tax-free, up to ₹1.25 lakh a year": 'அதில் வரி இல்லாதது, ஆண்டுக்கு ₹1.25 லட்சம் வரை',
    "Your tax with these gains": 'இந்த ஆதாயங்களுடன் உங்கள் வரி', "Your tax without them": 'அவை இல்லாமல் உங்கள் வரி', "Extra tax": 'கூடுதல் வரி',
    "Next steps:": 'அடுத்த படிகள்:', "Gains can mean advance tax": 'ஆதாயங்களுக்கு முன்கூட்டிய வரி வரலாம்',
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        'எந்த ITR படிவம்? (குறுகிய கால ஆதாயங்கள், அல்லது ₹1.25 லட்சத்துக்கு மேல் நீண்ட கால ஆதாயங்கள் இருந்தால் பொதுவாக ITR-2)',
    "Got a broker statement?": 'ப்ரோக்கர் அறிக்கை உள்ளதா?',
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": 'வாரிசுரிமை அல்லது பரிசு.', _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        '“கட்டணங்களும் 2018 விலையும்” என்பதன் கீழ் 31 ஜனவரி 2018 அன்றைய அதிகபட்ச விலையைச் சேர்த்தால் உங்கள் அடக்கவிலை உயரலாம், அது ஆதாயத்தைக் குறைக்கும்.',
    "Other gains you entered": 'நீங்கள் உள்ளிட்ட பிற ஆதாயங்கள்', "Losses set off": 'சரிக்கட்டிய நஷ்டங்கள்',
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        'குறுகிய கால நஷ்டம் எந்த ஆதாயத்தையும் சரிக்கட்டும், நீண்ட கால நஷ்டம் நீண்ட கால ஆதாயங்களை மட்டும். கொண்டு வந்த நஷ்டங்களும் அதே போல.',
    "Tax-free long-term gains on listed shares and equity funds": 'பட்டியலிடப்பட்ட பங்குகள், பங்கு நிதிகளில் வரி இல்லாத நீண்ட கால ஆதாயங்கள்',
    "Tax on your income and these gains": 'உங்கள் வருமானம், இந்த ஆதாயங்கள் மீதான வரி',
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        'அடுக்குகள், சிறப்பு விகிதங்கள், தள்ளுபடி, கூடுதல் கட்டணம், செஸ், அடுக்குக் கால்குலேட்டரின் அதே கணக்கீட்டு முறையில்',
    "Less tax without them": 'கழிக்க: அவை இல்லாமல் வரி', "Your other income, and any other gains you entered": 'உங்கள் பிற வருமானம், நீங்கள் உள்ளிட்ட பிற ஆதாயங்கள்',
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        'STT (பத்திரப் பரிவர்த்தனை வரி) ஆதாயத்திலிருந்து கழிக்கப்படாது. குறுகிய கால ஆதாயங்களுக்கு விற்பனையில் STT தேவை; பட்டியலிடப்பட்ட பங்குகளின் நீண்ட கால ஆதாயங்களுக்கு வாங்கும்போதும் தேவை, அரசு அறிவித்த விதிவிலக்குகளுடன். விகிதங்கள் 23 ஜூலை 2024 முதலான விற்பனைகளுக்கு.',
    "Bought": 'வாங்கியது', "Sold": 'விற்றது',
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", 'விற்பனை $1'),
    (r"^Trade (\d+)$", 'வர்த்தகம் $1'),
    (r"^Table: (.+) \(scrollable\)$", 'அட்டவணை: $1 (பக்கவாட்டில் நகர்த்தலாம்)'),
    (r"^1 month$", '1 மாதம்'),
    (r"^(\d+) months?$", '$1 மாதங்கள்'),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", '$1, $2'),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", '$1, $2'),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", 'விற்பனை $1 இன்னும் கணக்கில் எடுக்கப்படவில்லை: $2 சேர்க்கவும்.'),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", 'விற்பனை $1: விற்ற தேதி வாங்கிய தேதிக்கு முன் உள்ளது. இரண்டு தேதிகளையும் சரிபாருங்கள்.'),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     'விற்பனை $1, இன்றைய மூலதன ஆதாய விகிதங்கள் தொடங்கிய 23 ஜூலை 2024-க்கு முன் நடந்தது. இந்தக் கால்குலேட்டர் அந்தத் தேதி அல்லது அதற்குப் பிறகான விற்பனைகளுக்கு மட்டும்.'),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     'உங்கள் விற்பனைகள் வெவ்வேறு வரி ஆண்டுகளில் வருகின்றன ($1). ஒவ்வொரு ஆண்டுக்கும் தனி ₹1.25 லட்சம் விலக்கும் அடுக்குகளும் உண்டு, எனவே ஒரு நேரத்தில் ஓர் ஆண்டின் விற்பனைகளை மட்டும் உள்ளிடுங்கள்.'),
    (r"^Tax on these sales: <em>" + A + r"</em>$", 'இந்த விற்பனைகளுக்கு வரி: <em>$1</em>'),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", '<em>$1</em> நஷ்டம், எனவே வரி இல்லை'),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", 'இது நீங்கள் பெற்ற $2 ஆதாயத்தில் $1.'),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     'கடைசி தேதிக்குள் ரிட்டர்ன் தாக்கல் செய்தால், $1 நஷ்டம் 8 ஆண்டுகளுக்குக் கொண்டு செல்லப்படும்.'),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     'இந்த விற்பனை வரி ஆண்டு $1-க்குப் பிறகு வருகிறது; தொகைகள் $2 அடுக்குகளைப் பயன்படுத்துகின்றன.'),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", '<b>விற்பனை $1, 1 பிப்ரவரி 2018-க்கு முன் வாங்கப்பட்டது.</b> $2'),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", 'விற்பனை $1, 1 பிப்ரவரி 2018-க்கு முன் வாங்கப்பட்டது.'),
    (r"^<b>Sale (\d+):</b> (.+)$", '<b>விற்பனை $1:</b> $2'),
    (r"^Sale (\d+):$", 'விற்பனை $1:'),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     '31 ஜனவரி 2018 மதிப்பின் காரணமாக அடக்கவிலை $1-இலிருந்து $2 ஆக உயர்த்தப்படுகிறது.'),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", '<b>விற்பனை $1 நீண்ட காலத்துக்கு $2 நாள் குறைவு.</b> $3'),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", 'விற்பனை $1 நீண்ட காலத்துக்கு $2 நாள் குறைவு.'),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     '$1 அன்று அல்லது அதற்குப் பிறகு விற்றிருந்தால், ஆதாயத்துக்கு 20%-க்குப் பதிலாக 12.5% வரி.'),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", '$1; அடக்கவிலை $2. வைத்திருந்தது $3: $4.'),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", '$1 × $2 = $3 விற்பனை$4'),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", '$1 × $2 + $3 கட்டணங்கள் = $4$5'),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", ', $1 கட்டணங்கள் கழித்து'),
    (r"^, raised to " + A + r" for 31 January 2018$", ', 31 ஜனவரி 2018-க்காக $1 ஆக உயர்த்தப்பட்டது'),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", 'நீண்ட கால $1, குறுகிய கால $2. இவை அதே வரம்புகளில் கணக்கிடப்படும்.'),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", 'ஆண்டுக்கு முதல் $1 (வருமான வரிச் சட்டம், 2025-இன் பிரிவு 198; முன்பு 112A)'),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", '$1-க்கான என் பங்கு விற்பனைகளுக்கு வரி: $3 ஆதாயத்துக்கு $2.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "பட்டியலிடப்பட்டதாகக் கொள்ளப்பட்டது",
    "Regime and residence":
        "முறை, வசிப்பிடம்",
    "New, resident":
        "புதியது, குடியிருப்பாளர்",
    "Inherited, a gift?":
        "வாரிசாகக் கிடைத்ததா, பரிசா?",
})
