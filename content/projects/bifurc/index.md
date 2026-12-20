---
title: "Bifurc"
weight: 1
featured: true
visual: "bifurc"
accent: "teal"
tagline: "The local-first workspace for your APIs and your localhost."
description: "Bifurc is a native Rust desktop app, CLI and MCP server for developers who run services on their own machine: localhost domains, HTTPS capture, mocks and rewrites, and API requests, saved as files in git."
format: "Desktop app · CLI · MCP server"
status: "Released"
license: "AGPL-3.0"
platforms: ["Windows", "macOS", "Linux"]
category: "DeveloperApplication"
tech: ["Rust", "GPUI", "HTTPS proxy", "MCP", "Browser extension"]
github: { owner: "Bifurc", repo: "bifurc" }
proof:
  - { value: "Microsoft Store", label: "also on winget" }
  - { value: "3 OSes", label: "Windows, macOS, Linux" }
  - { value: "Chrome + Firefox", label: "companion extension" }
  - { value: "No account", label: "no telemetry, files in git" }
features:
  - "Localhost domains: a built-in reverse proxy names each service, like api.localhost, over HTTPS if you want. No hosts file."
  - "Capture: a forward proxy and a browser extension show your browser's and apps' traffic, HTTPS included."
  - "Mocks and proxy rules: answer a request yourself, change part of the real answer, or rewrite traffic with scripts while your app keeps calling the real URL."
  - "Requests: REST, GraphQL, SOAP, gRPC, WebSocket, Socket.IO, SSE and an MCP client, with environments, scripts, flows and load tests."
  - "Git-backed workspaces: mappings, rules, requests, mocks and environments are files with history."
  - "CLI and MCP server with the same verbs as the app, built so AI coding agents can test APIs and stub frontends."
links:
  - { label: "Microsoft Store", url: "https://apps.microsoft.com/detail/9NCB4FDZZQPV", primary: true }
  - { label: "GitHub", url: "https://github.com/Bifurc/bifurc", icon: "github" }
  - { label: "Website & docs", url: "https://bifurc.github.io/" }
  - { label: "Chrome extension", url: "https://chromewebstore.google.com/detail/dcifgipphabedoiemccjpocgiganpjhi" }
  - { label: "Firefox add-on", url: "https://addons.mozilla.org/firefox/addon/bifurc-companion/" }
---

Bifurc started from a simple annoyance: every local service lives on a different port, and the tools for poking at them (an API client here, a proxy there, a mock server somewhere else) don't talk to each other. Bifurc puts them in one workspace that runs on your machine.

It gives each local service a real name like `api.localhost`, captures what your browser and apps send, lets you mock or rewrite responses without changing a URL in your code, and sends requests over REST, GraphQL, SOAP, gRPC, WebSocket and more. Everything you save is a plain file in a git-backed workspace, so it can be reviewed, diffed and shared like code.

## Built for agents, too

The CLI and MCP server expose the same verbs as the desktop app. The aim is simple: curl was made for humans and scripts, and Bifurc's CLI is made for coding agents that already know curl, with saved requests, cookies and environments that carry over from one run to the next.

## How it's built

Bifurc is a native Rust app with a UI on Zed's GPUI framework, a local engine, and a companion browser extension for Chrome and Firefox. It's free and open source under the AGPL-3.0, has no analytics or telemetry, and needs no account.
