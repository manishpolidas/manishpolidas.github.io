"""The site's languages: English and the 22 languages of the Eighth Schedule of the Constitution.

Each row: code (ISO 639-1 where one exists, else ISO 639-3), tag (the BCP 47 tag for lang= and hreflang=, with a
script subtag where the language is written in more than one script), name (in English), native (the language's own
name for itself), script (and its ISO 15924 code), dir ("ltr" or "rtl") and enabled.

enabled marks a language whose pages are built. A language also needs its package, tools/i18n/<code>/, with
ENABLED = True there; see README.md for how to add one. Only Hindi has pages today.

TB_I18N_TEST=1 in the environment adds two made-up languages for tests/i18n_build.py (xx, left to right, and xr,
right to left, with tags from the private-use range qaa-qtz); their packages are in tests/i18n_fake/. A normal build
never has them."""
import importlib
import os

LANGS = [
    dict(code="en", tag="en-IN", name="English", native="English", script="Latin", iso15924="Latn", dir="ltr", enabled=True),
    dict(code="hi", tag="hi", name="Hindi", native="हिन्दी", script="Devanagari", iso15924="Deva", dir="ltr", enabled=True),
    dict(code="bn", tag="bn", name="Bengali", native="বাংলা", script="Bengali", iso15924="Beng", dir="ltr", enabled=False),
    dict(code="mr", tag="mr", name="Marathi", native="मराठी", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="te", tag="te", name="Telugu", native="తెలుగు", script="Telugu", iso15924="Telu", dir="ltr", enabled=False),
    dict(code="ta", tag="ta", name="Tamil", native="தமிழ்", script="Tamil", iso15924="Taml", dir="ltr", enabled=False),
    dict(code="gu", tag="gu", name="Gujarati", native="ગુજરાતી", script="Gujarati", iso15924="Gujr", dir="ltr", enabled=False),
    dict(code="kn", tag="kn", name="Kannada", native="ಕನ್ನಡ", script="Kannada", iso15924="Knda", dir="ltr", enabled=False),
    dict(code="ml", tag="ml", name="Malayalam", native="മലയാളം", script="Malayalam", iso15924="Mlym", dir="ltr", enabled=False),
    dict(code="or", tag="or", name="Odia", native="ଓଡ଼ିଆ", script="Odia", iso15924="Orya", dir="ltr", enabled=False),
    dict(code="pa", tag="pa", name="Punjabi", native="ਪੰਜਾਬੀ", script="Gurmukhi", iso15924="Guru", dir="ltr", enabled=False),
    dict(code="as", tag="as", name="Assamese", native="অসমীয়া", script="Bengali-Assamese", iso15924="Beng", dir="ltr", enabled=False),
    dict(code="ur", tag="ur", name="Urdu", native="اردو", script="Perso-Arabic (Nastaliq)", iso15924="Arab", dir="rtl", enabled=False),
    dict(code="mai", tag="mai", name="Maithili", native="मैथिली", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="kok", tag="kok", name="Konkani", native="कोंकणी", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="ne", tag="ne", name="Nepali", native="नेपाली", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="doi", tag="doi", name="Dogri", native="डोगरी", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="brx", tag="brx", name="Bodo", native="बड़ो", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="sa", tag="sa", name="Sanskrit", native="संस्कृतम्", script="Devanagari", iso15924="Deva", dir="ltr", enabled=False),
    dict(code="sd", tag="sd-Arab", name="Sindhi", native="سنڌي", script="Perso-Arabic", iso15924="Arab", dir="rtl", enabled=False),
    dict(code="ks", tag="ks-Arab", name="Kashmiri", native="کٲشُر", script="Perso-Arabic", iso15924="Arab", dir="rtl", enabled=False),
    dict(code="mni", tag="mni-Mtei", name="Manipuri", native="ꯃꯤꯇꯩꯂꯣꯟ", script="Meetei Mayek", iso15924="Mtei", dir="ltr", enabled=False),
    dict(code="sat", tag="sat-Olck", name="Santali", native="ᱥᱟᱱᱛᱟᱲᱤ", script="Ol Chiki", iso15924="Olck", dir="ltr", enabled=False),
]
assert len(LANGS) == 23
TEST = os.environ.get("TB_I18N_TEST") == "1"
if TEST:  # their packages, tests/i18n_fake/xx and xr, are imported as i18n_fake.<code>
    import sys
    sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tests"))
    LANGS += [
        dict(code="xx", tag="qaa", name="Test (left to right)", native="Ξέστ", script="Greek", iso15924="Grek", dir="ltr",
             enabled=True, module="i18n_fake.xx"),
        dict(code="xr", tag="qab-Arab", name="Test (right to left)", native="تست", script="Arabic", iso15924="Arab",
             dir="rtl", enabled=True, module="i18n_fake.xr"),
    ]
BY = {x["code"]: x for x in LANGS}
BY_TAG = {x["tag"]: x for x in LANGS}
assert len(BY) == len(LANGS) == len(BY_TAG)


def get(code):
    """The row for a language code; KeyError for a code that is not in LANGS."""
    return BY[code]


def enabled(source=False):
    """The enabled languages, in LANGS order; English (the source) only when source is True."""
    return [x for x in LANGS if x["enabled"] and (source or x["code"] != "en")]


def package(code):
    """The language's package (tools/i18n/<code>/, or a test language's module), imported once."""
    return importlib.import_module(BY[code].get("module", f"tools.i18n.{code}"))


def built():
    """The languages whose pages are built: enabled in LANGS and ENABLED in their package, English left out."""
    return [x for x in enabled() if getattr(package(x["code"]), "ENABLED", False)]
