"""Maithili page mai/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT आ InvIT पेआउट पर कर',
    title='REIT आ InvIT पेआउट कर कैलकुलेटर: करयोग्य, छूट बला हिस्सा आ नव लागत, मैथिलीमे' + " | " + C.SITE_NAME,
    desc='REIT वा InvIT क पेआउटकेँ सूद, लाभांश, भाड़ा आ वापसीमे बाँटू: देखू कथी पर कर अछि, की छूट बला अछि, TDS आ प्रत्येक यूनिटक नव लागत।',
    blurb='REIT वा InvIT क पेआउट बाँटू: करयोग्य हिस्सा, छूट बला हिस्सा, TDS आ प्रत्येक यूनिटक नव लागत।',
    h1='REIT आ InvIT पेआउट: कथी पर कर अछि आ कथी पर नहि',
    lede='REIT वा InvIT अहाँकेँ हिस्सामे पाइ दैत अछि: सूद, लाभांश, भाड़ा आ ऋणक वापसी। प्रत्येक हिस्सा ओएह स्वभाव रखैत अछि जे ट्रस्टमे छल, तेँ किछु पर कर लगैत अछि आ किछु पर नहि। ट्रस्टक स्टेटमेंटसँ हिस्सा भरू आ देखू करयोग्य आ छूट बला रकम, TDS, अतिरिक्त कर आ प्रत्येक यूनिटक नव लागत।',
    small='प्रत्येक हिस्सा ओएह स्वभाव रखैत अछि जे ट्रस्टमे छल (आयकर अधिनियम, 2025 क धारा 223(1))। करयोग्य हिस्सा आन स्रोतसँ आय अछि, अहाँक स्लैब दर पर; अतिरिक्त कर एकरा संग आ बिना सालक करक अंतर अछि, उपकर सहित। निवासीक लेल, 2026-27 क दर पर।' + " " + SHORT,
    secs=[
        ('हिसाब कोना होइत अछि', [
            'पेआउटक प्रत्येक हिस्सा ओएह स्वभाव रखैत अछि जे ट्रस्टमे छल (आयकर अधिनियम, 2025 क धारा 223(1))। ट्रस्टकेँ अपन प्रोजेक्ट कंपनीसँ भेटल सूद, REIT केँ सोझे अपन संपत्तिसँ भेटल भाड़ा, आ धारा 200 क कम दर चुनऽ बला कंपनीक लाभांश अहाँक स्लैब दर पर करयोग्य अछि। बाँकी छूट बला अछि (Schedule V, Sl. 5)।',
            'ऋण वा पूँजीक वापसी पहिने आय नहि थिक: ओ प्रत्येक यूनिटक अहाँक लागतसँ घटैत अछि (धारा 72(4))। जखन यूनिट जारी भेलासँ अखन धरिक वापसी ओकर इश्यू दामसँ आगाँ निकलि जाइत अछि, तँ ऊपरक हिस्सा करयोग्य अछि: धारा 92(2)(k) क निर्दिष्ट रकम A − B − C।',
            'ट्रस्ट निवासीक सूद, भाड़ा आ करयोग्य लाभांश पर {T}% TDS काटैत अछि (धारा 393(1), Table Sl. 4(ii))। अतिरिक्त कर करयोग्य हिस्साक संग आ बिना सालक अहाँक करक अंतर अछि।'.format(**_F),
        ]),
        ('ध्यान राखू', [
            'ट्रस्टक स्टेटमेंट (Form 77) वा अपन AIS क बँटवारा प्रयोग करू; ई पन्ना मात्र ओहि पर नियम लगबैत अछि। जँ जारी भेलासँ अखन धरि प्रत्येक यूनिट पर वापसी नहि बुझल अछि, तँ ट्रस्टसँ पूछू।',
            'जँ जाहि वापसी पर कर नहि लागल से अहाँक लागतसँ बेसी अछि, तँ ई पन्ना शून्य देखबैत अछि; बाँकीक की होइत अछि, ई एतऽ तय नहि अछि। ई पन्ना निवासीक लेल अछि; अनिवासी पर आन दर लगैत अछि।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'एहि सालक पेआउट, अहाँक सभ यूनिट पर',
    'Interest':
        'सूद',
    'From the trust’s statement (Form 77) or your AIS':
        'ट्रस्टक स्टेटमेंट (Form 77) वा अहाँक AIS सँ',
    'Dividend':
        'लाभांश (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'की लाभांश देनिहार कंपनी धारा 200 क कम कर दर चुनने अछि?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'लाभांश करयोग्य अछि वा छूट बला, ई ट्रस्टक स्टेटमेंटमे लिखल रहैत अछि',
    'Rent':
        'भाड़ा',
    'REIT only: rent from property the trust owns directly':
        'मात्र REIT: ट्रस्टक सोझे अपन संपत्तिक भाड़ा',
    'Other income, exempt':
        'आन आय, छूट बला',
    'Income the trust has already paid tax on':
        'ओ आय जाहि पर ट्रस्ट पहिनहि कर भरि चुकल अछि',
    'Repayment of debt or capital':
        'ऋण वा पूँजीक वापसी',
    'Also called return of capital or capital reduction':
        'एकरा पूँजीक वापसी (return of capital) वा पूँजीमे कटौती सेहो कहल जाइत अछि',
    'Your units':
        'अहाँक यूनिट',
    'Number of units':
        'यूनिटक संख्या',
    'Issue price per unit':
        'प्रत्येक यूनिटक इश्यू दाम',
    'The price at which the trust first issued the unit (in the offer document)':
        'ओ दाम जाहि पर ट्रस्ट यूनिट पहिल बेर जारी केलक (ऑफर दस्तावेजमे)',
    'Repaid per unit in earlier years':
        'पछिला सालमे प्रत्येक यूनिट पर वापसी',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'यूनिट जारी भेलासँ अखन धरि प्रत्येक यूनिट पर ऋण वा पूँजीक वापसी, अहाँकेँ वा पहिलुका धारककेँ',
    'Taxed per unit in earlier years':
        'पछिला सालमे प्रत्येक यूनिट पर कर लागल रकम',
    'Specified sum on each unit already taxed in an earlier year':
        'प्रत्येक यूनिटक निर्दिष्ट रकम (specified sum) जाहि पर कोनो पछिला साल कर लागि चुकल',
    'Your cost per unit now':
        'अखन प्रत्येक यूनिटक अहाँक लागत',
    'What you paid, less repayments already taken off it':
        'जे अहाँ देलहुँ, ओहिमे सँ पहिने घटल वापसी घटा कऽ',
    'Your other income':
        'अहाँक आन आय',
    'Other income for the year, after deductions':
        'सालक आन आय, कटौतीक बाद',
    'Salary after the standard deduction, interest and the rest':
        'मानक कटौतीक बादक वेतन, सूद आ बाँकी',
    'Your payout, part by part':
        'अहाँक पेआउट, हिस्सा-हिस्सा',
    'Enter the parts of your payout from the trust’s statement.':
        'ट्रस्टक स्टेटमेंटसँ अपन पेआउटक हिस्सा भरू।',
    'Tax on dividends from companies':
        'कंपनीक लाभांश पर कर',
    'Short-term or long-term gain when you sell':
        'बेचला पर लाभ अल्पकालिक अछि वा दीर्घकालिक',
    'The rules did not load. Reload the page.':
        'नियम लोड नहि भेल। पन्ना फेरसँ खोलू।',
    'The amount can’t be below zero.':
        'रकम शून्यसँ कम नहि भऽ सकैत अछि।',
    'Enter the number of units you hold.':
        'अहाँ लग कतेक यूनिट अछि, से भरू।',
    'Enter the issue price per unit.':
        'प्रत्येक यूनिटक इश्यू दाम भरू।',
    'Dividend, taxable':
        'लाभांश, करयोग्य',
    'Dividend, exempt':
        'लाभांश, छूट बला',
    'Repayment taxed as specified sum':
        'निर्दिष्ट रकम (specified sum) क रूपमे करयोग्य वापसी',
    'Repayment that cuts your cost':
        'वापसी जे अहाँक लागत घटबैत अछि',
    'Taxable in your hands':
        'अहाँक हाथमे करयोग्य',
    'Exempt':
        'छूट बला',
    'TDS by the trust':
        'ट्रस्टक काटल TDS',
    'Extra tax, new regime':
        'अतिरिक्त कर, नव व्यवस्था',
    'Extra tax, old regime':
        'अतिरिक्त कर, पुरान व्यवस्था',
    'Repaid per unit, earlier years and this year (A)':
        'प्रत्येक यूनिट पर वापसी, पछिला साल आ ई साल (A)',
    'Issue price per unit (B)':
        'प्रत्येक यूनिटक इश्यू दाम (B)',
    'Taxed per unit in earlier years (C)':
        'पछिला सालमे प्रत्येक यूनिट पर कर लागल रकम (C)',
    'Specified sum per unit (A − B − C)':
        'प्रत्येक यूनिटक निर्दिष्ट रकम (A − B − C)',
    'Cost per unit, before':
        'प्रत्येक यूनिटक लागत, पहिने',
    'Cost per unit, after':
        'प्रत्येक यूनिटक लागत, बादमे',
    'Tax for the year':
        'सालक कर',
    'Without the payout':
        'पेआउटक बिना',
    'With the payout':
        'पेआउटक संग',
    'Extra tax':
        'अतिरिक्त कर',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'जाहि वापसी पर कर नहि लागल से अहाँक लागतसँ बेसी अछि, तेँ नव लागत शून्य देखाओल गेल अछि। बाँकी रकमक की होइत अछि, ई एहि साइट पर तय नहि अछि।',
    'Enter your cost per unit to see the new cost.':
        'नव लागत देखबाक लेल प्रत्येक यूनिटक अपन लागत भरू।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'लाभांश छूट बला अछि कारण कंपनी धारा 200 नहि चुनलक। एहि पर TDS नहि कटैत अछि।',
    'The dividend is taxed because the company chose section 200.':
        'लाभांश पर कर लगैत अछि कारण कंपनी धारा 200 चुनने अछि।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'प्रत्येक यूनिट पर वापसी अखनो ओकर इश्यू दामक भीतर अछि, तेँ एहि सालक वापसी पर कर नहि लगैत अछि। ओ अहाँक लागतसँ घटैत अछि।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'प्रत्येक यूनिट पर वापसी ओकर इश्यू दामसँ आगाँ निकलि गेल अछि। ओहिसँ ऊपरक हिस्सा आन स्रोतसँ आयक रूपमे करयोग्य अछि (धारा 92(2)(k)); अधिनियमक TDS तालिकामे एकर कोनो पाँती नहि अछि।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'अहाँक हाथमे करयोग्य: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'छूट बला: $1। अहाँक लागत घटैत अछि: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'छूट बला: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'सूद, भाड़ा आ करयोग्य लाभांश पर $1 TDS (धारा 393(1), Table Sl. 4(ii)), निवासीक लेल। एकरा अपन रिटर्नमे क्लेम करू।'),
]
