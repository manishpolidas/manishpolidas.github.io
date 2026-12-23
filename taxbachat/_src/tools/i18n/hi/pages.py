"""Builds the Hindi calculator pages at hi/<slug>/ (tools/calc_hi.py hands pages() to build.py). Each page reuses the
English page's form, scripts and numbers; only the words change: the table (tools/i18n/hi) is applied to the HTML
here, and by static/hi.js to what the calculator writes. The calculation code is the same files as the English page,
so the figures are the same."""
import re

import config as C
from tools.i18n import hi as H
from tools.i18n.hi import EMPTY, PAGES



def _switch(slug):
    return (f'<p class="tlang"><span lang="hi" aria-current="page">{H.LANG_NAME}</span> · '
            f'<a lang="en-IN" hreflang="en-IN" href="{C.BASE}{slug}/">English</a></p>')


def _to_hi_links(h):
    """Links to the other calculators go to their Hindi pages."""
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
    out = ui.tool_out(dict(t, empty=EMPTY, small=p["small"], assume=""))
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
            f'<div class="calc{lay}"{ui.rbar_attr(t.get("rbar"))}>{form}{_to_hi_links(out)}</div><div class="prose tprose">{secs}</div>'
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
            body, scripts, data, verified = _calc_page(ui), ui.rbar_scripts(True) + ("tax.js", "calc.js"), None, C.UPDATED
        else:
            t = by[slug]
            _, body, _ = _tool_page(ui, t)
            scripts = ui.rbar_scripts(t.get("rbar")) + ("tax.js", "tools.js") + tuple(t.get("scripts", ())) + (t["script"],)
            data, verified = t.get("data"), t["verified"]
        body = H.tr_html(body)
        out.append(dict(rel=f"hi/{slug}/", title=p["title"], desc=p["desc"], body=body, scripts=scripts + ("hi.js",),
                        data=data, lang="hi", head=H.alts(slug), modified=verified, kind="tool"))
    return out


def tools(ui):
    return []
