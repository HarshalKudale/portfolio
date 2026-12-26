---
title: "NerveDeck"
weight: 4
featured: true
visual: "nervedeck"
scene: left
accent: "pink"
tagline: "A hotkey overlay launcher and control deck, with your phone as a Stream Deck."
description: "NerveDeck is a hotkey-triggered desktop overlay launcher and control deck for Windows, macOS and Linux. It runs Stream Deck protocol plugins, works with Stream Deck hardware, and turns your phone into a deck."
format: "Desktop app · Phone remote · Plugin SDK"
status: "Released"
license: "AGPL-3.0"
platforms: ["Windows", "macOS", "Linux"]
category: "UtilitiesApplication"
tech: ["Rust", "Tauri", "React", "WebSocket", "Flutter"]
github: { owner: "NerveDeck", repo: "nervedeck" }
proof:
  - { value: "Microsoft Store", label: "and an install script for macOS/Linux" }
  - { value: "Stream Deck", label: "plugin protocol and hardware" }
  - { value: "Phone deck", label: "control it from your phone" }
  - { value: "No servers", label: "no accounts, no telemetry" }
features:
  - "Press a keybind, pick an action from a floating overlay above your current app, and NerveDeck gets out of the way."
  - "Two overlay types: concentric arc rings with wedge slices, and an 8×8 deck that can stay open or be opened from a browser on the same network."
  - "Profiles switch automatically based on the app in front, by process name or window title."
  - "Plugins are native executables built with the Rust SDK and talk to NerveDeck over a local WebSocket, using the Stream Deck plugin contract."
  - "Works with Stream Deck hardware and turns your phone into a deck."
website: "https://nervedeck.github.io/"
links:
  - { label: "GitHub", url: "https://github.com/NerveDeck/nervedeck", icon: "github" }
  - { label: "Plugin SDK", url: "https://github.com/NerveDeck/nervedeck-sdk" }
---

NerveDeck is built for muscle-memory workflows. Press the overlay hotkey, the overlay appears above every window, you pick a slice or cell, the action runs, and the overlay closes.

Profiles are named sets of actions, and NerveDeck switches between them by looking at the app in front, so one hotkey can show different commands in your editor, your browser and your game.

## How it's built

NerveDeck is a Tauri app with a Rust backend and a React frontend. Plugins are native executables built with the Rust SDK and speak the Stream Deck plugin protocol over a local WebSocket, so it works with Stream Deck hardware too, and the phone remote turns any phone into a deck. It's free software under the AGPL-3.0, with no accounts, no telemetry and no servers of its own.
