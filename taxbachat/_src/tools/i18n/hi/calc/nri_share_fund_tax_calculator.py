"""hi page hi/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    name='NRI के शेयर और म्यूचुअल फ़ंड पर कर',
    title='भारतीय शेयर और म्यूचुअल फ़ंड पर NRI का कर: कर, TDS और रिफ़ंड' + " | " + C.SITE_NAME,
    desc='NRI हैं और भारतीय शेयर या म्यूचुअल फ़ंड बेचे? अनिवासी के तौर पर कर देखें, मूल छूट और रिबेट क्यों नहीं मिलती, और TDS का रिफ़ंड या बाक़ी कर।',
    blurb='भारतीय शेयरों और म्यूचुअल फ़ंड के लाभ पर अनिवासी का कर, लाभ पर मूल छूट सीमा और रिबेट के बिना, TDS से मिलाकर: आपका रिफ़ंड या बाक़ी कर।',
    h1='भारतीय शेयर और म्यूचुअल फ़ंड पर NRI का कर: कर, TDS और रिफ़ंड',
    lede='अगर साल भर आप अनिवासी (non-resident) रहे और भारतीय शेयर या म्यूचुअल फ़ंड की यूनिटें बेचीं, तो अपने लाभ प्रकार के हिसाब से, अपनी दूसरी भारतीय आय और TDS डालें। आपको अनिवासी के तौर पर कर, उतनी ही आय वाले निवासी का कर, और यह दिखेगा कि रिफ़ंड मिलना है या कर बाक़ी है।',
    small=('कर वर्ष {ty}, ऐसा व्यक्ति जो साल भर अनिवासी रहा, लाभ पहले से रुपयों में निकाले हुए, और कर संधि (treaty) की कोई राहत नहीं। अधिभार (surcharge) और 4% उपकर (cess) शामिल हैं। निवासी वाला आँकड़ा 60 साल से कम उम्र के निवासी का है।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('अनिवासी के लिए कर कैसे निकलता है', [
            ('दरें निवासी जैसी ही: सूचीबद्ध शेयरों और इक्विटी फ़ंड का अल्पकालिक लाभ {st} (धारा 196); दीर्घकालिक लाभ साल के {ex} से ऊपर के हिस्से पर {lt} (धारा 198); दूसरा दीर्घकालिक लाभ {lt} (धारा 197); बाक़ी अल्पकालिक लाभ स्लैब दर पर।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'लाभ पर मूल छूट नहीं: धारा 196(2), 197(2) और 198(3) बची हुई मूल छूट सीमा को इन लाभों से घटाने की सुविधा सिर्फ़ “निवासी व्यक्ति या हिंदू अविभाजित परिवार” को देती हैं।',
            'कोई रिबेट नहीं: धारा 156 “भारत में निवासी व्यक्ति” के लिए है, इसलिए अनिवासी को किसी भी व्यवस्था में यह नहीं मिलती।',
            'बड़ी आय पर अधिभार (surcharge), इन लाभों पर कभी 15% से ज़्यादा नहीं, फिर 4% स्वास्थ्य और शिक्षा उपकर (cess)।',
            'TDS कर में से घटता है। अगर आपके कर से ज़्यादा TDS कटा, तो बाक़ी रक़म सिर्फ़ रिटर्न (ITR-2) भरने पर वापस मिलती है।',
        ]),
        ('अनिवासी पर TDS', [
            ('वित्त अधिनियम, 2026, पहली अनुसूची, भाग II: धारा 196 के अल्पकालिक लाभ पर {st}, दीर्घकालिक लाभ पर {lt} (धारा 198 वाले पर सिर्फ़ {ex} से ऊपर), NRO ब्याज जैसी दूसरी आय पर {top}, साथ में अधिभार और उपकर।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'हर भुगतान करने वाला अपने भुगतान पर ही TDS निकालता है, इसलिए Form 168 (पुराना Form 26AS) का जोड़ आपके साल भर के कर से अलग हो सकता है।',
        ]),
        ('यह पन्ना क्या नहीं करता', [
            'यह हर लाभ अलग से नहीं निकालता: शेयर या म्यूचुअल फ़ंड कैलकुलेटर, या अपने ब्रोकर का स्टेटमेंट इस्तेमाल करें, और यहाँ कुल रक़में डालें।',
            'यह लाभ को विदेशी मुद्रा में नहीं बदलता। अनिवासी के लिए भारतीय कंपनी के शेयरों पर लाभ, सूचीबद्ध इक्विटी शेयरों को छोड़कर, उसी विदेशी मुद्रा में निकलता है जिससे शेयर ख़रीदे गए थे (धारा 72(6))। इसके लिए एक कैलकुलेटर आने वाला है।',
            'यह कर संधि (treaty) लागू नहीं करता; आपके देश के साथ संधि कुछ लाभों पर कर घटा सकती है।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'साल के लिए आपकी कर व्यवस्था',
    'Non-residents can choose either. The new regime is the default':
        'अनिवासी दोनों में से कोई भी चुन सकते हैं। नई व्यवस्था अपने आप लागू होती है',
    'Your gains in the year, after costs':
        'साल में आपके लाभ, ख़र्च घटाकर',
    'Short-term gains: listed shares and equity funds':
        'अल्पकालिक लाभ: सूचीबद्ध शेयर और इक्विटी फ़ंड',
    'Long-term gains: listed shares and equity funds':
        'दीर्घकालिक लाभ: सूचीबद्ध शेयर और इक्विटी फ़ंड',
    'Short-term gains taxed at slab rates':
        'स्लैब दर पर कर वाला अल्पकालिक लाभ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'घाटा माइनस के निशान के साथ डालें। लाभ अपने ब्रोकर या फ़ंड हाउस के पूँजीगत लाभ स्टेटमेंट से लें।',
    'Your other Indian income and TDS':
        'आपकी दूसरी भारतीय आय और TDS',
    'Other Indian income':
        'दूसरी भारतीय आय',
    'TDS deducted in the year':
        'साल में कटा TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'पूरा TDS, Form 168 (पुराना Form 26AS) या आपके AIS से',
    'Advance or self-assessment tax paid':
        'चुकाया गया अग्रिम या स्व-निर्धारण कर',
    'Losses from earlier years':
        'पिछले सालों के घाटे',
    'Short-term loss brought forward':
        'आगे लाया गया अल्पकालिक घाटा',
    'Long-term loss brought forward':
        'आगे लाया गया दीर्घकालिक घाटा',
    'Enter your gains to see the tax and the refund.':
        'कर और रिफ़ंड देखने के लिए अपने लाभ डालें।',
    'Your tax and TDS':
        'आपका कर और TDS',
    'Work out the gain on each share sale':
        'हर शेयर बिक्री का लाभ निकालें',
    'Work out the gain on each fund redemption':
        'हर फ़ंड रिडेम्प्शन का लाभ निकालें',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'रिफ़ंड या बाक़ी कर देखने के लिए Form 168 (पुराना Form 26AS) या अपने AIS से TDS डालें।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>आपका TDS आपके कर के बिल्कुल बराबर है</em>',
    'Your TDS covers your tax exactly':
        'आपका TDS आपके कर के बिल्कुल बराबर है',
    'Short-term gains, listed shares and equity funds':
        'अल्पकालिक लाभ, सूचीबद्ध शेयर और इक्विटी फ़ंड',
    'Short-term gains at slab rates':
        'स्लैब दर वाला अल्पकालिक लाभ',
    'Long-term gains, listed shares and equity funds':
        'दीर्घकालिक लाभ, सूचीबद्ध शेयर और इक्विटी फ़ंड',
    'Of which tax-free':
        'इसमें से कर-मुक्त',
    'Tax as a non-resident':
        'अनिवासी के तौर पर कर',
    'TDS and tax paid':
        'TDS और चुकाया गया कर',
    'Balance to pay':
        'चुकाना बाक़ी',
    'A resident with the same income would pay':
        'उतनी ही आय वाला निवासी इतना कर देता',
    'TDS on these gains at the Part II rates (estimate)':
        'भाग II की दरों पर इन लाभों पर TDS (अनुमान)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'रिफ़ंड सिर्फ़ रिटर्न से मिलता है: साल का ITR-2 भरें और जाँच लें कि सारा TDS Form 168 (पुराना Form 26AS) में दिख रहा है।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'बाक़ी कर रिटर्न भरने से पहले स्व-निर्धारण कर के रूप में, या साल के दौरान अग्रिम कर के रूप में चुकाएँ: देर से चुकाए कर पर ब्याज लग सकता है।',
    'Losses set off':
        'घाटा समायोजन',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्पकालिक घाटा किसी भी लाभ से घटता है, दीर्घकालिक घाटा सिर्फ़ दीर्घकालिक लाभ से',
    'Other Indian income and short-term gains at slab rates':
        'दूसरी भारतीय आय और स्लैब दर वाला अल्पकालिक लाभ',
    'No rebate for a non-resident':
        'अनिवासी को रिबेट नहीं',
    'Tax-free long-term gains':
        'कर-मुक्त दीर्घकालिक लाभ',
    'Tax at special rates':
        'विशेष दरों पर कर',
    'On a larger income, capped on these gains':
        'बड़ी आय पर, इन लाभों पर सीमा के साथ',
    'Health and education cess':
        'स्वास्थ्य और शिक्षा उपकर (cess)',
    'On the tax and surcharge':
        'कर और अधिभार पर',
    'Less TDS and tax paid':
        'घटाएँ: TDS और चुकाया गया कर',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'लाभ रुपयों में वैसे ही लिए जाते हैं जैसे आप डालते हैं। भारतीय कंपनी के शेयरों पर अनिवासी का लाभ, सूचीबद्ध इक्विटी शेयरों को छोड़कर, पहले उस विदेशी मुद्रा में निकाला जाता है जिससे वे ख़रीदे गए थे (धारा 72(6)); इसके लिए एक कैलकुलेटर आने वाला है।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 महीने या कम रखे, बिक्री पर STT भरा। कर $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 महीने से ज़्यादा रखे, STT भरा। $3 से ऊपर के हिस्से पर $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'असूचीबद्ध शेयर, और इक्विटी फ़ंड के अलावा दूसरे फ़ंड, $1 महीने से ज़्यादा रखे। कर $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 महीने या कम रखे असूचीबद्ध शेयर, और $2 से ख़रीदे डेट फ़ंड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ब्याज, $1 की कटौती के बाद किराया, लाभांश'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अनिवासी के तौर पर आपका कर: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS का रिफ़ंड बनता है: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अभी चुकाना बाक़ी कर: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'अनिवासी के तौर पर कर: $1। TDS और चुकाया गया कर: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'लाभ पर मूल छूट नहीं: उतनी ही आय वाले निवासी के इन लाभों में से $1 की बची हुई मूल छूट सीमा घट जाती (धारा 196(2), 197(2) और 198(3) सिर्फ़ “निवासी व्यक्ति या हिंदू अविभाजित परिवार” के लिए हैं)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'कोई रिबेट नहीं: निवासी को धारा 156 के तहत $1 की छूट मिलती, जो सिर्फ़ “भारत में निवासी व्यक्ति” के लिए है।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भाग II की दरों पर कोई ब्रोकर या फ़ंड हाउस इन लाभों पर आम तौर पर लगभग $1 TDS काटेगा। असल में कितना कटा, यह Form 168 (पुराना Form 26AS) में दिखता है।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'बचा घाटा: $1, जो आगे ले जाया जा सकता है अगर आप रिटर्न तय तारीख़ तक भरें।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'सूचीबद्ध शेयरों और इक्विटी फ़ंड के दीर्घकालिक लाभ के पहले $1 (धारा 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्पकालिक लाभ $1, दीर्घकालिक $2, इन पर मूल छूट घटाए बिना'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 के लिए भारतीय शेयरों और फ़ंड पर अनिवासी के तौर पर मेरा कर: $2। TDS और चुकाया गया कर: $3।'),
]
