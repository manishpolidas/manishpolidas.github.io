"""brx page brx/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    name='शेयार आरो म्युचुयेल फान्डआव NRI नि खाजना',
    title='भारतनि शेयार आरो म्युचुयेल फान्डआव NRI नि खाजना: खाजना, TDS आरो रिफान्ड' + " | " + C.SITE_NAME,
    desc='NRI जानानै भारतनि शेयार एबा म्युचुयेल फान्ड फानखांदों? नन-रेसिडेन्ट जानानै खाजना, बेसिक एक्जेम्सन एबा रिबेट मानो गैया, आरो TDS नि रिफान्ड एबा बाकि खाजना नाय।',
    blurb='भारतनि शेयार आरो म्युचुयेल फान्डनि मुनाफाआव नन-रेसिडेन्टनि खाजना, मुनाफाआव बेसिक एक्जेम्सन सीमा आरो रिबेट गैयि, TDS जों गोरोबनानै: नोंथांनि रिफान्ड एबा बाकि खाजना।',
    h1='भारतनि शेयार आरो म्युचुयेल फान्डआव NRI नि खाजना: खाजना, TDS आरो रिफान्ड',
    lede='जुदि बोसोर गासैयाव नोंथां नन-रेसिडेन्ट (non-resident) जानानै भारतनि शेयार एबा म्युचुयेल फान्डनि युनिट फानखांदों, बेनि रोखोम बादियै नोंथांनि मुनाफा, गुबुन भारतनि आय आरो TDS हाबहो। नोंथाङा नन-रेसिडेन्ट जानानै खाजना, बेबादि आय थानाय रेसिडेन्टनि खाजना, आरो रिफान्ड मोनगोन नाम खाजना बाकि दं, बेखौ नुथाङो।',
    small=('खाजना बोसोर {ty}, बोसोर गासैयाव नन-रेसिडेन्ट जानाय मानसि, मुनाफा सिगाङावनो रांआव हिसाब खालामनाय, आरो खाजना गोरोबथाय (treaty) नि जेबो रेहाइ गैया। सारचार्ज (surcharge) आरो 4% सेस (cess) लाखानाय दं। रेसिडेन्टनि अनजिमा 60 बोसोरनिख्रुइ खम बैसोनि रेसिडेन्टनि।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('नन-रेसिडेन्टनि खाजना माबोरै हिसाब जायो', [
            ('दर रेसिडेन्टनि बादिनो: लिस्टेड शेयार आरो इक्विटि फान्डनि गुसु समनि मुनाफा {st} (आयदा 196); गोलाव समनि मुनाफायाव बोसोरनि {ex} निख्रुइ गोबां बाहागोआव {lt} (आयदा 198); गुबुन गोलाव समनि मुनाफा {lt} (आयदा 197); बाकि गुसु समनि मुनाफा स्लेबनि दरजों।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'मुनाफायाव बेसिक एक्जेम्सन गैया: आयदा 196(2), 197(2) आरो 198(3) बाहायाखै थानाय बेसिक एक्जेम्सन सीमाजों बे मुनाफाखौ खम खालामनायनि सुबिधाखौ “रेसिडेन्ट मानसि एबा हिन्दु अबिभाजित फामिलि” आवनो होयो।',
            'रिबेट गैया: आयदा 156 “भारताव रेसिडेन्ट मानसि” नि थाखाय, बेनिखायनो नन-रेसिडेन्टआ जायखिजाया बेबस्थायावबो बेखौ मोनाया।',
            'गेदेर आयआव सारचार्ज (surcharge), बे मुनाफायाव जेबो समाव 15% निख्रुइ बांसिन नङा, बेनि उनाव 4% देहा आरो सोलोंथाय सेस (cess)।',
            'TDS खाजनानिफ्राय खमायो। नोंथांनि खाजनानिख्रुइ बांसिन TDS बोथे जायोब्ला, बांसिन रांखौ रिटार्न (ITR-2) हाबहोब्लानो फिन मोनो।',
        ]),
        ('नन-रेसिडेन्टनि सायाव TDS', [
            ('फाइनान्स आइन, 2026, गिबि अनुसुचि, बाहागो II: आयदा 196 नि गुसु समनि मुनाफायाव {st}, गोलाव समनि मुनाफायाव {lt} (आयदा 198 नि मुनाफायाव {ex} निख्रुइ बांसिनावनो), NRO सुद बादि गुबुन आयआव {top}, लोगोसे सारचार्ज आरो सेस।').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'गासै होग्रा गावनि होनायनि सायावनो TDS हिसाब खालामो, बेनिखायनो Form 168 (गोजाम Form 26AS) नि गासै नोंथांनि बोसोरनि खाजनानिफ्राय गुबुन जानो हायो।',
        ]),
        ('बे बिलाइया मा खालामा', [
            'बेयो मुनाफा गासैखौ गुबुन गुबुन हिसाब खालामा: शेयार एबा म्युचुयेल फान्ड कैलकुलेटर, एबा नोंथांनि ब्रोकारनि स्टेटमेन्ट बाहाय, आरो बेयाव गासै रां हाबहो।',
            'बेयो मुनाफाखौ बिदेसि रांआव सोलाया। नन-रेसिडेन्टनि थाखाय भारतनि कम्पानिनि शेयारनि मुनाफा, लिस्टेड इक्विटि शेयार बाद होनानै, जाय बिदेसि रांजों शेयार बायनाय जादोंमोन बेनोआव हिसाब जायो (आयदा 72(6))। बेनि थाखाय मोनसे कैलकुलेटर फैगासिनो दं।',
            'बेयो जेबो खाजना गोरोबथाय (treaty) बाहाया; नोंथांनि हादोरजों गोरोबथाया माखासे मुनाफायाव खाजना खम खालामनो हायो।',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'बे बोसोरनि थाखाय नोंथांनि खाजना बेबस्था',
    'Non-residents can choose either. The new regime is the default':
        'नन-रेसिडेन्टआ जायखिजाया सायखनो हायो। गोदान बेबस्थाया गावनो लागु जायो',
    'Your gains in the year, after costs':
        'बोसोराव नोंथांनि मुनाफा, खरसा खमानानै',
    'Short-term gains: listed shares and equity funds':
        'गुसु समनि मुनाफा: लिस्टेड शेयार आरो इक्विटि फान्ड',
    'Long-term gains: listed shares and equity funds':
        'गोलाव समनि मुनाफा: लिस्टेड शेयार आरो इक्विटि फान्ड',
    'Short-term gains taxed at slab rates':
        'स्लेबनि दरजों खाजना लागोनाय गुसु समनि मुनाफा',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'लोकसानखौ माइनास चिनमाजों हाबहो। मुनाफाखौ नोंथांनि ब्रोकार एबा फान्ड हाउसनि केपिटेल गेइन स्टेटमेन्टनिफ्राय ला।',
    'Your other Indian income and TDS':
        'नोंथांनि गुबुन भारतनि आय आरो TDS',
    'Other Indian income':
        'गुबुन भारतनि आय',
    'TDS deducted in the year':
        'बोसोराव बोथे जानाय TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'गासैबो, Form 168 (गोजाम Form 26AS) एबा नोंथांनि AIS निफ्राय',
    'Advance or self-assessment tax paid':
        'होनाय एडभान्स खाजना एबा गावनि-बिजिरनाय खाजना',
    'Losses from earlier years':
        'सिगांनि बोसोरफोरनि लोकसान',
    'Short-term loss brought forward':
        'सिगांथिं लाबोनाय गुसु समनि लोकसान',
    'Long-term loss brought forward':
        'सिगांथिं लाबोनाय गोलाव समनि लोकसान',
    'Enter your gains to see the tax and the refund.':
        'खाजना आरो रिफान्ड नायनो नोंथांनि मुनाफा हाबहो।',
    'Your tax and TDS':
        'नोंथांनि खाजना आरो TDS',
    'Work out the gain on each share sale':
        'शेयार फाननाय गासैनि मुनाफा हिसाब खालाम',
    'Work out the gain on each fund redemption':
        'फान्ड रिडेम्प्सन गासैनि मुनाफा हिसाब खालाम',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'रिफान्ड एबा बाकि खाजना नायनो Form 168 (गोजाम Form 26AS) एबा AIS निफ्राय TDS हाबहो।',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>नोंथांनि TDS आ नोंथांनि खाजनाजों थिक समान</em>',
    'Your TDS covers your tax exactly':
        'नोंथांनि TDS आ नोंथांनि खाजनाजों थिक समान',
    'Short-term gains, listed shares and equity funds':
        'गुसु समनि मुनाफा, लिस्टेड शेयार आरो इक्विटि फान्ड',
    'Short-term gains at slab rates':
        'स्लेब दरनि गुसु समनि मुनाफा',
    'Long-term gains, listed shares and equity funds':
        'गोलाव समनि मुनाफा, लिस्टेड शेयार आरो इक्विटि फान्ड',
    'Of which tax-free':
        'बेनिफ्राय खाजना-गैयि',
    'Tax as a non-resident':
        'नन-रेसिडेन्ट जानानै खाजना',
    'TDS and tax paid':
        'TDS आरो होनाय खाजना',
    'Balance to pay':
        'होनो बाकि',
    'A resident with the same income would pay':
        'बेबादि आय थानाय रेसिडेन्टआ होनाय खाजना',
    'TDS on these gains at the Part II rates (estimate)':
        'बाहागो II नि दरजों बे मुनाफायाव TDS (अनथाय)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'रिफान्डआ रिटार्नजोंसो मोनो: बोसोरनि ITR-2 हाबहो आरो गासै TDS आ Form 168 (गोजाम Form 26AS) आव नुथाङो नामा नाय।',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'बाकि खाजनाखौ रिटार्न हाबहोनायनि सिगाङाव गावनि-बिजिरनाय खाजना महरै, एबा बोसोरनि गेजेराव एडभान्स खाजना महरै हो: गोजानै होनाय खाजनायाव सुद लागोनो हायो।',
    'Losses set off':
        'लोकसान सेट अफ',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'गुसु समनि लोकसानआ जायखिजाया मुनाफानिफ्राय खमायो, गोलाव समनि लोकसानआ गोलाव समनि मुनाफानिफ्रायसो',
    'Other Indian income and short-term gains at slab rates':
        'गुबुन भारतनि आय आरो स्लेब दरनि गुसु समनि मुनाफा',
    'No rebate for a non-resident':
        'नन-रेसिडेन्टआव रिबेट गैया',
    'Tax-free long-term gains':
        'खाजना-गैयि गोलाव समनि मुनाफा',
    'Tax at special rates':
        'जुनिया दरजों खाजना',
    'On a larger income, capped on these gains':
        'गेदेर आयआव, बे मुनाफायाव सीमाजों',
    'Health and education cess':
        'देहा आरो सोलोंथाय सेस (cess)',
    'On the tax and surcharge':
        'खाजना आरो सारचार्जनि सायाव',
    'Less TDS and tax paid':
        'खमा: TDS आरो होनाय खाजना',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'मुनाफाखौ नोंथां हाबहोनाय बादिनो रांआव लायो। भारतनि कम्पानिनि शेयारआव नन-रेसिडेन्टनि मुनाफा, लिस्टेड इक्विटि शेयार बाद होनानै, गिबियावनो जाय बिदेसि रांजों बायनाय जादोंमोन बेनोआव हिसाब जायो (आयदा 72(6)); बेनि थाखाय मोनसे कैलकुलेटर फैगासिनो दं।',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 दान एबा खम दोननाय, फाननायाव STT होनाय। खाजना $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 दाननिख्रुइ बांसिन दोननाय, STT होनाय। $3 निख्रुइ गोबां बाहागोआव $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'लिस्टेड नङै शेयार, आरो इक्विटि फान्ड नङै गुबुन फान्ड, $1 दाननिख्रुइ बांसिन दोननाय। खाजना $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 दान एबा खम दोननाय लिस्टेड नङै शेयार, आरो $2 निफ्राय बायनाय डेट फान्ड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO सुद, $1 बोथेनायनि उनाव भारा, डिभिडेन्ड'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'नन-रेसिडेन्ट जानानै नोंथांनि खाजना: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'मोननो थानाय TDS रिफान्ड: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'दासिमबो होनो बाकि खाजना: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'नन-रेसिडेन्ट जानानै खाजना: $1। TDS आरो होनाय खाजना: $2।'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'मुनाफायाव बेसिक एक्जेम्सन गैया: बेबादि आय थानाय रेसिडेन्टनि बे मुनाफानिफ्राय $1 बाहायाखै थानाय बेसिक एक्जेम्सन खमाखोमोन (आयदा 196(2), 197(2) आरो 198(3) “रेसिडेन्ट मानसि एबा हिन्दु अबिभाजित फामिलि” नि थाखायसो)।'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'रिबेट गैया: रेसिडेन्टआ आयदा 156 नि सिङाव $1 रेहाइ मोनखोमोन, जाय “भारताव रेसिडेन्ट मानसि” नि थाखायसो।'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'बाहागो II नि दरजों ब्रोकार एबा फान्ड हाउसआ बे मुनाफायाव सरासरि $1 TDS बोथेगोन। थार महरै बेसेबां बोथे जाखो बेखौ Form 168 (गोजाम Form 26AS) आव नुथाङो।'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'बाकि थानाय लोकसान: $1, थिखानाय तारिखनि सिगाङाव रिटार्न हाबहोब्ला सिगांथिं लाबोनो हायो।'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'लिस्टेड शेयार आरो इक्विटि फान्डनि गोलाव समनि मुनाफानि गिबि $1 (आयदा 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'गुसु समनि मुनाफा $1, गोलाव समनि $2, बेफोराव बेसिक एक्जेम्सन खमाखै'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 नि थाखाय भारतनि शेयार आरो फान्डआव नन-रेसिडेन्ट जानानै आंनि खाजना: $2। TDS आरो होनाय खाजना: $3।'),
]
