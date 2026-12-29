#!/usr/bin/env python3
"""Build the Xploit Security static site.

Usage:  python3 tools/build.py
Writes HTML pages, sitemap.xml, robots.txt and site.webmanifest into the repository root
(the folder GitHub Pages serves). Edit page content in tools/pages_*.py and shared
layout/navigation in tools/lib.py, then re-run this script.
"""
import os, sys, json, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

from lib import SITE, pfile, abs_url
from seo import META
import pages_home, pages_services, pages_products, pages_xfsa, pages_company, pages_downloads

def write(rel_path, content):
    out = os.path.join(ROOT, pfile(rel_path))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(content)
    return out

def main():
    paths = []
    write("index.html", pages_home.home()); paths.append(("", "1.0"))
    for mod in (pages_services, pages_products, pages_xfsa, pages_company):
        for fn in mod.ALL:
            p, html_ = fn()
            write(p, html_)
            paths.append((p, "0.9" if p.count("/") <= 1 else "0.8"))
    p, html_ = pages_company.notfound(); write(p, html_)
    # The product was renamed Xploit GRC -> PRISM GRC: keep the old URL alive with a redirect stub
    new = abs_url("products/prism-grc/")
    write("products/xploit-grc/index.html", f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>PRISM GRC | Xploit Security</title>
<meta name="x-redirect" content="products/prism-grc/">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{new}">
<meta http-equiv="refresh" content="0; url=../prism-grc/index.html">
<script>location.replace("../prism-grc/index.html" + location.search + location.hash);</script>
</head><body><p>Xploit GRC is now <a href="../prism-grc/index.html">PRISM GRC</a>.</p></body></html>''')
    # Hidden client downloads page: built, but intentionally left out of the sitemap and menus
    p, html_ = pages_downloads.downloads(); write(p, html_)

    today = datetime.date.today().isoformat()
    urls = "\n".join(f"  <url><loc>{abs_url(p)}</loc><lastmod>{today}</lastmod><priority>{pr}</priority></url>" for p, pr in paths)
    with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
        f.write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n')
    with open(os.path.join(ROOT, "robots.txt"), "w") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE['domain']}/sitemap.xml\n")
    with open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8") as f:
        f.write("# Xploit Security\n\n> Dubai, UAE-based IT and OT cybersecurity consulting and cybersecurity product provider.\n\n")
        for heading, group in (("Company", ("", "about/", "faq/", "contact/")), ("Services", tuple(p for p in META if p.startswith("services/"))), ("Products", tuple(p for p in META if p.startswith("products/")))):
            f.write("## " + heading + "\n\n")
            for p in group:
                title, description = META[p]
                f.write(f"- [{title.split(' | ')[0]}]({abs_url(p)}): {description}\n")
            f.write("\n")
        f.write("## Related resources\n\n- [Xploit Academy](https://www.xploitacademy.com/): Cybersecurity training.\n")
    with open(os.path.join(ROOT, "site.webmanifest"), "w") as f:
        json.dump({"name": "Xploit Security", "short_name": "Xploit", "start_url": "/", "display": "standalone",
                   "background_color": "#07090d", "theme_color": "#07090d",
                   "icons": [{"src": "/assets/img/brand/icon-192.png", "sizes": "192x192", "type": "image/png"},
                             {"src": "/assets/img/brand/icon-512.png", "sizes": "512x512", "type": "image/png"}]}, f, indent=2)
    with open(os.path.join(ROOT, "CNAME"), "w") as f:
        f.write(SITE["domain"].replace("https://", "") + "\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").close()
    print(f"Built {len(paths) + 1} pages into {ROOT}")

if __name__ == "__main__":
    main()
