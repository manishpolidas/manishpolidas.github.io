"""Sanskrit page sa/reit-invit-distribution-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='REIT InvIT वितरणे करः',
    title='REIT InvIT वितरण-कर-गणकम्: करयोग्यः, करमुक्तः भागः नूतनः व्ययः च, संस्कृते' + " | " + C.SITE_NAME,
    desc='REIT अथवा InvIT वितरणं व्याज-लाभांश-भाटक-प्रत्यर्पणेषु विभजतु: कस्मिन् करः, किं करमुक्तम्, TDS, प्रत्येककं नूतनः व्ययः च पश्यतु।',
    blurb='REIT अथवा InvIT वितरणं विभजतु: करयोग्यः भागः, करमुक्तः भागः, TDS, प्रत्येककं नूतनः व्ययः च।',
    h1='REIT InvIT वितरणम्: कस्मिन् करः कस्मिन् न',
    lede='REIT अथवा InvIT भवते भागशः धनं ददाति: व्याजः, लाभांशः, भाटकम्, ऋणप्रत्यर्पणं च। प्रत्येकः भागः न्यासे यः स्वभावः आसीत् तमेव धारयति, अतः केषुचित् करः भवति केषुचित् न। न्यासस्य विवरणात् भागान् पूरयतु, करयोग्यां करमुक्तां च राशिं, TDS, अतिरिक्तं करं, प्रत्येककं नूतनं व्ययं च पश्यतु।',
    small='प्रत्येकः भागः न्यासे यः स्वभावः आसीत् तमेव धारयति (आयकर-अधिनियमः, 2025, धारा 223(1))। करयोग्याः भागाः अन्यस्रोतोभ्यः आयः, भवतः स्लैब-दरेण; अतिरिक्तः करः तैः सह विना च वर्षस्य करस्य अन्तरम्, उपकरेण सह। निवासिनः कृते, 2026-27 दरैः।' + " " + SHORT,
    secs=[
        ('गणना कथं भवति', [
            'वितरणस्य प्रत्येकः भागः न्यासे यः स्वभावः आसीत् तमेव धारयति (आयकर-अधिनियमः, 2025, धारा 223(1))। न्यासेन स्वप्रकल्पकम्पनीभ्यः प्राप्तः व्याजः, REIT द्वारा साक्षात् स्वसम्पत्तेः प्राप्तं भाटकम्, धारा 200 इत्यस्याः न्यूनदरं वृतवत्याः कम्पन्याः लाभांशः च भवतः स्लैब-दरेण करयोग्याः। अवशिष्टं करमुक्तम् (Schedule V, Sl. 5)।',
            'ऋणस्य मूलधनस्य वा प्रत्यर्पणं प्रथमं आयः नास्ति: तत् प्रत्येककं भवतः व्ययात् न्यूनीभवति (धारा 72(4))। निर्गमात् आरभ्य एककस्य प्रत्यर्पणानि तस्य निर्गममूल्यम् अतिक्रामन्ति चेत्, उपरितनः भागः करयोग्यः: धारा 92(2)(k) इत्यस्याः निर्दिष्टराशिः A − B − C।',
            'न्यासः निवासिनः व्याजे, भाटके करयोग्ये लाभांशे च {T}% TDS कर्तयति (धारा 393(1), Table Sl. 4(ii))। अतिरिक्तः करः करयोग्यैः भागैः सह विना च वर्षस्य भवतः करस्य अन्तरम्।'.format(**_F),
        ]),
        ('एतत् परीक्षताम्', [
            'न्यासस्य विवरणस्य (Form 77) भवतः AIS स्य वा विभाजनं प्रयुङ्क्ताम्; इदं पृष्ठं केवलं तस्मिन् नियमान् योजयति। निर्गमात् आरभ्य प्रत्येककं प्रत्यर्पणानि न ज्ञातानि चेत् न्यासं पृच्छतु।',
            'यस्मिन् प्रत्यर्पणे करः न आरोपितः तत् भवतः व्ययात् अधिकं चेत् इदं पृष्ठं शून्यं दर्शयति; अवशिष्टस्य किं भवति इति अत्र न निर्णीतम्। इदं पृष्ठं निवासिनां कृते; अनिवासिनः कृते अन्ये दराः।',
        ]),
    ])

W = {}

E = {
    'This year’s payouts, for all your units':
        'अस्य वर्षस्य वितरणानि, भवतः सर्वेषु एककेषु',
    'Interest':
        'व्याजः',
    'From the trust’s statement (Form 77) or your AIS':
        'न्यासस्य विवरणात् (Form 77) भवतः AIS तः वा',
    'Dividend':
        'लाभांशः (dividend)',
    'Did the company paying the dividend choose the lower tax rate of section 200?':
        'लाभांशं ददती कम्पनी किं धारा 200 इत्यस्याः न्यूनकरदरं वृतवती?',
    'The trust’s statement says whether the dividend is taxable or exempt':
        'लाभांशः करयोग्यः अथवा करमुक्तः इति न्यासस्य विवरणे लिखितं भवति',
    'Rent':
        'भाटकम्',
    'REIT only: rent from property the trust owns directly':
        'केवलं REIT: न्यासस्य साक्षात् स्वसम्पत्तेः भाटकम्',
    'Other income, exempt':
        'अन्यः आयः, करमुक्तः',
    'Income the trust has already paid tax on':
        'यस्मिन् आये न्यासः पूर्वमेव करं दत्तवान्',
    'Repayment of debt or capital':
        'ऋणस्य मूलधनस्य वा प्रत्यर्पणम्',
    'Also called return of capital or capital reduction':
        'एतत् मूलधनप्रत्यर्पणम् (return of capital) मूलधनह्रासः इति अपि उच्यते',
    'Your units':
        'भवतः एककानि',
    'Number of units':
        'एककानां सङ्ख्या',
    'Issue price per unit':
        'प्रत्येककम् निर्गममूल्यम्',
    'The price at which the trust first issued the unit (in the offer document)':
        'येन मूल्येन न्यासः एककं प्रथमवारं निर्गतवान् (प्रस्तावपत्रे)',
    'Repaid per unit in earlier years':
        'पूर्ववर्षेषु प्रत्येककं प्रत्यर्पितम्',
    'Repayments of debt or capital on each unit since it was issued, to you or earlier holders':
        'एककस्य निर्गमात् आरभ्य प्रत्येककं ऋणस्य मूलधनस्य वा प्रत्यर्पणम्, भवते पूर्वधारकेभ्यः वा',
    'Taxed per unit in earlier years':
        'पूर्ववर्षेषु प्रत्येककं करयुक्ता राशिः',
    'Specified sum on each unit already taxed in an earlier year':
        'प्रत्येककस्य निर्दिष्टराशिः (specified sum) यस्यां पूर्ववर्षे करः आरोपितः',
    'Your cost per unit now':
        'इदानीं प्रत्येककं भवतः व्ययः',
    'What you paid, less repayments already taken off it':
        'भवता दत्तम्, पूर्वं न्यूनीकृतानि प्रत्यर्पणानि विहाय',
    'Your other income':
        'भवतः अन्यः आयः',
    'Other income for the year, after deductions':
        'वर्षस्य अन्यः आयः, कटौतीनां अनन्तरम्',
    'Salary after the standard deduction, interest and the rest':
        'मानककटौत्याः अनन्तरं वेतनम्, व्याजः अन्यत् च',
    'Your payout, part by part':
        'भवतः वितरणम्, भागशः',
    'Enter the parts of your payout from the trust’s statement.':
        'न्यासस्य विवरणात् भवतः वितरणस्य भागान् पूरयतु।',
    'Tax on dividends from companies':
        'कम्पनीनां लाभांशे करः',
    'Short-term or long-term gain when you sell':
        'विक्रये लाभः अल्पकालिकः दीर्घकालिकः वा',
    'The rules did not load. Reload the page.':
        'नियमाः न आगताः। पृष्ठं पुनः उद्घाटयतु।',
    'The amount can’t be below zero.':
        'राशिः शून्यात् न्यूनः भवितुं न अर्हति।',
    'Enter the number of units you hold.':
        'भवतः समीपे कति एककानि सन्ति इति पूरयतु।',
    'Enter the issue price per unit.':
        'प्रत्येककम् निर्गममूल्यं पूरयतु।',
    'Dividend, taxable':
        'लाभांशः, करयोग्यः',
    'Dividend, exempt':
        'लाभांशः, करमुक्तः',
    'Repayment taxed as specified sum':
        'निर्दिष्टराशिरूपेण (specified sum) करयोग्यं प्रत्यर्पणम्',
    'Repayment that cuts your cost':
        'भवतः व्ययं न्यूनीकुर्वत् प्रत्यर्पणम्',
    'Taxable in your hands':
        'भवतः हस्ते करयोग्यम्',
    'Exempt':
        'करमुक्तम्',
    'TDS by the trust':
        'न्यासेन कर्तितः TDS',
    'Extra tax, new regime':
        'अतिरिक्तः करः, नूतनव्यवस्था',
    'Extra tax, old regime':
        'अतिरिक्तः करः, पुरातनव्यवस्था',
    'Repaid per unit, earlier years and this year (A)':
        'प्रत्येककं प्रत्यर्पितम्, पूर्ववर्षाणि इदं वर्षं च (A)',
    'Issue price per unit (B)':
        'प्रत्येककम् निर्गममूल्यम् (B)',
    'Taxed per unit in earlier years (C)':
        'पूर्ववर्षेषु प्रत्येककं करयुक्ता राशिः (C)',
    'Specified sum per unit (A − B − C)':
        'प्रत्येककं निर्दिष्टराशिः (A − B − C)',
    'Cost per unit, before':
        'प्रत्येककं व्ययः, पूर्वम्',
    'Cost per unit, after':
        'प्रत्येककं व्ययः, अनन्तरम्',
    'Tax for the year':
        'वार्षिकः करः',
    'Without the payout':
        'वितरणं विना',
    'With the payout':
        'वितरणेन सह',
    'Extra tax':
        'अतिरिक्तः करः',
    'The repayment not taxed is more than your cost, so the new cost is shown as nil. How the rest is treated is not settled on this site.':
        'यस्मिन् प्रत्यर्पणे करः न आरोपितः तत् भवतः व्ययात् अधिकम्, अतः नूतनः व्ययः शून्यः इति दर्शितः। अवशिष्टस्य किं भवति इति अस्मिन् जालस्थाने न निर्णीतम्।',
    'Enter your cost per unit to see the new cost.':
        'नूतनं व्ययं द्रष्टुं प्रत्येककं भवतः व्ययं पूरयतु।',
    'The dividend is exempt because the company did not choose section 200. No TDS is deducted on it.':
        'कम्पनी धारा 200 न वृतवती, अतः लाभांशः करमुक्तः। तस्मिन् TDS न कर्त्यते।',
    'The dividend is taxed because the company chose section 200.':
        'कम्पनी धारा 200 वृतवती, अतः लाभांशे करः भवति।',
    'Repayments on each unit are still within its issue price, so none of this year’s repayment is taxed. It comes off your cost instead.':
        'प्रत्येककं प्रत्यर्पणम् अद्यापि तस्य निर्गममूल्यस्य अन्तः अस्ति, अतः अस्य वर्षस्य प्रत्यर्पणे करः नास्ति। तत् भवतः व्ययात् न्यूनीभवति।',
    'Repayments on each unit have passed its issue price. The part above it is taxed as income from other sources (section 92(2)(k)); the Act’s TDS table has no row for it.':
        'प्रत्येककं प्रत्यर्पणं तस्य निर्गममूल्यम् अतिक्रान्तम्। ततः उपरितनः भागः अन्यस्रोतोभ्यः आयरूपेण करयोग्यः (धारा 92(2)(k)); अधिनियमस्य TDS सारण्यां तस्य पङ्क्तिः नास्ति।',
}

P = [
    (r"^Taxable in your hands: " + EM + A + EM2 + r"$",
     'भवतः हस्ते करयोग्यम्: $1$2$3'),
    (r"^Exempt: " + A + r"\. Cuts your cost: " + A + r"\.$",
     'करमुक्तम्: $1। भवतः व्ययः न्यूनीभवति: $2।'),
    (r"^Exempt: " + A + r"\.$",
     'करमुक्तम्: $1।'),
    (r"^TDS at " + RATE + r" on interest, rent and taxable dividend \(section 393\(1\), Table Sl\. 4\(ii\)\), for a resident\. Claim it in your return\.$",
     'व्याजे, भाटके करयोग्ये लाभांशे च $1 TDS (धारा 393(1), Table Sl. 4(ii)), निवासिनः कृते। स्वस्य रिटर्न-पत्रे तस्य दावां करोतु।'),
]
