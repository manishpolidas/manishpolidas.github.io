"""Reads the built site's sitemaps (a helper for the tests, not a test). sitemap.xml is a sitemap index naming one
sitemap per language, sitemap-en.xml and sitemap-<code>.xml (build.py build_sitemap())."""
import re
from pathlib import Path


def files(site):
    """The sitemaps the index names, as paths (sitemap.xml itself when it is a plain urlset)."""
    site = Path(site)
    idx = (site / "sitemap.xml").read_text(encoding="utf-8")
    if "<sitemapindex" not in idx:
        return [site / "sitemap.xml"]
    return [site / u.rsplit("/", 1)[1] for u in re.findall(r"<sitemap><loc>(.*?)</loc>", idx)]


def text(site):
    """Every sitemap's text, joined: search it for <loc> and <lastmod> as in a single sitemap."""
    return "\n".join(f.read_text(encoding="utf-8") for f in files(site))
