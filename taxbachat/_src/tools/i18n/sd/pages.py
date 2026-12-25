"""The Sindhi pages are now built by tools/i18n/site.py, the same as every language: calculator pages from PAGE in
tools/i18n/sd/calc/<slug>.py, with the words around them from CHROME in tools/i18n/sd/__init__.py. Kept so older
imports of tools.i18n.sd.pages still work; build.py no longer loads pages from here."""


def pages(ui):
    return []


def tools(ui):
    return []
