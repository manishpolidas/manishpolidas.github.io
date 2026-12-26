"""ta page ta/return-routes-2026-27/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/return_routes_2026.py (the form and the page data) and static/t/ret-routes-2026.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='2026-27 ரிட்டர்ன்: வழிகள், கட்டணம், வட்டி',
    title='2026-27 ரிட்டர்ன் தவறியதா அல்லது தவறானதா? வழிகள், கட்டணம், வட்டி' + " | " + C.SITE_NAME,
    desc='2026-27 ரிட்டர்ன் தவறியதா அல்லது தவறானதா? ஒரு தேதியில் பாருங்கள்: கடைசி தேதி, தாமத, திருத்திய, புதுப்பித்த ரிட்டர்ன் காலம், தாமதக் கட்டணம், வட்டி.',
    blurb='2026-27 ரிட்டர்ன் தாக்கல் செய்யவில்லையா அல்லது தவறு கண்டீர்களா? ஏப்ரல் 2027 முதல் ஒரு தேதியில் திறந்திருக்கும் வழிகள்: தாமத, திருத்திய அல்லது புதுப்பித்த ரிட்டர்ன், கட்டணம், வட்டி.',
    h1='2026-27 ரிட்டர்ன் தவறியதா அல்லது தவறானதா? உங்கள் வழிகள், கட்டணம், வட்டி',
    lede='வரி ஆண்டு 2026-27 வருமான வரிச் சட்டம், 2025-இன் கீழ் முதல் ஆண்டு; அதன் ரிட்டர்னை ஏப்ரல் 2027 முதல் தாக்கல் செய்யலாம். உங்கள் வருமானம் எந்த வகை, ரிட்டர்ன் தாக்கல் செய்தீர்களா, அதில் மாற்றம் தேவையா என்று சொல்லுங்கள். அந்தத் தேதியில் திறந்திருக்கும் வழி, அதன் கடைசி நாள், கட்டணம், செலுத்தாத வரிக்கு வட்டி தெரியும்.',
    small='வரி ஆண்டு 2026-27, வழக்கமான நிலைகளுக்கு மட்டும்: மதிப்பீடு (assessment), சோதனை அல்லது ஆய்வு நடக்கும் ஆண்டு அல்ல, டிரான்ஸ்ஃபர் பிரைசிங் அறிக்கை உள்ள நிலையும் அல்ல. ' + SHORT,
    secs=[
        ('2026-27 வழிகளும் தேதிகளும்', [
            'அசல் ரிட்டர்ன் (பிரிவு 263(1)): 31 ஜூலை 2027 வரை; தணிக்கை இல்லாத தொழில் வருமானம் இருந்தால் 31 ஆகஸ்ட் 2027, தணிக்கை இருந்தால் 31 அக்டோபர் 2027. கட்டணம் இல்லை.',
            'தாமத ரிட்டர்ன் (பிரிவு 263(4)): 31 டிசம்பர் 2027 வரை, அதாவது வரி ஆண்டு முடிந்த ஒன்பது மாதங்களுக்குள். தாமதக் கட்டணம்: மொத்த வருமானம் ₹5 லட்சம் வரை என்றால் ₹1,000, அதற்கு மேல் ₹5,000 (பிரிவு 428(a)), கூடவே செலுத்தாத வரிக்கு மாதம் 1% வட்டி (பிரிவு 423).',
            'திருத்திய ரிட்டர்ன் (பிரிவு 263(5), நிதிச் சட்டம், 2026 மாற்றியது): 31 மார்ச் 2028 வரை, அதாவது வரி ஆண்டு முடிந்த பன்னிரண்டு மாதங்களுக்குள். 31 டிசம்பர் 2027-க்குப் பிறகு அதே கட்டணம் (பிரிவு 428(b)).',
            'புதுப்பித்த ரிட்டர்ன் (பிரிவு 263(6)): 31 மார்ச் 2032 வரை, அடுத்த நிதியாண்டு முடிவிலிருந்து 48 மாதங்கள், வரி, வட்டியில் 25% முதல் 70% வரை கூடுதல் வரியுடன்.',
        ]),
        ('எப்படிப் பயன்படுத்துவது', [
            'உங்கள் வருமான வகையைத் தேர்ந்தெடுங்கள், ரிட்டர்ன் தாக்கல் செய்தீர்களா, அதில் மாற்றம் தேவையா என்று சொல்லுங்கள்.',
            'விரும்பினால் மொத்த வருமானம், செலுத்தாத வரியை உள்ளிடுங்கள்: வருமானம் கட்டணத்தையும், மீதி வரி வட்டியையும் தீர்மானிக்கும்.',
            'தேதியை வெறுமையாக விட்டால் இந்தியாவின் இன்றைய தேதி; 31 மார்ச் 2027-க்குப் பிந்தைய தேதியைத் தேர்ந்தெடுத்து அப்போது எது திறந்திருக்கும் என்று பாருங்கள்.',
        ]),
        ('நினைவில் கொள்ளுங்கள்', [
            '2026-27 ரிட்டர்னை வரி ஆண்டு முடிந்த (31 மார்ச் 2027) பிறகே தாக்கல் செய்ய முடியும். 25 டிசம்பர் 2026 வரை போர்ட்டலில் 2026-27 படிவங்கள் வரவில்லை: தாக்கல் செய்யும் முன் தேதிகளையும் கட்டணத்தையும் அங்கே சரிபாருங்கள்.',
            'இந்தத் தேதிகளும் தொகைகளும் சட்டத்தை எங்கள் புரிதலின்படி படித்துத் தந்தவை. எந்த ரிட்டர்னும் 30 நாட்களுக்குள் இ-சரிபார்ப்பு செய்தால்தான் கணக்கில் வரும்.',
            'இந்தப் பக்கம் எதையும் தாக்கல் செய்வதில்லை, தாமத மன்னிப்பு பற்றி முடிவு செய்வதில்லை, நவம்பர் 30 டிரான்ஸ்ஃபர் பிரைசிங் நிலைகளைப் பார்ப்பதில்லை.',
        ]),
    ],
)

W = {}

E = {
    'Your 2026-27 return':
        'உங்கள் 2026-27 ரிட்டர்ன்',
    'Your income':
        'உங்கள் வருமானம்',
    'Salary, pension or other income':
        'சம்பளம், ஓய்வூதியம் அல்லது பிற வருமானம்',
    'Business, no audit':
        'தொழில், தணிக்கை இல்லை',
    'Accounts audited':
        'கணக்குகளுக்குத் தணிக்கை உண்டு',
    'Filed your 2026-27 return?':
        '2026-27 ரிட்டர்ன் தாக்கல் செய்தீர்களா?',
    'Not yet':
        'இன்னும் இல்லை',
    'If filed: need to change something?':
        'தாக்கல் செய்திருந்தால்: எதையாவது மாற்ற வேண்டுமா?',
    'Correct a mistake or add income':
        'தவறைத் திருத்த அல்லது வருமானம் சேர்க்க',
    'Fee and interest':
        'கட்டணம், வட்டி',
    'Total income for 2026-27':
        '2026-27 மொத்த வருமானம்',
    'Tax unpaid at the due date':
        'கடைசி தேதியில் செலுத்தாத வரி',
    'Your tax less TDS and advance tax':
        'உங்கள் வரியில் TDS, முன்கூட்டிய வரி கழித்து',
    'Check another date':
        'வேறு தேதியைப் பாருங்கள்',
    'Blank is today; pick a date to plan ahead':
        'வெறுமையாக இருந்தால் இன்று; முன்கூட்டியே திட்டமிட தேதியைத் தேர்ந்தெடுங்கள்',
    'Your routes':
        'உங்கள் வழிகள்',
    'Choose whether you filed your 2026-27 return.':
        '2026-27 ரிட்டர்ன் தாக்கல் செய்தீர்களா என்று தேர்ந்தெடுங்கள்.',
    'Work out the late fee and interest':
        'தாமதக் கட்டணம், வட்டியைக் கணக்கிடுங்கள்',
    'Work out the tax on an updated return':
        'புதுப்பித்த ரிட்டர்னுக்கான வரியைக் கணக்கிடுங்கள்',
    '1 day left':
        '1 நாள் உள்ளது',
    'today is the last day':
        'இன்றே கடைசி நாள்',
    'Every window for 2026-27 has closed.':
        '2026-27-க்கான எல்லா வழிகளும் மூடப்பட்டுவிட்டன.',
    'Enter the tax unpaid at the due date to see the interest.':
        'வட்டியைப் பார்க்க கடைசி தேதியில் செலுத்தாத வரியை உள்ளிடுங்கள்.',
    'An updated return can only add income or tax. A mistake that would lower your tax can’t be fixed this way.':
        'புதுப்பித்த ரிட்டர்ன் வருமானம் அல்லது வரியை மட்டுமே சேர்க்க முடியும். உங்கள் வரியைக் குறைக்கும் தவறை இந்த வழியில் திருத்த முடியாது.',
    'Route':
        'வழி',
    'On this date':
        'இந்தத் தேதியில்',
    'Cost':
        'செலவு',
    'Original return':
        'அசல் ரிட்டர்ன்',
    'Belated return (not filed)':
        'தாமத ரிட்டர்ன் (தாக்கல் செய்யவில்லை)',
    'Revised return (filed)':
        'திருத்திய ரிட்டர்ன் (தாக்கல் செய்தது)',
    'Updated return':
        'புதுப்பித்த ரிட்டர்ன்',
    'No fee':
        'கட்டணம் இல்லை',
    'Fee by income':
        'வருமானத்தைப் பொறுத்துக் கட்டணம்',
    'Fee by income, plus interest':
        'வருமானத்தைப் பொறுத்துக் கட்டணம், கூடவே வட்டி',
}

P = [
    ('^Decides whether a fee is (−?₹[\\d,.]+) or (−?₹[\\d,.]+)$',
     'கட்டணம் $1 ஆ $2 ஆ என்பதை இது தீர்மானிக்கும்'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that \\(none if you weren’t required to file\\)$',
     '$2 வரை வருமானத்துக்கு $1, அதற்கு மேல் $3 (ரிட்டர்ன் கட்டாயமில்லை என்றால் கட்டணம் இல்லை)'),
    ('^(₹[\\d,]+) if income is up to (₹[\\d.]+ (?:lakh|crore)) and (₹[\\d,]+) above that$',
     '$2 வரை வருமானத்துக்கு $1, அதற்கு மேல் $3'),
    ('^(\\d+) days left$',
     '$1 நாட்கள் உள்ளன'),
    ('^Nothing to file: (<em>|)your return stands(</em>|)$',
     'தாக்கல் செய்ய எதுவுமில்லை: $1உங்கள் ரிட்டர்ன் அப்படியே இருக்கும்$2'),
    ('^Every window for 2026-27 has closed: (<em>|)speak to a chartered accountant(</em>|)$',
     '2026-27-க்கான எல்லா வழிகளும் மூடப்பட்டுவிட்டன: $1பட்டயக் கணக்காளரிடம் பேசுங்கள்$2'),
    ('^Tax year 2026-27 ends on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'வரி ஆண்டு 2026-27 $1 அன்று முடிகிறது: $2உங்கள் ரிட்டர்னை $3-க்குள் தாக்கல் செய்ய வேண்டும்$4'),
    ('^Your return is due by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'உங்கள் ரிட்டர்னை $1-க்குள் தாக்கல் செய்ய வேண்டும்: $2$3$4'),
    ('^A belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)(.+?)(</em>|)$',
     'தாமத ரிட்டர்ன் $1 வரை திறந்திருக்கும்: $2$3$4'),
    ('^The belated window closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return or condonation(</em>|)$',
     'தாமத ரிட்டர்ன் காலம் $1 அன்று முடிந்தது: $2புதுப்பித்த ரிட்டர்ன் அல்லது தாமத மன்னிப்பு$3'),
    ('^Revise your return: (<em>|)open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'உங்கள் ரிட்டர்னைத் திருத்துங்கள்: $1$2 வரை திறந்திருக்கும்$3'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): (<em>|)updated return(</em>|)$',
     'திருத்தக் காலம் $1 அன்று முடிந்தது: $2புதுப்பித்த ரிட்டர்ன்$3'),
    ('^A return for 2026-27 can go in only after the tax year ends, once the e-filing portal has the forms\\. File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '2026-27 ரிட்டர்னை வரி ஆண்டு முடிந்த பிறகே, இ-ஃபைலிங் போர்ட்டலில் அதன் படிவங்கள் வந்ததும் தாக்கல் செய்யலாம். $1-க்குள் தாக்கல் செய்தால் தாமதக் கட்டணமும் இல்லை, தாமத வட்டியும் இல்லை.'),
    ('^File by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) and there is no late fee and no interest for filing late\\.$',
     '$1-க்குள் தாக்கல் செய்தால் தாமதக் கட்டணமும் இல்லை, தாமத வட்டியும் இல்லை.'),
    ('^The due date was (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. A return filed now carries a late fee of (.+?) \\(section 428\\(a\\)\\), plus interest of (1%) a month or part of a month on the tax unpaid at the due date \\(section 423\\)\\. See the (<a [^>]+>|)late filing fee calculator(</a>|)\\.$',
     'கடைசி தேதி $1. இப்போது தாக்கல் செய்யும் ரிட்டர்னுக்கு $2 தாமதக் கட்டணம் (பிரிவு 428(a)), கடைசி தேதியில் செலுத்தாத வரிக்கு ஒவ்வொரு மாதம் அல்லது அதன் பகுதிக்கும் $3 வட்டி (பிரிவு 423). $4தாமதத் தாக்கல் கட்டணக் கணிப்பான்$5 பாருங்கள்.'),
    ('^An updated return \\(section 263\\(6\\)\\) for 2026-27 is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. It must add tax: it can’t lower your tax or raise a refund, and there is one per year\\. Filed by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), it costs additional tax of (\\d+%) of the tax and interest \\(section 267\\(5\\)\\)\\. See the (<a [^>]+>|)updated return calculator(</a>|)\\.$',
     '2026-27 புதுப்பித்த ரிட்டர்ன் (பிரிவு 263(6)) $1 வரை திறந்திருக்கும். அதில் வரி கூட வேண்டும்: அது உங்கள் வரியைக் குறைக்கவோ ரீஃபண்டை உயர்த்தவோ முடியாது, ஆண்டுக்கு ஒன்றுதான். $2-க்குள் தாக்கல் செய்தால் வரி, வட்டியில் $3 கூடுதல் வரி (பிரிவு 267(5)). $4புதுப்பித்த ரிட்டர்ன் கணிப்பான்$5 பாருங்கள்.'),
    ('^Filing after condonation: with a refund to claim or a loss to carry forward, and genuine hardship, you can ask for condonation of the delay and file only once it is approved\\. See (<a [^>]+>|)filing after condonation(</a>|) in the return filing guide\\.$',
     'தாமத மன்னிப்புக்குப் பின் ரிட்டர்ன்: ரீஃபண்ட் பெற வேண்டுமெனில் அல்லது இழப்பை முன்கொண்டு செல்ல வேண்டுமெனில், உண்மையான சிரமம் இருந்தால், தாமத மன்னிப்பு (condonation) கேட்கலாம், ஒப்புதல் கிடைத்த பிறகே தாக்கல் செய்யலாம். ரிட்டர்ன் தாக்கல் வழிகாட்டியில் $1தாமத மன்னிப்புக்குப் பின் தாக்கல்$2 பாருங்கள்.'),
    ('^No fee if you revise by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year\\. After that, the fee is (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1-க்குள் திருத்தினால் கட்டணம் இல்லை; இது வரி ஆண்டு முடிந்த ஒன்பது மாதத் தேதி. அதன் பிறகு கட்டணம் $2 (பிரிவு 428(b)).'),
    ('^Revised after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), nine months from the end of the tax year, it carries a fee of (.+?) \\(section 428\\(b\\)\\)\\.$',
     '$1-க்குப் பிறகு, அதாவது வரி ஆண்டு முடிந்து ஒன்பது மாதங்களுக்குப் பிறகு, திருத்திய ரிட்டர்னுக்கு $2 கட்டணம் உண்டு (பிரிவு 428(b)).'),
    ('^A revised return replaces the one you filed: income, deductions, TDS credits or details\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'திருத்திய ரிட்டர்ன் நீங்கள் தாக்கல் செய்ததற்குப் பதிலாக வரும்: வருமானம், கழிவுகள், TDS வரவு அல்லது விவரங்கள். $1திருத்திய ரிட்டர்ன் சரிபார்ப்பு$2 பாருங்கள்.'),
    ('^If you find a mistake, a revised return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. See the (<a [^>]+>|)revised return checker(</a>|)\\.$',
     'ஏதாவது தவறு கண்டால் திருத்திய ரிட்டர்ன் $1 வரை திறந்திருக்கும். $2திருத்திய ரிட்டர்ன் சரிபார்ப்பு$3 பாருங்கள்.'),
    ('^Revision closed on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. If you find income you left out, an updated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     'திருத்தக் காலம் $1 அன்று முடிந்தது. விட்டுப்போன வருமானம் கண்டால் புதுப்பித்த ரிட்டர்ன் $2 வரை திறந்திருக்கும்.'),
    ('^The updated return window ran until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. After that, the department can still reassess\\.$',
     'புதுப்பித்த ரிட்டர்ன் காலம் $1 வரை இருந்தது. அதன் பிறகும் துறை மீண்டும் மதிப்பீடு செய்யலாம்.'),
    ('^Miss it and a belated return is open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), with a late fee of (.+?) \\(section 428\\(a\\)\\), plus (1%) a month on unpaid tax \\(section 423\\)\\.$',
     'தேதி தவறினால் தாமத ரிட்டர்ன் $1 வரை திறந்திருக்கும், $2 தாமதக் கட்டணம் (பிரிவு 428(a)), செலுத்தாத வரிக்கு மாதம் $3 வட்டியுடன் (பிரிவு 423).'),
    ('^Interest on (−?₹[\\d,.]+) unpaid: (−?₹[\\d,.]+) for (\\d+) months? to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), and (−?₹[\\d,.]+) if you file on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\.$',
     '$1 நிலுவை வரிக்கு வட்டி: $4 வரை $3 மாதங்களுக்கு $2, $6 அன்று தாக்கல் செய்தால் $5.'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}) \\(after a filed return, possibly only from the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): check the portal\\)$',
     '$1 வரை திறந்திருக்கும் (தாக்கல் செய்த ரிட்டர்னுக்குப் பின் ஒருவேளை $2-க்கு அடுத்த நாளிலிருந்துதான்: போர்ட்டலில் பாருங்கள்)'),
    ('^Open until (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 வரை திறந்திருக்கும்'),
    ('^Closed since (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 முதல் மூடப்பட்டது'),
    ('^From the day after (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1-க்கு அடுத்த நாளிலிருந்து'),
    ('^(₹[\\d,]+) fee, plus interest$',
     '$1 கட்டணம், கூடவே வட்டி'),
    ('^(₹[\\d,]+) fee$',
     '$1 கட்டணம்'),
    ('^No fee to (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 வரை கட்டணம் இல்லை'),
    ('^(\\d+%) to (\\d+%) more tax$',
     '$1 முதல் $2 வரை கூடுதல் வரி'),
    ('^(\\d+%) more tax$',
     '$1 கூடுதல் வரி'),
    ('^Checked as on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. E-verify any return within (\\d+) days, or it counts as not filed\\. Information, not advice: for a year under assessment, ask a chartered accountant\\.$',
     '$1 அன்றைய நிலையில் பார்த்தது. எந்த ரிட்டர்னையும் $2 நாட்களுக்குள் இ-சரிபார்ப்பு செய்யுங்கள், இல்லையெனில் தாக்கல் செய்யாததாகக் கருதப்படும். இது தகவல், ஆலோசனை அல்ல: மதிப்பீடு நடக்கும் ஆண்டுக்கு பட்டயக் கணக்காளரிடம் கேளுங்கள்.'),
    ('^My 2026-27 return routes: (.+)$',
     '2026-27 ரிட்டர்னுக்கான என் வழிகள்: $1'),
]
