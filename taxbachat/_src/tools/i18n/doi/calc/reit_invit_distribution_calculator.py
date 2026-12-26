"""Dogri page doi/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT ते InvIT पेआउट पर टैक्स',
    title='REIT ते InvIT पेआउट टैक्स कैलकुलेटर: टैक्स जोग, छूट आह्\u200cला हिस्सा ते नमीं लागत, डोगरी च' + " | " + C.SITE_NAME,
    desc='REIT जां InvIT दे पेआउट गी ब्याज, लाभांश, कराए ते वापसी च बंडो: दिक्खो कुस पर टैक्स ऐ, केह् छूट आह्\u200cला ऐ, TDS ते हर यूनिट दी नमीं लागत।',
    blurb='REIT जां InvIT दा पेआउट बंडो: टैक्स जोग हिस्सा, छूट आह्\u200cला हिस्सा, TDS ते हर यूनिट दी नमीं लागत।',
    h1='REIT ते InvIT पेआउट: कुस पर टैक्स ऐ ते कुस पर नेईं',
    lede='REIT जां InvIT तुसेंगी हिस्सें च पैसा दिंदा ऐ: ब्याज, लाभांश, कराया ते कर्जे दी वापसी। हर हिस्सा उऐ सभाऽ रखदा ऐ जेह्\u200cड़ा ट्रस्ट च हा, इस करी किश पर टैक्स लगदा ऐ ते किश पर नेईं। ट्रस्ट दे स्टेटमेंट थमां हिस्से भरो ते दिक्खो टैक्स जोग ते छूट आह्\u200cली रकम, TDS, अतिरिक्त टैक्स ते हर यूनिट दी नमीं लागत।',
    small='हर हिस्सा उऐ सभाऽ रखदा ऐ जेह्\u200cड़ा ट्रस्ट च हा (आमदनी टैक्स एक्ट, 2025 दी धारा 223(1))। टैक्स जोग हिस्से होर स्रोतें थमां आमदनी न, तुंदी स्लैब दर पर; अतिरिक्त टैक्स इंदे कन्नै ते बगैर साल दे टैक्स दा फर्क ऐ, उपकर समेत। निवासी आस्तै, 2026-27 दियें दरें पर।' + " " + SHORT,
    secs=[
        ('हिसाब कियां होंदा ऐ', [
            'पेआउट दा हर हिस्सा उऐ सभाऽ रखदा ऐ जेह्\u200cड़ा ट्रस्ट च हा (आमदनी टैक्स एक्ट, 2025 दी धारा 223(1))। ट्रस्ट गी अपनी प्रोजेक्ट कंपनियें थमां मिले दा ब्याज, REIT गी सिद्धी अपनी जायदाद थमां मिले दा कराया, ते धारा 200 दी घट्ट दर चुनने आह्\u200cली कंपनी दा लाभांश तुंदी स्लैब दर पर टैक्स जोग न। बाकी छूट आह्\u200cला ऐ (Schedule V, Sl. 5)।',
            'कर्जे जां पूंजी दी वापसी शुरू च आमदनी नेईं: ओह् हर यूनिट दी तुंदी लागत चा घटदी ऐ (धारा 72(4))। जिसलै यूनिट जारी होने थमां हून तगर दी वापसी उसदे इश्यू दाम थमां अग्गें निकली जंदी ऐ, तां उप्पर दा हिस्सा टैक्स जोग ऐ: धारा 92(2)(k) दी निर्दिष्ट रकम A − B − C।',
            'ट्रस्ट निवासी दे ब्याज, कराए ते टैक्स जोग लाभांश पर {T}% TDS कटदा ऐ (धारा 393(1), Table Sl. 4(ii))। अतिरिक्त टैक्स टैक्स जोग हिस्सें दे कन्नै ते बगैर साल दे तुंदे टैक्स दा फर्क ऐ।'.format(**_F),
        ]),
        ('ध्यान रक्खो', [
            'ट्रस्ट दे स्टेटमेंट (Form 77) जां अपने AIS दी बंड बरतो; एह् पन्ना सिर्फ उस पर नियम लांदा ऐ। जेकर जारी होने थमां हून तगर हर यूनिट पर वापसी पता नेईं, तां ट्रस्ट कोला पुच्छो।',
            'जेकर जिस वापसी पर टैक्स नेईं लग्गा ओह् तुंदी लागत थमां मती ऐ, तां एह् पन्ना सिफर दसदा ऐ; बाकी दा केह् होंदा ऐ एह् इत्थै तैह् नेईं। एह् पन्ना निवासियें आस्तै ऐ; गैर-निवासी पर होर दरां लगदियां न।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'इस साल दे पेआउट, तुंदियें सारियें यूनिटें पर',
    'Interest':
        'ब्याज',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रस्ट दे स्टेटमेंट (Form 77) जां तुंदे AIS थमां',
    'Dividend':
        'लाभांश (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'क्या लाभांश देने आह्\u200cली कंपनी ने धारा 200 दी घट्ट टैक्स दर चुनी ऐ?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'लाभांश टैक्स जोग ऐ जां छूट आह्\u200cला, एह् ट्रस्ट दे स्टेटमेंट च लिखे दा होंदा ऐ',
    'Rent':
        'कराया',
    'REIT only: rent from property the trust owns directly':
        'सिर्फ REIT: ट्रस्ट दी सिद्धी अपनी जायदाद दा कराया',
    'Other income, exempt':
        'होर आमदनी, छूट आह्\u200cली',
    'Income the trust has already paid tax on':
        'ओह् आमदनी जिस पर ट्रस्ट पैह्लें गै टैक्स भरी चुके दा ऐ',
    'Repayment of debt or capital':
        'कर्जे जां पूंजी दी वापसी',
    'Also called return of capital or capital reduction':
        'इसगी पूंजी दी वापसी (return of capital) जां पूंजी च कटौती बी आखदे न',
    'Your units':
        'तुंदियां यूनिटां',
    'Number of units':
        'यूनिटें दी गिनतरी',
    'Issue price per unit':
        'हर यूनिट दा इश्यू दाम',
    'The price at which the trust first issued the unit (in the offer document)':
        'ओह् दाम जिस पर ट्रस्ट ने यूनिट पैह्ली बारी जारी कीती (ऑफर दस्तावेज च)',
    'Repaid per unit in earlier years':
        'पिछले सालें च हर यूनिट पर वापसी',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'यूनिट जारी होने थमां हून तगर हर यूनिट पर कर्जे जां पूंजी दी वापसी, तुसेंगी जां पैह्ले धारकें गी',
    'Taxed per unit in earlier years':
        'पिछले सालें च हर यूनिट पर टैक्स लग्गी दी रकम',
    'Specified sum on each unit already taxed in an earlier year':
        'हर यूनिट दी निर्दिष्ट रकम (specified sum) जिस पर कुसै पिछले साल टैक्स लग्गी चुके दा',
    'Your cost per unit now':
        'हून हर यूनिट दी तुंदी लागत',
    'What you paid, less repayments already taken off it':
        'जो तुसें दित्ता, उसदे चा पैह्लें घटी दी वापसी घटाइयै',
    'Your other income':
        'तुंदी होर आमदनी',
    'Other income for the year, after deductions':
        'साल दी होर आमदनी, कटौतियें दे बाद',
    'Salary after the standard deduction, interest and the rest':
        'स्टैंडर्ड डिडक्शन दे बाद दी तनखाह्, ब्याज ते बाकी',
    'Your payout, part by part':
        'तुंदा पेआउट, हिस्सा-हिस्सा',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रस्ट दे स्टेटमेंट थमां अपने पेआउट दे हिस्से भरो।',
    'Tax on dividends from companies':
        'कंपनियें दे लाभांश पर टैक्स',
    'Short-term or long-term gain when you sell':
        'बेचने पर मुनाफा थोढ़े चिरे दा ऐ जां लम्मे चिरे दा',
    'The rules did not load. Reload the page.':
        'नियम लोड नेईं होए। पन्ना फ्ही खोह्\u200cलो।',
    'The amount can’t be below zero.':
        'रकम सिफर थमां घट्ट नेईं होई सकदी।',
    'Enter the number of units you hold.':
        'तुंदे कोल किन्नियां यूनिटां न, भरो।',
    'Enter the issue price per unit.':
        'हर यूनिट दा इश्यू दाम भरो।',
    'Dividend, taxable':
        'लाभांश, टैक्स जोग',
    'Dividend, exempt':
        'लाभांश, छूट आह्\u200cला',
    'Repayment taxed as specified sum':
        'निर्दिष्ट रकम (specified sum) दे रूपै च टैक्स जोग वापसी',
    'Repayment that cuts your cost':
        'वापसी जेह्\u200cड़ी तुंदी लागत घटांदी ऐ',
    'Taxable in your hands':
        'तुंदे हत्थै च टैक्स जोग',
    'Exempt':
        'छूट आह्\u200cला',
    'TDS by the trust':
        'ट्रस्ट दा कट्टे दा TDS',
    'Extra tax, new regime':
        'अतिरिक्त टैक्स, नमीं व्यवस्था',
    'Extra tax, old regime':
        'अतिरिक्त टैक्स, परानी व्यवस्था',
    'Repaid per unit, earlier years and this year (A)':
        'हर यूनिट पर वापसी, पिछले साल ते एह् साल (A)',
    'Issue price per unit (B)':
        'हर यूनिट दा इश्यू दाम (B)',
    'Taxed per unit in earlier years (C)':
        'पिछले सालें च हर यूनिट पर टैक्स लग्गी दी रकम (C)',
    'Specified sum per unit (A − B − C)':
        'हर यूनिट दी निर्दिष्ट रकम (A − B − C)',
    'Cost per unit, before':
        'हर यूनिट दी लागत, पैह्लें',
    'Cost per unit, after':
        'हर यूनिट दी लागत, बाद च',
    'Tax for the year':
        'साल दा टैक्स',
    'Without the payout':
        'पेआउट दे बगैर',
    'With the payout':
        'पेआउट दे कन्नै',
    'Extra tax':
        'अतिरिक्त टैक्स',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'जिस वापसी पर टैक्स नेईं लग्गा ओह् तुंदी लागत थमां मती ऐ, इस करी नमीं लागत सिफर दस्सी गेदी ऐ। बाकी रकम दा केह् होंदा ऐ, एह् इस साइट पर तैह् नेईं ऐ।',
    'Enter your cost per unit to see the new cost.':
        'नमीं लागत दिक्खने आस्तै हर यूनिट दी अपनी लागत भरो।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'लाभांश छूट आह्\u200cला ऐ कीजे कंपनी ने धारा 200 नेईं चुनी। इस पर TDS नेईं कटोंदा।',
    'The dividend is taxed because the company chose section 200.':
        'लाभांश पर टैक्स लगदा ऐ कीजे कंपनी ने धारा 200 चुनी दी ऐ।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'हर यूनिट पर वापसी अजें उसदे इश्यू दाम दे अंदर ऐ, इस करी इस साल दी वापसी पर टैक्स नेईं लगदा। ओह् तुंदी लागत चा घटदी ऐ।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'हर यूनिट पर वापसी उसदे इश्यू दाम थमां अग्गें निकली गेई ऐ। उसदे उप्पर दा हिस्सा होर स्रोतें थमां आमदनी दे रूपै च टैक्स जोग ऐ (धारा 92(2)(k)); एक्ट दी TDS तालिका च इसदी कोई पंगत नेईं।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'तुंदे हत्थै च टैक्स जोग: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'छूट आह्\u200cला: $1। तुंदी लागत घटदी ऐ: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'छूट आह्\u200cला: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'ब्याज, कराए ते टैक्स जोग लाभांश पर $1 TDS (धारा 393(1), Table Sl. 4(ii)), निवासी आस्तै। इसगी अपनी रिटर्न च क्लेम करो।'),
]
