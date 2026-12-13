---
title: "Hermes v1.0.2 aligns the desktop: one number for four channels"
date: 2026-12-12
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "v1.0.2", "desktop", "NousResearch", "release"]
summary: "Patch v1.0.2 closes the gap left by 1.0.1 and puts macOS, Windows and Linux on the same version number as CLI, Store and Docker."
url: "/en/2026/12/hermes-v102-aligns-desktop-one-number-four-channels/"
---

Hermes Agent reaches an alignment weeks in the making. Release v1.0.2, published December 11 at 08:05 UTC with an official date of December 10, 2026, adds no features but fills a gap left by v1.0.1: the missing desktop packages. From today macOS (.dmg and .zip), Windows (x64, arm64 and universal bundle), Linux AppImages (x64 and arm64), the Microsoft Store app, Docker and the CLI all share the same version number. Anyone who already installed the app via .dmg or .exe gets the update automatically.

## What actually changes

The fix list is small but concrete. The flicker when switching chats disappears, along with the composer unmounting and scroll jump (PR #166336); live dictation now shows the transcript above the waveform (#166355); Portal Simple controls are reachable again (#165125). On the import side, `hermes import` restores files outside the profile only to paths declared by the provider, warns when a second pass is needed and keeps an undo point for every file replaced with `--keep-host` (#167678). The NixOS module also gets a cleaner routing for `HERMES_HOME` (#167480). Nothing spectacular, but the kind of care that makes a daily app less annoying.

## The cost of shipping

The release notes also tell the behind-the-scenes story. Five test legs were deliberately waived: Webapp paging failing on CI due to timing, the accepted Windows update not showing the right button, network timeouts on macOS runners and a HEAD→NEXT pass on Windows that failed once in four. The waiver is signed by @teknium1, with full tests deferred to the v1.1.0 window, where the curated notes for this cycle will arrive. It is a technical detail, but it says a lot about how Nous balances speed and coverage.

## Around the ecosystem

In the same hours, the official plugins repository and the Nvidia one received new pushes, and on December 12 eight commits touched roster notes, compression and persistence. Signs that the desktop channel is no longer a CLI appendage but a product in its own right. Rounding out the picture, the GPT-6.3 Astra integration announced by Teknium on December 11 extends the model catalog available via Hermes and Nous Portal: a reminder that the agent lives as much on what it can call as on how it installs.

Hermes does not need another revolution to stay relevant. It needs to make friction disappear. v1.0.2 does exactly that.

---
*Verified sources: GitHub API NousResearch/hermes-agent releases/tag/v1.0.2 (consulted 2026-12-12, body and metadata), web_search on hermes-agent-lab.com (release and changelog v1.0.2), X @Teknium 11/12/2026 on GPT-6.3 Astra — 2026-12-12.*
