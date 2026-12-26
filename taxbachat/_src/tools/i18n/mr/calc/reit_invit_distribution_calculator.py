"""Marathi page mr/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT आणि InvIT पेआउटवर कर',
    title='REIT आणि InvIT पेआउट कर कॅल्क्युलेटर: करपात्र, करमुक्त भाग आणि नवीन खर्च, मराठीत' + " | " + C.SITE_NAME,
    desc='REIT किंवा InvIT चे पेआउट व्याज, लाभांश, भाडे आणि परतफेडीत विभागा: कशावर कर आहे, काय करमुक्त आहे, TDS आणि प्रति युनिट नवीन खर्च पाहा.',
    blurb='REIT किंवा InvIT चे पेआउट विभागा: करपात्र भाग, करमुक्त भाग, TDS आणि प्रति युनिट नवीन खर्च.',
    h1='REIT आणि InvIT पेआउट: कशावर कर लागतो आणि कशावर नाही',
    lede='REIT किंवा InvIT तुम्हाला भागांत पैसे देतो: व्याज, लाभांश, भाडे आणि कर्जाची परतफेड. प्रत्येक भागाचे स्वरूप ट्रस्टमध्ये होते तेच राहते, म्हणून काहींवर कर लागतो आणि काहींवर नाही. ट्रस्टच्या स्टेटमेंटमधून भाग भरा आणि करपात्र व करमुक्त रक्कम, TDS, जादा कर आणि प्रति युनिट नवीन खर्च पाहा.',
    small='प्रत्येक भागाचे स्वरूप ट्रस्टमध्ये होते तेच राहते (आयकर कायदा, 2025 चे कलम 223(1)). करपात्र भाग इतर स्रोतांपासून उत्पन्न आहेत, तुमच्या स्लॅब दराने; जादा कर म्हणजे त्यांच्यासह आणि त्यांच्याशिवाय वर्षाच्या करातील फरक, उपकरासह. रहिवाशासाठी, 2026-27 च्या दरांनी.' + " " + SHORT,
    secs=[
        ('हिशेब कसा होतो', [
            'पेआउटच्या प्रत्येक भागाचे स्वरूप ट्रस्टमध्ये होते तेच राहते (आयकर कायदा, 2025 चे कलम 223(1)). ट्रस्टला त्याच्या प्रकल्प कंपन्यांकडून मिळालेले व्याज, REIT ला थेट मालकीच्या मालमत्तेतून मिळालेले भाडे, आणि कलम 200 चा कमी दर निवडलेल्या कंपनीचा लाभांश तुमच्या स्लॅब दराने करपात्र आहेत. बाकी करमुक्त आहे (Schedule V, Sl. 5).',
            'कर्ज किंवा भांडवलाची परतफेड सुरुवातीला उत्पन्न नाही: ती प्रति युनिट तुमच्या खर्चातून वजा होते (कलम 72(4)). युनिट जारी झाल्यापासूनची परतफेड त्याच्या इश्यू किमतीच्या पुढे गेली की वरचा भाग करपात्र होतो: कलम 92(2)(k) ची निर्दिष्ट रक्कम A − B − C.',
            'ट्रस्ट रहिवाशाच्या व्याज, भाडे आणि करपात्र लाभांशावर {T}% TDS कापतो (कलम 393(1), Table Sl. 4(ii)). जादा कर म्हणजे करपात्र भागांसह आणि त्यांच्याशिवाय वर्षाच्या तुमच्या करातील फरक.'.format(**_F),
        ]),
        ('हे तपासा', [
            'ट्रस्टच्या स्टेटमेंटमधील (Form 77) किंवा तुमच्या AIS मधील विभागणी वापरा; हे पान फक्त त्यावर नियम लावते. जारी झाल्यापासून प्रति युनिट परतफेड माहीत नसेल तर ट्रस्टला विचारा.',
            'ज्या परतफेडीवर कर लागला नाही ती तुमच्या खर्चापेक्षा जास्त असेल तर हे पान शून्य दाखवते; उरलेल्याचे काय होते हे इथे ठरलेले नाही. हे पान रहिवाशांसाठी आहे; अनिवासींना इतर दर लागतात.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'या वर्षीचे पेआउट, तुमच्या सर्व युनिट्सवर',
    'Interest':
        'व्याज',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रस्टच्या स्टेटमेंटमधून (Form 77) किंवा तुमच्या AIS मधून',
    'Dividend':
        'लाभांश (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'लाभांश देणाऱ्या कंपनीने कलम 200 चा कमी कर दर निवडला आहे का?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'लाभांश करपात्र आहे की करमुक्त, हे ट्रस्टच्या स्टेटमेंटमध्ये लिहिलेले असते',
    'Rent':
        'भाडे',
    'REIT only: rent from property the trust owns directly':
        'फक्त REIT: ट्रस्टच्या थेट मालकीच्या मालमत्तेचे भाडे',
    'Other income, exempt':
        'इतर उत्पन्न, करमुक्त',
    'Income the trust has already paid tax on':
        'ज्या उत्पन्नावर ट्रस्टने आधीच कर भरला आहे',
    'Repayment of debt or capital':
        'कर्ज किंवा भांडवलाची परतफेड',
    'Also called return of capital or capital reduction':
        'याला भांडवल परतावा (return of capital) किंवा भांडवल कपात असेही म्हणतात',
    'Your units':
        'तुमची युनिट्स',
    'Number of units':
        'युनिट्सची संख्या',
    'Issue price per unit':
        'प्रति युनिट इश्यू किंमत',
    'The price at which the trust first issued the unit (in the offer document)':
        'ज्या किमतीला ट्रस्टने युनिट पहिल्यांदा जारी केले (ऑफर दस्तऐवजात)',
    'Repaid per unit in earlier years':
        'मागील वर्षांत प्रति युनिट परतफेड',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'युनिट जारी झाल्यापासून प्रत्येक युनिटवर कर्ज किंवा भांडवलाची परतफेड, तुम्हाला किंवा आधीच्या धारकांना',
    'Taxed per unit in earlier years':
        'मागील वर्षांत प्रति युनिट कर लागलेली रक्कम',
    'Specified sum on each unit already taxed in an earlier year':
        'प्रत्येक युनिटची निर्दिष्ट रक्कम (specified sum) जिच्यावर मागील वर्षी कर लागला',
    'Your cost per unit now':
        'आता प्रति युनिट तुमचा खर्च',
    'What you paid, less repayments already taken off it':
        'तुम्ही दिलेली रक्कम, आधी वजा झालेली परतफेड वगळून',
    'Your other income':
        'तुमचे इतर उत्पन्न',
    'Other income for the year, after deductions':
        'वर्षाचे इतर उत्पन्न, वजावटींनंतर',
    'Salary after the standard deduction, interest and the rest':
        'प्रमाणित वजावटीनंतरचा पगार, व्याज आणि बाकीचे',
    'Your payout, part by part':
        'तुमचे पेआउट, भागानुसार',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रस्टच्या स्टेटमेंटमधून तुमच्या पेआउटचे भाग भरा.',
    'Tax on dividends from companies':
        'कंपन्यांच्या लाभांशावर कर',
    'Short-term or long-term gain when you sell':
        'विकल्यावर नफा अल्पकालीन की दीर्घकालीन',
    'The rules did not load. Reload the page.':
        'नियम लोड झाले नाहीत. पान पुन्हा उघडा.',
    'The amount can’t be below zero.':
        'रक्कम शून्यापेक्षा कमी असू शकत नाही.',
    'Enter the number of units you hold.':
        'तुमच्याकडे किती युनिट्स आहेत ते भरा.',
    'Enter the issue price per unit.':
        'प्रति युनिट इश्यू किंमत भरा.',
    'Dividend, taxable':
        'लाभांश, करपात्र',
    'Dividend, exempt':
        'लाभांश, करमुक्त',
    'Repayment taxed as specified sum':
        'निर्दिष्ट रक्कम (specified sum) म्हणून करपात्र परतफेड',
    'Repayment that cuts your cost':
        'तुमचा खर्च कमी करणारी परतफेड',
    'Taxable in your hands':
        'तुमच्या हाती करपात्र',
    'Exempt':
        'करमुक्त',
    'TDS by the trust':
        'ट्रस्टने कापलेला TDS',
    'Extra tax, new regime':
        'जादा कर, नवीन करप्रणाली',
    'Extra tax, old regime':
        'जादा कर, जुनी करप्रणाली',
    'Repaid per unit, earlier years and this year (A)':
        'प्रति युनिट परतफेड, मागील वर्षे आणि हे वर्ष (A)',
    'Issue price per unit (B)':
        'प्रति युनिट इश्यू किंमत (B)',
    'Taxed per unit in earlier years (C)':
        'मागील वर्षांत प्रति युनिट कर लागलेली रक्कम (C)',
    'Specified sum per unit (A − B − C)':
        'प्रति युनिट निर्दिष्ट रक्कम (A − B − C)',
    'Cost per unit, before':
        'प्रति युनिट खर्च, आधी',
    'Cost per unit, after':
        'प्रति युनिट खर्च, नंतर',
    'Tax for the year':
        'वर्षाचा कर',
    'Without the payout':
        'पेआउटशिवाय',
    'With the payout':
        'पेआउटसह',
    'Extra tax':
        'जादा कर',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'ज्या परतफेडीवर कर लागला नाही ती तुमच्या खर्चापेक्षा जास्त आहे, म्हणून नवीन खर्च शून्य दाखवला आहे. उरलेल्या रकमेचे काय होते, हे या साइटवर ठरलेले नाही.',
    'Enter your cost per unit to see the new cost.':
        'नवीन खर्च पाहण्यासाठी प्रति युनिट तुमचा खर्च भरा.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'लाभांश करमुक्त आहे कारण कंपनीने कलम 200 निवडले नाही. त्यावर TDS कापला जात नाही.',
    'The dividend is taxed because the company chose section 200.':
        'लाभांशावर कर लागतो कारण कंपनीने कलम 200 निवडले आहे.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'प्रत्येक युनिटवरील परतफेड अजून त्याच्या इश्यू किमतीच्या आत आहे, म्हणून या वर्षीच्या परतफेडीवर कर लागत नाही. ती तुमच्या खर्चातून वजा होते.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'प्रत्येक युनिटवरील परतफेड त्याच्या इश्यू किमतीच्या पुढे गेली आहे. त्यावरचा भाग इतर स्रोतांपासून उत्पन्न म्हणून करपात्र आहे (कलम 92(2)(k)); कायद्याच्या TDS तक्त्यात त्यासाठी ओळ नाही.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'तुमच्या हाती करपात्र: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'करमुक्त: $1. तुमचा खर्च कमी होतो: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'करमुक्त: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'व्याज, भाडे आणि करपात्र लाभांशावर $1 TDS (कलम 393(1), Table Sl. 4(ii)), रहिवाशासाठी. तो तुमच्या रिटर्नमध्ये क्लेम करा.'),
]
