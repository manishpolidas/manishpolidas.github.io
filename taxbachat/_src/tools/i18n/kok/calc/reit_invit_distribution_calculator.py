"""Konkani page kok/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT आनी InvIT पेआउटाचेर कर',
    title='REIT आनी InvIT पेआउट कर कॅल्क्युलेटर: कर लागपी, सूट आशिल्लो वांटो आनी नवो खर्च, कोंकणींत' + " | " + C.SITE_NAME,
    desc='REIT वा InvIT चें पेआउट व्याज, लाभांश, भाडें आनी परतफेडींत वांटात: कशाचेर कर, कितें सूट आशिल्लें, TDS आनी दर एका युनिटाचो नवो खर्च पळयात.',
    blurb='REIT वा InvIT चें पेआउट वांटात: कर लागपी वांटो, सूट आशिल्लो वांटो, TDS आनी दर एका युनिटाचो नवो खर्च.',
    h1='REIT आनी InvIT पेआउट: कशाचेर कर लागता आनी कशाचेर ना',
    lede='REIT वा InvIT तुमकां वांट्यांनी पयसे दिता: व्याज, लाभांश, भाडें आनी रिणाची परतफेड. दर एक वांटो ट्रस्टांत आशिल्लो तोच स्वभाव दवरता, देखून कांयांचेर कर लागता आनी कांयांचेर ना. ट्रस्टाच्या स्टेटमेंटांतल्यान वांटे भरात आनी कर लागपी आनी सूट आशिल्ली रक्कम, TDS, चड कर आनी दर एका युनिटाचो नवो खर्च पळयात.',
    small='दर एक वांटो ट्रस्टांत आशिल्लो तोच स्वभाव दवरता (आयकर कायदो, 2025 चें कलम 223(1)). कर लागपी वांटे हेर स्त्रोतांतल्यान उत्पन्न, तुमच्या स्लॅब दरान; चड कर म्हळ्यार तांचे सयत आनी तांचे बगर वर्साच्या करांतलो फरक, उपकरा सयत. निवासी खातीर, 2026-27 च्या दरांनी.' + " " + SHORT,
    secs=[
        ('हिशोब कसो जाता', [
            'पेआउटाचो दर एक वांटो ट्रस्टांत आशिल्लो तोच स्वभाव दवरता (आयकर कायदो, 2025 चें कलम 223(1)). ट्रस्टाक आपल्या प्रकल्प कंपनींकडल्यान मेळिल्लें व्याज, REIT क थेट मालकीच्या मालमत्तेंतल्यान मेळपी भाडें, आनी कलम 200 चो उणो दर वेंचिल्ल्या कंपनीचो लाभांश तुमच्या स्लॅब दरान कर लागपी. उरिल्लें सूट आशिल्लें (Schedule V, Sl. 5).',
            'रीण वा भांडवलाची परतफेड सुरवेक उत्पन्न न्हय: ती दर एका युनिटाच्या तुमच्या खर्चांतल्यान वजा जाता (कलम 72(4)). युनिट जारी जाल्ल्यान आतां मेरेनची परतफेड ताच्या इश्यू मोला परस फुडें गेल्यार वयलो वांटो कर लागपी: कलम 92(2)(k) ची निर्दिष्ट रक्कम A − B − C.',
            'ट्रस्ट निवासीच्या व्याज, भाडें आनी कर लागपी लाभांशाचेर {T}% TDS कापता (कलम 393(1), Table Sl. 4(ii)). चड कर म्हळ्यार कर लागपी वांट्यां सयत आनी तांचे बगर वर्साच्या तुमच्या करांतलो फरक.'.format(**_F),
        ]),
        ('हें तपासात', [
            'ट्रस्टाच्या स्टेटमेंटांतली (Form 77) वा तुमच्या AIS आंतली वांटणी वापरात; हें पान फकत ताचेर नेम लायता. जारी जाल्ल्यान दर एका युनिटाचेर परतफेड खबर नासल्यार ट्रस्टाक विचारात.',
            'जे परतफेडीचेर कर लागूंक ना ती तुमच्या खर्चा परस चड आसल्यार हें पान शून्य दाखयता; उरिल्ल्याचें कितें जाता हें हांगा थारायल्लें ना. हें पान निवासीं खातीर; अनिवासीक हेर दर लागतात.',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'ह्या वर्साचे पेआउट, तुमच्या सगळ्या युनिटांचेर',
    'Interest':
        'व्याज',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रस्टाच्या स्टेटमेंटांतल्यान (Form 77) वा तुमच्या AIS वयल्यान',
    'Dividend':
        'लाभांश (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'लाभांश दिवपी कंपनीन कलम 200 चो उणो कर दर वेंचला काय?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'लाभांश कर लागपी काय सूट आशिल्लो, हें ट्रस्टाच्या स्टेटमेंटांत बरयल्लें आसता',
    'Rent':
        'भाडें',
    'REIT only: rent from property the trust owns directly':
        'फकत REIT: ट्रस्टाच्या थेट मालकीच्या मालमत्तेचें भाडें',
    'Other income, exempt':
        'हेर उत्पन्न, सूट आशिल्लें',
    'Income the trust has already paid tax on':
        'जें उत्पन्नाचेर ट्रस्टान आदींच कर भरला',
    'Repayment of debt or capital':
        'रीण वा भांडवलाची परतफेड',
    'Also called return of capital or capital reduction':
        'हाका भांडवल परत (return of capital) वा भांडवल कपात अशेंय म्हणटात',
    'Your units':
        'तुमचीं युनिटां',
    'Number of units':
        'युनिटांचो आंकडो',
    'Issue price per unit':
        'दर एका युनिटाचें इश्यू मोल',
    'The price at which the trust first issued the unit (in the offer document)':
        'जें मोलान ट्रस्टान युनिट पयलेंच जारी केलें (ऑफर दस्तावेजांत)',
    'Repaid per unit in earlier years':
        'आदल्या वर्सांनी दर एका युनिटाचेर परतफेड',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'युनिट जारी जाल्ल्यान आतां मेरेन दर एका युनिटाचेर रीण वा भांडवलाची परतफेड, तुमकां वा आदल्या धारकांक',
    'Taxed per unit in earlier years':
        'आदल्या वर्सांनी दर एका युनिटाचेर कर लागिल्ली रक्कम',
    'Specified sum on each unit already taxed in an earlier year':
        'दर एका युनिटाची निर्दिष्ट रक्कम (specified sum) जिचेर आदल्या वर्सा कर लागला',
    'Your cost per unit now':
        'आतां दर एका युनिटाचो तुमचो खर्च',
    'What you paid, less repayments already taken off it':
        'तुमी दिल्लें, आदींच वजा जाल्ली परतफेड काडून',
    'Your other income':
        'तुमचें हेर उत्पन्न',
    'Other income for the year, after deductions':
        'वर्साचें हेर उत्पन्न, वजावटी उपरांत',
    'Salary after the standard deduction, interest and the rest':
        'प्रमाणित वजावटी उपरांतचो पगार, व्याज आनी उरिल्लें',
    'Your payout, part by part':
        'तुमचें पेआउट, वांटेवार',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रस्टाच्या स्टेटमेंटांतल्यान तुमच्या पेआउटाचे वांटे भरात.',
    'Tax on dividends from companies':
        'कंपनींच्या लाभांशाचेर कर',
    'Short-term or long-term gain when you sell':
        'विकतना फायदो अल्पकालीन काय दीर्घकालीन',
    'The rules did not load. Reload the page.':
        'नेम लोड जाले नात. पान परत उगडात.',
    'The amount can’t be below zero.':
        'रक्कम शून्या परस उणी जावंक शकना.',
    'Enter the number of units you hold.':
        'तुमचे कडेन कितलीं युनिटां आसात तें भरात.',
    'Enter the issue price per unit.':
        'दर एका युनिटाचें इश्यू मोल भरात.',
    'Dividend, taxable':
        'लाभांश, कर लागपी',
    'Dividend, exempt':
        'लाभांश, सूट आशिल्लो',
    'Repayment taxed as specified sum':
        'निर्दिष्ट रक्कम (specified sum) म्हूण कर लागपी परतफेड',
    'Repayment that cuts your cost':
        'तुमचो खर्च उणो करपी परतफेड',
    'Taxable in your hands':
        'तुमच्या हातांत कर लागपी',
    'Exempt':
        'सूट आशिल्लें',
    'TDS by the trust':
        'ट्रस्टान कापिल्लो TDS',
    'Extra tax, new regime':
        'चड कर, नवी पद्दत',
    'Extra tax, old regime':
        'चड कर, पोरणी पद्दत',
    'Repaid per unit, earlier years and this year (A)':
        'दर एका युनिटाचेर परतफेड, आदलीं वर्सां आनी हें वर्स (A)',
    'Issue price per unit (B)':
        'दर एका युनिटाचें इश्यू मोल (B)',
    'Taxed per unit in earlier years (C)':
        'आदल्या वर्सांनी दर एका युनिटाचेर कर लागिल्ली रक्कम (C)',
    'Specified sum per unit (A − B − C)':
        'दर एका युनिटाची निर्दिष्ट रक्कम (A − B − C)',
    'Cost per unit, before':
        'दर एका युनिटाचो खर्च, आदीं',
    'Cost per unit, after':
        'दर एका युनिटाचो खर्च, उपरांत',
    'Tax for the year':
        'वर्साचो कर',
    'Without the payout':
        'पेआउटा बगर',
    'With the payout':
        'पेआउटा सयत',
    'Extra tax':
        'चड कर',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'जे परतफेडीचेर कर लागूंक ना ती तुमच्या खर्चा परस चड आसा, देखून नवो खर्च शून्य दाखयला. उरिल्ल्या रकमेचें कितें जाता, हें ह्या साइटीचेर थारायल्लें ना.',
    'Enter your cost per unit to see the new cost.':
        'नवो खर्च पळोवंक दर एका युनिटाचो तुमचो खर्च भरात.',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'कंपनीन कलम 200 वेंचूंक ना देखून लाभांश सूट आशिल्लो. ताचेर TDS कापना.',
    'The dividend is taxed because the company chose section 200.':
        'कंपनीन कलम 200 वेंचला देखून लाभांशाचेर कर लागता.',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'दर एका युनिटाचेर परतफेड अजून ताच्या इश्यू मोलाभितर आसा, देखून ह्या वर्साच्या परतफेडीचेर कर लागना. ती तुमच्या खर्चांतल्यान वजा जाता.',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'दर एका युनिटाचेर परतफेड ताच्या इश्यू मोला परस फुडें गेल्या. ताचे वयलो वांटो हेर स्त्रोतांतल्यान उत्पन्न म्हूण कर लागपी (कलम 92(2)(k)); कायद्याच्या TDS तक्त्यांत ताची ओळ ना.',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'तुमच्या हातांत कर लागपी: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'सूट आशिल्लें: $1. तुमचो खर्च उणो जाता: $2.'),
    (r"^Exempt: " + A + r"\.$",
     'सूट आशिल्लें: $1.'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'व्याज, भाडें आनी कर लागपी लाभांशाचेर $1 TDS (कलम 393(1), Table Sl. 4(ii)), निवासी खातीर. तो तुमच्या रिटर्नांत क्लेम करात.'),
]
