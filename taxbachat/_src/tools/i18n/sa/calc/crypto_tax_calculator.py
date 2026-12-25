"""Sanskrit page sa/crypto-tax-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/global_equity.py (the form), static/t/gle-crypto.js with t/gle-core.js."""
import config as C

from tools.i18n.sa.ui import SHORT
from tools.i18n.rx import A

Y = C.TAX_YEAR

PAGE = dict(
    name="क्रिप्टो-करगणकम्",
    title=f"क्रिप्टो-करगणकम्: 30% करः, 1% TDS, संस्कृते, {Y} | {C.SITE_NAME}",
    desc="क्रिप्टो-विक्रयान् लिखतु: प्रत्येकलाभे 30% करः, केवलं क्रयमूल्यं न्यूनीभवति, हानेः समायोजनं नास्ति, 1% TDS श्रेयः (credit), स्टेकिंग, माइनिंग, एयरड्रॉप, उपहाराः च।",
    blurb="प्रत्येकक्रिप्टो-लाभे 30%, हानेः समायोजनं नास्ति, 1% TDS श्रेयः, स्टेकिंग उपहाराः च।",
    h1="क्रिप्टो-करगणकम्",
    lede="क्रिप्टो अन्यासाम् आभासीयाङ्कीयसम्पत्तीनां (VDA) च लाभे साक्षात् 30% करः भवति, केवलं क्रयमूल्यं न्यूनीभवति। एकस्य कॉइनस्य हानिः "
         "अन्यस्य कॉइनस्य लाभात्, अन्यस्मात् आयात् वा न न्यूनीभवति। स्वविक्रयान् लिखतु पश्यतु च कियान् करः, कतमा हानिः व्यर्था, कियत् TDS श्रेयः प्राप्यते च।",
    small="एकस्मै निवासिव्यक्तये यः क्रिप्टो निवेशं मन्यते (लाभे 30%)। स्टेकिंग, माइनिंग, एयरड्रॉप च प्राप्तिदिनस्य मूल्ये "
          "स्लैब-दरयुक्तः आयः मतः; विधौ अस्य पृथक् नियमः नास्ति, कश्चित् CA माइनिंग व्यापारायं मन्तुम् अर्हति। 1% TDS सकलविक्रये "
          "अनुमानितम्; विनिमयकेन्द्राणि (exchanges) प्रत्येकव्यवहारे पृथक् कर्तयन्ति। " + SHORT,
    secs=[("क्रिप्टो-उपरि करः कथं भवति", [
        "लाभे 30%: आभासीयाङ्कीयसम्पत्तेः विक्रयाये 30% करः (धारा 115BBH, नूतनाधिनियमे अपि), 4% उपकरः (cess) अधिभारः (surcharge) च यदि प्रवर्तते। "
        "एषः स्लैब-मध्ये न योज्यते, अतः ₹12 लक्षपर्यन्तं करलाघवं (rebate) एनं न आच्छादयति।",
        "केवलं क्रयमूल्यं न्यूनीभवति: लाभः = प्राप्तं न्यूनं दत्तम्, क्रयशुल्कं मूल्ये अन्तर्भूतम्। विक्रयस्य विनिमयशुल्कं, गैस-शुल्कम्, अन्तर्जालं, विद्युत् च न न्यूनीभवन्ति।",
        "हानिः व्यर्था: कस्यचित् व्यवहारस्य हानिः अन्यस्मात् आयात्, अन्यक्रिप्टो-लाभात् अपि, न न्यूनीभवति, अग्रे अपि न गच्छति। प्रत्येकविक्रयः पृथक्।",
        "विक्रये 1% TDS: विनिमयकेन्द्रम्, अथवा साक्षाद्व्यवहारे क्रेता, विक्रयधनस्य 1% कर्तयति (धारा 194S, अधुना 393(1))। एतत् श्रेयः, न पृथक् करः: "
        "एतत् भवतः करात् न्यूनीभवति प्रतिदीयते वा।",
        "Schedule VDA मध्ये दर्शयतु: ITR-2 ITR-3 वा पूरयतु। प्रत्येकविक्रयस्य तिथयः, मूल्यं, विक्रयधनं, आयः च वक्तव्याः। ITR-1 ITR-4 च न चलतः।"]),
          ("स्टेकिंग, माइनिंग, एयरड्रॉप, उपहाराः च", [
        "स्टेकिंग, माइनिंग, एयरड्रॉप: एषां पृथक् नियमः नास्ति। सामान्यमतं यत् प्राप्तिदिनस्य मूल्यं स्लैब-दरेण आयः, तत् एव पश्चात् विक्रये भवतः क्रयमूल्यं भवति। "
        "धनं बहु चेत् CA पृच्छतु।",
        "क्रिप्टो-उपहाराः: बन्धुभ्यः प्राप्तेषु उपहारेषु करः नास्ति। अन्यस्मात् प्राप्तं क्रिप्टो अन्यसम्पत्तिः (यथा आभूषणानि शेयर-पत्राणि वा) गण्यते: वर्षे "
        "एषां सकलं ₹50,000 अतिक्रामति चेत् सम्पूर्णं स्लैब-दरेण करयोग्यम्। धनोपहाराणां स्वकीया ₹50,000 सीमा अस्ति।",
        "एकस्य कॉइनस्य अन्येन विनिमयः तस्मिन् दिने मूल्ये प्रथमकॉइनस्य विक्रयः।",
        "₹50,000 TDS सीमा करमुक्तिः नास्ति: ततः उपरि एव विनिमयकेन्द्रं 1% कर्तयितुम् आरभते। 30% करः लाभस्य प्रथमरूप्यकात् भवति, भवान् एकदिनं धृतवान् भवतु दशवर्षाणि वा।"])])

