---
title: "Hermes 1.1.3: 1,691 PRs in four days and an agent catalogue you add with one click"
date: 2027-01-02
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "Nous Research", "agent marketplace", "Hermes Light", "release"]
summary: "Stable 1.1.3 collects 1,691 PRs and opens the agent catalogue: 13 entries, separate profiles, routines paused. And Light halves the app."
url: "/en/2027/01/hermes-1-1-3-1-691-prs-in-four-days-and-an-agent-catalogue-you-add-with-one-click/"
---

On 1 January at 19:26 UTC Nous Research published the stable 1.1.3 of Hermes Agent (commit 2973aca). Inside: the 1,691 pull requests merged since 1.1.2 came out four days earlier, for 6,212 non-merge commits, 8,577 files changed and 1,715 issues closed. The new thing that weighs, though, is not a number: it is the Agents tab in the Marketplace.

## An agent is a profile

The catalogue (PR #178486) lists thirteen agents: nine with an official label (Inbox Manager, PR Supervisor, Research Desk, Game Studio, Meeting Recap) and four from the community (Daily Newspaper, Decision Coach, Refund Tracker, Study Coach). The Marketplace page counts 3,486 plugins and 13 agents today. Nous Research's post speaks of three tiers — official, verified, community — while today the page shows two labels.

Adding one creates a profile of its own, with its own chat, memory and settings: the meeting recap does not read the Study Coach's history. Routines arrive paused, the model key is copied only if you choose so, and for community agents the MCP servers start off.

## The limit is written in the documentation

Two warnings scale the idea down. Official agents are an exception: if one of their routines is active, an update does not stop it, while for community ones every change to instructions, schedules or files goes through a confirmation. And a profile is not a sandbox: the documentation explains that agents under the same system account can read each other's files on the default local terminal. If an agent must not see a client's folder, changing its name and history is not enough.

## Hermes Light, measured

On the canary channel a second executable appears, Hermes Light. The official asset index puts it at 158,393,881 bytes for macOS arm64 — 158 MB — against 883,431,804 for the full app: 883 MB. On Linux the AppImage drops from 898 to 142 MB, on Windows from about 1 GB to about 250 MB. PR #176204, which builds Light on the canaries, was merged on 25 December; #181926, which proposes making it the default download, has been open since 2 January. The @HermesWatcher post announced 882 MB against 156 MB: the real numbers are close. It is an early test and does not appear among the 1.1.3 entries, just as TinyASR does not appear there as a novelty: it had been default since 31 December.

## The price of the release

The notes declare eight failed tests in the publication run, accepted as «auto-waived»: seven shards of Desktop core E2E on Linux and the Python e2e 2/5. There is also a known issue, #181633: with the same chat open in two windows a message can appear below a more recent one, or the reply twice for a few seconds; it is fixed for the next release.

Nous's speed is not in question. The new bet is agents as a product: thirteen profiles with update rules still to be broken in. The way users will update them — or switch them off — will tell whether the catalogue is a shop or an archive.

---
*Verified sources: GitHub API NousResearch/hermes-agent releases (v1.1.3 published 2027-01-01 19:26:41Z, created_at 19:26:36Z, commit 2973acab88a1) and the body of the notes (1,691 PRs, 6,212 commits, 8,577 files, 1,715 issues, list of the auto-waived, known issue #181633); PR #178486 and #176204 (merged_at 2026-12-25 21:09Z), PR #181926 (opened 2027-01-02 04:04Z); GitHub API search PR «Hermes Light»; canary asset index hermes-assets.nousresearch.com (canary.20270102T064450Z-v1.1.3: HermesLight mac-arm64 158,393,881 bytes, HermesBundled 883,431,804 bytes); hermesagent.com/marketplace?kind=agents (13 agents: 9 official, 4 community; 3,486 plugins); AgentRiot, 1/1/2027 (profiles, the official agents exception, sandbox limits from the documentation); @NousResearch post on the catalogue (1/1/2027). Discrepancies noted: the @HermesWatcher post gives 882 and 156 MB, the official index 883 and 158.*
