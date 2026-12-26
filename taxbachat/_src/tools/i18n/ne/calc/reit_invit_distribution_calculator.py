"""Nepali page ne/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT र InvIT भुक्तानीमा कर',
    title='REIT र InvIT भुक्तानी कर क्याल्कुलेटर: करयोग्य, छुट पाउने भाग र नयाँ लागत, नेपालीमा' + " | " + C.SITE_NAME,
    desc='REIT वा InvIT को भुक्तानीलाई ब्याज, लाभांश, भाडा र फिर्तामा बाँड्नुहोस्: केमा कर छ, के छुट पाउने हो, TDS र प्रति युनिट नयाँ लागत हेर्नुहोस्।',
    blurb='REIT वा InvIT को भुक्तानी बाँड्नुहोस्: करयोग्य भाग, छुट पाउने भाग, TDS र प्रति युनिट नयाँ लागत।',
    h1='REIT र InvIT भुक्तानी: केमा कर लाग्छ र केमा लाग्दैन',
    lede='REIT वा InvIT ले तपाईंलाई भागमा पैसा दिन्छ: ब्याज, लाभांश, भाडा र ऋणको फिर्ता। हरेक भागले ट्रस्टमा जुन प्रकृति थियो त्यही राख्छ, त्यसैले केहीमा कर लाग्छ र केहीमा लाग्दैन। ट्रस्टको विवरणबाट भागहरू भर्नुहोस् र करयोग्य र छुट पाउने रकम, TDS, थप कर र प्रति युनिट नयाँ लागत हेर्नुहोस्।',
    small='हरेक भागले ट्रस्टमा जुन प्रकृति थियो त्यही राख्छ (आयकर ऐन, 2025 को धारा 223(1))। करयोग्य भागहरू अन्य स्रोतबाट आय हुन्, तपाईंको स्ल्याब दरमा; थप कर भनेको तिनीहरूसहित र बिना वर्षको करको फरक हो, उपकरसहित। बासिन्दाका लागि, 2026-27 का दरमा।' + " " + SHORT,
    secs=[
        ('हिसाब कसरी हुन्छ', [
            'भुक्तानीको हरेक भागले ट्रस्टमा जुन प्रकृति थियो त्यही राख्छ (आयकर ऐन, 2025 को धारा 223(1))। ट्रस्टले आफ्ना परियोजना कम्पनीबाट पाएको ब्याज, REIT ले सिधै आफ्नै सम्पत्तिबाट पाएको भाडा, र धारा 200 को कम दर रोजेको कम्पनीको लाभांश तपाईंको स्ल्याब दरमा करयोग्य हुन्छन्। बाँकी छुट पाउने हो (Schedule V, Sl. 5)।',
            'ऋण वा पुँजीको फिर्ता सुरुमा आय होइन: त्यो प्रति युनिट तपाईंको लागतबाट घट्छ (धारा 72(4))। युनिट जारी भएदेखिको फिर्ता यसको जारी मूल्य नाघेपछि माथिको भाग करयोग्य हुन्छ: धारा 92(2)(k) को निर्दिष्ट रकम A − B − C।',
            'ट्रस्टले बासिन्दाको ब्याज, भाडा र करयोग्य लाभांशमा {T}% TDS काट्छ (धारा 393(1), Table Sl. 4(ii))। थप कर भनेको करयोग्य भागसहित र बिना वर्षको तपाईंको करको फरक हो।'.format(**_F),
        ]),
        ('यी जाँच्नुहोस्', [
            'ट्रस्टको विवरण (Form 77) वा आफ्नो AIS को बाँडफाँड प्रयोग गर्नुहोस्; यो पृष्ठले त्यसमा नियम मात्र लगाउँछ। जारी भएदेखि प्रति युनिट फिर्ता थाहा छैन भने ट्रस्टलाई सोध्नुहोस्।',
            'कर नलागेको फिर्ता तपाईंको लागतभन्दा बढी भए यो पृष्ठले शून्य देखाउँछ; बाँकीको के हुन्छ यहाँ तय छैन। यो पृष्ठ बासिन्दाका लागि हो; गैरबासिन्दामा अन्य दर लाग्छ।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'यस वर्षका भुक्तानी, तपाईंका सबै युनिटमा',
    'Interest':
        'ब्याज',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रस्टको विवरण (Form 77) वा तपाईंको AIS बाट',
    'Dividend':
        'लाभांश (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'के लाभांश दिने कम्पनीले धारा 200 को कम कर दर रोजेको छ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'लाभांश करयोग्य हो वा छुट पाउने, यो ट्रस्टको विवरणमा लेखिएको हुन्छ',
    'Rent':
        'भाडा',
    'REIT only: rent from property the trust owns directly':
        'REIT मात्र: ट्रस्टको सिधै आफ्नै सम्पत्तिको भाडा',
    'Other income, exempt':
        'अन्य आय, छुट पाउने',
    'Income the trust has already paid tax on':
        'त्यो आय जसमा ट्रस्टले पहिल्यै कर तिरिसकेको छ',
    'Repayment of debt or capital':
        'ऋण वा पुँजीको फिर्ता',
    'Also called return of capital or capital reduction':
        'यसलाई पुँजी फिर्ता (return of capital) वा पुँजी घटाइ पनि भनिन्छ',
    'Your units':
        'तपाईंका युनिट',
    'Number of units':
        'युनिटको संख्या',
    'Issue price per unit':
        'प्रति युनिट जारी मूल्य',
    'The price at which the trust first issued the unit (in the offer document)':
        'जुन मूल्यमा ट्रस्टले युनिट पहिलो पटक जारी गर्\u200dयो (प्रस्ताव कागजातमा)',
    'Repaid per unit in earlier years':
        'अघिल्ला वर्षहरूमा प्रति युनिट फिर्ता',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'युनिट जारी भएदेखि प्रत्येक युनिटमा ऋण वा पुँजीको फिर्ता, तपाईंलाई वा अघिल्ला धारकलाई',
    'Taxed per unit in earlier years':
        'अघिल्ला वर्षहरूमा प्रति युनिट कर लागेको रकम',
    'Specified sum on each unit already taxed in an earlier year':
        'प्रत्येक युनिटको निर्दिष्ट रकम (specified sum) जसमा अघिल्लो वर्ष कर लागिसकेको',
    'Your cost per unit now':
        'अहिले प्रति युनिट तपाईंको लागत',
    'What you paid, less repayments already taken off it':
        'तपाईंले तिरेको, पहिल्यै घटेको फिर्ता घटाएर',
    'Your other income':
        'तपाईंको अन्य आय',
    'Other income for the year, after deductions':
        'वर्षको अन्य आय, कट्टीपछि',
    'Salary after the standard deduction, interest and the rest':
        'मानक कट्टीपछिको तलब, ब्याज र बाँकी',
    'Your payout, part by part':
        'तपाईंको भुक्तानी, भाग-भाग गरेर',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रस्टको विवरणबाट आफ्नो भुक्तानीका भागहरू भर्नुहोस्।',
    'Tax on dividends from companies':
        'कम्पनीको लाभांशमा कर',
    'Short-term or long-term gain when you sell':
        'बेच्दा नाफा अल्पकालीन हो वा दीर्घकालीन',
    'The rules did not load. Reload the page.':
        'नियमहरू लोड भएनन्। पृष्ठ फेरि खोल्नुहोस्।',
    'The amount can’t be below zero.':
        'रकम शून्यभन्दा कम हुन सक्दैन।',
    'Enter the number of units you hold.':
        'तपाईंसँग कति युनिट छन्, भर्नुहोस्।',
    'Enter the issue price per unit.':
        'प्रति युनिट जारी मूल्य भर्नुहोस्।',
    'Dividend, taxable':
        'लाभांश, करयोग्य',
    'Dividend, exempt':
        'लाभांश, छुट पाउने',
    'Repayment taxed as specified sum':
        'निर्दिष्ट रकम (specified sum) का रूपमा करयोग्य फिर्ता',
    'Repayment that cuts your cost':
        'तपाईंको लागत घटाउने फिर्ता',
    'Taxable in your hands':
        'तपाईंको हातमा करयोग्य',
    'Exempt':
        'छुट पाउने',
    'TDS by the trust':
        'ट्रस्टले काटेको TDS',
    'Extra tax, new regime':
        'थप कर, नयाँ व्यवस्था',
    'Extra tax, old regime':
        'थप कर, पुरानो व्यवस्था',
    'Repaid per unit, earlier years and this year (A)':
        'प्रति युनिट फिर्ता, अघिल्ला वर्ष र यो वर्ष (A)',
    'Issue price per unit (B)':
        'प्रति युनिट जारी मूल्य (B)',
    'Taxed per unit in earlier years (C)':
        'अघिल्ला वर्षहरूमा प्रति युनिट कर लागेको रकम (C)',
    'Specified sum per unit (A − B − C)':
        'प्रति युनिट निर्दिष्ट रकम (A − B − C)',
    'Cost per unit, before':
        'प्रति युनिट लागत, पहिले',
    'Cost per unit, after':
        'प्रति युनिट लागत, पछि',
    'Tax for the year':
        'वर्षको कर',
    'Without the payout':
        'भुक्तानीबिना',
    'With the payout':
        'भुक्तानीसहित',
    'Extra tax':
        'थप कर',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'कर नलागेको फिर्ता तपाईंको लागतभन्दा बढी छ, त्यसैले नयाँ लागत शून्य देखाइएको छ। बाँकीको के हुन्छ, यो यस साइटमा तय भएको छैन।',
    'Enter your cost per unit to see the new cost.':
        'नयाँ लागत हेर्न प्रति युनिट आफ्नो लागत भर्नुहोस्।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'कम्पनीले धारा 200 नरोजेकाले लाभांश छुट पाउने हो। यसमा TDS काटिँदैन।',
    'The dividend is taxed because the company chose section 200.':
        'कम्पनीले धारा 200 रोजेकाले लाभांशमा कर लाग्छ।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'प्रत्येक युनिटमा फिर्ता अझै यसको जारी मूल्यभित्र छ, त्यसैले यस वर्षको फिर्तामा कर लाग्दैन। बरु त्यो तपाईंको लागतबाट घट्छ।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'प्रत्येक युनिटमा फिर्ता यसको जारी मूल्य नाघिसकेको छ। त्यसभन्दा माथिको भाग अन्य स्रोतबाट आयका रूपमा करयोग्य छ (धारा 92(2)(k)); ऐनको TDS तालिकामा यसको कुनै पङ्क्ति छैन।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'तपाईंको हातमा करयोग्य: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'छुट पाउने: $1। तपाईंको लागत घट्छ: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'छुट पाउने: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ब्याज, भाडा र करयोग्य लाभांशमा $1 TDS (धारा 393(1), Table Sl. 4(ii)), बासिन्दाका लागि। यसलाई आफ्नो रिटर्नमा दाबी गर्नुहोस्।'),
]
