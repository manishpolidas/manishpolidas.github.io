"""Sanskrit page sa/tax-demand-interest-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/demand_interest.py (the form; the rate, days and rounding step in RATES, read here too),
static/t/demand-interest.js. The month-counting words are the same as on this language's TDS late interest page."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.demand_interest import RATES

_R = f"{RATES['rate'] * 100:g}%"        # 1%
_N = f"{RATES['days']}"                  # 30
_RS = f"₹{RATES['round']:,}"             # ₹100

PAGE = dict(
    name="करयाचनोपरि व्याजः",
    title="करयाचनाव्याजगणकं (धारा 411), संस्कृते" + " | " + C.SITE_NAME,
    desc=f"याचनासूचना (demand notice) प्राप्ता? दानस्य {_N} दिनानाम् अन्तिमतिथिः, ततः मासे {_R} व्याजः, किस्तयः व्याजमुक्तिः वा कदा याचनीया, पश्यतु।",
    blurb=f"याचनासूचनायाः अन्तिमतिथिः, ततः मासे {_R} व्याजः, किस्तीनां मुक्तेः च मार्गाः।",
    h1="करयाचनाव्याजगणकम्",
    lede="आयकरविभागात् याचनासूचना (notice of demand) प्राप्ता चेत्। राशिं, सूचनाप्राप्तितिथिं, यत् दत्तं तत् च लिखतु। दानस्य अन्तिमतिथिं, ततः प्रतिमासं व्याजं, किस्तयः अधिकः कालः व्याजमुक्तिः वा कदा याचितुं शक्यते इति च पश्यतु।",
    small="1 एप्रिल 2026 तः प्राप्तानां याचनासूचनानां कृते, आयकर-अधिनियमः, 2025 अनुसारम्। प्रत्येकं दानं सूचनाराशेः न्यूनीक्रियते, पूर्वतनं प्रथमम्। एतत् कार्यपत्रम् (worksheet): देयः राशिः ई-फाइलिङ्-पोर्टले दृश्यमाना याचना एव।" + " " + SHORT,
    secs=[("अधिनियमः किं वदति", [
        f"सूचनाप्राप्तिदिनात् {_N} दिनेषु ददातु, अथवा सूचनायां लिखिते न्यूनतरे काले (धारा 411(1), पुरातनी 220(1))।",
        f"ततः अन्तिमतिथेः परदिनात् दानदिनपर्यन्तं प्रतिमासस्य मासांशस्य वा {_R} सरलव्याजः (धारा 411(3), पुरातनी 220(2))। मासांशः पूर्णमासः गण्यते (नियमः 269(b)), राशिः च {_RS} गुणितं यावत् अधः क्रियते (नियमः 269(c))।",
        "कः मासः इति अधिनियमस्य पाठः न निश्चिनोति: इदं पृष्ठं कालस्य आरम्भात् मासान् गणयति, यावत् भवान् पञ्चाङ्गमासान् न चिनोति, अन्यपद्धतेः फलम् अपि दर्शयति। प्रत्येकं दानं सूचनाराशेः न्यूनीक्रियते, पूर्वतनं प्रथमम्; विभागः दानं करे व्याजे च कथं विभजति इति अत्र निश्चितं न।",
    ]), ("किस्तयः, मुक्तिः, अपीलः च", [
        "अधिकः कालः किस्तयः वा: अन्तिमतिथेः पूर्वं करनिर्धारणाधिकारिणे (Assessing Officer) आवेदनं ददातु (धारा 411(5))। पश्चात् काचित् किस्तिः त्यक्ता चेत्, शेषः समग्रः राशिः तस्मात् दिनात् एव प्रमादे (धारा 411(11))।",
        "व्याजमुक्तिः: त्रयः अपि नियमाः सन्ति चेत् आवेदने व्याजः न्यूनीकर्तुं मोचयितुं वा शक्यते: दाने वास्तविकं कष्टम्, विलम्बः भवतः वशात् बहिः, भवता करनिर्धारणे वसूल्यां च सहयोगः कृतः (धारा 411(7))। आवेदनप्राप्तिमासान्तात् 12 मासेषु आदेशः (धारा 411(8))।",
        "अपीलः कृतः चेत्: अपीले लम्बिते विवादितराशेः विषये करनिर्धारणाधिकारी भवन्तं प्रमादिनं न मन्येत (धारा 411(12)); अनेन वसूली स्थगति, न तु व्याजः। अपीले याचना न्यूना चेत् व्याजः अपि न्यूनः, अधिकं दत्तं च प्रत्यागच्छति (धारा 411(6))। धारा 439 दण्डयाचनायां अपीलादेशतिथिपर्यन्तं व्याजः नास्ति (धारा 411(3)(b), वित्त-अधिनियमः, 2026)।",
        "1 एप्रिल 2026 तः पूर्वं प्राप्ता सूचना 1961 अधिनियमस्य (धारा 220) अधीना; तस्याः गणना अत्र नास्ति।",
    ])])

_HOW = r"(calendar months touched|months from the start date)"

W = {
    "calendar months touched": "स्पृष्टाः पञ्चाङ्गमासाः",
    "months from the start date": "आरम्भतिथितः गणिताः मासाः",
    "calendar months": "पञ्चाङ्गमासैः",
    "months counted from the start date": "आरम्भतिथितः गणितैः मासैः",
}

E = {
    # tax-demand-interest-calculator: the form (tools/demand_interest.py)
    "Count part of a month as":
        "मासभागः कथं गण्यः",
    "Each calendar month touched":
        "स्पृष्टः प्रत्येकः पञ्चाङ्गमासः",
    "Months from the start date":
        "आरम्भतिथितः मासाः",
    "The Act says “every month or part of a month” but not which kind of month. Calendar months give the same or more.":
        "अधिनियमः “every month or part of a month” वदति, किन्तु न कतमः मासः इति। पञ्चाङ्गमासैः तावत् अधिकं वा भवति।",
    "The notice of demand":
        "याचनासूचना",
    "Amount in the notice":
        "सूचनायाः राशिः",
    "The tax, interest or penalty the notice of demand asks you to pay":
        "याचनासूचनायां याचितः करः, व्याजः दण्डः वा",
    "Date the notice was served on you":
        "भवता सूचनाप्राप्तितिथिः",
    "The day you received it, not the date printed on it":
        "यस्मिन् दिने प्राप्ता, तस्यां मुद्रिता तिथिः न",
    "Days allowed to pay":
        "दानाय दत्तानि दिनानि",
    "Blank: 30. Enter a shorter period only if the notice gives one":
        f"रिक्तं चेत् {_N}। सूचनायां न्यूनः कालः दत्तः चेत् एव लिखतु",
    "What you have paid":
        "भवता किं दत्तम्",
    "Paid on":
        "दानतिथिः",
    "Blank if nothing is paid yet":
        "अद्यावधि किमपि न दत्तं चेत् रिक्तं त्यजतु",
    "Blank if nothing more was paid":
        "अधिकं किमपि न दत्तं चेत् रिक्तं त्यजतु",
    "Work out interest up to":
        "अस्यां तिथौ यावत् व्याजं गणयतु",
    "For any amount still unpaid: the day you plan to pay. Blank: today":
        "शेषराशेः कृते: यस्मिन् दिने दातुम् इच्छति। रिक्तं चेत् अद्य",
    "Appeal, and counting months":
        "अपीलः, मासगणना च",
    "Have you filed an appeal against this demand?":
        "किं भवता अस्याः याचनायाः विरुद्धम् अपीलः कृतः?",
    "Interest on this demand":
        "अस्याः याचनायाः उपरि व्याजः",
    "Enter the amount in the notice and the date it was served to see the interest.":
        "व्याजं द्रष्टुं सूचनायाः राशिं तस्याः प्राप्तितिथिं च लिखतु।",
    "Understand the notice":
        "सूचनां बोधतु",
    "Check a 143(1) intimation":
        "143(1) सूचनां परीक्षताम्",
    # tax-demand-interest-calculator: results (static/t/demand-interest.js)
    "The rates did not load. Reload the page.": "दराः न आरोपिताः। पृष्ठं पुनः उद्घाटयतु।",
    "Enter the amount in the notice and the date it was served on you.":
        "सूचनायाः राशिं भवता तस्याः प्राप्तितिथिं च लिखतु।",
    "The amount can’t be below zero.":
        "राशिः शून्यात् न्यूनः भवितुं न अर्हति।",
    "A payment can’t be below zero.":
        "दानं शून्यात् न्यूनं भवितुं न अर्हति।",
    "Each payment needs both an amount and the date it was paid.":
        "प्रत्येकस्य दानस्य राशिः दानतिथिः च, उभे अपि आवश्यके।",
    "A payment can’t be dated before the notice was served.":
        "दानतिथिः सूचनाप्राप्तेः पूर्वं भवितुं न अर्हति।",
    "The payments add up to more than the amount in the notice.":
        "दानानां योगः सूचनाराशेः अधिकः अस्ति।",
    "The date to work out interest up to can’t be before the notice was served.":
        "यस्यां तिथौ यावत् व्याजं गणनीयं, सा सूचनाप्राप्तेः पूर्वं भवितुं न अर्हति।",
    "As you entered":
        "भवता लिखितम् इव",
    "Last date to pay, section 411(1)":
        "दानस्य अन्तिमतिथिः, धारा 411(1)",
    "Paid by the last date: no interest":
        "अन्तिमतिथौ यावत् दत्तम्: व्याजः नास्ति",
    "Interest in all, section 411(3)":
        "आहत्य व्याजः, धारा 411(3)",
    "<b>Appeal filed.</b> The Assessing Officer may treat you as not in default on the amount in dispute while the appeal is pending (section 411(12)). That holds off recovery but does not stop the interest. If the appeal reduces the demand, the interest is reduced and any excess refunded (section 411(6)).":
        "<b>अपीलः कृतः।</b> अपीले लम्बिते विवादितराशेः विषये करनिर्धारणाधिकारी भवन्तं प्रमादिनं न मन्येत (धारा 411(12))। अनेन वसूली स्थगति, किन्तु व्याजः न स्थगति। अपीले याचना न्यूना चेत् व्याजः अपि न्यूनः भविष्यति, अधिकं दत्तं च प्रत्यर्प्यते (धारा 411(6))।",
    "If this demand is for a penalty under section 439, no interest is charged up to the date of the appeal order (section 411(3)(b)).":
        "इयं याचना धारा 439 दण्डस्य चेत्, अपीलादेशतिथिपर्यन्तं व्याजः न आरोप्यते (धारा 411(3)(b))।",
    "<b>Waiver.</b> You can apply to have this interest reduced or waived if paying it causes genuine hardship, the delay was beyond your control, and you co-operated with the assessment and the recovery (section 411(7)).":
        "<b>मुक्तिः।</b> अस्य व्याजस्य दाने वास्तविकं कष्टं, विलम्बः भवतः वशात् बहिः, भवता करनिर्धारणे वसूल्यां च सहयोगः कृतः चेत्, तस्य न्यूनीकरणाय मोचनाय वा आवेदनं दातुं शक्नोति (धारा 411(7))।",
    "No interest on these dates.":
        "एतासु तिथिषु व्याजः नास्ति।",
    "No interest <em>on these dates</em>":
        "<em>एतासु तिथिषु</em> व्याजः नास्ति",
    "No interest on these dates": "एतासु तिथिषु व्याजः नास्ति",
    "Last date to pay":
        "दानस्य अन्तिमतिथिः",
    "Interest starts":
        "व्याजारम्भः",
    "Paid":
        "दत्तम्",
    "Still unpaid":
        "अद्यापि शेषः",
    "Interest":
        "व्याजः",
    "Total with the unpaid amount":
        "शेषराशिना सह आहत्य",
    "Step":
        "सोपानम्",
    "How":
        "कथम्",
    "Amount":
        "राशिः",
}

P = [
    # tax-demand-interest-calculator (static/t/demand-interest.js)
    (r"^Payment (\d)$",
     "दानम् $1"),
    (r"^Interest: " + EM + A + EM2 + r"$",
     "व्याजः: $1$2$3"),
    (r"^Last date to pay: " + D + r"\. Months counted as " + _HOW + r"\.$",
     "दानस्य अन्तिमतिथिः: $1। मासाः $2 गणिताः।"),
    (r"^This works under the Income-tax Act, 2025, for a notice served from " + D + r"\. For an earlier notice, the 1961 Act \(section 220\) "
     r"governs the time before that date\.$",
     "इदं आयकर-अधिनियमः, 2025 अनुसारं $1 तः प्राप्तानां सूचनानां कृते। पूर्वतन्यां सूचनायां तस्याः तिथेः पूर्वकालाय 1961 अधिनियमः (धारा 220) प्रवर्तते।"),
    (r"^The days allowed to pay can’t be more than (\d+) \(section 411\(1\)\)\.$",
     "दानाय दत्तानि दिनानि $1 तः अधिकानि भवितुं न अर्हन्ति (धारा 411(1))।"),
    (r"^(\d+) days from " + D + r", the day the notice was served$",
     "$2 तः $1 दिनानि, सूचनाप्राप्तिदिनम्"),
    (r"^Paid " + A + r" on " + D + r"$",
     "$2 दिनाङ्के $1 दत्तम्"),
    (r"^Still unpaid: " + A + r"$",
     "अद्यापि शेषः: $1"),
    (r"^Not past the last date on " + D + r": no interest$",
     "$1 दिनाङ्के अन्तिमतिथिः न अतीता: व्याजः नास्ति"),
    (r"^" + D + r" to " + D + r": (\d+ months?) \(" + _HOW + r"\)\. " + A + r" × " + RATE + r" × (\d+)$",
     "$1 तः $2 पर्यन्तम्: $3 ($4)। $5 × $6 × $7"),
    (r"^<b>The other way of counting\.</b> With (calendar months|months counted from the start date), the interest is " + A + r" instead of "
     + A + r"\. The Act does not say which month it means\.$",
     "<b>गणनायाः अन्या पद्धतिः।</b> $1 अनुसारं व्याजः $3 स्थाने $2 भवति। अधिनियमः कः मासः इति न वदति।"),
    (r"^Each amount was rounded down to a multiple of " + A + r" before the interest was worked out \(rule 269\(c\)\)\.$",
     "व्याजगणनायाः पूर्वं प्रत्येकः राशिः $1 गुणितं यावत् अधः कृतः (नियमः 269(c))।"),
    (r"^<b>Need more time or instalments\?</b> Apply to the Assessing Officer before " + D + r" \(section 411\(5\)\)\.$",
     "<b>अधिकः कालः किस्तयः वा आवश्यकाः?</b> $1 तः पूर्वं करनिर्धारणाधिकारिणे (Assessing Officer) आवेदनं ददातु (धारा 411(5))।"),
    (r"^<b>Past the last date\.</b> Interest runs at " + RATE + r" a month on what is unpaid, and you are treated as in default "
     r"\(section 411\(10\)\)\.$",
     "<b>अन्तिमतिथिः अतीता।</b> शेषराशौ मासे $1 व्याजः चलति, भवान् प्रमादी (in default) मन्यते (धारा 411(10))।"),
    (r"^Tax demand interest: " + A + r" on a notice of " + A + r", last date to pay " + D + r"\. Worked out on TaxBachat; not advice\.$",
     "करयाचनोपरि व्याजः: $2 सूचनायां $1, दानस्य अन्तिमतिथिः $3। TaxBachat मध्ये गणितम्; परामर्शः न।"),
]
