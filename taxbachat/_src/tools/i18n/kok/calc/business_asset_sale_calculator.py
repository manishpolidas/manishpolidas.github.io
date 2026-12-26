"""kok page kok/business-asset-sale-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes (round 64).
English keys and regexes: tools/business_asset_sale.py (the form) and static/t/biz-asset-sale.js (the result)."""
import config as C

from tools.business_capex import RULE as _R
from ..ui import SHORT

PAGE = dict(
    name='वेवसाय मालमत्तेची विक्री आनी घसारो',
    title='वेवसाय मालमत्तेची विक्री: घसारो, निमाणें मोल आनी उण्या काळाचो फायदो' + " | " + C.SITE_NAME,
    desc='वेवसाय मालमत्तेच्या ब्लॉकाचेर 2026-27 चो घसारो, वर्साच्या निमाण्या बरयल्लें मोल आनी विक्रीचेर उण्या काळाचो भांडवली फायदो, कलम 74 प्रमाण.',
    blurb='वेवसायांत वापरिल्लें यंत्र, कार वा कॉम्प्युटर विकतना वर्साचो घसारो, ब्लॉकाचें निमाणें मोल आनी उण्या काळाचो फायदो.',
    h1='वेवसाय मालमत्तेची विक्री आनी घसारो',
    lede='वर्साच्या सुरवातेचें ब्लॉकाचें मोल, तुमी कितें विकतें घेतलें आनी केन्नासावन वापरतात, आनी कितें विकलें तें भरात. वर्साचो घसारो, फुडल्या वर्साक वचपी मोल आनी विक्रीचेर उण्या काळाचो भांडवली फायदो वा लुकसाण दिसतलें.',
    small='एक ब्लॉक, कर वर्स 2026-27, फकत सादो घसारो (चडसो घसारो न्हय), मालमत्ता फकत वेवसायाखातीर वापरिल्ली, आनी वेवसाय हिशोबाच्या पुस्तकांचेर चलता, अनुमानीत कर (presumptive tax) चेर न्हय. घसारो वर्साच्या नफ्या मेरेनूच (कलम 33(11)).' + ' ' + SHORT,
    secs=[
        ('हें कशें काम करता', [
            'एकाच प्रकारची मालमत्ता मेळून एक ब्लॉक जाता, ताच्या बरयल्ल्या मोलाचेर ताच्या दरान घसारो मेळटा (कलम 33(3), नेम 25 आनी Appendix I). वर्सांत विकती घेतिल्ली आनी {d} दिसां परस उणी वापरिल्ली मालमत्ता त्या वर्सा अर्दो दर मेळयता (कलम 33(4)).'.format(d=_R['halfDays']),
            'विक्रीचें मोल, भंगार मोल धरून, ब्लॉकाच्या मोलांतल्यान वजा जाता, पूण शुन्या सकयल न्हय (कलम 41(1)(c)). आमी तें पयलीं पुराय दराच्या मोलांतल्यान, मागीर अर्द्या दराच्या मालमत्तेंतल्यान वजा करतात, जशें रिटर्नाच्या घसारा अनुसुचींत जायत आयलां; तुमच्या कर सल्लागाराकडेन तपासून घेयात.',
            'विक्रीचें मोल सुरवातेचें मोल, वर्सांत विकती घेतिल्ली मालमत्ता आनी विक्रीचो खर्च मेळून तातूंत चड आसल्यार, जितलें चड तो उण्या काळाचो भांडवली फायदो, मालमत्ता कितलोय काळ दवरली जाल्यार लेगीत (कलम 74(2)).',
            'ब्लॉकांतली सगळी मालमत्ता विकली जाल्यार त्या वर्सा घसारो ना: विक्रीच्या मोलांतल्यान विक्रीचो खर्च, सुरवातेचें मोल आनी वर्सांतली खरेदी वजा करून उरता तो उण्या काळाचो भांडवली फायदो वा लुकसाण (कलम 74(3)).',
        ]),
        ('प्रस्न', [
            'धा वर्सां पोरनें यंत्र उण्या काळाची मालमत्ता कित्याक? कलम 74 घसारो मेळिल्ल्या मालमत्तेच्या ब्लॉकाचेर दरेक फायदो उण्या काळाचो मानता, देखून ताचेर लांब काळाचो दर ना.',
            'विक्रीचो खर्च ब्लॉकाचें मोल उणें करता? ना. ब्लॉकांतल्यान फकत विक्रीचें मोल वजा जाता (कलम 41(1)(c)); खर्च फकत फायदो काडटना मेजतात (कलम 74(2)(a)).',
            'उत्पादकांक नव्या यंत्रसामुग्रेचेर मेळपी चडसो घसारो (कलम 33(8)) हांगा धरूंक ना.',
        ]),
    ],
)

