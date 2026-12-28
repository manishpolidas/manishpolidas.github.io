"""sa page sa/appeal-deadline-and-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/appeal_deadline.py (the form) and static/t/appeal-deadline.js (the result)."""
import config as C

from ..ui import SHORT

PAGE = dict(
    name='अपीलस्य अन्तिमतिथिः शुल्कं च',
    title='आयकर-अपीलस्य अन्तिमतिथिः शुल्कं च: आयुक्तः (अपील) न्यायाधिकरणं च' + " | " + C.SITE_NAME,
    desc='आयकरादेशस्य विरुद्धं अपीलस्य अन्तिमतिथिः, शुल्कं, प्रपत्रं (Form 35 / 99 अथवा Form 36 / 115), पूर्वं देयः करः च, धारा 358, 362 अनुसारम्।',
    blurb='आयकरादेशस्य विरुद्धं अपीलस्य अन्तिमतिथिः, शुल्कं, प्रपत्रं, अपीलात् पूर्वं देयः करः च।',
    h1='अपीलस्य अन्तिमतिथिः शुल्कं च',
    lede='करनिर्धारणं, दण्डः, अन्यः आदेशः वा अशुद्धः इति मन्यते? सः प्राप्तः तिथिं लिखतु। अपीलस्य अन्तिमतिथिः, शुल्कं, प्रपत्रं, प्रथम-अपीलात् पूर्वं देयः करः, संशोधनं (rectification) सुलभं वा इति च द्रक्ष्यति।',
    small='त्रिंशत् दिनानि आदेशप्राप्तेः अग्रिमदिनात् गण्यन्ते, यथा सामान्यतः; अवकाशदिने पतितम् अन्तिमदिनं न चाल्यते। एषा कालसीमानां मार्गदर्शिका, भवतः प्रकरणस्य निर्णयः न। ' + SHORT,
    secs=[
        ('कालसीमा, शुल्कं प्रपत्रं च', [
            'प्रथमा अपील: आयुक्तस्य (अपील) संयुक्तायुक्तस्य (अपील) वा समीपं Form 35 / 99 (नियमः 167), ई-फाइलिंग-पोर्टले, माङ्गसूचनायाः आदेशस्य वा प्राप्तेः 30 दिनाभ्यन्तरे (आयकर-अधिनियमः, 2025, धारा 358(3); पुरातनः 249)। शुल्कम् (धारा 358(2)): कुल-आयः ₹1,00,000 पर्यन्तं ₹250, ₹2,00,000 पर्यन्तं ₹500, ततः अधिकं ₹1,000; कुल-आयविषये न चेत् ₹250।',
            'अपीलीयन्यायाधिकरणम्: Form 36 / 115 (नियमः 193), आदेशप्राप्तिमासस्य अन्तात् मासद्वयाभ्यन्तरे (धारा 362(3); पुरातनः 253)। शुल्कम् (धारा 362(6)): ₹500, ₹1,500, निर्धारित-आयस्य 1% वा, अधिकतमम् ₹10,000; अन्यत्र ₹500। विलम्बिता अपील पर्याप्तकारणे एव स्वीक्रियते (धारा 358(5), 362(5))।',
        ]),
        ('प्रथमं करं ददातु, क्षमा-आवेदनं च', [
            'स्वरिटर्न-आयस्य करे दत्ते एव प्रथमा अपील स्वीक्रियते (धारा 358(6)(a)); रिटर्न नास्ति चेत् देय-अग्रिमकर-समं धनम्, यस्मात् आयुक्तः (अपील) क्षमां दातुं शक्नोति (धारा 358(7))।',
            'धारा 440 अनुसारं अपीलस्य स्थाने दण्डक्षमा याचितुं शक्यते (वित्त-अधिनियमः, 2026 धारा 440 परिवर्तितवान्)। अस्वीकृते आवेदनात् अस्वीकृतिपर्यन्तं दिनानि त्रिंशत्सु न गण्यन्ते (धारा 358(4)); स्वीकृते अपील न शक्या। अयं निर्णयः चार्टर्ड-लेखाकारेण सह करणीयः।',
        ]),
        ('संशोधनं वा अपील वा?', [
            'संशोधनम् (rectification) (धारा 287, पुरातनः 154) अभिलेखस्य स्पष्टदोषं शोधयति, यथा त्यक्तं TDS क्रेडिट। शुल्कं नास्ति; आदेशस्य वित्तवर्षान्तात् चतुर्वर्षपर्यन्तं याचितुं शक्यते (धारा 287(8))।',
            'अपील मतभेदार्थम्। अस्माकं बोधे संशोधनयाचनया अपीलकालः न स्थगति, अतः आवश्यकं चेत् समये अपीलम् अपि करोतु।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेशः',
    'Where does the appeal go?':
        'पुनर्विचारयाचना (अपील) कुत्र गच्छति?',
    'Commissioner (Appeals)':
        'आयुक्तः (अपील)',
    'Appellate Tribunal':
        'अपीलीयन्यायाधिकरणम्',
    'A first appeal against an Assessing Officer’s order goes to the Commissioner (Appeals) or the Joint Commissioner (Appeals). An appeal against their order goes to the Appellate Tribunal.':
        'निर्धारणाधिकारिणः (Assessing Officer) आदेशस्य विरुद्धं प्रथमा अपील आयुक्तस्य (अपील) संयुक्तायुक्तस्य (अपील) वा समीपं गच्छति। तयोः आदेशस्य विरुद्धं अपील अपीलीयन्यायाधिकरणं गच्छति।',
    'What is the order?':
        'आदेशः कीदृशः?',
    'Assessment or reassessment':
        'करनिर्धारणं पुनर्निर्धारणं वा',
    'Penalty order':
        'दण्डादेशः',
    'Intimation that changed your return':
        'भवतः रिटर्न परिवर्तितवती सूचना',
    'Rectification order':
        'संशोधनस्य (rectification) आदेशः',
    'TDS or TCS order':
        'TDS अथवा TCS आदेशः',
    'Other order':
        'अन्यः आदेशः',
    'Used for an appeal to the Commissioner (Appeals)':
        'आयुक्तस्य (अपील) समीपं अपीलार्थं प्रयुज्यते',
    'Date you received it':
        'भवता प्राप्ता तिथिः',
    'For an assessment or penalty, the date the notice of demand reached you; for any other order, the date the order reached you':
        'निर्धारणे दण्डे वा, माङ्गसूचना (notice of demand) प्राप्ता तिथिः; अन्यस्मिन् आदेशे, आदेशः प्राप्तः तिथिः',
    'Check as on':
        'अस्यां तिथौ परीक्षताम्',
    'Blank is today':
        'रिक्तं चेत् अद्यतनी तिथिः',
    'Fee':
        'शुल्कम्',
    'Total income in the order':
        'आदेशे कुल-आयः',
    'As the Assessing Officer worked it out. Leave blank if the appeal is not about total income':
        'यथा निर्धारणाधिकारिणा गणितम्। अपील कुल-आयविषये न चेत् रिक्तं त्यजतु',
    'Tax to pay before a first appeal':
        'प्रथम-अपीलात् पूर्वं देयः करः',
    'Did you file a return for that year?':
        'किं भवता तस्य वर्षस्य रिटर्न प्रदत्तम्?',
    'Tax due on the income in your return':
        'भवतः रिटर्न-आये देयः करः',
    'Tax on the income you returned, before TDS and other payments':
        'भवता दर्शिते आये करः, TDS-अन्यभुगतानेभ्यः पूर्वम्',
    'Tax already paid for that year':
        'तस्य वर्षस्य पूर्वमेव दत्तः करः',
    'TDS, TCS, advance tax and self-assessment tax':
        'TDS, TCS, अग्रिमकरः स्वनिर्धारणकरः च',
    'Waiver application (section 440)':
        'क्षमायाः आवेदनम् (धारा 440)',
    'Date you applied for the waiver':
        'क्षमायै आवेदनस्य तिथिः',
    'Date the rejection reached you':
        'अस्वीकृतिः प्राप्ता तिथिः',
    'Blank if there is no decision yet':
        'निर्णयः अद्यापि न चेत् रिक्तं त्यजतु',
    'Only if you applied to the Assessing Officer for a waiver of penalty':
        'निर्धारणाधिकारिणं दण्डक्षमां याचितवान् चेत् एव',
    'Your appeal':
        'भवतः अपील',
    'Enter the date you received the order.':
        'आदेशः प्राप्तः तिथिं लिखतु।',
    'Check the dates.':
        'तिथीः परीक्षताम्।',
    'Enter the date you applied for the waiver as well.':
        'क्षमा-आवेदनस्य तिथिम् अपि लिखतु।',
    'Check the dates: the waiver application comes after the order, and the rejection after the application.':
        'तिथीः परीक्षताम्: क्षमा-आवेदनं आदेशात् परम्, अस्वीकृतिः च आवेदनात् परम् आगच्छति।',
    'Amounts can’t be below zero.':
        'राशयः शून्यात् न्यूनाः न भवितुम् अर्हन्ति।',
    'Appeal not about total income':
        'अपील कुल-आयविषये नास्ति',
    'Your waiver application was made after the thirty days had ended, so it leaves no time out.':
        'भवतः क्षमा-आवेदनं त्रिंशत् दिनानि समाप्य कृतम्, अतः कोऽपि कालः न वर्ज्यते।',
    'A waiver application under section 440 pauses the time only for an assessment or penalty order, so the dates you gave for it are not used.':
        'धारा 440 क्षमा-आवेदनं केवलं निर्धारण-दण्डादेशयोः कालं स्थगयति, अतः तस्य तिथयः अत्र न गृहीताः।',
    'Time paused while your waiver application is pending':
        'क्षमा-आवेदनं विचाराधीनं यावत् कालः स्थगितः',
    'If it is rejected, the days left start again the day after the rejection reaches you (section 358(4)).':
        'आवेदनं अस्वीकृतं चेत्, अस्वीकृतिप्राप्तेः अग्रिमदिनात् अवशिष्टदिनानि पुनः गण्यन्ते (धारा 358(4))।',
    'File Form 35 / 99 with the Commissioner (Appeals) on the e-filing portal.':
        'ई-फाइलिंग-पोर्टले आयुक्तस्य (अपील) समीपं Form 35 / 99 प्रस्तौतु।',
    'File Form 36 / 115 with the Appellate Tribunal.':
        'अपीलीयन्यायाधिकरणे Form 36 / 115 प्रस्तौतु।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 358(5)).':
        'विलम्बक्षमायाचनया सह अद्यापि अपील कर्तुं शक्यते। पर्याप्तकारणे सति एव स्वीक्रियते (धारा 358(5))।',
    'You can still file, with a request to admit the delay. It is admitted only for sufficient cause (section 362(5)).':
        'विलम्बक्षमायाचनया सह अद्यापि अपील कर्तुं शक्यते। पर्याप्तकारणे सति एव स्वीक्रियते (धारा 362(5))।',
    'Appeal to':
        'अपील कस्य समीपम्',
    'Form':
        'प्रपत्रम्',
    'Time limit':
        'कालसीमा',
    '30 days, section 358(3)':
        '30 दिनानि, धारा 358(3)',
    'Two months, section 362(3)':
        'द्वौ मासौ, धारा 362(3)',
    'Days left once the rejection reaches you':
        'अस्वीकृतिप्राप्तेः अनन्तरम् अवशिष्टदिनानि',
    'Last date':
        'अन्तिमतिथिः',
    'Days left':
        'अवशिष्टदिनानि',
    'Days late':
        'विलम्बदिनानि',
    'Waiver application days left out (section 358(4))':
        'क्षमा-आवेदनेन वर्जितदिनानि (धारा 358(4))',
    'Last date to apply for a waiver (section 440(2))':
        'क्षमा-आवेदनस्य अन्तिमतिथिः (धारा 440(2))',
    'Appeal fee':
        'अपील-शुल्कम्',
    'Pay before filing (section 358(6))':
        'अपीलात् पूर्वं ददातु (धारा 358(6))',
    'Advance tax due':
        'देयः अग्रिमकरः',
    'Rectification open until (section 287(8))':
        'संशोधनम् अस्यां तिथौ यावत् (धारा 287(8))',
    'Form 35 / 99':
        'प्रपत्रम् 35 / 99',
    'Form 36 / 115':
        'प्रपत्रम् 36 / 115',
    'As you entered':
        'यथा भवता लिखितम्',
    'Less tax already paid':
        'न्यूनीकरणम्: पूर्वदत्तः करः',
    'TDS, TCS, advance and self-assessment tax':
        'TDS, TCS, अग्रिमः स्वनिर्धारणकरः च',
    'Pay before filing':
        'अपीलात् पूर्वं ददातु',
    'Not less than zero':
        'शून्यात् न न्यूनम्',
    'You filed no return, so pay an amount equal to the advance tax you owed for that year before you appeal, or ask the Commissioner (Appeals) to excuse it (section 358(7)).':
        'भवता रिटर्न न प्रदत्तम्, अतः अपीलात् पूर्वं तस्य वर्षस्य देय-अग्रिमकर-समं धनं ददातु, अथवा आयुक्तात् (अपील) क्षमां याचताम् (धारा 358(7))।',
    'Rectification is for a mistake apparent from the record, and the four years run from the end of the financial year in which the order was passed: the date above takes it as the year you received it.':
        'संशोधनं अभिलेखे स्पष्टदृश्यदोषार्थम्; चत्वारि वर्षाणि आदेशः यस्मिन् वित्तवर्षे पारितः तस्य अन्तात् गण्यन्ते: उपरितनी तिथिः तत् आदेशप्राप्तिवर्षं मन्यते।',
    'The thirty days or two months are counted from the day after the order reached you. If the last day is a Sunday or holiday, file before it.':
        'त्रिंशत् दिनानि मासद्वयं वा आदेशप्राप्तेः अग्रिमदिनात् गणितानि। अन्तिमदिनं रविवासरः अवकाशः वा चेत्, ततः पूर्वमेव प्रस्तौतु।',
    'Before you file':
        'प्रस्तुतेः पूर्वम्',
    'Keep the order, the notice of demand and the date each reached you.':
        'आदेशं, माङ्गसूचनां, प्रत्येकस्य प्राप्तितिथिं च रक्षतु।',
    'Pay the tax on your own return first, and keep the challan.':
        'प्रथमं स्वरिटर्नस्य करं ददातु, चालानं च रक्षतु।',
    'Keep the order of the Commissioner (Appeals) and your Form 35 / 99 appeal.':
        'आयुक्तस्य (अपील) आदेशं भवतः Form 35 / 99 अपीलं च रक्षतु।',
    'Write the grounds of appeal: each point you disagree with, one per line.':
        'अपीलकारणानि (grounds of appeal) लिखतु: प्रत्येकं असम्मतविषयं पृथक् पङ्क्तौ।',
    'Value':
        'मूल्यम्',
    'Notice explainer':
        'सूचनाबोधः',
    'Revised return checker':
        'संशोधित-रिटर्न-परीक्षा',
    'Intimation checker':
        'सूचना (intimation) परीक्षा',
}

P = [
    ('^Last date to appeal: (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलस्य अन्तिमतिथिः: $1$2$3'),
    ('^The time to appeal ended on (<em>|)(\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})(</em>|)$',
     'अपीलस्य कालः $1$2$3 दिनाङ्के समाप्तः'),
    ('^(\\d+) days?$',
     '$1 दिनानि'),
    ('^Total income up to (−?₹[\\d,.]+)$',
     'कुल-आयः $1 पर्यन्तम्'),
    ('^Total income over (−?₹[\\d,.]+)$',
     'कुल-आयः $1 तः अधिकः'),
    ('^(1%) of the total income, capped at (−?₹[\\d,.]+)$',
     'कुल-आयस्य $1, अधिकतमम् $2'),
    ('^(1%) of the total income, rounded up to the rupee$',
     'कुल-आयस्य $1, अग्रिमपूर्णरूप्यकं यावत्'),
    ('^A stay of demand asked of the Tribunal costs (−?₹[\\d,.]+) more \\(section 362\\(8\\)\\)\\. Section 358\\(6\\) asks for the tax on your own return to be paid before an appeal: you met it at the first appeal\\.$',
     'न्यायाधिकरणात् माङ्गस्थगनं (stay of demand) याचितुं $1 अधिकम् (धारा 362(8))। धारा 358(6) अनुसारं अपीलात् पूर्वं स्वरिटर्नस्य करः देयः: सः प्रथम-अपीले एव दत्तः।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 35 / 99 on the e-filing portal\\.$',
     '$1 शुल्कं दत्त्वा ई-फाइलिंग-पोर्टले Form 35 / 99 प्रस्तौतु।'),
    ('^Pay the fee of (−?₹[\\d,.]+) and file Form 36 / 115 with the Tribunal\\.$',
     '$1 शुल्कं दत्त्वा न्यायाधिकरणे Form 36 / 115 प्रस्तौतु।'),
    ('^(Appeal to|Form|Time limit|Days left once the rejection reaches you|Last date|Days left|Days late|Waiver application days left out \\(section 358\\(4\\)\\)|Last date to apply for a waiver \\(section 440\\(2\\)\\)|Appeal fee|Pay before filing \\(section 358\\(6\\)\\)|Rectification open until \\(section 287\\(8\\)\\)): (.+)$',
     '$1: $2'),
]
# ---- BEGIN round-64 tax-time-limits-checker (the "What next" label to the tax time limits checker)
E.update({"Is the notice in time?": 'किं सूचना समये आगता?'})
# ---- END round-64 tax-time-limits-checker
