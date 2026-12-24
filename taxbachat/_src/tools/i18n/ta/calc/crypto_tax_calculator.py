"""Tamil page ta/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name='கிரிப்டோ வரி கால்குலேட்டர்',
    title=f"கிரிப்டோ வரி கால்குலேட்டர்: 30% வரி, 1% TDS, தமிழில், {Y} | {C.SITE_NAME}",
    desc='கிரிப்டோ விற்பனைகளை உள்ளிடுங்கள்: ஒவ்வொரு ஆதாயத்துக்கும் 30% வரி, அடக்கவிலை மட்டுமே கழிக்கப்படும், நஷ்டச் சரிக்கட்டல் இல்லை, 1% TDS வரவு, ஸ்டேக்கிங், மைனிங், ஏர்டிராப், பரிசுகள்.',
    blurb='ஒவ்வொரு கிரிப்டோ ஆதாயத்துக்கும் 30%, நஷ்டச் சரிக்கட்டல் இல்லை, 1% TDS வரவு, ஸ்டேக்கிங், பரிசுகள்.',
    h1='கிரிப்டோ வரி கால்குலேட்டர்',
    lede='கிரிப்டோ மற்றும் பிற மெய்நிகர் டிஜிட்டல் சொத்துகளின் (VDA) ஆதாயத்துக்கு நேரடியாக 30% வரி; வாங்கிய அடக்கவிலை மட்டுமே கழிக்கப்படும். ஒரு காயினின் நஷ்டம் வேறு காயினின் ஆதாயத்திலிருந்தோ வேறு எந்த வருமானத்திலிருந்தோ கழிக்கப்படாது. உங்கள் விற்பனைகளை உள்ளிட்டு, எவ்வளவு வரி வருகிறது, எந்த நஷ்டம் வீணாகிறது, எவ்வளவு TDS வரவு கிடைக்கிறது என்று பாருங்கள்.',
    small='கிரிப்டோவை முதலீடாகக் கருதும் குடியிருப்பாளர் (resident) தனிநபருக்கு (ஆதாயத்துக்கு 30%). ஸ்டேக்கிங், மைனிங், ஏர்டிராப் கிடைத்த நாளின் விலையில் அடுக்கு விகித வருமானமாக எடுத்துக்கொள்ளப்படுகிறது; சட்டத்தில் இதற்குத் தனி விதி இல்லை, சில CA-க்கள் மைனிங்கை வணிக வருமானமாகக் கருதலாம். 1% TDS மொத்த விற்பனையில் மதிப்பிடப்படுகிறது; எக்ஸ்சேஞ்ச்கள் ஒவ்வொரு வர்த்தகத்திலும் தனியாகப் பிடிக்கின்றன. ' + SHORT,
    secs=[('கிரிப்டோவுக்கு வரி எப்படி விதிக்கப்படுகிறது', [
        'ஆதாயத்துக்கு 30%: மெய்நிகர் டிஜிட்டல் சொத்துகளை விற்ற வருமானத்துக்கு 30% வரி (பிரிவு 115BBH, புதிய சட்டத்திலும் உண்டு), அதோடு 4% செஸ் (cess), பொருந்தினால் கூடுதல் கட்டணம் (surcharge). இது அடுக்குகளில் சேராது, எனவே ₹12 லட்சம் வரையிலான தள்ளுபடி (rebate) இதற்குப் பொருந்தாது.',
        'அடக்கவிலை மட்டுமே கழிக்கப்படும்: ஆதாயம் = கிடைத்தது கழித்தல் கொடுத்தது; வாங்கும் கட்டணம் அடக்கவிலையில் சேரும். விற்கும்போது எக்ஸ்சேஞ்ச் கட்டணம், கேஸ் கட்டணம், இணையம், மின்சாரம் கழிக்கப்படாது.',
        'நஷ்டம் வீணாகும்: ஒரு வர்த்தகத்தின் நஷ்டம் வேறு எந்த வருமானத்திலிருந்தும், வேறு கிரிப்டோ ஆதாயத்திலிருந்தும் கூடக் கழிக்கப்படாது, அடுத்த ஆண்டுக்கும் போகாது. ஒவ்வொரு விற்பனையும் தனி.',
        'விற்பனையின் மீது 1% TDS: எக்ஸ்சேஞ்ச், அல்லது நேரடி வர்த்தகத்தில் வாங்குபவர், விற்பனைத் தொகையில் 1% பிடிக்கிறார் (பிரிவு 194S, இப்போது 393(1)). இது வரவு (credit), தனி வரி அல்ல: உங்கள் வரியிலிருந்து கழிக்கப்படும் அல்லது ரீஃபண்ட் ஆகும்.',
        'Schedule VDA-வில் காட்டுங்கள்: ITR-2 அல்லது ITR-3 தாக்கல் செய்யுங்கள். ஒவ்வொரு விற்பனையின் தேதிகள், அடக்கவிலை, விற்பனைத் தொகை, வருமானம் தர வேண்டும். ITR-1, ITR-4 பொருந்தாது.']),
          ('ஸ்டேக்கிங், மைனிங், ஏர்டிராப், பரிசுகள்', [
        'ஸ்டேக்கிங், மைனிங், ஏர்டிராப்: இவற்றுக்குத் தனி விதி இல்லை. கிடைத்த நாளின் விலை அடுக்கு விகிதத்தில் வருமானம், அதுவே பின்னர் விற்கும்போது உங்கள் அடக்கவிலை என்பது பொதுவான கருத்து. தொகை பெரியதாக இருந்தால் CA-விடம் கேளுங்கள்.',
        'கிரிப்டோ பரிசுகள்: உறவினர்களிடமிருந்து வரும் பரிசுகளுக்கு வரி இல்லை. வேறு யாரிடமிருந்தாவது வரும் கிரிப்டோ பிற சொத்தாக (நகை, பங்குகள் போல) கணக்கிடப்படும்: ஓர் ஆண்டில் இவற்றின் மொத்தம் ₹50,000-ஐத் தாண்டினால் முழுவதும் அடுக்கு விகிதத்தில் வரிக்குட்பட்டது. பணப் பரிசுகளுக்குத் தனி ₹50,000 வரம்பு உண்டு.',
        'ஒரு காயினை வேறொன்றுக்கு மாற்றுவது, அந்த நாளின் விலையில் முதல் காயினை விற்பதாகும்.',
        '₹50,000 TDS வரம்பு விலக்கு அல்ல: அதற்கு மேல் தான் எக்ஸ்சேஞ்ச் 1% பிடிக்கத் தொடங்குகிறது. 30% வரி ஆதாயத்தின் முதல் ரூபாயிலிருந்தே, நீங்கள் ஒரு நாள் வைத்திருந்தாலும் பத்து ஆண்டுகள் வைத்திருந்தாலும்.'])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": 'நீங்கள் விற்ற அல்லது வேறு காயினுக்கு மாற்றிய ஒவ்வொரு சொத்துக்கும் ஒரு வரிசை.',
    "Add a sale": 'ஒரு விற்பனையைச் சேர்க்கவும்', "Asset": 'சொத்து', "Bitcoin, an NFT or a token. Only for your own reference": 'Bitcoin, ஒரு NFT அல்லது ஒரு டோக்கன். உங்கள் குறிப்புக்கு மட்டும்',
    "Bought for": 'வாங்கிய விலை', "What you paid for what you sold": 'விற்றதற்கு நீங்கள் கொடுத்தது',
    "Sold for": 'விற்ற விலை', "What you got, before the fee": 'கட்டணத்துக்கு முன் உங்களுக்குக் கிடைத்தது',
    "Fee when buying": 'வாங்கும்போது கட்டணம்', "Counts as part of the cost": 'அடக்கவிலையின் பகுதியாகக் கணக்கிடப்படும்',
    "Fee when selling": 'விற்கும்போது கட்டணம்', "Not deductible: shown so you can see it is left out": 'கழிக்க முடியாது: விடப்பட்டதைக் காண மட்டுமே காட்டப்படுகிறது',
    "Staking, mining, airdrops and gifts": 'ஸ்டேக்கிங், மைனிங், ஏர்டிராப், பரிசுகள்',
    "Staking, mining and airdrop income": 'ஸ்டேக்கிங், மைனிங், ஏர்டிராப் வருமானம்',
    "The value in rupees on the day you got each reward, added up": 'ஒவ்வொரு வெகுமதியும் கிடைத்த நாளின் ரூபாய் மதிப்பு, கூட்டியது',
    "Gifts of crypto from people who are not relatives": 'உறவினர் அல்லாதவர்களிடமிருந்து கிடைத்த கிரிப்டோ பரிசுகள்',
    "The value on the day, added up. Gifts from relatives are not taxed": 'அந்த நாளின் மதிப்பு, கூட்டியது. உறவினர்களிடமிருந்து வரும் பரிசுகளுக்கு வரி இல்லை',
    "Only if you have them": 'இருந்தால் மட்டும்', "TDS already deducted": 'ஏற்கனவே பிடித்தம் செய்யப்பட்ட TDS',
    "TDS limit that applies to you": 'உங்களுக்குப் பொருந்தும் TDS வரம்பு', "₹50,000 a year (most people)": 'ஆண்டுக்கு ₹50,000 (பெரும்பாலானவர்களுக்கு)', "₹10,000 a year": 'ஆண்டுக்கு ₹10,000',
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        'வணிக வருமானம் இல்லாத, அல்லது ₹1 கோடி வரை வணிக விற்றுமுதல் (தொழிலுக்கு ₹50 லட்சம்) உள்ள தனிநபர்கள், HUF-களுக்கு ₹50,000; மற்றவர்களுக்கு ₹10,000',
    "TDS shown in Form 26AS or your AIS": 'Form 26AS அல்லது உங்கள் AIS-இல் காட்டப்படும் TDS', "Blank: 1% of your sales is estimated": 'காலியாக விட்டால்: உங்கள் விற்பனையில் 1% என மதிப்பிடப்படும்',
    "Your other income": 'உங்கள் பிற வருமானம்', "For the year, before the standard deduction. Blank if none": 'ஆண்டுக்கு, நிலையான கழிவுக்கு முன். இல்லையெனில் காலியாக விடுங்கள்',
    "Interest, rent after its 30% deduction, business profit": 'வட்டி, 30% கழிவுக்குப் பிறகான வாடகை, வணிக லாபம்',
    "Your regime": 'உங்கள் வரி முறை', "60 and 80 change the old regime only": '60, 80 வயதுகள் பழைய முறையை மட்டுமே மாற்றும்',
    "Deductions in the old regime": 'பழைய முறையில் கழிவுகள்', "80C, 80D and the rest. Ignored in the new regime": '80C, 80D மற்றும் பிற. புதிய முறையில் கணக்கில் கொள்ளப்படாது', "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": '80C, 80D மற்றும் பிற (இப்போது பிரிவுகள் 123 முதல் 154). புதிய முறையில் கணக்கில் கொள்ளப்படாது',
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": 'உங்கள் ஆதாயங்கள் எந்த வரி விகிதத்தில் வருகின்றன என்பதைக் காண இது பயன்படுகிறது. நீங்கள் இந்தியாவில் குடியிருப்பாளர் (resident) என்று எடுத்துக்கொள்ளப்படுகிறது.',
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": 'வரியைப் பார்க்க உங்கள் கிரிப்டோ விற்பனைகளைச் சேர்க்கவும்.',
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        'பரிசாகக் கிடைத்த கிரிப்டோ நகை அல்லது பங்குகள் போன்ற பிற சொத்தாகக் கணக்கிடப்படும்: உறவினர் அல்லாதவர்களிடமிருந்து ஓர் ஆண்டில் ₹50,000 அல்லது அதற்குக் குறைவாக வந்தால் வரி இல்லை. பணப் பரிசுகளுக்குத் தனி ₹50,000 வரம்பு உண்டு. வரியைப் பார்க்க உங்கள் வர்த்தகங்களை, அல்லது ஸ்டேக்கிங், மைனிங், ஏர்டிராப் வருமானத்தைச் சேர்க்கவும்.',
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        'ஒவ்வொரு விற்பனையையும் சேர்க்கவும்: நீங்கள் கொடுத்ததும் உங்களுக்குக் கிடைத்ததும். இரண்டும் இல்லாத வர்த்தகம் எதையும் சேர்க்காது. ஸ்டேக்கிங், மைனிங், ஏர்டிராப் வருமானத்தையும் உள்ளிடலாம்.',
    "Cost is what you paid. Nothing else is deducted": 'அடக்கவிலை என்பது நீங்கள் கொடுத்தது. வேறு எதுவும் கழிக்கப்படாது',
    "Gains that are taxed": 'வரி விதிக்கப்படும் ஆதாயங்கள்', "Every trade that made money, added up. A trade that lost counts as nil": 'லாபம் தந்த ஒவ்வொரு வர்த்தகமும், கூட்டியது. நஷ்டமான வர்த்தகம் பூஜ்ஜியமாகக் கணக்கிடப்படும்',
    "Losses ignored": 'கணக்கில் கொள்ளப்படாத நஷ்டங்கள்', "They can’t be set off against any gain or carried forward": 'எந்த ஆதாயத்துக்கு எதிராகவும் சரிக்கட்டவோ (set off) அடுத்த ஆண்டுக்குக் கொண்டு செல்லவோ முடியாது',
    "Tax on the gains at 30%": 'ஆதாயங்கள் மீது 30% வரி', "Flat rate, no slab, no exemption, no rebate": 'நிலையான விகிதம், அடுக்கு இல்லை, விலக்கு இல்லை, தள்ளுபடி (rebate) இல்லை',
    "Tax on staking, mining, airdrops and gifts": 'ஸ்டேக்கிங், மைனிங், ஏர்டிராப், பரிசுகள் மீதான வரி',
    "Added to your other income and taxed at your slab rate": 'உங்கள் பிற வருமானத்துடன் சேர்த்து உங்கள் அடுக்கு விகிதத்தில் வரி',
    "Total extra tax": 'மொத்தக் கூடுதல் வரி',
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": 'கிரிப்டோவுடன் வரும் வரியிலிருந்து, கிரிப்டோ இல்லாமல் வரும் வரியைக் கழித்தது (கூடுதல் கட்டணம், 4% செஸ் உட்பட)',
    "Less TDS deducted (from your statement)": 'கழிக்க: பிடித்தம் செய்யப்பட்ட TDS (உங்கள் அறிக்கையிலிருந்து)', "Less 1% TDS (estimated)": 'கழிக்க: 1% TDS (மதிப்பீடு)',
    "As shown in Form 26AS or your AIS": 'Form 26AS அல்லது உங்கள் AIS-இல் காட்டப்படுவது போல', "Refund due": 'திரும்பக் கிடைக்க வேண்டிய ரீஃபண்ட்',
    "Losses don’t offset gains.": 'நஷ்டங்கள் ஆதாயங்களைச் சரிக்கட்டாது.', "No tax, and no relief.": 'வரி இல்லை, நிவாரணமும் இல்லை.',
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        '<b>வரி இல்லை, நிவாரணமும் இல்லை.</b> கிரிப்டோ நஷ்டத்தைச் சம்பளம், பங்குகள் அல்லது பிற கிரிப்டோவுக்கு எதிராகச் சரிக்கட்ட முடியாது, அடுத்த ஆண்டுக்கும் கொண்டு செல்ல முடியாது.',
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        'கிரிப்டோ நஷ்டத்தைச் சம்பளம், பங்குகள் அல்லது பிற கிரிப்டோவுக்கு எதிராகச் சரிக்கட்ட முடியாது, அடுத்த ஆண்டுக்கும் கொண்டு செல்ல முடியாது.',
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        'விற்கும்போது நீங்கள் கட்டிய கட்டணங்கள் கழிக்கப்படாது: வாங்கிய அடக்கவிலை மட்டுமே கணக்கில் வரும். TDS-உம் 30%-உம் விற்பனை மதிப்பு, ஆதாயம் மீது.',
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        'வர்த்தகத்தைக் கையாளும் எக்ஸ்சேஞ்ச் 1% TDS பிடித்தம் செய்து, அதை Form 26AS, உங்கள் AIS-இல் காட்டுகிறது. அங்குள்ள தொகையைப் பயன்படுத்துங்கள்; ஒவ்வொரு வர்த்தகத்துக்கும் தனியாகப் பிடித்தம் இருக்கலாம், எனவே மேலே உள்ள மதிப்பீடு தோராயமானது.',
    "No tax on your crypto this year": 'இந்த ஆண்டு உங்கள் கிரிப்டோவுக்கு வரி இல்லை', "Taxed at your slab rate, not 30%.": '30% அல்ல, உங்கள் அடுக்கு விகிதத்தில் வரி.',
    "Advance tax on the gain": 'ஆதாயத்தின் மீது முன்கூட்டிய வரி', "Which ITR form to file": 'எந்த ITR படிவத்தைத் தாக்கல் செய்வது',
    "Tax on more than one house": 'ஒன்றுக்கு மேற்பட்ட வீடுகளுக்கு வரி', "Home loan tax benefit": 'வீட்டுக் கடன் வரிப் பலன்',
    "A rate above 100% is not allowed here, so we used 100%.": '100%-க்கு மேலான விகிதம் இங்கே அனுமதிக்கப்படாது, எனவே 100% பயன்படுத்தினோம்.',
    "Trade": 'வர்த்தகம்', "Tax at 30%": '30% வரி', "Taxed gains": 'வரி விதிக்கப்படும் ஆதாயங்கள்',
    "Tax on gains": 'ஆதாயங்கள் மீதான வரி', "Tax on staking, mining, airdrops, gifts": 'ஸ்டேக்கிங், மைனிங், ஏர்டிராப், பரிசுகள் மீதான வரி', "TDS credit": 'TDS வரவு (credit)',
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", '$1: $2-க்கு விற்றது, அடக்கவிலை $3 கழித்து'),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", 'அடக்கவிலை என்பது நீங்கள் கொடுத்த $1, அதோடு வாங்கும்போது $2 கட்டணம்'),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", 'விற்பனை ஆண்டுக்கு $1-ஐத் தாண்டியதும், விற்ற தொகையில் 1%'),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     '<b>நஷ்டங்கள் ஆதாயங்களைச் சரிக்கட்டாது.</b> பிற வர்த்தகங்களில் $2 நஷ்டம் வந்திருந்தாலும், $1 ஆதாயத்துக்கு 30% கட்டுகிறீர்கள். நஷ்டங்களைச் சரிக்கட்ட முடிந்திருந்தால் $3 கட்டியிருப்பீர்கள்; இந்த விதியால் உங்களுக்கு $4 செலவு.'),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     'பிற வர்த்தகங்களில் $2 நஷ்டம் வந்திருந்தாலும், $1 ஆதாயத்துக்கு 30% கட்டுகிறீர்கள். நஷ்டங்களைச் சரிக்கட்ட முடிந்திருந்தால் $3 கட்டியிருப்பீர்கள்; இந்த விதியால் உங்களுக்கு $4 செலவு.'),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     'விற்கும்போது நீங்கள் கட்டிய கட்டணங்கள், இங்கே $1, கழிக்கப்படாது: வாங்கிய அடக்கவிலை மட்டுமே கணக்கில் வரும். TDS-உம் 30%-உம் விற்பனை மதிப்பு, ஆதாயம் மீது.'),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     'உறவினர் அல்லாதவர்களிடமிருந்து வந்த $1 கிரிப்டோ பரிசுகள் இந்த ஆண்டில் ₹50,000 அல்லது அதற்குக் குறைவு, எனவே வரி இல்லை. கிரிப்டோ பிற சொத்தாகக் கணக்கிடப்படும்: அவர்களிடமிருந்து இந்த ஆண்டில் வந்த நகை, பங்குகள் போன்ற பரிசுகளையும் இந்த மொத்தத்தில் சேர்க்கவும்; பணப் பரிசுகளுக்குத் தனி ₹50,000 வரம்பு உண்டு. உறவினர்களிடமிருந்து வரும் பரிசுகளுக்கு ஒருபோதும் வரி இல்லை.'),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", 'உங்கள் கிரிப்டோ வருமானத்துக்கான வரி: <em>$1</em>'),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", 'உங்கள் கிரிப்டோவுக்கான வரி: <em>$1</em>'),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", '$1 ஆதாயத்துக்கு 30%$2. $4'),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", '$1 ஆதாயத்துக்கு 30%$2.'),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ', அதோடு ஸ்டேக்கிங், மைனிங், ஏர்டிராப் அல்லது பரிசுகளின் $1 உங்கள் அடுக்கு விகிதத்தில்'),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", '$1 TDS-க்குப் பிறகு நீங்கள் கட்ட வேண்டியது $2.'),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", '$1 TDS வரியை விட அதிகம்: $2 ரீஃபண்ட் எதிர்பார்க்கலாம்.'),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", '$1-க்கான என் கிரிப்டோ வரி: $2 ($3 ஆதாயத்துக்கு 30%).'),
]
