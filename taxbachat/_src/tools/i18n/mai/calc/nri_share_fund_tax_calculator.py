"""mai page mai/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/nri_share_fund.py (the form and the page) and static/t/nri-share-fund.js (the result).
The rates and the yearly exemption in PAGE come from static/tax.js through taxjs, as on the English page."""
import config as C
from taxjs import F, rupees

from ..ui import SHORT

def _r(x):
    return f"{round(x * 100, 2):g}%"


_ST, _LT, _TOP = _r(F.special["stcg111a"]), _r(F.special["ltcg112a"]), _r(F.slabs[-1][2])
_EX = rupees(F.L["ltcgExempt"]).replace(" lakh", ' लाख')

PAGE = dict(
    name='शेयर आ म्यूचुअल फंड पर NRI क कर',
    title='भारतीय शेयर आ म्यूचुअल फंड पर NRI क कर: कर, TDS आ रिफंड' + " | " + C.SITE_NAME,
    desc="NRI भ' क' भारतीय शेयर वा म्यूचुअल फंड बेचलहुँ? अनिवासीक रूपमे कर, मूल छूट वा रिबेट किएक नहि भेटैत अछि, आ TDS क रिफंड वा बाँकी कर देखू।",
    blurb="भारतीय शेयर आ म्यूचुअल फंडक लाभ पर अनिवासीक कर, लाभ पर मूल छूट सीमा आ रिबेट बिना, TDS सँ मिला क': अहाँक रिफंड वा बाँकी कर।",
    h1='भारतीय शेयर आ म्यूचुअल फंड पर NRI क कर: कर, TDS आ रिफंड',
    lede='जँ भरि साल अहाँ अनिवासी (non-resident) रहलहुँ आ भारतीय शेयर वा म्यूचुअल फंडक यूनिट बेचलहुँ, तँ प्रकारक हिसाबसँ अपन लाभ, आन भारतीय आय आ TDS भरू। अहाँकेँ अनिवासीक रूपमे कर, ओतबे आयबला निवासीक कर, आ रिफंड भेटत कि कर बाँकी अछि, से देखाएत।',
    small=('कर वर्ष {ty}, एहन व्यक्ति जे भरि साल अनिवासी रहलाह, लाभ पहिनहि रुपैयामे निकालल, आ कर संधि (treaty) क कोनो राहत नहि। अधिभार (surcharge) आ 4% उपकर (cess) सम्मिलित अछि। निवासीबला आँकड़ा 60 वर्षसँ कम उमेरक निवासीक अछि।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('अनिवासीक कर कोना निकलैत अछि', [
            ('दर निवासीए जकाँ: सूचीबद्ध शेयर आ इक्विटी फंडक अल्पकालीन लाभ {st} (धारा 196); दीर्घकालीन लाभमे सालक {ex} सँ ऊपरक भाग पर {lt} (धारा 198); आन दीर्घकालीन लाभ {lt} (धारा 197); बाँकी अल्पकालीन लाभ स्लैब दरसँ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'लाभ पर मूल छूट नहि: धारा 196(2), 197(2) आ 198(3) बाँचल मूल छूट सीमासँ ई लाभ घटेबाक सुविधा मात्र “निवासी व्यक्ति वा हिन्दू अविभाजित परिवार” केँ दैत अछि।',
            'रिबेट नहि: धारा 156 “भारतमे निवासी व्यक्ति” लेल अछि, तेँ अनिवासीकेँ कोनो व्यवस्थामे ई नहि भेटैत अछि।',
            'पैघ आय पर अधिभार (surcharge), एहि लाभ पर कहियो 15% सँ बेसी नहि, तकर बाद 4% स्वास्थ्य आ शिक्षा उपकर (cess)।',
            'TDS करसँ घटैत अछि। जँ अहाँक करसँ बेसी TDS कटल, तँ बेसीक रकम मात्र रिटर्न (ITR-2) भरलापर घुरैत अछि।',
        ]),
        ('अनिवासी पर TDS', [
            ('वित्त अधिनियम, 2026, पहिल अनुसूची, भाग II: धारा 196 क अल्पकालीन लाभ पर {st}, दीर्घकालीन लाभ पर {lt} (धारा 198 बला पर मात्र {ex} सँ ऊपर), NRO ब्याज सन आन आय पर {top}, संगहि अधिभार आ उपकर।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            "सभ भुगतान करयबला मात्र अपन भुगतान पर TDS निकालैत अछि, तेँ Form 168 (पुरान Form 26AS) क जोड़ अहाँक भरि सालक करसँ अलग भ' सकैत अछि।",
        ]),
        ('ई पन्ना की नहि करैत अछि', [
            'ई सभ लाभ अलग-अलग नहि निकालैत अछि: शेयर वा म्यूचुअल फंड कैलकुलेटर, वा अपन ब्रोकरक स्टेटमेंट उपयोग करू, आ एतय कुल रकम भरू।',
            'ई लाभकेँ विदेशी मुद्रामे नहि बदलैत अछि। अनिवासी लेल भारतीय कंपनीक शेयर पर लाभ, सूचीबद्ध इक्विटी शेयर छोड़ि, ओही विदेशी मुद्रामे निकलैत अछि जाहिसँ शेयर कीनल गेल छल (धारा 72(6))। एहि लेल एकटा कैलकुलेटर आबय बला अछि।',
            'ई कोनो कर संधि (treaty) लागू नहि करैत अछि; अहाँक देशक संग संधि किछु लाभ पर कर घटा सकैत अछि।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'एहि साल लेल अहाँक कर व्यवस्था',
    'Non-residents can choose either. The new regime is the default':
        'अनिवासी कोनो चुनि सकैत छथि। नव व्यवस्था अपने लागू होइत अछि',
    'Your gains in the year, after costs':
        "सालमे अहाँक लाभ, खर्च घटा क'",
    'Short-term gains: listed shares and equity funds':
        'अल्पकालीन लाभ: सूचीबद्ध शेयर आ इक्विटी फंड',
    'Long-term gains: listed shares and equity funds':
        'दीर्घकालीन लाभ: सूचीबद्ध शेयर आ इक्विटी फंड',
    'Short-term gains taxed at slab rates':
        'स्लैब दरसँ कर लागय बला अल्पकालीन लाभ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'घाटा माइनसक निशानक संग भरू। लाभ अपन ब्रोकर वा फंड हाउसक पूँजीगत लाभ स्टेटमेंटसँ लिअ।',
    'Your other Indian income and TDS':
        'अहाँक आन भारतीय आय आ TDS',
    'Other Indian income':
        'आन भारतीय आय',
    'TDS deducted in the year':
        'सालमे कटल TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'सभटा, Form 168 (पुरान Form 26AS) वा अहाँक AIS सँ',
    'Advance or self-assessment tax paid':
        'जमा कएल अग्रिम कर वा स्व-निर्धारण कर',
    'Losses from earlier years':
        'पछिला सालक घाटा',
    'Short-term loss brought forward':
        'आगाँ आनल अल्पकालीन घाटा',
    'Long-term loss brought forward':
        'आगाँ आनल दीर्घकालीन घाटा',
    'Enter your gains to see the tax and the refund.':
        'कर आ रिफंड देखबाक लेल अपन लाभ भरू।',
    'Your tax and TDS':
        'अहाँक कर आ TDS',
    'Work out the gain on each share sale':
        'सभ शेयर बिक्रीक लाभ निकालू',
    'Work out the gain on each fund redemption':
        'सभ फंड रिडेम्प्शनक लाभ निकालू',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'रिफंड वा बाँकी कर देखबाक लेल Form 168 (पुरान Form 26AS) वा AIS सँ TDS भरू।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>अहाँक TDS अहाँक करक ठीक बराबर अछि</em>',
    'Your TDS covers your tax exactly':
        'अहाँक TDS अहाँक करक ठीक बराबर अछि',
    'Short-term gains, listed shares and equity funds':
        'अल्पकालीन लाभ, सूचीबद्ध शेयर आ इक्विटी फंड',
    'Short-term gains at slab rates':
        'स्लैब दरबला अल्पकालीन लाभ',
    'Long-term gains, listed shares and equity funds':
        'दीर्घकालीन लाभ, सूचीबद्ध शेयर आ इक्विटी फंड',
    'Of which tax-free':
        'एहिमेसँ कर-मुक्त',
    'Tax as a non-resident':
        'अनिवासीक रूपमे कर',
    'TDS and tax paid':
        'TDS आ जमा कएल कर',
    'Balance to pay':
        'जमा करब बाँकी',
    'A resident with the same income would pay':
        'ओतबे आयबला निवासी एतेक कर दितथि',
    'TDS on these gains at the Part II rates (estimate)':
        'भाग II क दर पर एहि लाभ पर TDS (अनुमान)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'रिफंड मात्र रिटर्नसँ भेटैत अछि: सालक ITR-2 भरू आ जाँचि लिअ जे सभटा TDS Form 168 (पुरान Form 26AS) मे देखाइत अछि।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'बाँकी कर रिटर्न भरबासँ पहिने स्व-निर्धारण करक रूपमे, वा साल भरिमे अग्रिम करक रूपमे जमा करू: देरीसँ जमा कएल कर पर ब्याज लागि सकैत अछि।',
    'Losses set off':
        'घाटाक समायोजन',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्पकालीन घाटा कोनो लाभसँ घटैत अछि, दीर्घकालीन घाटा मात्र दीर्घकालीन लाभसँ',
    'Other Indian income and short-term gains at slab rates':
        'आन भारतीय आय आ स्लैब दरबला अल्पकालीन लाभ',
    'No rebate for a non-resident':
        'अनिवासीकेँ रिबेट नहि',
    'Tax-free long-term gains':
        'कर-मुक्त दीर्घकालीन लाभ',
    'Tax at special rates':
        'विशेष दर पर कर',
    'On a larger income, capped on these gains':
        'पैघ आय पर, एहि लाभ पर सीमाक संग',
    'Health and education cess':
        'स्वास्थ्य आ शिक्षा उपकर (cess)',
    'On the tax and surcharge':
        'कर आ अधिभार पर',
    'Less TDS and tax paid':
        'घटाउ: TDS आ जमा कएल कर',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'लाभ रुपैयामे ओहिना लेल जाइत अछि जेना अहाँ भरैत छी। भारतीय कंपनीक शेयर पर अनिवासीक लाभ, सूचीबद्ध इक्विटी शेयर छोड़ि, पहिने ओहि विदेशी मुद्रामे निकालल जाइत अछि जाहिसँ ओ कीनल गेल छल (धारा 72(6)); एहि लेल एकटा कैलकुलेटर आबय बला अछि।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 मास वा कम राखल, बिक्री पर STT भरल। कर $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 माससँ बेसी राखल, STT भरल। $3 सँ ऊपरक भाग पर $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'असूचीबद्ध शेयर, आ इक्विटी फंडक अतिरिक्त आन फंड, $1 माससँ बेसी राखल। कर $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 मास वा कम राखल असूचीबद्ध शेयर, आ $2 सँ कीनल डेट फंड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ब्याज, $1 कटौतीक बाद भाड़ा, लाभांश'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अनिवासीक रूपमे अहाँक कर: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS क रिफंड भेटत: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'एखनो जमा करब बाँकी कर: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'अनिवासीक रूपमे कर: $1। TDS आ जमा कएल कर: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'लाभ पर मूल छूट नहि: ओतबे आयबला निवासीक एहि लाभसँ $1 बाँचल मूल छूट घटि जाइत (धारा 196(2), 197(2) आ 198(3) मात्र “निवासी व्यक्ति वा हिन्दू अविभाजित परिवार” लेल अछि)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'रिबेट नहि: निवासीकेँ धारा 156 क अंतर्गत $1 क छूट भेटितनि, जे मात्र “भारतमे निवासी व्यक्ति” लेल अछि।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भाग II क दर पर ब्रोकर वा फंड हाउस एहि लाभ पर साधारणतः करीब $1 TDS काटत। वास्तवमे कतेक कटल, से Form 168 (पुरान Form 26AS) मे देखाइत अछि।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     "बाँचल घाटा: $1, जँ अहाँ रिटर्न नियत तिथि धरि भरी तँ आगाँ ल' जाएल जा सकैत अछि।"),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'सूचीबद्ध शेयर आ इक्विटी फंडक दीर्घकालीन लाभक पहिल $1 (धारा 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्पकालीन लाभ $1, दीर्घकालीन $2, एहि पर मूल छूट घटौने बिना'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 लेल भारतीय शेयर आ फंड पर अनिवासीक रूपमे हमर कर: $2। TDS आ जमा कएल कर: $3।'),
]
