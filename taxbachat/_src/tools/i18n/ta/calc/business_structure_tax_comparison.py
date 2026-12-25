"""Tamil page ta/business-structure-tax-comparison/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/biz_structure.py (the form; the entity rates from static/tax.js through entity(), and the
partners' pay limit from tools/partner_pay.py RULE, both read here too), static/t/biz-structure.js."""
import config as C

from tools.biz_structure import entity
from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, EM, EM2, RS
from tools.partner_pay import RULE as R

Y = C.TAX_YEAR


def _pc(x):
    return f"{x * 100:.4f}".rstrip("0").rstrip(".") + "%"


def _inr(n):
    s = str(int(n))
    if len(s) > 3:
        h, t = s[:-3], s[-3:]
        g = []
        while len(h) > 2:
            g.insert(0, h[-2:])
            h = h[:-2]
        if h:
            g.insert(0, h)
        s = ",".join(g) + "," + t
    return "₹" + s


_d = entity()
_E, _CESS = _d["E"], _d["cess"]
_F, _C, _C2 = _E["firm"], _E["company"], _E["company200"]
_FIRM_R, _C2_R = _pc(_F["rate"]), _pc(_C2["rate"])
_C2_ALL = _pc(round(_C2["rate"] * (1 + _C2["sur"][0][1]) * (1 + _CESS), 6))

