"""Sindhi page hi/tds-late-interest-fee-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/tds_late.py (the form; the rates in RATES, read here too), static/t/tds-late.js."""
import config as C

from tools.i18n.sd.ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, MON, RATE
from tools.tds_late import RATES

Y = C.TAX_YEAR
_R1, _R15 = f"{RATES['late_deduct'] * 100:g}%", f"{RATES['late_pay'] * 100:g}%"   # 1%, 1.5%
_FEE = f"₹{RATES['fee_day']:,}"                                                      # ₹200

PAGE = dict(
    name="TDS دير جو وياج ۽ ليٽ في",
    title=f"TDS دير جو وياج ۽ ليٽ في ڪيلڪيوليٽر، سنڌي ۾ | {C.SITE_NAME}",
    desc=f"TDS دير سان ڪٽيو، ڪٽيو ئي نه يا دير سان جمع ڪرايو؟ {_R1} ۽ {_R15} مهيني جو وياج ۽ دير سان ڀريل اسٽيٽمينٽ جي "
         f"{_FEE} روزانو في، هر قدم سان ڏسو.",
    blurb=f"TDS دير سان ڪٽڻ يا جمع ڪرائڻ تي {_R1} ۽ {_R15} مهيني جو وياج، ۽ دير سان ڀريل اسٽيٽمينٽ جي {_FEE} روزانو في.",
    h1="TDS دير جو وياج ۽ ليٽ في ڪيلڪيوليٽر",
    lede="آجر، ڪاروبار، ڪرائي تي TDS ڪٽيندڙ ڪرائيدار يا ملڪيت خريد ڪندڙ لاءِ. TDS جي رقم، ان کي ڪٽڻ جي تاريخ، "
         "توهان ڪڏهن ڪٽيو ۽ ڪڏهن جمع ڪرايو، ۽ اسٽيٽمينٽ ڪڏهن ڀريو، اهي وجهو. دير جي هر مهيني جو وياج ۽ ليٽ في ڏسو، حساب جي "
         "هر قدم سان.",
    small="1 اپريل 2026 کان ڏيڻي TDS لاءِ، انڪم ٽيڪس ايڪٽ 2025 هيٺ، اهڙي ادا ڪندڙ لاءِ جيڪو سرڪاري آفيس ناهي. TDS جي هڪ "
          "رقم، هڪ ئي ڀيري جمع. وياج وڌل TDS رقم تي، ويجهي رپئي تائين. هي هڪ ڪم جي شيٽ (worksheet) آهي: گهري ويندڙ "
          "رقم TRACES تي TDS جي پروسيسنگ طئي ڪري ٿي. " + SHORT,
    secs=[("ڇا لڳي ٿو، ۽ ڪڏهن کان", [
        f"TDS ڪٽيو نه، يا دير سان ڪٽيو: جنهن تاريخ تي ڪٽڻو هو ان کان ڪٽڻ جي تاريخ تائين، هر مهيني يا مهيني جي حصي جو {_R1} وياج "
        "(سيڪشن 398(3)(a)(i)، پراڻو 201(1A)(i)).",
        f"ڪٽيو، پر دير سان جمع ڪرايو: ڪٽڻ جي تاريخ کان (جمع جي آخري تاريخ کان نه) جمع ڪرائڻ جي تاريخ تائين، هر مهيني يا مهيني جي "
        f"حصي جو {_R15} وياج (سيڪشن 398(3)(a)(ii)، پراڻو 201(1A)(ii)).",
        f"اسٽيٽمينٽ دير سان ڀريو: آخري تاريخ جي ٻئي ڏينهن کان ڀرڻ واري ڏينهن تائين {_FEE} روزانو، اسٽيٽمينٽ جي TDS تائين محدود (سيڪشن 427، پراڻو 234E).",
        "وياج سادو وياج آهي. هڪ ئي TDS تي ٻئي حصا لڳي سگهن ٿا. وياج اسٽيٽمينٽ ڀرڻ کان اڳ ڀرڻو پوي ٿو (سيڪشن 398(3)(b))، "
        "۽ في به (سيڪشن 427(2)(b))."]),
          ("استعمال ٿيل آخري تاريخون", [
        "جمع، Form 138، 140، 144: ايندڙ مهيني جي 7 تاريخ تائين؛ مارچ ۾ ڪٽيل TDS 30 اپريل تائين (انڪم ٽيڪس رولز 2026 جو رول 218(2)).",
        "جمع ۽ اسٽيٽمينٽ، Form 141: ڪٽوتي واري مهيني جي ختم ٿيڻ کان 30 ڏينهن اندر (رول 218(3) ۽ 219(5)).",
        "ٽماهي اسٽيٽمينٽ، Form 138، 140، 144: 31 جولاءِ (اپريل کان جون)، 31 آڪٽوبر (جولاءِ کان سيپٽمبر)، 31 جنوري (آڪٽوبر کان "
        "ڊسمبر)، 31 مئي (جنوري کان مارچ) (رول 219(4)).",
        "دير سان ڪٽيو هجي ته جمع ۽ اسٽيٽمينٽ جون تاريخون ان مهيني کان هلن ٿيون جنهن ۾ توهان اصل ۾ ڪٽيو؛ ڪڏهن نه ڪٽيو هجي ته ان مهيني کان "
        "جنهن ۾ TDS ڏيڻي هئي. جيڪڏهن توهان جي اسٽيٽمينٽ جي آخري تاريخ مختلف رهي هجي، جهڙوڪ وڌائي وئي هجي، ته اها وجهو."]),
          ("مهينا ڪيئن ڳڻيا وڃن ٿا", [
        "مهيني جو حصو پورو مهينو آهي: سيڪشن 398(3)(a) ۾ “every month or part of a month” لکيل آهي، ۽ رول 269(b) ۾ “any "
        "fraction of a month shall be deemed to be a full month”.",
        "ڪهڙو مهينو، اهو متن طئي نٿو ڪري. هڪ پڙهڻي ۾ مدو جن ڪئلينڊر مهينن کي ڇهي ٿو اهي سڀ ڳڻيا وڃن ٿا: 31 مئي تي ڏيڻي، "
        "1 جون تي ڪٽيو ته 2 مهينا. ٻي ۾ شروع واري تاريخ کان مهينا ڳڻيا وڃن ٿا: 31 مئي کان 1 جون 1 مهينو. هي صفحو ڪئلينڊر مهينا "
        "وٺي ٿو، جيستائين توهان ٻيو نه چونڊيو، ۽ ٻي پڙهڻي جو نتيجو به ڏيکاري ٿو. پنهنجي اڪائونٽنٽ يا TRACES جي ڊيفالٽ خلاصي سان "
        "جانچ ڪريو.",
        "گول ڪرڻ: رول 269(c) “payable by the assessee” وياج لاءِ رقم کي ₹100 جي ضرب تائين هيٺ ڪري ٿو. TDS جي پروسيسنگ "
        "ادا ڪندڙ تي اهو لاڳو ڪري ٿي يا نه، اهو پڪو ناهي، تنهنڪري صفحو پوري رقم تي حساب ڪري ٿو ۽ فرق هجي ته گول ڪيل "
        "انگ نوٽ ۾ ڏيکاري ٿو.",
        "اسٽيٽمينٽ دير سان ڀرڻ تي ٽيڪس آفيسر (Assessing Officer) ₹10,000 کان ₹1,00,000 تائين ڏنڊ به لڳائي سگهي ٿو "
        "(سيڪشن 461، پراڻو 271H)؛ TDS، في ۽ وياج ڀري آخري تاريخ جي هڪ مهيني اندر اسٽيٽمينٽ ڀري ڇڏيو ته دير جو ڏنڊ "
        "ناهي.",
        "1 اپريل 2026 کان اڳ ڏيڻي TDS (ادائگي يا ڪريڊٽ، جيڪو پهريان هجي، 31 مارچ 2026 يا ان کان اڳ) تي 1961 جو ايڪٽ لاڳو آهي "
        "(سيڪشن 201(1A) ۽ 234E)."])])

