"""Rebuild the case-studies site.

  python3 tools/build.py            all project pages + home lists + sitemap + README table
  python3 tools/build.py harfonia   one project page, then the shared lists

- Project pages: tools/projects/<slug>.py (content + layout), shared parts in tools/kit.py
- Home page cards, sitemap and README table: tools/projects.json (order = order on the home page)
  Projects marked "handmade" (Rahhāl) have hand-written HTML and are only listed, not regenerated.
"""
import importlib, json, re, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit

ROOT, BASE = kit.ROOT, kit.BASE
REG = json.loads((ROOT / "tools" / "projects.json").read_text(encoding="utf-8"))


def build_pages(names):
    for name in names:
        mod = importlib.import_module(f"projects.{name}")
        kit.write(mod.SLUG, mod.page)
        print("built", mod.SLUG, "EN + AR")


def home_cards(lang):
    ar = lang == "ar"
    out = []
    for p in REG:
        s, x = p["slug"], p[lang]
        pre = "../" if ar else ""
        href = f"{pre}{s}/ar/" if ar else f"{s}/"
        w, h = p["banner"]
        out.append(f'''        <a class="project reveal" href="{href}">
          <img src="{pre}{s}/img/banner.webp" width="{w}" height="{h}" alt="{x["alt"]}" loading="lazy">
          <div><p class="eyebrow">{x["eyebrow"]}</p><h2 class="h4">{x["card"]}</h2></div>
        </a>''')
    return "\n".join(out) + "\n"


def update_home():
    for lang, f in (("en", "index.html"), ("ar", "ar/index.html")):
        path = ROOT / f
        s = path.read_text(encoding="utf-8")
        s = re.sub(r"(<!-- projects:start[^>]*-->\n).*?(        <!-- projects:end -->)",
                   lambda m: m.group(1) + home_cards(lang) + m.group(2), s, flags=re.S)
        path.write_text(s, encoding="utf-8")


def update_sitemap():
    pairs = [("", "ar/")] + [(f"{p['slug']}/", f"{p['slug']}/ar/") for p in REG]
    rows = []
    for en, ar in pairs:
        rows.append(f'  <url><loc>{BASE}/{en}</loc>\n    <xhtml:link rel="alternate" hreflang="ar" href="{BASE}/{ar}"/></url>')
        rows.append(f'  <url><loc>{BASE}/{ar}</loc>\n    <xhtml:link rel="alternate" hreflang="en" href="{BASE}/{en}"/></url>')
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(rows) + "\n</urlset>\n", encoding="utf-8")


def update_readme():
    path = ROOT / "README.md"
    table = "| Project | Page |\n|---|---|\n" + "".join(
        f"| {p['en']['name']} | [EN]({BASE}/{p['slug']}/) · [AR]({BASE}/{p['slug']}/ar/) |\n" for p in REG)
    s = path.read_text(encoding="utf-8")
    s = re.sub(r"\| Project \| Page \|\n\|---\|---\|\n(?:\|.*\|\n)*", table, s)
    path.write_text(s, encoding="utf-8")


if __name__ == "__main__":
    gen = sorted(p.stem for p in (ROOT / "tools" / "projects").glob("*.py"))
    build_pages(sys.argv[1:] or gen)
    update_home(); update_sitemap(); update_readme()
    print("updated home pages, sitemap.xml, README.md")
