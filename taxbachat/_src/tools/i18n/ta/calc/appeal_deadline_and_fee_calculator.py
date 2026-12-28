"""ta page ta/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம்',
    title='வருமான வரி மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம்: ஆணையர் (மேல்முறையீடு), தீர்ப்பாயம்' + " | " + C.SITE_NAME,
    desc='வருமான வரி உத்தரவுக்கு எதிரான மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம், படிவம் (Form 35 / 99 அல்லது Form 36 / 115), முன் செலுத்த வேண்டிய வரி, பிரிவுகள் 358, 362 படி.',
    blurb='வருமான வரி உத்தரவுக்கு எதிரான மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம், படிவம், முன் செலுத்த வேண்டிய வரி.',
    h1='மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம்',
    lede='வரி மதிப்பீடு, அபராதம் அல்லது வேறு உத்தரவு தவறு என்று நினைக்கிறீர்களா? அது கிடைத்த தேதியை உள்ளிடுங்கள். மேல்முறையீட்டுக் கடைசி தேதி, கட்டணம், படிவம், முதல் மேல்முறையீட்டுக்கு முன் செலுத்த வேண்டிய வரி, திருத்தம் (rectification) எளிதா என்பது தெரியும்.',
    small='முப்பது நாட்கள் உத்தரவு கிடைத்த மறுநாளிலிருந்து எண்ணப்படுகின்றன, வழக்கம்போல; விடுமுறையில் விழும் கடைசி நாள் தள்ளிவைக்கப்படுவதில்லை. இது கால வரம்புகளுக்கான வழிகாட்டி, உங்கள் வழக்கின் தீர்ப்பு அல்ல. ' + SHORT,
    secs=[
        ('கால வரம்பு, கட்டணம், படிவம்', [
            'முதல் மேல்முறையீடு: ஆணையர் (மேல்முறையீடு) அல்லது இணை ஆணையர் (மேல்முறையீடு) இடம் Form 35 / 99 (விதி 167), இ-ஃபைலிங் போர்ட்டலில், கேட்பு அறிவிப்பு அல்லது உத்தரவு கிடைத்த 30 நாட்களுக்குள் (வருமான வரிச் சட்டம், 2025 பிரிவு 358(3); பழைய 249). கட்டணம் (பிரிவு 358(2)): மொத்த வருமானம் ₹1,00,000 வரை ₹250, ₹2,00,000 வரை ₹500, அதற்கு மேல் ₹1,000; மொத்த வருமானம் பற்றியது இல்லையென்றால் ₹250.',
            'மேல்முறையீட்டுத் தீர்ப்பாயம்: Form 36 / 115 (விதி 193), உத்தரவு கிடைத்த மாத முடிவிலிருந்து இரண்டு மாதங்களுக்குள் (பிரிவு 362(3); பழைய 253). கட்டணம் (பிரிவு 362(6)): ₹500, ₹1,500, அல்லது மதிப்பிட்ட வருமானத்தில் 1%, அதிகபட்சம் ₹10,000; மற்றவற்றில் ₹500. தாமதமான மேல்முறையீடு போதுமான காரணத்துடன் மட்டுமே ஏற்கப்படும் (பிரிவு 358(5), 362(5)).',
        ]),
        ('முதலில் வரி செலுத்துங்கள், தள்ளுபடி விண்ணப்பம்', [
            'உங்கள் ரிட்டர்ன் வருமானத்துக்கான வரி செலுத்தியிருந்தால் மட்டுமே முதல் மேல்முறையீடு ஏற்கப்படும் (பிரிவு 358(6)(a)); ரிட்டர்ன் இல்லையென்றால் நிலுவை முன்கூட்டிய வரிக்குச் சமமான தொகை, இதற்கு ஆணையர் (மேல்முறையீடு) விலக்கு தரலாம் (பிரிவு 358(7)).',
            'பிரிவு 440 கீழ் மேல்முறையீட்டுக்குப் பதில் அபராதத் தள்ளுபடி கோரலாம் (நிதிச் சட்டம், 2026 பிரிவு 440ஐ மாற்றியது). நிராகரிக்கப்பட்டால் விண்ணப்பம் முதல் நிராகரிப்பு வரையிலான நாட்கள் முப்பது நாளில் சேராது (பிரிவு 358(4)); ஏற்கப்பட்டால் மேல்முறையீடு செய்ய முடியாது. இந்த முடிவை பட்டயக் கணக்காளருடன் எடுங்கள்.',
        ]),
        ('திருத்தமா, மேல்முறையீடா?', [
            'திருத்தம் (rectification) (பிரிவு 287, பழைய 154) பதிவில் தெளிவான தவறைச் சரிசெய்யும், உதா. விடுபட்ட TDS வரவு. கட்டணம் இல்லை; உத்தரவு பிறப்பிக்கப்பட்ட நிதியாண்டின் முடிவிலிருந்து நான்கு ஆண்டுகள் வரை கோரலாம் (பிரிவு 287(8)).',
            'மேல்முறையீடு கருத்து வேறுபாட்டுக்கு. எங்கள் புரிதலில் திருத்தம் கோருவது மேல்முறையீட்டுக் காலத்தை நிறுத்தாது, எனவே தேவையென்றால் நேரத்தில் மேல்முறையீடும் செய்யுங்கள்.',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'உத்தரவு',
    'Where does the appeal go?':
        'மேல்முறையீடு எங்கே போகும்?',
    'Commissioner (Appeals)':
        'ஆணையர் (மேல்முறையீடு)',
    'Appellate Tribunal':
        'மேல்முறையீட்டுத் தீர்ப்பாயம்',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'மதிப்பீட்டு அதிகாரியின் (Assessing Officer) உத்தரவுக்கு எதிரான முதல் மேல்முறையீடு ஆணையர் (மேல்முறையீடு) அல்லது இணை ஆணையர் (மேல்முறையீடு) இடம் போகும். அவர்களின் உத்தரவுக்கு எதிரான மேல்முறையீடு மேல்முறையீட்டுத் தீர்ப்பாயத்துக்குப் போகும்.',
    'What is the order?':
        'உத்தரவு எந்த வகை?',
    'Assessment or reassessment':
        'வரி மதிப்பீடு அல்லது மறுமதிப்பீடு',
    'Penalty order':
        'அபராத உத்தரவு',
    'Intimation that changed your return':
        'உங்கள் ரிட்டர்னை மாற்றிய அறிவிப்பு',
    'Rectification order':
        'திருத்த (rectification) உத்தரவு',
    'TDS or TCS order':
        'TDS அல்லது TCS உத்தரவு',
    'Other order':
        'வேறு உத்தரவு',
    'Used for an appeal to the Commissioner (Appeals)':
        'ஆணையர் (மேல்முறையீடு) இடம் மேல்முறையீட்டுக்குப் பயன்படும்',
    'Date you received it':
        'உங்களுக்குக் கிடைத்த தேதி',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'மதிப்பீடு அல்லது அபராதத்துக்கு, கேட்பு அறிவிப்பு (notice of demand) கிடைத்த தேதி; வேறு உத்தரவுக்கு, உத்தரவு கிடைத்த தேதி',
    'Check as on':
        'இந்தத் தேதியில் பார்க்கவும்',
    'Blank is today':
        'காலியாக விட்டால் இன்று',
    'Fee':
        'கட்டணம்',
    'Total income in the order':
        'உத்தரவில் உள்ள மொத்த வருமானம்',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'மதிப்பீட்டு அதிகாரி கணக்கிட்டபடி. மேல்முறையீடு மொத்த வருமானம் பற்றியது இல்லையென்றால் காலியாக விடுங்கள்',
    'Tax to pay before a first appeal':
        'முதல் மேல்முறையீட்டுக்கு முன் செலுத்த வேண்டிய வரி',
    'Did you file a return for that year?':
        'அந்த ஆண்டுக்கு ரிட்டர்ன் தாக்கல் செய்தீர்களா?',
    'Tax due on the income in your return':
        'உங்கள் ரிட்டர்ன் வருமானத்துக்கான வரி',
    'Tax on the income you returned, before TDS and other payments':
        'நீங்கள் காட்டிய வருமானத்துக்கான வரி, TDS மற்றும் பிற செலுத்தல்களுக்கு முன்',
    'Tax already paid for that year':
        'அந்த ஆண்டுக்கு ஏற்கெனவே செலுத்திய வரி',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, முன்கூட்டிய வரி மற்றும் சுய மதிப்பீட்டு வரி',
    'Waiver application (section 440)':
        'தள்ளுபடி விண்ணப்பம் (பிரிவு 440)',
    'Date you applied for the waiver':
        'தள்ளுபடிக்கு விண்ணப்பித்த தேதி',
    'Date the rejection reached you':
        'நிராகரிப்பு கிடைத்த தேதி',
    'Blank if there is no decision yet':
        'இன்னும் முடிவு வரவில்லையென்றால் காலியாக விடுங்கள்',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'மதிப்பீட்டு அதிகாரியிடம் அபராதத் தள்ளுபடி கேட்டிருந்தால் மட்டும்',
    'Your appeal':
        'உங்கள் மேல்முறையீடு',
    'Enter the date you received the order.':
        'உத்தரவு கிடைத்த தேதியை உள்ளிடுங்கள்.',
    'Check the dates.':
        'தேதிகளைச் சரிபாருங்கள்.',
    'Enter the date you applied for the waiver as well.':
        'தள்ளுபடி விண்ணப்பத் தேதியையும் உள்ளிடுங்கள்.',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'தேதிகளைச் சரிபாருங்கள்: தள்ளுபடி விண்ணப்பம் உத்தரவுக்குப் பிறகு, நிராகரிப்பு விண்ணப்பத்துக்குப் பிறகு வரும்.',
    'Amounts can’t be below zero.':
        'தொகைகள் பூஜ்யத்துக்குக் குறைவாக இருக்க முடியாது.',
    'Appeal not about total income':
        'மேல்முறையீடு மொத்த வருமானம் பற்றியது அல்ல',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'உங்கள் தள்ளுபடி விண்ணப்பம் முப்பது நாள் முடிந்த பிறகு செய்யப்பட்டது, அதனால் எந்த நேரமும் விலக்கப்படாது.',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'பிரிவு 440 தள்ளுபடி விண்ணப்பம் மதிப்பீடு அல்லது அபராத உத்தரவுக்கு மட்டுமே நேரத்தை நிறுத்தும், அதனால் அதன் தேதிகள் இங்கே எடுக்கப்படவில்லை.',
    'Time paused while your waiver application is pending':
        'தள்ளுபடி விண்ணப்பம் நிலுவையில் இருக்கும் வரை நேரம் நின்றுள்ளது',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'நிராகரிக்கப்பட்டால், நிராகரிப்பு கிடைத்த மறுநாளிலிருந்து மீதி நாட்கள் மீண்டும் எண்ணப்படும் (பிரிவு 358(4)).',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'இ-ஃபைலிங் போர்ட்டலில் ஆணையர் (மேல்முறையீடு) இடம் Form 35 / 99 தாக்கல் செய்யுங்கள்.',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'மேல்முறையீட்டுத் தீர்ப்பாயத்தில் Form 36 / 115 தாக்கல் செய்யுங்கள்.',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'தாமதத்தை ஏற்கும்படி கோரிக்கையுடன் இன்னும் மேல்முறையீடு செய்யலாம். போதுமான காரணம் இருந்தால் மட்டுமே ஏற்கப்படும் (பிரிவு 358(5)).',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'தாமதத்தை ஏற்கும்படி கோரிக்கையுடன் இன்னும் மேல்முறையீடு செய்யலாம். போதுமான காரணம் இருந்தால் மட்டுமே ஏற்கப்படும் (பிரிவு 362(5)).',
    'Appeal to':
        'மேல்முறையீடு யாரிடம்',
    'Form':
        'படிவம்',
    'Time limit':
        'கால வரம்பு',
    '30 days, section 358(3)':
        '30 நாட்கள், பிரிவு 358(3)',
    'Two months, section 362(3)':
        'இரண்டு மாதங்கள், பிரிவு 362(3)',
    'Days left once the rejection reaches you':
        'நிராகரிப்பு கிடைத்த பின் மீதி நாட்கள்',
    'Last date':
        'கடைசி தேதி',
    'Days left':
        'மீதி நாட்கள்',
    'Days late':
        'தாமத நாட்கள்',
    'Waiver application days left out (section 358(4))':
        'தள்ளுபடி விண்ணப்பத்தால் விலக்கிய நாட்கள் (பிரிவு 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'தள்ளுபடி விண்ணப்பக் கடைசி தேதி (பிரிவு 440(2))',
    'Appeal fee':
        'மேல்முறையீட்டுக் கட்டணம்',
    'Pay before filing (section 358(6))':
        'மேல்முறையீட்டுக்கு முன் செலுத்துங்கள் (பிரிவு 358(6))',
    'Advance tax due':
        'நிலுவை முன்கூட்டிய வரி',
    'Rectification open until (section 287(8))':
        'திருத்தம் இந்தத் தேதி வரை (பிரிவு 287(8))',
    'Form 35 / 99':
        'படிவம் 35 / 99',
    'Form 36 / 115':
        'படிவம் 36 / 115',
    'As you entered':
        'நீங்கள் உள்ளிட்டபடி',
    'Less tax already paid':
        'கழித்தல்: ஏற்கெனவே செலுத்திய வரி',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, முன்கூட்டிய மற்றும் சுய மதிப்பீட்டு வரி',
    'Pay before filing':
        'மேல்முறையீட்டுக்கு முன் செலுத்துங்கள்',
    'Not less than zero':
        'பூஜ்யத்துக்குக் குறையாது',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'நீங்கள் ரிட்டர்ன் தாக்கல் செய்யவில்லை, எனவே மேல்முறையீட்டுக்கு முன் அந்த ஆண்டின் நிலுவை முன்கூட்டிய வரிக்குச் சமமான தொகையைச் செலுத்துங்கள், அல்லது ஆணையர் (மேல்முறையீடு) இடம் விலக்குக் கேளுங்கள் (பிரிவு 358(7)).',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'திருத்தம் பதிவில் தெளிவாகத் தெரியும் தவறுக்கு; நான்கு ஆண்டுகள் உத்தரவு பிறப்பிக்கப்பட்ட நிதியாண்டின் முடிவிலிருந்து எண்ணப்படும்: மேலே உள்ள தேதி அதை உத்தரவு கிடைத்த ஆண்டாக எடுத்துக்கொள்கிறது.',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'முப்பது நாட்கள் அல்லது இரண்டு மாதங்கள் உத்தரவு கிடைத்த மறுநாளிலிருந்து எண்ணப்பட்டன. கடைசி நாள் ஞாயிறு அல்லது விடுமுறை என்றால், அதற்கு முன்பே தாக்கல் செய்யுங்கள்.',
    'Before you file':
        'தாக்கல் செய்யும் முன்',
    'Keep the order, the notice of demand and the date each reached you.':
        'உத்தரவு, கேட்பு அறிவிப்பு, ஒவ்வொன்றும் கிடைத்த தேதி ஆகியவற்றை வைத்திருங்கள்.',
    'Pay the tax on your own return first, and keep the challan.':
        'முதலில் உங்கள் ரிட்டர்ன் வரியைச் செலுத்தி, சலானை வைத்திருங்கள்.',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'ஆணையர் (மேல்முறையீடு) உத்தரவையும் உங்கள் Form 35 / 99 மேல்முறையீட்டையும் வைத்திருங்கள்.',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'மேல்முறையீட்டுக் காரணங்களை (grounds of appeal) எழுதுங்கள்: நீங்கள் ஏற்காத ஒவ்வொரு விஷயமும் தனி வரியில்.',
    'Value':
        'மதிப்பு',
    'Notice explainer':
        'அறிவிப்பு விளக்கம்',
    'Revised return checker':
        'திருத்திய ரிட்டர்ன் சரிபார்ப்பு',
    'Intimation checker':
        'அறிவிப்பு (intimation) சரிபார்ப்பு',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'மேல்முறையீட்டுக் கடைசி தேதி: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'மேல்முறையீட்டுக் காலம் $1$2$3 அன்று முடிந்தது'),
    ('^(\\d+) days?$',
     '$1 நாட்கள்'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'மொத்த வருமானம் $1 வரை'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'மொத்த வருமானம் $1க்கு மேல்'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'மொத்த வருமானத்தில் $1, அதிகபட்சம் $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'மொத்த வருமானத்தில் $1, அடுத்த முழு ரூபாய்க்கு'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'தீர்ப்பாயத்திடம் கேட்பு நிறுத்தம் (stay of demand) கோர கூடுதலாக $1 (பிரிவு 362(8)). பிரிவு 358(6)படி மேல்முறையீட்டுக்கு முன் உங்கள் ரிட்டர்ன் வரி செலுத்தப்பட வேண்டும்: அது முதல் மேல்முறையீட்டின்போதே முடிந்தது.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 கட்டணம் செலுத்தி, இ-ஃபைலிங் போர்ட்டலில் Form 35 / 99 தாக்கல் செய்யுங்கள்.'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 கட்டணம் செலுத்தி, தீர்ப்பாயத்தில் Form 36 / 115 தாக்கல் செய்யுங்கள்.'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'நோட்டீஸ் காலத்தில் வந்ததா?'})
# ---- END round-64 tax-time-limits-checker
