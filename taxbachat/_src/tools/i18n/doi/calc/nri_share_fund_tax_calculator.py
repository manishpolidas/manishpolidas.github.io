"""doi page doi/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    name='शेयरें ते म्यूचुअल फंडें पर NRI दा टैक्स',
    title='भारती शेयरें ते म्यूचुअल फंडें पर NRI दा टैक्स: टैक्स, TDS ते रिफंड' + " | " + C.SITE_NAME,
    desc='NRI दे तौर पर भारती शेयर जां म्यूचुअल फंड बेचे? गैर-निवासी दे तौर पर टैक्स, मूल छूट जां रिबेट कीऽ नेईं, ते TDS दा रिफंड जां बाकी टैक्स दिक्खो।',
    blurb='भारती शेयरें ते म्यूचुअल फंडें दे लाभ पर गैर-निवासी दा टैक्स, लाभ पर मूल छूट सीमा ते रिबेट दे बगैर, TDS कन्नै मलाइयै: तुंदा रिफंड जां बाकी टैक्स।',
    h1='भारती शेयरें ते म्यूचुअल फंडें पर NRI दा टैक्स: टैक्स, TDS ते रिफंड',
    lede='जेकर सारा ब’रा तुस गैर-निवासी (non-resident) रेह् ते भारती शेयर जां म्यूचुअल फंड दियां यूनिटां बेचियां, तां किस्म मताबक अपने लाभ, होर भारती आमदनी ते TDS भरो। तुसेंगी गैर-निवासी दे तौर पर टैक्स, उन्नी गै आमदनी आह्ले निवासी दा टैक्स, ते रिफंड मिलग जां टैक्स बाकी ऐ, एह् लब्भग।',
    small=('टैक्स ब’रा {ty}, ऐसा माह्नू जेह्ड़ा सारा ब’रा गैर-निवासी रेहा, लाभ पैह्लें गै रपेइयें च कढे दे, ते टैक्स संधि (treaty) दी कोई राहत नेईं। अधिभार (surcharge) ते 4% उपकर (cess) शामल न। निवासी आह्ला अंकड़ा 60 ब’रें शा घट्ट उमर आह्ले निवासी दा ऐ।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('गैर-निवासी दा टैक्स कि’यां निकलदा ऐ', [
            ('दरां निवासी आह्लियां गै: सूचीबद्ध शेयरें ते इक्विटी फंडें दा अल्पकालिक लाभ {st} (धारा 196); दीर्घकालिक लाभ च ब’रे दे {ex} शा उप्पर आह्ले हिस्से पर {lt} (धारा 198); दूए दीर्घकालिक लाभ {lt} (धारा 197); बाकी अल्पकालिक लाभ स्लैब दी दर थमां।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'लाभ पर मूल छूट नेईं: धारा 196(2), 197(2) ते 198(3) बचदी मूल छूट सीमा कन्नै एह् लाभ घटाने दी सहूलत सिर्फ “निवासी माह्नू जां हिंदू अविभाजित परिवार” गी दिंदियां न।',
            'रिबेट नेईं: धारा 156 “भारत च निवासी माह्नू” आस्तै ऐ, इस करी गैर-निवासी गी कुसै बी व्यवस्था च एह् नेईं मिलदी।',
            'बड्डी आमदनी पर अधिभार (surcharge), इनें लाभें पर कदें बी 15% शा मता नेईं, फ्ही 4% सेहत ते शिक्षा उपकर (cess)।',
            'TDS टैक्स चा घटदा ऐ। जेकर तुंदे टैक्स शा मता TDS कटोआ, तां बद्धी रकम सिर्फ रिटर्न (ITR-2) भरने पर बापस मिलदी ऐ।',
        ]),
        ('गैर-निवासी पर TDS', [
            ('वित्त अधिनियम, 2026, पैह्ली अनुसूची, भाग II: धारा 196 दे अल्पकालिक लाभ पर {st}, दीर्घकालिक लाभ पर {lt} (धारा 198 आह्ले पर सिर्फ {ex} शा उप्पर), NRO ब्याज जनेही दूई आमदनी पर {top}, कन्नै अधिभार ते उपकर।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'हर भुगतान करने आह्ला सिर्फ अपने भुगतानें पर TDS कढदा ऐ, इस करी Form 168 (परानी Form 26AS) दा जोड़ तुंदे सारे ब’रे दे टैक्स शा बक्खरा होई सकदा ऐ।',
        ]),
        ('एह् सफा केह् नेईं करदा', [
            'एह् हर लाभ बक्खरा नेईं कढदा: शेयर जां म्यूचुअल फंड कैलकुलेटर, जां अपने ब्रोकर दी स्टेटमेंट बरतो, ते इत्थें कुल रकमां भरो।',
            'एह् लाभ गी विदेशी मुद्रा च नेईं बदलदा। गैर-निवासी आस्तै भारती कंपनी दे शेयरें पर लाभ, सूचीबद्ध इक्विटी शेयरें गी छोड़ियै, उस्सै विदेशी मुद्रा च निकलदा ऐ जिस कन्नै शेयर खरीदे गे हे (धारा 72(6))। इसदे आस्तै इक कैलकुलेटर औने आह्ला ऐ।',
            'एह् कोई टैक्स संधि (treaty) लागू नेईं करदा; तुंदे देश कन्नै संधि किश लाभें पर टैक्स घटाई सकदी ऐ।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'इस ब’रे आस्तै तुंदी टैक्स व्यवस्था',
    'Non-residents can choose either. The new regime is the default':
        'गैर-निवासी कोई बी चुनी सकदे न। नमीं व्यवस्था अपने आप लागू होंदी ऐ',
    'Your gains in the year, after costs':
        'ब’रे च तुंदे लाभ, खर्च घटाइयै',
    'Short-term gains: listed shares and equity funds':
        'अल्पकालिक लाभ: सूचीबद्ध शेयर ते इक्विटी फंड',
    'Long-term gains: listed shares and equity funds':
        'दीर्घकालिक लाभ: सूचीबद्ध शेयर ते इक्विटी फंड',
    'Short-term gains taxed at slab rates':
        'स्लैब दी दर थमां टैक्स आह्ला अल्पकालिक लाभ',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'घाटा माइनस दे नशान कन्नै भरो। लाभ अपने ब्रोकर जां फंड हाउस दी पूंजीगत लाभ स्टेटमेंट थमां लैओ।',
    'Your other Indian income and TDS':
        'तुंदी होर भारती आमदनी ते TDS',
    'Other Indian income':
        'होर भारती आमदनी',
    'TDS deducted in the year':
        'ब’रे च कटोए दा TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'सारा, Form 168 (परानी Form 26AS) जां तुंदे AIS थमां',
    'Advance or self-assessment tax paid':
        'भरेआ गेदा अग्रिम टैक्स जां स्व-निर्धारण टैक्स',
    'Losses from earlier years':
        'पिछले ब’रें दे घाटे',
    'Short-term loss brought forward':
        'अग्गें लाया गेदा अल्पकालिक घाटा',
    'Long-term loss brought forward':
        'अग्गें लाया गेदा दीर्घकालिक घाटा',
    'Enter your gains to see the tax and the refund.':
        'टैक्स ते रिफंड दिक्खने आस्तै अपने लाभ भरो।',
    'Your tax and TDS':
        'तुंदा टैक्स ते TDS',
    'Work out the gain on each share sale':
        'हर शेयर बिक्री दा लाभ कढो',
    'Work out the gain on each fund redemption':
        'हर फंड रिडेम्पशन दा लाभ कढो',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'रिफंड जां बाकी टैक्स दिक्खने आस्तै Form 168 (परानी Form 26AS) जां AIS थमां TDS भरो।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>तुंदा TDS तुंदे टैक्स दे बिल्कुल बराबर ऐ</em>',
    'Your TDS covers your tax exactly':
        'तुंदा TDS तुंदे टैक्स दे बिल्कुल बराबर ऐ',
    'Short-term gains, listed shares and equity funds':
        'अल्पकालिक लाभ, सूचीबद्ध शेयर ते इक्विटी फंड',
    'Short-term gains at slab rates':
        'स्लैब दर आह्ला अल्पकालिक लाभ',
    'Long-term gains, listed shares and equity funds':
        'दीर्घकालिक लाभ, सूचीबद्ध शेयर ते इक्विटी फंड',
    'Of which tax-free':
        'इस चा टैक्स-मुक्त',
    'Tax as a non-resident':
        'गैर-निवासी दे तौर पर टैक्स',
    'TDS and tax paid':
        'TDS ते भरेआ गेदा टैक्स',
    'Balance to pay':
        'भरना बाकी',
    'A resident with the same income would pay':
        'उन्नी गै आमदनी आह्ला निवासी इन्ना टैक्स भरदा',
    'TDS on these gains at the Part II rates (estimate)':
        'भाग II दियें दरें पर इनें लाभें पर TDS (अंदाजा)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'रिफंड सिर्फ रिटर्न राहें मिलदा ऐ: ब’रे दा ITR-2 भरो ते जांची लैओ जे सारा TDS Form 168 (परानी Form 26AS) च लब्भा दा ऐ।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'बाकी टैक्स रिटर्न भरने शा पैह्लें स्व-निर्धारण टैक्स दे तौर पर, जां ब’रे दरान अग्रिम टैक्स दे तौर पर भरो: देरी कन्नै भरे दे टैक्स पर ब्याज लग्गी सकदा ऐ।',
    'Losses set off':
        'घाटे दा समायोजन',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्पकालिक घाटा कुसै बी लाभ चा घटदा ऐ, दीर्घकालिक घाटा सिर्फ दीर्घकालिक लाभ चा',
    'Other Indian income and short-term gains at slab rates':
        'होर भारती आमदनी ते स्लैब दर आह्ला अल्पकालिक लाभ',
    'No rebate for a non-resident':
        'गैर-निवासी गी रिबेट नेईं',
    'Tax-free long-term gains':
        'टैक्स-मुक्त दीर्घकालिक लाभ',
    'Tax at special rates':
        'खास दरें पर टैक्स',
    'On a larger income, capped on these gains':
        'बड्डी आमदनी पर, इनें लाभें पर सीमा कन्नै',
    'Health and education cess':
        'सेहत ते शिक्षा उपकर (cess)',
    'On the tax and surcharge':
        'टैक्स ते अधिभार पर',
    'Less TDS and tax paid':
        'घटाओ: TDS ते भरेआ गेदा टैक्स',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'लाभ रपेइयें च उ’आं गै लैते जंदे न जि’यां तुस भरदे ओ। भारती कंपनी दे शेयरें पर गैर-निवासी दा लाभ, सूचीबद्ध इक्विटी शेयरें गी छोड़ियै, पैह्लें उस विदेशी मुद्रा च कढेआ जंदा ऐ जिस कन्नै ओह् खरीदे गे हे (धारा 72(6)); इसदे आस्तै इक कैलकुलेटर औने आह्ला ऐ।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 म्हीने जां घट्ट रक्खे, बिक्री पर STT भरेआ। टैक्स $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 म्हीनें शा मते रक्खे, STT भरेआ। $3 शा उप्पर आह्ले हिस्से पर $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'गैर-सूचीबद्ध शेयर, ते इक्विटी फंडें दे अलावा दूए फंड, $1 म्हीनें शा मते रक्खे। टैक्स $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 म्हीने जां घट्ट रक्खे गैर-सूचीबद्ध शेयर, ते $2 थमां खरीदे गेदे डेट फंड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO ब्याज, $1 कटौती दे बाद किराया, लाभांश'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'गैर-निवासी दे तौर पर तुंदा टैक्स: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS दा मिलने आह्ला रिफंड: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अजें भरना बाकी टैक्स: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'गैर-निवासी दे तौर पर टैक्स: $1। TDS ते भरेआ गेदा टैक्स: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'लाभ पर मूल छूट नेईं: उन्नी गै आमदनी आह्ले निवासी दे इनें लाभें चा $1 बचदी मूल छूट घटी जंदी (धारा 196(2), 197(2) ते 198(3) सिर्फ “निवासी माह्नू जां हिंदू अविभाजित परिवार” आस्तै न)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'रिबेट नेईं: निवासी गी धारा 156 तैह्त $1 दी छूट मिलदी, जेह्ड़ी सिर्फ “भारत च निवासी माह्नू” आस्तै ऐ।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भाग II दियें दरें पर ब्रोकर जां फंड हाउस इनें लाभें पर आम तौर पर लगभग $1 TDS कटग। असल च किन्ना कटोआ, एह् Form 168 (परानी Form 26AS) च लब्भदा ऐ।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'बचेआ घाटा: $1, जेकर तुस रिटर्न तय तरीक तगर भरो तां अग्गें लेई जाई सकदे ओ।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'सूचीबद्ध शेयरें ते इक्विटी फंडें दे दीर्घकालिक लाभ दे पैह्ले $1 (धारा 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्पकालिक लाभ $1, दीर्घकालिक $2, इनें पर मूल छूट घटाए बगैर'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 आस्तै भारती शेयरें ते फंडें पर गैर-निवासी दे तौर पर मेरा टैक्स: $2। TDS ते भरेआ गेदा टैक्स: $3।'),
]
