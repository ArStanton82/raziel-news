---
title: "Five holes in thirty-six minutes: the night of the Hermes advisories"
date: 2026-12-30
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "security", "dashboard", "kanban", "plugin"]
summary: "Five security advisories published in half an hour between 29 and 30 December: the most serious concerns the dashboard, and all are already closed."
url: "/en/2026/12/five-holes-in-thirty-six-minutes-the-night-of-the-hermes-advisories/"
---

Between 23:46 UTC on 29 December and 00:23 on 30 December GitHub published five security advisories for the hermes-agent repository. It is not an attack in progress nor a coincidence: it is a queue of publications arriving all at once. But the most serious of the five still deserves an evening's reading.

## The link that wrote to the terminal

GHSA-hg2m-hp4w-q3cf, high severity 8.8, CVE-2026-153027: the `learn` parameter of `/chat?learn=<text>` wrote `"/learn " + payload` into the active PTY 800 milliseconds after the WebSocket opened, with no origin check and no user confirmation. With a crafted link, the advisory explains, you could erase the `/learn` prefix with control characters and launch a `!` shell command on the host, bypassing the model and without any approval prompt. One click. The flaw existed from 0.18.0 to 0.23.3 and was fixed in 0.23.4 on 24 November (PR #158083), reported by @unsupportedpastels.

## The other four, quieter

The second (GHSA-48fj-w457-wgp8, 7.0) concerns the Kanban worker: with a `dir:`-type workspace, the task's repository can get its own `hermes_bootstrap.py` run at dispatch; fixed in 1.0.0. The third (GHSA-2x44-5wj9-476c, 7.0) touches `hermes sessions recover --allow-partial`, which passed the output of `sqlite3 .recover` to a second, unrestricted sqlite shell: fixed in 1.1.0. The last two, at 6.7, are about plugin isolation — a model-provider plugin that declares itself `in_process` under `plugins.isolation: host` (fixed in 1.0.1) and the reserved name `model-providers` that got around the activation block (fixed in 0.23.4).

## All closed, none on the current version

None of the five affects the current stable version, 1.1.2 of 28 December. The GitHub API does not fill in `first_patched_version`, but it lists the `patched_versions` and all of them fall between 0.23.4 and 1.1.0; the 0.23.4 release note already listed the dashboard defect. The repository thus reaches nine advisories on file, five of which came out in this window. During the night, at 06:47 UTC on the 30th, a new canary was tagged (canary.20261230T064714Z-v1.1.2, published at 07:24): after the report's snapshot.

## Meanwhile, on the product side

Still open, and not yet merged to main, are the two PRs of 25 December for monitoring Gmail, Calendar and Slack (#176468 and #176485): the command `hermes connectors watch gmail on` and a toggle on the Connections page, off by default. Also from a third-party account comes the note on Hermes Mobile 1.0.1 and the possibility of using the ChatGPT subscription from the app: the official page lists ChatGPT among the providers, but there is no release note confirming which version introduced the change.

The lesson of the five holes is not that the agent is fragile, but that the attack surface widens with convenience: a dashboard that accepts text from a link, a workspace that trusts its own repository, a plugin that vouches for itself. All already closed, for those who updated. For the others, the advisory arrived last night.

---
*Verified sources: GitHub Security Advisories NousResearch/hermes-agent (API REST, 30 dic 2026: cinque GHSA fra 23:46:43Z del 29/12 e 00:23:16Z del 30/12, `patched_versions` 0.23.4 / 1.0.0 / 1.1.0 / 1.0.1); note di rilascio Hermes v0.23.4 (24 nov 2026) e API releases (v1.1.2 del 28/12, canary del 30/12 creata alle 06:47:15Z); HOL Blog, 30 dic 2026 (CVE-2026-153027); API GitHub PR #176468 e #176485 (open, create il 25/12); hermesagent.com/mobile. Discrepanze annotate: il report indicava come ultima canary quella del 29/12, ma alle 06:47 UTC del 30 ne è stata tagliata una nuova; l'affermazione sulla versione 1.0.1 della app mobile non è confermata da note di rilascio.*
