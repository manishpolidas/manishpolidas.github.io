"""ta page ta/defective-return-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/defective_return.py (the form) and static/t/defective-return.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='குறைபாடுள்ள ரிட்டர்ன் (defective return) சரிபார்ப்பு',
    title='குறைபாடுள்ள ரிட்டர்ன் சரிபார்ப்பு: பிரிவு 263(7), விதி 166, எப்படிச் சரிசெய்வது' + " | " + C.SITE_NAME,
    desc='விதி 166-இன் நான்கு குறைபாடுகளில் எது உங்கள் ரிட்டர்னுக்குப் பொருந்தும், எப்படிச் சரிசெய்வது, அறிவிப்புக்குப் பதில் தர 15 நாட்கள், செல்லாத ரிட்டர்னின் பொருள்.',
    blurb='குறைபாடுள்ள ரிட்டர்ன் அறிவிப்பு வந்ததா? நான்கு நிபந்தனைகளில் எது பொருந்தும், எப்படிச் சரிசெய்வது, எந்தத் தேதிக்குள் என்று பாருங்கள்.',
    h1='குறைபாடுள்ள ரிட்டர்ன் (defective return) சரிபார்ப்பு',
    lede='உங்கள் வருமான வரி ரிட்டர்ன் குறைபாடுள்ளது என்று அறிவிப்பு வந்ததா, அல்லது அதைத் தவிர்க்க விரும்புகிறீர்களா? சில கேள்விகளுக்குப் பதில் அளியுங்கள். விதி 166-இன் எந்த நிபந்தனை பொருந்தும், எப்படிச் சரிசெய்வது, அறிவிப்புக்குப் பதில் தரும் கடைசித் தேதி, சரிசெய்யாவிட்டால் என்ன ஆகும் என்பவை தெரியும்.',
    small='பதினைந்து நாட்கள் அறிவிப்புத் தேதிக்கு அடுத்த நாளிலிருந்து எண்ணப்படுகின்றன; விடுமுறையில் விழும் கடைசி நாள் தள்ளிவைக்கப்படுவதில்லை. உங்கள் தேதியை அறிவிப்பே தீர்மானிக்கிறது. இது ஒரு வழிகாட்டி, உங்கள் ரிட்டர்ன் பற்றிய தீர்ப்பு அல்ல. ' + SHORT,
    secs=[
        ('விதி 166-இன் நான்கு நிபந்தனைகள்', [
            'வருமான வரி விதிகள், 2026-இன் விதி 166(1)-இன்படி ரிட்டர்ன் குறைபாடுள்ளதாவது: (a) உங்களுக்குப் பொருந்தும் ஏதேனும் பகுதி, அட்டவணை அல்லது நெடுவரிசை நிரப்பப்படாதபோது, ஒவ்வொரு தலைப்பின் கீழான வருமானம், மொத்த வருமானம் (gross total income), மொத்த வரிக்குரிய வருமானம் உட்பட; (b) கணக்குகளுக்கு வரித் தணிக்கை தேவைப்பட்டு (பிரிவு 63, பழைய 44AB) தணிக்கை அறிக்கை ரிட்டர்னுக்கு முன் தாக்கல் ஆகாதபோது; (c) புதுப்பிக்கப்பட்ட ரிட்டர்னில் (பிரிவு 263(6)) பிரிவு 267-இன் கீழ் செலுத்திய வரி விவரம் இல்லாதபோது; (d) முன்கொண்டுவந்த MAT அல்லது AMT வரவு உங்கள் சமீபத்திய ரிட்டர்னில் முன்கொண்டுசென்ற, அனுமதிக்கப்பட்ட வரவுடன் பொருந்தாதபோது.',
            'மத்திய நேரடி வரிகள் வாரியம் சிலருக்கு ஒரு நிபந்தனையை நீக்கவோ மாற்றவோ அறிவிக்கலாம் (விதி 166(2)). இந்தப் பக்கம் அத்தகைய அறிவிப்புகளைச் சரிபார்க்காது.',
        ]),
        ('பிரிவு 263(7) என்ன சொல்கிறது', [
            'மதிப்பீட்டு அதிகாரி குறைபாட்டைத் தெரிவித்து, அதைச் சரிசெய்ய அறிவிப்புத் தேதியிலிருந்து பதினைந்து நாட்கள் தரலாம், விண்ணப்பித்தால் கூடுதல் நேரம் (பிரிவு 263(7)(a), பழைய 139(9)). நேரத்தில் சரிசெய்யாவிட்டால் ரிட்டர்ன் செல்லாததாக, தாக்கலே செய்யாதது போலக் கருதப்படும் (பிரிவு 263(7)(b)). எங்கள் புரிதலில் அப்போது தாமதமான அல்லது தாக்கல் செய்யாத ரிட்டர்னுக்கான வட்டி (பிரிவு 423, பழைய 234A) வரலாம், அந்த ரிட்டர்னின் நஷ்டத்தை முன்கொண்டுசெல்ல முடியாது (பிரிவு 121, பழைய 80).',
            'தாமதமாக ஆனால் மதிப்பீட்டுக்கு முன் சரிசெய்தால், அதிகாரி தாமதத்தை மன்னித்து ரிட்டர்னைச் செல்லுபடியாகக் கருதலாம் (பிரிவு 263(7)(c)). போர்ட்டலின் e-Proceedings FAQ அறிவிப்பு கிடைத்ததிலிருந்து 15 நாட்கள் என்கிறது; அறிவிப்பிலுள்ள தேதியைப் பின்பற்றி விரைவில் பதில் அளியுங்கள்.',
        ]),
    ],
)

W = {}

E = {
    'Your return':
        'உங்கள் ரிட்டர்ன்',
    'Which return is it?':
        'இது எந்த ரிட்டர்ன்?',
    'Original, late or revised':
        'அசல், தாமதமான அல்லது திருத்திய',
    'Updated return':
        'புதுப்பிக்கப்பட்ட ரிட்டர்ன்',
    'An updated return is the one filed with extra tax under section 263(6) (old 139(8A))':
        'கூடுதல் வரியுடன் பிரிவு 263(6) (பழைய 139(8A)) கீழ் தாக்கல் செய்வதே புதுப்பிக்கப்பட்ட ரிட்டர்ன்',
    'Is any part of the return that applies to you left blank?':
        'உங்களுக்குப் பொருந்தும் ரிட்டர்னின் ஏதேனும் பகுதி நிரப்பப்படாமல் விடப்பட்டதா?',
    'Not sure':
        'உறுதியாகத் தெரியவில்லை',
    'A schedule, part, statement or column, including income under each head, gross total income and total income':
        'ஏதேனும் அட்டவணை, பகுதி, அறிக்கை அல்லது நெடுவரிசை, ஒவ்வொரு தலைப்பின் கீழான வருமானம், மொத்த வருமானம், மொத்த வரிக்குரிய வருமானம் உட்பட',
    'Audit, tax paid and MAT credit':
        'தணிக்கை, செலுத்திய வரி, MAT வரவு',
    'Do your accounts need a tax audit under section 63?':
        'உங்கள் கணக்குகளுக்குப் பிரிவு 63-இன் கீழ் வரித் தணிக்கை தேவையா?',
    'Old section 44AB':
        'பழைய பிரிவு 44AB',
    'Was the audit report filed before the return?':
        'தணிக்கை அறிக்கை ரிட்டர்னுக்கு முன் தாக்கல் செய்யப்பட்டதா?',
    'Only if your accounts are audited':
        'உங்கள் கணக்குகள் தணிக்கை செய்யப்பட்டால் மட்டும்',
    'Are the details of the tax you paid filled in?':
        'நீங்கள் செலுத்திய வரியின் விவரங்கள் ரிட்டர்னில் நிரப்பப்பட்டுள்ளனவா?',
    'Only for an updated return: the tax, interest, fee and extra tax paid under section 267 (old 140B)':
        'புதுப்பிக்கப்பட்ட ரிட்டர்னுக்கு மட்டும்: பிரிவு 267 (பழைய 140B) கீழ் செலுத்திய வரி, வட்டி, கட்டணம், கூடுதல் வரி',
    'Do you claim MAT or AMT credit brought forward?':
        'முந்தைய ஆண்டுகளின் MAT அல்லது AMT வரவைக் கோருகிறீர்களா?',
    'Minimum alternate tax or alternate minimum tax paid in earlier years':
        'முந்தைய ஆண்டுகளில் செலுத்திய குறைந்தபட்ச மாற்று வரி (MAT) அல்லது மாற்றுக் குறைந்தபட்ச வரி (AMT)',
    'Does it match the credit carried forward in your latest return, as allowed?':
        'அது உங்கள் சமீபத்திய ரிட்டர்னில் முன்கொண்டுசென்ற, அனுமதிக்கப்பட்ட வரவுடன் பொருந்துகிறதா?',
    'Only if you claim MAT or AMT credit':
        'MAT அல்லது AMT வரவைக் கோரினால் மட்டும்',
    'The defect notice':
        'குறைபாட்டு அறிவிப்பு',
    'Date of the defect notice':
        'குறைபாட்டு அறிவிப்பின் தேதி',
    'Blank if you have not had one':
        'அறிவிப்பு வரவில்லை என்றால் காலியாக விடுங்கள்',
    'Check as on':
        'இந்தத் தேதியில் பார்க்கவும்',
    'Blank is today':
        'காலியாக விட்டால் இன்று',
    'Answer the questions to see the result.':
        'முடிவைப் பார்க்கக் கேள்விகளுக்குப் பதில் அளியுங்கள்.',
    'Check the dates.':
        'தேதிகளைச் சரிபாருங்கள்.',
    'Parts left blank (rule 166(1)(a))':
        'நிரப்பாத பகுதிகள் (விதி 166(1)(a))',
    'Audit report after the return (rule 166(1)(b))':
        'ரிட்டர்னுக்குப் பின் தணிக்கை அறிக்கை (விதி 166(1)(b))',
    'Updated return without tax paid details (rule 166(1)(c))':
        'செலுத்திய வரி விவரம் இல்லாத புதுப்பிக்கப்பட்ட ரிட்டர்ன் (விதி 166(1)(c))',
    'MAT or AMT credit not matching (rule 166(1)(d))':
        'MAT அல்லது AMT வரவு பொருந்தவில்லை (விதி 166(1)(d))',
    'Parts of the return left blank':
        'ரிட்டர்னில் நிரப்பாமல் விட்ட பகுதிகள்',
    'Audit report not filed before the return':
        'தணிக்கை அறிக்கை ரிட்டர்னுக்கு முன் தாக்கல் ஆகவில்லை',
    'Tax paid details missing in the updated return':
        'புதுப்பிக்கப்பட்ட ரிட்டர்னில் செலுத்திய வரி விவரம் இல்லை',
    'MAT or AMT credit does not match':
        'MAT அல்லது AMT வரவு பொருந்தவில்லை',
    'Fill in every schedule, part and column the form shows for your income, including income under each head, gross total income and total income. Then upload the corrected return.':
        'படிவத்தில் உங்கள் வருமானத்துக்குக் காட்டும் ஒவ்வொரு அட்டவணை, பகுதி, நெடுவரிசையையும் நிரப்புங்கள், ஒவ்வொரு தலைப்பின் கீழான வருமானம், மொத்த வருமானம், மொத்த வரிக்குரிய வருமானம் உட்பட. பிறகு திருத்திய ரிட்டர்னைப் பதிவேற்றுங்கள்.',
    'Have your chartered accountant file the tax audit report on the portal first. Then upload the corrected return, so that it comes after the report.':
        'முதலில் உங்கள் பட்டயக் கணக்காளர் மூலம் போர்ட்டலில் வரித் தணிக்கை அறிக்கையைத் தாக்கல் செய்யுங்கள். பிறகு திருத்திய ரிட்டர்னைப் பதிவேற்றுங்கள், அது அறிக்கைக்குப் பின் வரும்படி.',
    'Enter each challan for the tax, interest, fee and extra tax on the updated return. They must be paid before the updated return is filed (section 267(1)).':
        'புதுப்பிக்கப்பட்ட ரிட்டர்னில் வரி, வட்டி, கட்டணம், கூடுதல் வரியின் ஒவ்வொரு சலானையும் பதியுங்கள். இவை புதுப்பிக்கப்பட்ட ரிட்டர்ன் தாக்கல் செய்யும் முன்பே செலுத்தப்பட வேண்டும் (பிரிவு 267(1)).',
    'Claim only the credit carried forward in your latest return, as allowed to you after any change the department made, and correct the figure.':
        'உங்கள் சமீபத்திய ரிட்டர்னில் முன்கொண்டுசென்று, துறை செய்த எந்த மாற்றத்துக்குப் பிறகும் அனுமதிக்கப்பட்ட வரவை மட்டுமே கோரி, தொகையைத் திருத்துங்கள்.',
    'Not sure: go through each schedule the form shows for your income, and check that gross total income and total income are filled in.':
        'உறுதியாகத் தெரியவில்லை: படிவத்தில் உங்கள் வருமானத்துக்குக் காட்டும் ஒவ்வொரு அட்டவணையையும் பார்த்து, மொத்த வருமானமும் மொத்த வரிக்குரிய வருமானமும் நிரப்பப்பட்டுள்ளனவா என்று சரிபாருங்கள்.',
    'Not sure: compare the credit you claim with the credit carried forward in your latest return, after any change the department made to it.':
        'உறுதியாகத் தெரியவில்லை: நீங்கள் கோரும் வரவை சமீபத்திய ரிட்டர்னில் முன்கொண்டுசென்ற வரவுடன் ஒப்பிடுங்கள், துறை செய்த எந்த மாற்றத்துக்குப் பிறகும்.',
    'Applies':
        'பொருந்தும்',
    'Does not apply':
        'பொருந்தாது',
    'Not relevant':
        'தொடர்பில்லை',
    'Last date to fix (15 days, section 263(7)(a))':
        'சரிசெய்யக் கடைசித் தேதி (15 நாட்கள், பிரிவு 263(7)(a))',
    'Days left':
        'மீதி நாட்கள்',
    'Days late':
        'தாமத நாட்கள்',
    'If not fixed in time':
        'நேரத்தில் சரிசெய்யாவிட்டால்',
    'Invalid return':
        'செல்லாத ரிட்டர்ன்',
    'Fix it now with a revised return if that is still open, or within fifteen days of a defect notice (section 263(7)(a)).':
        'திருத்திய ரிட்டர்னுக்கான காலம் இன்னும் இருந்தால் இப்போதே அதன் மூலம் சரிசெய்யுங்கள், இல்லையெனில் குறைபாட்டு அறிவிப்பு வந்த பதினைந்து நாட்களுக்குள் (பிரிவு 263(7)(a)).',
    'Only the four conditions of rule 166(1) make a return defective. Check the ones marked below.':
        'விதி 166(1)-இன் நான்கு நிபந்தனைகளால் மட்டுமே ரிட்டர்ன் குறைபாடுள்ளதாகிறது. கீழே குறித்தவற்றைச் சரிபாருங்கள்.',
    'If a notice still came, read the defect it lists and check that part of the return: rule 166(1) has only these four conditions.':
        'இருந்தும் அறிவிப்பு வந்தால், அதில் குறிப்பிட்ட குறைபாட்டைப் படித்து ரிட்டர்னின் அந்தப் பகுதியைச் சரிபாருங்கள்: விதி 166(1)-இல் இந்த நான்கு நிபந்தனைகள் மட்டுமே உள்ளன.',
    'If the defect is not fixed in time, the return is treated as invalid, as if you had not filed it (section 263(7)(b)). As we read the Act, interest for a late or missing return can then run (section 423), and a loss in that return cannot be carried forward (section 121).':
        'நேரத்தில் குறைபாடு சரிசெய்யப்படாவிட்டால் ரிட்டர்ன் செல்லாததாக, நீங்கள் தாக்கலே செய்யாதது போலக் கருதப்படும் (பிரிவு 263(7)(b)). எங்கள் புரிதலில் அப்போது தாமதமான அல்லது தாக்கல் செய்யாத ரிட்டர்னுக்கான வட்டி வரலாம் (பிரிவு 423), அந்த ரிட்டர்னின் நஷ்டத்தை முன்கொண்டுசெல்ல முடியாது (பிரிவு 121).',
    'Fixed after the fifteen days but before the assessment is made, the Assessing Officer may excuse the delay (section 263(7)(c)).':
        'பதினைந்து நாட்களுக்குப் பிறகு ஆனால் மதிப்பீட்டுக்கு முன் சரிசெய்தால், மதிப்பீட்டு அதிகாரி தாமதத்தை மன்னிக்கலாம் (பிரிவு 263(7)(c)).',
    'The fifteen days are counted from the day after the date of the notice. The portal’s FAQ counts them from the day you receive it: go by the date in your notice, and ask for more time before it ends if you need it.':
        'பதினைந்து நாட்கள் அறிவிப்புத் தேதிக்கு அடுத்த நாளிலிருந்து எண்ணப்பட்டுள்ளன. போர்ட்டலின் FAQ அவற்றை அறிவிப்பு கிடைத்த நாளிலிருந்து எண்ணுகிறது: உங்கள் அறிவிப்பிலுள்ள தேதியைப் பின்பற்றுங்கள், தேவைப்பட்டால் காலம் முடியும் முன் கூடுதல் நேரம் கேளுங்கள்.',
    'The Board can notify people for whom a condition does not apply or applies with changes (rule 166(2)). This page does not check such notifications.':
        'வாரியம் சிலருக்கு ஒரு நிபந்தனையை நீக்கவோ மாற்றவோ அறிவிக்கலாம் (விதி 166(2)). இந்தப் பக்கம் அத்தகைய அறிவிப்புகளைச் சரிபார்க்காது.',
    'How to answer the notice':
        'அறிவிப்புக்கு எப்படிப் பதில் அளிப்பது',
    'On the e-filing portal: Pending Actions, then e-Proceedings, then View Notice.':
        'இ-ஃபைலிங் போர்ட்டலில்: Pending Actions, பிறகு e-Proceedings, பிறகு View Notice.',
    'Choose Agree and upload the corrected return, or Disagree and write why the return is not defective.':
        'Agree தேர்ந்தெடுத்துத் திருத்திய ரிட்டர்னைப் பதிவேற்றுங்கள், அல்லது Disagree தேர்ந்தெடுத்து ரிட்டர்ன் ஏன் குறைபாடுள்ளதல்ல என்று எழுதுங்கள்.',
    'Keep the Transaction ID, and e-verify the corrected return.':
        'Transaction ID-ஐ வைத்துக்கொள்ளுங்கள், திருத்திய ரிட்டர்னை இ-சரிபார்ப்பு (e-verify) செய்யுங்கள்.',
    'Value':
        'மதிப்பு',
    'Notice explainer':
        'அறிவிப்பு விளக்கம்',
    'Revised return checker':
        'திருத்திய ரிட்டர்ன் சரிபார்ப்பு',
    'Tax audit checker':
        'வரித் தணிக்கை சரிபார்ப்பு',
}

P = [
    ('^Your return looks (<em>|)defective(</em>|)$',
     'உங்கள் ரிட்டர்ன் $1குறைபாடுள்ளதாகத்$2 தெரிகிறது'),
    ('^Your return looks (<em>|)defective(</em>|) on (\\d+) counts$',
     'உங்கள் ரிட்டர்ன் $3 காரணங்களால் $1குறைபாடுள்ளதாகத்$2 தெரிகிறது'),
    ('^Check the parts you are (<em>|)not sure(</em>|) of$',
     '$1உறுதியாகத் தெரியாத$2 பகுதிகளைச் சரிபாருங்கள்'),
    ('^None of the four conditions (<em>|)applies(</em>|)$',
     'நான்கு நிபந்தனைகளில் எதுவும் $1பொருந்தவில்லை$2'),
    ('^Fix it by (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}): answer the notice on the e-filing portal with a corrected return\\.$',
     '$1-க்குள் சரிசெய்யுங்கள்: இ-ஃபைலிங் போர்ட்டலில் திருத்திய ரிட்டர்னுடன் அறிவிப்புக்குப் பதில் அளியுங்கள்.'),
    ('^The fifteen days ended on (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})\\. Fix it anyway: before the assessment, the Assessing Officer may still treat the return as valid \\(section 263\\(7\\)\\(c\\)\\)\\.$',
     'பதினைந்து நாட்கள் $1 அன்று முடிந்தன. இருந்தும் சரிசெய்யுங்கள்: மதிப்பீட்டுக்கு முன், மதிப்பீட்டு அதிகாரி ரிட்டர்னைச் செல்லுபடியாகக் கருதலாம் (பிரிவு 263(7)(c)).'),
    ('^(\\d+) days?$',
     '$1 நாட்கள்'),
    ('^(Parts left blank \\(rule 166\\(1\\)\\(a\\)\\)|Audit report after the return \\(rule 166\\(1\\)\\(b\\)\\)|Updated return without tax paid details \\(rule 166\\(1\\)\\(c\\)\\)|MAT or AMT credit not matching \\(rule 166\\(1\\)\\(d\\)\\)|Date of the defect notice|Last date to fix \\(15 days, section 263\\(7\\)\\(a\\)\\)|Days left|Days late|If not fixed in time): (.+)$',
     '$1: $2'),
]
