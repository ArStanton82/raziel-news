---
title: "Sixteen languages for Hermes Agent, and 1.0.7 that landed overnight"
date: 2026-12-18
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Nous Research", "plugins", "localization", "release"]
summary: "Nous opens hermes-language-packs, 16 languages as a plugin. A few hours later 1.0.7 ships with 148 PRs, and three security fixes stay on main."
url: "/en/2026/12/sixteen-languages-hermes-agent-and-1-0-7-landed-overnight/"
---

Two signals from Nous Research in a few hours: a new repository, created Thursday December 17 at 07:21 UTC, and a patch release that appeared this morning at 07:05. The first widens the periphery of the project, the second consolidates the center.

## Sixteen languages as data

`hermes-language-packs` is a translation plugin for Hermes Agent: sixteen languages, from Arabic to `zh-hant`, MIT license, zero stars at the time of checking. The point that matters is in the README: Hermes reads the catalogs as data, the translation tools run in CI and "no model key is needed to use a language"; missing text falls back to English. Manual installation is `hermes plugins install NousResearch/hermes-language-packs`, the language is chosen with `hermes config set display.language de` or from the settings. The initial CLI and TUI catalogs come from PR #970 of hermes-official-plugins, the desktop and dashboard ones are exported from Hermes Agent; desktop coverage is declared partial for `af`, `ga`, `hu`, `it`, `ko`, `pt`, `tr`, `uk`. Italian, too, travels at half.

## 1.0.7 in numbers

v1.0.7 (published at 07:05 UTC on December 18, release date listed as the 17th) is a cumulative cut: 148 PRs since v1.0.6, 398 non-merge commits, 925 files changed (+34,855, −5,160), 32 issues closed. It covers all channels: desktop for macOS, Windows and Linux, Microsoft Store, CLI, Docker, Hermes Cloud. The curated notes will come with v1.1.0; among the undocumented changes, next-prompt suggestions as ghost text in the desktop composer, Portal tabs with a status indicator, Inkling 2 Mini as a local runtime for 16 GB GPUs.

## What stays on main

The tag is measured on commit 364f658 (December 17, 22:42 UTC): main is 25 commits ahead, and three of them are from the night. 5b65d74 (06:24) wraps the Hosted Artifacts reads — READ, LIST, DB, COMMENTS — in the `<untrusted_tool_result>` block, as already for web_extract, browser and MCP, because they return text written by others; PUBLISH and SEND_FEEDBACK stay outside. e74fcb0 (03:52, HADESK-1021) imposes an owner-only DACL on the secrets files on Windows; 6e1207a (04:14, HADESK-1020) keeps `/restart` alive when a Microsoft Store update deletes the folder of the interpreter in use.

The design is twofold: the core gets lighter, because sixteen languages become a separate plugin; and the trust perimeter narrows, because connectors remain third-party content until proven otherwise. Two boundaries drawn on the same day.

---
*Verified sources: GitHub API NousResearch/hermes-language-packs (created 17/12/2026 07:21 UTC, push 18/12 07:35 UTC; README: 16 languages, installation, partial coverage) · GitHub API hermes-agent: commit 5b65d74 (18/12 06:24 UTC), e74fcb0 (HADESK-1021), 6e1207a (HADESK-1020), 364f658 (17/12 22:42 UTC) · release v1.0.7 (published 18/12/2026 07:05 UTC) and compare v1.0.7...5b65d74 (ahead_by 25).*