_HOW = r"(calendar months touched|months from the start date)"
_NM = r"(\d+ months?)"

W = {
    "calendar months touched": "ڇهيل ڪئلينڊر مهينا", "months from the start date": "شروع جي تاريخ کان مهينا",
    "calendar months": "ڪئلينڊر مهينا", "months counted from the start date": "شروع جي تاريخ کان ڳڻيل مهينا",
    "for deducting late": "دير سان ڪٽڻ جو", "for not deducting": "نه ڪٽڻ جو", "for depositing late": "دير سان جمع ڪرائڻ جو",
    "late fee": "ليٽ في",
    ", the date you deducted it": "، توهان جي ڪٽڻ جي تاريخ", ", the date you deposited it": "، توهان جي جمع ڪرائڻ جي تاريخ",
    ", the date of the payee’s return (398(3)(c))": "، وصول ڪندڙ جي ريٽرن جي تاريخ (398(3)(c))",
}

E = {
    # tds-late-interest-fee-calculator: the form (tools/tds_late.py)
    "The TDS": "TDS", "TDS amount": "TDS جي رقم",
    "The tax that should have been deducted on this payment": "اهو ٽيڪس جيڪو هن ادائگي تي ڪٽجڻ گهرجي ها",
    "Date it should have been deducted": "ڪٽڻ جي مقرر تاريخ",
    "The date you paid or credited the amount, whichever came first": "جنهن تاريخ تي توهان رقم ادا يا ڪريڊٽ ڪئي، جيڪا پهريان هجي",
    "Did you deduct it?": "ڇا توهان ڪٽيو؟", "Yes, late": "ها، دير سان", "Yes, on time": "ها، وقت تي", "No, not deducted": "نه، نه ڪٽيو",
    "Date you actually deducted it": "اصل ۾ ڪٽڻ جي تاريخ", "Only if you deducted it late": "رڳو جيڪڏهن دير سان ڪٽيو",
    "Date you deposited it": "جمع ڪرائڻ جي تاريخ", "Or the day you plan to deposit it": "يا جنهن ڏينهن جمع ڪرائڻ جو ارادو آهي",
    "The statement": "اسٽيٽمينٽ", "Statement or return": "اسٽيٽمينٽ يا ريٽرن",
    "This also sets the deposit due date": "ان سان جمع جي آخري تاريخ به طئي ٿئي ٿي",
    "Form 140: quarterly statement, payments to residents (old 26Q)": "Form 140: ٽماهي اسٽيٽمينٽ، رهاڪن کي ادائگيون (پراڻو 26Q)",
    "Form 138: quarterly statement, salary (old 24Q)": "Form 138: ٽماهي اسٽيٽمينٽ، پگهار (پراڻو 24Q)",
    "Form 144: quarterly statement, payments to non-residents (old 27Q)": "Form 144: ٽماهي اسٽيٽمينٽ، غير رهاڪن کي ادائگيون (پراڻو 27Q)",
    "Form 141: challan-cum-statement, rent or property bought by an individual, 194M payments, crypto":
        "Form 141: چالان سميت اسٽيٽمينٽ، فرد طرفان ڪرايو يا ملڪيت جي خريد، 194M ادائگيون، ڪرپٽو",
    "Due date of the statement": "اسٽيٽمينٽ جي آخري تاريخ",
    "Blank: worked out from the Rules for the quarter or month of deduction": "خالي: ڪٽوتي جي ٽماهي يا مهيني لاءِ رولز مان ڳڻي ويندي",
    "Date you filed it": "ڀرڻ جي تاريخ",
    "Or the day you plan to file it. Blank: no late fee is worked out": "يا جنهن ڏينهن ڀرڻ جو ارادو آهي. خالي: ليٽ في نه ڳڻي ويندي",
    "TDS in the whole statement": "سڄي اسٽيٽمينٽ ۾ TDS",
    "The fee can’t be more than this. Blank: the TDS amount above": "في ان کان وڌيڪ نٿي ٿي سگهي. خالي: مٿيون TDS رقم",
    "Counting months, and the payee’s own return": "مهينن جي ڳڻپ، ۽ وصول ڪندڙ جو پنهنجو ريٽرن",
    "Count part of a month as": "مهيني جو حصو ڳڻيو",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "ايڪٽ “every month or part of a month” چوي ٿو پر اهو نٿو ٻڌائي ته ڪهڙو مهينو. ڪئلينڊر مهينا ساڳيو يا وڌيڪ ڏين ٿا.",
    "Each calendar month touched": "هر ڇهيل ڪئلينڊر مهينو", "Months from the start date": "شروع جي تاريخ کان مهينا",
    "Payee filed their return on": "وصول ڪندڙ پنهنجو ريٽرن هن تاريخ ڀريو",
    "Only if you did not deduct, the payee has filed, counted this income and paid the tax, and an accountant certifies it in Form 149":
        "رڳو جيڪڏهن توهان نه ڪٽيو، وصول ڪندڙ ريٽرن ڀريو، هي آمدني ڳڻي ۽ ٽيڪس ڀريو، ۽ اڪائونٽنٽ Form 149 ۾ تصديق ڪري",
    "Interest and fee on this TDS": "هن TDS تي وياج ۽ في",
    "Keep a TDS ledger for the year": "سال جو TDS ليجر رکو", "Check the TDS rate and limit": "TDS جي شرح ۽ حد جانچيو",
    # tds-late-interest-fee-calculator: results (static/t/tds-late.js)
    "The rates did not load. Reload the page.": "شرحون لوڊ نه ٿيون. صفحو ٻيهر لوڊ ڪريو.",
    "Enter the TDS amount and the date it should have been deducted.": "TDS جي رقم ۽ ڪٽڻ جي مقرر تاريخ وجهو.",
    "The TDS amount can’t be below zero.": "TDS جي رقم صفر کان گهٽ نٿي ٿي سگهي.",
    "Enter the date the TDS should have been deducted: the date you paid or credited the amount, whichever came first.":
        "TDS ڪٽڻ جي مقرر تاريخ وجهو: جنهن تاريخ تي توهان رقم ادا يا ڪريڊٽ ڪئي، جيڪا پهريان هجي.",
    "Enter the date you actually deducted the TDS, or choose “Yes, on time” or “No, not deducted”.":
        "اصل ۾ TDS ڪٽڻ جي تاريخ وجهو، يا “ها، وقت تي” يا “نه، نه ڪٽيو” چونڊيو.",
    "The date you deducted can’t be before the date it should have been deducted. If you deducted early, choose “Yes, on time”.":
        "ڪٽڻ جي تاريخ مقرر تاريخ کان اڳ نٿي ٿي سگهي. جيڪڏهن اڳ ڪٽيو ته “ها، وقت تي” چونڊيو.",
    "Enter the date you deposited the TDS, or the day you plan to.": "TDS جمع ڪرائڻ جي تاريخ وجهو، يا جنهن ڏينهن جو ارادو آهي.",
    "The deposit date can’t be before the date you deducted the TDS.": "جمع جي تاريخ TDS ڪٽڻ جي تاريخ کان اڳ نٿي ٿي سگهي.",
    "The deposit date can’t be before the date the TDS should have been deducted.": "جمع جي تاريخ TDS ڪٽڻ جي مقرر تاريخ کان اڳ نٿي ٿي سگهي.",
    "No interest or fee <em>on these dates</em>": "<em>انهن تاريخن تي</em> نه وياج نه في",
    "No interest or fee on these dates": "انهن تاريخن تي نه وياج نه في",
    "No interest or fee on these dates.": "انهن تاريخن تي نه وياج نه في.",
    "TDS deducted and deposited on time and the statement filed by its due date.": "TDS وقت تي ڪٽيو ۽ جمع ڪرايو ويو ۽ اسٽيٽمينٽ آخري تاريخ تائين ڀريو ويو.",
    "TDS deducted and deposited on time.": "TDS وقت تي ڪٽيو ۽ جمع ڪرايو ويو.",
    "Late statement fee": "دير سان اسٽيٽمينٽ جي في", "Days late": "دير جا ڏينهن", "Not entered": "نه وڌو ويو",
    "Deposit was due by": "جمع جي آخري تاريخ", "Statement was due by": "اسٽيٽمينٽ جي آخري تاريخ",
    "Pay the interest before you file the statement (section 398(3)(b)). Add the filing date to see any late fee.":
        "اسٽيٽمينٽ ڀرڻ کان اڳ وياج ڀريو (سيڪشن 398(3)(b)). ڪا ليٽ في ڏسڻ لاءِ ڀرڻ جي تاريخ وجهو.",
    "Should have been deducted on": "ڪٽڻ جي مقرر تاريخ", "The date of payment or credit, whichever came first": "ادائگي يا ڪريڊٽ جي تاريخ، جيڪا پهريان هجي",
    "Interest for deducting late, 398(3)(a)(i), old 201(1A)": "دير سان ڪٽڻ جو وياج، 398(3)(a)(i)، پراڻو 201(1A)",
    "Interest for not deducting, 398(3)(a)(i), old 201(1A)": "نه ڪٽڻ جو وياج، 398(3)(a)(i)، پراڻو 201(1A)",
    "Deducted on time, so nothing is charged": "وقت تي ڪٽيو، تنهنڪري ڪجهه نٿو لڳي",
    "Deposit due date": "جمع جي آخري تاريخ",
    "The 7th of the next month after you deducted it (rule 218)": "ڪٽڻ کان پوءِ ايندڙ مهيني جي 7 تاريخ (رول 218)",
    "The 7th of the next month after the TDS fell due (rule 218)": "TDS ڏيڻي ٿيڻ کان پوءِ ايندڙ مهيني جي 7 تاريخ (رول 218)",
    "30 April, for March after you deducted it (rule 218)": "30 اپريل، مارچ لاءِ، ڪٽڻ کان پوءِ (رول 218)",
    "30 April, for March after the TDS fell due (rule 218)": "30 اپريل، مارچ لاءِ، TDS ڏيڻي ٿيڻ کان پوءِ (رول 218)",
    "30 days from the end of the month after you deducted it (rule 218)": "ڪٽڻ کان پوءِ مهيني جي آخر کان 30 ڏينهن (رول 218)",
    "30 days from the end of the month after the TDS fell due (rule 218)": "TDS ڏيڻي ٿيڻ کان پوءِ مهيني جي آخر کان 30 ڏينهن (رول 218)",
    "Interest for depositing late, 398(3)(a)(ii)": "دير سان جمع ڪرائڻ جو وياج، 398(3)(a)(ii)",
    "Interest for depositing late, 398(3)(a)(ii), old 201(1A)": "دير سان جمع ڪرائڻ جو وياج، 398(3)(a)(ii)، پراڻو 201(1A)",
    "Nothing was deducted, so this part does not apply": "ڪجهه ڪٽيو نه ويو، تنهنڪري هي حصو لاڳو ناهي",
    "Statement due date": "اسٽيٽمينٽ جي آخري تاريخ",
    "Form 141: 30 days from the end of the month (rule 219(5))": "Form 141: مهيني جي آخر کان 30 ڏينهن (رول 219(5))",
    "Late fee, section 427, old 234E": "ليٽ في، سيڪشن 427، پراڻو 234E",
    "Enter the date you filed or plan to file to work it out": "ڳڻڻ لاءِ ڀرڻ جي تاريخ يا ارادي واري تاريخ وجهو",
    "Interest and fee in all": "ڪل وياج ۽ في",
    "The 1% runs to the payee’s return only if you are not treated as in default: the payee included the income, paid the tax, and an accountant certifies it in Form 149 (section 398(2)).":
        "1% وصول ڪندڙ جي ريٽرن تائين تڏهن ئي هلي ٿو جڏهن توهان کي ڊيفالٽر (in default) نه مڃيو وڃي: وصول ڪندڙ آمدني ڳڻي، ٽيڪس ڀريو، ۽ اڪائونٽنٽ "
        "Form 149 ۾ ان جي تصديق ڪري (سيڪشن 398(2)).",
    "The Act runs the 1% to the date the tax “is deducted”. Where it never was, we count to the date you deposit it. That reading is not confirmed; if the payee has filed and paid, see the optional box for the payee’s return.":
        "ايڪٽ 1% کي ان تاريخ تائين هلائي ٿو جڏهن ٽيڪس “is deducted”. جتي ڪڏهن ڪٽيو ئي نه ويو، اسان جمع ڪرائڻ جي تاريخ تائين ڳڻيون ٿا. هي پڙهڻي "
        "پڪي ناهي؛ جيڪڏهن وصول ڪندڙ ريٽرن ڀري ٽيڪس ڏئي ڇڏيو هجي، ته وصول ڪندڙ جي ريٽرن وارو اختياري خانو ڏسو.",
    "The statement date follows the month the TDS fell due. If your statement for it was due on another date, enter it.":
        "اسٽيٽمينٽ جي تاريخ ان مهيني موجب آهي جنهن ۾ TDS ڏيڻي ٿي. جيڪڏهن ان لاءِ توهان جي اسٽيٽمينٽ جي آخري تاريخ ٻي هئي، ته اها وجهو.",
}

