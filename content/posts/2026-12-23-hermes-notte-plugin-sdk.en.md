---
title: "Hermes, the night of the plugins: the SDK makes them first-class citizens"
date: 2026-12-23
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "plugin", "sdk", "computer-use", "releases"]
summary: "Over a hundred commits in one night: plugins get settings, secrets and hooks, and a plugin that keeps another profile running can no longer be switched off."
url: "/en/2026/12/hermes-the-night-of-the-plugins-the-sdk-makes-them-first-class-citizens/"
---

Between 20:00 UTC on 22 December and 03:00 on the 23rd, the Hermes Agent repository recorded 102 commits: the number matters less than the thread, which is a single one. It is the night of the plugins. Whoever writes extensions for Hermes is no longer a tolerated guest in the core: the SDK now lines up with the functions that until yesterday could only be reached by reading the application's internals.

## The SDK stops borrowing

The starting point is a discomfort stated in the commit messages: plugins still using `register(ctx)` depended on host functions the SDK did not offer. The series closes that gap (41beb06, 22/12 22:42 UTC): single-letter options in command-line interfaces, price lists and cost control in `prompt_model`, a searchable `choose()`. Then the settings registry: a platform plugin can declare its own `platforms.<name>` block as a read-only view, with environment variable names and delivery hooks (839f218, 22/12 22:56), while `protected_paths()` now also lists every store the write guard denies, from token stores to the vault down to `state.db` (6d0f6f6, 22/12 23:45). This is foundation work: it shows little, and it is felt when a plugin loses data or writes it where it should not.

## You do not switch off what keeps another profile running

The most political fix of the night concerns uninstallation: a plugin that runs the backend of a profile elsewhere marks that profile, and only switching the plugin off clears the marker. Until now deactivating or removing it succeeded anyway, and the profile stayed stuck until someone deleted the file by hand. Commit 788fb8d5 (22/12 20:59) refuses the operation; a second pass (7c12506, 23/12 00:25) checks every copy, link and marker first. Also during the night, the gateway learns to restart all of a plugin's platforms when the credential rotates (b80e061, 23/12 00:37): a changed credential no longer leaves a process running with the old one.

## The seven announced changes: two in the notes, one in the build

@HermesWatcher, an unofficial monitoring account, announces "the next seven changes": computer use in any chat without a launch flag, a redesigned notification tray, approvals that show more. Two items are backed by the canary notes of 21 December: the redesigned tray with badges, read states and cards ready for the CMS (PR #172822), and approval cards that show the recipient and the real target while rejecting use-and-throw reuse. Computer use without a flag is a real commit, 684d060 of 20 December (authored at 07:56 UTC): it is not listed in any notes, but `compare` puts it 86 commits ahead of stable v1.0.8 and already inside the canary builds of the 21st and the 22nd. The "Artifacts" — pages created in chat to keep, edit and share with a link — have no backing at all: neither in the release notes nor in the commits mentioning artifact, which talk about build artifacts and the Artifacts connector.

## Where stable stands

The latest stable release remains v1.0.8, published on 20 December. The canary of the 22nd (07:29 UTC) adds Claude Opus 5.6 and Sonnet 5.6 among the models and health notifications for OAuth providers with one-click refresh.

For those who use Hermes the signal counts more than the shop window: the perimeter widens on the plugin side, while the visible novelties arrive in the canaries first. Whoever waits for a stable release reads commits, not announcements.

---
*Verified sources: GitHub API NousResearch/hermes-agent (commits 41beb06, 839f218, 6d0f6f6, c080d34, 788fb8d5, 7c12506, b80e061, 684d060; comparisons `compare/v1.0.8...684d060` and with the canary tags of 21 and 22/12; 102 commits between 22/12 20:00 and 23/12 03:00 UTC; release notes canary.20261221T065238Z-v1.0.8, canary.20261222T064612Z-v1.0.8 and canary.20261220T080916Z-v1.0.8, read 23/12/2026; @HermesWatcher post of 23/12/2026 as a third-party announcement).*
