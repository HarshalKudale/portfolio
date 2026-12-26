---
title: "graphwine"
weight: 5
featured: true
visual: "graphwine"
scene: right
accent: "violet"
tagline: "A map of every function in a service, linked by call stacks, for coding agents and people."
description: "graphwine walks every call chain from every entry point of a backend service and merges them into one graph, so coding agents can answer who calls what, what an endpoint reaches and what a change affects in a few hundred tokens."
format: "CLI · Claude Code skill · Web map"
status: "Demo"
platforms: ["Windows", "macOS", "Linux"]
category: "DeveloperApplication"
tech: ["Python", "tree-sitter", "Java / Spring Boot", "TypeScript / NestJS", "Claude Code"]
github: { owner: "HarshalKudale", repo: "graphwine" }
benchmark:
  title: "ghostfolio API, 14 questions, two runs each"
  unit: "tokens used in total"
  note: "Every graphwine answer was correct. Numbers from the project's published benchmark."
  rows:
    - { name: "graphwine", value: 141, label: "141K tokens · 60 calls", highlight: true }
    - { name: "Graphify", value: 214, label: "214K tokens · 95 calls" }
    - { name: "grep", value: 268, label: "268K tokens · 122 calls" }
proof:
  - { value: "~½ the tokens", label: "of Graphify and grep on the mall codebase" }
  - { value: "14 / 14", label: "correct answers on the ghostfolio codebase" }
  - { value: "Every entry point", label: "routes, listeners, jobs and main" }
  - { value: "File + line", label: "answers in a few hundred tokens" }
features:
  - "Indexes every entry point: HTTP routes, listeners, jobs, beans and main, then follows each call chain down to the database, HTTP, queue and cache calls."
  - "Answers the questions grep needs several hops for: who calls this, what an endpoint reaches, what a change affects, which entry points lead to a line."
  - "Java and Spring Boot (Spring Data, MyBatis, Redis, Feign, Kafka, RabbitMQ and more) and TypeScript/JavaScript (NestJS, Express, Fastify, Prisma, TypeORM and more)."
  - "Stays current on its own: only changed files are re-parsed, and git hooks refresh the index in the background after a pull or branch switch."
  - "One command sets up a repo for Claude Code: a /graphwine skill, an instruction block and hint hooks."
  - "A fast canvas web map of the whole graph, with trace, path, impact and class views."
links:
  - { label: "GitHub", url: "https://github.com/HarshalKudale/graphwine", icon: "github", primary: true }
---

Coding agents explore a backend the way a new hire does: grep for a name, open a file, grep again. On a large service that costs a lot of tokens and tool calls just to learn who calls a method or what an endpoint touches.

graphwine does that exploration once. It walks every call chain from every entry point of a service (HTTP routes, message listeners, scheduled jobs, beans, main) and merges them into one graph. Agents keep using grep for text; graphwine answers the graph questions in a few hundred tokens, with file and line.

## The numbers

On the ghostfolio API (NestJS, 14 questions, two runs each), every graphwine answer was correct, and graphwine used the fewest tokens, calls and time on every question: 141K tokens and 60 calls in total, against 214K and 95 for Graphify and 268K and 122 for grep. On macrozheng/mall (Java, 13 questions with repeat runs), it used about half the tokens and half the tool calls of Graphify and of grep.

## How it's built

graphwine is a Python CLI built on tree-sitter parsers for Java and TypeScript. It needs only Python and git, keeps its index next to each service, and ships with a Claude Code skill that sets a repo up in one step.