PAGE = dict(
    name='தனி உரிமையாளர், கூட்டாண்மை நிறுவனம் அல்லது கம்பெனி: வரி ஒப்பீடு',
    title=f"தனி உரிமையாளர், கூட்டாண்மை நிறுவனம் அல்லது கம்பெனி: வரி ஒப்பீடு, {Y} | {C.SITE_NAME}",
    desc=f"ஒரே வணிக லாபத்துக்கு {Y} வருமான வரியைப் பாருங்கள்: தனி உரிமையாளராக, கூட்டாண்மை நிறுவனம் அல்லது LLP ஆக, தனியார் கம்பெனியாக, உரிமையாளர்கள் பணம் எடுப்பதற்கான வரி உட்பட.",
    blurb='ஒரே வணிக லாபத்துக்கு தனி உரிமையாளர், கூட்டாண்மை நிறுவனம் அல்லது LLP, சிறிய தனியார் கம்பெனி ஆகியவற்றின் வரி, உரிமையாளர்கள் பணம் எடுப்பதற்கான வரி உட்பட.',
    h1='தனி உரிமையாளர், கூட்டாண்மை நிறுவனம் அல்லது கம்பெனி: வரி ஒப்பீடு',
    lede=f"ஓர் ஆண்டின் வணிக லாபத்தை உள்ளிடுங்கள். வரி ஆண்டு {Y}-க்கான வரியைப் பாருங்கள்: நீங்களே தனி உரிமையாளராக (sole proprietor) நடத்தினால், கூட்டாண்மை நிறுவனம் அல்லது LLP ஆக, அல்லது சிறிய தனியார் கம்பெனியாக நடத்தினால், உரிமையாளர்கள் பணம் எடுப்பதற்கான வரி உட்பட. வரி மட்டுமே கணக்கிடப்படுகிறது, ஒவ்வொரு அமைப்பின் பிற செலவுகள் அல்ல.",
    small='இது தகவல், ஆலோசனை அல்ல; இது வருமான வரித் துறையோ எந்த அரசு அமைப்போ அல்ல. வருமான வரி மட்டுமே கணக்கிடப்படுகிறது: இணக்கம் (compliance), தணிக்கை, கணக்கு வைப்பு, பொறுப்பு (liability) அல்ல. ஒவ்வொரு உரிமையாளரும் குடியிருப்பாளர் (resident) தனிநபர், சம பங்கு, ஒரே மாதிரியான பிற வருமானம் உள்ளவர் என்றும், ஒவ்வொருவரும் குறைந்த வரி வரும் முறையைத் தேர்வு செய்கிறார் என்றும் எடுத்துக்கொள்ளப்படுகிறது. வணிக அமைப்பைத் தேர்வு செய்வதற்கு அல்லது மாற்றுவதற்கு முன் பட்டயக் கணக்காளரை (CA) அணுகுங்கள். ' + SHORT,
    secs=[('ஒவ்வொரு அமைப்புக்கும் கணக்கு எப்படிப் போடப்படுகிறது', [
        'தனி உரிமையாளர்: முழு லாபமும் உங்கள் வணிக வருமானம், குறைந்த வரி வரும் முறையில் உங்கள் அடுக்கு விகிதங்களில். விற்றுமுதல் அனுமான வரித் திட்டத்துக்குள் (presumptive scheme) வந்து, அதன் லாபம் (விற்றுமுதலில் 6% அல்லது 8%, தொழில் வரவுகளில் 50%) உங்கள் உண்மையான லாபத்தை விடக் குறைவாக இருந்தால், அந்தத் தொகையும் காட்டப்படும்.',
        f"கூட்டாண்மை நிறுவனம் அல்லது LLP: நிறுவனம் மூலதனத்தின் மீதான வட்டியையும் ({R['intMax']}% வரை) வேலை செய்யும் கூட்டாளிகளின் ஊதியத்தையும் பிரிவு 35(e) வரம்பு வரை கழிக்கிறது: கணக்குப் புத்தக லாபத்தின் முதல் {_inr(R['slab'])} மீது {_inr(R['floor'])} அல்லது {R['pct1']}%, இவற்றில் அதிகம், மீதியில் {R['pct2']}%. மீதமுள்ள தொகைக்கு நிறுவனம் {_FIRM_R} (மற்றும் செஸ்) கட்டுகிறது; கூட்டாளிகள் ஊதியம், வட்டி மீது தங்கள் அடுக்கு விகிதங்களில் கட்டுகிறார்கள் (பிரிவு 26(2)(g)); லாபத்தில் அவர்களின் பங்குக்கு வரி இல்லை (அட்டவணை III, வரிசை 2).",
        f"கம்பெனி: கம்பெனி இயக்குநர்களின் சம்பளத்தைக் கழித்து, மீதிக்குப் பிரிவு 200-இன் கீழ் {_C2_R} (செஸ், கூடுதல் கட்டணத்துடன் {_C2_ALL}) கட்டுகிறது, அல்லது வழக்கமான விகிதம் குறைவாக இருந்தால் அதை. அதன் வரிக்குப் பிறகு மீதமுள்ள பணம் ஈவுத்தொகையாக (dividend) வழங்கப்படுகிறது அல்லது கம்பெனியிலேயே இருக்கிறது. இயக்குநர்கள் சம்பளம் (நிலையான கழிவுக்குப் பிறகு), ஈவுத்தொகை மீது தங்கள் அடுக்கு விகிதங்களில் வரி கட்டுகிறார்கள். நீங்கள் சம்பளத்தை உள்ளிடாவிட்டால், சம்பளம் இல்லாததிலிருந்து முழு லாபம் வரை 1% படிகளில் ஒவ்வொரு பிரிவும் முயற்சிக்கப்படுகிறது.",
        'ஒப்பீடு: மொத்தத் தொகை என்பது வணிகத்தின் மீதான வரியும், அதனால் உரிமையாளர்கள் மீது விழும் கூடுதல் வரியும். கம்பெனியில் வைத்திருக்கும் பணத்துக்கு ஒருமுறை மட்டுமே வரி விதிக்கப்பட்டுள்ளது, எனவே அது தனியாகக் காட்டப்படுகிறது: வழங்கும்போது மேலும் வரி வரும்.']),
          ('மேலும் தெரிந்துகொள்ள', [
        'இது வருமான வரி ஒப்பீடு மட்டுமே. பதிவு, கம்பெனி அல்லது LLP-இன் ஆண்டுத் தாக்கல்களும் தணிக்கையும், கணக்கியல் கட்டணம், GST, LLP அல்லது கம்பெனியால் கிடைக்கும் வரையறுக்கப்பட்ட பொறுப்பு (limited liability) ஆகியவை இதில் இல்லை; பெரும்பாலும் அவை வரி வேறுபாட்டை விட முக்கியமானவை.',
        f"கம்பெனி எப்போதும் மலிவானதல்ல: {_C2_ALL} விகிதம் கம்பெனியில் வைத்திருக்கும் பணத்துக்கு மட்டுமே. ஈவுத்தொகையாக வழங்கும்போது பங்குதாரர் அதற்கு மீண்டும் அடுக்கு விகிதத்தில் வரி கட்டுகிறார் (பிரிவு 92(2)(a)).",
        'பங்குதாரரான இயக்குநரின் சம்பளம் வேலைக்கு ஏற்ப நியாயமானதாக இருக்க வேண்டும். தொடர்புடைய நபருக்குக் கொடுத்தது அதிகம் என்று மதிப்பீட்டு அதிகாரி கருதினால், அது கழிக்கப்படாது (பிரிவு 36(2), பழைய 40A(2)).',
        'பிரிவு 200 விருப்பத்தை ஒருமுறை எடுத்தால் திரும்பப் பெற முடியாது; அதற்காக கம்பெனி பெரும்பாலான சிறப்புக் கழிவுகளை விட்டுவிடுகிறது. கூட்டாண்மை நிறுவனம், கம்பெனி விகிதங்கள் நிதிச் சட்டம், 2026-இலிருந்து.',
        'LLP-க்கு வருமான வரி கூட்டாண்மை நிறுவனம் போலவே விதிக்கப்படுகிறது. வணிகத்துக்கான அனுமான வரித் திட்டம் LLP-க்குக் கிடையாது; இந்தக் கால்குலேட்டர் அதைத் தனி உரிமையாளருக்கு மட்டுமே காட்டுகிறது.',
        'வரிக்காக மட்டும் அமைப்பை மாற்றாதீர்கள்: மாற்றுவதற்கே செலவுகளும் வரி விளைவுகளும் உண்டு. இதை முதல் பார்வையாக எடுத்துக்கொண்டு, தொகைகளைப் பட்டயக் கணக்காளரிடம் கொண்டு செல்லுங்கள்.'])])

