"""Works offline and installable: the offline page (shown for a page you have not opened before while there is no network)
and the plain-words explanation. The manifest, icons and service worker are written by build.py (build_pwa); the registration,
the "Available offline" note and the Install button are in static/site.js. See _src/TOOLS.md."""


def pages(ui):
    E = ui.E
    body = (
        f'<article class="bp of">{ui.crumb((None, "Working offline"))}'
        '<h1>You are offline, or this page has not been opened here before</h1>'
        '<p class="lede">TaxBachat keeps the pages you have already opened on this device, so they still open when the network is gone. '
        'This one has not been opened here yet, so there is no copy to show. Connect and open it once, and it will be there next time.</p>'
        f'<p><a class="btn" href="{ui.BASE}">Go to the home page</a> <a class="btn ghost" href="{ui.BASE}calculators/">All calculators</a></p>'
        '<section class="sp"><h2>How offline use works</h2>'
        + ui.bullets([
            "The first time you open a page, your browser keeps a copy of it, and of the scripts and styles it needs, on this device only.",
            "With a network, you always get the latest page. Without one, you get the saved copy, and the page says “Available offline”.",
            "The calculators work the same offline: they run in your browser, and what you type is never sent anywhere.",
            "The PDF reader and the photo reader (OCR) are large. They are saved only after you have used them once.",
            "Figures and dates on a saved page are as they were when you last opened it. Check the home page when you are back online.",
        ])
        + '</section><section class="sp"><h2>Install it like an app</h2>'
        '<p>On a phone or computer where your browser allows it, an “Install app” button appears at the bottom of the page. '
        'It adds a TaxBachat icon to your home screen or desktop. It is the same site, opened in its own window, and it is not an official app of any government body.</p></section>'
        '<section class="sp"><h2>Remove the saved copy</h2>'
        f'<p>Clear this site’s data in your browser. {ui.tool("privacy", "Privacy")} explains what is kept and how to clear it. Information, not advice.</p></section></article>')
    hi = (
        f'<article class="bp of" lang="hi">{ui.crumb((None, "ऑफ़लाइन"))}'
        '<h1>आप ऑफ़लाइन हैं, या यह पन्ना यहाँ पहले नहीं खुला</h1>'
        '<p class="lede">TaxBachat उन पन्नों की प्रति इसी डिवाइस पर रखता है जिन्हें आप पहले खोल चुके हैं, ताकि नेटवर्क न होने पर भी वे खुलें। '
        'यह पन्ना यहाँ अभी नहीं खुला है, इसलिए दिखाने को कोई प्रति नहीं है। नेटवर्क से जुड़कर इसे एक बार खोलें; अगली बार यह मिल जाएगा।</p>'
        f'<p><a class="btn" href="{ui.BASE}hi/">हिन्दी पन्नों की सूची</a> <a class="btn ghost" href="{ui.BASE}">मुख्य पन्ना (English)</a></p>'
        '<section class="sp"><h2>ऑफ़लाइन इस्तेमाल कैसे काम करता है</h2>'
        + ui.bullets([
            "किसी पन्ने को पहली बार खोलने पर आपका ब्राउज़र उसकी और उसकी स्क्रिप्ट व शैलियों की प्रति इसी डिवाइस पर रख लेता है।",
            "नेटवर्क हो तो हमेशा सबसे नया पन्ना मिलता है। न हो तो रखी हुई प्रति दिखती है।",
            "कैलकुलेटर ऑफ़लाइन भी वैसे ही चलते हैं: वे आपके ब्राउज़र में चलते हैं और आपके आँकड़े कहीं नहीं भेजे जाते।",
            "रखे हुए पन्ने की तारीख़ें और आँकड़े वही हैं जो आपने उसे आख़िरी बार खोलते समय देखे थे। नेटवर्क लौटने पर जाँच लें।",
        ])
        + '</section><p class="small">यह जानकारी है, सलाह नहीं।</p></article>')
    return [dict(rel="offline/hi/", title="ऑफ़लाइन इस्तेमाल | TaxBachat", desc="आप ऑफ़लाइन हैं: TaxBachat कैसे आपके खोले हुए पन्ने इसी डिवाइस पर रखता है।",
                 body=hi, lang="hi", head='<meta name="robots" content="noindex">'),
            dict(rel="offline/", title="Works offline and installable | TaxBachat",
                 desc="TaxBachat keeps the pages you open on your own device, so they open without a network. How it works, and how to install it or clear it.",
                 body=body, head='<meta name="robots" content="noindex">')]


def tools(ui):
    return []
