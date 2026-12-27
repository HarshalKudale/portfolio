---
title: "Flagwire"
weight: 8
visual: "flagwire"
accent: "violet"
tagline: "Feature flags on your own Cloudflare account, served to LaunchDarkly's own SDKs."
description: "Flagwire is a self-hosted feature flag server on Cloudflare Workers that speaks LaunchDarkly's SDK protocols, so apps keep the official open-source SDKs and only change a URL."
format: "Self-hosted server · Dashboard · REST API"
status: "In development"
platforms: ["Cloudflare Workers"]
category: "DeveloperApplication"
tech: ["TypeScript", "Cloudflare Workers", "Durable Objects", "D1", "Workers KV", "Hono", "React"]
github: { owner: "HarshalKudale", repo: "flagwire" }
proof:
  - { value: "7 SDKs", label: "Node.js, Go, Python, Java, .NET, Ruby, PHP" }
  - { value: "Change a URL", label: "keep LaunchDarkly's open-source SDKs" }
  - { value: "1 click", label: "Deploy to Cloudflare" }
  - { value: "Live updates", label: "a change streams to every connected SDK" }
features:
  - "Serves the same paths as LaunchDarkly's Relay Proxy: streaming, polling, server-side evaluation and Flag Delivery v2. Tested with the official Node.js, Go, Python, Java, .NET, Ruby and PHP SDKs."
  - "Browser and mobile endpoints with secure mode and CORS. The official browser SDK runs against it in CI."
  - "Full targeting: prerequisites, individual targets by context kind, rules with all 15 operators, percentage rollouts, segments and the off variation."
  - "A dashboard for projects, environments and keys, flags with a targeting editor and a review step, segments, members with roles, scheduled changes and an audit log with before and after."
  - "A REST API with access tokens, JSON Patch and a subset of LaunchDarkly's semantic patch instructions, plus an importer that copies a project over from LaunchDarkly."
  - "Mirrors every change to Workers KV in the layout LaunchDarkly's Cloudflare SDK reads, so a Worker can evaluate flags with no network call."
links:
  - { label: "GitHub", url: "https://github.com/HarshalKudale/flagwire", icon: "github", primary: true }
---

Feature flags are config that changes while the app runs. Flagwire started from that idea, Spring Cloud Config with live reload, and from not wanting to write a new SDK for every language.

Flagwire runs on your own Cloudflare account and speaks the same protocols as LaunchDarkly's servers. Your apps keep LaunchDarkly's official open-source SDKs and only point their service URLs at your Worker. A change in the dashboard reaches every connected SDK as it happens.

## How it's built

Each environment has one Durable Object that is the only writer for its flags, so version numbers only go up. It saves the change to D1, mirrors the payload to Workers KV for polling and edge SDKs, and pushes a patch to every open stream, then hibernates until the next change. The Worker holds each SDK's connection, so idle streams cost almost nothing. Server-side evaluation uses LaunchDarkly's own open-source evaluator, and the dashboard is React.

It deploys with one click to Cloudflare, and it's built phase by phase, with every SDK checked against the same contract tests in CI. Flagwire is a working name, and the project isn't affiliated with LaunchDarkly; the name only says which SDKs it works with.
