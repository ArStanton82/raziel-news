---
title: "Hermes learns from short chats: the two-line correction no longer gets lost"
date: 2027-01-01
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes", "Nous Research", "AI agents", "memory", "skills"]
summary: "Three PRs merged on 31 December teach Hermes to save the lessons of short chats. The test numbers, and the cost that grows."
url: "/en/2027/01/hermes-learns-from-short-chats-the-two-line-correction-no-longer-gets-lost/"
---

There is a paradox in how agents learn: they learn a lot from long conversations and almost nothing from short ones, which are nevertheless the majority. A correction given in two lines — "no, use the other format" — often ends up nowhere, because Hermes rereads chats at fixed intervals and from the short ones it does not get enough material. On 31 December Nous Research merged three pull requests that change the criterion: no longer "how much work went by", but "is there something to learn". PRs #178402, #178969 and #179180 entered `main` between 05:11 and 05:28 UTC, as the GitHub API confirms.

## The mechanism

The new trigger is a signal, not a timer: a file rewritten after an answer, a command that works after failed attempts, a skill loaded and followed by errors. In those cases the review starts; if the chat taught nothing, it does not start at all, and a simple fact can be saved to memory directly from a short exchange. A saved correction expires when the file it corrected is updated. No new setting: `skills.creation_nudge_interval` keeps its meaning.

## The numbers, and their flip side

The PR signs off on a comparison with `main`: 70 simulated users per side, three models, 893 tasks right out of 924 against 723. By model, DeepSeek V4.1 Flash goes from 52/92 to 80/92, Claude Sonnet 5.6 from 34/46 to 45/46, GPT-6.3 Astra from 36/46 to 46/46. These are benchmark numbers, not production ones, and for the last two the sides are four users: the direction of the gain matters more than the size. The cost shifts: Sonnet's reviews go from $0.07 to $0.19 per user and the total grows by 4%, while for DeepSeek the total falls by 2%. Over ten days of real chat on one machine the system runs 49% of the reviews `main` does and rereads 37% of the messages. The known risk is stated openly: a later review can weaken or cancel a rule the user taught.

## This morning's canary

The three changes are not yet in the stable v1.1.2 (28 December): they are in the 31 December canary, published at 07:29 UTC. And today's canary, 1 January (published at 07:21 UTC), is already ahead: it adds on the desktop a native `/mail` page, a `/mail` window for the TUI and a `hermes mail` command line interface to set up a mailbox without a portal, with approvals, held mail and calendar. Plus the ability to see and edit fallback models in the routes dialog.

## Conclusion

The direction is clear: fewer reviews, better chosen. It is the difference between an agent that rereads everything out of habit and one that only looks where it has learned something. It remains to be seen whether the benchmark survives everyday use, and whether the extra cost for the large models will be paid back by that learning.

---
*Verified sources: GitHub API, PR #178402 (merged_at 31/12/2026 05:11 UTC, body with the 30/12 comparison), #178969 (05:19), #179180 (05:28) · Hermes Agent release canary.20261231T064742Z-v1.1.2 (31/12/2026, 07:29 UTC) · release canary.20270101T064715Z-v1.1.2 (1/1/2027, 07:21 UTC) · stable release v1.1.2 (28/12/2026) · note: the @HermesWatcher post of 1/1 presents the three PRs as "coming", but they turn out to be merged already.*