W = {}

E = {
    'The block of assets':
        'मालमत्तेचो ब्लॉक (block of assets)',
    'Kind of asset (its depreciation rate)':
        'मालमत्तेचो प्रकार (ताचो घसारा दर)',
    'Machinery and plant, general (15%)':
        'यंत्रसामुग्री आनी प्लांट, सर्वसादारण (15%)',
    'Moulds used in rubber and plastic goods factories (30%)':
        'रबर आनी प्लास्टिकाच्यो वस्तू करपी कारखान्यांचे सांचे (30%)',
    'Pollution-control, energy-saving or renewable-energy plant (40%)':
        'प्रदूशण नियंत्रण, ऊर्जा बचत वा नवीकरणीय ऊर्जेचो प्लांट (40%)',
    'Computers and computer software (40%)':
        'कॉम्प्युटर आनी कॉम्प्युटर सॉफ्टवेअर (40%)',
    'Motor cars not run on hire (15%)':
        'भाड्यान चलनाशिल्ल्यो मोटर कार (15%)',
    'Buses, lorries and taxis run on hire (30%)':
        'भाड्यान चलपी बस, लॉरी आनी टॅक्सी (30%)',
    'Buildings not mainly residential, such as a factory, hotel or warehouse (10%)':
        'मुखेलपणान रावपाच्यो न्हय अशो इमारती, जशें कारखानो, हॉटेल वा गोदाम (10%)',
    'Buildings mainly residential, not hotels or boarding houses (5%)':
        'मुखेलपणान रावपाच्यो इमारती, हॉटेल वा बोर्डिंग हावस न्हय (5%)',
    'Purely temporary structures, such as wooden ones (40%)':
        'पुरायपणान तात्पुरत्यो रचणुको, जशें लांकडाच्यो (40%)',
    'Furniture and fittings, including electrical fittings (10%)':
        'फर्निचर आनी फिटिंग, वीज फिटिंग धरून (10%)',
    'Know-how, patents, copyrights, trademarks, licences, franchises (25%)':
        'नो-हाव, पेटंट, कॉपीराइट, ट्रेडमार्क, परवाने, फ्रँचायझी (25%)',
    'Rates from Appendix I of the Income-tax Rules, 2026':
        'दर आयकर नेम, 2026 च्या परिशिश्ट I (Appendix I) सावन',
    'Written-down value on 1 April 2026':
        '1 एप्रिल 2026 दिसा बरयल्लें मोल (WDV)',
    'The block’s value at the start of the year: last year’s closing value, after its depreciation':
        'वर्साच्या सुरवातेक ब्लॉकाचें मोल: फाटल्या वर्साचें निमाणें मोल, ताच्या घसाऱ्या उपरांत',
    'Bought during the year':
        'वर्सांत विकतें घेतलें',
    'First asset bought: cost':
        'पयली विकती घेतिल्ली मालमत्ता: खर्च',
    'What it cost, with freight and installation':
        'ताचो खर्च, व्हावणूक आनी बसोवपाचो खर्च धरून',
    'Date it was first put to use':
        'पयले फावट वापर सुरू जालो ती तारीख',
    'Between 1 April 2026 and 31 March 2027':
        '1 एप्रिल 2026 आनी 31 मार्च 2027 मदीं',
    'Second asset bought: cost':
        'दुसरी विकती घेतिल्ली मालमत्ता: खर्च',
    'Leave blank if none':
        'ना जाल्यार रिकामें दवरात',
    'Date the second asset was first put to use':
        'दुसऱ्या मालमत्तेचो पयले फावट वापर सुरू जालो ती तारीख',
    'Sold during the year':
        'वर्सांत विकलें',
    'Sale price':
        'विक्रीचें मोल',
    'What you got for the assets of this block you sold, with any scrap value':
        'ह्या ब्लॉकांतल्या विकिल्ल्या मालमत्तेखातीर मेळिल्ली रक्कम, भंगार मोल धरून',
    'Selling expenses':
        'विक्रीचो खर्च',
    'Brokerage, transport and other costs of the sale only':
        'दलाली, व्हावणूक आनी फकत विक्रीचे हेर खर्च',
    'Is anything left in the block after the sale?':
        'विक्री उपरांत ब्लॉकांत कितें उरलां?',
    'Yes, some assets remain':
        'व्हय, थोडी मालमत्ता उरल्या',
    'No, all were sold':
        'ना, सगळें विकलें',
    'Your block of assets':
        'तुमचो मालमत्तेचो ब्लॉक',
    'Enter the block’s value, an asset you bought or a sale.':
        'ब्लॉकाचें मोल, विकती घेतिल्ली मालमत्ता वा विक्री भरात.',
    'Tax saved on new machinery':
        'नव्या यंत्रसामुग्रेचेर कर बचत',
    'Business expense calculator':
        'वेवसाय खर्च कॅल्क्युलेटर',
    'Work out your advance tax':
        'तुमचो आगाऊ कर काडात',
    'Enter the date each asset you bought was first put to use.':
        'दरेक विकती घेतिल्ल्या मालमत्तेच्या पयल्या वापराची तारीख भरात.',
    'This works out tax year 2026-27: enter dates from 1 April 2026 to 31 March 2027.':
        'हो कर वर्स 2026-27 चो हिशोब: 1 एप्रिल 2026 सावन 31 मार्च 2027 मेरेनच्यो तारखो भरात.',
    'Every asset of the block was sold: the sale price less the expenses and the block’s value is a short-term gain, with no depreciation this year (section 74(3)).':
        'ब्लॉकांतली सगळी मालमत्ता विकली: विक्रीच्या मोलांतल्यान खर्च आनी ब्लॉकाचें मोल वजा करून उरता तो उण्या काळाचो फायदो, आनी ह्या वर्सा घसारो ना (कलम 74(3)).',
    'The sale price is more than the block’s value and the selling expenses together: the excess is a short-term gain however long you held the assets (section 74(2)).':
        'विक्रीचें मोल ब्लॉकाचें मोल आनी विक्रीचो खर्च मेळून तातूंत चड: जितलें चड, तो उण्या काळाचो फायदो, मालमत्ता कितलोय काळ दवरली जाल्यार लेगीत (कलम 74(2)).',
    'Every asset of the block was sold for less than its value and the expenses: the difference is a short-term loss, with no depreciation this year (section 74(3)).':
        'ब्लॉकांतली सगळी मालमत्ता तिच्या मोलापरस आनी खर्चापरस उण्यान विकली: फरक उण्या काळाचें लुकसाण, आनी ह्या वर्सा घसारो ना (कलम 74(3)).',
    'No gain or loss: the block ends':
        'फायदो ना, लुकसाण ना: ब्लॉक सोंपलो',
    'Every asset of the block was sold for exactly its value and the expenses, so there is no depreciation this year (section 74(3)).':
        'ब्लॉकांतली सगळी मालमत्ता नेमकी तिच्या मोल आनी खर्चा इतल्यान विकली, देखून ह्या वर्सा घसारो ना (कलम 74(3)).',
    'No depreciation and no gain for 2026-27':
        '2026-27 त घसारो ना आनी फायदोय ना',
    'The sale price used up the block’s value, but not its value and the selling expenses together.':
        'विक्रीच्या मोलान ब्लॉकाचें मोल पुराय सोंपयलें, पूण ब्लॉकाचें मोल आनी विक्रीचो खर्च मेळून ताचे फुडें गेलें ना.',
    'Rate for this block':
        'ह्या ब्लॉकाचो दर',
    'Depreciation for 2026-27':
        '2026-27 चो घसारो',
    'Written-down value on 31 March 2027':
        '31 मार्च 2027 दिसा बरयल्लें मोल (WDV)',
    'Short-term capital gain':
        'उण्या काळाचो भांडवली फायदो',
    'Short-term capital loss':
        'उण्या काळाचें भांडवली लुकसाण',
    'As you entered':
        'तुमी भरिल्ले प्रमाण',
    'First asset bought':
        'पयली विकती घेतिल्ली मालमत्ता',
    'Second asset bought':
        'दुसरी विकती घेतिल्ली मालमत्ता',
    'Less: sale price':
        'वजा: विक्रीचें मोल',
    'Section 41(1)(c)':
        'कलम 41(1)(c)',
    'Depreciation at the full rate':
        'पुराय दरान घसारो',
    'Depreciation at half the rate':
        'अर्द्या दरान घसारो',
    'Less: selling expenses':
        'वजा: विक्रीचो खर्च',
    'Section 74(2)(a)':
        'कलम 74(2)(a)',
    'Less: the block’s value with the assets bought':
        'वजा: विकती घेतिल्ल्या मालमत्तेसयत ब्लॉकाचें मोल',
    'Section 74(3)(a)':
        'कलम 74(3)(a)',
    'Section 74(2)(b) and (c)':
        'कलम 74(2)(b) आनी (c)',
    'Depreciation is claimed only up to the year’s business profit; the rest carries forward (section 33(11)).':
        'घसारो फकत वर्साच्या वेवसाय नफ्या मेरेन घेवंक मेळटा; उरिल्लो फुडें वता (कलम 33(11)).',
    'The block stays, at nil: it gets depreciation again only once you buy assets of this kind.':
        'ब्लॉक शुन्य मोलाचेर उरता: ह्या प्रकारची मालमत्ता परतून विकती घेतल्यारूच ताचेर परतून घसारो मेळटलो.',
    'A gain on a block of depreciated assets is short-term however long you held them, so there is no long-term rate on it (section 74(2) and (3)).':
        'घसारो मेळिल्ल्या मालमत्तेच्या ब्लॉकाचेर फायदो सदांच उण्या काळाचो, मालमत्ता कितलोय काळ दवरली जाल्यार लेगीत, देखून ताचेर लांब काळाचो दर लागना (कलम 74(2) आनी (3)).',
    'Selling expenses don’t lower the block’s value; they count only when there is a gain (section 74(2)(a)).':
        'विक्रीचो खर्च ब्लॉकाचें मोल उणें करिना; तो फकत फायदो आसतना मेजतात (कलम 74(2)(a)).',
}

