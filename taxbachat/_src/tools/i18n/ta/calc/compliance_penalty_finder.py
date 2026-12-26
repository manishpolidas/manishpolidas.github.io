"""ta page ta/compliance-penalty-finder/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/compliance_penalty.py (the form) and static/t/compliance-penalty.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='இணக்க அபராதக் கண்டறிவி',
    title='தவறிய தாக்கல்களுக்கான வருமான வரிக் கட்டணங்கள், அபராதங்கள்: தொகை, அதிகபட்ச வரம்பு' + " | " + C.SITE_NAME,
    desc='ரிட்டர்ன், TDS ஸ்டேட்மென்ட், வரித் தணிக்கை, SFT அல்லது நோட்டீஸ் தவறியதா? வருமான வரிச் சட்டம், 2025-இன் கீழ் கட்டணம் அல்லது அபராதம், அதன் வரம்பு, பிரிவு.',
    blurb='ரிட்டர்ன், TDS ஸ்டேட்மென்ட், வரித் தணிக்கை அல்லது நோட்டீஸ் தவறியதா? கட்டணம் அல்லது அபராதம், அது அதிகபட்சம் எவ்வளவு.',
    h1='இணக்க அபராதக் கண்டறிவி',
    lede='எது தவறியது, எவ்வளவு தாமதம் என்பதைத் தேர்ந்தெடுங்கள். அது கட்டணமா அபராதமா, தொகை, அதிகபட்ச வரம்பு, பிரிவு தெரியும். முழுக் கணக்கை வேறு கால்குலேட்டர் செய்தால், அதன் இணைப்பு கிடைக்கும்.',
    small='வரித் தணிக்கை, பிரிவு 172 அறிக்கைக் கட்டணத்தில் 30 நாள் வரையிலான தாமதம் “ஒரு மாதம் வரை” என எடுக்கப்படுகிறது. இது சட்டத்தின் தொகைகளைக் காட்டுகிறது; சில அபராதங்களில் அதிகாரி குறைவாக விதிக்கலாம், அல்லது நியாயமான காரணம் இருந்தால் விதிக்காமல் இருக்கலாம். ' + SHORT,
    secs=[
        ('கட்டணங்களும் அபராதங்களும் ஒரே பார்வையில்', [
            'தாமதமான ரிட்டர்ன்: மொத்த வருமானம் ₹5,00,000 வரை என்றால் கட்டணம் ₹1,000, இல்லையெனில் ₹5,000 (பிரிவு 428(a), பழைய 234F); ஒன்பது மாதங்களுக்குப் பின் திருத்திய ரிட்டர்னுக்கும் இதே கட்டணம் (பிரிவு 428(b)). தாமதமான TDS அல்லது TCS ஸ்டேட்மென்ட்: நாளுக்கு ₹200, ஸ்டேட்மென்டில் உள்ள TDS வரை (பிரிவு 427(1), பழைய 234E); ஒரு மாதத்துக்கு மேல் தாமதமானால் ₹10,000 முதல் ₹1,00,000 வரை அபராதமும் (பிரிவு 461).',
            'வரித் தணிக்கை அறிக்கை: ஒரு மாதம் வரை தாமதம் ₹75,000, பிறகு ₹1,50,000 (பிரிவு 428(c), பழைய 271B). பிரிவு 172 அறிக்கை: ₹50,000, ₹1,00,000 (பிரிவு 428(d)). SFT: நாளுக்கு ₹200, அதிகபட்சம் ₹1,00,000 (பிரிவு 427(3)); நோட்டீஸுக்குப் பிறகும் தாக்கல் செய்யாவிட்டால் நாளுக்கு ₹1,000, அதிகபட்சம் ₹1,00,000 (பிரிவு 454).',
            'ஆதார்-PAN தாமத இணைப்பு: ₹1,000 (பிரிவு 430, விதி 158(10)). கணக்குப் புத்தகங்கள் வைக்காதது: ₹25,000 (பிரிவு 441). பிரிவு 268(1) நோட்டீஸுக்குப் பதில் தராதது: ஒவ்வொரு தவறுக்கும் ₹10,000 (பிரிவு 465(1)(d)). TDS பிடிக்காதது: அந்த வரிக்குச் சமம் (பிரிவு 448). வரம்பை மீறிய ரொக்கப் பரிவர்த்தனை: அந்தத் தொகைக்குச் சமம் (பிரிவு 450, 451, 453). குறைவான வருமானம் காட்டுதல்: அதன் வரியில் 50%, தவறான தகவலுக்கு 200% (பிரிவு 439).',
        ]),
        ('கட்டணமா, அபராதமா?', [
            'கட்டணம் (பிரிவு 427 முதல் 430) தாமதமானவுடன் சட்டப்படி வருகிறது, தாக்கலுக்கு முன்பே செலுத்த வேண்டும். பிரிவு 470-இன் நியாயமான காரண நிவாரணம் அபராதங்களுக்கு மட்டுமே, கட்டணங்களுக்கு அல்ல என்று சட்டத்தைப் படித்து நாங்கள் புரிந்துகொள்கிறோம். அபராதம் விசாரணைக்குப் பின் உத்தரவால் விதிக்கப்படுகிறது (பிரிவு 471). நிதிச் சட்டம், 2026 வரித் தணிக்கை, பிரிவு 172 அறிக்கை, தாமதமான SFT ஆகியவற்றின் பழைய அபராதங்களை வரி ஆண்டு 2026-27 முதல் நிலையான கட்டணங்களாக மாற்றியது.',
        ]),
    ],
)

W = {}

E = {
    'What happened':
        'என்ன நடந்தது',
    'What did you miss?':
        'எது தவறியது?',
    'Income tax return filed after the due date':
        'கடைசி தேதிக்குப் பின் வருமான வரி ரிட்டர்ன் தாக்கல்',
    'Revised return filed more than nine months after the tax year':
        'வரி ஆண்டுக்குப் பின் ஒன்பது மாதங்களுக்கு மேல் கழித்துத் திருத்திய ரிட்டர்ன்',
    'TDS or TCS statement filed late':
        'TDS அல்லது TCS ஸ்டேட்மென்ட் தாமதமாகத் தாக்கல்',
    'TDS not deducted or not paid':
        'TDS பிடிக்கவில்லை அல்லது செலுத்தவில்லை',
    'Tax audit report late or not filed':
        'வரித் தணிக்கை அறிக்கை தாமதம் அல்லது தாக்கல் இல்லை',
    'Section 172 accountant’s report late (transfer pricing)':
        'பிரிவு 172 கணக்காளர் அறிக்கை தாமதம் (டிரான்ஸ்ஃபர் பிரைசிங்)',
    'Statement of financial transactions (SFT) filed late':
        'நிதிப் பரிவர்த்தனை ஸ்டேட்மென்ட் (SFT) தாமதமாகத் தாக்கல்',
    'SFT still not filed after a notice':
        'நோட்டீஸுக்குப் பிறகும் SFT தாக்கல் இல்லை',
    'Aadhaar not linked to PAN in time':
        'ஆதார் நேரத்தில் PAN உடன் இணைக்கப்படவில்லை',
    'Books of account not kept':
        'கணக்குப் புத்தகங்கள் வைக்கவில்லை',
    'Notice under section 268(1) not answered':
        'பிரிவு 268(1) நோட்டீஸுக்குப் பதில் தரவில்லை',
    'Cash loan, receipt or repayment over the limit':
        'வரம்பை மீறிய ரொக்கக் கடன், வரவு அல்லது திருப்பிச் செலுத்தல்',
    'Income under-reported in the return':
        'ரிட்டர்னில் குறைவான வருமானம் காட்டப்பட்டது',
    'Days late':
        'தாமத நாட்கள்',
    'For the tax audit report, the section 172 report and the SFT: days from the due date (or from the end of the time in the notice) to the day you file':
        'வரித் தணிக்கை அறிக்கை, பிரிவு 172 அறிக்கை, SFT-க்கு: கடைசி தேதியிலிருந்து (அல்லது நோட்டீஸ் கால முடிவிலிருந்து) தாக்கல் செய்த நாள் வரையிலான நாட்கள்',
    'Amount involved':
        'தொடர்புடைய தொகை',
    'Total income for a late revised return; the tax not deducted or not paid for TDS; the cash amount for a cash loan, receipt or repayment':
        'தாமதமான திருத்திய ரிட்டர்னுக்கு மொத்த வருமானம்; TDS-க்கு பிடிக்காத அல்லது செலுத்தாத வரி; ரொக்கக் கடன், வரவு அல்லது திருப்பிச் செலுத்தலுக்கு ரொக்கத் தொகை',
    'Fee or penalty':
        'கட்டணம் அல்லது அபராதம்',
    'Pick what you missed.':
        'எது தவறியது என்பதைத் தேர்ந்தெடுங்கள்.',
    'Days and amounts can’t be below zero.':
        'நாட்களும் தொகைகளும் பூஜ்ஜியத்தை விடக் குறைவாக இருக்க முடியாது.',
    'Enter the number of days late.':
        'தாமத நாட்களின் எண்ணிக்கையை உள்ளிடுங்கள்.',
    'Enter your total income for the year.':
        'ஆண்டின் மொத்த வருமானத்தை உள்ளிடுங்கள்.',
    'Enter the tax not deducted or not paid.':
        'பிடிக்காத அல்லது செலுத்தாத வரியை உள்ளிடுங்கள்.',
    'Enter the cash amount.':
        'ரொக்கத் தொகையை உள்ளிடுங்கள்.',
    'Close to one month: this page takes up to 30 days as one month. A delay of 28 to 31 days can fall either side, depending on the month.':
        'ஏறக்குறைய ஒரு மாதம்: இந்தப் பக்கம் 30 நாள் வரை ஒரு மாதமாக எடுக்கிறது. 28 முதல் 31 நாள் தாமதம் மாதத்தைப் பொறுத்து எந்தப் பக்கமும் விழலாம்.',
    'Fixed amount':
        'நிலையான தொகை',
    'The TDS or TCS in the statement':
        'ஸ்டேட்மென்டில் உள்ள TDS அல்லது TCS',
    'The tax not deducted or not paid':
        'பிடிக்காத அல்லது செலுத்தாத வரி',
    'Fixed amount for each default':
        'ஒவ்வொரு தவறுக்கும் நிலையான தொகை',
    'The amount in cash':
        'ரொக்கத் தொகை',
    'Set by the tax on the under-reported income':
        'குறைவாகக் காட்டிய வருமானத்தின் வரியைப் பொறுத்தது',
    'Equal to the tax not deducted or not paid':
        'பிடிக்காத அல்லது செலுத்தாத வரிக்குச் சமம்',
    'Equal to the amount taken, received or repaid in cash':
        'ரொக்கமாக வாங்கிய, பெற்ற அல்லது திருப்பிச் செலுத்திய தொகைக்குச் சமம்',
    'No fee if you were not required to file a return at all. Interest of 1% a month on unpaid tax is extra (section 423).':
        'நீங்கள் ரிட்டர்ன் தாக்கல் செய்வது கட்டாயமில்லை என்றால் கட்டணம் இல்லை. செலுத்தாத வரிக்கு மாதம் 1% வட்டி தனி (பிரிவு 423).',
    'Applies to a revised return filed more than nine months after the end of the tax year. Section 263(5) allows a revised return up to twelve months after it.':
        'வரி ஆண்டு முடிந்து ஒன்பது மாதங்களுக்கு மேல் கழித்துத் தாக்கல் செய்த திருத்திய ரிட்டர்னுக்குப் பொருந்தும். பிரிவு 263(5) பன்னிரண்டு மாதங்கள் வரை திருத்திய ரிட்டர்னை அனுமதிக்கிறது.',
    'Interest also runs on TDS not deducted or paid late (section 398(3)).':
        'பிடிக்காத அல்லது தாமதமாகச் செலுத்திய TDS-க்கு வட்டியும் உண்டு (பிரிவு 398(3)).',
    'The Finance Act, 2026 turned this penalty into a fixed fee, from tax year 2026-27.':
        'நிதிச் சட்டம், 2026 இந்த அபராதத்தை வரி ஆண்டு 2026-27 முதல் நிலையான கட்டணமாக மாற்றியது.',
    'If it is still not filed after a notice under section 508(7), a penalty under section 454 can follow as well: pick that option to see it.':
        'பிரிவு 508(7) நோட்டீஸுக்குப் பிறகும் தாக்கல் செய்யாவிட்டால் பிரிவு 454 அபராதமும் வரலாம்: அதைப் பார்க்க அந்தத் தேர்வைத் தேர்ந்தெடுங்கள்.',
    'Rule 158(10) of the Income-tax Rules, 2026 sets the fee. Until you pay it and link Aadhaar, your PAN stays inoperative (rule 162).':
        'வருமான வரி விதிகள், 2026-இன் விதி 158(10) இந்தக் கட்டணத்தை நிர்ணயிக்கிறது. கட்டணம் செலுத்தி ஆதாரை இணைக்கும் வரை உங்கள் PAN செயலற்றதாக இருக்கும் (விதி 162).',
    'Answer the notice even if you are late, and keep proof of your reply.':
        'தாமதமானாலும் நோட்டீஸுக்குப் பதில் அளியுங்கள், பதிலின் சான்றை வைத்திருங்கள்.',
    'Whether the cash limit applies depends on the amount, the person and the kind of money: check it before you go further.':
        'ரொக்க வரம்பு பொருந்துமா என்பது தொகை, நபர், பணத்தின் வகையைப் பொறுத்தது: மேலே செல்லும் முன் சரிபாருங்கள்.',
    'A waiver route is open if you pay the tax, interest and additional income-tax and do not appeal (section 440).':
        'வரி, வட்டி, கூடுதல் வருமான வரியைச் செலுத்தி மேல்முறையீடு செய்யாவிட்டால் தள்ளுபடி வழி திறந்திருக்கும் (பிரிவு 440).',
    'Fee':
        'கட்டணம்',
    'Penalty':
        'அபராதம்',
    'Penalty that can be imposed':
        'விதிக்கக்கூடிய அபராதம்',
    'The calculator linked below works out the full sum, with interest where it applies.':
        'கீழே இணைத்துள்ள கால்குலேட்டர் முழுக் கணக்கைச் செய்கிறது, பொருந்தும் இடத்தில் வட்டியுடன்.',
    'A fee is due by law once you are late, and is paid before you file.':
        'தாமதமானவுடன் கட்டணம் சட்டப்படி வருகிறது, தாக்கலுக்கு முன்பே செலுத்த வேண்டும்.',
    'A penalty is imposed by an order after you are heard (section 471). None is imposed if you show reasonable cause (section 470).':
        'அபராதம் விசாரணைக்குப் பின் உத்தரவால் விதிக்கப்படுகிறது (பிரிவு 471). நியாயமான காரணம் காட்டினால் விதிக்கப்படாது (பிரிவு 470).',
    'A penalty is imposed by an order after you are heard (section 471). The reasonable-cause relief of section 470 does not cover it.':
        'அபராதம் விசாரணைக்குப் பின் உத்தரவால் விதிக்கப்படுகிறது (பிரிவு 471). பிரிவு 470-இன் நியாயமான காரண நிவாரணம் இதற்குப் பொருந்தாது.',
    'Section (Income-tax Act, 2025)':
        'பிரிவு (வருமான வரிச் சட்டம், 2025)',
    'Old section (1961 Act)':
        'பழைய பிரிவு (1961 சட்டம்)',
    'Rule':
        'விதிமுறை',
    'Most it can be':
        'அதிகபட்சம்',
    'Total income':
        'மொத்த வருமானம்',
    'Amount':
        'தொகை',
    'Worked out on another calculator':
        'கணக்கு வேறு கால்குலேட்டரில்',
    'Work out the full sum:':
        'முழுக் கணக்கைச் செய்யுங்கள்:',
    'Late filing fee and interest calculator':
        'தாமத ரிட்டர்ன் கட்டணம், வட்டி கால்குலேட்டர்',
    'Revised return checker':
        'திருத்திய ரிட்டர்ன் சரிபார்ப்பு',
    'TDS late interest and fee calculator':
        'TDS தாமத வட்டி, கட்டணக் கால்குலேட்டர்',
    'Tax audit checker':
        'வரித் தணிக்கை சரிபார்ப்பு',
    'Books of account checker':
        'கணக்குப் புத்தகச் சரிபார்ப்பு',
    'Cash rules checker':
        'ரொக்க விதிச் சரிபார்ப்பு',
    'Penalty and waiver calculator':
        'அபராதம், தள்ளுபடி கால்குலேட்டர்',
    'Item':
        'விவரம்',
    'Value':
        'மதிப்பு',
}

P = [
    ('^(Fee|Penalty that can be imposed): (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1: $2$3$4'),
    ('^(−?₹[\\d,.]+) if total income is up to (−?₹[\\d,.]+), else (−?₹[\\d,.]+)$',
     'மொத்த வருமானம் $2 வரை என்றால் $1, இல்லையெனில் $3'),
    ('^(−?₹[\\d,.]+) a day while the statement is late$',
     'ஸ்டேட்மென்ட் தாமதமான ஒவ்வொரு நாளுக்கும் $1'),
    ('^Filed more than a month late, or not at all, a penalty of (−?₹[\\d,.]+) to (−?₹[\\d,.]+) can also apply \\(section 461\\)\\.$',
     'ஒரு மாதத்துக்கு மேல் தாமதமானால் அல்லது தாக்கலே செய்யாவிட்டால் $1 முதல் $2 வரை அபராதமும் வரலாம் (பிரிவு 461).'),
    ('^(−?₹[\\d,.]+) up to one month late, (−?₹[\\d,.]+) after that$',
     'ஒரு மாதம் வரை தாமதத்துக்கு $1, பிறகு $2'),
    ('^(−?₹[\\d,.]+) a day after the time in the notice$',
     'நோட்டீஸ் காலம் முடிந்த பின் நாளுக்கு $1'),
    ('^A fixed (−?₹[\\d,.]+)$',
     'நிலையான $1'),
    ('^(−?₹[\\d,.]+) for each default$',
     'ஒவ்வொரு தவறுக்கும் $1'),
    ('^(\\d+%) of the tax on the under-reported income, (\\d+%) if it was misreported$',
     'குறைவாகக் காட்டிய வருமானத்தின் வரியில் $1, தவறான தகவல் என்றால் $2'),
    ('^(\\d+) days?$',
     '$1 நாட்கள்'),
    ('^(Section \\(Income-tax Act, 2025\\)|Old section \\(1961 Act\\)|Fee or penalty|Rule|Most it can be|Days late|Total income|Amount): (.+)$',
     '$1: $2'),
]
