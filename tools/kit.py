"""Shared building blocks for every case-study page (EN + AR).

Each project lives in tools/projects/<slug>.py with:
    SLUG  – folder name on the site
    T     – {"en": {...texts...}, "ar": {...texts...}}
    page(lang) -> full HTML, built with the helpers below
Run `python3 tools/build.py` to rebuild every page, the home pages' project list and the sitemap.
"""
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://cyberx000.github.io/case-studies"
V = "8"  # cache-busting version for shared CSS/JS; bump when they change
AUTHOR = {"en": "Hamda Alshamsi", "ar": "حمدة الشامسي"}
ARROW = '<svg class="arrow" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
AR_DIGITS = "٠١٢٣٤٥٦٧٨٩"


def figma_embed(proto_url):
    """Embed URL for a Figma prototype link."""
    enc = (proto_url.replace("%", "%25").replace(":", "%3A").replace("/", "%2F")
           .replace("?", "%3F").replace("=", "%3D").replace("&", "%26"))
    return "https://www.figma.com/embed?embed_host=share&url=" + enc


class Page:
    """Paths, language helpers and shared sections for one project page in one language."""

    def __init__(self, slug, lang, t):
        self.slug, self.lang, self.t = slug, lang, t
        self.ar = ar = lang == "ar"
        self.up = "../../" if ar else "../"            # to site root
        self.img = "../img/" if ar else "img/"
        self.url = f"{BASE}/{slug}/ar/" if ar else f"{BASE}/{slug}/"
        self.home = f"{self.up}ar/" if ar else self.up
        self.author = AUTHOR[lang]

    # ---------- small helpers ----------
    def num(self, i, pad=False):
        s = str(i).zfill(2) if pad else str(i)
        return "".join(AR_DIGITS[int(c)] for c in s) if self.ar else s

    @staticmethod
    def d(i):
        return f' data-delay="{i % 3}"' if i % 3 else ""

    @staticmethod
    def li(items):
        return "".join(f"<li>{x}</li>" for x in items)

    @staticmethod
    def title(hid, text):
        return f'<h2 id="{hid}" class="section-title reveal">{text} <span class="star" aria-hidden="true">*</span></h2>'

    def toggle(self):
        ar = self.ar
        en_href, ar_href = ("../", "./") if ar else ("./", "ar/")
        a_en = ' class="is-active" aria-current="page"' if not ar else ""
        a_ar = ' class="is-active" aria-current="page"' if ar else ""
        return (f'<nav class="lang-toggle" data-pos="{1 if ar else 0}" aria-label="Language / اللغة"><span class="lang-thumb" aria-hidden="true"></span>'
                f'<a href="{en_href}" lang="en" hreflang="en"{a_en}>EN</a><a href="{ar_href}" lang="ar" hreflang="ar"{a_ar}>عربي</a></nav>')

    # ---------- page frame ----------
    def head(self, theme, icon, fonts_en, fonts_ar, og_size=(1560, 832), preload=None):
        t, ar, up, V_ = self.t, self.ar, self.up, V
        og = f"{BASE}/{self.slug}/img/og.jpg"
        og_dims = (f'\n  <meta property="og:image:width" content="{og_size[0]}">'
                   f'\n  <meta property="og:image:height" content="{og_size[1]}">') if og_size else ""
        locale = '\n  <meta property="og:locale" content="ar_SA">' if ar else ""
        rtl = f'\n  <link rel="stylesheet" href="{up}assets/css/rtl.css?v={V_}">' if ar else ""
        css = f"../{self.slug}.css" if ar else f"{self.slug}.css"
        pre = f'\n  <link rel="preload" as="image" href="{self.img}{preload}">' if preload else ""
        fonts = fonts_ar if ar else fonts_en
        return f'''<!DOCTYPE html>
<html lang="{self.lang}" dir="{t["dir"]}" class="no-js">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{t["title"]}</title>
  <meta name="description" content="{escape(t["desc"])}">
  <meta name="author" content="{self.author}">
  <link rel="canonical" href="{self.url}">
  <link rel="alternate" hreflang="en" href="{BASE}/{self.slug}/">
  <link rel="alternate" hreflang="ar" href="{BASE}/{self.slug}/ar/">
  <link rel="alternate" hreflang="x-default" href="{BASE}/{self.slug}/">
  <meta name="theme-color" content="{theme}">
  <meta property="og:type" content="article">{locale}
  <meta property="og:title" content="{escape(t["og_t"])}">
  <meta property="og:description" content="{escape(t["og_d"])}">
  <meta property="og:url" content="{self.url}">
  <meta property="og:image" content="{og}">{og_dims}
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="{icon}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?{fonts}&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{up}assets/css/base.css?v={V_}">
  <link rel="stylesheet" href="{css}?v={V_}">{rtl}{pre}
  <script type="application/ld+json">{{"@context":"https://schema.org","@type":"CreativeWork","name":"{t["og_t"]}","author":{{"@type":"Person","name":"{self.author}"}},"image":"{og}","inLanguage":"{self.lang}"}}</script>
</head>
<body>
<a class="skip-link" href="#main">{t["skip"]}</a>'''

    def topbar(self, jump_href, jump_text):
        return f'''<header class="topbar">
  <div class="wrap">
    <a class="back" href="{self.home}">{self.t["back"]}</a>
    <div class="topbar__end"><a href="{jump_href}">{jump_text}</a>{self.toggle()}</div>
  </div>
</header>'''

    def footer(self):
        t = self.t
        return f'''<footer class="band footer">
  <div class="wrap stack">
    <p class="section-title">{t["thanks"]}</p>
    <p class="h4">{t["love"]}</p>
    <hr>
    <div style="display:flex;justify-content:space-between;flex-wrap:wrap;gap:16px;align-items:center">
      <small>{t["credit"]} · <span data-year>2026</span></small>
      <nav aria-label="{t["foot_label"]}"><a href="{self.home}">{t["all"]}</a><a href="#main">{t["top"]}</a></nav>
    </div>
  </div>
</footer>
<script src="{self.up}assets/js/main.js?v={V}" defer></script>
</body>
</html>
'''

    # ---------- repeated content blocks ----------
    def pills(self):
        return "".join(f'<li class="pill{" pill--solid" if i == 0 else ""}">{x}</li>' for i, x in enumerate(self.t["tags"]))

    def metas(self, card="card"):
        return "".join(f'<div class="{card} meta reveal"{self.d(i)}><dt class="k">{k}</dt><dd class="v" style="margin:0">{v}</dd></div>'
                       for i, (k, v) in enumerate(self.t["meta"]))

    def procs(self, pad=True):
        return "".join(f'<li class="card step reveal"{self.d(i)}><span class="n">{self.num(i + 1, pad)}</span><span class="t">{s}</span></li>'
                       for i, s in enumerate(self.t["proc"]))

    def learns(self, card="card"):
        return "".join(f'<article class="{card} reveal"{self.d(i)}><h3 class="h4">{h}</h3><p class="muted">{p}</p></article>'
                       for i, (h, p) in enumerate(self.t["learn"]))

    def wireframes(self, w=366, h=792):
        return "".join(f'<img class="reveal"{self.d(i)} src="{self.img}wf{i + 1}.webp" width="{w}" height="{h}" loading="lazy" alt="{escape(a)}">'
                       for i, a in enumerate(self.t["wf_alts"]))

    def mood(self, classes="abcdef"):
        return "".join(f'<img class="{c}" src="{self.img}mood{i + 1}.webp" loading="lazy" alt="{escape(a)}">'
                       for i, (c, a) in enumerate(zip(classes, self.t["mood_alts"])))

    def flow(self, pad=False):
        steps, out = self.t["flow"], []
        for i, s in enumerate(steps):
            end = " chip--end" if i in (0, len(steps) - 1) else ""
            out.append(f'<li><span class="chip{end}"><b>{self.num(i + 1, pad)}</b>{s}</span></li>')
            if i < len(steps) - 1:
                out.append(f'<li aria-hidden="true">{ARROW}</li>')
        return "".join(out)

    def proto(self, proto_url, cover, w, h):
        """Prototype section: phone cover that swaps to the live Figma embed, plus full-screen link."""
        t = self.t
        return f'''  <section class="section" id="prototype" aria-labelledby="proto">
    <div class="wrap stack">
      {self.title("proto", t["proto_h"])}
      <div class="proto reveal">
        <div class="proto-stage" id="proto-stage" data-title="{t["proto_title"]}" data-src="{escape(figma_embed(proto_url))}">
          <div class="phone"><img src="{self.img}{cover}" width="{w}" height="{h}" loading="lazy" alt="{t["proto_alt"]}"></div>
        </div>
        <div class="proto__text">
          <h3 class="h3">{t["try_h"]}</h3>
          <p class="muted">{t["try_p"]}</p>
          <div class="proto__btns">
            <button class="btn" type="button" data-embed="proto-stage" data-loaded="{t["loaded"]}">{t["play"]}</button>
            <a class="btn btn--ghost" href="{escape(proto_url)}" target="_blank" rel="noopener">{t["full"]}</a>
          </div>
        </div>
      </div>
    </div>
  </section>'''


def write(slug, page_fn):
    (ROOT / slug / "ar").mkdir(parents=True, exist_ok=True)
    (ROOT / slug / "index.html").write_text(page_fn("en"), encoding="utf-8")
    (ROOT / slug / "ar" / "index.html").write_text(page_fn("ar"), encoding="utf-8")
