# harshalkudale.com

[![Stars](https://img.shields.io/github/stars/HarshalKudale/portfolio?style=flat)](https://github.com/HarshalKudale/portfolio/stargazers)
[![Ko-fi](https://img.shields.io/badge/Ko--fi-buy_me_a_coffee-FF5E5B?logo=ko-fi&logoColor=white)](https://ko-fi.com/codewrath)
[![GitHub Sponsors](https://img.shields.io/badge/GitHub_Sponsors-sponsor-EA4AAA?logo=githubsponsors&logoColor=white)](https://github.com/sponsors/HarshalKudale)

Personal site and portfolio of Harshal Kudale, built with [Hugo](https://gohugo.io/) and plain CSS/JS (no framework). One web font: Archivo, served from `static/fonts`.

## Run it

```bash
hugo server          # or: npm run dev
hugo --gc --minify   # production build into public/
```

## Where things live

| What | Where |
| --- | --- |
| Projects (one page each, home page showcase, structured data) | `content/projects/<name>/index.md` front matter |
| Articles | `content/posts/<slug>/index.md` |
| Experience, education, profile (and skills, not shown at the moment: `layouts/partials/skills.html`) | `data/*.yaml` |
| Résumé: source, and the PDF the site links to | `resume/HarshalKudale.tex`, `static/HarshalKudale.pdf` (the command is at the top of the source) |
| Project scenes: the wall, then the things before it (`back`, `mid`, `fore`), and a small `card` for lists | `content/projects/<name>/scene/*.webp`, put together by `layouts/partials/scene.html` |
| First screen: the name, with a live call graph of the featured projects behind it and a log of the requests under it | `layouts/index.html`, the "Hero" block in `assets/css/main.css` and `initSystem` in `assets/js/main.js` |
| Handset in the contact section, loose cable on the 404 page | `static/scenes/{phone,lost}-*.webp`, `layouts/partials/prop.html` |
| Scripts that draw those pictures in Blender | `studio/` (not part of the site) |
| Animated project visuals (on each project's page) | `layouts/partials/visuals/<name>.html` + the "Project visuals" block in `assets/css/main.css` |
| Styles / scripts | `assets/css/main.css`, `assets/css/syntax.css`, `assets/js/main.js` |
| SEO: meta, Open Graph, Twitter, JSON-LD | `layouts/partials/head.html`, `layouts/partials/schema.html` |
| Social card and icons | `static/og.png`, `static/favicon.svg`, `static/*.png` |

### Adding a project

Create `content/projects/<name>/index.md` with `title`, `weight` (order), `tagline`, `description`, `format`, `tech`, `links`
and optionally `website` (its own address: the main button, and shown under its name on the first screen), `featured: true` (big showcase on the home page), `proof`, `features`, `benchmark`, `github: { owner, repo }`
(live stars and release downloads, shown only when GitHub answers), `accent` (the chapter colour: `teal`, `cobalt`, `violet`, `amber`, `pink`, `orange`, `sky`, `green`)
`scene` (`left` or `right`: the side its 3D scene stands on; the pictures go in `scene/` beside `index.md`)
and `visual` (a partial in `layouts/partials/visuals/`; it gets the page, so pictures can sit beside `index.md` as Storelit's do).

### The first screen

The name is real text. Behind it, a canvas draws a live call graph of the featured projects (`initSystem` in `main.js`):
each coloured hub is a project, the small dots are its functions, and dashed lines are calls between projects. Requests run
along the calls, and each one writes a line to the small log under the name (the lines are in `LOG` in `main.js`). The graph
turns slowly and leans toward the mouse; on phones it sits under the name; with reduced motion it is drawn once and holds
still. It follows the featured projects by themselves, so a new featured project gets its own hub.
The list below the name comes from the featured projects: each links to its `website`, or to GitHub when it has none.

## Accessibility and motion

Skip link, semantic landmarks, labelled form fields, visible focus rings, AA contrast on every section colour. Parallax layers use
`data-parallax` (vertical) and `data-drift` (horizontal) with a speed, and `data-depth` for how far a layer follows the mouse. All of it, and every animation, stops under
`prefers-reduced-motion: reduce`; project animations only run while they're on screen.
