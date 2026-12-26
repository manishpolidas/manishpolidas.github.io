"""Konkani page kok/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/lock_in_break.py (the form and the page; the periods of Schedule XV and sections 82
and 86 in RULES, read here too), static/t/lock-in-break.js (the results). Generated for round 64 from one table of
translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, Q, RATE
from tools.lock_in_break import RULES

# The periods, from the English page's data: house 5 years, life policy 2, ULIP 5, shares 3, deposits 5, new house 3.
_F = dict(H=RULES["house"], L=RULES["life"], U=RULES["ulip"], S=RULES["shares"], D=RULES["scss"], G=RULES["cg82"])

PAGE = dict(
    name='लॉक-इन मोडल्यार कर',
    title='बेगीन विकलें वा बंद केलें? लॉक-इन मोडल्यार कर (Schedule XV), कोंकणींत' + " | " + C.SITE_NAME,
    desc='घर {H} वर्सां भितर विकलें, पॉलिसी बंद केली, SCSS वा पोस्टाची ठेव बेगीन मोडली? उत्पन्नांत परत जोडपी वजावट, चड कर आनी सुरक्षीत तारीख पळयात.'.format(**_F),
    blurb='घर, पॉलिसी वा ठेव बेगीन मोडली? कितलें परत करांत येता, चड कर आनी सुरक्षीत तारीख पळयात.',
    h1='बेगीन विकलें वा बंद केलें? कितें परत करांत येता',
    lede='पोरण्या पद्दतींतली कांय कर बचत अटींसयत येता: घर खूब बेगीन विकलें, पॉलिसी बंद केली वा ठेव मोडली, जाल्यार घेतिल्ली वजावट उत्पन्न जावन परत येता. तुमी कितें केलें तें वेंचात, तारखो आनी रकमो भरात, आनी कितलें परत जोडटा, दर पद्दतींत चड कर, आनी खंयच्या तारखेसावन हें सुरक्षीत जाता आशिल्लें तें पळयात.',
    small='वजावट वा सूट त्या कर वर्साचें उत्पन्न जावन परत येता जें वर्स तुमी विकलें, बंद केलें वा पयशे काडले (Schedule XV, परिच्छेद 4 आनी 5; कलम 82 आनी 86). चड कर म्हळ्यार त्या वर्सा ही रक्कम धरून आनी धरनासतना तुमच्या कराचो फरक, रिबेट, अधिभार आनी उपकर धरून.' + " " + SHORT,
    secs=[
        ('हिशोब कसो जाता', [
            'जें परत येता तें त्या कर वर्साचें उत्पन्न जें वर्स तुमी विकलें, बंद केलें वा पयशे काडले (आयकर अधिनियम, 2025 ची Schedule XV, परिच्छेद 4 आनी 5). ताबो मेळिल्ल्या कर वर्साच्या शेवटासावन {H} वर्सां पुराय जावचे आदीं घर विकलें जाल्यार, ताचेर घेतिल्ली कलम 123 (पोरणें 80C) ची दरेक वजावट परत येता.'.format(**_F),
            'जिवीत विमो पॉलिसी: सुरवातीसावन {L} वर्सां भितर बंद (एकूच प्रीमियम) वा {L} वर्सांचे प्रीमियम भरचे आदीं. UTI वा LIC Mutual Fund चो ULIP: {U} वर्सांच्या योगदाना आदीं. मान्य eligible issue चे शेअर: {S} वर्सां भितर विकले. SCSS वा पांच वर्सांची पोस्ट ठेव: {D} वर्सां आदीं काडिल्ल्या पयशांचेर कर, आदीं कर लागिल्लें व्याज वजा करून. विमो कंपनेची पेन्शन येवजण (पोरणें 80CCC): मेळटा त्या सगळ्याचेर कर.'.format(**_F),
            'कलम 82 वा 86 च्या सुटीन घेतिल्लें नवें घर {G} वर्सां भितर विकलें: सूट भांडवली फायदो जावन परत येता. चड कर म्हळ्यार दर पद्दतींत ही रक्कम धरून आनी धरनासतना तुमच्या कराचो फरक.'.format(**_F),
        ]),
        ('हें लक्षांत दवरात', [
            'ह्यो वजावटी फकत पोरण्या पद्दतींत मेळटात (कलम 202(2)). तुमी केन्नाच वजावट घेतिल्ली ना जाल्यार कांयच परत येना. नव्या पद्दतींत ही रक्कम सोडटात अशें अधिनियम सांगना, देखून दोनूय पद्दती दाखयल्यात.',
            'विमो कंपनेचो ULIP, Schedule XV त जिवीत विमो पॉलिसी, देखून मजकूर {L} वर्सांच्या नेमा कडेन बोट दाखयता; तुमच्या विमो कंपनेक वा कर तज्ञाक विचारात.'.format(**_F),
            'घर विकल्यार घरकर्जाचें व्याज परत घेनात. 2026-27 आदल्या कर वर्सां खातीर हेच नेम आयकर अधिनियम, 1961 त आशिल्ले.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'तुमी कितें विकलें, बंद केलें वा काडलें',
    'What was it?':
        'तें कितें आशिल्लें?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'घरकर्जान घेतिल्लें घर (मुद्दल वा मुद्रांक शुल्काची वजावट घेतिल्ली)',
    'Life insurance policy, regular premiums':
        'जिवीत विमो पॉलिसी, नेमान प्रीमियम',
    'Life insurance policy, single premium':
        'जिवीत विमो पॉलिसी, एकूच प्रीमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 येवजण) वा LIC Mutual Fund चो ULIP',
    'Shares or debentures of an approved eligible issue':
        'मान्य eligible issue चे शेअर वा डिबेंचर',
    'Senior Citizens’ Savings Scheme deposit':
        'ज्येश्ठ नागरीक बचत येवजण (SCSS) ठेव',
    'Five-year post office time deposit':
        'पांच वर्सांची पोस्ट मुदत ठेव',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC वा हेर विमो कंपनेची पेन्शन येवजण (पोरणें 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'घर विकपाचो कर वाटावपाक घेतिल्लें नवें घर (कलम 82)',
    'New house bought to save tax on another sale (section 86)':
        'हेर विकपाचो कर वाटावपाक घेतिल्लें नवें घर (कलम 86)',
    'Start date':
        'सुरवातीची तारीख',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'घर: ज्या दिसा ताबो मेळ्ळो. पॉलिसी, येवजण वा ठेव: ज्या दिसा सुरू जाली. शेअर: ज्या दिसा रजिस्टरांत तुमचें नांव नोंद जालें. नवें घर: ज्या दिसा घेतलें वा बांदून पुराय जालें.',
    'Date you sold, stopped or withdrew':
        'विकल्ल्याची, बंद केल्ल्याची वा काडिल्ल्याची तारीख',
    'Leave it blank to see what happens if you do it today.':
        'रिकामें दवरल्यार आयज केल्यार कितें जातलें तें दिसतलें.',
    'Years of premiums paid':
        'कितल्या वर्सांचे प्रीमियम भरले',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'नेमान प्रीमियम आशिल्ली जिवीत विमो पॉलिसी वा ULIP: तुमी कितल्या वर्सांचे प्रीमियम भरल्यात',
    'The money':
        'रकमो',
    'Deduction or exemption you claimed on it':
        'हाचेर घेतिल्ली वजावट वा सूट',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'घर, पॉलिसी, ULIP वा शेअर: वर्सां वर्सां कलम 123 (पोरणें 80C) खाला घेतिल्ली एकूण वजावट. नवें घर: जाचेर कर भरूंक ना तो भांडवली फायदो.',
    'Amount you received or withdrew':
        'मेळिल्ली वा काडिल्ली रक्कम',
    'Deposit or pension plan: what you got, interest included':
        'ठेव वा पेन्शन येवजण: जें मेळ्ळें, व्याजासयत',
    'Interest already taxed in earlier years':
        'आदल्या वर्सांनी कर लागिल्लें व्याज',
    'Deposit: interest you showed in earlier returns':
        'ठेव: आदल्या रिटर्नांत दाखयल्लें व्याज',
    'Did you claim the deduction on what you put in?':
        'भरिल्ल्या रकमेचेर तुमी वजावट घेतिल्ली काय?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ठेव वा पेन्शन येवजण: पोरण्या पद्दतींत कलम 123 (पोरणें 80C वा 80CCC) ची वजावट',
    'Your other income that year':
        'त्या वर्सा तुमचें हेर उत्पन्न',
    'What is taxed back':
        'कितें परत करांत येता',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'तुमी कितें विकलें, बंद केलें वा काडलें तें वेंचात, आनी ताची सुरवातीची तारीख भरात.',
    'When each tax saver unlocks':
        'दरेक कर बचत केन्ना मुक्त जाता',
    'SCSS interest and tax':
        'SCSS चें व्याज आनी कर',
    'The rules did not load. Reload the page.':
        'नेम लोड जाले नात. पान परत उगडात.',
    'Enter the start date.':
        'सुरवातीची तारीख भरात.',
    'The date you sold, stopped or withdrew is before the start date.':
        'विकल्ल्याची, बंद केल्ल्याची वा काडिल्ल्याची तारीख सुरवातीच्या तारखे आदलीं आसा.',
    'Enter the deduction or exemption you claimed on it.':
        'हाचेर घेतिल्ली वजावट वा सूट भरात.',
    'Enter the amount you received or withdrew.':
        'मेळिल्ली वा काडिल्ली रक्कम भरात.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'विकपाची वा काडपाची तारीख भरूंक ना, देखून आयची तारीख धरल्या.',
    'Amount you received':
        'मेळिल्ली रक्कम',
    'Less interest already taxed':
        'वजा: आदीं कर लागिल्लें व्याज',
    'Deduction or exemption you claimed':
        'घेतिल्ली वजावट वा सूट',
    'Safe date':
        'सुरक्षीत तारीख',
    'Safe after':
        'सुरक्षीत, हाचे उपरांत',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'ह्या येवजणेक सुरक्षीत तारीख ना: हातूंतल्यान जें मेळटा, सरेंडराचेर वा पेन्शन म्हूण, ताचेर मेळिल्ल्या वर्साकूच कर लागता.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'कांयच परत करांत येना: भरिल्ल्या रकमेचेर तुमी खंयचीच वजावट घेतिल्ली ना.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'कांयच परत करांत येना: आदीं कर लागिल्लें व्याज ह्या रकमे इतलें वा चड आसा.',
    'Nothing is taxed back: you are past the safe date.':
        'कांयच परत करांत येना: तुमी सुरक्षीत तारीख हुपल्या.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'व्याजाचेर दर वर्सा भशेन कर लागता; फकत मुदती आदीं काडिल्ल्या रकमेचेर अशे तरेन कर लागता.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'फकत मुद्दल आनी मुद्रांक शुल्क आनी नोंदणी, जांचेर तुमी कलम 123 (पोरणें 80C) खाला वजावट घेतिल्ली, परत येतात. घरकर्जाचें व्याज परत येना.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'हो नेम UTI आनी LIC Mutual Fund च्या येवजणां खातीर बरयला. विमो कंपनेचो ULIP अधिनियमांत जिवीत विमो पॉलिसी: तुमच्या येवजणेक खंयचो नेम लागता तें तपासात.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'तीन वर्सां त्या दिसासावन मेजतात ज्या दिसा सभासद वा डिबेंचरधारकांच्या रजिस्टरांत तुमचें नांव नोंद जालें.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'ठेवदाराच्या मरणा उपरांत नॉमिनीक वा कायदेशीर वारसाक मेळिल्ल्या रकमेचेर अशे तरेन कर लागना, आदीं कर लागूंक नाशिल्लें व्याज सोडून.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'कलम 82 सुटीची रक्कम नव्या घराच्या खर्चांतल्यान वजा करता, देखून ताचेर तुमचो फायदो तितलोच वाडटा. लुकसानांत विकलें जाल्यार लुकसाण तितलेंच उणें जाता.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'अधिनियम हें त्या वर्साचें उत्पन्न मानता जें वर्स तुमी विकलें, बंद केलें वा काडलें. नव्या पद्दतींत तें सोडटात अशें तो सांगना, देखून दोनूय पद्दती दाखयल्यात.',
    'Added to your capital gains':
        'तुमच्या भांडवली फायद्यांत जोडलें',
    'Added back to your income':
        'तुमच्या उत्पन्नांत परत जोडलें',
    'Without it':
        'हाचे बगर',
    'With it':
        'हाचे वांगडा',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 वर्सांचे प्रीमियम'),
    (r"^Safe from " + D + r"\.$",
     '$1 सावन सुरक्षीत.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 वर्सांचे प्रीमियम भरल्या उपरांत सुरक्षीत. आतां मेरेन भरिल्लीं वर्सां: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'तुमच्या भांडवली फायद्यांत जोडलें: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'तुमच्या उत्पन्नांत परत जोडलें: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'कर वर्स $1. चड कर: नव्या पद्दतींत $2, पोरण्या पद्दतींत $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'तुमी नवें घर $1 म्हयने वा उणें दवरलें, देखून फायदो अल्पकाळाचो आनी ताचेर स्लॅब दरान कर लागता.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'तुमी नवें घर $1 म्हयन्यां परस चड दवरलें, देखून फायदो लांब काळाचो, $2 दरान कर.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'कलम 86(7) सुटीच्या रकमेचेर नवें घर विकिल्ल्या वर्साचो लांब काळाचो भांडवली फायदो म्हूण $1 दरान कर लायता.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'कराचो हिशोब $1 च्या दरांनी; कर वर्स $2 चे दर ह्या सायटीचेर नात.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 आदल्या कर वर्सां खातीर हेच नेम आयकर अधिनियम, $2 त आशिल्ले.'),
    (r"^Safe date: " + D + r"$",
     'सुरक्षीत तारीख: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'सुरक्षीत, हाचे उपरांत: $1 वर्सांचे प्रीमियम'),
]
