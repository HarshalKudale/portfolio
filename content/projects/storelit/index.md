---
title: "Storelit"
weight: 2
featured: true
visual: "storelit"
scene: left
accent: "cobalt"
tagline: "Screenshots in. Store pictures, 3D mockups and films out."
description: "Storelit lets your coding agent turn app screenshots into store images, device mockups and 3D product films. Open source, and it runs on your own computer."
format: "Agent skill · Local web app · CLI · MCP server"
status: "Released"
license: "MIT"
platforms: ["Linux"]
category: "DesignApplication"
tech: ["TypeScript", "React", "Three.js", "WebGPU", "MCP"]
github: { owner: "storelit", repo: "storelit" }
proof:
  - { value: "11 kits", label: "for app stores, launches and link previews" }
  - { value: "30 mockups", label: "phones, foldables, tablets, laptops, monitors" }
  - { value: "23 films", label: "as MP4, up to 4K" }
  - { value: "On your machine", label: "no account, no upload" }
features:
  - "Ask in plain words: `/storelit create Play Store mockups for our app`. The skill works with Claude Code, Codex, Cursor and other coding agents."
  - "Your agent takes the screenshots, reads the app's name, colours and font from its code, writes the headlines, checks the result and exports it."
  - "Store images for Google Play, the App Store, the Mac App Store, Chrome, Firefox, Edge, Microsoft and Snap, in the sizes each one asks for and checked against its rules."
  - "Launch images for Product Hunt and Gumroad, plus link previews."
  - "Mockups from flat and colourful to ray traced on stone, wood or marble, up to 3840×2160."
  - "Promo films with your words and logo, and 3D films without words, in three shapes."
  - "An editor in the browser for changing words, colours, devices and positions by hand. Your agent sees the changes and keeps them."
website: "https://storelit.github.io/"
links:
  - { label: "GitHub", url: "https://github.com/storelit/storelit", icon: "github" }
---

Every app store wants its own set of pictures, in its own sizes, under its own rules. Then the launch needs a gallery, the website needs a mockup, and somebody asks for a video. Storelit hands all of that to the coding agent that already knows your app.

Open your agent in the app's folder and say what you want. The first request takes screenshots of the running app and sets up a project with its name, colours, font and logo. Later requests reuse that project and add only what is missing.

## You stay in charge

Type `storelit` and the project opens in the browser, where everything the agent made can be changed by hand. The same things can be done from the command line or over MCP, so a script, an agent and a person all work on one project.

## How it's built

Storelit is TypeScript: a small local server, a React editor and a Three.js renderer. The phones, tablets and computers are drawn in 3D from scratch, without logos. Finished frames can be ray traced on a graphics card with WebGPU, and films are written out as MP4.

It needs Node 22 or newer and Chrome, Chromium, Brave or Edge. It is tested on Linux, and not yet on macOS or Windows. The code is MIT licensed.
