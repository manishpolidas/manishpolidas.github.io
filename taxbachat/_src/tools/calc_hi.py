"""Hindi versions of six calculators, at hi/<slug>/. Each page reuses the English page's form, scripts and numbers;
only the words change. The words are in _hi_ui.py (applied to the HTML here, and by static/hi.js to what the
calculator writes). The calculation code is the same files as the English page, so the figures are the same."""
import re

import config as C
from tools import _hi_ui as H

SHORT = ("यह जानकारी है, सलाह नहीं: कोई क़दम उठाने से पहले चार्टर्ड अकाउंटेंट से जाँच लें। "
         "आपके आँकड़े इसी ब्राउज़र में रहते हैं।")
EMPTY = "नतीजा देखने के लिए अपने आँकड़े डालें।"
Y = C.TAX_YEAR

# name: the page's name; title, desc: for search; h1, lede: heading and intro; small: what the calculator assumes;
# empty: before any number is typed; secs: [(heading, [bullets])] short explanations.
PAGES = {
    "old-vs-new": dict(
        name="पुरानी बनाम नई व्यवस्था",
        title=f"पुरानी बनाम नई कर व्यवस्था कैलकुलेटर, {Y} | {C.SITE_NAME}",
        desc=f"वेतन डालें और देखें कि {Y} में पुरानी या नई कर व्यवस्था में कौन सी कितनी सस्ती है, और कितनी कटौती पर पुरानी जीतती है।",
        blurb="पुरानी या नई कर व्यवस्था: कौन सी आपके लिए कम कर वाली है।"),
    "income-tax-calculator": dict(
        name="आयकर कैलकुलेटर",
        title=f"आयकर कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
        desc="वेतन और दूसरी आय डालें: पुरानी और नई, दोनों व्यवस्थाओं में आपका कर, कौन सी सस्ती है और TDS के बाद कितना भरना बाकी है।",
        blurb="हर तरह की आय से दोनों व्यवस्थाओं में आपका कर, और अभी कितना भरना बाकी है।",
        h1="आयकर कैलकुलेटर",
        lede="अपना वेतन और बाक़ी आय डालें, और साल का कर नई और पुरानी व्यवस्था में साथ-साथ देखें: कौन सी सस्ती है, क्यों, और TDS के बाद अभी कितना भरना बाक़ी है। 2023-24 से 2026-27 तक के लिए।",
        small="एक व्यक्ति के लिए, पूरे साल के आँकड़ों के साथ। पूँजीगत लाभ इस साल के घाटों के बाद के हैं। देर से भरने का ब्याज, आगे ले जाए गए घाटे और खेती की आय शामिल नहीं हैं। " + SHORT,
        secs=[("यह कैसे काम करता है", [
            "आपके डाले आँकड़ों से कर दोनों व्यवस्थाओं में अलग-अलग निकलता है, और जिसमें कम हो वह सबसे ऊपर दिखता है।",
            "नई व्यवस्था में ₹75,000 की मानक कटौती और ₹12 लाख तक की कर योग्य आय पर छूट (rebate) मिलती है; HRA और 80C जैसी ज़्यादातर कटौतियाँ नहीं मिलतीं।",
            "पुरानी व्यवस्था में HRA, 80C, 80D और गृह ऋण का ब्याज जैसी कटौतियाँ मिलती हैं।",
            "नीचे के हिसाब में हर क़दम दिखता है, ताकि आप अपने Form 16 से मिलान कर सकें।"])]),
    "hra-calculator": dict(
        name="HRA कैलकुलेटर",
        title=f"HRA कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
        desc="मकान किराया भत्ते (HRA) का कर-मुक्त हिस्सा निकालें: तीन सीमाओं में जो सबसे कम हो, और पुरानी और नई व्यवस्था में उसका असर।",
        blurb="मकान किराया भत्ते (HRA) का कर-मुक्त हिस्सा, और उससे कितना कर बचता है।",
        h1="HRA कैलकुलेटर",
        lede="मूल वेतन, HRA और किराया डालें, और देखें कि आपके मकान किराया भत्ते का कितना हिस्सा कर-मुक्त है, और पुरानी व्यवस्था में इससे कितना कर बचता है।",
        small="मानकर चला गया है कि वेतन, HRA और किराया आपके दिए महीनों में बराबर बँटे हैं, और आप निवासी हैं। " + SHORT,
        secs=[("तीन सीमाएँ", [
            "कर-मुक्त HRA इन तीनों में सबसे कम होता है: आपको मिला हुआ HRA; किराया घटा मूल वेतन और DA का 10%; और मूल वेतन और DA का 50% (मुंबई, दिल्ली, कोलकाता, चेन्नई, बेंगलुरु, हैदराबाद, पुणे, अहमदाबाद में) या 40% (बाक़ी जगह)।",
            "HRA की यह छूट केवल पुरानी व्यवस्था में मिलती है।",
            "साल में ₹1 लाख से ऊपर का किराया हो तो नियोक्ता को मकान मालिक का PAN देना होता है।",
            "किराया समझौता (rent agreement) और किराए की रसीदें या बैंक रिकॉर्ड संभालकर रखें।"])]),
    "in-hand-salary-calculator": dict(
        name="हाथ में आने वाला वेतन",
        title=f"इन-हैंड सैलरी कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
        desc="सालाना CTC डालें और देखें कि PF, पेशेवर कर और आयकर कटने के बाद हर महीने बैंक खाते में कितना आएगा, दोनों कर व्यवस्थाओं में।",
        blurb="सालाना CTC से हर महीने हाथ में आने वाला वेतन, दोनों कर व्यवस्थाओं में।",
        h1="इन-हैंड सैलरी कैलकुलेटर",
        lede="अपना सालाना CTC डालें, और देखें कि PF, पेशेवर कर और आयकर कटने के बाद हर महीने आपके बैंक खाते में कितना आएगा, नई और पुरानी, दोनों व्यवस्थाओं में।",
        small="आपका कर साल के कर को 12 महीनों में बराबर बाँटकर निकाला गया है, सिर्फ़ तय वेतन पर। मान लिया गया है कि आप निवासी हैं, 60 से कम उम्र के हैं, और इस नौकरी के अलावा कोई आय नहीं है। " + SHORT,
        secs=[("यह कैसे काम करता है", [
            "CTC वह कुल रकम है जो कंपनी आप पर साल भर में ख़र्च करती है। इसमें नियोक्ता का PF और ग्रेच्युटी भी हो सकती है, जो आपके हाथ में नहीं आती।",
            "तय वेतन में से आपका अपना PF, पेशेवर कर और आयकर (TDS) घटता है, और जो बचे वह महीने का इन-हैंड वेतन है।",
            "परिवर्तनशील वेतन (बोनस, इंसेंटिव) महीने के आँकड़े में नहीं गिना जाता; वह मिलने पर ऊपर से आता है।",
            "आख़िरी बात आपकी वेतन पर्ची (payslip) की है: नियोक्ता कुछ महीनों में ज़्यादा TDS काट सकते हैं।"])]),
    "march-tax-saver": dict(
        name="31 मार्च से पहले कर बचत",
        title=f"31 मार्च से पहले 80C और कर बचत, हिन्दी में | {C.SITE_NAME}",
        desc="देखें कि 80C, 80D और NPS में अभी कितनी गुंजाइश बची है, न भरने से कितना कर जाता है, और भरना पुरानी व्यवस्था में फ़ायदेमंद है या नहीं।",
        blurb="80C, 80D और NPS में बची गुंजाइश, और न भरने से कर का नुक़सान।",
        h1="31 मार्च से पहले की कर बचत (80C समेत)",
        lede=f"कर वर्ष {Y} के लिए जो पहले ही लगा चुके हैं वह डालें। यह पन्ना हर सीमा में बची गुंजाइश, हर खाली जगह से कर का नुक़सान, और यह दिखाता है कि इन्हें भरने से पुरानी व्यवस्था वाक़ई फ़ायदे में आती है या नहीं।",
        small=f"वेतन की आय वाले निवासी व्यक्ति के लिए, कर वर्ष {Y}। गिनती आपके डिवाइस की तारीख़ से होती है। " + SHORT,
        secs=[("ध्यान रखें", [
            "80C की सीमा ₹1.5 लाख है और उसमें EPF, PPF, ELSS, जीवन बीमा, बच्चों की ट्यूशन फ़ीस और गृह ऋण की मूल राशि गिनी जाती हैं। 80D और NPS की गुंजाइश अलग है।",
            "ये सारी कटौतियाँ केवल पुरानी व्यवस्था में मिलती हैं। नई व्यवस्था सस्ती हो तो सिर्फ़ कर बचाने के लिए निवेश करने का कोई फ़ायदा नहीं।",
            "सिर्फ़ कर के लिए ऐसा निवेश न करें जिसकी लॉक-इन आप झेल न सकें।"])]),
    "advance-tax-calculator": dict(
        name="अग्रिम कर कैलकुलेटर",
        title=f"अग्रिम कर कैलकुलेटर हिन्दी में, {Y} | {C.SITE_NAME}",
        desc="साल का कर डालें और देखें कि अग्रिम कर (advance tax) की हर किस्त कब और कितनी भरनी है, और देर होने पर 234C का ब्याज कितना बनेगा।",
        blurb="अग्रिम कर की हर किस्त, उसकी तारीख़ और देर होने पर ब्याज।",
        h1="अग्रिम कर कैलकुलेटर",
        lede="साल का अपना कर डालें, या आय से निकालें, और देखें कि अग्रिम कर की हर किस्त कब और कितनी भरनी है, अब तक का भुगतान कितना है, और देर होने पर ब्याज कितना बनेगा।",
        small="मानकर चला गया है कि साल के कर का आपका अनुमान सही है; आय बदले तो फिर से निकालें और अगली किस्त बदल लें। " + SHORT,
        secs=[("किस्तें और तारीख़ें", [
            "जिनका TDS और TCS के बाद साल का कर ₹10,000 या ज़्यादा बनता है, उन्हें अग्रिम कर भरना होता है।",
            "किस्तें 15 जून (15%), 15 सितंबर (45%), 15 दिसंबर (75%) और 15 मार्च (100%) तक हैं।",
            "60 साल या ऊपर के निवासी जिनकी कोई व्यावसायिक आय नहीं है, उन्हें अग्रिम कर नहीं भरना पड़ता।",
            "अनुमानित (presumptive) आय वाले पूरा अग्रिम कर 15 मार्च तक एक बार में भर सकते हैं।"])]),
}


