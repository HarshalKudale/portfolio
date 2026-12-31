---
title: "bt-hid"
weight: 8
visual: "bt-hid"
accent: "green"
tagline: "Your Android phone as a Bluetooth keyboard, touchpad, gamepad and TV remote. Nothing to install on the other side."
description: "bt-hid is an Android app that turns a phone into Bluetooth HID devices (keyboard, touchpad, gamepad and media remote) for Windows, macOS, Linux, Android, Android TV and iPad, with no software on the host and no root."
format: "Android app"
status: "Beta"
platforms: ["Android"]
category: "UtilitiesApplication"
tech: ["Flutter", "Kotlin", "Bluetooth HID", "Android"]
github: { owner: "HarshalKudale", repo: "bt-hid" }
features:
  - "Touchpad: move with acceleration, tap, two- and three-finger click, two-finger scroll, tap-and-hold drag, and a hold-to-use gyro air mouse."
  - "Keyboard: type through a text field, with modifiers, F1 to F12, arrows, navigation keys and PC and Mac shortcuts."
  - "Gamepad: full-screen landscape with two sticks, D-pad, A B X Y, bumpers, triggers, Start, Select and Home."
  - "Remote: TV D-pad, OK, back, home, media keys, volume, brightness, presenter keys, sleep, wake and power off."
  - "Snippets: saved text and URLs typed in one tap, with a typing speed for slow hosts."
  - "Keep awake: a small mouse nudge or Shift tap when idle, so the computer doesn't go to sleep."
  - "Pair several computers and TVs and switch between them with one tap. Guided pairing and a fix-it guide for each system."
links:
  - { label: "GitHub", url: "https://github.com/HarshalKudale/bt-hid", icon: "github", primary: true }
  - { label: "Download the APK", url: "https://github.com/HarshalKudale/bt-hid/releases/latest" }
---

Every computer, TV and tablet already knows how to talk to a Bluetooth keyboard and mouse. bt-hid makes the phone one of those, so there's no companion app or driver to install on the other side. Pair it once in the host's Bluetooth settings and it shows up as a keyboard, a touchpad, a gamepad and a media remote in one.

It works with Windows, macOS, Linux, Android, Android TV and iPad. Pair several of them and switch between them with one tap, and the phone keeps the link up with its screen off.

## How it's built

The screens are Flutter. The Bluetooth side is Kotlin on Android's HID Device profile, running in a foreground service. The whole device is one composite HID report descriptor, pinned by a unit test so a change to it can't slip in unnoticed. It needs Android 9 or newer and a phone that includes that profile, and the app checks for it on first launch.
