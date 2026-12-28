"""Tamil page ta/ppf-ssy-keep-alive-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/keep_alive.py (the form), static/t/keep-alive.js."""
import config as C

from tools.i18n.engine import inr as _inr
from tools.i18n.ta.ui import SHORT
from tools.i18n.rx import A, D, U as _U, EM as _EM, EM2 as _EM2
from tools.keep_alive import KA

_KP, _KS = KA["ppf"], KA["ssy"]
_KA_TAIL = ' சில நாட்கள் முன்னதாகக் கட்டுங்கள்: மார்ச் 31-க்குப் பிறகு செய்த டெபாசிட் அடுத்த வரி ஆண்டில் கணக்கிடப்படும்.'

PAGE = dict(
    name='PPF, சுகன்யா கணக்கைச் செயலில் வையுங்கள்',
    title=f"PPF, சுகன்யா சம்ரிதி: மார்ச் 31-க்கு முன் குறைந்தபட்ச டெபாசிட், தமிழில் | {C.SITE_NAME}",
    desc='PPF அல்லது சுகன்யா சம்ரிதி கணக்கு நின்றுவிடாமல் இருக்க மார்ச் 31-க்குள் குறைந்தது எவ்வளவு டெபாசிட் செய்ய வேண்டும், நின்ற கணக்கை மீண்டும் தொடங்க எவ்வளவு ஆகும்.',
    blurb='மார்ச் 31-க்குள் PPF, சுகன்யாவில் குறைந்தபட்ச டெபாசிட், நின்ற கணக்கை மீண்டும் தொடங்கும் செலவு.',
    h1='மார்ச் 31-க்கு முன் உங்கள் PPF, சுகன்யா சம்ரிதி கணக்கைச் செயலில் வையுங்கள்',
    lede=f"PPF கணக்கில் ஒவ்வொரு வரி ஆண்டும் குறைந்தது {_inr(_KP['min'])}, சுகன்யா சம்ரிதி கணக்கில் குறைந்தது {_inr(_KS['min'])} டெபாசிட் ஆக வேண்டும், இல்லையெனில் கணக்கு நின்றுவிடும். உங்கள் கணக்குகளைத் தேர்ந்தெடுத்து தவறிய ஆண்டுகளை உள்ளிடுங்கள்: இந்த ஆண்டின் குறைந்தபட்ச டெபாசிட், கணக்கை மீண்டும் தொடங்கும் செலவு, மார்ச் 31 காலண்டர் நினைவூட்டல் ஆகியவை தெரியும்.",
    small='குறைந்தபட்சத்துக்குக் குறைவாக டெபாசிட் ஆன முழு வரி ஆண்டுகள் (ஏப்ரல் முதல் மார்ச்) கணக்கிடப்பட்டுள்ளன. தொகைகள் திட்டங்களின் வெளியிடப்பட்ட விதிகளிலிருந்து; சரியான தொகையை நீங்கள் விண்ணப்பிக்கும்போது உங்கள் அஞ்சலகம் அல்லது வங்கி கணக்கிடும். மார்ச் 31 வரையிலான நாட்கள் இந்தியாவின் இன்றைய தேதியிலிருந்து கணக்கிடப்படுகின்றன. ' + SHORT,
    secs=[('இந்தப் பக்கத்தின் விதிகள்', [
        f"குறைந்தபட்ச டெபாசிட், ஒவ்வொரு வரி ஆண்டும்: PPF {_inr(_KP['min'])}, சுகன்யா சம்ரிதி {_inr(_KS['min'])}. ஒரு வரி ஆண்டில் அதிகபட்சம்: PPF {_inr(_KP['max'])}, சுகன்யா {_inr(_KS['max'])}.",
        'குறைந்தபட்சம் தவறினால் PPF கணக்கு “நிறுத்தப்பட்டது” (discontinued) ஆகிறது: மீண்டும் தொடங்கும் வரை கடனோ பகுதித் திரும்பப்பெறுதலோ இல்லை. சுகன்யா கணக்கு “தவறிய நிலைக்கு” (under default) போகிறது.',
        f"PPF-ஐ முதிர்வுக்கு முன் மீண்டும் தொடங்குங்கள்: தவறிய ஒவ்வொரு ஆண்டுக்கும் {_inr(_KP['min'])}, அதோடு {_inr(_KP['fee'])} கட்டணம்.",
        f"சுகன்யாவைக் கணக்கு தொடங்கி {_KS['payYears']} ஆண்டுகளுக்குள் முறைப்படுத்துங்கள் (regularise): தவறிய ஒவ்வொரு ஆண்டுக்கும் {_inr(_KS['min'])}, தவறிய ஒவ்வொரு ஆண்டுக்கும் {_inr(_KS['penalty'])} அபராதம்.",
        f"அப்படியே விட்டாலும் டெபாசிட் தொகைக்கு வட்டி கிடைத்துக்கொண்டே இருக்கும். ஆனால் PPF முதிர்ந்து மூடப்படும் வரை வேறு PPF கணக்குத் தொடங்க முடியாது, சுகன்யாவை {_KS['payYears']} ஆண்டுகளுக்குப் பிறகு முறைப்படுத்த முடியாது."]),
          ('PPF-இன் ₹50 கட்டணம் ஒருமுறையா, ஒவ்வொரு ஆண்டுமா?', [
        'நிறுத்தப்பட்ட கணக்கை முதிர்வுக் காலத்துக்குள், ஐம்பது ரூபாய் கட்டணமும் தவறிய ஒவ்வொரு ஆண்டுக்கும் ஐநூறு ரூபாய் குறைந்தபட்ச டெபாசிட் நிலுவையும் கட்டி மீண்டும் தொடங்கலாம் என்று PPF திட்டம், 2019 கூறுகிறது.',
        f"தவறிய ஒவ்வொரு ஆண்டுக்கும் {_inr(_KP['min'])} என்பது தெளிவு. {_inr(_KP['fee'])} கட்டணம் ஒருமுறையா ஒவ்வொரு ஆண்டுமா என்பது வார்த்தைகளில் தெளிவில்லை, எனவே இந்தப் பக்கம் தவறிய டெபாசிட்களைக் காட்டுகிறது, PPF மொத்தத்தை அல்ல: கட்டணத்தை உங்கள் அஞ்சலகம் அல்லது வங்கியிடம் கேளுங்கள்.",
        'சுகன்யா சம்ரிதியின் உரை தெளிவாக உள்ளது: தவறிய ஒவ்வொரு ஆண்டுக்கும் ஐம்பது ரூபாய் அபராதம், எனவே அதன் மொத்தம் காட்டப்படுகிறது.',
        'கணக்கு உள்ள அதே அஞ்சலகம் அல்லது வங்கியில், எழுத்துப்பூர்வ விண்ணப்பத்துடன் பணம் கட்டுங்கள். கட்டுவதற்கு முன் அவர்களிடம் தொகையை உறுதி செய்துகொள்ளுங்கள்.'])])

