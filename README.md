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
| Project scenes: the wall, then the things before it (`back`, `mid`, `fore`), and a small `card` for lists | `content/projects/<name>/scene/*.webp`, put together by `layouts/partials/scene.html` |
| First screen: the name, with outlines of it in the featured projects' colours that fan out behind it with the mouse | `layouts/index.html`, the "Hero" block in `assets/css/main.css` and `initParallax` in `assets/js/main.js` |
| Handset in the contact section, loose cable on the 404 page | `static/scenes/{phone,lost}-*.webp`, `layouts/partials/prop.html` |
| Scripts that draw those pictures in Blender | `studio/` (not part of the site) |
| Animated project visuals (on each project's page) | `layouts/partials/visuals/<name>.html` + the "Project visuals" block in `assets/css/main.css` |
| Styles / scripts | `assets/css/main.css`, `assets/css/syntax.css`, `assets/js/main.js` |
| SEO: meta, Open Graph, Twitter, JSON-LD | `layouts/partials/head.html`, `layouts/partials/schema.html` |
| Social card and icons | `static/og.png`, `static/favicon.svg`, `static/*.png` |

### Adding a project

Create `content/projects/<name>/index.md` with `title`, `weight` (order), `tagline`, `description`, `format`, `tech`, `links`
and optionally `website` (its own address: the main button, and shown under its name on the first screen), `featured: true` (big showcase on the home page), `proof`, `features`, `benchmark`, `github: { owner, repo }`
(live stars and release downloads, shown only when GitHub answers), `accent` (the chapter colour: `teal`, `cobalt`, `violet`, `amber`, `pink`, `orange`, `sky`)
`scene` (`left` or `right`: the side its 3D scene stands on; the pictures go in `scene/` beside `index.md`)
and `visual` (a partial in `layouts/partials/visuals/`; it gets the page, so pictures can sit beside `index.md` as Storelit's do).

### The first screen

The name is real text. Behind it sit outlines of the name, one for each featured project in its colour, exactly under the letters.
When the mouse moves they fan out a few pixels behind the name, which moves a little the other way; on touch screens and with reduced
motion they stay hidden. They follow the featured projects by themselves, so nothing needs redrawing.
The list below the name comes from the featured projects: each links to its `website`, or to GitHub when it has none.

## Accessibility and motion

Skip link, semantic landmarks, labelled form fields, visible focus rings, AA contrast on every section colour. Parallax layers use
`data-parallax` (vertical) and `data-drift` (horizontal) with a speed, and `data-depth` for how far a layer follows the mouse. All of it, and every animation, stops under
`prefers-reduced-motion: reduce`; project animations only run while they're on screen.
