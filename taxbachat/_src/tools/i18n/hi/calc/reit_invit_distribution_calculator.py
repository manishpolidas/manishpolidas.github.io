"""Hindi page hi/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT और InvIT पेआउट पर कर',
    title='REIT और InvIT पेआउट टैक्स कैलकुलेटर: कर योग्य, छूट वाला हिस्सा और नई लागत, हिन्दी में' + " | " + C.SITE_NAME,
    desc='REIT या InvIT की पेआउट को ब्याज, डिविडेंड, किराये और वापसी में बाँटें: देखें किस पर कर है, क्या छूट वाला है, TDS और हर यूनिट की नई लागत।',
    blurb='REIT या InvIT की पेआउट बाँटें: कर योग्य हिस्सा, छूट वाला हिस्सा, TDS और हर यूनिट की नई लागत।',
    h1='REIT और InvIT पेआउट: किस पर कर है और किस पर नहीं',
    lede='REIT या InvIT आपको हिस्सों में पैसा देता है: ब्याज, डिविडेंड, किराया और क़र्ज़ की वापसी। हर हिस्सा वही स्वभाव रखता है जो ट्रस्ट में था, इसलिए कुछ पर कर लगता है और कुछ पर नहीं। ट्रस्ट के स्टेटमेंट से हिस्से डालें और देखें कर योग्य और छूट वाली रकम, TDS, अतिरिक्त कर और हर यूनिट की नई लागत।',
    small='हर हिस्सा वही स्वभाव रखता है जो ट्रस्ट में था (आयकर अधिनियम, 2025 की धारा 223(1))। कर योग्य हिस्से अन्य स्रोतों से आय हैं, आपकी स्लैब दर पर; अतिरिक्त कर साल के आपके कर का अंतर है, इनके साथ और बिना, सेस समेत। निवासी के लिए, 2026-27 की दरों पर।' + " " + SHORT,
    secs=[
        ('हिसाब कैसे होता है', [
            'पेआउट का हर हिस्सा वही स्वभाव रखता है जो ट्रस्ट में था (आयकर अधिनियम, 2025 की धारा 223(1))। ट्रस्ट को अपनी प्रोजेक्ट कंपनियों से मिला ब्याज, REIT को सीधे अपनी संपत्ति से मिला किराया, और धारा 200 की कम कर दर चुनने वाली कंपनी का डिविडेंड, आपकी स्लैब दर पर कर योग्य हैं। बाक़ी छूट वाला है (Schedule V, Sl. 5)।',
            'क़र्ज़ या पूँजी की वापसी पहले आय नहीं है: वह हर यूनिट की आपकी लागत से घटती है (धारा 72(4))। जब यूनिट जारी होने से अब तक की वापसी उसके इश्यू दाम से आगे निकल जाती है, तो ऊपर का हिस्सा कर योग्य है: धारा 92(2)(k) की निर्दिष्ट रकम A − B − C।',
            'ट्रस्ट निवासी के ब्याज, किराये और कर योग्य डिविडेंड पर {T}% TDS काटता है (धारा 393(1), Table Sl. 4(ii))। अतिरिक्त कर साल के आपके कर का अंतर है, कर योग्य हिस्सों के साथ और बिना।'.format(**_F),
        ]),
        ('ध्यान रखें', [
            'ट्रस्ट के स्टेटमेंट (Form 77) या अपने AIS का बँटवारा इस्तेमाल करें; यह पेज सिर्फ़ उस पर नियम लगाता है। अगर जारी होने से अब तक हर यूनिट पर हुई वापसी नहीं पता, तो ट्रस्ट से पूछें।',
            'अगर जिस वापसी पर कर नहीं लगा वह आपकी लागत से ज़्यादा है, तो यह पेज शून्य दिखाता है; बाक़ी का क्या होता है, यह यहाँ तय नहीं है। यह पेज निवासियों के लिए है; अनिवासी पर दूसरी दरें लगती हैं।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'इस साल की पेआउट, आपकी सभी यूनिट पर',
    'Interest':
        'ब्याज',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रस्ट के स्टेटमेंट (Form 77) या आपके AIS से',
    'Dividend':
        'डिविडेंड',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'क्या डिविडेंड देने वाली कंपनी ने धारा 200 की कम कर दर चुनी है?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'ट्रस्ट के स्टेटमेंट में लिखा होता है कि डिविडेंड कर योग्य है या छूट वाला',
    'Rent':
        'किराया',
    'REIT only: rent from property the trust owns directly':
        'सिर्फ़ REIT: ट्रस्ट की सीधे अपनी संपत्ति का किराया',
    'Other income, exempt':
        'दूसरी आय, छूट वाली',
    'Income the trust has already paid tax on':
        'वह आय जिस पर ट्रस्ट पहले ही कर भर चुका है',
    'Repayment of debt or capital':
        'क़र्ज़ या पूँजी की वापसी',
    'Also called return of capital or capital reduction':
        'इसे पूँजी की वापसी (return of capital) या पूँजी में कटौती भी कहते हैं',
    'Your units':
        'आपकी यूनिट',
    'Number of units':
        'यूनिट की संख्या',
    'Issue price per unit':
        'हर यूनिट का इश्यू दाम',
    'The price at which the trust first issued the unit (in the offer document)':
        'वह दाम जिस पर ट्रस्ट ने यूनिट पहली बार जारी की (ऑफ़र दस्तावेज़ में)',
    'Repaid per unit in earlier years':
        'पिछले सालों में हर यूनिट पर लौटाई रकम',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'यूनिट जारी होने से अब तक हर यूनिट पर क़र्ज़ या पूँजी की वापसी, आपको या पहले के धारकों को',
    'Taxed per unit in earlier years':
        'पिछले सालों में हर यूनिट पर कर लगी रकम',
    'Specified sum on each unit already taxed in an earlier year':
        'हर यूनिट की निर्दिष्ट रकम (specified sum) जिस पर किसी पिछले साल कर लग चुका',
    'Your cost per unit now':
        'अभी हर यूनिट की आपकी लागत',
    'What you paid, less repayments already taken off it':
        'जो आपने दिया, उसमें से पहले घट चुकी वापसी घटाकर',
    'Your other income':
        'आपकी दूसरी आय',
    'Other income for the year, after deductions':
        'साल की दूसरी आय, कटौतियों के बाद',
    'Salary after the standard deduction, interest and the rest':
        'मानक कटौती के बाद का वेतन, ब्याज और बाक़ी',
    'Your payout, part by part':
        'आपकी पेआउट, हिस्सा-दर-हिस्सा',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रस्ट के स्टेटमेंट से अपनी पेआउट के हिस्से डालें।',
    'Tax on dividends from companies':
        'कंपनियों के डिविडेंड पर कर',
    'Short-term or long-term gain when you sell':
        'बेचने पर लाभ अल्पकालिक है या दीर्घकालिक',
    'The rules did not load. Reload the page.':
        'नियम लोड नहीं हुए। पेज दोबारा खोलें।',
    'The amount can’t be below zero.':
        'रकम शून्य से कम नहीं हो सकती।',
    'Enter the number of units you hold.':
        'आपके पास कितनी यूनिट हैं, वह डालें।',
    'Enter the issue price per unit.':
        'हर यूनिट का इश्यू दाम डालें।',
    'Dividend, taxable':
        'डिविडेंड, कर योग्य',
    'Dividend, exempt':
        'डिविडेंड, छूट वाला',
    'Repayment taxed as specified sum':
        'निर्दिष्ट रकम (specified sum) के रूप में कर लगी वापसी',
    'Repayment that cuts your cost':
        'वापसी जो आपकी लागत घटाती है',
    'Taxable in your hands':
        'आपके हाथ में कर योग्य',
    'Exempt':
        'छूट वाला',
    'TDS by the trust':
        'ट्रस्ट का काटा TDS',
    'Extra tax, new regime':
        'अतिरिक्त कर, नई व्यवस्था',
    'Extra tax, old regime':
        'अतिरिक्त कर, पुरानी व्यवस्था',
    'Repaid per unit, earlier years and this year (A)':
        'हर यूनिट पर लौटाई रकम, पिछले साल और यह साल (A)',
    'Issue price per unit (B)':
        'हर यूनिट का इश्यू दाम (B)',
    'Taxed per unit in earlier years (C)':
        'पिछले सालों में हर यूनिट पर कर लगी रकम (C)',
    'Specified sum per unit (A − B − C)':
        'हर यूनिट की निर्दिष्ट रकम (A − B − C)',
    'Cost per unit, before':
        'हर यूनिट की लागत, पहले',
    'Cost per unit, after':
        'हर यूनिट की लागत, बाद में',
    'Tax for the year':
        'साल का कर',
    'Without the payout':
        'पेआउट के बिना',
    'With the payout':
        'पेआउट के साथ',
    'Extra tax':
        'अतिरिक्त कर',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'जिस वापसी पर कर नहीं लगा वह आपकी लागत से ज़्यादा है, इसलिए नई लागत शून्य दिखाई गई है। बाक़ी रकम का क्या होता है, यह इस साइट पर तय नहीं है।',
    'Enter your cost per unit to see the new cost.':
        'नई लागत देखने के लिए हर यूनिट की अपनी लागत डालें।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'डिविडेंड छूट वाला है क्योंकि कंपनी ने धारा 200 नहीं चुनी। इस पर TDS नहीं कटता।',
    'The dividend is taxed because the company chose section 200.':
        'डिविडेंड पर कर लगता है क्योंकि कंपनी ने धारा 200 चुनी है।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'हर यूनिट पर वापसी अभी उसके इश्यू दाम के भीतर है, इसलिए इस साल की वापसी पर कर नहीं लगता। वह आपकी लागत से घटती है।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'हर यूनिट पर वापसी उसके इश्यू दाम से आगे निकल गई है। उससे ऊपर का हिस्सा अन्य स्रोतों से आय के रूप में कर योग्य है (धारा 92(2)(k)); अधिनियम की TDS तालिका में इसकी कोई पंक्ति नहीं है।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'आपके हाथ में कर योग्य: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'छूट वाला: $1। आपकी लागत घटती है: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'छूट वाला: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ब्याज, किराये और कर योग्य डिविडेंड पर $1 TDS (धारा 393(1), Table Sl. 4(ii)), निवासी के लिए। इसे अपने रिटर्न में क्लेम करें।'),
]
