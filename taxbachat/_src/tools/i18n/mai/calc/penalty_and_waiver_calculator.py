"""Maithili page mai/penalty-and-waiver-calculator/: PAGE, and the words (E, W) and patterns (P) only this calculator writes.
Sources of the English: tools/penalty_waiver.py (the form; the rates in RULE, read here too) and static/t/penalty-waiver.js.
Written in round 64 with the English page; every figure comes from RULE or through $n."""
import config as C

from ..ui import SHORT
from tools.i18n.rx import A, D, EM, EM2, RATE
from tools.penalty_waiver import RULE

_pc = lambda x: f"{round(x * 100)}%"
p50, p200, p100, p120 = _pc(RULE["under"]), _pc(RULE["mis"]), _pc(RULE["lieu"]), _pc(RULE["lieu_g"])
ty = C.TAX_YEAR

PAGE = dict(
    name=f'जुर्माना आ ओकर माफी',
    title=f'कम वा गलत आय देखेबाक जुर्माना आ ओकर माफी, दुनू अधिनियममे' + ' | ' + C.SITE_NAME,
    desc=f'कर निर्धारण आदेशमे आय बढ़ल? कम वा गलत आय देखेबाक जुर्माना कतेक, माफीक बाट खुजल अछि कि नहि, ओकर खर्च आ आवेदनक अंतिम तिथि देखू।',
    blurb=f'कम वा गलत आय देखेबाक जुर्माना, आ अपीलक बदला कर भरि ओकर माफी, दुनू अधिनियममे।',
    h1=f'जुर्माना आ ओकर माफी',
    lede=f'कर निर्धारण आदेश अहाँक आय बढ़ा देलक अछि आ जुर्मानाक नोटिस आबि सकैत अछि। अपन रिटर्न आ आदेशक आँकड़ा भरू: कम वा गलत आय देखेबाक जुर्माना, माफीक बाट खुजल अछि कि नहि, ओहिमे कतेक लागत आ आवेदनक अंतिम तिथि।',
    small=f'एहन निवासी व्यक्ति लेल जे वरिष्ठ नागरिक नहि छथि, स्लैब दरबला आय पर (धारा 195 क आय अपन दर पर)। जुर्माना पूरा अंतर पर निकालल गेल अछि; कतेक आय कम देखाओल गेल, से आदेश तय करैत अछि। सूद नहि जोड़ल गेल।' + ' ' + SHORT,
    secs=[
        (f'ई कोना निकालल जाइत अछि', [
            f'कर निर्धारणमे रिटर्नसँ बेसी आय भेटय तँ अंतरे कम देखाओल आय अछि। जुर्माना ओहि पर बनल करक {p50} अछि, आ गलत जानकारी (misreporting) हो तँ {p200}: तथ्य नुकाएब, निवेश वा प्राप्ति दर्ज नहि करब, झूठ प्रविष्टि, बिना प्रमाणक खर्च, आ कर वर्ष 2026-27 सँ रिटर्नमे नहि रहल धारा 195 क आय (आयकर अधिनियम, 2025 क धारा 439; पहिने 1961 क अधिनियमक धारा 270A)।',
            f'जुर्मानाक बदला अहाँ कर निर्धारण अधिकारीकेँ आवेदन दऽ सकैत छी, जँ आदेशक कर आ सूद माँग नोटिसक तिथि धरि भरि दी आ अपील नहि करी। गलत जानकारीक मामलामे जुर्मानाक बदला कम देखाओल आयक करक {p100} अतिरिक्त आयकर सेहो भरय पड़ैत अछि (धारा 195 क आय पर {p120})। वित्त अधिनियम, 2026 ई बाट गलत जानकारीक मामला लेल सेहो खोललक: 2025 क अधिनियमक धारा 440, आ 1961 क अधिनियमक धारा 270AA।',
            f'जाहि मासमे आदेश भेटल ओ मास समाप्त भेलाक बाद एक मासक भीतर आवेदन देबय पड़ैत अछि। आवेदन भेटबाक मास समाप्त भेलाक बाद तीन मासमे अधिकारी निर्णय करैत छथि।',
        ]),
        (f'निर्णय करबासँ पहिने', [
            f'माफीक बाट लेबाक अर्थ अछि अपील छोड़ब। जँ आय तथ्य वा कानूनक हिसाबसँ गलत जोड़ल गेल अछि तँ बचाओल जुर्मानासँ बेसी अपील काजक भऽ सकैत अछि। कोनो चार्टर्ड अकाउंटेंट वा कर वकीलक संग आदेश पढ़ू।',
            f'अध्याय XXII क अंतर्गत अभियोजन (prosecution) क कार्यवाही शुरू भऽ गेल हो तँ माफी नहि भेटैत अछि (धारा 440(4); 1961 क अधिनियममे धारा 270AA(3A))।',
            f'आवेदन खारिज भऽ जाय तँ ओहिमे लागल समय अपीलक समय-सीमामे नहि गनल जाइत अछि (धारा 358(4))।',
        ]),
    ],
)

