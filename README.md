# harshalkudale.com

Personal site and portfolio of Harshal Kudale, built with [Hugo](https://gohugo.io/) and plain CSS/JS (no framework). One web font: Archivo, from Google Fonts.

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
| Experience, education, skills, profile | `data/*.yaml` |
| Animated project visuals | `layouts/partials/visuals/<name>.html` + the "Project visuals" block in `assets/css/main.css` |
| Styles / scripts | `assets/css/main.css`, `assets/css/syntax.css`, `assets/js/main.js` |
| SEO: meta, Open Graph, Twitter, JSON-LD | `layouts/partials/head.html`, `layouts/partials/schema.html` |
| Social card and icons | `static/og.png`, `static/favicon.svg`, `static/*.png` |

### Adding a project

Create `content/projects/<name>/index.md` with `title`, `weight` (order), `tagline`, `description`, `format`, `tech`, `links`
and optionally `featured: true` (big showcase on the home page), `proof`, `features`, `benchmark`, `github: { owner, repo }`
(live stars and release downloads, shown only when GitHub answers), `accent` (the chapter colour: `teal`, `violet`, `amber`, `pink`, `orange`, `sky`)
and `visual` (a partial in `layouts/partials/visuals/`).

## Accessibility and motion

Skip link, semantic landmarks, labelled form fields, visible focus rings, AA contrast on every section colour. Parallax layers use
`data-parallax` (vertical) and `data-drift` (horizontal) with a speed. All of it, and every animation, stops under
`prefers-reduced-motion: reduce`; project animations only run while they're on screen.
