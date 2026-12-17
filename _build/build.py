# -*- coding: utf-8 -*-
"""Builds the Sufra site. Run: python3 _build/build.py"""
import os, sys, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import ROOT, BASE, SITE, PAGES, verify
from data_menu import SIGS
import pages_main, pages_more


def sitemap():
    today = datetime.date(2026, 12, 17).isoformat()
    urls = []
    for p in PAGES:
        if p == "404.html":
            continue
        loc = BASE + "/" + p
        pr = "1.0" if p == "" else ("0.9" if p == "menu/" else ("0.8" if p in ("reserve/", "visit/") else "0.6"))
        urls.append(f"<url><loc>{loc}</loc><lastmod>{today}</lastmod><changefreq>monthly</changefreq><priority>{pr}</priority></url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(urls) + "\n</urlset>\n")
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(xml)
    open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\n\nSitemap: " + BASE + "/sitemap.xml\n")
    open(os.path.join(ROOT, ".nojekyll"), "w").write("")


def main():
    pages_main.home()
    pages_main.menu_index()
    for d in SIGS:
        pages_main.sig_page(d)
    pages_more.about()
    pages_more.visit()
    pages_more.reserve()
    pages_more.gallery()
    pages_more.en_page()
    pages_more.notfound()
    sitemap()
    bad = verify()
    print("pages built:", len(PAGES), "->", ", ".join(PAGES))
    print("guard rails:", "clean" if not bad else bad)


if __name__ == "__main__":
    main()