def _switch(slug):
    return (f'<p class="tlang"><span lang="hi" aria-current="page">{H.LANG_NAME}</span> · '
            f'<a lang="en-IN" hreflang="en-IN" href="{C.BASE}{slug}/">English</a></p>')


def _to_hi_links(h):
    """Links to the other five calculators go to their Hindi pages."""
    for s in H.SLUGS:
        h = h.replace(f'href="{C.BASE}{s}/', f'href="{C.BASE}hi/{s}/')
    return h


def _more(slug):
    items = "".join(f'<a href="{C.BASE}hi/{s}/"><b>{PAGES[s]["name"]}</b><span>{PAGES[s]["blurb"]}</span></a>'
                    for s in H.SLUGS if s != slug)
    return f'<section class="sp tnear"><h2>हिन्दी में और कैलकुलेटर</h2><div class="tcards">{items}</div></section>'


def _tail(slug, extra=""):
    en = f"{C.BASE}{slug}/"
    return (f'<p class="small">यह हिन्दी पन्ना सरल रूप है। गणना वही है जो अंग्रेज़ी पन्ने पर होती है, और दोनों में फ़र्क़ हो तो '
            f'अंग्रेज़ी पन्ने की बात मानें। <a lang="en-IN" hreflang="en-IN" href="{en}">English page: full explanation</a>.</p>'
            f'{extra}{_more(slug)}')


