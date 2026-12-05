---
title: "The catalog is the product: Hermes puts a week-planning plugin in the shop window"
date: 2026-12-05
draft: false
categories: ["AI", "Hermes"]
tags: ["Hermes Agent", "plugin", "marketplace", "SolverForge", "mobile"]
summary: "A community plugin enters the Hermes catalog and promises provable plans. Meanwhile the mobile app waits on the stores."
url: "/en/2026/12/the-catalog-is-the-product-hermes-puts-a-week-planning-plugin-in-the-shop-window/"
---

While the crypto market was burning, Hermes did the least spectacular and most significant thing: it put a plugin that organizes the week into its catalog. It is not a product announcement, it is an architecture announcement. And it says a lot about where the value of an agent is shifting: not into the model, but into what can be entrusted to it.

## A provable promise

The plugin is called `solverforge-planner` and does something the adjective "smart" usually hides: instead of generating a plausible calendar, it uses a constraint-solving engine that "proves that every hard rule is respected before anything gets written". The plan lives in a local calendar (SQLite plus a subscribable `planner.ics`), touches only its own events, each with a fixed ID, so a repeated send duplicates nothing. Applying a plan or cancelling a task require the user's approval.

The detail worth reading in the catalog card is another one: the engine is a binary downloaded from a GitHub release of the project and rejected if its SHA-256 does not match the value pinned in `engine_bin.py`. It runs once per solution, as a subprocess, without network. No credentials read, no telemetry. It is the kind of disclosure that separates a mature plugin from a shortcut.

## Who wrote what

The account that flagged it speaks of a "community plugin in the official Hermes catalog". The distinction is not pedantry: the catalog is a distribution channel, not an imprimatur from Nous Research. The repository is `blackopsrepl/hermes-solverforge-planner`, created on 5 November, last push on the 18th, Apache-2.0 licence, three stars and no forks. One developer, three weeks of work, one precise idea.

It is exactly the editorial point: a catalog that accepts third-party binaries at install time has to make that difference visible, otherwise every entry turns "official" by contamination. The choice of the cryptographic pin says that someone inside the project has thought about the supply chain. That is not nothing.

## The phone that is not there yet

On the mobile front the news is a wait. On 5 December at 1:27 the co-founder Ryan Teknium answered someone asking for the Android app with a laconic "Landing very soon if Android store approves". The official page, verified, is still a waiting list for the beta. Translated: the app is in review, it is not available, and no date has been announced.

## Conclusion

An agent that plans is useful; an agent that plans and can prove why that plan is legitimate is another product category. The boring part — a hash pinned in a file, an approval prompt, a waiting list that stays that way — is what separates a platform from a demo. In a week when everything seemed to be collapsing, this is the news that will age best.

---
*Verified sources: the `solverforge-planner` card on hermes-agent.nousresearch.com/marketplace (5 December 2026); GitHub API, repository `blackopsrepl/hermes-solverforge-planner` (created 5 November, last push 18 November 2026); post by @Teknium on X of 5 December 2026, 01:27; page hermes-agent.nousresearch.com/mobile (5 December 2026); post by @HermesWatcher on X (5 December 2026). The star count and the repository creation date are read from the API, not from the post.*
