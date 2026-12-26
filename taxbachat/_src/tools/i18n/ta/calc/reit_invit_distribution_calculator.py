"""Tamil page ta/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/reit_invit.py (the form and the page; the TDS rate of section 393(1), Table Sl. 4(ii),
in RULES, read here too), static/t/reit-invit.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, EM, EM2, RATE
from tools.reit_invit import RULES

# The TDS rate, from the English page's data (section 393(1), Table Sl. 4(ii) of the Income-tax Act, 2025).
_F = dict(T=RULES["tds"])

PAGE = dict(
    name='REIT மற்றும் InvIT பேஅவுட்டுக்கு வரி',
    title='REIT மற்றும் InvIT பேஅவுட் வரி கணிப்பான்: வரிக்குட்பட்டது, விலக்கு மற்றும் புதிய அடக்கவிலை, தமிழில்' + " | " + C.SITE_NAME,
    desc='REIT அல்லது InvIT பேஅவுட்டை வட்டி, ஈவுத்தொகை, வாடகை, திருப்பம் எனப் பிரியுங்கள்: எதற்கு வரி, எது விலக்கு, TDS, யூனிட்டின் புதிய அடக்கவிலை.',
    blurb='REIT அல்லது InvIT பேஅவுட்டைப் பிரியுங்கள்: வரிக்குட்பட்ட பகுதி, விலக்கு பெற்ற பகுதி, TDS மற்றும் ஒரு யூனிட்டின் புதிய அடக்கவிலை.',
    h1='REIT மற்றும் InvIT பேஅவுட்: எதற்கு வரி, எதற்கு இல்லை',
    lede='REIT அல்லது InvIT உங்களுக்குப் பகுதிகளாகப் பணம் தருகிறது: வட்டி, ஈவுத்தொகை, வாடகை மற்றும் கடன் திருப்பம். ஒவ்வொரு பகுதியும் டிரஸ்ட்டில் இருந்த தன்மையையே வைத்துக்கொள்கிறது, எனவே சிலவற்றுக்கு வரி உண்டு, சிலவற்றுக்கு இல்லை. டிரஸ்ட்டின் அறிக்கையிலிருந்து பகுதிகளை உள்ளிட்டு, வரிக்குட்பட்ட மற்றும் விலக்கு பெற்ற தொகைகள், TDS, கூடுதல் வரி மற்றும் ஒரு யூனிட்டின் புதிய அடக்கவிலையைப் பாருங்கள்.',
    small='ஒவ்வொரு பகுதியும் டிரஸ்ட்டில் இருந்த தன்மையையே வைத்துக்கொள்கிறது (வருமான வரிச் சட்டம், 2025, பிரிவு 223(1)). வரிக்குட்பட்ட பகுதிகள் பிற வருவாய் மூலங்களிலிருந்து வருமானம், உங்கள் அடுக்கு விகிதத்தில்; கூடுதல் வரி என்பது அவற்றுடனும் அவை இல்லாமலும் ஆண்டின் வரியில் உள்ள வேறுபாடு, செஸ் உட்பட. குடியிருப்பாளருக்கு, 2026-27 விகிதங்களில்.' + " " + SHORT,
    secs=[
        ('கணக்கு எப்படிச் செய்யப்படுகிறது', [
            'பேஅவுட்டின் ஒவ்வொரு பகுதியும் டிரஸ்ட்டில் இருந்த தன்மையையே வைத்துக்கொள்கிறது (வருமான வரிச் சட்டம், 2025, பிரிவு 223(1)). டிரஸ்ட் தன் திட்ட நிறுவனங்களிடமிருந்து பெற்ற வட்டி, REIT நேரடியாகச் சொந்தமான சொத்திலிருந்து பெறும் வாடகை, பிரிவு 200-இன் குறைந்த விகிதத்தைத் தேர்ந்தெடுத்த நிறுவனத்தின் ஈவுத்தொகை ஆகியவை உங்கள் அடுக்கு விகிதத்தில் வரிக்குட்பட்டவை. மீதி விலக்கு பெற்றது (Schedule V, Sl. 5).',
            'கடன் அல்லது மூலதனத் திருப்பம் முதலில் வருமானம் அல்ல: அது ஒரு யூனிட்டுக்கான உங்கள் அடக்கவிலையிலிருந்து கழிக்கப்படும் (பிரிவு 72(4)). வெளியானதிலிருந்து ஒரு யூனிட்டுக்கான திருப்பங்கள் அதன் வெளியீட்டு விலையைத் தாண்டினால், மேலான பகுதிக்கு வரி: பிரிவு 92(2)(k)-இன் குறிப்பிட்ட தொகை A − B − C.',
            'டிரஸ்ட் குடியிருப்பாளரின் வட்டி, வாடகை மற்றும் வரிக்குட்பட்ட ஈவுத்தொகையில் {T}% TDS பிடிக்கிறது (பிரிவு 393(1), Table Sl. 4(ii)). கூடுதல் வரி என்பது வரிக்குட்பட்ட பகுதிகளுடனும் அவை இல்லாமலும் ஆண்டின் உங்கள் வரியில் உள்ள வேறுபாடு.'.format(**_F),
        ]),
        ('சரிபார்க்க வேண்டியவை', [
            'டிரஸ்ட்டின் அறிக்கை (Form 77) அல்லது உங்கள் AIS-இல் உள்ள பிரிவைப் பயன்படுத்துங்கள்; இந்தப் பக்கம் அதற்கு விதிகளை மட்டுமே பொருத்துகிறது. வெளியானதிலிருந்து ஒரு யூனிட்டுக்கான திருப்பங்கள் தெரியாவிட்டால் டிரஸ்ட்டிடம் கேளுங்கள்.',
            'வரி விதிக்கப்படாத திருப்பம் உங்கள் அடக்கவிலையை விட அதிகமானால் இந்தப் பக்கம் பூஜ்ஜியம் காட்டும்; மீதி எப்படி என்பது இங்கே முடிவாகவில்லை. இந்தப் பக்கம் குடியிருப்பாளர்களுக்கு; வெளிநாடுவாழ் நபருக்கு வேறு விகிதங்கள்.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'இந்த ஆண்டின் பேஅவுட்கள், உங்கள் எல்லா யூனிட்களுக்கும்',
    'Interest':
        'வட்டி',
    'From the trust’s statement (Form 77) or your AIS':
        'டிரஸ்ட்டின் அறிக்கை (Form 77) அல்லது உங்கள் AIS-இலிருந்து',
    'Dividend':
        'ஈவுத்தொகை (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'ஈவுத்தொகை தரும் நிறுவனம் பிரிவு 200-இன் குறைந்த வரி விகிதத்தைத் தேர்ந்தெடுத்ததா?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ஈவுத்தொகை வரிக்குட்பட்டதா விலக்கு பெற்றதா என்பது டிரஸ்ட்டின் அறிக்கையில் இருக்கும்',
    'Rent':
        'வாடகை',
    'REIT only: rent from property the trust owns directly':
        'REIT மட்டும்: டிரஸ்ட் நேரடியாகச் சொந்தமாக வைத்திருக்கும் சொத்தின் வாடகை',
    'Other income, exempt':
        'பிற வருமானம், விலக்கு பெற்றது',
    'Income the trust has already paid tax on':
        'டிரஸ்ட் ஏற்கெனவே வரி செலுத்திய வருமானம்',
    'Repayment of debt or capital':
        'கடன் அல்லது மூலதனத் திருப்பிச் செலுத்தல்',
    'Also called return of capital or capital reduction':
        'இதை மூலதனத் திருப்பம் (return of capital) அல்லது மூலதனக் குறைப்பு என்றும் சொல்வார்கள்',
    'Your units':
        'உங்கள் யூனிட்கள்',
    'Number of units':
        'யூனிட்களின் எண்ணிக்கை',
    'Issue price per unit':
        'ஒரு யூனிட்டின் வெளியீட்டு விலை',
    'The price at which the trust first issued the unit (in the offer document)':
        'டிரஸ்ட் யூனிட்டை முதலில் வெளியிட்ட விலை (வழங்கல் ஆவணத்தில்)',
    'Repaid per unit in earlier years':
        'முந்தைய ஆண்டுகளில் ஒரு யூனிட்டுக்குத் திருப்பித் தந்தது',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'யூனிட் வெளியானதிலிருந்து ஒவ்வொரு யூனிட்டுக்கும் கடன் அல்லது மூலதனத் திருப்பம், உங்களுக்கோ முந்தைய உரிமையாளர்களுக்கோ',
    'Taxed per unit in earlier years':
        'முந்தைய ஆண்டுகளில் ஒரு யூனிட்டுக்கு வரி விதிக்கப்பட்டது',
    'Specified sum on each unit already taxed in an earlier year':
        'ஒவ்வொரு யூனிட்டின் குறிப்பிட்ட தொகை (specified sum) முந்தைய ஆண்டில் ஏற்கெனவே வரி விதிக்கப்பட்டது',
    'Your cost per unit now':
        'இப்போது ஒரு யூனிட்டுக்கு உங்கள் அடக்கவிலை',
    'What you paid, less repayments already taken off it':
        'நீங்கள் செலுத்தியது, ஏற்கெனவே கழிக்கப்பட்ட திருப்பங்கள் போக',
    'Your other income':
        'உங்கள் பிற வருமானம்',
    'Other income for the year, after deductions':
        'ஆண்டின் பிற வருமானம், கழிவுகளுக்குப் பிறகு',
    'Salary after the standard deduction, interest and the rest':
        'நிலையான கழிவுக்குப் பிறகு சம்பளம், வட்டி மற்றும் பிற',
    'Your payout, part by part':
        'உங்கள் பேஅவுட், பகுதி பகுதியாக',
    'Enter the parts of your payout from the trust’s statement.':
        'டிரஸ்ட்டின் அறிக்கையிலிருந்து உங்கள் பேஅவுட்டின் பகுதிகளை உள்ளிடுங்கள்.',
    'Tax on dividends from companies':
        'நிறுவனங்களின் ஈவுத்தொகைக்கு வரி',
    'Short-term or long-term gain when you sell':
        'விற்கும்போது லாபம் குறுகிய காலமா நீண்ட காலமா',
    'The rules did not load. Reload the page.':
        'விதிகள் ஏற்றப்படவில்லை. பக்கத்தை மீண்டும் திறக்கவும்.',
    'The amount can’t be below zero.':
        'தொகை பூஜ்ஜியத்துக்குக் கீழே இருக்க முடியாது.',
    'Enter the number of units you hold.':
        'உங்களிடம் எத்தனை யூனிட்கள் உள்ளன என்பதை உள்ளிடுங்கள்.',
    'Enter the issue price per unit.':
        'ஒரு யூனிட்டின் வெளியீட்டு விலையை உள்ளிடுங்கள்.',
    'Dividend, taxable':
        'ஈவுத்தொகை, வரிக்குட்பட்டது',
    'Dividend, exempt':
        'ஈவுத்தொகை, விலக்கு பெற்றது',
    'Repayment taxed as specified sum':
        'குறிப்பிட்ட தொகையாக (specified sum) வரி விதிக்கப்படும் திருப்பம்',
    'Repayment that cuts your cost':
        'உங்கள் அடக்கவிலையைக் குறைக்கும் திருப்பம்',
    'Taxable in your hands':
        'உங்கள் கையில் வரிக்குட்பட்டது',
    'Exempt':
        'விலக்கு பெற்றது',
    'TDS by the trust':
        'டிரஸ்ட் பிடித்த TDS',
    'Extra tax, new regime':
        'கூடுதல் வரி, புதிய முறை',
    'Extra tax, old regime':
        'கூடுதல் வரி, பழைய முறை',
    'Repaid per unit, earlier years and this year (A)':
        'ஒரு யூனிட்டுக்குத் திருப்பம், முந்தைய ஆண்டுகளும் இந்த ஆண்டும் (A)',
    'Issue price per unit (B)':
        'ஒரு யூனிட்டின் வெளியீட்டு விலை (B)',
    'Taxed per unit in earlier years (C)':
        'முந்தைய ஆண்டுகளில் ஒரு யூனிட்டுக்கு வரி விதிக்கப்பட்டது (C)',
    'Specified sum per unit (A − B − C)':
        'ஒரு யூனிட்டின் குறிப்பிட்ட தொகை (A − B − C)',
    'Cost per unit, before':
        'ஒரு யூனிட்டின் அடக்கவிலை, முன்பு',
    'Cost per unit, after':
        'ஒரு யூனிட்டின் அடக்கவிலை, பின்பு',
    'Tax for the year':
        'ஆண்டுக்கான வரி',
    'Without the payout':
        'பேஅவுட் இல்லாமல்',
    'With the payout':
        'பேஅவுட்டுடன்',
    'Extra tax':
        'கூடுதல் வரி',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'வரி விதிக்கப்படாத திருப்பம் உங்கள் அடக்கவிலையை விட அதிகம், எனவே புதிய அடக்கவிலை பூஜ்ஜியமாகக் காட்டப்படுகிறது. மீதி எப்படிக் கணக்கிடப்படும் என்பது இந்தத் தளத்தில் முடிவாகவில்லை.',
    'Enter your cost per unit to see the new cost.':
        'புதிய அடக்கவிலையைப் பார்க்க ஒரு யூனிட்டுக்கு உங்கள் அடக்கவிலையை உள்ளிடுங்கள்.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'நிறுவனம் பிரிவு 200-ஐத் தேர்ந்தெடுக்காததால் ஈவுத்தொகைக்கு விலக்கு உண்டு. அதில் TDS பிடிக்கப்படாது.',
    'The dividend is taxed because the company chose section 200.':
        'நிறுவனம் பிரிவு 200-ஐத் தேர்ந்தெடுத்ததால் ஈவுத்தொகைக்கு வரி உண்டு.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'ஒவ்வொரு யூனிட்டுக்கும் திருப்பம் இன்னும் அதன் வெளியீட்டு விலைக்குள் உள்ளது, எனவே இந்த ஆண்டின் திருப்பத்துக்கு வரி இல்லை. அது உங்கள் அடக்கவிலையிலிருந்து கழிக்கப்படும்.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'ஒவ்வொரு யூனிட்டுக்கும் திருப்பம் அதன் வெளியீட்டு விலையைத் தாண்டிவிட்டது. அதற்கு மேலான பகுதி பிற வருவாய் மூலங்களிலிருந்து வருமானமாக வரிக்குட்பட்டது (பிரிவு 92(2)(k)); சட்டத்தின் TDS அட்டவணையில் இதற்கு வரிசை இல்லை.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'உங்கள் கையில் வரிக்குட்பட்டது: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'விலக்கு பெற்றது: $1. உங்கள் அடக்கவிலை குறைவது: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'விலக்கு பெற்றது: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'வட்டி, வாடகை மற்றும் வரிக்குட்பட்ட ஈவுத்தொகைக்கு $1 TDS (பிரிவு 393(1), Table Sl. 4(ii)), குடியிருப்பாளருக்கு. அதை உங்கள் ரிட்டர்னில் கோருங்கள்.'),
]
