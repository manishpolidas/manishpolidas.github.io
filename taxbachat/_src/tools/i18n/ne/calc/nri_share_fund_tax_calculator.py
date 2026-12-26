"""ne page ne/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    name='सेयर र म्युचुअल फन्डमा NRI को कर',
    title='भारतीय सेयर र म्युचुअल फन्डमा NRI को कर: कर, TDS र रिफन्ड' + " | " + C.SITE_NAME,
    desc='NRI भएर भारतीय सेयर वा म्युचुअल फन्ड बेच्नुभयो? गैरआवासीयको रूपमा कर, आधारभूत छुट वा रिबेट किन छैन, र TDS को रिफन्ड वा बाँकी कर हेर्नुहोस्।',
    blurb='भारतीय सेयर र म्युचुअल फन्डको लाभमा गैरआवासीयको कर, लाभमा आधारभूत छुट सीमा र रिबेटबिना, TDS सँग मिलाएर: तपाईंको रिफन्ड वा बाँकी कर।',
    h1='भारतीय सेयर र म्युचुअल फन्डमा NRI को कर: कर, TDS र रिफन्ड',
    lede='वर्षभरि तपाईं गैरआवासीय (non-resident) रहनुभयो र भारतीय सेयर वा म्युचुअल फन्डका युनिट बेच्नुभयो भने, प्रकारअनुसार आफ्नो लाभ, अन्य भारतीय आय र TDS भर्नुहोस्। तपाईंले गैरआवासीयको रूपमा कर, उत्ति नै आय भएको आवासीयको कर, र रिफन्ड पाउनुहुन्छ कि कर बाँकी छ भन्ने देख्नुहुनेछ।',
    small=('कर वर्ष {ty}, वर्षभरि गैरआवासीय रहेको व्यक्ति, लाभ पहिल्यै रुपैयाँमा निकालिएको, र कर सन्धि (treaty) को कुनै राहत छैन। अधिभार (surcharge) र 4% उपकर (cess) समावेश छन्। आवासीयको अङ्क 60 वर्षभन्दा कम उमेरको आवासीयको हो।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('गैरआवासीयको कर कसरी निस्कन्छ', [
            ('दर आवासीयकै जस्तो: सूचीकृत सेयर र इक्विटी फन्डको अल्पकालीन लाभ {st} (धारा 196); दीर्घकालीन लाभमा वर्षको {ex} भन्दा माथिको भागमा {lt} (धारा 198); अन्य दीर्घकालीन लाभ {lt} (धारा 197); बाँकी अल्पकालीन लाभ स्ल्याबको दरमा।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'लाभमा आधारभूत छुट छैन: धारा 196(2), 197(2) र 198(3) ले नचलाइएको आधारभूत छुट सीमाले यी लाभ घटाउने सुविधा “आवासीय व्यक्ति वा हिन्दु अविभाजित परिवार” लाई मात्र दिन्छन्।',
            'रिबेट छैन: धारा 156 “भारतमा आवासीय व्यक्ति” का लागि हो, त्यसैले गैरआवासीयले कुनै पनि व्यवस्थामा यो पाउँदैन।',
            'ठूलो आयमा अधिभार (surcharge), यी लाभमा कहिल्यै 15% भन्दा बढी होइन, त्यसपछि 4% स्वास्थ्य र शिक्षा उपकर (cess)।',
            'TDS करबाट घट्छ। तपाईंको करभन्दा बढी TDS काटिएको भए, बढी रकम रिटर्न (ITR-2) भरेपछि मात्र फिर्ता आउँछ।',
        ]),
        ('गैरआवासीयमा TDS', [
            ('वित्त ऐन, 2026, पहिलो अनुसूची, भाग II: धारा 196 को अल्पकालीन लाभमा {st}, दीर्घकालीन लाभमा {lt} (धारा 198 को लाभमा {ex} भन्दा माथि मात्र), NRO ब्याज जस्ता अन्य आयमा {top}, साथमा अधिभार र उपकर।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'हरेक भुक्तानीकर्ताले आफ्नो भुक्तानीमा मात्र TDS निकाल्छ, त्यसैले Form 168 (पुरानो Form 26AS) को जम्मा तपाईंको वर्षभरिको करभन्दा फरक हुन सक्छ।',
        ]),
        ('यो पृष्ठले के गर्दैन', [
            'यसले हरेक लाभ छुट्टै निकाल्दैन: सेयर वा म्युचुअल फन्ड क्याल्कुलेटर, वा आफ्नो ब्रोकरको स्टेटमेन्ट प्रयोग गर्नुहोस्, र यहाँ जम्मा रकम भर्नुहोस्।',
            'यसले लाभलाई विदेशी मुद्रामा बदल्दैन। गैरआवासीयका लागि भारतीय कम्पनीको सेयरमा लाभ, सूचीकृत इक्विटी सेयरबाहेक, जुन विदेशी मुद्राले सेयर किनिएको थियो त्यसैमा निकालिन्छ (धारा 72(6))। त्यसका लागि एउटा क्याल्कुलेटर आउँदै छ।',
            'यसले कुनै कर सन्धि (treaty) लागू गर्दैन; तपाईंको देशसँगको सन्धिले केही लाभमा कर घटाउन सक्छ।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'यस वर्षका लागि तपाईंको कर व्यवस्था',
    'Non-residents can choose either. The new regime is the default':
        'गैरआवासीयले जुनसुकै छान्न सक्छन्। नयाँ व्यवस्था आफैँ लागू हुन्छ',
    'Your gains in the year, after costs':
        'वर्षमा तपाईंको लाभ, खर्च घटाएर',
    'Short-term gains: listed shares and equity funds':
        'अल्पकालीन लाभ: सूचीकृत सेयर र इक्विटी फन्ड',
    'Long-term gains: listed shares and equity funds':
        'दीर्घकालीन लाभ: सूचीकृत सेयर र इक्विटी फन्ड',
    'Short-term gains taxed at slab rates':
        'स्ल्याबको दरमा कर लाग्ने अल्पकालीन लाभ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'घाटा माइनस चिन्हसहित भर्नुहोस्। लाभ आफ्नो ब्रोकर वा फन्ड हाउसको पुँजीगत लाभ स्टेटमेन्टबाट लिनुहोस्।',
    'Your other Indian income and TDS':
        'तपाईंको अन्य भारतीय आय र TDS',
    'Other Indian income':
        'अन्य भारतीय आय',
    'TDS deducted in the year':
        'वर्षमा काटिएको TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'सबै, Form 168 (पुरानो Form 26AS) वा तपाईंको AIS बाट',
    'Advance or self-assessment tax paid':
        'तिरेको अग्रिम कर वा स्व-निर्धारण कर',
    'Losses from earlier years':
        'अघिल्ला वर्षका घाटा',
    'Short-term loss brought forward':
        'अगाडि ल्याइएको अल्पकालीन घाटा',
    'Long-term loss brought forward':
        'अगाडि ल्याइएको दीर्घकालीन घाटा',
    'Enter your gains to see the tax and the refund.':
        'कर र रिफन्ड हेर्न आफ्नो लाभ भर्नुहोस्।',
    'Your tax and TDS':
        'तपाईंको कर र TDS',
    'Work out the gain on each share sale':
        'हरेक सेयर बिक्रीको लाभ निकाल्नुहोस्',
    'Work out the gain on each fund redemption':
        'हरेक फन्ड रिडेम्प्सनको लाभ निकाल्नुहोस्',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'रिफन्ड वा बाँकी कर हेर्न Form 168 (पुरानो Form 26AS) वा AIS बाट TDS भर्नुहोस्।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>तपाईंको TDS तपाईंको करसँग ठ्याक्कै बराबर छ</em>',
    'Your TDS covers your tax exactly':
        'तपाईंको TDS तपाईंको करसँग ठ्याक्कै बराबर छ',
    'Short-term gains, listed shares and equity funds':
        'अल्पकालीन लाभ, सूचीकृत सेयर र इक्विटी फन्ड',
    'Short-term gains at slab rates':
        'स्ल्याब दरको अल्पकालीन लाभ',
    'Long-term gains, listed shares and equity funds':
        'दीर्घकालीन लाभ, सूचीकृत सेयर र इक्विटी फन्ड',
    'Of which tax-free':
        'यसमध्ये करमुक्त',
    'Tax as a non-resident':
        'गैरआवासीयको रूपमा कर',
    'TDS and tax paid':
        'TDS र तिरेको कर',
    'Balance to pay':
        'तिर्न बाँकी',
    'A resident with the same income would pay':
        'उत्ति नै आय भएको आवासीयले तिर्ने कर',
    'TDS on these gains at the Part II rates (estimate)':
        'भाग II को दरमा यी लाभमा TDS (अनुमान)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'रिफन्ड रिटर्नबाट मात्र आउँछ: वर्षको ITR-2 भर्नुहोस् र सबै TDS Form 168 (पुरानो Form 26AS) मा देखिन्छ कि जाँच्नुहोस्।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'बाँकी कर रिटर्न भर्नुअघि स्व-निर्धारण करको रूपमा, वा वर्षभित्र अग्रिम करको रूपमा तिर्नुहोस्: ढिला तिरेको करमा ब्याज लाग्न सक्छ।',
    'Losses set off':
        'घाटा समायोजन',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्पकालीन घाटा जुनसुकै लाभबाट घट्छ, दीर्घकालीन घाटा दीर्घकालीन लाभबाट मात्र',
    'Other Indian income and short-term gains at slab rates':
        'अन्य भारतीय आय र स्ल्याब दरको अल्पकालीन लाभ',
    'No rebate for a non-resident':
        'गैरआवासीयलाई रिबेट छैन',
    'Tax-free long-term gains':
        'करमुक्त दीर्घकालीन लाभ',
    'Tax at special rates':
        'विशेष दरमा कर',
    'On a larger income, capped on these gains':
        'ठूलो आयमा, यी लाभमा सीमासहित',
    'Health and education cess':
        'स्वास्थ्य र शिक्षा उपकर (cess)',
    'On the tax and surcharge':
        'कर र अधिभारमा',
    'Less TDS and tax paid':
        'घटाउ: TDS र तिरेको कर',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'लाभ तपाईंले भरेजस्तै रुपैयाँमा लिइन्छ। भारतीय कम्पनीको सेयरमा गैरआवासीयको लाभ, सूचीकृत इक्विटी सेयरबाहेक, पहिले जुन विदेशी मुद्राले ती किनिएका थिए त्यसमा निकालिन्छ (धारा 72(6)); त्यसका लागि एउटा क्याल्कुलेटर आउँदै छ।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 महिना वा कम राखिएको, बिक्रीमा STT तिरेको। कर $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 महिनाभन्दा बढी राखिएको, STT तिरेको। $3 भन्दा माथिको भागमा $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'असूचीकृत सेयर, र इक्विटी फन्डबाहेकका अन्य फन्ड, $1 महिनाभन्दा बढी राखिएको। कर $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 महिना वा कम राखिएका असूचीकृत सेयर, र $2 देखि किनिएका डेट फन्ड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ब्याज, $1 कट्टीपछिको भाडा, लाभांश'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'गैरआवासीयको रूपमा तपाईंको कर: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'पाउनुपर्ने TDS रिफन्ड: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अझै तिर्न बाँकी कर: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'गैरआवासीयको रूपमा कर: $1। TDS र तिरेको कर: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'लाभमा आधारभूत छुट छैन: उत्ति नै आय भएको आवासीयको यी लाभबाट $1 नचलाइएको आधारभूत छुट घट्थ्यो (धारा 196(2), 197(2) र 198(3) “आवासीय व्यक्ति वा हिन्दु अविभाजित परिवार” का लागि मात्र हुन्)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'रिबेट छैन: आवासीयले धारा 156 अन्तर्गत $1 छुट पाउँथ्यो, जुन “भारतमा आवासीय व्यक्ति” का लागि मात्र हो।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भाग II को दरमा ब्रोकर वा फन्ड हाउसले यी लाभमा सामान्यतया करिब $1 TDS काट्छ। वास्तवमा कति काटियो भन्ने Form 168 (पुरानो Form 26AS) मा देखिन्छ।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'बाँकी घाटा: $1, तोकिएको मितिभित्र रिटर्न भरे अगाडि लैजान सकिन्छ।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'सूचीकृत सेयर र इक्विटी फन्डको दीर्घकालीन लाभको पहिलो $1 (धारा 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्पकालीन लाभ $1, दीर्घकालीन $2, तिनमा आधारभूत छुट नघटाई'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 का लागि भारतीय सेयर र फन्डमा गैरआवासीयको रूपमा मेरो कर: $2। TDS र तिरेको कर: $3।'),
]