W = {}

E = {
    # crypto-tax-calculator: the form (tools/global_equity.py)
    "One row for each asset you sold or swapped for another coin.": "विक्रीतायाः, अन्यकॉइनेन विनिमितायाः वा, प्रत्येकसम्पत्तेः एका पङ्क्तिः।",
    "Add a sale": "विक्रयं योजयतु", "Asset": "सम्पत्तिः", "Bitcoin, an NFT or a token. Only for your own reference": "बिटकॉइन, किञ्चित् NFT टोकन वा। केवलं भवतः अभिज्ञानाय",
    "Bought for": "क्रयधनम्", "What you paid for what you sold": "यत् विक्रीतं तदर्थं भवता कियत् दत्तम्",
    "Sold for": "विक्रयधनम्", "What you got, before the fee": "भवता कियत् प्राप्तं, शुल्कात् पूर्वम्",
    "Fee when buying": "क्रयसमये शुल्कम्", "Counts as part of the cost": "मूल्यस्य भागः गण्यते",
    "Fee when selling": "विक्रयसमये शुल्कम्", "Not deductible: shown so you can see it is left out": "न न्यूनीभवति: केवलम् एतत् त्यक्तम् इति दर्शयितुम्",
    "Staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप, उपहाराः च",
    "Staking, mining and airdrop income": "स्टेकिंग, माइनिंग, एयरड्रॉप च आयः",
    "The value in rupees on the day you got each reward, added up": "प्रत्येकपुरस्कारप्राप्तिदिनस्य रूप्यकमूल्यं, योजयित्वा",
    "Gifts of crypto from people who are not relatives": "अबन्धुभ्यः प्राप्ताः क्रिप्टो-उपहाराः",
    "The value on the day, added up. Gifts from relatives are not taxed": "तस्मिन् दिने मूल्यं, योजयित्वा। बन्धूपहारेषु करः नास्ति",
    "Only if you have them": "केवलं यदि सन्ति", "TDS already deducted": "पूर्वम् एव कर्तितं TDS",
    "TDS limit that applies to you": "भवते प्रवर्तमाना TDS सीमा", "₹50,000 a year (most people)": "वर्षे ₹50,000 (अधिकजनाः)", "₹10,000 a year": "वर्षे ₹10,000",
    "₹50,000 for individuals and HUFs without business income, or with business turnover up to ₹1 crore (profession ₹50 lakh); ₹10,000 for others":
        "व्यापारायरहितव्यक्तिभ्यः HUF-भ्यः च, अथवा ₹1 कोटिपर्यन्तम् आवर्तवद्भ्यः (वृत्तौ ₹50 लक्षम्) ₹50,000; अन्येभ्यः सर्वेभ्यः ₹10,000",
    "TDS shown in Form 26AS or your AIS": "Form 26AS अथवा भवतः AIS मध्ये दृष्टं TDS", "Blank: 1% of your sales is estimated": "रिक्तम्: भवतः विक्रयस्य 1% अनुमीयते",
    "Your other income": "भवतः अन्यः आयः", "For the year, before the standard deduction. Blank if none": "वार्षिकः, मानककर्तनात् पूर्वम्। नास्ति चेत् रिक्तम्",
    "Interest, rent after its 30% deduction, business profit": "व्याजः, 30% कर्तनानन्तरं भाटकं, व्यापारलाभः",
    "Your regime": "भवतः व्यवस्था", "60 and 80 change the old regime only": "60 80 च वयः केवलं पुरातनव्यवस्थां परिवर्तयति",
    "Deductions in the old regime": "पुरातनव्यवस्थायां कर्तनानि", "80C, 80D and the rest. Ignored in the new regime": "80C, 80D अन्यानि च। नूतनव्यवस्थायां न गण्यन्ते", "80C, 80D and the rest (now sections 123 to 154). Ignored in the new regime": "80C, 80D अन्यानि च (अधुना धारा 123 तः 154)। नूतनव्यवस्थायां न गण्यन्ते",
    "Used to find the tax rate your gains meet. You are taken to be resident in India.": "भवतः लाभाः कस्मिन् करदरे आगच्छन्ति इति ज्ञातुम्। भवान् भारतस्य निवासी मतः।",
    # crypto-tax-calculator: results (static/t/gle-crypto.js)
    "Add your crypto sales to see the tax.": "करं द्रष्टुं स्वक्रिप्टो-विक्रयान् योजयतु।",
    "Crypto received as a gift counts as other property, like jewellery or shares: ₹50,000 or less of it in a year from people who aren’t relatives is not taxed. Money gifts have their own ₹50,000 limit. Add your trades, or staking, mining or airdrop income, to see tax.":
        "उपहाररूपेण प्राप्तं क्रिप्टो अन्यसम्पत्तिः गण्यते, यथा आभूषणानि शेयर-पत्राणि वा: अबन्धुभ्यः वर्षे ₹50,000 न्यूनं वा चेत् करः नास्ति। धनोपहाराणां स्वकीया "
        "₹50,000 सीमा अस्ति। करं द्रष्टुं स्वव्यवहारान्, अथवा स्टेकिंग, माइनिंग, एयरड्रॉप वा आयं लिखतु।",
    "Add each sale: what you paid and what you got. A trade with neither adds nothing. You can also enter staking, mining or airdrop income.":
        "प्रत्येकं विक्रयं योजयतु: भवता कियत् दत्तं कियत् प्राप्तं च। यस्मिन् व्यवहारे उभे न स्तः, सः किमपि न योजयति। भवान् स्टेकिंग, माइनिंग, एयरड्रॉप वा आयम् अपि लेखितुं शक्नोति।",
    "Cost is what you paid. Nothing else is deducted": "मूल्यं तत् एव यत् भवता दत्तम्। अन्यत् किमपि न न्यूनीभवति",
    "Gains that are taxed": "करयोग्यः लाभः", "Every trade that made money, added up. A trade that lost counts as nil": "लाभयुक्तः प्रत्येकव्यवहारः, योजयित्वा। हानियुक्तः व्यवहारः शून्यः गण्यते",
    "Losses ignored": "त्यक्ताः हानयः", "They can’t be set off against any gain or carried forward": "एताः कस्मात् अपि लाभात् न न्यूनीभवन्ति, अग्रे अपि न गच्छन्ति",
    "Tax on the gains at 30%": "लाभे 30% करः", "Flat rate, no slab, no exemption, no rebate": "साक्षाद्दरः, स्लैब नास्ति, करमुक्तिः rebate वा नास्ति",
    "Tax on staking, mining, airdrops and gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप, उपहारेषु च करः",
    "Added to your other income and taxed at your slab rate": "भवतः अन्याये योजयित्वा भवतः स्लैब-दरेण करः",
    "Total extra tax": "सकलः अतिरिक्तः करः",
    "The tax with your crypto, less the tax without it (includes surcharge and 4% cess)": "क्रिप्टो-सहितः करः, न्यूनं तद्रहितः करः (अधिभार-4%-उपकर-सहितः)",
    "Less TDS deducted (from your statement)": "न्यूनम्: कर्तितं TDS (भवतः विवरणात्)", "Less 1% TDS (estimated)": "न्यूनम्: 1% TDS (अनुमानितम्)",
    "As shown in Form 26AS or your AIS": "यथा Form 26AS अथवा भवतः AIS मध्ये दृष्टम्", "Refund due": "प्राप्यं प्रतिदानम्",
    "Losses don’t offset gains.": "हानयः लाभात् न न्यूनीभवन्ति।", "No tax, and no relief.": "न करः, न राहतिः।",
    "<b>No tax, and no relief.</b> A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "<b>न करः, न राहतिः।</b> क्रिप्टो-हानिः वेतनात्, शेयर-पत्रेभ्यः, अन्यक्रिप्टो-तः वा न न्यूनीभवति, अग्रे अपि न गच्छति।",
    "A crypto loss can’t be set off against salary, shares or other crypto, and can’t be carried forward.":
        "क्रिप्टो-हानिः वेतनात्, शेयर-पत्रेभ्यः, अन्यक्रिप्टो-तः वा न न्यूनीभवति, अग्रे अपि न गच्छति।",
    "Fees you paid on selling, are not deducted: only the cost of buying counts. The TDS and the 30% are on the sale value and the gain.":
        "विक्रयसमये दत्तं शुल्कं न न्यूनीभवति: केवलं क्रयमूल्यं गण्यते। TDS विक्रयधने, 30% लाभे च।",
    "An exchange that handles the trade deducts the 1% TDS and shows it in Form 26AS and your AIS. Use the figure there; each trade can be deducted separately, so the estimate above is rough.":
        "व्यवहारकारकं विनिमयकेन्द्रं 1% TDS कर्तयति, तत् Form 26AS मध्ये भवतः AIS मध्ये च दृश्यते। तत्रत्यम् अङ्कं गृह्णातु; प्रत्येकव्यवहारे पृथक् कर्तितुं शक्यते, अतः उपरितनम् अनुमानं स्थूलम्।",
    "No tax on your crypto this year": "अस्मिन् वर्षे भवतः क्रिप्टो-उपरि करः नास्ति", "Taxed at your slab rate, not 30%.": "30% न, भवतः स्लैब-दरेण करः।",
    "Advance tax on the gain": "लाभे अग्रिमकरः", "Which ITR form to file": "कतमं ITR प्रपत्रं पूरयतु",
    "Tax on more than one house": "अनेकगृहेषु करः", "Home loan tax benefit": "गृहऋणात् करलाभाः",
    "A rate above 100% is not allowed here, so we used 100%.": "अत्र 100% तः अधिकः दरः न चलति, अतः वयं 100% अगृह्णीम।",
    "Trade": "व्यवहारः", "Tax at 30%": "30% करः", "Taxed gains": "करयोग्यः लाभः",
    "Tax on gains": "लाभे करः", "Tax on staking, mining, airdrops, gifts": "स्टेकिंग, माइनिंग, एयरड्रॉप, उपहारेषु करः", "TDS credit": "TDS श्रेयः",
}