P = [
    ('^Depreciation for 2026-27: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     '2026-27 चो घसारो: $1$2$3'),
    ('^The block’s value on 31 March 2027 is (−?₹[\\d,.]+), the start for next year\\.$',
     '31 मार्च 2027 दिसा ब्लॉकाचें मोल $1, फुडल्या वर्साची सुरवात हांगासावन.'),
    ('^Short-term capital gain: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'उण्या काळाचो भांडवली फायदो: $1$2$3'),
    ('^Short-term capital loss: (<em>|)(−?₹[\\d,.]+)(</em>|)$',
     'उण्या काळाचें भांडवली लुकसाण: $1$2$3'),
    ('^(\\d+) days in use: half rate$',
     '$1 दीस वापर: अर्दो दर'),
    ('^(\\d+) days in use: full rate$',
     '$1 दीस वापर: पुराय दर'),
    ('^The sale price is taken first from the value at the full rate, then from the assets used under (\\d+) days, as the return’s depreciation schedule has done\\.$',
     'विक्रीचें मोल पयलीं पुराय दराच्या मोलांतल्यान, मागीर $1 दिसां परस उणी वापरिल्ल्या मालमत्तेंतल्यान वजा केलां, जशें रिटर्नाच्या घसारा अनुसुचींत जायत आयलां.'),
    ('^(Rate for this block|Depreciation for 2026-27|Written-down value on 31 March 2027|Short-term capital gain|Short-term capital loss): (.+)$',
     '$1: $2'),
]
