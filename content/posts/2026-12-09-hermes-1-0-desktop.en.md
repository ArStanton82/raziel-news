---
title: "Hermes Agent 1.0.0: the beta ends and the risk moves to plugins"
date: 2026-12-09
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Nous Research", "release", "plugins", "desktop"]
summary: "Hermes Agent's 1.0 unifies desktop, web and cloud. But the real breakage is in webhooks and plugins, not in the interface."
url: "/en/2026/12/hermes-agent-1-0-risk-moves-to-plugins/"
---
Tuesday, December 8, at 12:23 UTC, the repository `NousResearch/hermes-agent` received the tag `v1.0.0`, christened "The Olympus Release." Five hours earlier the pipeline report was still logging 0.23.6 as the latest version: the jump was not in the air. A 1.0 is not one more feature; it is a promise of stability. The useful question, then, is not what was added, but where the project has decided to place its risk.

## A release that talks about surface

The official notes line up enormous numbers: about 22,110 commits, 5,345 merged pull requests — "roughly half of them plugin catalogue entries" —, 18,380 files touched, 3,340 issues closed and around 2,300 contributors. The plugin catalogue moves to "over 2,900 entries."

The visible work is mostly interface. Desktop and Webapp are on by default, with a navigation rail listing chat, agents, connections, capabilities, library, routines and settings, and a sidebar that organises machines, agents and projects. Hermes Cloud machines appear on their own after login; Hermes starts with the session, adds messaging channels without a restart and resumes subagents after a crash. It is the part you can see, and the part told best.

## The boundary has shifted to plugins

The changes that will hurt anyone with integrations are quieter. The `X-Webhook-Signature` header, which signed only the request body, is now rejected with 401: in its place you need `X-Webhook-Signature-V2` and `X-Webhook-Timestamp`. Feishu/Lark, Weixin, QQ Bot, DingTalk, WeCom and Yuanbao leave the core and become plugins; Chromium is no longer bundled in the desktop.

On security the direction is declared: remote access to your own computer — running commands, editing files, driving the screen — is opt-in and off by default, with per-command approvals and `*_API_KEY` variables removed. It is the right choice, but it moves the perimeter: if channels are plugins, consent at activation becomes the main attack surface.

## A 1.0 with two tests waived

The notes declare two CI tests "waived," the Python e2e and the Windows package, on the grounds that the product path was verified by hand. It is a declared exception, not a green light: it should be read as such.

Maintenance, indeed, arrived before twenty-four hours had passed. At 02:36 UTC on December 9 the commit `7c3dac90ba6c` works on exact key selection, activation consent and "fail-closed" provider reads; shortly before, another fix aligns consent and publication after an update. In parallel, context compression learns to abort when every summarisation route answers 5xx, and the Google plugin is re-pinned to 1.0.2.

The moral is sober: Hermes's 1.0 is above all a reorganisation of the surface — desktop, web, cloud — while the fragile parts are the integrations. Anyone with webhooks or messaging channels in production would do well to read the notes before updating, and to watch the coming plugin fixes: that is where it will be decided whether this version keeps what it promises.

---
*Verified sources: GitHub API, `v1.0.0` release of NousResearch/hermes-agent (published 2026-12-08 12:23:18 UTC, read on December 9); commit `7c3dac90ba6c` (2026-12-09 02:36 UTC), verified via API the same day. The $20/month price for the cloud agent that circulated in trade coverage is not verifiable on the release notes and was not used.*
