"""sa page sa/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' लक्षम्')

PAGE = dict(
    name='शेयर-म्यूचुअलफण्डयोः NRI-करः',
    title='भारतीयशेयर-म्यूचुअलफण्डयोः NRI-करः: करः, TDS, प्रतिदानं च' + " | " + C.SITE_NAME,
    desc='NRI रूपेण भारतीयशेयराणि म्यूचुअलफण्डं वा विक्रीतवान्? अनिवासिरूपेण करः, मूलछूटः रिबेटः वा किमर्थं नास्ति, TDS-प्रतिदानं शेषकरः वा पश्यतु।',
    blurb='भारतीयशेयर-म्यूचुअलफण्डलाभेषु अनिवासिनः करः, लाभेषु मूलछूटसीमां रिबेटं च विना, TDS सह तुलयित्वा: भवतः प्रतिदानं शेषकरः वा।',
    h1='भारतीयशेयर-म्यूचुअलफण्डयोः NRI-करः: करः, TDS, प्रतिदानं च',
    lede='यदि सम्पूर्णवर्षं भवान् अनिवासी (non-resident) आसीत्, भारतीयशेयराणि म्यूचुअलफण्ड-एककानि वा विक्रीतवान्, तर्हि प्रकारानुसारं स्वलाभान्, अन्यं भारतीयायं, TDS च लिखतु। अनिवासिरूपेण करः, तावत्-आययुक्तस्य निवासिनः करः, प्रतिदानं लभ्यते वा करः शिष्यते वा इति द्रक्ष्यति।',
    small=('करवर्षम् {ty}, सम्पूर्णवर्षम् अनिवासी व्यक्तिः, लाभाः पूर्वमेव रूप्यकेषु गणिताः, करसन्धेः (treaty) कोऽपि उपशमः नास्ति। अधिभारः (surcharge) 4% उपकरः (cess) च अन्तर्भूतौ। निवासिनः अङ्कः 60 वर्षेभ्यः न्यूनवयस्कस्य निवासिनः।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('अनिवासिनः करः कथं गण्यते', [
            ('दराः निवासिनः इव: सूचीबद्धशेयर-इक्विटीफण्डानाम् अल्पकालिकलाभः {st} (धारा 196); दीर्घकालिकलाभे वर्षस्य {ex} अधिकभागे {lt} (धारा 198); अन्ये दीर्घकालिकलाभाः {lt} (धारा 197); शेषाः अल्पकालिकलाभाः स्लैब-दरेण।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'लाभेषु मूलछूटः नास्ति: धाराः 196(2), 197(2), 198(3) च अप्रयुक्तया मूलछूटसीमया एतान् लाभान् न्यूनीकर्तुं सुविधां केवलं “निवासिने व्यक्तये हिन्दु-अविभक्तकुटुम्बाय वा” ददति।',
            'रिबेटः नास्ति: धारा 156 “भारते निवासिनः व्यक्तेः” कृते, अतः अनिवासी कस्याम् अपि व्यवस्थायाम् एतं न लभते।',
            'बृहत्-आये अधिभारः (surcharge), एतेषु लाभेषु कदापि 15% अधिकः न, ततः 4% स्वास्थ्य-शिक्षा-उपकरः (cess)।',
            'TDS करात् न्यूनीक्रियते। यदि भवतः करात् अधिकं TDS कर्तितम्, तर्हि अधिकं धनं केवलं विवरणी (ITR-2) प्रस्तुत्य एव प्रत्यागच्छति।',
        ]),
        ('अनिवासिनि TDS', [
            ('वित्त-अधिनियमः, 2026, प्रथमानुसूची, भागः II: धारा 196 अल्पकालिकलाभे {st}, दीर्घकालिकलाभे {lt} (धारा 198 लाभे केवलं {ex} अधिके), NRO-व्याजसदृशे अन्यस्मिन् आये {top}, अधिभारः उपकरः च सह।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'प्रत्येकः दाता केवलं स्वभुगतानेषु TDS गणयति, अतः Form 168 (पुरातनं Form 26AS) इत्यस्य योगः भवतः वार्षिककरात् भिन्नः भवितुम् अर्हति।',
        ]),
        ('इदं पृष्ठं किं न करोति', [
            'इदं प्रत्येकं लाभं पृथक् न गणयति: शेयर-म्यूचुअलफण्ड-गणकं, स्वदलालस्य विवरणं वा उपयुज्य, अत्र योगराशीन् लिखतु।',
            'इदं लाभं विदेशीमुद्रायां न परिवर्तयति। अनिवासिनः कृते भारतीयकम्पनीशेयरेषु लाभः, सूचीबद्ध-इक्विटीशेयराणि विहाय, यया विदेशीमुद्रया शेयराणि क्रीतानि तस्याम् एव गण्यते (धारा 72(6))। तदर्थम् एकं गणकम् आगमिष्यति।',
            'इदं कमपि करसन्धिं (treaty) न प्रयुङ्क्ते; भवतः देशेन सह सन्धिः केषुचित् लाभेषु करं न्यूनीकर्तुं शक्नोति।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'अस्मिन् वर्षे भवतः करव्यवस्था',
    'Non-residents can choose either. The new regime is the default':
        'अनिवासिनः कामपि चेतुं शक्नुवन्ति। नूतनव्यवस्था स्वतः प्रवर्तते',
    'Your gains in the year, after costs':
        'वर्षे भवतः लाभाः, व्ययं न्यूनीकृत्य',
    'Short-term gains: listed shares and equity funds':
        'अल्पकालिकलाभाः: सूचीबद्धशेयराणि इक्विटीफण्डाः च',
    'Long-term gains: listed shares and equity funds':
        'दीर्घकालिकलाभाः: सूचीबद्धशेयराणि इक्विटीफण्डाः च',
    'Short-term gains taxed at slab rates':
        'स्लैब-दरेण करयुक्ताः अल्पकालिकलाभाः',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'हानिं ऋणचिह्नेन सह लिखतु। लाभान् स्वदलालस्य फण्डगृहस्य वा मूलधनलाभविवरणात् स्वीकरोतु।',
    'Your other Indian income and TDS':
        'भवतः अन्यः भारतीयायः TDS च',
    'Other Indian income':
        'अन्यः भारतीयायः',
    'TDS deducted in the year':
        'वर्षे कर्तितं TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'सर्वम्, Form 168 (पुरातनं Form 26AS) भवतः AIS वा इत्यस्मात्',
    'Advance or self-assessment tax paid':
        'दत्तः अग्रिमकरः स्वनिर्धारणकरः वा',
    'Losses from earlier years':
        'पूर्ववर्षाणां हानयः',
    'Short-term loss brought forward':
        'अग्रे आनीता अल्पकालिकहानिः',
    'Long-term loss brought forward':
        'अग्रे आनीता दीर्घकालिकहानिः',
    'Enter your gains to see the tax and the refund.':
        'करं प्रतिदानं च द्रष्टुं स्वलाभान् लिखतु।',
    'Your tax and TDS':
        'भवतः करः TDS च',
    'Work out the gain on each share sale':
        'प्रत्येकस्य शेयर-विक्रयस्य लाभं गणयतु',
    'Work out the gain on each fund redemption':
        'प्रत्येकस्य फण्ड-मोचनस्य लाभं गणयतु',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'प्रतिदानं शेषकरं वा द्रष्टुं Form 168 (पुरातनं Form 26AS) AIS वा इत्यस्मात् TDS लिखतु।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>भवतः TDS भवतः करेण सर्वथा समम्</em>',
    'Your TDS covers your tax exactly':
        'भवतः TDS भवतः करेण सर्वथा समम्',
    'Short-term gains, listed shares and equity funds':
        'अल्पकालिकलाभाः, सूचीबद्धशेयराणि इक्विटीफण्डाः च',
    'Short-term gains at slab rates':
        'स्लैब-दरस्य अल्पकालिकलाभाः',
    'Long-term gains, listed shares and equity funds':
        'दीर्घकालिकलाभाः, सूचीबद्धशेयराणि इक्विटीफण्डाः च',
    'Of which tax-free':
        'तेषु करमुक्ताः',
    'Tax as a non-resident':
        'अनिवासिरूपेण करः',
    'TDS and tax paid':
        'TDS दत्तः करः च',
    'Balance to pay':
        'देयः शेषः',
    'A resident with the same income would pay':
        'तावत्-आययुक्तः निवासी एतावन्तं करं दद्यात्',
    'TDS on these gains at the Part II rates (estimate)':
        'भागस्य II दरेषु एतेषु लाभेषु TDS (अनुमानम्)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'प्रतिदानं केवलं विवरण्या एव लभ्यते: वर्षस्य ITR-2 प्रस्तौतु, सर्वं TDS Form 168 (पुरातनं Form 26AS) इत्यत्र दृश्यते वा इति परीक्षताम्।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'शेषकरं विवरणीप्रस्तुतेः पूर्वं स्वनिर्धारणकररूपेण, वर्षमध्ये अग्रिमकररूपेण वा ददातु: विलम्बेन दत्ते करे व्याजं लगितुम् अर्हति।',
    'Losses set off':
        'हानिसमायोजनम्',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्पकालिकहानिः कस्मात् अपि लाभात् न्यूनीभवति, दीर्घकालिकहानिः केवलं दीर्घकालिकलाभात्',
    'Other Indian income and short-term gains at slab rates':
        'अन्यः भारतीयायः स्लैब-दरस्य अल्पकालिकलाभाः च',
    'No rebate for a non-resident':
        'अनिवासिने रिबेटः नास्ति',
    'Tax-free long-term gains':
        'करमुक्ताः दीर्घकालिकलाभाः',
    'Tax at special rates':
        'विशेषदरेषु करः',
    'On a larger income, capped on these gains':
        'बृहत्-आये, एतेषु लाभेषु सीमया सह',
    'Health and education cess':
        'स्वास्थ्य-शिक्षा-उपकरः (cess)',
    'On the tax and surcharge':
        'करे अधिभारे च',
    'Less TDS and tax paid':
        'न्यूनीकरोतु: TDS दत्तः करः च',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'लाभाः यथा भवान् लिखति तथा एव रूप्यकेषु गृह्यन्ते। भारतीयकम्पनीशेयरेषु अनिवासिनः लाभः, सूचीबद्ध-इक्विटीशेयराणि विहाय, प्रथमं यया विदेशीमुद्रया तानि क्रीतानि तस्यां गण्यते (धारा 72(6)); तदर्थम् एकं गणकम् आगमिष्यति।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 मासान् न्यूनं वा धृतानि, विक्रये STT दत्तम्। करः $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 मासेभ्यः अधिकं धृतानि, STT दत्तम्। $3 अधिकभागे $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'असूचीबद्धशेयराणि, इक्विटीफण्डान् विहाय अन्ये फण्डाः च, $1 मासेभ्यः अधिकं धृताः। करः $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 मासान् न्यूनं वा धृतानि असूचीबद्धशेयराणि, $2 तः क्रीताः ऋणफण्डाः च'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO-व्याजम्, $1 कर्तनानन्तरं भाटकम्, लाभांशः'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अनिवासिरूपेण भवतः करः: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'प्राप्यं TDS-प्रतिदानम्: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अद्यापि देयः करः: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'अनिवासिरूपेण करः: $1। TDS दत्तः करः च: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'लाभेषु मूलछूटः नास्ति: तावत्-आययुक्तस्य निवासिनः एतेभ्यः लाभेभ्यः $1 अप्रयुक्ता मूलछूटः न्यूनीक्रियेत (धाराः 196(2), 197(2), 198(3) च केवलं “निवासिने व्यक्तये हिन्दु-अविभक्तकुटुम्बाय वा”)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'रिबेटः नास्ति: निवासी धारा 156 अनुसारं $1 छूटं लभेत, या केवलं “भारते निवासिनः व्यक्तेः” कृते।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भागस्य II दरेषु दलालः फण्डगृहं वा एतेषु लाभेषु प्रायः $1 TDS कर्तयेत्। वस्तुतः कियत् कर्तितम् इति Form 168 (पुरातनं Form 26AS) इत्यत्र दृश्यते।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'शिष्टा हानिः: $1, निर्धारितदिनाङ्कपर्यन्तं विवरणीं प्रस्तुत्य अग्रे नेतुं शक्यते।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'सूचीबद्धशेयर-इक्विटीफण्डानां दीर्घकालिकलाभस्य प्रथमाः $1 (धारा 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्पकालिकलाभाः $1, दीर्घकालिकाः $2, तेषु मूलछूटं न्यूनीकृत्य विना'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 कृते भारतीयशेयर-फण्डेषु अनिवासिरूपेण मम करः: $2। TDS दत्तः करः च: $3।'),
]
