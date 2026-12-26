"""kok page kok/nri-share-fund-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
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
    name='शेअर आनी म्युच्युअल फंडांचेर NRI चो कर',
    title='भारतीय शेअर आनी म्युच्युअल फंडांचेर NRI चो कर: कर, TDS आनी परतावो' + " | " + C.SITE_NAME,
    desc='NRI म्हूण भारतीय शेअर वा म्युच्युअल फंड विकले? अनिवासी म्हूण कर, मूळ सूट वा रिबेट कित्याक ना, आनी TDS चो परतावो वा उरिल्लो कर पळयात.',
    blurb='भारतीय शेअर आनी म्युच्युअल फंडांच्या फायद्याचेर अनिवासीचो कर, फायद्याचेर मूळ सूट मर्यादा आनी रिबेट नासतना, TDS कडेन जुळोवन: तुमचो परतावो वा उरिल्लो कर.',
    h1='भारतीय शेअर आनी म्युच्युअल फंडांचेर NRI चो कर: कर, TDS आनी परतावो',
    lede='वर्साभर तुमी अनिवासी (non-resident) आशिल्ले आनी भारतीय शेअर वा म्युच्युअल फंडाचीं युनिटां विकलीं जाल्यार, प्रकारा प्रमाण तुमचो फायदो, हेर भारतीय उत्पन्न आनी TDS भरात. तुमकां अनिवासी म्हूण कर, तितलेंच उत्पन्न आशिल्ल्या निवासीचो कर, आनी परतावो मेळटलो काय कर उरला तें दिसतलें.',
    small=('कर वर्स {ty}, वर्साभर अनिवासी आशिल्ली व्यक्त, फायदो आदींच रुपयांनी काडिल्लो, आनी कर कराराची (treaty) खंयचीच सवलत ना. अधिभार (surcharge) आनी 4% उपकर (cess) धरला. निवासीचो आंकडो 60 वर्सां सकयल्या निवासीचो.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR) + " " + SHORT,
    secs=[
        ('अनिवासीचो कर कसो काडटात', [
            ('दर निवासी सारकेच: वळेरेंतल्या शेअरां आनी इक्विटी फंडांचो अल्प मुदतीचो फायदो {st} (कलम 196); दीर्घ मुदतीच्या फायद्यांत वर्साच्या {ex} परस चडच्या वांट्याचेर {lt} (कलम 198); हेर दीर्घ मुदतीचो फायदो {lt} (कलम 197); उरिल्लो अल्प मुदतीचो फायदो स्लॅब दरांनी.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'फायद्याचेर मूळ सूट ना: कलम 196(2), 197(2) आनी 198(3) वापरूंक नाशिल्ल्या मूळ सूट मर्यादेन हो फायदो उणो करपाची सोय फकत “निवासी व्यक्त वा हिंदू अविभक्त कुटुंब” हांकां दितात.',
            'रिबेट ना: कलम 156 “भारतांत निवासी आशिल्ल्या व्यक्ती” खातीर, देखून अनिवासीक खंयच्याच पद्दतींत ती मेळना.',
            'व्हड उत्पन्नाचेर अधिभार (surcharge), ह्या फायद्याचेर केन्नाच 15% परस चड ना, मागीर 4% भलायकी आनी शिक्षण उपकर (cess).',
            'TDS करांतल्यान वजा जाता. तुमच्या करा परस चड TDS कापला जाल्यार, चडची रकम फकत रिटर्न (ITR-2) भरल्यारूच परत मेळटा.',
        ]),
        ('अनिवासीचेर TDS', [
            ('वित्त कायदो, 2026, पयली अनुसूची, भाग II: कलम 196 च्या अल्प मुदतीच्या फायद्याचेर {st}, दीर्घ मुदतीच्या फायद्याचेर {lt} (कलम 198 च्या फायद्याचेर फकत {ex} परस चड), NRO व्याजा सारक्या हेर उत्पन्नाचेर {top}, सांगाता अधिभार आनी उपकर.').format(st=_ST, lt=_LT, ex=_EX, top=_TOP, ty=C.TAX_YEAR),
            'दरेक दिवपी फकत आपल्याच पेमेंटाचेर TDS काडटा, देखून Form 168 (पोरणो Form 26AS) हातूंतली एकूण रकम तुमच्या वर्साभराच्या करा परस वेगळी आसूं येता.',
        ]),
        ('हें पान कितें करिना', [
            'हें दरेक फायदो वेगळो काडिना: शेअर वा म्युच्युअल फंड कॅल्क्युलेटर, वा तुमच्या ब्रोकराचें स्टेटमेंट वापरात, आनी हांगा एकूण रकमो भरात.',
            'हें फायदो परकी चलनांत बदलिना. अनिवासी खातीर भारतीय कंपनीच्या शेअरांचेर फायदो, वळेरेंतले इक्विटी शेअर सोडून, जें परकी चलन वापरून शेअर घेतले त्याच चलनांत काडटात (कलम 72(6)). ताचे खातीर एक कॅल्क्युलेटर येवपाचो आसा.',
            'हें खंयचोच कर करार (treaty) लागू करिना; तुमच्या देशा कडेन आशिल्लो करार कांय फायद्यांचेर कर उणो करूं येता.',
        ]),
    ],
)

W = {}

E = {
    'Your regime for the year':
        'ह्या वर्सा खातीर तुमची कर पद्दत',
    'Non-residents can choose either. The new regime is the default':
        'अनिवासी खंयचीय वेंचूं येता. नवी पद्दत आपसूक लागू जाता',
    'Your gains in the year, after costs':
        'वर्सांतलो तुमचो फायदो, खर्च वजा करून',
    'Short-term gains: listed shares and equity funds':
        'अल्प मुदतीचो फायदो: वळेरेंतले शेअर आनी इक्विटी फंड',
    'Long-term gains: listed shares and equity funds':
        'दीर्घ मुदतीचो फायदो: वळेरेंतले शेअर आनी इक्विटी फंड',
    'Short-term gains taxed at slab rates':
        'स्लॅब दरांनी कर लागपी अल्प मुदतीचो फायदो',
    'A loss goes in with a minus sign. Take the gains from your broker’s or fund house’s capital gains statement.':
        'लुकसाण वजा चिन्नां सयत भरात. फायदो तुमच्या ब्रोकराच्या वा फंड हावसाच्या भांडवली फायदो स्टेटमेंटांतल्यान घेयात.',
    'Your other Indian income and TDS':
        'तुमचें हेर भारतीय उत्पन्न आनी TDS',
    'Other Indian income':
        'हेर भारतीय उत्पन्न',
    'TDS deducted in the year':
        'वर्सांत कापिल्लो TDS',
    'All of it, from Form 168 (old Form 26AS) or your AIS':
        'सगळो, Form 168 (पोरणो Form 26AS) वा तुमच्या AIS तल्यान',
    'Advance or self-assessment tax paid':
        'भरिल्लो आगाऊ कर वा स्व-मूल्यांकन कर',
    'Losses from earlier years':
        'आदल्या वर्सांचीं लुकसाणां',
    'Short-term loss brought forward':
        'फुडें हाडिल्लें अल्प मुदतीचें लुकसाण',
    'Long-term loss brought forward':
        'फुडें हाडिल्लें दीर्घ मुदतीचें लुकसाण',
    'Enter your gains to see the tax and the refund.':
        'कर आनी परतावो पळोवंक तुमचो फायदो भरात.',
    'Your tax and TDS':
        'तुमचो कर आनी TDS',
    'Work out the gain on each share sale':
        'दरेक शेअर विक्रयाचो फायदो काडात',
    'Work out the gain on each fund redemption':
        'दरेक फंड रिडेम्प्शनाचो फायदो काडात',
    'Enter the TDS from Form 168 (old Form 26AS) or your AIS to see the refund or the balance.':
        'परतावो वा उरिल्लो कर पळोवंक Form 168 (पोरणो Form 26AS) वा AIS तल्यान TDS भरात.',
    '<em>Your TDS covers your tax exactly</em>':
        '<em>तुमचो TDS तुमच्या करा इतलोच आसा</em>',
    'Your TDS covers your tax exactly':
        'तुमचो TDS तुमच्या करा इतलोच आसा',
    'Short-term gains, listed shares and equity funds':
        'अल्प मुदतीचो फायदो, वळेरेंतले शेअर आनी इक्विटी फंड',
    'Short-term gains at slab rates':
        'स्लॅब दराचो अल्प मुदतीचो फायदो',
    'Long-term gains, listed shares and equity funds':
        'दीर्घ मुदतीचो फायदो, वळेरेंतले शेअर आनी इक्विटी फंड',
    'Of which tax-free':
        'तातूंतलो करमुक्त',
    'Tax as a non-resident':
        'अनिवासी म्हूण कर',
    'TDS and tax paid':
        'TDS आनी भरिल्लो कर',
    'Balance to pay':
        'भरपाचो उरला',
    'A resident with the same income would pay':
        'तितलेंच उत्पन्न आशिल्लो निवासी इतलो कर भरतलो',
    'TDS on these gains at the Part II rates (estimate)':
        'भाग II च्या दरांनी ह्या फायद्याचेर TDS (अदमास)',
    'The refund comes only through your return: file ITR-2 for the year and check that all the TDS shows in Form 168 (old Form 26AS).':
        'परतावो फकत रिटर्ना वरवींच मेळटा: वर्साचो ITR-2 भरात आनी सगळो TDS Form 168 (पोरणो Form 26AS) हांतूं दिसता काय तें तपासात.',
    'Pay the balance as self-assessment tax before you file, or as advance tax during the year: interest can run on tax paid late.':
        'उरिल्लो कर रिटर्न भरचे पयलीं स्व-मूल्यांकन कर म्हूण, वा वर्सा भितर आगाऊ कर म्हूण भरात: उशीरा भरिल्ल्या कराचेर व्याज लागूं येता.',
    'Losses set off':
        'लुकसाणाची भरपाय',
    'A short-term loss meets any gain, a long-term loss only long-term gains':
        'अल्प मुदतीचें लुकसाण खंयच्याय फायद्यांतल्यान वजा जाता, दीर्घ मुदतीचें लुकसाण फकत दीर्घ मुदतीच्या फायद्यांतल्यान',
    'Other Indian income and short-term gains at slab rates':
        'हेर भारतीय उत्पन्न आनी स्लॅब दराचो अल्प मुदतीचो फायदो',
    'No rebate for a non-resident':
        'अनिवासीक रिबेट ना',
    'Tax-free long-term gains':
        'करमुक्त दीर्घ मुदतीचो फायदो',
    'Tax at special rates':
        'खाशेल्या दरांनी कर',
    'On a larger income, capped on these gains':
        'व्हड उत्पन्नाचेर, ह्या फायद्याचेर मर्यादे सयत',
    'Health and education cess':
        'भलायकी आनी शिक्षण उपकर (cess)',
    'On the tax and surcharge':
        'कर आनी अधिभाराचेर',
    'Less TDS and tax paid':
        'वजा: TDS आनी भरिल्लो कर',
    'Gains are taken in rupees, as you enter them. A non-resident’s gain on shares in an Indian company, other than listed equity shares, is first worked out in the foreign currency used to buy them (section 72(6)); a calculator for that is coming.':
        'फायदो तुमी भरतात तसोच रुपयांनी घेतात. भारतीय कंपनीच्या शेअरांचेर अनिवासीचो फायदो, वळेरेंतले इक्विटी शेअर सोडून, पयलीं जें परकी चलन वापरून ते घेतिल्ले त्या चलनांत काडटात (कलम 72(6)); ताचे खातीर एक कॅल्क्युलेटर येवपाचो आसा.',
}

P = [
    ('^Held (\\d+) months or less, STT paid on the sale\\. Taxed at ([\\d.]+%)$',
     '$1 म्हयने वा उणे दवरिल्ले, विक्रयाचेर STT भरिल्लो. कर $2'),
    ('^Held more than (\\d+) months, STT paid\\. ([\\d.]+%) on the part over (₹[\\d.]+ (?:lakh|crore))$',
     '$1 म्हयन्यां परस चड दवरिल्ले, STT भरिल्लो. $3 परस चडच्या वांट्याचेर $2'),
    ('^Unlisted shares, and funds other than equity funds, held more than (\\d+) months\\. Taxed at ([\\d.]+%)$',
     'वळेरेंत नाशिल्ले शेअर, आनी इक्विटी फंडां भायले हेर फंड, $1 म्हयन्यां परस चड दवरिल्ले. कर $2'),
    ('^Unlisted shares held (\\d+) months or less, and debt funds bought from (\\d{1,2} (?:January|February|March|April|May|June|July|August|September|October|November|December) \\d{4})$',
     '$1 म्हयने वा उणे दवरिल्ले वळेरेंत नाशिल्ले शेअर, आनी $2 सावन घेतिल्ले डेट फंड'),
    ('^NRO interest, rent after the ([\\d.]+%) deduction, dividends$',
     'NRO व्याज, $1 वजावटी उपरांतचें भाडें, लाभांश'),
    ('^Your tax as a non-resident: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अनिवासी म्हूण तुमचो कर: $1$2$3'),
    ('^TDS refund due: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'TDS चो मेळपाचो परतावो: $1$2$3'),
    ('^Tax still to pay: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'अजून भरपाचो कर: $1$2$3'),
    ('^Tax as a non-resident: (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     'अनिवासी म्हूण कर: $1. TDS आनी भरिल्लो कर: $2.'),
    ('^No basic exemption against your gains: a resident with the same income would have (−?₹[\\d,.]+) of the unused basic exemption taken off these gains \\(sections 196\\(2\\), 197\\(2\\) and 198\\(3\\) are for “an individual or a Hindu undivided family, being a resident”\\)\\.$',
     'फायद्याचेर मूळ सूट ना: तितलेंच उत्पन्न आशिल्ल्या निवासीच्या ह्या फायद्यांतल्यान $1 वापरूंक नाशिल्ली मूळ सूट वजा जाताली (कलम 196(2), 197(2) आनी 198(3) फकत “निवासी व्यक्त वा हिंदू अविभक्त कुटुंब” हांचे खातीर).'),
    ('^No rebate: a resident would get (−?₹[\\d,.]+) off under section 156, which is for “an individual resident in India”\\.$',
     'रिबेट ना: निवासीक कलम 156 खाला $1 ची सूट मेळटली, जी फकत “भारतांत निवासी आशिल्ल्या व्यक्ती” खातीर.'),
    ('^At the Part II rates a broker or fund house would usually deduct about (−?₹[\\d,.]+) on these gains\\. Form 168 \\(old Form 26AS\\) shows what was actually deducted\\.$',
     'भाग II च्या दरांनी ब्रोकर वा फंड हावस ह्या फायद्याचेर सादारणपणान सुमार $1 TDS कापतलो. प्रत्यक्ष कितलो कापलो तें Form 168 (पोरणो Form 26AS) हांतूं दिसता.'),
    ('^Losses left over: (−?₹[\\d,.]+), to carry forward if you file your return by the due date\\.$',
     'उरिल्लें लुकसाण: $1, रिटर्न मुदतीच्या तारखे मेरेन भरल्यार फुडें व्हरूं येता.'),
    ('^The first (−?₹[\\d,.]+) of long-term gains on listed shares and equity funds \\(section 198\\)$',
     'वळेरेंतल्या शेअरां आनी इक्विटी फंडांच्या दीर्घ मुदतीच्या फायद्यांतले पयले $1 (कलम 198)'),
    ('^Short-term gains at ([\\d.]+%), long-term at ([\\d.]+%), with no basic exemption against them$',
     'अल्प मुदतीचो फायदो $1, दीर्घ मुदतीचो $2, तांचेर मूळ सूट वजा करिनासतना'),
    ('^My tax as a non-resident on Indian shares and funds for (\\d{4}-\\d{2}): (−?₹[\\d,.]+)\\. TDS and tax paid: (−?₹[\\d,.]+)\\.$',
     '$1 खातीर भारतीय शेअर आनी फंडांचेर अनिवासी म्हूण म्हजो कर: $2. TDS आनी भरिल्लो कर: $3.'),
]
