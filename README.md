# Case Studies — Hamda Alshamsi

UI/UX case studies, each as a fast, fully responsive web page with an interactive prototype.

**Live:** https://cyberx000.github.io/case-studies/

| Project | Page |
|---|---|
| Harfonia — AI Alphabet App for Kids | [EN](https://cyberx000.github.io/case-studies/harfonia/) · [AR](https://cyberx000.github.io/case-studies/harfonia/ar/) |
| To You — UI Audit & Redesign | [EN](https://cyberx000.github.io/case-studies/toyou/) · [AR](https://cyberx000.github.io/case-studies/toyou/ar/) |
| Elixira — Wellness E-commerce App | [EN](https://cyberx000.github.io/case-studies/elixira/) · [AR](https://cyberx000.github.io/case-studies/elixira/ar/) |
| Rahhāl — Travel App | [EN](https://cyberx000.github.io/case-studies/rahhal/) · [AR](https://cyberx000.github.io/case-studies/rahhal/ar/) |

## Structure
```
assets/css/base.css   shared layout, type scale, components (all projects)
assets/js/main.js     shared behaviour: scroll reveal, journey path, prototype embed
<project>/index.html  the case study page
<project>/<name>.css  the project's own theme (colors, fonts, special sections)
<project>/img/        images (WebP)
```

Plain HTML + CSS + a little JavaScript — no build step. Hosted on GitHub Pages.

`tools/build_*.py` generate each project's EN + AR pages from one template (keeps both languages in sync).
