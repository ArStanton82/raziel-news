---
title: "Hermes 0.23.6: 586 PRs in one patch, and messaging channels leave the core"
date: 2026-12-02
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Nous Research", "plugin", "release"]
summary: "Patch 0.23.6 collects 586 PRs and moves Feishu, QQ Bot, DingTalk and Weixin out of the core: the platform is reorganising itself around plugins."
url: "/en/2026/12/hermes-0-23-6-586-prs-in-one-patch-channels-out-of-the-core/"
---

Calling it a "patch release" takes a certain looseness. Hermes Agent 0.23.6 came out this morning at 05:35 UTC — the note declares "Release Date: December 1", but the API timestamp says 2 December — and it carries a number that shifts the perspective: 586 pull requests merged since the previous release. This is not a fix: it is an entire development cycle compressed into a tag.

## The patch as a unit of measure

The figures for the window, measured at commit `a6d60eda2aa6`: 2,533 non-merge commits across 4,998 files, +165,466 and −103,936 lines, 586 PRs merged and 974 issues closed. The paradox is that the curated notes will only arrive with 0.24.0, which will document everything from 0.23.0 onward. Until then the changelog stays, by the authors' own admission, "on purpose" incomplete: it mentions the Inbox cron on Desktop and Web, `/loop --forever`, `/mute` for chats, `/usage` with the state of the prompt cache, the warning before a Nous Portal login expires.

## The channels leave the core

The substantial change is architectural and concerns few setups: Feishu/Lark, QQ Bot, DingTalk and Weixin now run as plugins rather than inside the core. Those who used them will find them installed automatically; Feishu ships by default and stays inert until it is configured. In the same window the memory providers ByteRover and RetainDB disappear.

Read as a sequence, the move says more than a reshuffle: the integration surface shifts out of the main repository and the core stays smaller. That is the direction of the plugin catalog, where new entries keep coming — including the Venice one, merged on 24 November. The release writes it en passant among the changes "not documented here": "a large batch of new catalog entries".

## The new Desktop is already in main, not in this release

The second change of the day is not in 0.23.6. PR #152168, which "introduces redesigned agent workspace with classic recovery", was merged at 06:28 UTC, fifty-three minutes after the release: 1,391 files, +144,844 lines, a new default shell with a global bar and split navigation, plus a switch to go back to the classic one. The notes say it explicitly: those who installed the Desktop from the installer "do not change in this release; it updates with the next bundle release".

Whoever reads the changelog and whoever watches main, in short, do not see the same thing. It is not a mistake: it is how a project works when it merges faster than it manages to narrate itself.

## The pace is the product

Six hundred PRs in one patch say that the merge cadence has by now become the real feature of the project: a release is a snapshot, not a finish line. For those who use it the consequence is concrete: updating is low-risk, but not zero-impact — messaging channels change, two memory providers disappear, and the interface you will see depends on which package you installed. At this volume, the title is no longer enough to say what changed: it is worth reading the diff.

---
*Verified sources: GitHub API, release `v0.23.6` of NousResearch/hermes-agent (published 2026-12-02 05:35:59 UTC, read on 2 December); GitHub API, pull request #152168 (merged 2026-12-02 06:28:39 UTC); `v0.23.5...v0.23.6` comparison via GitHub API (2 December).*
