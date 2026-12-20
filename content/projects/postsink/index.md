---
title: "PostSink"
weight: 2
featured: true
visual: "postsink"
accent: "amber"
tagline: "An inbox for your contact forms and webhooks. No email account in the middle."
description: "PostSink is an open-source, self-hosted inbox on Cloudflare Workers: anything that can POST to a URL lands in a mail-style inbox in your own Cloudflare account, and can be relayed to email, Discord, Slack, Telegram or ntfy."
format: "Self-hosted web app · Hosted service"
status: "Released"
license: "MIT"
platforms: ["Web", "PWA"]
category: "WebApplication"
tech: ["TypeScript", "Cloudflare Workers", "D1", "Hono", "React", "PWA"]
github: { owner: "PostSink", repo: "postsink" }
proof:
  - { value: "1 click", label: "Deploy to Cloudflare, no secrets to enter" }
  - { value: "Your account", label: "messages stay in your own D1 database" }
  - { value: "6 relays", label: "email, webhook, Discord, Slack, Telegram, ntfy" }
  - { value: "Signed hooks", label: "GitHub, Stripe, Standard Webhooks" }
features:
  - "Make an inbox, get a URL, point a contact form, CI job or cron script at it. No mail provider or verified sender domain needed."
  - "A dashboard that works like a mail client: folders, unread counts, search, a reading pane, stars, a spam folder and reply by email."
  - "Optional relays to email (Cloudflare or Resend), webhooks, Discord, Slack, Telegram or ntfy, with rules and automatic retries. A failed relay never loses a message."
  - "Verified webhooks from GitHub, Stripe, Razorpay and anything following Standard Webhooks; failed signatures are kept in Spam with the reason."
  - "Installs as an app (PWA) with push notifications, on desktop and phone."
  - "Export to CSV or JSON, built in the browser."
links:
  - { label: "postsink.com", url: "https://postsink.com/", primary: true }
  - { label: "GitHub", url: "https://github.com/PostSink/postsink", icon: "github" }
---

A contact form needs somewhere for its messages to go. Usually that's your email, which means a mail provider, a verified sender domain and a pile of "someone filled in the form" mail mixed in with everything else.

PostSink skips that. You make an inbox (Portfolio, Support, Bug reports), get a URL, and point your form at it. Messages are stored in a D1 database in your own Cloudflare account and read in a dashboard that looks and works like a mail client. Self-hosted, there is no shared service and no third party.

## Not just forms

Every inbox is a URL that accepts a POST. Give a server inbox's URL and key to an automation, a CI job or a cron script and it gets its own inbox for reports and notifications. Signed webhooks from GitHub, Stripe and Standard Webhooks senders are verified before they're accepted.

## How it's built

PostSink is TypeScript on Cloudflare Workers, with Hono for the API, D1 for storage, optional R2 for large messages, and a React dashboard that installs as a PWA with push notifications. It deploys to your own account in one click and is MIT licensed. A hosted version runs at postsink.com.