def _tool_page(ui, t):
    slug, p = t["slug"], PAGES[t["slug"]]
    form = (f'<form class="plate" id="tf" data-tool="{slug}" autocomplete="off" onsubmit="return false">{_to_hi_links(t["form"])}'
            f'<p class="small tfoot"><button class="lnk" id="treset" type="button">Start again</button>'
            f'<button class="lnk" id="tkeep" type="button" hidden>Save to my profile</button></p></form>'
            f'<noscript><p class="plate small">इस कैलकुलेटर के लिए JavaScript चाहिए।</p></noscript>')
    out = ui.tool_out(dict(t, empty=EMPTY, small=p["small"], assume="", out_title=t.get("out_title")))
    secs = "".join(f'<section><h2>{h}</h2>{ui.bullets(b)}</section>' for h, b in p["secs"])
    src = "".join(f'<li><a lang="en-IN" href="{ui.E(u)}" rel="noopener">{ui.E(n)}</a></li>' for n, u in t["sources"])
    srcs = (f'<section class="sp tsrc"><h2>स्रोत और जाँच</h2><p>इस पन्ने की दरें और सीमाएँ '
            f'<b>{ui.date_words(t["verified"])}</b> को इन स्रोतों से मिलाई गई थीं (स्रोतों के नाम अंग्रेज़ी में हैं):</p>'
            f'<ul class="bullets">{src}</ul><p class="small">किसी चार्टर्ड अकाउंटेंट ने इसकी समीक्षा नहीं की है।</p></section>')
    lay = " stack" if t.get("layout") == "stack" else ""
    css = f'<style>{t["css"]}</style>' if t.get("css") else ""
    crumb = ui.crumb((ui.BASE + "hi/", H.LANG_NAME), (None, p["name"]))
    body = (f'{css}<article class="bp hi-page tool" lang="hi">{crumb}<h1>{p["h1"]}</h1>{_switch(slug)}'
            f'<p class="lede">{p["lede"]}</p>'
            f'<p class="tfav"><button class="lnk" id="tfav" type="button" aria-pressed="false"><span>Add to favourites</span></button></p>'
            f'<div class="calc{lay}">{form}{_to_hi_links(out)}</div><div class="prose tprose">{secs}</div>'
            f'{_tail(slug)}{srcs}</article>')
    return slug, body, t


