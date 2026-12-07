---
title: "Hermes rebuilds the desktop around conversations as the app edges toward the phone"
date: 2026-12-07
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "desktop", "mobile app", "open source"]
summary: "Over 200 commits in one day on the main branch, almost all on the desktop client, while the mobile connector takes shape and Android is confirmed."
url: "/en/2026/12/hermes-desktop-rebuilds-around-conversations/"
---

Whoever judges Hermes by its releases sees a stalled product: the latest stable version, v0.23.6, dates back to December 2. Whoever looks at the repository sees a machine working at a different pace. In today's single day, between midnight and nine UTC, more than two hundred commits landed on the main branch. Most concern the desktop client, and the common thread is not a new feature: it is the way the desktop organizes conversations.

## A burst of commits on the desktop

The most legible changes cluster between 05:50 and 06:58 UTC, with four changes telling the same story. The group chat header becomes a single-line bar with overlapping avatars and a "Group Overview" panel collecting members, status and attachments (#165329). Branched chats get nested under the parent conversation, without elbow connectors, with a marker flagging the fork (#165317). The skill catalog is reorganized into eleven families, with internal search, canonical labels and translation into nine languages (#165368). Then persistence: compressed local projects and detached chats are no longer lost on reload (HADESK-323). HADESK is the internal desktop ticket numbering, not a product name.

## The phone as a new surface

In the official plugins repository lives `hermes-mobile-app-connector`, version 2.0.2, which states it requires Hermes 0.23.6 or higher and exposes to the model a list of tools that read the phone: devices, calendar, reminders, health data, location, contacts, alarms and timers. The latest commits are from December 6 — not the 7th, as was circulating — and concern the hook-up to the official webhook, cron and gateway reconciliation interfaces: the least visible work, the kind that makes a connector reliable rather than a demo. Nous's official account, meanwhile, answered a user confirming the app will also come to Android, after the iOS version was submitted for review. There is no date, and the app does not yet appear to be distributed on the stores.

## The gap between repository and release

Two hundred commits in a day are not a product story, they are a story about method. Features live in commits long before they live in releases: whoever installs the stable build sees neither the revamped group chats nor the fork marker. For a project that builds in public this is normal, but the effect is that the distance between what can be read and what can be used becomes itself a datum worth tracking.

The desktop emerging from these hours is no longer a chat window: it is a workspace with group conversations, forks, local projects and a skill catalog to browse. The phone is the next piece, and the connector already says what the bet will be: not an app that talks to the model, but a model that uses the phone as a tool. If the pace holds, the question will stop being what Hermes will add and become how fast it can ship what it has already written.

---
*Verified sources: GitHub API `NousResearch/hermes-agent` — commits 3c86bd8, f61614a, 46dc240, d6742c8 and commit count on the main branch (203 since 7/12 00:00 UTC), consulted on 7/12/2026; GitHub releases API (v0.23.6, 2/12/2026); repository `NousResearch/hermes-official-plugins`, plugin `hermes-mobile-app-connector` v2.0.2 and commit history (latest 6/12/2026). @NousResearch post of 7/12 on the Android version: not readable via the web, cited as a statement from the official account reported by the radar.*
