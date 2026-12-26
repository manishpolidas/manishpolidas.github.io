"""ta page ta/corporate-action-cost-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/corporate_action.py (the form) and static/t/corporate-action.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='போனஸ், ரைட்ஸ், டீமெர்ஜர் செலவு கணக்கீட்டி',
    title='போனஸ் பங்குகள், ரைட்ஸ் இஷ்யூ, டீமெர்ஜர்: செலவும் வைத்திருக்கும் தேதியும்' + " | " + C.SITE_NAME,
    desc='போனஸ் இஷ்யூ, ரைட்ஸ் இஷ்யூ அல்லது டீமெர்ஜருக்குப் பின் ஒவ்வொரு லாட்டின் செலவும் வைத்திருக்கும் தேதியும், 2025 சட்டப் பிரிவு 90(6), 73, 2(101) படி.',
    blurb='போனஸ் பங்குகள், ரைட்ஸ் பங்குகள் அல்லது டீமெர்ஜரில் பங்குகள் கிடைத்ததா? ஒவ்வொரு லாட்டின் செலவையும் தேதியையும் பாருங்கள்.',
    h1='போனஸ், ரைட்ஸ், டீமெர்ஜர் செலவு கணக்கீட்டி',
    lede='போனஸ் இஷ்யூ, ரைட்ஸ் இஷ்யூ அல்லது டீமெர்ஜர் உங்கள் பங்குகளைத் தனித்தனி லாட்களாகப் பிரிக்கிறது, ஒவ்வொன்றுக்கும் தனிச் செலவும் தேதியும். உங்களிடம் இருந்த பங்குகளையும் நிறுவனத்தின் விதிகளையும் உள்ளிடுங்கள். ஒவ்வொரு லாட்டின் செலவு, ஒரு பங்கின் செலவு, எந்தத் தேதியிலிருந்து கணக்கிடப்படும், எப்போது நீண்ட காலமாகும் என்பது தெரியும்.',
    small='பங்கின் பின்னங்கள் விடப்படுகின்றன. காட்டிய தேதியிலிருந்து 12 மாதங்கள் (பட்டியலிடப்பட்டவை) அல்லது 24 மாதங்கள் முடிந்த மறுநாள் முதல் லாட் நீண்ட காலமாகிறது; ஆகவே சரியாக ஆண்டு நிறைவு நாளில் விற்பது இன்னும் குறுகிய காலம். உண்மையான எண்களை உங்கள் ஒப்பந்தக் குறிப்புகளும் நிறுவன அறிவிப்பும் தீர்மானிக்கின்றன. ' + SHORT,
    secs=[
        ('ஒவ்வொரு கார்ப்பரேட் நடவடிக்கைக்கும் விதிகள்', [
            'போனஸ் பங்குகளின் செலவு பூஜ்ஜியம், அவை ஒதுக்கீட்டு (allotment) தேதியிலிருந்து கணக்கிடப்படும் (பிரிவு 90(6)(d), பழைய 55(2)(aa); பிரிவு 2(101)). அசல் பங்குகள் தங்கள் செலவையும் தேதியையும் வைத்துக்கொள்ளும். வாங்கிய ரைட்ஸ் பங்குகளின் செலவு நீங்கள் செலுத்தியதே (பிரிவு 90(6)(c)), அவை ஒதுக்கீட்டுத் தேதியிலிருந்து கணக்கிடப்படும். விற்ற அல்லது விட்டுக்கொடுத்த ரைட்ஸ் உரிமையின் செலவு பூஜ்ஜியம், அது சலுகைத் தேதியிலிருந்து கணக்கிடப்படும் (பிரிவு 90(6)(b)).',
            'டீமெர்ஜரில் புதிய நிறுவனப் பங்குகளின் செலவு உங்கள் அசல் செலவில் A × B ÷ C, மீதி அசல் பங்குகளிடம் இருக்கும் (பிரிவு 73, அட்டவணை: வரிசை 14, 15, பழைய 49(2C), (2D)). B என்பது டீமெர்ஜரில் மாற்றப்பட்ட சொத்துகளின் நிகர புத்தக மதிப்பு, C என்பது டீமெர்ஜருக்குச் சற்று முன் நிறுவனத்தின் நிகர மதிப்பு: செலுத்தப்பட்ட பங்கு மூலதனமும் பொது இருப்புகளும் (பிரிவு 73(2)(c)). புதிய நிறுவனம் இந்திய நிறுவனமானால் அதன் பங்குகள் அசல் பங்குகளை வாங்கிய தேதியிலிருந்து கணக்கிடப்படும் (பிரிவு 2(101)).',
        ]),
        ('குறுகிய காலமா, நீண்ட காலமா', [
            'இந்தியப் பங்குச் சந்தையில் பட்டியலிடப்பட்ட பங்குகள் 12 மாதங்களுக்கு மேல் வைத்திருந்தால் நீண்ட காலம்; பட்டியலிடப்படாத அல்லது வெளிநாட்டுப் பங்குகள் 24 மாதங்களுக்கு மேல் (பிரிவு 2(101), பழைய 2(42A)). போனஸ், ரைட்ஸ் பங்குகளின் கணக்கு ஒதுக்கீட்டுத் தேதியிலிருந்து தனியாகத் தொடங்குகிறது; அசல் பங்குகள் நீண்ட காலமாக இருந்தாலும் இவை குறுகிய காலமாக இருக்கலாம்.',
            'பங்குகள் கிடைப்பது விற்பனை அல்ல. எங்கள் புரிதலில் வரி விற்கும்போது மட்டுமே வரும்; அப்போது இந்தச் செலவும் தேதியும் பயன்படும்.',
        ]),
    ],
)

W = {}

E = {
    'The corporate action':
        'கார்ப்பரேட் நடவடிக்கை',
    'What did the company do?':
        'நிறுவனம் என்ன செய்தது?',
    'Bonus issue':
        'போனஸ் இஷ்யூ',
    'Rights issue':
        'ரைட்ஸ் இஷ்யூ',
    'Demerger':
        'டீமெர்ஜர்',
    'Are the shares listed on a stock exchange in India?':
        'பங்குகள் இந்தியப் பங்குச் சந்தை ஒன்றில் பட்டியலிடப்பட்டவையா?',
    'Listed: long-term after 12 months. Otherwise after 24 months (section 2(101))':
        'பட்டியலிடப்பட்டவை: 12 மாதங்களுக்குப் பின் நீண்ட காலம். இல்லையெனில் 24 மாதங்களுக்குப் பின் (பிரிவு 2(101))',
    'Your shares before it':
        'அதற்கு முன் உங்கள் பங்குகள்',
    'Number of shares you held':
        'உங்களிடம் இருந்த பங்குகளின் எண்ணிக்கை',
    'Before the bonus, rights or demerger':
        'போனஸ், ரைட்ஸ் அல்லது டீமெர்ஜருக்கு முன்',
    'What you paid for them, in all':
        'அவற்றுக்கு மொத்தம் செலுத்தியது',
    '₹, with the charges of buying':
        '₹, வாங்கும் செலவுகளுடன்',
    'Date you bought them':
        'அவற்றை வாங்கிய தேதி',
    'Shares bought on different days: one purchase at a time':
        'வெவ்வேறு நாட்களில் வாங்கிய பங்குகள்: ஒரு முறைக்கு ஒரு வாங்குதல்',
    'The company’s terms':
        'நிறுவனத்தின் விதிகள்',
    'New shares in the ratio':
        'விகிதத்தில் புதிய பங்குகள்',
    'The first number: 1 in a 1:2 ratio':
        'முதல் எண்: 1:2 விகிதத்தில் 1',
    'For every this many shares held':
        'ஒவ்வொரு இத்தனை பங்குகளுக்கும்',
    'The second number: 2 in a 1:2 ratio':
        'இரண்டாம் எண்: 1:2 விகிதத்தில் 2',
    'Date of allotment':
        'ஒதுக்கீட்டு (allotment) தேதி',
    'For rights you sold, the date of the offer':
        'விற்ற ரைட்ஸுக்குச் சலுகைத் தேதி',
    'Did you take the rights shares?':
        'ரைட்ஸ் பங்குகளை வாங்கினீர்களா?',
    'Yes, I paid for them':
        'ஆம், அவற்றுக்குப் பணம் செலுத்தினேன்',
    'No, I sold or gave up the right':
        'இல்லை, உரிமையை விற்றேன் அல்லது விட்டுக்கொடுத்தேன்',
    'Price paid per rights share':
        'ஒரு ரைட்ஸ் பங்குக்குச் செலுத்திய விலை',
    '₹, as in the offer':
        '₹, சலுகையில் உள்ளபடி',
    'What did the company publish?':
        'நிறுவனம் என்ன வெளியிட்டது?',
    'Net book value and net worth':
        'நிகர புத்தக மதிப்பும் நிகர மதிப்பும்',
    'A cost split percentage':
        'செலவுப் பகிர்வு சதவீதம்',
    'Net book value of the assets transferred':
        'டீமெர்ஜரில் மாற்றப்பட்ட சொத்துகளின் நிகர புத்தக மதிப்பு (net book value)',
    'As the company published it, in any unit, such as ₹ crore':
        'நிறுவனம் வெளியிட்டபடி, எந்த அலகிலும், எ.கா. ₹ கோடி',
    'Net worth of the company before the demerger':
        'டீமெர்ஜருக்கு முன் நிறுவனத்தின் நிகர மதிப்பு',
    'Paid-up capital plus general reserves, in the same unit':
        'செலுத்தப்பட்ட மூலதனமும் பொது இருப்புகளும், அதே அலகில்',
    'Share of the cost for the new company, in %':
        'புதிய நிறுவனத்தின் பங்குச் செலவு, %-இல்',
    'From the company’s note to shareholders':
        'பங்குதாரர்களுக்கான நிறுவனக் குறிப்பிலிருந்து',
    'Enter your shares and the company’s terms to see each lot.':
        'ஒவ்வொரு லாட்டையும் பார்க்க உங்கள் பங்குகளையும் நிறுவன விதிகளையும் உள்ளிடுங்கள்.',
    'Your lots':
        'உங்கள் லாட்கள்',
    'Short-term or long-term on the sale date':
        'விற்கும் தேதியில் குறுகிய காலமா நீண்ட காலமா',
    'Tax on the shares you sell':
        'விற்கும் பங்குகளுக்கான வரி',
    'Check the dates.':
        'தேதிகளைச் சரிபாருங்கள்.',
    'Enter the number of shares you held and the date you bought them.':
        'உங்களிடம் இருந்த பங்குகளின் எண்ணிக்கையையும் வாங்கிய தேதியையும் உள்ளிடுங்கள்.',
    'Enter what you paid for the shares.':
        'பங்குகளுக்கு நீங்கள் செலுத்தியதை உள்ளிடுங்கள்.',
    'Enter the ratio: new shares for every so many shares held.':
        'விகிதத்தை உள்ளிடுங்கள்: ஒவ்வொரு இத்தனை பங்குகளுக்கும் எத்தனை புதிய பங்குகள்.',
    'At this ratio your shares get no new share. Check the ratio and the number of shares.':
        'இந்த விகிதத்தில் உங்களுக்கு ஒரு புதிய பங்கும் கிடைக்காது. விகிதத்தையும் பங்குகளின் எண்ணிக்கையையும் சரிபாருங்கள்.',
    'Enter the date of the offer.':
        'சலுகைத் தேதியை உள்ளிடுங்கள்.',
    'Enter the date of allotment.':
        'ஒதுக்கீட்டுத் தேதியை உள்ளிடுங்கள்.',
    'The date of allotment is before the date you bought the shares. Check both dates.':
        'ஒதுக்கீட்டுத் தேதி பங்குகளை வாங்கிய தேதிக்கு முன் உள்ளது. இரண்டு தேதிகளையும் சரிபாருங்கள்.',
    'Enter the price you paid per rights share.':
        'ஒரு ரைட்ஸ் பங்குக்குச் செலுத்திய விலையை உள்ளிடுங்கள்.',
    'Enter the net book value and the net worth the company published.':
        'நிறுவனம் வெளியிட்ட நிகர புத்தக மதிப்பையும் நிகர மதிப்பையும் உள்ளிடுங்கள்.',
    'The net book value is more than the net worth: that would put more than your whole cost on the new shares. Check the company’s figures.':
        'நிகர புத்தக மதிப்பு நிகர மதிப்பைவிட அதிகம்: இதனால் புதிய பங்குகளுக்கு உங்கள் முழுச் செலவைவிட அதிகம் போகும். நிறுவனத்தின் எண்களைச் சரிபாருங்கள்.',
    'Lot':
        'லாட்',
    'Shares':
        'பங்குகள்',
    'Cost per share':
        'ஒரு பங்கின் செலவு',
    'Held from':
        'எந்தத் தேதியிலிருந்து',
    'Long-term if sold from':
        'இந்தத் தேதி முதல் விற்றால் நீண்ட காலம்',
    'Original shares':
        'அசல் பங்குகள்',
    'Original shares, after the demerger':
        'அசல் பங்குகள், டீமெர்ஜருக்குப் பின்',
    'Bonus shares':
        'போனஸ் பங்குகள்',
    'Rights shares':
        'ரைட்ஸ் பங்குகள்',
    'Rights entitlement sold':
        'விற்ற ரைட்ஸ் உரிமை',
    'New company’s shares':
        'புதிய நிறுவனப் பங்குகள்',
    'New shares':
        'புதிய பங்குகள்',
    'Cost of the bonus shares':
        'போனஸ் பங்குகளின் செலவு',
    'Nil (section 90(6)(d))':
        'பூஜ்ஜியம் (பிரிவு 90(6)(d))',
    'Cost of the rights shares':
        'ரைட்ஸ் பங்குகளின் செலவு',
    'Cost of the rights entitlement':
        'ரைட்ஸ் உரிமையின் செலவு',
    'Nil (section 90(6)(b))':
        'பூஜ்ஜியம் (பிரிவு 90(6)(b))',
    'New company’s share of the cost':
        'புதிய நிறுவனத்தின் பங்குச் செலவு',
    'Left with the original shares':
        'அசல் பங்குகளிடம் மீதமுள்ள செலவு',
    'Whether a rights entitlement counts as listed for the 12-month rule is not settled here. Most are sold within weeks of the offer, which is short-term either way.':
        'ரைட்ஸ் உரிமை 12 மாத விதிக்குப் பட்டியலிடப்பட்டதாகக் கருதப்படுமா என்பது இங்கே தீர்மானிக்கப்படவில்லை. பெரும்பாலானவை சலுகைக்குப் பின் சில வாரங்களில் விற்கப்படுகின்றன; அது எப்படியும் குறுகிய காலமே.',
    'As we read the Act, the new company’s shares keep your purchase date only if it is an Indian company (section 2(101)). Net worth is the paid-up share capital plus general reserves in the company’s books just before the demerger (section 73(2)(c)). Use the figures the company published.':
        'எங்கள் புரிதலில் புதிய நிறுவனம் இந்திய நிறுவனமாக இருந்தால் மட்டுமே அதன் பங்குகள் உங்கள் வாங்கிய தேதியை வைத்துக்கொள்ளும் (பிரிவு 2(101)). நிகர மதிப்பு என்பது டீமெர்ஜருக்குச் சற்று முன் நிறுவனக் கணக்குகளில் உள்ள செலுத்தப்பட்ட பங்கு மூலதனமும் பொது இருப்புகளும் (பிரிவு 73(2)(c)). நிறுவனம் வெளியிட்ட எண்களையே பயன்படுத்துங்கள்.',
    'Fractions of a share are left out; companies usually pay cash for them. Check the number of shares in your demat account.':
        'பங்கின் பின்னங்கள் விடப்பட்டுள்ளன; நிறுவனங்கள் பொதுவாக அவற்றுக்குப் பணம் தருகின்றன. உங்கள் டீமேட் கணக்கில் பங்குகளின் எண்ணிக்கையைச் சரிபாருங்கள்.',
    'Listed shares bought, or bonus shares allotted, before 1 February 2018 may take a higher cost: the price on 31 January 2018 (section 90(7)). The share capital gains calculator works that out.':
        '1 பிப்ரவரி 2018-க்கு முன் வாங்கிய பட்டியலிடப்பட்ட பங்குகள், அல்லது அதற்கு முன் ஒதுக்கப்பட்ட போனஸ் பங்குகள், அதிகச் செலவை எடுக்கலாம்: 31 ஜனவரி 2018 விலை (பிரிவு 90(7)). பங்கு மூலதன ஆதாயக் கணக்கீட்டி அதைக் கணக்கிடும்.',
    'For shares held from before 1 April 2001 you may take their value on 1 April 2001 as the cost instead (section 90(9)(a)).':
        '1 ஏப்ரல் 2001-க்கு முன்பிருந்து வைத்திருக்கும் பங்குகளுக்குச் செலவுக்குப் பதிலாக 1 ஏப்ரல் 2001 மதிப்பை எடுக்கலாம் (பிரிவு 90(9)(a)).',
    'Information, not advice. The company’s notice and your contract notes decide the real cost and dates. Getting the shares is not a sale: the cost and date are used when you sell.':
        'இது தகவல், ஆலோசனை அல்ல. உண்மையான செலவையும் தேதிகளையும் நிறுவன அறிவிப்பும் உங்கள் ஒப்பந்தக் குறிப்புகளும் தீர்மானிக்கின்றன. பங்குகள் கிடைப்பது விற்பனை அல்ல: செலவும் தேதியும் விற்கும்போது பயன்படும்.',
}

P = [
    ('^(<em>|)([\\d,]+)(</em>|) bonus shares at (<em>|)nil(</em>|) cost$',
     '$1$2$3 போனஸ் பங்குகள், $4பூஜ்ஜியம்$5 செலவில்'),
    ('^(<em>|)([\\d,]+)(</em>|) rights shares at a cost of (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '$1$2$3 ரைட்ஸ் பங்குகள், செலவு $4$5$6'),
    ('^Rights entitlement sold: cost (<em>|)nil(</em>|)$',
     'விற்ற ரைட்ஸ் உரிமை: செலவு $1பூஜ்ஜியம்$2'),
    ('^(<em>|)(−?₹[\\d,.]+)(</em>|) of your cost moves to the new company’s shares$',
     'உங்கள் செலவில் $1$2$3 புதிய நிறுவனப் பங்குகளுக்குச் செல்கிறது'),
    ('^Your bonus shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'உங்கள் போனஸ் பங்குகள் $1 முதல் கணக்கிடப்படும், அது ஒதுக்கீட்டுத் தேதி (பிரிவு 2(101)). அசல் பங்குகள் தங்கள் செலவையும் தேதியையும் வைத்துக்கொள்ளும்.'),
    ('^Your rights shares are held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of allotment \\(section 2\\(101\\)\\)\\. Your original shares keep their cost and date\\.$',
     'உங்கள் ரைட்ஸ் பங்குகள் $1 முதல் கணக்கிடப்படும், அது ஒதுக்கீட்டுத் தேதி (பிரிவு 2(101)). அசல் பங்குகள் தங்கள் செலவையும் தேதியையும் வைத்துக்கொள்ளும்.'),
    ('^The whole price you got for the right, less the costs of selling, is the gain\\. It is held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date of the offer \\(section 2\\(101\\)\\)\\.$',
     'உரிமைக்குக் கிடைத்த முழு விலை, விற்பனைச் செலவு கழித்து, ஆதாயம். இது $1 முதல் கணக்கிடப்படும், அது சலுகைத் தேதி (பிரிவு 2(101)).'),
    ('^Both lots count as held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4}), the date you bought the original shares \\(section 2\\(101\\)\\)\\. Their costs add up to the (−?₹[\\d,.]+) you paid\\.$',
     'இரண்டு லாட்களும் $1 முதல் கணக்கிடப்படும், அசல் பங்குகளை நீங்கள் வாங்கிய தேதி (பிரிவு 2(101)). இரண்டின் செலவும் சேர்ந்து நீங்கள் செலுத்திய $2.'),
    ('^([\\d,]+) × (\\d+) ÷ (\\d+), whole shares only$',
     '$1 × $2 ÷ $3, முழுப் பங்குகள் மட்டும்'),
    ('^([\\d,]+) × (−?₹[\\d,.]+) \\(section 90\\(6\\)\\(c\\)\\)$',
     '$1 × $2 (பிரிவு 90(6)(c))'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+)% \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2% (பிரிவு 73, அட்டவணை: வரிசை 14)'),
    ('^(−?₹[\\d,.]+) × ([\\d,.]+) ÷ ([\\d,.]+) \\(section 73, Table: Sl\\. No\\. 14\\)$',
     '$1 × $2 ÷ $3 (பிரிவு 73, அட்டவணை: வரிசை 14)'),
    ('^(−?₹[\\d,.]+) − (−?₹[\\d,.]+) \\(Sl\\. No\\. 15\\)$',
     '$1 − $2 (வரிசை 15)'),
    ('^Enter the percentage the company gives, more than (\\d+) and up to (\\d+)\\.$',
     'நிறுவனம் தந்த சதவீதத்தை உள்ளிடுங்கள், $1-க்கு மேல், $2 வரை.'),
    ('^([\\d,]+) shares, cost (Nil|−?₹[\\d,.]+), held from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 பங்குகள், செலவு $2, $3 முதல்'),
    ('^(Original shares|Original shares, after the demerger|Bonus shares|Rights shares|Rights entitlement sold|New company’s shares): (.+)$',
     '$1: $2'),
]