W = {}

E = {
    'The order':
        'आदेश',
    'Tax year of the order':
        'आदेशक कर वर्ष',
    'What the order says':
        'आदेशमे की लिखल अछि',
    'Misreporting is one of the cases in section 439(11), such as suppressed facts or false entries in the books.':
        'गलत जानकारी (misreporting) धारा 439(11) क मामलामे सँ एक अछि, जेना तथ्य नुकाएब वा खातामे झूठ प्रविष्टि।',
    'Under-reporting':
        'कम आय देखाएब',
    'Misreporting':
        'गलत जानकारी देब',
    'Unexplained income (section 195)':
        'बिना स्रोतक आय (धारा 195)',
    'Date you received the order':
        'आदेश भेटबाक तिथि',
    'The assessment or reassessment order with its demand notice':
        'कर निर्धारण वा पुनर्निर्धारण आदेश, माँग नोटिसक संग',
    'Tax and interest in the order':
        'आदेशक कर आ सूद',
    'Paid in time, or still in time':
        'समय पर भरल, वा एखनो समय अछि',
    'Not paid in time':
        'समय पर नहि भरल',
    'Appeal against the order':
        'आदेशक विरुद्ध अपील',
    'No appeal':
        'अपील नहि कयल',
    'Appeal filed':
        'अपील कयल गेल अछि',
    'Income':
        'आय',
    'Did you file a return?':
        'की अहाँ रिटर्न भरने छलहुँ?',
    'Answer No also if you filed only after a reassessment notice.':
        'जँ रिटर्न मात्र पुनर्निर्धारणक नोटिसक बाद भरलहुँ तँ सेहो नहि चुनू।',
    'Income in your return':
        'अहाँक रिटर्नमे आय',
    'Total income as processed, in the intimation':
        'सूचना (intimation) मे प्रोसेस कयल कुल आय',
    'Income in the order':
        'आदेशमे आय',
    'Total income assessed or reassessed':
        'निर्धारित वा पुनर्निर्धारित कुल आय',
    'Tax regime':
        'कर व्यवस्था',
    'Penalty and waiver':
        'जुर्माना आ माफी',
    'Enter the income in the order to see the penalty.':
        'जुर्माना देखबा लेल आदेशमे आय भरू।',
    'No under-reported income on these figures':
        'एहि आँकड़ा पर कोनो कम देखाओल आय नहि',
    'The income in the order is not more than the income in your return (or the basic exemption, with no return).':
        'आदेशमे आय अहाँक रिटर्नक आयसँ बेसी नहि अछि (रिटर्न नहि हो तँ मूल छूट सीमासँ)।',
    'Information, not advice. Paying and applying, or appealing, depends on the merits of the order: a chartered accountant or tax lawyer can read it with you.':
        'ई जानकारी अछि, सलाह नहि। कर भरि आवेदन करी वा अपील करी, से आदेशक गुण-दोष पर निर्भर अछि: कोनो चार्टर्ड अकाउंटेंट वा कर वकील अहाँक संग ई पढ़ि सकैत छथि।',
    'An appeal has been filed; the waiver needs no appeal.':
        'अपील भऽ गेल अछि; माफी लेल अपील नहि हएब आवश्यक अछि।',
    'The tax and interest were not paid in time.':
        'कर आ सूद समय पर नहि भरल गेल।',
    'Enter the date you received the order to see the last day to apply.':
        'आवेदनक अंतिम तिथि देखबा लेल आदेश भेटबाक तिथि भरू।',
    'Under-reported income':
        'कम देखाओल आय',
    'Tax on under-reported income':
        'कम देखाओल आय पर कर',
    'Additional income-tax in lieu':
        'जुर्मानाक बदला अतिरिक्त आयकर',
    'Saved by the waiver route':
        'माफीक बाटसँ बचत',
    'Last day to apply':
        'आवेदनक अंतिम तिथि',
    'The figures are an estimate; the penalty order and the demand notice decide the amounts.':
        'ई आँकड़ा अनुमान अछि; असली रकम जुर्माना आदेश आ माँग नोटिस तय करैत अछि।',
    'Section 440, as substituted by the Finance Act, 2026: pay the tax and interest by the date in the demand notice, pay any additional income-tax in lieu of the penalty in the same period, file no appeal, and apply within one month from the end of the month you received the order.':
        'धारा 440, वित्त अधिनियम, 2026 सँ बदलल: कर आ सूद माँग नोटिसक तिथि धरि भरू, जुर्मानाक बदला लागऽ बला अतिरिक्त आयकर सेहो ओही अवधिमे भरू, अपील नहि करू, आ आदेश भेटबाक मास समाप्त भेलाक बाद एक मासक भीतर आवेदन दिअ।',
    'It covers an assessment under section 270(10) or a reassessment under section 279. A best judgment assessment under section 271 is not named.':
        'ई धारा 270(10) क कर निर्धारण वा धारा 279 क पुनर्निर्धारण पर लागू अछि। धारा 271 क सर्वोत्तम विवेक (best judgment) निर्धारण एहिमे नहि गनाओल गेल अछि।',
    'It covers an assessment under section 143(3) or a reassessment under section 147. A best judgment assessment under section 144 is not named.':
        'ई धारा 143(3) क कर निर्धारण वा धारा 147 क पुनर्निर्धारण पर लागू अछि। धारा 144 क सर्वोत्तम विवेक (best judgment) निर्धारण एहिमे नहि गनाओल गेल अछि।',
    'Clause (g) is only in the 2025 Act, so for a 1961 Act year this is worked out as misreporting.':
        'खंड (g) मात्र 2025 क अधिनियममे अछि, तेँ 1961 क अधिनियमबला वर्ष लेल एकरा गलत जानकारीक मामला मानि निकालल गेल अछि।',
    'No waiver is granted once prosecution proceedings under Chapter XXII have started (section 440(4); section 270AA(3A) in the 1961 Act).':
        'अध्याय XXII क अंतर्गत अभियोजनक कार्यवाही शुरू भऽ गेल हो तँ माफी नहि भेटैत अछि (धारा 440(4); 1961 क अधिनियममे धारा 270AA(3A))।',
    'Tax on under-reported income follows section 439(12): tax on the returned income plus the under-reported income, less tax on the returned income; with no return, the basic exemption takes the place of the returned income. Worked out at the year’s slab rates with cess, for a resident individual who is not a senior citizen.':
        'कम देखाओल आय पर कर धारा 439(12) सँ: रिटर्नक आय आ कम देखाओल आय मिलाकऽ कर, घटाउ रिटर्नक आय पर कर; रिटर्न नहि हो तँ रिटर्नक आयक जगह मूल छूट सीमा। वर्षक स्लैब दर आ उपकर (cess) सहित, एहन निवासी व्यक्ति लेल जे वरिष्ठ नागरिक नहि छथि।',
    'Amounts the officer accepts as explained in good faith, some estimates and some transfer pricing additions are left out (section 439(8)). This page takes the whole difference; the order decides the amount.':
        'जे रकम अधिकारी नेकनीयतीसँ बुझाओल मानैत छथि, किछु अनुमान आ ट्रांसफर प्राइसिंगक किछु जोड़ एहिमे नहि गनल जाइत अछि (धारा 439(8))। ई पन्ना पूरा अंतर लैत अछि; असली रकम आदेश तय करैत अछि।',
}

