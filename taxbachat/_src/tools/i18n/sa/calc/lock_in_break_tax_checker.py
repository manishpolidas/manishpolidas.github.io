"""Sanskrit page sa/lock-in-break-tax-checker/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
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
    name='लॉक-इन-भङ्गे करः',
    title='शीघ्रं विक्रीतम् अथवा स्थगितम्? लॉक-इन-भङ्गे करः (Schedule XV), संस्कृते' + " | " + C.SITE_NAME,
    desc='गृहं {H} वर्षाभ्यन्तरे विक्रीतम्, पॉलिसी स्थगिता, SCSS अथवा डाकगृहनिक्षेपः शीघ्रं भग्नः? आये पुनः योज्यमाना कटौती, अतिरिक्तः करः, सुरक्षिततिथिः च पश्यतु।'.format(**_F),
    blurb='गृहं, पॉलिसी अथवा निक्षेपः शीघ्रं भग्नः? कियत् पुनः करे आगच्छति, अतिरिक्तः करः, सुरक्षिततिथिः च पश्यतु।',
    h1='शीघ्रं विक्रीतम् अथवा स्थगितम्? किं पुनः करे आगच्छति',
    lede='पुरातनव्यवस्थायाः काश्चन करबचताः नियमैः सह आगच्छन्ति: गृहम् अतिशीघ्रं विक्रीयते, पॉलिसी स्थग्यते, निक्षेपः भज्यते चेत् गृहीता कटौती आयरूपेण प्रत्यागच्छति। भवता किं कृतं तत् चिनोतु, तिथीः राशीः च लिखतु, कियत् पुनः योज्यते, प्रत्येकव्यवस्थायाम् अतिरिक्तः करः, कस्याः तिथेः आरभ्य एतत् सुरक्षितम् अभविष्यत् इति पश्यतु।',
    small='कटौती अथवा छूटः तस्य करवर्षस्य आयरूपेण प्रत्यागच्छति यस्मिन् भवता विक्रीतं, स्थगितं, धनं वा निष्कासितम् (Schedule XV, अनुच्छेदौ 4, 5; धारे 82, 86)। अतिरिक्तः करः नाम तस्मिन् वर्षे अनेन राशिना सह विना च भवतः करस्य अन्तरम्, छूटः (rebate), अधिभारः, उपकरः च सहितम्।' + " " + SHORT,
    secs=[
        ('गणना कथं भवति', [
            'यत् प्रत्यागच्छति तत् तस्य करवर्षस्य आयः यस्मिन् भवता विक्रीतं, स्थगितं, धनं वा निष्कासितम् (आयकर-अधिनियमः, 2025, Schedule XV, अनुच्छेदौ 4, 5)। अधिकारप्राप्तेः करवर्षस्य अन्तात् {H} वर्षपूर्तेः पूर्वं गृहं विक्रीयते चेत् तत्र गृहीता धारा 123 (पुरातना 80C) इत्यस्याः प्रत्येका कटौती प्रत्यागच्छति।'.format(**_F),
            'जीवनबीमा-पॉलिसी: आरम्भात् {L} वर्षाभ्यन्तरे स्थगिता (एकप्रीमियम) अथवा {L} वर्षाणां प्रीमियमदानात् पूर्वम्। UTI अथवा LIC Mutual Fund इत्यस्य ULIP: {U} वर्षाणां योगदानात् पूर्वम्। अनुमोदित-eligible issue-अंशाः: {S} वर्षाभ्यन्तरे विक्रीताः। SCSS अथवा पञ्चवर्षीय-डाकगृहनिक्षेपः: {D} वर्षेभ्यः पूर्वं निष्कासिते धने करः, पूर्वं करितं व्याजं विहाय। बीमासंस्थायाः पेन्शन-योजना (पुरातना 80CCC): यत् किमपि लभ्यते सर्वस्मिन् करः।'.format(**_F),
            'धारा 82 अथवा 86 इत्यस्याः छूटेन क्रीतं नूतनगृहं {G} वर्षाभ्यन्तरे विक्रीतम्: छूटः पूञ्जीगतलाभरूपेण प्रत्यागच्छति। अतिरिक्तः करः प्रत्येकव्यवस्थायाम् अनेन राशिना सह विना च भवतः करस्य अन्तरम्।'.format(**_F),
        ]),
        ('ध्यातव्यम्', [
            'एताः कटौत्यः केवलं पुरातनव्यवस्थायां लभ्यन्ते (धारा 202(2))। भवता कदापि कटौती न गृहीता चेत् किमपि न प्रत्यागच्छति। नूतनव्यवस्थायाम् अयं राशिः त्यज्यते इति अधिनियमः न वदति, अतः उभे व्यवस्थे दर्शिते।',
            'बीमासंस्थायाः ULIP, Schedule XV मध्ये जीवनबीमा-पॉलिसी अस्ति, अतः पाठः {L} वर्षाणां नियमं निर्दिशति; स्वबीमासंस्थां करविशेषज्ञं वा पृच्छतु।'.format(**_F),
            'गृहविक्रये गृहऋणस्य व्याजं न प्रतिगृह्यते। 2026-27 इत्यस्मात् पूर्वतनकरवर्षेभ्यः एते एव नियमाः आयकर-अधिनियमे, 1961 आसन्।',
        ]),
    ])

W = {}

E = {
    'What you sold, stopped or withdrew':
        'भवता किं विक्रीतं, स्थगितं, निष्कासितं वा',
    'What was it?':
        'तत् किम् आसीत्?',
    'House bought with a home loan (principal or stamp duty claimed)':
        'गृहऋणेन क्रीतं गृहम् (मूलधनस्य स्टाम्प-शुल्कस्य वा कटौती गृहीता)',
    'Life insurance policy, regular premiums':
        'जीवनबीमा-पॉलिसी, नियमित-प्रीमियम',
    'Life insurance policy, single premium':
        'जीवनबीमा-पॉलिसी, एकप्रीमियम',
    'ULIP of UTI (1971 plan) or LIC Mutual Fund':
        'UTI (1971 योजना) अथवा LIC Mutual Fund इत्यस्य ULIP',
    'Shares or debentures of an approved eligible issue':
        'अनुमोदित-eligible issue-अंशाः ऋणपत्राणि वा',
    'Senior Citizens’ Savings Scheme deposit':
        'वरिष्ठनागरिक-बचतयोजना (SCSS) निक्षेपः',
    'Five-year post office time deposit':
        'पञ्चवर्षीय-डाकगृह-सावधिनिक्षेपः',
    'Pension plan of LIC or another insurer (old 80CCC)':
        'LIC अथवा अन्यबीमासंस्थायाः पेन्शन-योजना (पुरातना 80CCC)',
    'New house bought to save tax on a house sale (section 82)':
        'गृहविक्रयकरं रक्षितुं क्रीतं नूतनगृहम् (धारा 82)',
    'New house bought to save tax on another sale (section 86)':
        'अन्यविक्रयकरं रक्षितुं क्रीतं नूतनगृहम् (धारा 86)',
    'Start date':
        'आरम्भतिथिः',
    'House: the day you got possession. Policy, plan or deposit: the day it started. Shares: the day your name was entered in the register. New house: the day you bought or finished building it.':
        'गृहम्: यस्मिन् दिने अधिकारः प्राप्तः। पॉलिसी, योजना, निक्षेपः वा: यस्मिन् दिने आरब्धः। अंशाः: यस्मिन् दिने पञ्जिकायां भवतः नाम लिखितम्। नूतनगृहम्: यस्मिन् दिने क्रीतं निर्माणं पूर्णं वा।',
    'Date you sold, stopped or withdrew':
        'विक्रयस्य, स्थगनस्य, निष्कासनस्य वा तिथिः',
    'Leave it blank to see what happens if you do it today.':
        'रिक्तं त्यजतु चेत् अद्य क्रियते चेत् किं भवेत् इति दृश्यते।',
    'Years of premiums paid':
        'कति वर्षाणां प्रीमियम दत्तम्',
    'Life policy with regular premiums, or ULIP: how many years of premiums you have paid':
        'नियमित-प्रीमियम-जीवनबीमा-पॉलिसी अथवा ULIP: भवता कति वर्षाणां प्रीमियम दत्तम्',
    'The money':
        'राशयः',
    'Deduction or exemption you claimed on it':
        'अत्र गृहीता कटौती छूटः वा',
    'House, policy, ULIP or shares: the total deduction claimed under section 123 (old 80C) over the years. New house: the capital gain you did not pay tax on.':
        'गृहं, पॉलिसी, ULIP, अंशाः वा: वर्षेषु धारा 123 (पुरातना 80C) अनुसारं गृहीता समग्रा कटौती। नूतनगृहम्: यस्मिन् पूञ्जीगतलाभे करः न दत्तः।',
    'Amount you received or withdrew':
        'प्राप्तः निष्कासितः वा राशिः',
    'Deposit or pension plan: what you got, interest included':
        'निक्षेपः पेन्शन-योजना वा: यत् प्राप्तं, व्याजसहितम्',
    'Interest already taxed in earlier years':
        'पूर्ववर्षेषु करितं व्याजम्',
    'Deposit: interest you showed in earlier returns':
        'निक्षेपः: पूर्वरिटर्न्-पत्रेषु दर्शितं व्याजम्',
    'Did you claim the deduction on what you put in?':
        'निक्षिप्ते धने भवता कटौती गृहीता वा?',
    'Deposit or pension plan: the old-regime deduction under section 123 (old 80C or 80CCC)':
        'निक्षेपः पेन्शन-योजना वा: पुरातनव्यवस्थायां धारा 123 (पुरातना 80C अथवा 80CCC) कटौती',
    'Your other income that year':
        'तस्मिन् वर्षे भवतः अन्यः आयः',
    'What is taxed back':
        'किं पुनः करे आगच्छति',
    'Pick what you sold, stopped or withdrew, and enter its start date.':
        'भवता किं विक्रीतं, स्थगितं, निष्कासितं वा तत् चिनोतु, तस्य आरम्भतिथिं च लिखतु।',
    'When each tax saver unlocks':
        'प्रत्येका करबचत कदा मुक्ता भवति',
    'SCSS interest and tax':
        'SCSS व्याजं करः च',
    'The rules did not load. Reload the page.':
        'नियमाः न आरोपिताः। पृष्ठं पुनः उद्घाटयतु।',
    'Enter the start date.':
        'आरम्भतिथिं लिखतु।',
    'The date you sold, stopped or withdrew is before the start date.':
        'विक्रयस्य, स्थगनस्य, निष्कासनस्य वा तिथिः आरम्भतिथेः पूर्वम् अस्ति।',
    'Enter the deduction or exemption you claimed on it.':
        'अत्र गृहीतां कटौतीं छूटं वा लिखतु।',
    'Enter the amount you received or withdrew.':
        'प्राप्तं निष्कासितं वा राशिं लिखतु।',
    'No date entered for the sale or withdrawal, so today’s date is used.':
        'विक्रयस्य निष्कासनस्य वा तिथिः न लिखिता, अतः अद्यतनी तिथिः गृहीता।',
    'Amount you received':
        'प्राप्तः राशिः',
    'Less interest already taxed':
        'न्यूनीकरोतु: पूर्वं करितं व्याजम्',
    'Deduction or exemption you claimed':
        'गृहीता कटौती छूटः वा',
    'Safe date':
        'सुरक्षिततिथिः',
    'Safe after':
        'सुरक्षितम्, अस्य अनन्तरम्',
    'There is no safe date for this plan: what you get from it, on surrender or as pension, is taxed in the year you get it.':
        'अस्याः योजनायाः सुरक्षिततिथिः नास्ति: अस्याः यत् लभ्यते, समर्पणे पेन्शनरूपेण वा, तस्मिन् एव वर्षे करः भवति यस्मिन् लब्धम्।',
    'Nothing is taxed back: you claimed no deduction on what you put in.':
        'किमपि पुनः करे न आगच्छति: निक्षिप्ते धने भवता कटौती न गृहीता।',
    'Nothing is taxed back: the interest already taxed covers the amount.':
        'किमपि पुनः करे न आगच्छति: पूर्वं करितं व्याजम् अस्य राशेः समं अधिकं वा।',
    'Nothing is taxed back: you are past the safe date.':
        'किमपि पुनः करे न आगच्छति: भवान् सुरक्षिततिथिम् अतीतवान्।',
    'The interest is taxed each year as usual; only an early withdrawal is taxed this way.':
        'व्याजे प्रतिवर्षं यथापूर्वं करः; केवलं कालात् पूर्वं निष्कासने एवं करः।',
    'Only the principal and the stamp duty and registration you claimed under section 123 (old 80C) come back. Home-loan interest does not.':
        'भवता धारा 123 (पुरातना 80C) अनुसारं कटौती गृहीता यस्मिन् तत् मूलधनं, स्टाम्प-शुल्कं, पञ्जीकरणं च केवलं प्रत्यागच्छन्ति। गृहऋणव्याजं न प्रत्यागच्छति।',
    'This rule is written for the UTI and LIC Mutual Fund plans. A ULIP from an insurance company is a life insurance policy in the Act: check which rule your plan falls under.':
        'अयं नियमः UTI, LIC Mutual Fund योजनानां कृते लिखितः। बीमासंस्थायाः ULIP अधिनियमे जीवनबीमा-पॉलिसी अस्ति: भवतः योजनायां कः नियमः प्रवर्तते इति परीक्षताम्।',
    'The three years run from the day your name is entered in the register of members or debenture-holders.':
        'त्रीणि वर्षाणि तस्मात् दिनात् गण्यन्ते यस्मिन् सदस्यानाम् ऋणपत्रधारकाणां वा पञ्जिकायां भवतः नाम लिखितम्।',
    'Money paid to a nominee or legal heir on the depositor’s death is not taxed this way, except interest not taxed before.':
        'निक्षेपकस्य मृत्यौ नामितेन विधिक-उत्तराधिकारिणा वा प्राप्ते राशौ एवं करः नास्ति, पूर्वम् अकरितं व्याजं विहाय।',
    'Section 82 takes the exemption off the new house’s cost, so your gain on it goes up by that much. If you sell at a loss, the loss shrinks instead.':
        'धारा 82 छूटराशिं नूतनगृहस्य मूल्यात् न्यूनीकरोति, अतः तत्र भवतः लाभः तावत् वर्धते। हानौ विक्रीयते चेत् हानिः तावत् न्यूना भवति।',
    'The Act makes this income of the year you sold, stopped or withdrew. It does not say the new regime leaves it out, so both regimes are shown.':
        'अधिनियमः एतत् तस्य वर्षस्य आयं मन्यते यस्मिन् भवता विक्रीतं, स्थगितं, निष्कासितं वा। नूतनव्यवस्थायाम् एतत् त्यज्यते इति सः न वदति, अतः उभे व्यवस्थे दर्शिते।',
    'Added to your capital gains':
        'भवतः पूञ्जीगतलाभे योजितम्',
    'Added back to your income':
        'भवतः आये पुनः योजितम्',
    'Without it':
        'एतेन विना',
    'With it':
        'एतेन सह',
}

P = [
    (r"^(\d+) years of premiums$",
     '$1 वर्षाणां प्रीमियम'),
    (r"^Safe from " + D + r"\.$",
     '$1 आरभ्य सुरक्षितम्।'),
    (r"^Safe once premiums for (\d+) years are paid\. Years paid so far: " + Q + r"\.$",
     '$1 वर्षाणां प्रीमियमदानानन्तरं सुरक्षितम्। अद्यावधि दत्तानि वर्षाणि: $2।'),
    (r"^Added to your capital gains: " + EM + A + EM2 + r"$",
     'भवतः पूञ्जीगतलाभे योजितम्: $1$2$3'),
    (r"^Added back to your income: " + EM + A + EM2 + r"$",
     'भवतः आये पुनः योजितम्: $1$2$3'),
    (r"^Tax year (\d{4}-\d{2})\. Extra tax: " + A + r" in the new regime, " + A + r" in the old regime\.$",
     'करवर्षम् $1। अतिरिक्तः करः: नूतनव्यवस्थायां $2, पुरातनव्यवस्थायां $3।'),
    (r"^You held the new house for (\d+) months or less, so the gain is short-term and taxed at slab rates\.$",
     'भवता नूतनगृहं $1 मासान् न्यूनं वा धृतम्, अतः लाभः अल्पकालिकः, स्लैब-दरैः करः।'),
    (r"^You held the new house for more than (\d+) months, so the gain is long-term, taxed at " + RATE + r"\.$",
     'भवता नूतनगृहं $1 मासेभ्यः अधिकं धृतम्, अतः लाभः दीर्घकालिकः, $2 दरेण करः।'),
    (r"^Section 86\(7\) taxes the exemption as long-term capital gains of the year you sell the new house, at " + RATE + r"\.$",
     'धारा 86(7) छूटराशौ नूतनगृहविक्रयवर्षस्य दीर्घकालिक-पूञ्जीगतलाभरूपेण $1 दरेण करं योजयति।'),
    (r"^Tax worked out with (\d{4}-\d{2}) rates; the rates for tax year (\d{4}-\d{2}) are not on this site\.$",
     'करगणना $1 दरैः; करवर्षस्य $2 दराः अस्मिन् जालस्थाने न सन्ति।'),
    (r"^For a tax year before (\d{4}-\d{2}), the same rules were in the Income-tax Act, (\d{4})\.$",
     '$1 इत्यस्मात् पूर्वतनकरवर्षेभ्यः एते एव नियमाः आयकर-अधिनियमे, $2 आसन्।'),
    (r"^Safe date: " + D + r"$",
     'सुरक्षिततिथिः: $1'),
    (r"^Safe after: (\d+) years of premiums$",
     'सुरक्षितम्, अस्य अनन्तरम्: $1 वर्षाणां प्रीमियम'),
]
