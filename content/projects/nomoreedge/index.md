---
title: "NoMoreEdge"
weight: 7
visual: "nomoreedge"
scene: right
accent: "sky"
tagline: "Sends the links Windows forces into Edge to the browser and search engine you actually use."
description: "NoMoreEdge is an open-source Windows utility that redirects links Windows opens in Edge (search, widgets, Spotlight) to your default browser and search engine."
format: "Windows utility"
status: "Beta"
license: "MIT"
platforms: ["Windows"]
category: "UtilitiesApplication"
tech: ["C#", "Windows", "IFEO"]
github: { owner: "HarshalKudale", repo: "NoMoreEdge" }
features:
  - "Opens links from Windows search, widgets and Spotlight in your default browser."
  - "Uses your preferred search engine, with DuckDuckGo bangs in Windows search."
  - "Typing a site like reddit.com in Windows search opens the site instead of a web search for it."
links:
  - { label: "GitHub", url: "https://github.com/HarshalKudale/NoMoreEdge", icon: "github", primary: true }
---

A hobby project that grew: Windows sends links from its own search, widgets and Spotlight to Edge whatever your default browser is. NoMoreEdge intercepts those links and opens them in the browser and search engine you chose. It's written in C#, MIT licensed, and still marked beta.