P = [
    (r"^(\d{4}-\d{2}) \(Income-tax Act, (\d{4})\)$",
     '$1 (आयकर अधिनियम, $2)'),
    (r"^Tax year (\d{4}-\d{2}) onwards is under the Income-tax Act, 2025; earlier years stay under the Income-tax Act, 1961\.$",
     'कर वर्ष $1 सँ आयकर अधिनियम, 2025 लागू अछि; ओहिसँ पहिलुका वर्ष आयकर अधिनियम, 1961 क अंतर्गते रहैत अछि।'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: " + EM + A + EM2 + r" instead$",
     'जुर्माना: $1$2$3। माफीक बाट: एकर बदला $4$5$6'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route: no extra tax$",
     'जुर्माना: $1$2$3। माफीक बाट: कोनो अतिरिक्त कर नहि'),
    (r"^Penalty: " + EM + A + EM2 + r"\. Waiver route closed$",
     'जुर्माना: $1$2$3। माफीक बाट बंद'),
    (r"^Apply to the Assessing Officer by " + D + r" \(section (440|270AA) of the Income-tax Act, (2025|1961)\)\.$",
     '$1 धरि कर निर्धारण अधिकारीकेँ आवेदन दिअ (आयकर अधिनियम, $3 क धारा $2)।'),
    (r"^The last day to apply was " + D + r"\.$",
     'आवेदनक अंतिम तिथि $1 छल।'),
    (r"^Penalty, " + RATE + r" of that tax$",
     'जुर्माना, ओहि करक $1'),
    (r"^Additional income-tax in lieu, " + RATE + r" of that tax$",
     'जुर्मानाक बदला अतिरिक्त आयकर, ओहि करक $1'),
    (r"^Last day to apply: " + D + r"$",
     'आवेदनक अंतिम तिथि: $1'),
    (r"^Section 439 of the Income-tax Act, 2025: the penalty is " + RATE + r" of the tax payable on under-reported income \(sub-section \(9\)\), or " + RATE + r" where it is misreported \(sub-sections \(10\) and \(11\)\)\.$",
     'आयकर अधिनियम, 2025 क धारा 439: जुर्माना कम देखाओल आय पर देय करक $1 अछि (उपधारा (9)), आ गलत जानकारी हो तँ $2 (उपधारा (10) आ (11))।'),
    (r"^Income under section 195\(1\)\(b\) is misreporting under section 439\(11\)\(g\), added by the Finance Act, 2026: the additional income-tax is " + RATE + r"\. Its tax here is at the section 195 rate with its surcharge and cess\.$",
     'धारा 195(1)(b) क आय धारा 439(11)(g) क अंतर्गत गलत जानकारी अछि, जकरा वित्त अधिनियम, 2026 जोड़लक: अतिरिक्त आयकर $1 अछि। एतय एकर कर धारा 195 क दर पर, ओकर सरचार्ज आ उपकरक संग अछि।'),
    (r"^Section 270A of the Income-tax Act, 1961 has the same " + RATE + r" and " + RATE + r" rates\. This page could not check that text; confirm the rate in your penalty notice\.$",
     'आयकर अधिनियम, 1961 क धारा 270A मे सेहो यैह $1 आ $2 क दर अछि। ई पन्ना ओ पाठ जाँचि नहि सकल; दर अपन जुर्माना नोटिससँ मिला लिअ।'),
    (r"^Section 270AA, as substituted from " + D + r" by the Finance Act, 2026: the same conditions, with additional income-tax of " + RATE + r" for misreporting under section 270A\(9\)\.$",
     'धारा 270AA, वित्त अधिनियम, 2026 सँ $1 सँ बदलल: वैह शर्त, आ धारा 270A(9) क गलत जानकारी पर $2 अतिरिक्त आयकर।'),
    (r"^The new section 270AA applies from " + D + r"\. For an order received before that, ask a tax professional which text applies\.$",
     'नव धारा 270AA $1 सँ लागू अछि। ओहिसँ पहिने भेटल आदेश पर कोन पाठ लागू होयत, से कोनो कर विशेषज्ञसँ पूछू।'),
]