P = [
    # tds-late-interest-fee-calculator (static/t/tds-late.js)
    (r"^Interest and fee: " + EM + A + EM2 + r"$", "وياج ۽ في: $1$2$3"),
    (r"^(.+)\. Months counted as " + _HOW + r"\.$", "$1. مهينا ڳڻڻ جو طريقو: $2."),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee), (.+)$", "$2 $1, $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee) and (.+)$", "$2 $1 ۽ $3"),
    (r"^" + A + r" (for deducting late|for not deducting|for depositing late|late fee)$", "$2 $1"),
    (r"^Deducting late, " + RATE + r" a month$", "دير سان ڪٽڻ، مهيني ۾ $1"),
    (r"^Depositing late, " + RATE + r" a month$", "دير سان جمع ڪرائڻ، مهيني ۾ $1"),
    (r"^<b>Penalty risk\.</b> Filed more than a month after " + D + r", so the Assessing Officer may also impose a penalty of " + A + r" to " + A
     + r" \(section 461, old 271H\)\.$",
     "<b>ڏنڊ جو خطرو.</b> $1 کان هڪ مهيني کان وڌيڪ پوءِ ڀريو، تنهنڪري ٽيڪس آفيسر (Assessing Officer) $2 کان $3 تائين ڏنڊ به "
     "لڳائي سگهي ٿو (سيڪشن 461، پراڻو 271H)."),
    (r"^<b>No penalty for the delay</b> if the TDS, the fee and the interest are paid before you file, and you file by " + D + r" \(section 461\(2\)\)\.$",
     "<b>دير جو ڪو ڏنڊ ناهي</b>، جيڪڏهن TDS، في ۽ وياج ڀرڻ کان اڳ ادا ڪيا وڃن ۽ توهان $1 تائين ڀري ڇڏيو (سيڪشن 461(2))."),
    (r"^" + D + r" to " + D + r"(, the date you deducted it|, the date you deposited it|, the date of the payee’s return \(398\(3\)\(c\)\)): " + _NM
     + r" \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$", "$1 کان $2$3 تائين: $4 ($5). $6 × $7 × $8"),
    (r"^Deposited on " + D + r", by the due date, so nothing is charged$", "$1 تي جمع ڪرايو، آخري تاريخ تائين، تنهنڪري ڪجهه نٿو لڳي"),
    (r"^Deposited on " + D + r", after the due date, so interest runs from the date of deduction, " + D + r": " + _NM + r" \(" + _HOW + r"\)\. "
     + A + r" × " + RATE + r" × (\d+)$",
     "$1 تي جمع ڪرايو، آخري تاريخ کان پوءِ، تنهنڪري وياج ڪٽڻ جي تاريخ $2 کان هلي ٿو: $3 ($4). $5 × $6 × $7"),
    (r"^Form (\d{3}): the quarter’s due date \(rule 219\(4\)\)$", "Form $1: ٽماهي جي آخري تاريخ (رول 219(4))"),
    (r"^Filed on " + D + r", by the due date, so no fee$", "$1 تي ڀريو، آخري تاريخ تائين، تنهنڪري ڪا في ناهي"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", capped at the tax deductible, " + A + r"$",
     "$1 کان $2 تائين: $3 × $4 = $5، ڪٽڻ لائق ٽيڪس $6 تائين محدود"),
    (r"^" + D + r" to " + D + r": (\d+ days?) × " + A + r" = " + A + r", under the cap of " + A + r"$",
     "$1 کان $2 تائين: $3 × $4 = $5، $6 جي حد اندر"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of " + A
     + r" \((.+)\), " + A + r" in all\. The Act does not say which month it means\.$",
     "<b>ڳڻڻ جو ٻيو طريقو.</b> $1 سان وياج $3 بدران $2 ٿئي ٿو ($4)، ڪل $5. ايڪٽ اهو نٿو ٻڌائي ته ڪهڙو مهينو مراد آهي."),
    (r"^" + _NM + r" at " + RATE + r", " + _NM + r" at " + RATE + r"$", "$2 تي $1، $4 تي $3"),
    (r"^" + _NM + r" at " + RATE + r"$", "$2 تي $1"),
    (r"^If the TDS is rounded down to " + A + r" first \(rule 269\(c\), not confirmed for TDS interest\), the interest is " + A + r"\.$",
     "جيڪڏهن TDS کي پهريان $1 تائين هيٺ گول ڪيو وڃي (رول 269(c)؛ TDS جي وياج لاءِ پڪو ناهي)، ته وياج $2 ٿئي ٿو."),
    (r"^The deposit and statement dates follow (" + MON + r"), the month you deducted\. If your statement for that payment was due on another date, enter it\.$",
     "جمع ۽ اسٽيٽمينٽ جون تاريخون $1 کان هلن ٿيون، جنهن مهيني توهان ڪٽيو. جيڪڏهن ان ادائگي جو اسٽيٽمينٽ ٻي تاريخ تائين ڏيڻو هو، ته اها وجهو."),
    (r"^The TDS in the whole statement can’t be less than this TDS, so the cap is " + A + r"\.$",
     "سڄي اسٽيٽمينٽ جي TDS هن TDS کان گهٽ نٿي ٿي سگهي، تنهنڪري حد $1 آهي."),
    (r"^This works under the Income-tax Act, 2025, for TDS due from " + D + r"\. Where the payment or credit was on or before 31 March 2026, the 1961 Act applies \(sections 201\(1A\) and 234E\)\.$",
     "هي انڪم ٽيڪس ايڪٽ 2025 هيٺ $1 کان ڏيڻي TDS لاءِ آهي. جتي ادائگي يا ڪريڊٽ 31 مارچ 2026 يا ان کان اڳ ٿيو، اتي 1961 جو ايڪٽ لاڳو آهي (سيڪشن 201(1A) ۽ 234E)."),
    (r"^TDS late interest and fee: " + A + r" \(" + A + r" for deducting late, " + A + r" for depositing late, " + A + r" late fee\)\. Worked out on TaxBachat; not advice\.$",
     "TDS دير جو وياج ۽ في: $1 (دير سان ڪٽڻ جو $2، دير سان جمع ڪرائڻ جو $3، ليٽ في $4). TaxBachat تي ڳڻيل؛ صلاح نه."),
]