_WHO = r"(Sole proprietor|Sole proprietor \(presumptive\)|Firm or LLP|Private company)"
_who = r"(sole proprietor|sole proprietor \(presumptive\)|firm or LLP|firm or llp|private company)"
_RG = r"(new regime|old regime)"
_AMT = r"(₹[\d.,]+(?: lakh| crore)?)"   # T.lakh(): ₹40 crore, ₹3 crore, ₹45 lakh
_HINT = (r"(?:<b>(?:Presumptive tax|No firm with one owner|The company keeps|Directors’ salary must)|Your turnover is less than your profit"
         r"|A sole proprietorship has one owner)")

W = {
    # the structures: as the verdict names them, and lower-case inside a sentence (oblique case in Tamil)
    "Sole proprietor": 'தனி உரிமையாளர்', "Sole proprietor (presumptive)": 'தனி உரிமையாளர் (அனுமான வரி)',
    "Firm or LLP": 'கூட்டாண்மை நிறுவனம் (firm) அல்லது LLP', "Private company": 'தனியார் கம்பெனி',
    "sole proprietor": 'தனி உரிமையாளர்', "sole proprietor (presumptive)": 'தனி உரிமையாளர் (அனுமான வரி)',
    "firm or LLP": 'கூட்டாண்மை நிறுவனம் அல்லது LLP', "firm or llp": 'கூட்டாண்மை நிறுவனம் அல்லது LLP', "private company": 'தனியார் கம்பெனி',
    "Receipts": 'வரவுகள்',
    " with surcharge and marginal relief": ' கூடுதல் கட்டணம் (surcharge), விளிம்பு நிவாரணத்துடன் (marginal relief)',
}

