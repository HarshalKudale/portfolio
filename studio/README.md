# Studio

The scripts that draw the site's 3D pictures. Hugo does not use this folder; the drawn pictures are in `static/scenes/`.

The site now uses only the cords on the first screen and the 404 cable. The project scenes and the contact handset are no longer on the site (their last pictures are in git history, before the redesign that removed them), but their scripts are kept here.

Needs Blender 5.3 with an NVIDIA card (OptiX), and Python with NumPy and Pillow. The scenes with a laptop or a phone (`bifurc`, `storelit`, `nervedeck`)
also need Storelit's models: set `STORELIT_MODELS` to `packages/render/models` of [Storelit](https://github.com/storelit/storelit).

```bash
./draw.sh --draft hero     # a few seconds, into out/ only
./draw.sh hero             # under a minute, replaces the pictures of the first screen
./draw.sh bifurc           # one project; also: phone (contact section), lost (404 page)
```

- **Cords on the first screen:** in `wire.py`, `TINT` has their colours in the order of the featured projects, `ENDS` where each plug points and `BEND` how far each cord strays from straight. Units are em of the name.
- **Social card:** with the site running, `node card.mjs ../static/og.png`. It needs `npm i --no-save @playwright/test`.
- **`in/`** has the screenshots shown on the devices, with demo data only. The icons are from [Lucide](https://lucide.dev) (ISC licence).