P = [
    # crypto-tax-calculator
    (r"^(.+): sold for " + A + r" less cost " + A + r"$", "$1: $2 मूल्ये विक्रीतम्, न्यूनं मूल्यम् $3"),
    (r"^Cost is what you paid " + A + r" plus " + A + r" fee on buying$", "मूल्यम्: भवता दत्तम् $1 क्रयशुल्कं $2 च"),
    (r"^1% of what you sold for, once sales cross " + A + r" a year$", "विक्रयधनस्य 1%, यदा वर्षे विक्रयः $1 अतिक्रामति"),
    (r"^<b>Losses don’t offset gains\.</b> You pay 30% on " + A + r" of gains although you lost " + A
     + r" on other trades\. If losses could be set off you would pay " + A + r"; the rule costs you " + A + r"\.$",
     "<b>हानयः लाभात् न न्यूनीभवन्ति।</b> अन्यव्यवहारेषु $2 हानेः अपि भवान् $1 लाभे 30% ददाति। हानिः न्यूनीभवेत् चेत् भवान् $3 दद्यात्; अयं नियमः भवते $4 व्ययं जनयति।"),
    (r"^You pay 30% on " + A + r" of gains although you lost " + A + r" on other trades\. If losses could be set off you would pay " + A
     + r"; the rule costs you " + A + r"\.$",
     "अन्यव्यवहारेषु $2 हानेः अपि भवान् $1 लाभे 30% ददाति। हानिः न्यूनीभवेत् चेत् भवान् $3 दद्यात्; अयं नियमः भवते $4 व्ययं जनयति।"),
    (r"^Fees you paid on selling, " + A + r" here, are not deducted: only the cost of buying counts\. The TDS and the 30% are on the sale value and the gain\.$",
     "विक्रयसमये दत्तं शुल्कम्, अत्र $1, न न्यूनीभवति: केवलं क्रयमूल्यं गण्यते। TDS विक्रयधने, 30% लाभे च।"),
    (r"^Gifts of " + A + r" in crypto from people who aren’t relatives are ₹50,000 or less in the year, so no tax\. Crypto counts as other property: "
     r"add any jewellery, shares or similar gifts from them in the year to this total; money gifts have their own ₹50,000 limit\. Gifts from relatives are never taxed\.$",
     "अबन्धुभ्यः क्रिप्टो-रूपेण प्राप्ताः $1 उपहाराः वर्षे ₹50,000 न्यूनं वा, अतः करः नास्ति। क्रिप्टो अन्यसम्पत्तिः गण्यते: वर्षे तेभ्यः प्राप्तानि आभूषणानि, "
     "शेयर-पत्राणि, तादृशान् उपहारान् वा अस्मिन् योगे योजयतु; धनोपहाराणां स्वकीया ₹50,000 सीमा अस्ति। बन्धूपहारेषु कदापि करः नास्ति।"),
    (r"^Tax on your crypto income: <em>" + A + r"</em>$", "भवतः क्रिप्टो-आये करः: <em>$1</em>"),
    (r"^Tax on your crypto: <em>" + A + r"</em>$", "भवतः क्रिप्टो-उपरि करः: <em>$1</em>"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\. (.+)$", "$1 लाभे 30% करः$2। $4"),
    (r"^Taxed gains of " + A + r" at 30%((?:, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate)?)\.$", "$1 लाभे 30% करः$2।"),
    (r"^, plus " + A + r" of staking, mining, airdrops or gifts at your slab rate$", ", भवतः स्लैब-दरेण च $1 स्टेकिंग-माइनिंग-एयरड्रॉप-उपहारायस्य करः"),
    (r"^After TDS of " + A + r" you pay " + A + r"\.$", "$1 TDS अनन्तरं भवान् $2 ददाति।"),
    (r"^TDS of " + A + r" is more than the tax: expect a refund of " + A + r"\.$", "$1 TDS करात् अधिकम्: $2 प्रतिदानं प्राप्तव्यम्।"),
    (r"^My crypto tax for (\d{4}-\d{2}): " + A + r" \(30% on " + A + r" of gains\)\.$", "$1 कृते मम क्रिप्टो-करः: $2 ($3 लाभे 30%)।"),
]
