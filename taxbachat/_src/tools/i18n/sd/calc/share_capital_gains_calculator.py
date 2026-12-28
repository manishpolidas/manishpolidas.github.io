"""Sindhi page hi/share-capital-gains-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/equity.py (the form), static/t/eq-share.js with t/eq-common.js. W holds the month and label words the crypto page uses too."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, Q as _Q, SM as _SM, MISS as _MISS, SUB as _SUB, LBL as _LBL

Y = C.TAX_YEAR
_INH = ("<b>Inherited or gifted.</b> Your cost is what the previous owner paid, and the time they held it counts as yours "
        "(Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). "
        "The 31 January 2018 rule applies by the previous owner’s purchase date.")
_INH_HI = ("<b>ورثو يا تحفو.</b> توهان جي لاڳت اها آهي جيڪا اڳئين مالڪ ڏني هئي، ۽ انهن جي رکڻ جو وقت توهان جو ڳڻيو وڃي ٿو "
           "(انڪم ٽيڪس ايڪٽ 2025، سيڪشن 73(1)، جدول نمبر 1؛ سيڪشن 2(101)(c) ۽ 90(9)-(10)؛ پراڻا سيڪشن 49(1) ۽ 2(42A)). "
           "31 جنوري 2018 وارو ضابطو اڳئين مالڪ جي خريد جي تاريخ موجب لاڳو ٿئي ٿو.")
_NEXT_EN = ('<b>Next steps:</b> <a href="../advance-tax-calculator/">Gains can mean advance tax</a> · '
            '<a href="../which-itr-form/">Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)</a> · '
            '<a href="../capital-gains-statement-analyser/">Got a broker statement?</a>')
# The English links are relative: on hi/<slug>/ only advance-tax-calculator has a Sindhi page, so the other two go up a level.
_NEXT_HI = ('<b>اڳتي ڇا ڪجي:</b> <a href="../advance-tax-calculator/">نفعي تي اڳواٽ ٽيڪس لڳي سگهي ٿو</a> · '
            '<a hreflang="en-IN" href="../../which-itr-form/">ڪهڙو ITR فارم؟ (ٿوري مدي جو نفعو، يا ₹1.25 لک کان مٿي ڊگهي مدي جو نفعو هجي ته عام طور تي ITR-2)</a> · '
            '<a hreflang="en-IN" href="../../capital-gains-statement-analyser/">بروڪر جو اسٽيٽمينٽ آهي؟</a>')

PAGE = dict(
    name="شيئرن تي سرمائي جي نفعي (capital gains) جو ڪيلڪيوليٽر",
    title=f"شيئرن تي سرمائي جي نفعي جو ڪيلڪيوليٽر: STCG، LTCG، ₹1.25 لک جي ڇوٽ، سنڌي ۾، {Y} | {C.SITE_NAME}",
    desc="وڪرو ڪيل شيئر وجهو: هر وڪري تي نفعو يا نقصان، ٿوري مدي جو يا ڊگهي مدي جو، ₹1.25 لک جي ٽيڪس کان آزاد حد، 2018 جي لاڳت جو ضابطو "
         "۽ توهان جي ٻي آمدني مٿان لڳندڙ ٽيڪس.",
    blurb="وڪرو ڪيل شيئرن تي نفعو يا نقصان، ٿوري مدي جو يا ڊگهي مدي جو، ₹1.25 لک جي ڇوٽ ۽ ٽيڪس.",
    h1="شيئرن تي سرمائي جي نفعي (capital gains) جو ڪيلڪيوليٽر",
    lede="پنهنجا وڪرو ڪيل شيئر وجهو: ڪڏهن خريد ڪيا ۽ ڪڏهن وڪرو ڪيا، ڪيترا، ۽ ٻئي قيمتون. توهان کي هر وڪري تي نفعو يا نقصان ملندو، اهو ٿوري مدي جو آهي يا "
         "ڊگهي مدي جو، ان جو ڪيترو حصو ٽيڪس کان آزاد آهي، ۽ توهان جي ٻي آمدني مٿان ان تي ڪيترو ٽيڪس لڳي ٿو.",
    small="فرض ڪيو ويو آهي ته شيئر ڀارتي ايڪسچينج تي STT ڀري وڪرو ڪيا ويا، توهان انهن کي سيڙپڪار وانگر رکو ٿا، ٽريڊر وانگر نه، ۽ توهان جو سڄو "
          "وڪرو هڪ ئي ٽيڪس سال ۾ آهي. شرحون 23 جولاءِ 2024 کان ٿيل وڪري لاءِ آهن. " + SHORT,
    secs=[("شيئرن تي ٽيڪس ڪيئن نڪري ٿو", [
        "نفعو: وڪري جي رقم، گهٽ وڪري جي بروڪريج ۽ ٻيا خرچ، گهٽ شيئرن جي لاڳت (خريد جي خرچن سميت). STT نٿو گهٽجي.",
        "ڪيترا مهينا رکيا: لسٽ ٿيل (listed) شيئر 12 مهينن کان وڌيڪ رکو ته ڊگهي مدي جا، غير لسٽ ٿيل (unlisted) 24 مهينن کان وڌيڪ. "
        "مدي جي بلڪل آخري ڏينهن جو وڪرو اڃا به ٿوري مدي جو آهي.",
        "2018 جو ضابطو: 1 فيبروري 2018 کان اڳ خريد ڪيل لسٽ ٿيل شيئرن جي لاڳت، توهان جي ڏنل قيمت ۽ (31 جنوري 2018 جي قيمت ۽ وڪري جي قيمت مان گهٽ) "
        "مان جيڪا وڌيڪ هجي، اها مڃي وڃي ٿي.",
        "نقصان جي ڪاٽ: ٿوري مدي جو نقصان ڪنهن به نفعي مان گهٽجي ٿو، ڊگهي مدي جو نقصان رڳو ڊگهي مدي جي نفعي مان. بچيل نقصان 8 سال اڳتي وڃي ٿو، جيڪڏهن ريٽرن وقت تي ڀريل هجي.",
        "₹1.25 لک جي ڇوٽ: لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن جي ڊگهي مدي جي نفعي جا پهريان ₹1,25,000 هر سال ٽيڪس کان آزاد آهن. هي سڄي سال جي سڀني وڪرن ۽ فنڊن لاءِ هڪ ئي حد آهي.",
        "ٽيڪس: لسٽ ٿيل شيئرن جو ٿوري مدي جو نفعو 20%، ڊگهي مدي جو 12.5%. غير لسٽ ٿيل شيئرن جو ٿوري مدي جو نفعو توهان جي آمدني ۾ شامل ٿي سليب جي شرح تي. "
        "پوءِ سرچارج (surcharge)، انهن نفعن تي 15% تائين محدود، ۽ 4% سيس (cess)."]),
          ("ڌيان ۾ رکو", [
        "₹1.25 لک، 2018 جو ضابطو ۽ سرچارج جي 15% حد پراڻي ۽ نئين، ٻنهي نظامن ۾ ساڳيا آهن. نئين نظام ۾ 87A جي ڇوٽ (rebate) "
        "انهن نفعن جو ٽيڪس نٿي گهٽائي.",
        "رهاڪو جي ٻي آمدني بنيادي ڇوٽ جي حد کان گهٽ هجي، ته بچيل حصو پهريان نفعي مان گهٽجي ٿو.",
        "ڊيميٽ کاتي جا شيئر ان ئي ترتيب ۾ وڪرو ٿيل مڃيا وڃن ٿا جنهن ۾ خريد ڪيا ويا (پهريان آيا، پهريان ويا). ڪيترن ڏينهن تي خريد ڪيا هجن ته هر کيپ جي الڳ قطار وجهو.",
        "ورثي يا تحفي ۾ مليل شيئر: اڳئين مالڪ جي لاڳت ۽ انهن جي رکڻ جو وقت توهان جو ڳڻيو وڃي ٿو.",
        "انٽرا ڊي ۽ F&O جا سودا ڪاروبار جي آمدني آهن، سرمائي جو نفعو نه. 2026-27 کان ڪمپني جو بائي بيڪ (buyback) به سرمائي جو نفعو آهي: ان کي بائي بيڪ جي قيمت تي وڪري وانگر وجهو."])])

W = {
    "Jan": "جنوري", "Feb": "فيبروري", "Mar": "مارچ", "Apr": "اپريل", "Jun": "جون", "Jul": "جولاءِ", "Aug": "آگسٽ",
    "Sep": "سيپٽمبر", "Oct": "آڪٽوبر", "Nov": "نومبر", "Dec": "ڊسمبر",
    "the purchase date": "خريد جي تاريخ", "the sale date": "وڪري جي تاريخ", "the quantity": "تعداد",
    "the buy price": "خريد جي قيمت", "the sell price": "وڪري جي قيمت",
    "long-term, 12.5% over ₹1.25 lakh": "ڊگهي مدي جو، ₹1.25 لک کان مٿي 12.5%", "short-term, 20%": "ٿوري مدي جو، 20%",
    "long-term, 12.5%": "ڊگهي مدي جو، 12.5%", "short-term, slab rate": "ٿوري مدي جو، سليب جي شرح",
}

E = {
    # share-capital-gains-calculator: the form (tools/equity.py)
    "How you got them": "توهان کي ڪيئن مليا",
    "Did you buy the shares you sold, or inherit them?": "ڇا وڪرو ڪيل شيئر توهان خريد ڪيا هئا، يا ورثي ۾ مليا؟",
    "<b>Bought them</b>: enter your own purchase date and price. <b>Inherited, or got by gift or will</b>: enter the previous owner’s purchase date and cost, as their holding period and cost count as yours.":
        "<b>خريد ڪيا هئا</b>: پنهنجي خريد جي تاريخ ۽ قيمت وجهو. <b>ورثي، تحفي يا وصيت سان مليا</b>: اڳئين مالڪ جي خريد جي تاريخ ۽ لاڳت وجهو، "
        "ڇو ته انهن جي رکڻ جو وقت ۽ لاڳت توهان جا ڳڻيا وڃن ٿا.",
    "Bought them": "خريد ڪيا هئا", "Inherited, or got by gift or will": "ورثي، تحفي يا وصيت سان مليا",
    "Your sales": "توهان جا وڪرا", "Sale": "وڪرو",
    "One row for each purchase you sold. Sold shares bought on different days? Add a row for each day.":
        "هر خريد لاءِ هڪ قطار جيڪا توهان وڪرو ڪئي. مختلف ڏينهن تي خريد ڪيل شيئر وڪرو ڪيا؟ هر ڏينهن لاءِ قطار شامل ڪريو.",
    "Share name": "شيئر جو نالو", "Optional, to tell the sales apart": "اختياري، وڪرن کي الڳ سڃاڻڻ لاءِ",
    "Kind of share": "شيئر جو قسم", "Listed share, bought and sold on an exchange": "لسٽ ٿيل شيئر، ايڪسچينج تي خريد ۽ وڪرو ڪيل",
    "Listed share, STT not paid when you bought it": "لسٽ ٿيل شيئر، خريد وقت STT نه ڀريل", "Unlisted share": "غير لسٽ ٿيل شيئر",
    "Bought on": "خريد جي تاريخ", "Sold on": "وڪري جي تاريخ", "Quantity": "تعداد", "Number of shares sold": "وڪرو ڪيل شيئرن جو تعداد",
    "Buy price a share": "هڪ شيئر جي خريد قيمت", "₹, without charges. 0 for bonus shares.": "₹، خرچن کان سواءِ. بونس شيئرن لاءِ 0.",
    "Sell price a share": "هڪ شيئر جي وڪري قيمت", "₹, without charges": "₹، خرچن کان سواءِ",
    "Charges and the 2018 price": "خرچ ۽ 2018 جي قيمت",
    "Charges when buying": "خريد وقت خرچ", "Brokerage, stamp duty, GST on them. Leave out STT.": "بروڪريج، اسٽامپ ڊيوٽي، انهن تي GST. STT نه وجهو.",
    "Charges when selling": "وڪري وقت خرچ", "Brokerage, DP charges, GST on them. Leave out STT.": "بروڪريج، DP خرچ، انهن تي GST. STT نه وجهو.",
    "Price on 31 January 2018 a share": "31 جنوري 2018 تي هڪ شيئر جي قيمت",
    "Only for listed shares bought before 1 February 2018: the highest price quoted that day":
        "رڳو 1 فيبروري 2018 کان اڳ خريد ڪيل لسٽ ٿيل شيئرن لاءِ: ان ڏينهن جي سڀ کان وڌيڪ قيمت",
    "Add another sale": "ٻيو وڪرو شامل ڪريو",
    "Your income": "توهان جي آمدني", "Your other taxable income this year": "هن سال توهان جي ٻي ٽيڪس لائق آمدني",
    "Salary, interest, rent and so on after deductions, without these gains. 0 if none.":
        "ڪٽوتين کان پوءِ پگهار، وياج، ڪرايو وغيره، انهن نفعن کان سواءِ. نه هجي ته 0.",
    "Tax regime": "ٽيڪس نظام",     "Where you live for tax": "ٽيڪس لاءِ توهان ڪٿي جا رهاڪو آهيو",
    "The rest of your year": "توهان جو باقي سال",
    "Other long-term gains on listed shares and equity funds this year": "هن سال لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن تي ٻيا ڊگهي مدي جا نفعا",
    "Sold elsewhere. The ₹1.25 lakh tax-free limit is shared across all of them.": "ٻئي هنڌ وڪرو ڪيل. ₹1.25 لک جي ٽيڪس کان آزاد حد انهن سڀني ۾ ورهايل آهي.",
    "Other short-term gains on listed shares and equity funds this year": "هن سال لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن تي ٻيا ٿوري مدي جا نفعا",
    "Taxed at 20%": "20% تي ٽيڪس",
    "Long-term capital losses brought forward": "اڳيان کنيل ڊگهي مدي جا سرمائي نقصان",
    "From returns for the last 8 years, filed on time": "پوين 8 سالن جي وقت تي ڀريل ريٽرنن مان",
    "Short-term capital losses brought forward": "اڳيان کنيل ٿوري مدي جا سرمائي نقصان",
    "Can meet any capital gain": "ڪنهن به سرمائي نفعي مان ڪٽجي سگهي ٿو",
    "Previous owner’s purchase date": "اڳئين مالڪ جي خريد جي تاريخ", "Previous owner’s cost a share": "اڳئين مالڪ جي هڪ شيئر جي لاڳت",
    "Previous owner’s charges when buying": "اڳئين مالڪ جا خريد وقت خرچ",
    # share-capital-gains-calculator: results (static/t/eq-share.js, t/eq-common.js)
    "Add a sale to see the gain and the tax.": "نفعو ۽ ٽيڪس ڏسڻ لاءِ وڪرو شامل ڪريو.",
    "Add a sale: the dates you bought and sold, the quantity and the two prices.": "وڪرو شامل ڪريو: خريد ۽ وڪري جون تاريخون، تعداد ۽ ٻئي قيمتون.",
    "No tax": "ٽيڪس ناهي", "<em>No tax</em> on these sales": "انهن وڪرن تي <em>ٽيڪس ناهي</em>",
    "Losses cancel the gains.": "نقصان نفعن کي ختم ڪن ٿا.",
    "The gains are long-term gains on listed shares and equity funds, within the ₹1.25 lakh a year that is tax-free.":
        "نفعا لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن جا ڊگهي مدي وارا آهن، سال جي ₹1.25 لک اندر جيڪي ٽيڪس کان آزاد آهن.",
    "Your other income is low enough that the unused basic exemption or the rebate covers the tax.":
        "توهان جي ٻي آمدني ايتري گهٽ آهي جو اڻ استعمال ٿيل بنيادي ڇوٽ يا rebate ٽيڪس کي ڍڪي ٿي.",
    "Your long-term gains on listed shares and equity funds are inside the ₹1.25 lakh free limit.":
        "لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن تي توهان جا ڊگهي مدي جا نفعا ₹1.25 لک جي آزاد حد اندر آهن.",
    "Held": "رکيا", "Taxed as": "ٽيڪس جو قسم", "Cost": "لاڳت", "Sale value less charges": "وڪري جي رقم گهٽ خرچ", "Gain or loss": "نفعو يا نقصان",
    "Short-term, listed shares (20%)": "ٿوري مدي جو، لسٽ ٿيل شيئر (20%)", "Short-term, unlisted shares (your slab rate)": "ٿوري مدي جو، غير لسٽ ٿيل شيئر (توهان جي سليب جي شرح)",
    "Long-term, listed shares": "ڊگهي مدي جو، لسٽ ٿيل شيئر", "Long-term, unlisted shares (12.5%)": "ڊگهي مدي جو، غير لسٽ ٿيل شيئر (12.5%)",
    "Long-term, 12.5% over ₹1.25 lakh": "ڊگهي مدي جو، ₹1.25 لک کان مٿي 12.5%", "Short-term, 20%": "ٿوري مدي جو، 20%",
    "Long-term, 12.5%": "ڊگهي مدي جو، 12.5%", "Short-term, slab rate": "ٿوري مدي جو، سليب جي شرح",
    "Of which tax-free, up to ₹1.25 lakh a year": "جنهن مان ٽيڪس کان آزاد، سال ۾ ₹1.25 لک تائين",
    "Your tax with these gains": "انهن نفعن سان توهان جو ٽيڪس", "Your tax without them": "انهن کان سواءِ توهان جو ٽيڪس", "Extra tax": "اضافي ٽيڪس",
    "Next steps:": "اڳيون قدم:", "Gains can mean advance tax": "نفعي سان اڳواٽ ٽيڪس ٿي سگهي ٿو",
    "Which ITR form? (short-term gains, or long-term gains above ₹1.25 lakh, usually mean ITR-2)":
        "ڪهڙو ITR فارم؟ (ٿوري مدي جو نفعو، يا ₹1.25 لک کان مٿي ڊگهي مدي جو نفعو هجي ته عام طور تي ITR-2)",
    "Got a broker statement?": "بروڪر جو اسٽيٽمينٽ آهي؟",
    _NEXT_EN: _NEXT_HI,
    "Inherited or gifted.": "ورثو يا تحفو.", _INH: _INH_HI,
    "Your cost is what the previous owner paid, and the time they held it counts as yours (Income-tax Act, 2025, section 73(1), Table Sl. No. 1; sections 2(101)(c) and 90(9)-(10); old sections 49(1) and 2(42A)). The 31 January 2018 rule applies by the previous owner’s purchase date.":
        _INH_HI.split("</b> ", 1)[1],
    "Add the highest price on 31 January 2018 under “Charges and the 2018 price” and your cost may rise, which cuts the gain.":
        "“خرچ ۽ 2018 جي قيمت” هيٺ 31 جنوري 2018 جي سڀ کان وڌيڪ قيمت وجهو ۽ توهان جي لاڳت وڌي سگهي ٿي، جنهن سان نفعو گهٽجي ٿو.",
    "Other gains you entered": "توهان جا وڌل ٻيا نفعا", "Losses set off": "ڪٽيل نقصان",
    "A short-term loss meets any gain, a long-term loss only long-term gains. Brought-forward losses work the same way.":
        "ٿوري مدي جو نقصان ڪنهن به نفعي مان، ڊگهي مدي جو نقصان رڳو ڊگهي مدي جي نفعي مان ڪٽجي ٿو. اڳيان کنيل نقصان به ائين ئي.",
    "Tax-free long-term gains on listed shares and equity funds": "لسٽ ٿيل شيئرن ۽ ايڪوٽي فنڊن تي ٽيڪس کان آزاد ڊگهي مدي جا نفعا",
    "Tax on your income and these gains": "توهان جي آمدني ۽ انهن نفعن تي ٽيڪس",
    "Slabs, special rates, rebate, surcharge and cess, worked out by the same engine as the slab calculator":
        "سليب، خاص شرحون، rebate، سرچارج ۽ سيس، سليب ڪيلڪيوليٽر واري ساڳي انجڻ سان ڳڻيل",
    "Less tax without them": "گهٽايو: انهن کان سواءِ ٽيڪس", "Your other income, and any other gains you entered": "توهان جي ٻي آمدني، ۽ توهان جا وڌل ٻيا نفعا",
    "STT (securities transaction tax) is not deducted from the gain. Short-term gains need STT on the sale; long-term gains on listed shares need it on the purchase as well, with exceptions the government has notified. Rates are for sales from 23 July 2024.":
        "STT (سيڪيورٽيز ٽرانزيڪشن ٽيڪس) نفعي مان نٿو گهٽجي. ٿوري مدي جي نفعي لاءِ وڪري تي STT ڀريل هئڻ گهرجي؛ لسٽ ٿيل شيئرن جي ڊگهي مدي جي نفعي لاءِ "
        "خريد تي به، سرڪار جي جاري ڪيل ڇوٽن کان سواءِ. شرحون 23 جولاءِ 2024 کان ٿيل وڪري لاءِ آهن.",
    "Bought": "خريد", "Sold": "وڪرو",
}

P = [
    # share-capital-gains-calculator
    (r"^Sale (\d+)$", "وڪرو $1"),
    (r"^Trade (\d+)$", "سودو $1"),
    (r"^Table: (.+) \(scrollable\)$", "جدول: $1 (اسڪرول ڪريو)"),
    (r"^1 month$", "1 مهينو"),
    (r"^(\d+) months?$", "$1 مهينا"),
    (r"^(\d+ years?) (\d+ (?:months?|days?)(?: \d+ days?)?)$", "$1 $2"),
    (r"^(\d+ months?) (\d+ days?)$", "$1 $2"),
    (r"^(\d{1,2}) (" + _SM + r") (\d{4})$", "$1 $2 $3"),
    (r"^(" + _MISS + r"), (.+)$", "$1, $2"),
    (r"^(" + _MISS + r") and (" + _MISS + r")$", "$1 ۽ $2"),
    (r"^(\d{4}-\d{2}(?:, \d{4}-\d{2})*) and (\d{4}-\d{2})$", "$1 ۽ $2"),
    (r"^Sale (\d+) is not counted yet: add (.+)\.$", "وڪرو $1 اڃا نه ڳڻيو ويو: $2 وجهو."),
    (r"^Sale (\d+): the sale date is before the purchase date\. Check the two dates\.$", "وڪرو $1: وڪري جي تاريخ خريد جي تاريخ کان اڳ آهي. ٻئي تاريخون جانچيو."),
    (r"^Sale (\d+) is before 23 July 2024, when today’s capital gains rates began\. This calculator covers sales on or after that date\.$",
     "وڪرو $1 23 جولاءِ 2024 کان اڳ جو آهي، جڏهن اڄ جون سرمائي نفعي جون شرحون شروع ٿيون. هي ڪيلڪيوليٽر ان تاريخ يا ان کان پوءِ جي وڪري لاءِ آهي."),
    (r"^Your sales fall in different tax years \((.+)\)\. Each year has its own ₹1\.25 lakh exemption and slabs, so enter one year’s sales at a time\.$",
     "توهان جا وڪرا مختلف ٽيڪس سالن ۾ آهن ($1). هر سال جي پنهنجي ₹1.25 لک جي ڇوٽ ۽ سليب آهن، تنهنڪري هڪ وقت ۾ هڪ سال جا وڪرا وجهو."),
    (r"^Tax on these sales: <em>" + A + r"</em>$", "هن وڪري تي ٽيڪس: <em>$1</em>"),
    (r"^A loss of <em>" + A + r"</em>, so no tax$", "<em>$1</em> جو نقصان، تنهنڪري ڪو ٽيڪس ناهي"),
    (r"^(" + _SUB + r".+?\.) (" + _SUB + r".+)$", "$1 $2"),
    (r"^That is ([\d.]+%) of the " + A + r" you gained\.$", "اهو توهان جي $2 جي نفعي جو $1 آهي."),
    (r"^A loss of " + A + r" carries forward for 8 years if you file your return by the due date\.$",
     "$1 جو نقصان 8 سال اڳتي وڃي ٿو، جيڪڏهن توهان آخري تاريخ تائين ريٽرن ڀريو."),
    (r"^This sale falls after tax year (\d{4}-\d{2}); the figures use the (\d{4}-\d{2}) slabs\.$",
     "هي وڪرو ٽيڪس سال $1 کان پوءِ جو آهي؛ انگ $2 جي سليب موجب آهن."),
    (r"^((?:<b>Sale \d+|<b>Inherited or gifted\.|Sale \d+ is not counted).+?)<br>(.+)$", "$1<br>$2"),
    (r"^<b>Sale (\d+) was bought before 1 February 2018\.</b> (.+)$", "<b>وڪرو $1 1 فيبروري 2018 کان اڳ خريد ٿيو هو.</b> $2"),
    (r"^Sale (\d+) was bought before 1 February 2018\.$", "وڪرو $1 1 فيبروري 2018 کان اڳ خريد ٿيو هو."),
    (r"^<b>Sale (\d+):</b> (.+)$", "<b>وڪرو $1:</b> $2"),
    (r"^Sale (\d+):$", "وڪرو $1:"),
    (r"^the cost is raised from " + A + r" to " + A + r" because of the 31 January 2018 value\.$",
     "31 جنوري 2018 جي قيمت سبب لاڳت $1 مان وڌي $2 ٿي وئي آهي."),
    (r"^<b>Sale (\d+) is (\d+) days? short of long-term\.</b> (.+)$", "<b>وڪرو $1 ڊگهي مدي جو ٿيڻ کان $2 ڏينهن پوئتي آهي.</b> $3"),
    (r"^Sale (\d+) is (\d+) days? short of long-term\.$", "وڪرو $1 ڊگهي مدي جو ٿيڻ کان $2 ڏينهن پوئتي آهي."),
    (r"^Sold on or after (\d{1,2} " + _SM + r" \d{4}), the gain would be taxed at 12\.5% instead of 20%\.$",
     "$1 تي يا ان کان پوءِ وڪرو ڪريو ها، ته نفعي تي 20% بدران 12.5% ٽيڪس لڳي ها."),
    (r"^(.+? sale(?:, less ₹[\d,.]+ charges)?); cost (.+?)\. Held (.+): " + _LBL + r"\.$", "$1؛ لاڳت $2. $3 رکيا: $4."),
    (r"^" + _Q + r" × " + A + r" = " + A + r" sale((?:, less ₹[\d,.]+ charges)?)$", "$1 × $2 = $3 وڪرو$4"),
    (r"^" + _Q + r" × " + A + r" \+ " + A + r" charges = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 + $3 خرچ = $4$5"),
    (r"^" + _Q + r" × " + A + r" = " + A + r"((?:, raised to ₹[\d,.]+ for 31 January 2018)?)$", "$1 × $2 = $3$4"),
    (r"^, less " + A + r" charges$", "، گهٽ $1 خرچ"),
    (r"^, raised to " + A + r" for 31 January 2018$", "، 31 جنوري 2018 لاءِ وڌي $1"),
    (r"^Long-term " + A + r", short-term " + A + r"\. They count towards the same limits\.$", "ڊگهي مدي جو $1، ٿوري مدي جو $2. اهي انهن ئي حدن ۾ ڳڻيا وڃن ٿا."),
    (r"^The first " + A + r" a year \(section 198 of the Income-tax Act, 2025; 112A before\)$", "سال جا پهريان $1 (انڪم ٽيڪس ايڪٽ 2025 جو سيڪشن 198؛ اڳ ۾ 112A)"),
    (r"^Tax on my share sales for (\d{4}-\d{2}): " + A + r" on gains of " + A + r"\.$", "$1 ۾ منهنجي شيئر وڪري تي ٽيڪس: $3 جي نفعي تي $2."),
]

# ---- Lines the calculator once kept in English on every language page
E.update({
    "Taken as listed":
        "لسٽيڊ مڃيو ويو",
    "Regime and residence":
        "نظام ۽ رهائش",
    "New, resident":
        "نئون، رهاڪو",
    "Inherited, a gift?":
        "ورثي ۾ مليو، يا تحفو؟",
})
