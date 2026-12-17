# -*- coding: utf-8 -*-
"""Shared layout and helpers for the Sufra site."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://nourhanfouad.github.io/sufra"
SITE = "سُفرة"
SITE_FULL = "سُفرة — مطبخ مصري معاصر"
TAGLINE = "مطبخ مصري معاصر"
PHONE_TXT = "0100 000 0000"
AREA = "المعادي، القاهرة"
ADDR = "شارع 9، المعادي، القاهرة"
HOURS = "يوميًا ١ ظهرًا – ١٢ منتصف الليل"

NAV = [
    ("الرئيسية", ""),
    ("المنيو", "menu/"),
    ("عن المطبخ", "about/"),
    ("الزيارة", "visit/"),
    ("الصور", "gallery/"),
    ("حجز ترابيزة", "reserve/"),
]

PAGES = []

def rel(depth):
    return "../" * depth


def head(title, desc, path, depth, og_img="assets/img/room-warm-1600.jpg", lang="ar"):
    r = rel(depth)
    canon = BASE + "/" + path
    d = "rtl" if lang == "ar" else "ltr"
    return f"""<!doctype html>
<html lang="{lang}" dir="{d}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="restaurant">
<meta property="og:site_name" content="{SITE}">
<meta property="og:locale" content="{'ar_EG' if lang=='ar' else 'en_US'}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{BASE}/{og_img}">
<meta property="og:url" content="{canon}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#23261f">
<link rel="alternate" hreflang="ar" href="{BASE}/">
<link rel="alternate" hreflang="en" href="{BASE}/en/">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%2323261f'/%3E%3Cpath d='M9 12h14c0 5-3 7-5 8v3h3v1H11v-1h3v-3c-2-1-5-3-5-8z' fill='%23b0472c'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Amiri:ital,wght@0,400;0,700;1,400&family=IBM+Plex+Sans+Arabic:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/style.css">
</head>
<body>
"""


def strip(lang="ar"):
    txt = ("Portfolio demo · a fictional restaurant · prices are examples"
           if lang == "en" else
           "عرض بورتفوليو · مطعم افتراضي · الأسعار والمواعيد أمثلة")
    return f'<div class="strip" lang="{lang}">{txt}</div>\n'


def topbar(path, depth, lang="ar"):
    r = rel(depth)
    other = f'<a href="{r}en/" hreflang="en" lang="en">English</a>' if lang == "ar" else f'<a href="{r}" hreflang="ar">العربية</a>'
    on = "عربي" if lang == "ar" else "English"
    hours = "Daily 1pm – midnight" if lang == "en" else HOURS
    place = "Demo restaurant" if lang == "en" else "مطعم افتراضي"
    return f"""<div class="topbar">
  <div class="wrap">
    <span class="tb-note">{hours}</span>
    <span class="tb-right"><span class="tb-place">{place}</span><span class="lang"><span class="on">{on}</span>{other}</span></span>
  </div>
</div>
"""


def header(path, depth, lang="ar"):
    r = rel(depth)
    items = []
    for label, target in NAV:
        cur = (target == "" and path == "") or (target != "" and path.startswith(target))
        attr = ' class="cur" aria-current="page"' if cur else ""
        items.append(f'<a href="{r}{target}"{attr}>{label}</a>')
    cta = "Book a table" if lang == "en" else "احجز ترابيزة"
    menu = "Menu" if lang == "en" else "القائمة"
    return f"""<header class="site" id="top">
  <div class="wrap nav">
    <a class="brand" href="{r}">
      <span class="bname">{SITE}<small>{'Modern Egyptian kitchen' if lang=='en' else TAGLINE}</small></span>
    </a>
    <nav class="nav-links" aria-label="{'Main' if lang=='en' else 'التنقل الرئيسي'}">{"".join(items)}</nav>
    <div class="nav-cta">
      <a class="btn btn-solid btn-sm" href="{r}reserve/">{cta}</a>
      <button class="burger" id="burger" aria-label="{menu}" aria-expanded="false" aria-controls="mmenu"><span></span></button>
    </div>
  </div>
  <div class="mobile-menu" id="mmenu">{"".join(items)}<a class="btn btn-solid" href="{r}reserve/">{cta}</a></div>
