"""Tamil page ta/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='லாக்-இன் உடைத்தால் வரி',
    title='முன்னதாக விற்றீர்களா, நிறுத்தினீர்களா? லாக்-இன் உடைத்தால் வரி (Schedule XV), தமிழில்' + " | " + C.SITE_NAME,
    desc='வீட்டை {H} ஆண்டுக்குள் விற்றீர்களா, பாலிசியை நிறுத்தினீர்களா, SCSS அல்லது அஞ்சலக வைப்பை உடைத்தீர்களா? மீண்டும் சேரும் கழிவு, கூடுதல் வரி, பாதுகாப்பான தேதி.'.format(**_F),
    blurb='வீடு, பாலிசி அல்லது வைப்பை முன்னதாக உடைத்தீர்களா? எவ்வளவு மீண்டும் வரிக்கு வரும், கூடுதல் வரி, பாதுகாப்பான தேதி பாருங்கள்.',
    h1='முன்னதாக விற்றீர்களா, நிறுத்தினீர்களா? எது மீண்டும் வரிக்கு வரும்',
    lede='பழைய முறையின் சில வரிச் சேமிப்புகள் நிபந்தனைகளுடன் வருகின்றன: வீட்டை மிக விரைவில் விற்றால், பாலிசியை நிறுத்தினால் அல்லது வைப்பை உடைத்தால், எடுத்த கழிவு வருமானமாகத் திரும்பும். நீங்கள் செய்ததைத் தேர்ந்தெடுத்து, தேதிகளையும் தொகைகளையும் உள்ளிட்டு, எவ்வளவு மீண்டும் சேர்கிறது, ஒவ்வொரு முறையிலும் கூடுதல் வரி, எந்தத் தேதியிலிருந்து இது பாதுகாப்பாக இருந்திருக்கும் என்று பாருங்கள்.',
    small='கழிவு அல்லது விலக்கு, நீங்கள் விற்ற, நிறுத்திய அல்லது பணம் எடுத்த வரி ஆண்டின் வருமானமாகத் திரும்பும் (Schedule XV, பத்திகள் 4, 5; பிரிவுகள் 82, 86). கூடுதல் வரி என்பது அந்த ஆண்டு இந்தத் தொகையுடனும் இல்லாமலும் உங்கள் வரியின் வேறுபாடு, தள்ளுபடி (rebate), கூடுதல் கட்டணம், செஸ் உட்பட.' + " " + SHORT,
    secs=[
        ('கணக்கு எப்படி', [
            'திரும்புவது, நீங்கள் விற்ற, நிறுத்திய அல்லது பணம் எடுத்த வரி ஆண்டின் வருமானம் (வருமான வரிச் சட்டம், 2025 Schedule XV, பத்திகள் 4, 5). உடைமை கிடைத்த வரி ஆண்டின் முடிவிலிருந்து {H} ஆண்டுகள் முடியும் முன் வீட்டை விற்றால், அதில் எடுத்த பிரிவு 123 (பழைய 80C) கழிவு ஒவ்வொன்றும் திரும்பும்.'.format(**_F),
            'ஆயுள் காப்பீட்டு பாலிசி: தொடங்கி {L} ஆண்டுக்குள் நிறுத்தினால் (ஒற்றைப் பிரீமியம்) அல்லது {L} ஆண்டு பிரீமியம் செலுத்தும் முன். UTI அல்லது LIC Mutual Fund ULIP: {U} ஆண்டு பங்களிப்புக்கு முன். அங்கீகரிக்கப்பட்ட eligible issue பங்குகள்: {S} ஆண்டுக்குள் விற்றால். SCSS அல்லது ஐந்தாண்டு அஞ்சலக வைப்பு: {D} ஆண்டுக்கு முன் எடுத்த தொகைக்கு வரி, முன்பே வரி விதிக்கப்பட்ட வட்டியைக் கழித்து. காப்பீட்டு நிறுவனத்தின் ஓய்வூதியத் திட்டம் (பழைய 80CCC): கிடைப்பது அனைத்துக்கும் வரி.'.format(**_F),
            'பிரிவு 82 அல்லது 86 விலக்கில் வாங்கிய புதிய வீட்டை {G} ஆண்டுக்குள் விற்றால்: விலக்கு மூலதன ஆதாயமாகத் திரும்பும். கூடுதல் வரி என்பது ஒவ்வொரு முறையிலும் இந்தத் தொகையுடனும் இல்லாமலும் உங்கள் வரியின் வேறுபாடு.'.format(**_F),
        ]),
        ('கவனிக்க வேண்டியவை', [
            'இந்தக் கழிவுகள் பழைய முறையில் மட்டுமே கிடைக்கும் (பிரிவு 202(2)). நீங்கள் ஒருபோதும் கழிவு எடுக்கவில்லை என்றால் எதுவும் திரும்பாது. புதிய முறையில் இந்தத் தொகை விடப்படும் என்று சட்டம் சொல்லவில்லை, எனவே இரண்டு முறைகளும் காட்டப்படுகின்றன.',
            'காப்பீட்டு நிறுவனத்தின் ULIP, Schedule XV-இல் ஆயுள் காப்பீட்டு பாலிசி, எனவே உரை {L} ஆண்டு விதியையே சுட்டுகிறது; உங்கள் காப்பீட்டு நிறுவனத்திடம் அல்லது வரி நிபுணரிடம் கேளுங்கள்.'.format(**_F),
            'வீட்டை விற்றால் வீட்டுக் கடன் வட்டி திரும்பப் பெறப்படாது. 2026-27-க்கு முந்தைய வரி ஆண்டுகளுக்கு இதே விதிகள் வருமான வரிச் சட்டம், 1961-இல் இருந்தன.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'நீங்கள் எதை விற்றீர்கள், நிறுத்தினீர்கள் அல்லது எடுத்தீர்கள்',
    'What was it?':
        'அது என்ன?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'வீட்டுக் கடனில் வாங்கிய வீடு (அசல் அல்லது முத்திரைத் தீர்வைக் கழிவு எடுத்தது)',
    'Life insurance policy, regular premiums':
        'ஆயுள் காப்பீட்டு பாலிசி, வழக்கமான பிரீமியம்',
    'Life insurance policy, single premium':
        'ஆயுள் காப்பீட்டு பாலிசி, ஒற்றைப் பிரீமியம்',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 திட்டம்) அல்லது LIC Mutual Fund ULIP',
    'Shares or debentures of an approved eligible issue':
        'அங்கீகரிக்கப்பட்ட eligible issue பங்குகள் அல்லது கடன் பத்திரங்கள்',
    'Senior Citizens’ Savings Scheme deposit':
        'மூத்த குடிமக்கள் சேமிப்புத் திட்ட (SCSS) வைப்பு',
    'Five-year post office time deposit':
        'ஐந்தாண்டு அஞ்சலக கால வைப்பு',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC அல்லது பிற காப்பீட்டு நிறுவன ஓய்வூதியத் திட்டம் (பழைய 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'வீடு விற்ற வரியைச் சேமிக்க வாங்கிய புதிய வீடு (பிரிவு 82)',
    'New house bought to save tax on another sale (section 86)':
        'வேறு விற்பனை வரியைச் சேமிக்க வாங்கிய புதிய வீடு (பிரிவு 86)',
    'Start date':
        'தொடக்கத் தேதி',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'வீடு: உடைமை கிடைத்த நாள். பாலிசி, திட்டம் அல்லது வைப்பு: தொடங்கிய நாள். பங்குகள்: பதிவேட்டில் உங்கள் பெயர் பதிவான நாள். புதிய வீடு: வாங்கிய அல்லது கட்டி முடித்த நாள்.',
    'Date you sold, stopped or withdrew':
        'விற்ற, நிறுத்திய அல்லது எடுத்த தேதி',
    'Leave it blank to see what happens if you do it today.':
        'காலியாக விட்டால் இன்று செய்தால் என்ன ஆகும் என்று காட்டும்.',
    'Years of premiums paid':
        'எத்தனை ஆண்டு பிரீமியம் செலுத்தினீர்கள்',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'வழக்கமான பிரீமியம் ஆயுள் காப்பீட்டு பாலிசி அல்லது ULIP: எத்தனை ஆண்டு பிரீமியம் செலுத்தியுள்ளீர்கள்',
    'The money':
        'தொகைகள்',
    'Deduction or exemption you claimed on it':
        'இதில் எடுத்த கழிவு அல்லது விலக்கு',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'வீடு, பாலிசி, ULIP அல்லது பங்குகள்: ஆண்டுகளாக பிரிவு 123 (பழைய 80C) கீழ் எடுத்த மொத்தக் கழிவு. புதிய வீடு: வரி செலுத்தாத மூலதன ஆதாயம்.',
    'Amount you received or withdrew':
        'கிடைத்த அல்லது எடுத்த தொகை',
    'Deposit or pension plan: what you got, interest included':
        'வைப்பு அல்லது ஓய்வூதியத் திட்டம்: கிடைத்தது, வட்டி உட்பட',
    'Interest already taxed in earlier years':
        'முந்தைய ஆண்டுகளில் வரி விதிக்கப்பட்ட வட்டி',
    'Deposit: interest you showed in earlier returns':
        'வைப்பு: முந்தைய ரிட்டர்ன்களில் காட்டிய வட்டி',
    'Did you claim the deduction on what you put in?':
        'செலுத்திய தொகைக்குக் கழிவு எடுத்தீர்களா?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'வைப்பு அல்லது ஓய்வூதியத் திட்டம்: பழைய முறையில் பிரிவு 123 (பழைய 80C அல்லது 80CCC) கழிவு',
    'Your other income that year':
        'அந்த ஆண்டு உங்கள் பிற வருமானம்',
    'What is taxed back':
        'எது மீண்டும் வரிக்கு வரும்',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'நீங்கள் எதை விற்றீர்கள், நிறுத்தினீர்கள் அல்லது எடுத்தீர்கள் என்று தேர்ந்தெடுத்து, அதன் தொடக்கத் தேதியை உள்ளிடுங்கள்.',
    'When each tax saver unlocks':
        'ஒவ்வொரு வரிச் சேமிப்பும் எப்போது விடுபடும்',
    'SCSS interest and tax':
        'SCSS வட்டியும் வரியும்',
    'The rules did not load. Reload the page.':
        'விதிகள் ஏற்றப்படவில்லை. பக்கத்தை மீண்டும் திறக்கவும்.',
    'Enter the start date.':
        'தொடக்கத் தேதியை உள்ளிடுங்கள்.',
    'The date you sold, stopped or withdrew is before the start date.':
        'விற்ற, நிறுத்திய அல்லது எடுத்த தேதி தொடக்கத் தேதிக்கு முன்னால் உள்ளது.',
    'Enter the deduction or exemption you claimed on it.':
        'இதில் எடுத்த கழிவு அல்லது விலக்கை உள்ளிடுங்கள்.',
    'Enter the amount you received or withdrew.':
        'கிடைத்த அல்லது எடுத்த தொகையை உள்ளிடுங்கள்.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'விற்பனை அல்லது எடுப்புத் தேதி உள்ளிடப்படவில்லை, எனவே இன்றைய தேதி எடுக்கப்பட்டது.',
    'Amount you received':
        'கிடைத்த தொகை',
    'Less interest already taxed':
        'கழிவு: முன்பே வரி விதிக்கப்பட்ட வட்டி',
    'Deduction or exemption you claimed':
        'எடுத்த கழிவு அல்லது விலக்கு',
    'Safe date':
        'பாதுகாப்பான தேதி',
    'Safe after':
        'பாதுகாப்பு, இதற்குப் பிறகு',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'இந்தத் திட்டத்துக்குப் பாதுகாப்பான தேதி இல்லை: இதிலிருந்து கிடைப்பது, சரண்டரிலோ ஓய்வூதியமாகவோ, கிடைத்த ஆண்டிலேயே வரிக்கு உட்படும்.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'எதுவும் மீண்டும் வரிக்கு வராது: செலுத்திய தொகைக்கு நீங்கள் கழிவு எடுக்கவில்லை.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'எதுவும் மீண்டும் வரிக்கு வராது: முன்பே வரி விதிக்கப்பட்ட வட்டி இந்தத் தொகைக்குச் சமம் அல்லது அதிகம்.',
    'Nothing is taxed back: you are past the safe date.':
        'எதுவும் மீண்டும் வரிக்கு வராது: நீங்கள் பாதுகாப்பான தேதியைக் கடந்துவிட்டீர்கள்.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'வட்டிக்கு வழக்கம்போல் ஒவ்வொரு ஆண்டும் வரி; முன்கூட்டிய எடுப்புக்கு மட்டுமே இப்படி வரி.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'நீங்கள் பிரிவு 123 (பழைய 80C) கீழ் கழிவு எடுத்த அசல், முத்திரைத் தீர்வை, பதிவுக் கட்டணம் மட்டுமே திரும்பும். வீட்டுக் கடன் வட்டி திரும்பாது.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'இந்த விதி UTI, LIC Mutual Fund திட்டங்களுக்காக எழுதப்பட்டது. காப்பீட்டு நிறுவனத்தின் ULIP சட்டத்தில் ஆயுள் காப்பீட்டு பாலிசி: உங்கள் திட்டத்துக்கு எந்த விதி பொருந்தும் என்று பாருங்கள்.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'மூன்று ஆண்டுகள், உறுப்பினர் அல்லது கடன் பத்திரதாரர் பதிவேட்டில் உங்கள் பெயர் பதிவான நாளிலிருந்து கணக்கிடப்படும்.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'வைப்பாளர் இறந்தால் நியமனதாரர் அல்லது சட்ட வாரிசுக்குக் கிடைக்கும் தொகைக்கு இப்படி வரி இல்லை, முன்பு வரி விதிக்கப்படாத வட்டி தவிர.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'பிரிவு 82 விலக்குத் தொகையைப் புதிய வீட்டின் அடக்கவிலையிலிருந்து கழிக்கிறது, எனவே அதில் உங்கள் ஆதாயம் அவ்வளவு உயரும். நட்டத்தில் விற்றால் நட்டம் அவ்வளவு குறையும்.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'நீங்கள் விற்ற, நிறுத்திய அல்லது எடுத்த ஆண்டின் வருமானமாக சட்டம் இதைக் கருதுகிறது. புதிய முறையில் இது விடப்படும் என்று அது சொல்லவில்லை, எனவே இரண்டு முறைகளும் காட்டப்படுகின்றன.',
    'Added to your capital gains':
        'உங்கள் மூலதன ஆதாயத்தில் சேர்ந்தது',
    'Added back to your income':
        'உங்கள் வருமானத்தில் மீண்டும் சேர்ந்தது',
    'Without it':
        'இது இல்லாமல்',
    'With it':
        'இதனுடன்',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 ஆண்டு பிரீமியம்'),
    (r"^Safe from " + D + r"\.$",
     '$1 முதல் பாதுகாப்பு.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 ஆண்டு பிரீமியம் செலுத்திய பின் பாதுகாப்பு. இதுவரை செலுத்திய ஆண்டுகள்: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'உங்கள் மூலதன ஆதாயத்தில் சேர்ந்தது: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'உங்கள் வருமானத்தில் மீண்டும் சேர்ந்தது: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'வரி ஆண்டு $1. கூடுதல் வரி: புதிய முறையில் $2, பழைய முறையில் $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'புதிய வீட்டை $1 மாதங்கள் அல்லது குறைவாக வைத்திருந்தீர்கள், எனவே ஆதாயம் குறுகிய காலம், அடுக்கு விகிதங்களில் வரி.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'புதிய வீட்டை $1 மாதங்களுக்கு மேல் வைத்திருந்தீர்கள், எனவே ஆதாயம் நீண்ட காலம், $2 விகிதத்தில் வரி.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'பிரிவு 86(7) விலக்குத் தொகைக்கு, புதிய வீட்டை விற்ற ஆண்டின் நீண்டகால மூலதன ஆதாயமாக $1 விகிதத்தில் வரி விதிக்கிறது.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'வரி $1 விகிதங்களில் கணக்கிடப்பட்டது; வரி ஆண்டு $2 விகிதங்கள் இந்தத் தளத்தில் இல்லை.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1-க்கு முந்தைய வரி ஆண்டுகளுக்கு இதே விதிகள் வருமான வரிச் சட்டம், $2-இல் இருந்தன.'),
    (r"^Safe date: " + D + r"$",
     'பாதுகாப்பான தேதி: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'பாதுகாப்பு, இதற்குப் பிறகு: $1 ஆண்டு பிரீமியம்'),
]
