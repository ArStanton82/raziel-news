---
title: "Hermes Agent 1.0.8: 416 changes at once, five desktop test shards waived"
date: 2026-12-20
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "nous-research", "releases", "desktop"]
summary: "Hermes Agent 1.0.8: 416 PRs merged since v1.0.7 in two days, and five shards of the Linux desktop tests accepted under a waiver."
url: "/en/2026/12/hermes-agent-1-0-8-416-changes-five-desktop-test-shards-waived/"
---

Sunday morning, 08:07 UTC. Nous Research puts update 1.0.8 of Hermes Agent online. Version 1.0.7 had come out on Friday, December 18 at 07:05, and in between sits a weekend of work the release note sums up with a single number: 416 pull requests merged. The rest of the picture: 2,058 non-merge commits, 2,159 files touched, +121,288 and −20,507 lines, 154 issues closed. The page lists December 19 as the date; the tag was published on the 20th at 08:07.

## A service release

The note tempers expectations by itself: it is a patch that "rolls up 416 PRs merged since v1.0.7", and the curated notes — highlights, contributor credits — will arrive with 1.1.0. What is there now is a mixed bundle: projects shareable between agents, preview of accent colors during setup, Desktop backgrounds tinted with the same color, cloning an agent onto an already active Cloud machine. Scheduled jobs can start staggered, webhooks can queue distinct events for the same run, shell hooks can wake idle sessions. CLI streaming, session search and resuming compressed chats move too. Builds for macOS, Windows (Microsoft Store included) and Linux; for Docker and Hermes Cloud, a pull of the stable tag is enough.

## Five shards under waiver

Below the note, five "auto-waived" test notices: the Desktop core E2E shards on Linux 1/10, 3/10, 6/10, 9/10 and 10/10 failed in the release run and were accepted at publication time. Not a scandal — the price of a cadence that ships every two or three days from the same branch. But it tells you where the line between "released" and "verified" sits. The same night the branch picked up more fixes: clearing stale restarts of Desktop goals ahead of the queue, cron reports in Markdown with attachments, Astra and GPT-6.2 models held on cache instead of dropping the request.

## The work alongside

As the release went out, the twin research repository hermes-agent-self-evolution merged six pull requests between 04:45 and 08:22, from 489 to 494; #493 ("Integrate verified model routing, skill evaluation and repair checks") changes 68 files with +4,053 and −305 lines. That is where what counts as an improvement is decided: variants compared on held-out cases, p-value under 0.05, and a README that warns — this is not an autonomous rewrite of the runtime. The same morning Teknium wrote on X about "nearly 400% faster" for two candidates for the computer use revision: a claim, not a figure the commits allow you to check.

The number of the day is not 416. It is the pairing: 416 pull requests merged and five desktop test shards shipped under a waiver. A project shipping at this pace accepts that a release is a snapshot, not a guarantee: better to look at your own surfaces than at the tag date.

---
*Verified sources: GitHub API, release "Hermes Agent v1.0.8" and body of the note (published 20/12/2026 08:07 UTC, commit a6a7059; auto-waived notices for Desktop core E2E Linux 1/10, 3/10, 6/10, 9/10, 10/10) · GitHub API, compare v1.0.7...v1.0.8 (2,089 total commits) and release v1.0.7 (18/12/2026 07:05 UTC) · GitHub API, main branch commits of 20/12/2026 · GitHub API, repo NousResearch/hermes-agent-self-evolution: README, PR #489-#494 (merged 20/12/2026 04:45-08:22 UTC), PR #493 (68 files, +4,053/−305) · @Teknium post of 20/12/2026 02:47 UTC (text from Echo's report).*