</header>
"""


def crumbs(depth, trail, lang="ar"):
    r = rel(depth)
    home = "Home" if lang == "en" else "الرئيسية"
    parts = [f'<a href="{r}">{home}</a>']
    for label, target in trail:
        parts.append(f'<a href="{r}{target}">{label}</a>' if target else f'<span aria-current="page">{label}</span>')
    return f'<nav class="crumbs" aria-label="{"Breadcrumb" if lang=="en" else "مسار التصفح"}"><div class="wrap">{"<i>/</i>".join(parts)}</div></nav>\n'


def footer(path, depth, lang="ar"):
    r = rel(depth)
    links = "".join(f'<a href="{r}{t}">{l}</a>' for l, t in NAV[1:])
    if lang == "en":
        blurb = "A fictional modern Egyptian kitchen in Maadi, Cairo. Bread from the stone oven, mezze made that morning, and a short list of grilled dishes."
        f_pages, f_visit, f_fine = "Pages", "Find us", "This site"
        fine = "Portfolio demo. Dishes, prices and hours are examples."
        rights = "© 2026 Sufra (demo)"
        note = "Demo details"
    else:
        blurb = "مطبخ مصري معاصر في المعادي. عيش من الفرن البلدي، مقبلات تتعمل كل صباح، وقائمة قصيرة من المشاوي."
        f_pages, f_visit, f_fine = "الصفحات", "الزيارة", "الموقع"
        fine = "عرض بورتفوليو. الأطباق والأسعار والمواعيد أمثلة للتوضيح."
        rights = "© ٢٠٢٦ سُفرة (عرض تجريبي)"
        note = "بيانات تجريبية"
    bar = ('<div class="mbar"><a class="btn btn-line" href="{r}menu/">Menu</a><a class="btn btn-solid" href="{r}reserve/">Book a table</a></div>'.format(r=r)
           if lang == "en" else
           '<div class="mbar"><a class="btn btn-line" href="{r}menu/">المنيو</a><a class="btn btn-solid" href="{r}reserve/">احجز ترابيزة</a></div>'.format(r=r))
    return f"""<footer class="site-foot">
  <div class="wrap fgrid">
    <div class="fbrand">
      <div class="flogo">{SITE}</div>
      <p>{blurb}</p>
      <p class="fine">{fine}</p>
    </div>
    <div><h4>{f_pages}</h4>{links}</div>
    <div><h4>{f_visit}</h4>
      <p>{AREA}</p>
      <p>{HOURS}</p>
      <p><a href="{r}reserve/">{"Book a table" if lang=="en" else "حجز ترابيزة"}</a></p>
      <p class="dim">{note}</p>
    </div>
    <div><h4>{f_fine}</h4>
      <a href="{r}menu/">{"Full menu" if lang=="en" else "المنيو كامل"}</a>
      <a href="{r}visit/">{"Hours and location" if lang=="en" else "المواعيد والوصول"}</a>
      <a href="{r}en/">English</a>
    </div>
  </div>
  <div class="wrap fend"><span>{rights}</span><span>{"Built as a portfolio sample" if lang=="en" else "صُمم كنموذج بورتفوليو"}</span></div>
</footer>
{bar}
<script src="{r}assets/js/main.js" defer></script>
</body>
</html>
"""


def page(path, title, desc, depth, body, trail=None, og_img="assets/img/room-warm-1600.jpg", lang="ar", base=False):
    out = head(title, desc, path, depth, og_img, lang) + strip(lang) + topbar(path, depth, lang) + header(path, depth, lang)
    if base:
        out = out.replace("<head>", '<head><base href="%s/">' % BASE, 1)
    if trail:
        out += crumbs(depth, trail, lang)
    out += body + footer(path, depth, lang)
    if path.endswith(".html"):
        dest = os.path.join(ROOT, path)
    else:
        dest = os.path.join(ROOT, path, "index.html") if path else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as f:
        f.write(out)
    PAGES.append(path)
    return dest


IMG_DIR = os.path.join(ROOT, "assets", "img")
_AVAIL = {}
from PIL import Image


def _sizes(name):
    if name not in _AVAIL:
        ws = []
        for f in os.listdir(IMG_DIR):
            if f.startswith(name + "-") and f.endswith(".jpg"):
                tail = f[len(name) + 1:-4]
                if tail.isdigit():
                    ws.append(int(tail))
        _AVAIL[name] = sorted(ws)
    return _AVAIL[name]


def img(name, alt, sizes, depth, w=None, h=None, cls="", lazy=True, w2=None):
    r = rel(depth)
    ws = _sizes(name)
    if not ws:
        raise SystemExit("missing image: " + name)
    if w is None or w not in ws:
        fit = [x for x in ws if w is None or x <= w]
        w = fit[-1] if fit else ws[0]
    small = [x for x in ws if x < w]
    if w2 not in small:
        w2 = small[-1] if small else None
    with Image.open(os.path.join(IMG_DIR, "%s-%d.jpg" % (name, w))) as im:
        W, H = im.size
    hh = round(H * w / W)
    srcset = (f'{r}assets/img/{name}-{w2}.jpg {w2}w, ' if w2 else "") + f'{r}assets/img/{name}-{w}.jpg {w}w'
    extra = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    c = f' class="{cls}"' if cls else ""
    return (f'<img src="{r}assets/img/{name}-{w}.jpg" srcset="{srcset}" sizes="{sizes}" '
            f'width="{w}" height="{hh}" alt="{alt}"{extra}{c}>')


def label(text):
    """Small section label. No numbers, no gold rules."""
    return f'<p class="label">{text}</p>'


def verify(root=None):
    import glob, re
    root = root or ROOT
    bad = []
    for f in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
        s = open(f, encoding="utf-8").read()
        if "tel:" in s: bad.append((f, "tel:"))
        if "wa.me" in s: bad.append((f, "wa.me"))
        if re.search(r'<form[^>]*action=', s): bad.append((f, "form action"))
        if re.search(r'<form[^>]*method="post"', s): bad.append((f, "form post"))
    return bad
