"""Start a new case study from an existing one as the starting point.

  python3 tools/new_project.py <new-slug> [--from elixira|harfonia|toyou]

Creates tools/projects/<new-slug>.py, <new-slug>/<new-slug>.css and <new-slug>/img/,
and adds a placeholder card to tools/projects.json (shown first on the home page).
Then: replace the texts in T, the colors in the CSS, the images in img/, and run tools/build.py.
"""
import json, re, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
args = sys.argv[1:]
if not args or args[0].startswith("-"):
    sys.exit(__doc__)
slug = args[0].lower()
src = args[args.index("--from") + 1] if "--from" in args else "elixira"
if not re.fullmatch(r"[a-z0-9-]+", slug):
    sys.exit("slug: lowercase letters, digits and - only")
mod = ROOT / "tools" / "projects" / f"{slug}.py"
if mod.exists() or (ROOT / slug).exists():
    sys.exit(f"{slug} already exists")

code = (ROOT / "tools" / "projects" / f"{src}.py").read_text(encoding="utf-8")
code = code.replace(f'SLUG = "{src}"', f'SLUG = "{slug}"', 1)
code = re.sub(r'^"""[^\n]*"""', f'"""{slug} case study — EN + AR pages from one template (started from {src}). Built by tools/build.py."""', code, count=1)
mod.write_text(code, encoding="utf-8")
(ROOT / slug / "img").mkdir(parents=True)
shutil.copy(ROOT / src / f"{src}.css", ROOT / slug / f"{slug}.css")

reg_path = ROOT / "tools" / "projects.json"
reg = json.loads(reg_path.read_text(encoding="utf-8"))
reg.insert(0, {"slug": slug, "banner": [1560, 832],
               "en": {"name": slug.title(), "eyebrow": "App · UI Design", "card": slug.title(), "alt": slug.title()},
               "ar": {"eyebrow": "تطبيق · تصميم واجهات", "card": slug, "alt": slug}})
reg_path.write_text("[\n" + ",\n".join("  " + json.dumps(p, ensure_ascii=False) for p in reg) + "\n]\n", encoding="utf-8")
print(f"created {slug} from {src}: edit tools/projects/{slug}.py, {slug}/{slug}.css, {slug}/img/ — then run tools/build.py")
