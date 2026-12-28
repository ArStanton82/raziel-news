---
title: "Hermes 1.1.2: 343 PRs in one patch and the card that offers to repeat the job"
date: 2026-12-28
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "release", "desktop", "cron", "voice"]
summary: "Hermes Agent 1.1.2 gathers 343 closed PRs into a single release for every channel; the only new feature is a card offering to repeat a task as a scheduled job."
url: "/en/2026/12/hermes-1-1-2-343-prs-in-one-patch/"
---

Hermes Agent 1.1.2 was published on 28 December at 02:40 UTC and brings to the stable channels the work of an entire window: 343 pull requests merged, 1,128 non-merge commits across 2,583 files, 169 issues closed. The release body lists 27 December as the «Release Date», but the tag is from the following morning: the publication date stands.

## A patch that is a small change of season
The label is «patch release», but the numbers tell of a substantial accumulation: +144,361 and −38,416 lines in a single pass across macOS, Windows, Linux, Microsoft Store, CLI, Docker and Hermes Cloud. The release says it explicitly: the curated notes for this window will ship with v1.2.0. Whoever updates today gets the changes without the narrative that goes with them.

## The only new feature: repeat, don't save
The only novelty planned is a card that, after a task worth repeating, offers to run it as a scheduled job. It is an experiment on a minimal slice of the installed base: only new installations that share usage metrics, and only half of those see the proposal. Nothing is saved without consent, a chat gets at most one invitation, the next message closes the card (PR #176049, #176381, #176407). The window also takes in file version history in Desktop with preview, diff and restore, group chats across machines without configuration, saved SSH machines on Windows, a review dialog for pending memory changes and an opt-in fallback when hitting the limit of a Nous plan.

## What the release does not say entirely
At the end of the notes there are three warnings of failed tests, «auto-waived» — that is, accepted at publication: Desktop core E2E on Linux (9/10), Windows install + update E2E and Install and update E2E. These are the details a release page does not put in the shop window and that are worth reading. There is also a known defect awaiting a fix: in the browser version, a chat from another machine opened in a separate window reconnects to the Hermes that served it (#177635). And after the tag the main branch already leads by 775 commits: among them, #122327 — merged at 03:04 UTC on 28 December — moves default TTS to Gemini 3.8 Flash TTS ahead of the shutdown of gemini-2.5-flash-preview-tts scheduled for 30 January 2027. It is on main, not inside 1.1.2.

## The surroundings: the wake word is not new
These days the idea circulates that «Hey Hermes» has just arrived. The documentation says otherwise: the wake word exists, is off by default, detection happens on the device and it is enabled with /wake on or with the ear icon in the composer. The post that revived it is a spotlight on a feature already written, not an announcement.

Yesterday's release tells the Nous method well: tight releases for the numbers, narrative postponed. Hermes users know it; those watching from outside have to read the commit log to understand what has arrived.
---
*Verified sources: release GitHub NousResearch/hermes-agent v1.1.2 (pubblicata 28/12/2026 02:40 UTC) e API GitHub (releases, compare v1.1.2...main, pulls/122327; consultati 28/12/2026); documentazione Hermes, pagina Wake Word (hermesagent.com/docs, consultata 28/12/2026).*