W = {"<em>": "<em>", "</em>": "</em>", "Nothing to revive. ": 'புதுப்பிக்க எதுவும் இல்லை. '}

E = {
    # ppf-ssy-keep-alive-checker: the form (tools/keep_alive.py)
    "I have a PPF account": 'என்னிடம் PPF கணக்கு உள்ளது',
    "PPF: tax years with no deposit": 'PPF: டெபாசிட் இல்லாத வரி ஆண்டுகள்',
    "Sukanya Samriddhi": 'சுகன்யா சம்ரிதி',
    "I have a Sukanya Samriddhi account": 'என்னிடம் சுகன்யா சம்ரிதி கணக்கு உள்ளது',
    "Sukanya: tax years with no deposit": 'சுகன்யா: டெபாசிட் இல்லாத வரி ஆண்டுகள்',
    "Full years since the account was opened": 'கணக்கு தொடங்கியதிலிருந்து முழு ஆண்டுகள்',
    "From the passbook. Needed if you missed a year": 'பாஸ்புக்கிலிருந்து. ஓர் ஆண்டு தவறியிருந்தால் தேவை',
    "What to pay by 31 March": 'மார்ச் 31-க்குள் கட்ட வேண்டியது',
    "PPF calculator": 'PPF கால்குலேட்டர்', "Sukanya Samriddhi calculator": 'சுகன்யா சம்ரிதி கால்குலேட்டர்',
    "Track when each account matures": 'ஒவ்வொரு கணக்கும் எப்போது முதிர்வடைகிறது என்று கண்காணியுங்கள்',
    # ppf-ssy-keep-alive-checker: what static/t/keep-alive.js writes
    "Choose PPF or Sukanya Samriddhi to start.": 'தொடங்க PPF அல்லது சுகன்யா சம்ரிதியைத் தேர்ந்தெடுங்கள்.',
    "Sukanya: the years missed can’t be more than the full years since the account was opened.":
        'சுகன்யா: தவறிய ஆண்டுகள், கணக்கு தொடங்கியதிலிருந்து முழு ஆண்டுகளை விட அதிகமாக இருக்க முடியாது.',
    "PPF: revival fee": 'PPF: புதுப்பிப்புக் கட்டணம்', "PPF: total to revive": 'PPF: புதுப்பிக்க மொத்தம்',
    "Ask your post office or bank": 'உங்கள் அஞ்சலகம் அல்லது வங்கியிடம் கேளுங்கள்',
    "Sukanya: to regularise": 'சுகன்யா: முறைப்படுத்த',
    "Sukanya: deposits": 'சுகன்யா: டெபாசிட்கள்', "Sukanya: missed years": 'சுகன்யா: தவறிய ஆண்டுகள்',
    "Can’t be regularised now": 'இப்போது முறைப்படுத்த முடியாது',
    "PPF missed deposits": 'PPF தவறிய டெபாசிட்கள்', "Sukanya missed deposits": 'சுகன்யா தவறிய டெபாசிட்கள்', "Sukanya penalty": 'சுகன்யா அபராதம்',
    "To regularise": 'முறைப்படுத்த', "Missed deposits + penalty": 'தவறிய டெபாசிட்கள் + அபராதம்',
    "Your post office or bank works out the exact sum when you apply; ask them before you pay.":
        'நீங்கள் விண்ணப்பிக்கும்போது உங்கள் அஞ்சலகம் அல்லது வங்கி சரியான தொகையைக் கணக்கிடும்; கட்டுவதற்கு முன் அவர்களிடம் கேளுங்கள்.',
    "Add a 31 March reminder to my calendar": 'என் காலண்டரில் மார்ச் 31 நினைவூட்டலைச் சேர்க்கவும்',
    "Nothing to revive.": 'புதுப்பிக்க எதுவும் இல்லை.',
}