E = {
    # business-structure-tax-comparison: the form (tools/biz_structure.py)
    "The business": 'வணிகம்', "Profit a year, before paying the owners": 'ஆண்டு லாபம், உரிமையாளர்களுக்குக் கொடுப்பதற்கு முன்',
    "Receipts less business expenses, before any salary, partners’ pay or interest to the owners":
        'வரவுகளிலிருந்து வணிகச் செலவுகளைக் கழித்தது, உரிமையாளர்களுக்கு சம்பளம், கூட்டாளிகளுக்கான ஊதியம் அல்லது வட்டி கொடுப்பதற்கு முன்',
    "How many owners": 'எத்தனை உரிமையாளர்கள்',
    "Working partners in a firm, or directors who own the shares in a company. A sole proprietorship always has one.":
        'கூட்டாண்மை நிறுவனத்தில் வேலை செய்யும் கூட்டாளிகள், அல்லது கம்பெனியில் பங்குகளை வைத்திருக்கும் இயக்குநர்கள். தனி உரிமை வணிகத்தில் எப்போதும் ஒருவர் தான்.',
    "Each owner’s own position": 'ஒவ்வொரு உரிமையாளரின் சொந்த நிலை', "Each owner’s other income": 'ஒவ்வொரு உரிமையாளரின் பிற வருமானம்',
    "Interest, rent after its 30% deduction and the rest. Taken as the same for every owner":
        'வட்டி, 30% கழிவுக்குப் பிறகான வாடகை போன்றவை. எல்லா உரிமையாளர்களுக்கும் ஒன்றே என்று எடுத்துக்கொள்ளப்படும்',
    "Each owner’s deductions, old regime only": 'ஒவ்வொரு உரிமையாளரின் கழிவுகள், பழைய முறையில் மட்டும்',
    "Presumptive tax for the sole proprietor": 'தனி உரிமையாளருக்கான அனுமான வரி',
    "Optional: to see the presumptive scheme (the old 44AD and 44ADA)": 'விருப்பத்தேர்வு: அனுமான வரித் திட்டத்தைப் பார்க்க (பழைய 44AD, 44ADA)',
    "What the business does": 'வணிகம் என்ன செய்கிறது',
    "Profession: the listed ones, such as doctors, lawyers, engineers, architects, accountants and technical consultants":
        'தொழில் (profession): பட்டியலில் உள்ளவை, எ.கா. மருத்துவர்கள், வழக்கறிஞர்கள், பொறியாளர்கள், கட்டடக் கலைஞர்கள், கணக்காளர்கள், தொழில்நுட்ப ஆலோசகர்கள்',
    "Turnover or gross receipts": 'விற்றுமுதல் (turnover) அல்லது மொத்த வரவுகள்', "Of which received in cash": 'அதில் ரொக்கமாகப் பெற்றது',
    "The firm or LLP": 'கூட்டாண்மை நிறுவனம் அல்லது LLP', "Optional: partners’ pay and interest": 'விருப்பத்தேர்வு: கூட்டாளிகளின் ஊதியமும் வட்டியும்',
    "Pay to working partners, all of them": 'வேலை செய்யும் கூட்டாளிகள் அனைவருக்குமான ஊதியம்',
    "Leave blank to use the most the firm can deduct": 'நிறுவனம் கழிக்கக்கூடிய அதிகபட்சத்தைப் பயன்படுத்த காலியாக விடுங்கள்',
    "Partners’ capital, all of them": 'கூட்டாளிகள் அனைவரின் மூலதனம்', "For interest on capital": 'மூலதனத்தின் மீதான வட்டிக்கு',
    "Interest on capital, % a year": 'மூலதனத்தின் மீதான வட்டி, ஆண்டுக்கு %',
    "The company": 'கம்பெனி', "Optional: salary, dividend or keep it in": 'விருப்பத்தேர்வு: சம்பளம், ஈவுத்தொகை அல்லது கம்பெனியிலேயே வைத்தல்',
    "Salary to directors, all of them, a year": 'இயக்குநர்கள் அனைவருக்குமான சம்பளம், ஆண்டுக்கு',
    "Leave blank to try every split of salary and dividend and use the one with the least tax":
        'சம்பளம், ஈவுத்தொகை இரண்டின் ஒவ்வொரு பிரிவையும் முயன்று, மிகக் குறைந்த வரி வருவதைப் பயன்படுத்த காலியாக விடுங்கள்',
    "Profit left after the company’s tax": 'கம்பெனியின் வரிக்குப் பிறகு மீதமுள்ள லாபம்',
    "Paid out as dividend": 'ஈவுத்தொகையாக (dividend) வழங்கப்பட்டது', "Kept in the company": 'கம்பெனியிலேயே வைக்கப்பட்டது',
    "Partner salary and interest a firm can deduct": 'கூட்டாண்மை நிறுவனம் கழிக்கக்கூடிய கூட்டாளி சம்பளமும் வட்டியும்',
    "Presumptive tax calculator": 'அனுமான வரி கால்குலேட்டர்', "Dividend tax calculator": 'ஈவுத்தொகை வரி கால்குலேட்டர்',
    # business-structure-tax-comparison: results (static/t/biz-structure.js)
    "Enter the business profit for a year, before paying the owners. This compares the tax on a profit, so enter a figure above zero.":
        'உரிமையாளர்களுக்குக் கொடுப்பதற்கு முன் ஓர் ஆண்டின் வணிக லாபத்தை உள்ளிடுங்கள். இது லாபத்தின் மீதான வரியை ஒப்பிடுகிறது, எனவே பூஜ்ஜியத்துக்கு மேலான தொகையை உள்ளிடுங்கள்.',
    "Sole proprietor": 'தனி உரிமையாளர்', "Firm or LLP": 'கூட்டாண்மை நிறுவனம் (firm) அல்லது LLP', "Private company": 'தனியார் கம்பெனி',
    "Business income": 'வணிக வருமானம்', "Money with you": 'உங்களிடம் இருக்கும் பணம்',
    "Firm’s tax": 'கூட்டாண்மை நிறுவனத்தின் வரி', "Partners’ tax": 'கூட்டாளிகளின் வரி', "Money with partners": 'கூட்டாளிகளிடம் இருக்கும் பணம்',
    "Company’s tax": 'கம்பெனியின் வரி', "Directors’ tax": 'இயக்குநர்களின் வரி', "Money with directors": 'இயக்குநர்களிடம் இருக்கும் பணம்',
    "Profit": 'லாபம்', "Owners": 'உரிமையாளர்கள்',
    "Sole proprietor, on actual profit": 'தனி உரிமையாளர், உண்மையான லாபத்தில்', "Sole proprietor, presumptive": 'தனி உரிமையாளர், அனுமான வரி',
    "Firm or LLP, firm and partners together": 'கூட்டாண்மை நிறுவனம் அல்லது LLP, நிறுவனமும் கூட்டாளிகளும் சேர்த்து',
    "Private company, company and directors together": 'தனியார் கம்பெனி, கம்பெனியும் இயக்குநர்களும் சேர்த்து',
    "Kept in the company, taxed once": 'கம்பெனியிலேயே வைக்கப்பட்டது, ஒருமுறை வரி',
    "Your turnover is less than your profit. Check the two figures.": 'உங்கள் விற்றுமுதல் உங்கள் லாபத்தை விடக் குறைவாக உள்ளது. இரண்டு தொகைகளையும் சரிபாருங்கள்.',
    "<b>No firm with one owner.</b> A partnership needs at least two partners. Enter 2 or more owners to see it.":
        '<b>ஒரே உரிமையாளருடன் கூட்டாண்மை நிறுவனம் இல்லை.</b> கூட்டாண்மைக்குக் குறைந்தது இரண்டு கூட்டாளிகள் தேவை. அதைப் பார்க்க 2 அல்லது அதற்கு மேற்பட்ட உரிமையாளர்களை உள்ளிடுங்கள்.',
    "Counts income tax only. Registration, annual filings, audit, accounting fees, GST and liability are not counted, and often decide the choice.":
        'வருமான வரி மட்டுமே கணக்கிடப்படுகிறது. பதிவு, ஆண்டுத் தாக்கல்கள், தணிக்கை (audit), கணக்கியல் கட்டணம், GST, பொறுப்பு (liability) ஆகியவை சேர்க்கப்படவில்லை; பெரும்பாலும் அவையே தேர்வைத் தீர்மானிக்கின்றன.',
    "Information, not advice; not the Income Tax Department. Rates: Finance Act, 2026 and section 200 of the Income-tax Act, 2025.":
        'இது தகவல், ஆலோசனை அல்ல; இது வருமான வரித் துறை அல்ல. விகிதங்கள்: நிதிச் சட்டம், 2026 மற்றும் வருமான வரிச் சட்டம், 2025-இன் பிரிவு 200.',
    "Sole proprietor: business income": 'தனி உரிமையாளர்: வணிக வருமானம்', "The whole profit, taxed to one owner": 'முழு லாபமும், ஒரே உரிமையாளருக்கு வரி',
    "Sole proprietor: tax": 'தனி உரிமையாளர்: வரி',
    "Sole proprietor, presumptive: profit taken": 'தனி உரிமையாளர், அனுமான வரி: எடுத்துக்கொள்ளப்பட்ட லாபம்',
    "6% of receipts by bank or UPI, 8% of cash": 'வங்கி அல்லது UPI மூலம் வந்த வரவுகளில் 6%, ரொக்கத்தில் 8%',
    "50% of gross receipts": 'மொத்த வரவுகளில் 50%', "Sole proprietor, presumptive: tax": 'தனி உரிமையாளர், அனுமான வரி: வரி',
    "Firm: interest on capital": 'கூட்டாண்மை நிறுவனம்: மூலதனத்தின் மீதான வட்டி', "Firm: book profit": 'கூட்டாண்மை நிறுவனம்: கணக்குப் புத்தக லாபம் (book profit)', "Profit less interest": 'லாபத்திலிருந்து வட்டியைக் கழித்தது',
    "Firm: limit on partners’ pay": 'கூட்டாண்மை நிறுவனம்: கூட்டாளிகளின் ஊதிய வரம்பு', "Firm: partners’ pay deducted": 'கூட்டாண்மை நிறுவனம்: கழிக்கப்பட்ட கூட்டாளிகளின் ஊதியம்',
    "The most it can deduct, up to the book profit": 'கணக்குப் புத்தக லாபம் வரை, கழிக்கக்கூடிய அதிகபட்சம்',
    "What you entered, up to the limit": 'நீங்கள் உள்ளிட்டது, வரம்பு வரை', "Firm: taxable profit": 'கூட்டாண்மை நிறுவனம்: வரிக்குட்பட்ட லாபம்',
    "Book profit less partners’ pay": 'கணக்குப் புத்தக லாபத்திலிருந்து கூட்டாளிகளின் ஊதியத்தைக் கழித்தது', "Firm: tax": 'கூட்டாண்மை நிறுவனம்: வரி',
    "Partners: tax on pay and interest": 'கூட்டாளிகள்: ஊதியம், வட்டி மீதான வரி', "Partners: share of profit": 'கூட்டாளிகள்: லாபப் பங்கு',
    "Tax-free in their hands": 'அவர்கள் கையில் வரி இல்லை',
    "Company: directors’ salary": 'கம்பெனி: இயக்குநர்களின் சம்பளம்', "The split with the least tax, of every 1% step": 'ஒவ்வொரு 1% படியிலும், மிகக் குறைந்த வரி வரும் பிரிவு',
    "What you entered": 'நீங்கள் உள்ளிட்டது', "Company: taxable profit": 'கம்பெனி: வரிக்குட்பட்ட லாபம்', "Profit less salary": 'லாபத்திலிருந்து சம்பளத்தைக் கழித்தது',
    "Company: tax": 'கம்பெனி: வரி', "Normal rate with cess": 'செஸ் உடன் வழக்கமான விகிதம்',
    "Company: tax at the normal rate, for comparison": 'கம்பெனி: ஒப்பீட்டுக்காக வழக்கமான விகிதத்தில் வரி',
    "Company: profit kept after its tax": 'கம்பெனி: வரிக்குப் பிறகு வைத்திருக்கும் லாபம்', "Not paid out this year": 'இந்த ஆண்டு வழங்கப்படவில்லை',
    "Company: dividend paid out": 'கம்பெனி: வழங்கிய ஈவுத்தொகை', "All the profit left after its tax": 'வரிக்குப் பிறகு மீதமுள்ள முழு லாபமும்',
    "Directors: tax on salary and dividend": 'இயக்குநர்கள்: சம்பளம், ஈவுத்தொகை மீதான வரி',
}

