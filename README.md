# harshalkudale.com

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
| First screen: the five cords beside the name | `static/scenes/hero-{wide,tall}-*.webp`, put together by `layouts/partials/wire.html` |
| Loose cable on the 404 page | `static/scenes/lost-*.webp`, `layouts/partials/prop.html` |
| Scripts that draw those pictures in Blender | `studio/` (not part of the site) |
| Animated project screens (beside each project on the home page and on its own page) | `layouts/partials/visuals/<name>.html` + the "Project visuals" block in `assets/css/main.css` |
| Styles / scripts | `assets/css/main.css`, `assets/css/syntax.css`, `assets/js/main.js` |
| SEO: meta, Open Graph, Twitter, JSON-LD | `layouts/partials/head.html`, `layouts/partials/schema.html` |
| Social card and icons | `static/og.png`, `static/favicon.svg`, `static/*.png` |

### Adding a project

Create `content/projects/<name>/index.md` with `title`, `weight` (order), `tagline`, `description`, `format`, `tech`, `links`
and optionally `website` (its own address: the main button, and shown under its name on the first screen), `featured: true` (big showcase on the home page), `proof`, `features`, `benchmark`, `github: { owner, repo }`
(live stars and release downloads, shown only when GitHub answers), `accent` (the chapter colour: `teal`, `cobalt`, `violet`, `amber`, `pink`, `orange`, `sky`)
`scene` (`left` or `right`: the side its screen stands on, on the home page)
and `visual` (a partial in `layouts/partials/visuals/`; it gets the page, so pictures can sit beside `index.md` as Storelit's do).

### The first screen

The name is real text. Beside it lie five cords, one for each featured project in its colour, as pictures placed in `em` of the name.
The list below them comes from the featured projects: each links to its `website`, or to GitHub when it has none. After a change to
which projects are featured, or to their colours, draw the cords again: see `studio/README.md`.

## Accessibility and motion

Skip link, semantic landmarks, labelled form fields, visible focus rings, AA contrast on every colour. Depth is kept small:
the cords by the name use `data-parallax` (scroll speed) and `data-depth` (how far they follow the mouse), and each project screen has
`data-tilt`, which leans it a few degrees toward the mouse. Screens stay flat on touch screens. All of it, and every animation, stops under
`prefers-reduced-motion: reduce`; project animations only run while they're on screen.
