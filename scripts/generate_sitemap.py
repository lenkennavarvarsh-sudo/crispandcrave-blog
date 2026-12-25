#!/usr/bin/env python3
"""Regenerate sitemap.xml from every index.html in the site.
Run automatically as the Cloudflare Pages build command:
    python3 scripts/generate_sitemap.py
Set SITE_URL in Cloudflare Pages env vars once the real domain is known."""
import os
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
BASE = os.environ.get("SITE_URL", "https://crispandcrave.pages.dev").rstrip("/")

urls = []
for page in sorted(ROOT.rglob("index.html")):
    rel = page.parent.relative_to(ROOT)
    path = "/" if str(rel) == "." else f"/{rel.as_posix()}/"
    urls.append(BASE + path)

body = "\n".join(f"  <url><loc>{escape(u)}</loc></url>" for u in urls)
xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
       '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
       f"{body}\n</urlset>\n")
(ROOT / "sitemap.xml").write_text(xml)
print(f"Wrote sitemap.xml with {len(urls)} URLs")
