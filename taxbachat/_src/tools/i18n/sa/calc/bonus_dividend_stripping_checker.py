"""Sanskrit page sa/bonus-dividend-stripping-checker/: PAGE, and the words (E, W) and patterns (P) only this
calculator writes. Sources of the English: tools/bonus_dividend_stripping.py (the form and the page; the months of
section 175(8) and (9) in RULES, read here too), static/t/bonus-strip.js (the results). Generated for round 64 from
one table of translations; edit here or regenerate."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2
from tools.bonus_dividend_stripping import RULES

# The months, from the English page's data: bought 3 months before; sold 3 (securities) or 9 (units) after; bonus 9.
_F = dict(P=RULES["pre"], S=RULES["sec"], U=RULES["unit"], B=RULES["bonus"])

PAGE = dict(
    name='बोनस-लाभांश-स्ट्रिपिंग-परीक्षा',
    title='बोनस-लाभांश-स्ट्रिपिंग: किं भवतः हानिः उपेक्ष्यते? (धारा 175), संस्कृते' + " | " + C.SITE_NAME,
    desc='अभिलेखतिथेः किञ्चित् पूर्वं शेयर-पत्राणि इकाईः वा क्रीत्वा हान्या विक्रीतवान्? धारा 175 हानिम् उपेक्षते वा, बोनस-इकाईनां व्ययः कियान् इति पश्यतु।',
    blurb='अभिलेखतिथेः पूर्वं क्रीतं, हान्या विक्रीतम्? हानिः गण्यते वा, बोनस-इकाईनां व्ययः च पश्यतु।',
    h1='बोनस-लाभांश-स्ट्रिपिंग-परीक्षा',
    lede='वर्षान्तात् पूर्वं हानिं लेखयति वा? अभिलेखतिथेः किञ्चित् पूर्वं क्रीतानां तदनन्तरं शीघ्रं विक्रीतानां च शेयर-पत्राणाम् इकाईनां वा हानिः उपेक्ष्येत। तिथीः राशीन् च लिखतु, धारा 175 प्रवर्तते वा, हानेः कियान् भागः उपेक्ष्यते, कियान् गण्यते, बोनस-शेयर-पत्राणाम् इकाईनां वा कियान् व्ययः भवति इति पश्यतु।',
    small='आयकर-अधिनियमः, 2025 इत्यस्य धारा 175(8) तः (10) पर्यन्तम् अनुसृत्य, करवर्षम् 2026-27 अथवा ततः परस्य विक्रयस्य कृते। लाभांशः आयः वा भवतः कृते करमुक्तः आसीत् वा इति भवतः उत्तरम्; इदं पृष्ठं तत् न परीक्षते।' + " " + SHORT,
    secs=[
        ('गणना कथं भवति', [
            'क्रयकालः: अभिलेखतिथेः {P} मासेभ्यः पूर्वम् आरभ्य अभिलेखतिथिपर्यन्तम्। विक्रयकालः: अभिलेखतिथेः आरभ्य, लाभांशे आये वा शेयर-पत्राणाम् अन्यप्रतिभूतीनां च कृते {S} मासाः, इकाईनां कृते {U} मासाः, बोनसे {B} मासाः पर्यन्तम्। कस्यापि कालस्य बहिः नियमः न प्रवर्तते, भवतः हानिः गण्यते।'.format(**_F),
            'लाभांशः आयः वा: आयकर-अधिनियमः, 2025 इत्यस्य धारा 175(8) हानिं तदा एव उपेक्षते यदा सः लाभांशः आयः वा भवतः कृते करमुक्तः आसीत्, तस्य राशेः पर्यन्तम् एव। शेषा हानिः गण्यते।',
            'बोनस: विक्रयदिने भवतः समीपे कानिचित् बोनस-शेयर-पत्राणि इकाईः वा अवशिष्टाः चेत् धारा 175(9) सम्पूर्णां हानिम् उपेक्षते। धारा 175(10) एतां हानिं तेषां बोनस-शेयर-पत्राणाम् इकाईनां वा व्ययं करोति, अतः तेषां विक्रये एषा पुनः आगच्छति।',
        ]),
        ('एतत् परीक्षताम्', [
            'अभिलेखतिथौ कस्यचित् कालस्य अन्तिमदिने वा कृतः क्रयः विक्रयः वा अत्र कालस्य अन्तः गण्यते; दिनानि कथं गणनीयानि इति अधिनियमः न वदति, अतः एकदिनस्य अन्तरं संशयं निवारयति। व्ययः सर्वेषु बोनस-शेयर-पत्रेषु इकाईषु वा समं विभक्तः।',
            'लाभांशे म्यूचुअल-फण्ड-आये च प्रायः भवतः हस्ते करः भवति; तदा धारा 175(8) न प्रवर्तते। 1 अप्रैल 2026 इत्यस्मात् पूर्वस्य विक्रयस्य कृते आयकर-अधिनियमः, 1961 इत्यस्य धारा 94(7) (8) च एतादृशाः नियमाः आसन्।',
        ]),
    ])

W = {}

E = {
    'What you bought and sold':
        'भवता किं क्रीतं विक्रीतं च',
    'What came on the record date?':
        'अभिलेखतिथौ किं प्राप्तम्?',
    'A dividend or income':
        'लाभांशः आयः वा',
    'Bonus shares or units':
        'बोनस-शेयर-पत्राणि इकाईः वा',
    'What did you buy?':
        'भवता किं क्रीतम्?',
    'Shares or other securities':
        'शेयर-पत्राणि अन्याः प्रतिभूतयः वा',
    'Units':
        'इकाईः',
    'Units: of a mutual fund, a REIT or InvIT, or an AIF':
        'इकाईः: म्यूचुअल-फण्डस्य, REIT अथवा InvIT इत्यस्य, AIF इत्यस्य वा',
    'Date you bought':
        'क्रयतिथिः',
    'Record date':
        'अभिलेखतिथिः (record date)',
    'The date the company or fund fixed for the dividend, income or bonus':
        'लाभांशाय आयाय बोनसाय वा कम्पन्या फण्डेन वा निश्चिता तिथिः',
    'Date you sold':
        'विक्रयतिथिः',
    'Leave it blank to see what happens if you sell today.':
        'रिक्तं त्यजतु चेत् अद्य विक्रीयते चेत् किं भवेत् इति दृश्यते।',
    'The amounts':
        'राशयः',
    'Loss on the sale':
        'विक्रये हानिः',
    'What you paid for the shares or units you sold, minus what you got for them':
        'विक्रीतानां शेयर-पत्राणाम् इकाईनां वा कृते भवता दत्तात् विक्रये प्राप्तं न्यूनीकृत्य',
    'Dividend or income received on them':
        'तेषु प्राप्तः लाभांशः आयः वा',
    'Dividend: what was paid on the shares or units you sold':
        'लाभांशः: विक्रीतेषु शेयर-पत्रेषु इकाईषु वा यत् दत्तम्',
    'Was that dividend or income exempt from tax for you?':
        'किं सः लाभांशः आयः वा भवतः कृते करमुक्तः आसीत्?',
    'No, it is taxed':
        'न, तस्मिन् करः भवति',
    'Yes, it is exempt':
        'आम्, करमुक्तः',
    'Dividends and mutual fund income are usually added to your income and taxed':
        'लाभांशः म्यूचुअल-फण्ड-आयः च प्रायः भवतः आये योज्येते, तयोः करः च भवति',
    'Bonus shares or units you still hold on the sale day':
        'विक्रयदिने भवतः समीपे अवशिष्टानि बोनस-शेयर-पत्राणि इकाईः वा',
    'Bonus: how many of the free ones you kept':
        'बोनस: निःशुल्कं प्राप्तेषु कति भवता रक्षितानि',
    'Enter the date you bought, the record date and the date you sold.':
        'क्रयतिथिं, अभिलेखतिथिं, विक्रयतिथिं च लिखतु।',
    'Is the loss ignored?':
        'किं हानिः उपेक्ष्यते?',
    'Plan your tax-loss harvesting':
        'कर-हानि-सङ्ग्रहणस्य (tax-loss harvesting) योजनां करोतु',
    'Tax on your dividends':
        'भवतः लाभांशे करः',
    'The rules did not load. Reload the page.':
        'नियमाः न आरोपिताः। पृष्ठं पुनः उद्घाटयतु।',
    'The sale date is before the date you bought.':
        'विक्रयतिथिः क्रयतिथेः पूर्वम् अस्ति।',
    'The amount can’t be below zero.':
        'राशिः शून्यात् न्यूनः भवितुं न अर्हति।',
    'Enter your loss on the sale.':
        'विक्रये स्वहानिं लिखतु।',
    'No sale date entered, so today’s date is used.':
        'विक्रयतिथिः न लिखिता, अतः अद्यतनी तिथिः गृहीता।',
    'You bought after the record date, so this record date does not touch the sale.':
        'भवता अभिलेखतिथेः अनन्तरं क्रीतम्, अतः इयम् अभिलेखतिथिः एतं विक्रयं न स्पृशति।',
    'You sold before the record date.':
        'भवता अभिलेखतिथेः पूर्वं विक्रीतम्।',
    'The dividend or income is taxed in your hands, so section 175(8) does not apply.':
        'लाभांशे आये वा भवतः हस्ते करः भवति, अतः धारा 175(8) न प्रवर्तते।',
    'No dividend or income was received on these, so nothing is ignored.':
        'एतेषु कोऽपि लाभांशः आयः वा न प्राप्तः, अतः किमपि न उपेक्ष्यते।',
    'You no longer hold any of the bonus shares or units, so section 175(9) does not apply.':
        'भवतः समीपे इदानीं किमपि बोनस-शेयर-पत्रम् इकाई वा नास्ति, अतः धारा 175(9) न प्रवर्तते।',
    'Exempt dividend or income':
        'करमुक्तः लाभांशः आयः वा',
    'Dividend or income (taxed)':
        'लाभांशः आयः वा (करयोग्यः)',
    'Loss ignored':
        'उपेक्षिता हानिः',
    'Loss you can still set off':
        'भवान् अद्यापि समायोजयितुं (set off) शक्नोति सा हानिः',
    'Cost of the bonus shares or units you hold':
        'भवतः समीपे स्थितानां बोनस-शेयर-पत्राणाम् इकाईनां वा व्ययः',
    'Cost per bonus share or unit':
        'प्रत्येकस्य बोनस-शेयर-पत्रस्य इकाईः वा व्ययः',
    'Buying window':
        'क्रयकालः',
    'Selling window':
        'विक्रयकालः',
    'Safe to sell from':
        'अस्याः तिथेः आरभ्य विक्रयः सुरक्षितः',
    'Section 175(9) applies: the whole loss is ignored and becomes the cost of your bonus shares or units.':
        'धारा 175(9) प्रवर्तते: सम्पूर्णा हानिः उपेक्ष्यते, सा भवतः बोनस-शेयर-पत्राणाम् इकाईनां वा व्ययः भवति।',
    'Section 175(8) applies: the loss is ignored up to the exempt dividend or income.':
        'धारा 175(8) प्रवर्तते: करमुक्तस्य लाभांशस्य आयस्य वा राशिपर्यन्तं हानिः उपेक्ष्यते।',
    'Only the part of the loss up to the exempt dividend or income is ignored; the rest counts as a capital loss.':
        'हानेः करमुक्त-लाभांश-आय-पर्यन्तः भागः एव उपेक्ष्यते; शेषः मूलधनहानिरूपेण गण्यते।',
    'When you sell the bonus shares or units, this cost is set against the sale price, so the ignored loss comes back then.':
        'बोनस-शेयर-पत्राणाम् इकाईनां वा विक्रये अयं व्ययः विक्रयमूल्यात् न्यूनीक्रियते, अतः उपेक्षिता हानिः तदा पुनः आगच्छति।',
    'The Act does not say how the cost is split over the bonus shares or units; it is spread evenly here.':
        'व्ययः बोनस-शेयर-पत्रेषु इकाईषु वा कथं विभजनीयः इति अधिनियमः न वदति; अत्र समं विभक्तः।',
    'A purchase or sale on the record date, or on the last day of a window, is counted as inside the window here; the Act does not say how the days are counted.':
        'अभिलेखतिथौ, कस्यचित् कालस्य अन्तिमदिने वा कृतः क्रयः विक्रयः वा अत्र कालस्य अन्तः गण्यते; दिनानि कथं गणनीयानि इति अधिनियमः न वदति।',
}

P = [
    (r"^Bought on " + D + r", before the buying window that starts on " + D + r"\.$",
     '$1 दिने क्रीतम्, क्रयकालात् पूर्वम्, यः $2 दिने आरभते।'),
    (r"^Sold on " + D + r", after the selling window that ends on " + D + r"\.$",
     '$1 दिने विक्रीतम्, विक्रयकालात् अनन्तरम्, यः $2 दिने समाप्यते।'),
    (r"^Your loss counts: " + EM + A + EM2 + r"$",
     'भवतः हानिः गण्यते: $1$2$3'),
    (r"^Loss ignored: " + EM + A + EM2 + r"$",
     'उपेक्षिता हानिः: $1$2$3'),
    (r"^Booking this loss in tax year (\d{4}-\d{2}) does not work: it is ignored\. A sale from " + D + r" is outside the rule, in tax year (\d{4}-\d{2})\.$",
     'करवर्षे $1 एतस्याः हानेः लेखनं न फलति: सा उपेक्ष्यते। $2 आरभ्य विक्रयः नियमात् बहिः, करवर्षे $3।'),
    (r"^A sale from " + D + r" is outside the rule and still falls in tax year (\d{4}-\d{2})\.$",
     '$1 आरभ्य विक्रयः नियमात् बहिः, तथापि करवर्षे $2 एव पतति।'),
    (r"^For a sale before " + D + r", section 94\(7\) and \(8\) of the Income-tax Act, (\d{4}) had similar rules\.$",
     '$1 इत्यस्मात् पूर्वस्य विक्रयस्य कृते आयकर-अधिनियमः, $2 इत्यस्य धारा 94(7) (8) च एतादृशाः नियमाः आसन्।'),
    (r"^" + D + r" to " + D + r"$",
     '$1 तः $2 पर्यन्तम्'),
    (r"^Buying window: " + D + r" to " + D + r"$",
     'क्रयकालः: $1 तः $2 पर्यन्तम्'),
    (r"^Selling window: " + D + r" to " + D + r"$",
     'विक्रयकालः: $1 तः $2 पर्यन्तम्'),
    (r"^Safe to sell from: " + D + r"$",
     'अस्याः तिथेः आरभ्य विक्रयः सुरक्षितः: $1'),
]
