"""Marathi page mr/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='लॉक-इन मोडल्यावर कर',
    title='लवकर विकले किंवा बंद केले? लॉक-इन मोडल्यावर कर (Schedule XV), मराठीत' + " | " + C.SITE_NAME,
    desc='घर {H} वर्षांच्या आत विकले, पॉलिसी बंद केली, SCSS किंवा पोस्टातील ठेव लवकर मोडली? उत्पन्नात पुन्हा जोडलेली वजावट, जादा कर आणि सुरक्षित तारीख पाहा.'.format(**_F),
    blurb='घर, पॉलिसी किंवा ठेव लवकर मोडली? किती पुन्हा करपात्र होते, जादा कर आणि सुरक्षित तारीख पाहा.',
    h1='लवकर विकले किंवा बंद केले? काय पुन्हा करपात्र होते',
    lede='जुन्या करप्रणालीतील काही कर बचत अटींसह येते: घर खूप लवकर विकले, पॉलिसी बंद केली किंवा ठेव मोडली, तर घेतलेली वजावट उत्पन्न म्हणून परत येते. तुम्ही काय केले ते निवडा, तारखा आणि रकमा भरा, आणि किती पुन्हा जोडले जाते, प्रत्येक करप्रणालीत जादा कर आणि कोणत्या तारखेपासून ते सुरक्षित झाले असते ते पाहा.',
    small='वजावट किंवा सूट त्या कर वर्षाचे उत्पन्न म्हणून परत येते ज्या वर्षी तुम्ही विकले, बंद केले किंवा पैसे काढले (Schedule XV, परिच्छेद 4 आणि 5; कलम 82 आणि 86). जादा कर म्हणजे त्या वर्षी ही रक्कम धरून आणि न धरता तुमच्या करातील फरक, सवलत (rebate), अधिभार आणि उपकर धरून.' + " " + SHORT,
    secs=[
        ('हिशोब कसा होतो', [
            'जे परत येते ते त्या कर वर्षाचे उत्पन्न असते ज्या वर्षी तुम्ही विकले, बंद केले किंवा पैसे काढले (आयकर अधिनियम, 2025 ची Schedule XV, परिच्छेद 4 आणि 5). ताबा मिळालेल्या कर वर्षाच्या शेवटापासून {H} वर्षे पूर्ण होण्याआधी घर विकले, तर त्यावर घेतलेली कलम 123 (जुने 80C) ची प्रत्येक वजावट परत येते.'.format(**_F),
            'जीवन विमा पॉलिसी: सुरुवातीपासून {L} वर्षांच्या आत बंद (एकरकमी प्रीमियम) किंवा {L} वर्षांचे प्रीमियम भरण्याआधी. UTI किंवा LIC Mutual Fund चा ULIP: {U} वर्षांच्या योगदानाआधी. मंजूर eligible issue चे शेअर: {S} वर्षांच्या आत विकले. SCSS किंवा पाच वर्षांची पोस्ट ठेव: {D} वर्षांआधी काढलेल्या रकमेवर कर, आधी कर लागलेले व्याज वजा करून. विमा कंपनीची पेन्शन योजना (जुने 80CCC): मिळालेल्या सगळ्यावर कर.'.format(**_F),
            'कलम 82 किंवा 86 च्या सवलतीने घेतलेले नवे घर {G} वर्षांच्या आत विकले: सूट भांडवली नफा म्हणून परत येते. जादा कर म्हणजे प्रत्येक करप्रणालीत ही रक्कम धरून आणि न धरता तुमच्या करातील फरक.'.format(**_F),
        ]),
        ('हे लक्षात ठेवा', [
            'या वजावटी फक्त जुन्या करप्रणालीत मिळतात (कलम 202(2)). तुम्ही कधी वजावट घेतली नसेल तर काहीही परत येत नाही. नव्या करप्रणालीत ही रक्कम वगळली जाते असे अधिनियम म्हणत नाही, म्हणून दोन्ही करप्रणाली दाखवल्या आहेत.',
            'विमा कंपनीचा ULIP हा Schedule XV मध्ये जीवन विमा पॉलिसी आहे, म्हणून मजकूर {L} वर्षांच्या नियमाकडे बोट दाखवतो; तुमच्या विमा कंपनीकडे किंवा कर सल्लागाराकडे खात्री करा.'.format(**_F),
            'घर विकल्याने गृहकर्जाचे व्याज परत घेतले जात नाही. 2026-27 पूर्वीच्या कर वर्षासाठी हेच नियम आयकर अधिनियम, 1961 मध्ये होते.',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'तुम्ही काय विकले, बंद केले किंवा काढले',
    'What was it?':
        'ते काय होते?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'गृहकर्जाने घेतलेले घर (मुद्दल किंवा मुद्रांक शुल्काची वजावट घेतली)',
    'Life insurance policy, regular premiums':
        'जीवन विमा पॉलिसी, नियमित प्रीमियम',
    'Life insurance policy, single premium':
        'जीवन विमा पॉलिसी, एकरकमी प्रीमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 योजना) किंवा LIC Mutual Fund चा ULIP',
    'Shares or debentures of an approved eligible issue':
        'मंजूर eligible issue चे शेअर किंवा डिबेंचर',
    'Senior Citizens’ Savings Scheme deposit':
        'ज्येष्ठ नागरिक बचत योजना (SCSS) ठेव',
    'Five-year post office time deposit':
        'पाच वर्षांची पोस्ट मुदत ठेव',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC किंवा दुसऱ्या विमा कंपनीची पेन्शन योजना (जुने 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'घर विक्रीवरचा कर वाचवण्यासाठी घेतलेले नवे घर (कलम 82)',
    'New house bought to save tax on another sale (section 86)':
        'इतर विक्रीवरचा कर वाचवण्यासाठी घेतलेले नवे घर (कलम 86)',
    'Start date':
        'सुरुवातीची तारीख',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'घर: ज्या दिवशी ताबा मिळाला. पॉलिसी, योजना किंवा ठेव: ज्या दिवशी सुरू झाली. शेअर: ज्या दिवशी रजिस्टरमध्ये तुमचे नाव नोंदले गेले. नवे घर: ज्या दिवशी घेतले किंवा बांधून पूर्ण झाले.',
    'Date you sold, stopped or withdrew':
        'विकल्याची, बंद केल्याची किंवा काढल्याची तारीख',
    'Leave it blank to see what happens if you do it today.':
        'रिकामे ठेवल्यास आज केले तर काय होईल ते दिसेल.',
    'Years of premiums paid':
        'किती वर्षांचे प्रीमियम भरले',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'नियमित प्रीमियमची जीवन विमा पॉलिसी किंवा ULIP: तुम्ही किती वर्षांचे प्रीमियम भरले आहेत',
    'The money':
        'रक्कम',
    'Deduction or exemption you claimed on it':
        'यावर घेतलेली वजावट किंवा सूट',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'घर, पॉलिसी, ULIP किंवा शेअर: वर्षानुवर्षे कलम 123 (जुने 80C) खाली घेतलेली एकूण वजावट. नवे घर: ज्या भांडवली नफ्यावर कर भरला नाही तो.',
    'Amount you received or withdrew':
        'मिळालेली किंवा काढलेली रक्कम',
    'Deposit or pension plan: what you got, interest included':
        'ठेव किंवा पेन्शन योजना: जे मिळाले, व्याजासह',
    'Interest already taxed in earlier years':
        'आधीच्या वर्षांत कर लागलेले व्याज',
    'Deposit: interest you showed in earlier returns':
        'ठेव: आधीच्या रिटर्नमध्ये दाखवलेले व्याज',
    'Did you claim the deduction on what you put in?':
        'भरलेल्या रकमेवर तुम्ही वजावट घेतली होती का?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'ठेव किंवा पेन्शन योजना: जुन्या करप्रणालीत कलम 123 (जुने 80C किंवा 80CCC) ची वजावट',
    'Your other income that year':
        'त्या वर्षी तुमचे इतर उत्पन्न',
    'What is taxed back':
        'काय पुन्हा करपात्र होते',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'तुम्ही काय विकले, बंद केले किंवा काढले ते निवडा, आणि त्याची सुरुवातीची तारीख भरा.',
    'When each tax saver unlocks':
        'प्रत्येक कर बचत कधी मोकळी होते',
    'SCSS interest and tax':
        'SCSS चे व्याज आणि कर',
    'The rules did not load. Reload the page.':
        'नियम लोड झाले नाहीत. पान पुन्हा उघडा.',
    'Enter the start date.':
        'सुरुवातीची तारीख भरा.',
    'The date you sold, stopped or withdrew is before the start date.':
        'विकल्याची, बंद केल्याची किंवा काढल्याची तारीख सुरुवातीच्या तारखेआधीची आहे.',
    'Enter the deduction or exemption you claimed on it.':
        'यावर घेतलेली वजावट किंवा सूट भरा.',
    'Enter the amount you received or withdrew.':
        'मिळालेली किंवा काढलेली रक्कम भरा.',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'विक्रीची किंवा काढण्याची तारीख भरलेली नाही, म्हणून आजची तारीख धरली आहे.',
    'Amount you received':
        'मिळालेली रक्कम',
    'Less interest already taxed':
        'वजा: आधी कर लागलेले व्याज',
    'Deduction or exemption you claimed':
        'घेतलेली वजावट किंवा सूट',
    'Safe date':
        'सुरक्षित तारीख',
    'Safe after':
        'सुरक्षित, यानंतर',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'या योजनेला सुरक्षित तारीख नाही: यातून जे मिळेल, सरेंडरवर किंवा पेन्शन म्हणून, त्यावर मिळाल्याच्या वर्षीच कर लागतो.',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'काहीही पुन्हा करपात्र होत नाही: भरलेल्या रकमेवर तुम्ही वजावट घेतली नाही.',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'काहीही पुन्हा करपात्र होत नाही: आधी कर लागलेले व्याज या रकमेइतके किंवा जास्त आहे.',
    'Nothing is taxed back: you are past the safe date.':
        'काहीही पुन्हा करपात्र होत नाही: तुम्ही सुरक्षित तारीख ओलांडली आहे.',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'व्याजावर दरवर्षीप्रमाणे कर लागतो; फक्त मुदतीआधी काढलेल्या रकमेवर अशा प्रकारे कर लागतो.',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'फक्त मुद्दल आणि मुद्रांक शुल्क व नोंदणी, ज्यांवर तुम्ही कलम 123 (जुने 80C) खाली वजावट घेतली, परत येतात. गृहकर्जाचे व्याज परत येत नाही.',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'हा नियम UTI आणि LIC Mutual Fund च्या योजनांसाठी लिहिला आहे. विमा कंपनीचा ULIP अधिनियमात जीवन विमा पॉलिसी आहे: तुमच्या योजनेला कोणता नियम लागतो ते तपासा.',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'तीन वर्षे त्या दिवसापासून मोजतात ज्या दिवशी सभासद किंवा डिबेंचरधारकांच्या रजिस्टरमध्ये तुमचे नाव नोंदले गेले.',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'ठेवीदाराच्या मृत्यूनंतर नॉमिनी किंवा कायदेशीर वारसाला मिळालेल्या रकमेवर अशा प्रकारे कर लागत नाही, आधी कर न लागलेले व्याज सोडून.',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'कलम 82 सुटीची रक्कम नव्या घराच्या खर्चातून वजा करते, म्हणून त्यावरचा तुमचा नफा तितका वाढतो. तोट्यात विकले तर तोटा तितका कमी होतो.',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'अधिनियम हे त्या वर्षाचे उत्पन्न मानतो ज्या वर्षी तुम्ही विकले, बंद केले किंवा काढले. नव्या करप्रणालीत ते वगळले जाते असे तो म्हणत नाही, म्हणून दोन्ही करप्रणाली दाखवल्या आहेत.',
    'Added to your capital gains':
        'तुमच्या भांडवली नफ्यात जोडले',
    'Added back to your income':
        'तुमच्या उत्पन्नात पुन्हा जोडले',
    'Without it':
        'याशिवाय',
    'With it':
        'यासह',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 वर्षांचे प्रीमियम'),
    (r"^Safe from " + D + r"\.$",
     '$1 पासून सुरक्षित.'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 वर्षांचे प्रीमियम भरल्यानंतर सुरक्षित. आतापर्यंत भरलेली वर्षे: $2.'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'तुमच्या भांडवली नफ्यात जोडले: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'तुमच्या उत्पन्नात पुन्हा जोडले: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'कर वर्ष $1. जादा कर: नवीन करप्रणालीत $2, जुन्या करप्रणालीत $3.'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'तुम्ही नवे घर $1 महिने किंवा कमी ठेवले, म्हणून नफा अल्पकालीन आहे आणि त्यावर स्लॅब दराने कर लागतो.'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'तुम्ही नवे घर $1 महिन्यांपेक्षा जास्त ठेवले, म्हणून नफा दीर्घकालीन आहे, $2 दराने कर.'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'कलम 86(7) सुटीच्या रकमेवर नवे घर विकलेल्या वर्षाचा दीर्घकालीन भांडवली नफा म्हणून $1 दराने कर लावते.'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'कराचा हिशोब $1 च्या दरांनी; कर वर्ष $2 चे दर या साइटवर नाहीत.'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 पूर्वीच्या कर वर्षासाठी हेच नियम आयकर अधिनियम, $2 मध्ये होते.'),
    (r"^Safe date: " + D + r"$",
     'सुरक्षित तारीख: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'सुरक्षित, यानंतर: $1 वर्षांचे प्रीमियम'),
]