P = [
    # business-structure-tax-comparison (tools/biz_structure.py, static/t/biz-structure.js)
    (r"^Age on 31 March (\d{4})$", 'மார்ச் 31, $1 அன்று வயது'),
    (r"^All of it, for tax year (\d{4}-\d{2})$", 'முழுவதும், வரி ஆண்டு $1-க்கு'),
    (r"^The firm can deduct up to (\d+)% simple$", 'கூட்டாண்மை நிறுவனம் $1% வரை தனி வட்டி (simple) கழிக்கலாம்'),
    (r"^" + _WHO + r" pays the least tax: " + EM + A + EM2 + r"$", '$1 மிகக் குறைந்த வரி கட்டுகிறது: $2$3$4'),
    (r"^Tax as a " + _who + r": " + EM + A + EM2 + r"$", '$1 ஆக வரி: $2$3$4'),
    (r"^" + A + r" a year less than " + _who + r", on a profit of " + A + r"\.$", '$3 லாபத்தில், $2 ஐ விட ஆண்டுக்கு $1 குறைவு.'),
    # the hints are joined with a space: each is translated on its own
    (r"^(.+?[.)]) (" + _HINT + r"[\s\S]*)$", "$1 $2"),
    (r"^<b>Presumptive tax isn’t open\.</b> (Turnover|Receipts) of " + _AMT + r" is over the scheme’s " + _AMT + r" limit\.$",
     '<b>அனுமான வரி பொருந்தாது.</b> $1 $2, திட்டத்தின் $3 வரம்பை விட அதிகம்.'),
    (r"^<b>Presumptive tax doesn’t help here\.</b> The scheme takes your profit as at least " + A + r", more than your " + A
     + r"\. Declaring less needs books of account, and possibly an audit\.$",
     '<b>அனுமான வரி இங்கே உதவாது.</b> திட்டம் உங்கள் லாபத்தைக் குறைந்தது $1 என்று எடுக்கிறது, இது உங்கள் $2 ஐ விட அதிகம். குறைவாக அறிவிக்க கணக்குப் புத்தகங்களும், ஒருவேளை தணிக்கையும் (audit) தேவை.'),
    (r"^<b>The company keeps " + A + r"\.</b> Its tax so far is " + A + r", but that money has been taxed once only: when it is paid out as dividend, the shareholders pay tax on it at their slab rates\. So the company isn’t ranked here\.$",
     '<b>கம்பெனி $1 வைத்திருக்கிறது.</b> இதுவரை அதன் வரி $2, ஆனால் அந்தப் பணத்துக்கு ஒருமுறை மட்டுமே வரி விதிக்கப்பட்டுள்ளது: ஈவுத்தொகையாக வழங்கும்போது பங்குதாரர்கள் தங்கள் அடுக்கு (slab) விகிதங்களில் வரி கட்டுவார்கள். எனவே கம்பெனி இங்கே தரவரிசையில் இல்லை.'),
    (r"^<b>Directors’ salary must be reasonable\.</b> " + A + r" each is assumed to be deductible; if the Assessing Officer finds pay to a related person excessive for the work done, the excess isn’t allowed \(section 36\(2\)\)\.$",
     '<b>இயக்குநர்களின் சம்பளம் நியாயமானதாக இருக்க வேண்டும்.</b> ஒவ்வொருவருக்கும் $1 கழிக்கத்தக்கது என்று எடுத்துக்கொள்ளப்படுகிறது; தொடர்புடைய நபருக்கான ஊதியம் செய்த வேலைக்கு அதிகம் என்று மதிப்பீட்டு அதிகாரி (Assessing Officer) கருதினால், அதிகப்படியானது அனுமதிக்கப்படாது (பிரிவு 36(2)).'),
    (r"^A sole proprietorship has one owner, so its figure is the whole profit taxed to one person\. Part of the difference from the firm or company is the profit being split between (\d+) owners\.$",
     'தனி உரிமை வணிகத்துக்கு ஒரே உரிமையாளர், எனவே அதன் தொகை ஒருவருக்கு வரி விதிக்கப்படும் முழு லாபம். கூட்டாண்மை நிறுவனம் அல்லது கம்பெனியுடனான வேறுபாட்டின் ஒரு பகுதி, லாபம் $1 உரிமையாளர்களிடையே பிரிக்கப்படுவதால் வருகிறது.'),
    (r"^Interest of " + A + r" on the capital is more than the profit; only " + A + r" is taken as paid\.$",
     'மூலதனத்தின் மீதான $1 வட்டி லாபத்தை விட அதிகம்; $2 மட்டுமே கொடுக்கப்பட்டதாக எடுக்கப்படுகிறது.'),
    (r"^Interest above (\d+)% a year isn’t deductible by the firm, so (\d+)% is used\.$",
     'ஆண்டுக்கு $1% க்கு மேலான வட்டியைக் கூட்டாண்மை நிறுவனம் கழிக்க முடியாது, எனவே $2% பயன்படுத்தப்படுகிறது.'),
    (r"^Partners’ pay of " + A + r" is over the " + A + r" limit: the firm deducts " + A + r", and the rest is taxed in the firm\.$",
     'கூட்டாளிகளின் ஊதியம் $1, $2 வரம்பை விட அதிகம்: நிறுவனம் $3 கழிக்கிறது, மீதிக்கு நிறுவனத்திலேயே வரி விதிக்கப்படும்.'),
    (r"^The firm has a loss of " + A + r" after partners’ pay: no tax for it this year; the loss can be carried forward\.$",
     'கூட்டாளிகளின் ஊதியத்துக்குப் பிறகு கூட்டாண்மை நிறுவனத்துக்கு $1 நஷ்டம்: இந்த ஆண்டு அதற்கு வரி இல்லை; நஷ்டத்தை அடுத்த ஆண்டுகளுக்குக் கொண்டு செல்லலாம்.'),
    (r"^Salary of " + A + r" is more than the profit; " + A + r" is used, so the company has no taxable profit\.$",
     '$1 சம்பளம் லாபத்தை விட அதிகம்; $2 பயன்படுத்தப்படுகிறது, எனவே கம்பெனிக்கு வரிக்குட்பட்ட லாபம் இல்லை.'),
    (r"^Slab rates, " + _RG + r", over the tax on other income alone$", 'அடுக்கு விகிதங்கள், $1, பிற வருமானத்தின் மீதான வரிக்கு மேல்'),
    (r"^Slab rates, " + _RG + r"$", 'அடுக்கு விகிதங்கள், $1'),
    (r"^Higher of " + A + r" or (\d+)% of book profit$", '$1 அல்லது கணக்குப் புத்தக லாபத்தில் $2%, இவற்றில் அதிகம்'),
    (r"^Higher of " + A + r" or (\d+)% of " + A + r", plus (\d+)% of the rest$", '$1 அல்லது $3-இல் $2%, இவற்றில் அதிகம், அதோடு மீதியில் $4%'),
    (r"^([\d.]+%)( with surcharge and marginal relief|), with cess$", '$1$2, செஸ் உடன்'),
    (r"^(\d+) × " + A + r" \(each taxed on " + A + r", " + _RG + r"\)$", '$1 × $2 (ஒவ்வொருவருக்கும் $3 மீது வரி, $4)'),
    (r"^Section 200: (\d+)% with a flat (\d+)% surcharge and cess$", 'பிரிவு 200: $1%, நிலையான $2% கூடுதல் கட்டணம் (surcharge) மற்றும் செஸ் உடன்'),
    (r"^(\d+)% for turnover up to " + RS + r", with cess$", '$2 வரையிலான விற்றுமுதலுக்கு $1%, செஸ் உடன்'),
    (r"^(\d+) × " + A + r" \(each " + A + r" salary, " + A + r" dividend, " + _RG + r"\)$", '$1 × $2 (ஒவ்வொருவருக்கும் $3 சம்பளம், $4 ஈவுத்தொகை, $5)'),
]
