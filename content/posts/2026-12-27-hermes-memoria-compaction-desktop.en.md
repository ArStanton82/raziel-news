---
title: "Hermes memory updates inside an open chat, and micro-compaction retires"
date: 2026-12-27
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "agent", "memory", "compaction", "desktop", "github"]
summary: "v1.1.1 is still the latest stable, but on main open chats learn what changed in memory and the desktop learns to ask before closing."
url: "/en/2026/12/hermes-memory-updates-inside-an-open-chat-and-micro-compaction-retires/"
---

v1.1.1, released on 24 December at 20:49 UTC, is still the latest stable version of hermes-agent. Since then `main` has advanced by 706 commits, and this morning at 07:22 UTC a new canary came out: no announcement, just days of holiday work on memory, context compression and desktop signals.

## The problem of yesterday's chats

Pull request #176405, «feat(memory): tell an open chat what changed in saved memory», was merged on 25 December at 16:53 UTC by teknium1: 437 additions, 41 deletions, it closes issue #66025 and replaces two earlier attempts that re-sent the whole notes file after every change. Hermes reads the notes about you once, at the start of a chat: if in another conversation you tell it you have moved, the chat left open keeps believing in the previous city until you start a new one or it gets compacted. Now the next message in an open chat carries only the difference, in a system block that replaces the previous copy («Timezone is Europe/Lisbon» becomes «Timezone is America/New_York»).

The block is for the model: typed text, undo, retry and search stay as they were. No new setting, no effect on the prompt cache, the same safety check as the system prompt. The merge comes after v1.1.1: it arrives with the canaries.

## Micro-compaction retires

On the night of 27 December, at 02:07 UTC, the commit retiring micro-compaction (key `compression.micro_compact`) entered `main`, written on the evening of the 26th: an optional mode that rewrote the history sent after every turn, breaking the prompt cache prefix. That is now done by the compression prepared in the background, on by default, with no per-turn breakage. Whoever still has the key in the configuration file gets a deprecation warning once.

On the same night the structure was lit back up: six modules (attempt, budget, window, queue, durable state, refill) in `agent.compaction.attempt`, handoff and replay in `assembly`, the eight per-turn modules in `turn/`. The commit explains that four old paths remain importable because the canaries load them lazily.

## The desktop learns signals

Five authored commits on 26 December entered `main` today at 08:24 UTC: an upgrade asks before closing a running Hermes (it sends SIGINT instead of SIGTERM), a Ctrl-C no longer kills it, macOS gets the same signal handlers, the Wayland launcher forwards them, and logout or shutdown saves a clean exit so that the next launch does not report a crash. One of the fixes cites PR #176643. None of these commits is in the 07:22 UTC canary: they are on `main`, not in a build.

During the night, two fixes on Nous rate-limiting: requests from ChatGPT plans stay out of the pause.

The 706 extra commits say how much there will be in the next release. For those who use the agent the news is not a new feature but one class of bugs fewer: memory that ages between chats, history that rewrites itself, one signal at a time.

---
*Verified sources: api.github.com/repos/NousResearch/hermes-agent (pulls/176405: merged 25/12/2026 16:53:44 UTC, 3 commit, 437 aggiunte, 41 rimozioni, «Fixes #66025», sostituisce #175643 e #121539; releases/latest: v1.1.1 del 24/12/2026 20:49:16 UTC; releases: canary.20261227T064431Z-v1.1.1 pubblicata il 27/12 alle 07:22:30 UTC; compare/v1.1.1...main: ahead_by 706; commits dal 26/12: 4d3abd9f «retire micro-compaction» (committer 27/12 02:07 UTC, author 26/12 17:56 UTC), e9b51468, 9c4d4dc2, 9365f4c0, d91cdc4e, 36af7f69, 6f76db67 e 03425d76 su Nous; cinque commit desktop con committer date 27/12 08:24 UTC e author date 26/12: 78a4b012, 0fe59f4b, b24fe82e, 4a956df7, 4defa419) · Pagina della pull request #176405 su github.com (descrizione «In plain words», esempio dei fusi orari, «nessuna nuova impostazione», effetto sul prompt cache, scansione di sicurezza delle voci).*