def _calc_page(ui):
    p = PAGES["old-vs-new"]
    b = ui.calc_body()
    b = _to_hi_links(re.sub(r'^<main class="w">|</main>$', "", b))
    b = re.sub(r'<nav class="crumb".*?</nav>', ui.crumb((ui.BASE + "hi/", H.LANG_NAME), (None, p["name"])), b, 1, re.S)
    b = b.replace('<article class="bp">', '<article class="bp hi-page" lang="hi">', 1)
    b = b.replace("<h1>Old regime or new?</h1>", "<h1>Old regime or new?</h1>" + _switch("old-vs-new"), 1)
    b = b.replace("</article>", _tail("old-vs-new") + "</article>", 1)
    return b


def pages(ui):
    out = []
    by = {t["slug"]: t for t in ui.TOOLS}
    for slug in H.SLUGS:
        p = PAGES[slug]
        if slug == "old-vs-new":
            body, scripts, data, verified = _calc_page(ui), ("tax.js", "calc.js"), None, C.UPDATED
        else:
            t = by[slug]
            _, body, _ = _tool_page(ui, t)
            scripts = ("tax.js", "tools.js") + tuple(t.get("scripts", ())) + (t["script"],)
            data, verified = t.get("data"), t["verified"]
        body = H.tr_html(body)
        body += f'<script type="application/json" id="tb-hi">{H.table_json()}</script>'
        out.append(dict(rel=f"hi/{slug}/", title=p["title"], desc=p["desc"], body=body, scripts=scripts + ("hi.js",),
                        data=data, lang="hi", head=H.alts(slug), modified=verified, kind="tool"))
    return out


def tools(ui):
    return []