P = [
    # ppf-ssy-keep-alive-checker: the form hints
    (r"^Past years \(April to March\) in which less than " + A + r" went in\. 0 if none\. Don’t count this year$",
     '$1-க்குக் குறைவாக டெபாசிட் ஆன கடந்த ஆண்டுகள் (ஏப்ரல் முதல் மார்ச்). இல்லையெனில் 0. இந்த ஆண்டைச் சேர்க்க வேண்டாம்'),
    (r"^Past years in which less than " + A + r" went in\. 0 if none$", '$1-க்குக் குறைவாக டெபாசிட் ஆன கடந்த ஆண்டுகள். இல்லையெனில் 0'),
    # the verdict: "By <date>: <PPF part>; <Sukanya part>" (the copied text ends with a full stop)
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+?)\.$", '$1-க்குள்: $2; $3.'),
    (r"^By " + D + r": (PPF: .+?); (Sukanya: .+)$", '$1-க்குள்: $2; $3'),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+?)\.$", '$1-க்குள்: $2.'),
    (r"^By " + D + r": ((?:PPF|Sukanya): .+)$", '$1-க்குள்: $2'),
    (r"^PPF: at least " + _EM + A + _EM2 + r"$", 'PPF: குறைந்தது $1$2$3'),
    (r"^PPF: " + _EM + A + _EM2 + r" for this year, plus " + A + r" of missed deposits and the fee to revive it$",
     'PPF: இந்த ஆண்டுக்கு $1$2$3, அதோடு தவறிய டெபாசிட்கள் $4, புதுப்பிப்புக் கட்டணம்'),
    (r"^Sukanya: at least " + _EM + A + _EM2 + r"$", 'சுகன்யா: குறைந்தது $1$2$3'),
    (r"^Sukanya: " + _EM + A + _EM2 + r", which regularises " + _U + r" missed$", 'சுகன்யா: $1$2$3, இது தவறிய $4-ஐ முறைப்படுத்துகிறது'),
    (r"^Sukanya: the " + _U + r" missed " + _EM + r"can’t be regularised" + _EM2 + r"$", 'சுகன்யா: தவறிய $1 $2முறைப்படுத்த முடியாது$3'),
    (r"^Sukanya: " + _EM + r"nothing due" + _EM2 + r", deposits have ended$", 'சுகன்யா: $1கட்ட வேண்டியது இல்லை$2, டெபாசிட்கள் முடிந்துவிட்டன'),
    (r"^(Nothing to revive\. |)That is (\d+) days away\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     '$1அதற்கு இன்னும் $2 நாட்கள்.' + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is tomorrow\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     '$1அது நாளை.' + _KA_TAIL),
    (r"^(Nothing to revive\. |)That is today\. Pay a few days early: a deposit made after 31 March counts for the next tax year\.$",
     '$1அது இன்று.' + _KA_TAIL),
    # rows and the working
    (r"^PPF: minimum for (\d{4}-\d{2})$", 'PPF: $1-க்குக் குறைந்தபட்சம்'),
    (r"^Sukanya: minimum for (\d{4}-\d{2})$", 'சுகன்யா: $1-க்குக் குறைந்தபட்சம்'),
    (r"^PPF: missed deposits, (\d+) × " + A + r"$", 'PPF: தவறிய டெபாசிட்கள், $1 × $2'),
    (r"^Sukanya: missed deposits, (\d+) × " + A + r"$", 'சுகன்யா: தவறிய டெபாசிட்கள், $1 × $2'),
    (r"^Sukanya: penalty, (\d+) × " + A + r"$", 'சுகன்யா: அபராதம், $1 × $2'),
    (r"^Sukanya: total by " + D + r"$", 'சுகன்யா: $1-க்குள் மொத்தம்'),
    (r"^Total by " + D + r"$", '$1-க்குள் மொத்தம்'),
    (r"^To regularise \+ " + A + r" for (\d{4}-\d{2})$", 'முறைப்படுத்த + $2-க்கு $1'),
    (r"^" + A + r", once or for each year missed: check with your post office or bank$",
     '$1, ஒருமுறை அல்லது தவறிய ஒவ்வொரு ஆண்டுக்கும்: உங்கள் அஞ்சலகம் அல்லது வங்கியிடம் உறுதி செய்யுங்கள்'),
    (r"^None: deposits stop (\d+) years after opening$", 'இல்லை: தொடங்கி $1 ஆண்டுகளுக்குப் பிறகு டெபாசிட்கள் நிற்கும்'),
    (r"^PPF: the scheme says revival costs “a fee of fifty rupees along with arrears of minimum deposit of five hundred rupees for each year of default”\. "
     r"It doesn’t say plainly whether the " + A + r" is once or for each year, so no PPF total is shown here\. Check with your post office or bank, and revive it before the account matures\.$",
     'PPF: திட்டத்தின்படி புதுப்பிக்க “ஐம்பது ரூபாய் கட்டணமும், தவறிய ஒவ்வொரு ஆண்டுக்கும் ஐநூறு ரூபாய் குறைந்தபட்ச டெபாசிட் நிலுவையும்” ஆகும். $1 ஒருமுறையா ஒவ்வொரு ஆண்டுக்குமா என்று தெளிவாகச் சொல்லவில்லை, எனவே இங்கே PPF மொத்தம் காட்டப்படவில்லை. உங்கள் அஞ்சலகம் அல்லது வங்கியிடம் உறுதி செய்து, கணக்கு முதிர்வதற்கு முன் புதுப்பியுங்கள்.'),
    (r"^Sukanya deposits are taken for (\d+) years from opening; a missed year can be regularised only within those (\d+) years\.$",
     'சுகன்யா டெபாசிட்கள் தொடங்கியதிலிருந்து $1 ஆண்டுகளுக்கு ஏற்கப்படும்; தவறிய ஆண்டை அந்த $2 ஆண்டுகளுக்குள் மட்டுமே முறைப்படுத்த முடியும்.'),
    (r"^A Sukanya account in default that isn’t regularised within (\d+) years of opening can’t be regularised later\. The whole balance, deposits before the default included, still earns interest at the scheme rate until it is closed\.$",
     'தொடங்கி $1 ஆண்டுகளுக்குள் முறைப்படுத்தப்படாத, தவறிய சுகன்யா கணக்கைப் பின்னர் முறைப்படுத்த முடியாது. தவறுவதற்கு முந்தைய டெபாசிட்கள் உட்பட முழு இருப்புக்கும், கணக்கு மூடப்படும் வரை திட்ட விகிதத்தில் வட்டி கிடைக்கும்.'),
    (r"^Each tax year’s total, the deposits for missed years included, stays within " + A + r" for each scheme\.$",
     'தவறிய ஆண்டுகளுக்கான டெபாசிட்கள் உட்பட ஒவ்வொரு வரி ஆண்டின் மொத்தமும், ஒவ்வொரு திட்டத்துக்கும் $1-க்குள் இருக்கும்.'),
    # the messages for a bad entry
    (r"^PPF: enter the tax years missed as a whole number from 0 to (\d+)\.$", 'PPF: தவறிய வரி ஆண்டுகளை 0 முதல் $1 வரையிலான முழு எண்ணாக உள்ளிடுங்கள்.'),
    (r"^Sukanya: enter the tax years missed as a whole number from 0 to (\d+)\.$", 'சுகன்யா: தவறிய வரி ஆண்டுகளை 0 முதல் $1 வரையிலான முழு எண்ணாக உள்ளிடுங்கள்.'),
    (r"^Sukanya: enter the full years since the account was opened, from 0 to (\d+)\.$", 'சுகன்யா: கணக்கு தொடங்கியதிலிருந்து முழு ஆண்டுகளை 0 முதல் $1 வரை உள்ளிடுங்கள்.'),
    (r"^Sukanya: enter the full years since the account was opened\. A missed year can be put right only within (\d+) years of opening\.$",
     'சுகன்யா: கணக்கு தொடங்கியதிலிருந்து முழு ஆண்டுகளை உள்ளிடுங்கள். தவறிய ஆண்டைத் தொடங்கி $1 ஆண்டுகளுக்குள் மட்டுமே சரிசெய்ய முடியும்.'),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "PPF: paid in so far":
        "PPF: இதுவரை செலுத்தியது",
    "PPF: still due":
        "PPF: இன்னும் செலுத்த வேண்டியது",
    "Sukanya: paid in so far":
        "சுகன்யா: இதுவரை செலுத்தியது",
    "Sukanya: still due":
        "சுகன்யா: இன்னும் செலுத்த வேண்டியது",
})
