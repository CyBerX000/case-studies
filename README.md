# Case Studies — Hamda Alshamsi

UI/UX case studies, each as a fast, fully responsive web page with an interactive prototype.

**Live:** https://cyberx000.github.io/case-studies/

| Project | Page |
|---|---|
| Harfonia — AI Alphabet App for Kids | [EN](https://cyberx000.github.io/case-studies/harfonia/) · [AR](https://cyberx000.github.io/case-studies/harfonia/ar/) |
| Rahhāl — Travel App | [EN](https://cyberx000.github.io/case-studies/rahhal/) · [AR](https://cyberx000.github.io/case-studies/rahhal/ar/) |
| Elixira — Wellness E-commerce App | [EN](https://cyberx000.github.io/case-studies/elixira/) · [AR](https://cyberx000.github.io/case-studies/elixira/ar/) |
| To You — UI Audit & Redesign | [EN](https://cyberx000.github.io/case-studies/toyou/) · [AR](https://cyberx000.github.io/case-studies/toyou/ar/) |
| Playful Seasons — Interactive Web Experience | [EN](https://cyberx000.github.io/case-studies/playful-seasons/) · [AR](https://cyberx000.github.io/case-studies/playful-seasons/ar/) |
| Athar — AI CV Platform | [EN](https://cyberx000.github.io/case-studies/athar/) · [AR](https://cyberx000.github.io/case-studies/athar/ar/) |
| Qayfar — Learning Platform Brand & UI | [EN](https://cyberx000.github.io/case-studies/qayfar/) · [AR](https://cyberx000.github.io/case-studies/qayfar/ar/) |
| Narrations & Narrators — Research Platform UI/UX | [EN](https://cyberx000.github.io/case-studies/narrations/) · [AR](https://cyberx000.github.io/case-studies/narrations/ar/) |

## Structure
```
assets/css/base.css   shared layout, type scale, components (all projects)
assets/js/main.js     shared behaviour: scroll reveal, journey path, prototype embed
<project>/index.html  the case study page
<project>/<name>.css  the project's own theme (colors, fonts, special sections)
<project>/img/        images (WebP)
```

Plain HTML + CSS + a little JavaScript — no build step. Hosted on GitHub Pages.

## Adding or updating a project
```
python3 tools/new_project.py <slug> --from elixira   # start a new case study (or --from harfonia / toyou)
python3 tools/build.py                               # rebuild all pages, home cards, sitemap, this table
```
- `tools/kit.py` — shared parts of every page (head/SEO, top bar, language switch, prototype, footer…)
- `tools/projects/<slug>.py` — one project's EN + AR texts and layout
- `tools/projects.json` — the project list: home-page cards (in order), sitemap and the table above

Rahhāl's pages are hand-written HTML; they are listed by the tools but not regenerated.
