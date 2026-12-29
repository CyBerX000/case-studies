"""Short case-study layout: hero, then a list of sections described as data (used by qayfar, narrations, athar).
Section = dict(kind, id, band, h, lead, ...). Kinds: idea, rows, cards, phones, wide, split, live."""
from html import escape
from kit import Page


def _img(pg, sizes, name, alt, cls=""):
    w, h = sizes[name]
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{pg.img}{name}.webp" width="{w}" height="{h}" loading="lazy" alt="{escape(alt)}">'


def _body(pg, sizes, s):
    d, k = pg.d, s["kind"]
    if k == "idea":
        arts = "".join(f'<article class="reveal"{d(i)}><h3 class="h3">{h}</h3><p class="muted">{p}</p></article>' for i, (h, p) in enumerate(s["pair"]))
        facts = "".join(f'<div class="reveal"{d(i)}><dt>{a}</dt><dd>{b}</dd></div>' for i, (a, b) in enumerate(s["facts"]))
        return f'<div class="grid grid-2">{arts}</div>\n      <dl class="facts">{facts}</dl>'
    if k == "rows":
        return '<ol class="rows">' + "".join(
            f'\n        <li class="row reveal"><div><span class="n">{pg.num(i + 1)}</span><h3 class="h3">{h}</h3><p class="muted">{p}</p></div>{_img(pg, sizes, im, a)}</li>'
            for i, (h, p, im, a) in enumerate(s["items"])) + "\n      </ol>"
    if k == "cards":
        return f'<div class="grid grid-{s.get("cols", 3)}">' + "".join(
            f'<article class="tile reveal"{d(i)}><h3 class="h4">{h}</h3><p class="muted">{p}</p></article>' for i, (h, p) in enumerate(s["items"])) + "</div>"
    if k == "phones":
        return f'<ul class="shots" tabindex="0" aria-label="{escape(s["h"])}">' + "".join(
            f'<li>{_img(pg, sizes, im, a)}<h3 class="h4">{h}</h3><p class="muted">{p}</p></li>' for h, p, im, a in s["items"]) + "</ul>"
    if k == "wide":
        return "".join(f'<figure class="wide reveal">{_img(pg, sizes, im, a)}<figcaption class="muted">{c}</figcaption></figure>' for im, a, c in s["items"])
    if k == "split":
        return '<div class="grid grid-2">' + "".join(
            f'<article class="reveal"{d(i)}><h3 class="h3">{h}</h3><ul class="bullets">{pg.li(xs)}</ul></article>' for i, (h, xs) in enumerate(s["items"])) + "</div>"
    if k == "live":
        btn = f'<a class="btn" href="{s["url"]}" target="_blank" rel="noopener">{s["btn"]}</a>' if s.get("url") else ""
        note = f'<p class="muted">{s["note"]}</p>' if s.get("note") else ""
        return f'<div class="open">{btn}{note}</div>'
    raise ValueError(k)


COMMON = {
    "en": dict(dir="ltr", skip="Skip to content", back="← All case studies", by="Case study by Hamda Alshamsi", tags_label="Project tags",
               thanks="thank you for your time", love="Made with love ❤️", credit="A case study by Hamda Alshamsi", all="All case studies", top="Back to top ↑", foot_label="Footer"),
    "ar": dict(dir="rtl", skip="انتقل إلى المحتوى", back="→ جميع دراسات الحالة", by="دراسة حالة من حمدة الشامسي", tags_label="وسوم المشروع",
               thanks="شكراً لوقتك", love="صُنع بحب ❤️", credit="دراسة حالة من حمدة الشامسي", all="جميع دراسات الحالة", top="العودة للأعلى ↑", foot_label="روابط التذييل"),
}


def render(slug, lang, t, sizes, theme, icon, fonts):
    t = {**COMMON[lang], **t}
    pg = Page(slug, lang, t)
    out = []
    for s in t["sections"]:
        lead = f'\n      <p class="lead reveal">{s["lead"]}</p>' if s.get("lead") else ""
        out.append(f'''  <section class="band {s.get("band", "")}" aria-labelledby="{s["id"]}">
    <div class="wrap stack">
      {pg.title(s["id"], f'<span>{s["h"]}</span>')}{lead}
      {_body(pg, sizes, s)}
    </div>
  </section>''')
    jump = t["jump"]
    return pg.head(theme, icon, fonts[lang], fonts[lang], og_size=sizes["banner"], preload="banner.webp") + "\n\n" + pg.topbar("#" + jump[0], jump[1]) + f'''

<main id="main">
  <section class="hero" aria-labelledby="title">
    <div class="wrap">
      <p class="eyebrow">{t["by"]}</p>
      <h1 id="title" class="h1">{t["h1"]}</h1>
      <p class="lead">{t["lead"]}</p>
      <ul class="pills" aria-label="{t["tags_label"]}">{pg.pills()}</ul>
    </div>
    <div class="wrap"><img class="hero__img" src="{pg.img}banner.webp" width="{sizes["banner"][0]}" height="{sizes["banner"][1]}" alt="{escape(t["banner_alt"])}"></div>
  </section>

''' + "\n\n".join(out) + "\n</main>\n\n" + pg.footer()
