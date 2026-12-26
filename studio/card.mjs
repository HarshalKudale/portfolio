// The social card: the real first screen at 1200x630, without the menu. Start the site first. node card.mjs ../static/og.png
import { chromium } from '@playwright/test'
const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1200, height: 630 }, reducedMotion: 'reduce' })
await p.route(/googletagmanager|goatcounter|gc\.zgo|api\.github/, (r) => r.abort())
await p.goto(process.env.SITE || 'http://localhost:1313/', { waitUntil: 'networkidle' })
await p.addStyleTag({ content: `.site-header,.hero-place,.hero-hi,.hero-apps{display:none!important}.hero{height:630px;min-height:0!important;padding-top:84px!important}
.hero-stage,.hero-foot{padding-left:64px!important}.hero-stage{--hi:0em!important;font-size:150px!important}.wires{left:calc(64px + 5em)!important}
.hero-foot{padding-bottom:60px!important}.hero-line{font-size:36px!important;font-weight:600!important;max-width:none!important;margin:0!important}` })
await p.evaluate(() => { document.querySelector('.hero-line').textContent = 'Full-stack engineer. Builds open-source tools.' })
await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400)
await p.screenshot({ path: process.argv[2] }); await b.close()
