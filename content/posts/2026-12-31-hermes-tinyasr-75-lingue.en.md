---
title: "Hermes learns to recognise the language: TinyASR takes over from Whisper"
date: 2026-12-31
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "voice", "tinyasr", "speech-to-text", "whisper"]
summary: "Hermes's local speech recognition switches to TinyASR: 75 languages, 40 MB instead of 237, and the default changes for everyone without asking."
url: "/en/2026/12/hermes-learns-to-recognise-the-language-tinyasr-takes-over-from-whisper/"
---

At 00:52 UTC today teknium1 merged PR #180057 into main, «local transcription runs TinyASR by default: 75 languages, a sixth of the download». It closes the work on issue #179809: at the first launch after the update, voice transcription is already a different thing.

## The numbers, including the lines that don't convince

The table in the PR description compares Whisper `base`, the old default, with TinyASR on 20 clips per set and a CPU core. First download with engine: 237 MB against 40. Peak memory: 0.4 GB against 0.1. An 11-second clip: 2.2 seconds of waiting against 0.24. Error rate in English: 10.2% against 5.2%; 18-language average: 28.7% against 7.7%. Two lines go the other way: on meeting recordings Whisper does better (16.0% against 17.4%), and this is not the most accurate local model — Parakeet v3 and Cohere Nano do better but cover 25 and 14 languages with 689 and 353 MB. Before, on macOS Intel and Windows ARM, a speech engine could not be installed at all.

## A Telegram model, a binary of our own

TinyASR is the model Telegram published on Hugging Face on 17 December: 38 INT4 quantised packages for 75 languages, 29-38 MiB each. Hermes does not embed it: it builds, in the new repository NousResearch/hermes-asr, created on 30 December at 15:32 UTC, an engine of about 1 MB for six platforms, pinned by hash like ripgrep. The language packages (about 35 MB) download on first use, shared across profiles; the engine runs in a separate process per clip, so a crash does not bring down the gateway. Declared limits: clips under one and a half seconds (language guessed right in 90% of cases in English, 78% elsewhere); Catalan and Swahili stay on Whisper; there is no streaming.

## Who changes, who doesn't notice

Whoever chose another provider or another Whisper size changes nothing. Whoever was on the default moves to TinyASR. What does change is a rule from 13 December: without an explicit provider, transcription runs locally even for those on the Nous plan. The configuration migration (v67) deletes the `stt.local.model: base` that the installers wrote for everyone; Whisper leaves the `voice` extra, `stt-whisper` becomes `whisper` and installs on first use.

## After 1.1.2

In the stable 1.1.2, of 28 December at 02:40, there is none of this: the PR is from the afternoon of the 30th, the merge from tonight. It is in the canary cut at 06:47 today, which in its release notes cites commit 87713a6. From the desktop browser, instead, only the first of the two PRs from this morning arrives: #180038 (full-screen page), merged at 06:43. The second, #180542 (shortcuts, menu and printing), landed at 06:52, after the tag: it is on main, not in the canary.

That the default changes for everyone is the point: Hermes chooses to weigh less and understand more languages, accepting to lose something on meetings and very short clips. The test bench is not the table, but the first twenty real voice messages.

---
*Verified sources: NousResearch/hermes-agent PR #180057 via GitHub API (merged_at 2026-12-31 00:52:14Z, merge commit 87713a6, 1512 additions and 364 deletions across 124 files) with the PR's comparison table; GitHub API repos/NousResearch/hermes-asr (created 2026-12-30 15:32:27Z); GitHub API hermes-agent releases (v1.1.2 published 2026-12-28 02:40Z; canary.20261231T064742Z-v1.1.2 created 06:47:44Z, published 07:29:54Z) and its body; GitHub API PR #180038 (merged 06:43:50Z) and #180542 (merged 06:52:36Z), compare canary.20261231T064742Z...main with ahead_by 18; Hugging Face card TelegramMessenger/TinyASR (publication date 17 Dec 2026) and sector coverage (Voice AI Space). Discrepancies noted: the report gives the PR as «coming soon» like @HermesWatcher's post, but the merge had already happened; it does not mention the 31/12 canary; the title of The Defiant cited in the report was not verified; the competitor model data (Parakeet v3, Cohere Nano) come from the PR description and were not in the report.*
