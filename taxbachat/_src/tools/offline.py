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
    return [dict(rel="offline/", title="Works offline and installable | TaxBachat",
                 desc="TaxBachat keeps the pages you open on your own device, so they open without a network. How it works, and how to install it or clear it.",
                 body=body, head='<meta name="robots" content="noindex">')]


def tools(ui):
    return []
