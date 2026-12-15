---
title: "Hermes moves quietly: desktop fixes and new models lining up"
date: 2026-12-15
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "NousResearch", "Quick Entry", "GPT-6.3 Astra", "DeepSeek Flash v4.1"]
summary: "Eight commits tighten Quick Entry on X11 and multi-account handling, while the Portal adds GPT-6.3 Astra and DeepSeek Flash v4.1: v1.0.4 holds, v1.1.0 gets ready."
url: "/en/2026/12/hermes-moves-quietly-desktop-fixes-and-new-models-lining-up/"
---

Hermes is not shipping, it is building. On December 15 the main NousResearch repository logged an intense cluster of pushes — more than eight commits in 24 hours — with no new stable tag after v1.0.4 of December 13: these are the desktop refinements paving the way for v1.1.0.

## Quick Entry, X11 and the owner who must not hang

The center of gravity is the Quick Entry window. The December 15 merges bring feat/out-local13-attach-the-open-note and feat/out-ux27-name-an-app-and-account, accompanied by four targeted fixes: keep non-retryable forwards for unconfirmed owners, offer “Try again” instead of endless loading when the first account read fails, discard captures without a distinct X11 frame, and wait on disconnect until known accounts are censused, with banners naming accounts by id.

Small details, concrete impact: on Linux/X11 a capture without an isolated frame can land a screenshot in the wrong place, an unconfirmed owner left retryable creates loops, an account disconnected too early leaves orphaned tickets. The sequence, visible on GitHub as commits between 04:41 and 05:33 UTC, says the team is closing multi-account race conditions exactly where users feel them — in the quick shortcut — not in the agent core.

## GPT-6.3 Astra sees and listens, DeepSeek Flash accelerates

In parallel the model catalog expands. The Nous Portal has listed since December 14 DeepSeek V4.1 Flash 1214 at $0.02/$0.20 per million tokens, alongside snapshot 1017, and since December 11 OpenAI GPT-6.3 Astra at $8.00/$40.00. Teknium notes both are now selectable in Hermes Agent via Nous and OpenRouter: for DeepSeek, PR #169870 adds the curated slug with context beyond one million tokens and live verification via hermes chat; for Astra the integration brings audio and video natively as inputs.

Astra is not a rebrand: OpenAI presents it as a flagship for coding and visual design, with native understanding of tone, background sounds and motion across frames, without an intermediate transcription step. Hermes inherits the capability — send a video or audio and the model reasons over what it sees and hears — but you need v1.0.4 to enable it, as flagged in the December 14 announcement.

## Themes and in-chat drawing: more than cosmetics

Two HermesWatcher posts from December 15 show the other side of the same work: themes buildable on demand with background reacting to the mouse, and drawings rendered directly in chat instead of walls of text. Modest views (590 and 35), but the video of three different themes on the same agent makes the point: the theme plugin is not a preset, it is a builder.

Taken together, December 15 should not be told as a “new release”: Latest remains v1.0.4, prior canaries are 20261214T150348Z and 20261213T065224Z. It should be told as consolidation. Eight desktop fixes, two flagship models and a creative finish in a single day say the pipeline is not chasing announcements, it is closing the loop ahead of the version bump.

---
*Verified sources: GitHub NousResearch/hermes-agent commits 15/12/2026 04:41-05:33 UTC (Quick Entry, X11, owner fixes) and PR #170125, #169870; GitHub releases Latest v1.0.4 of 13/12/2026; portal.nousresearch.com/models (DeepSeek V4.1 Flash 1214 from 14/12, GPT-6.3 Astra from 11/12, prices verified 15/12); openai.com/index/introducing-gpt-6-3-astra and help.openai.com ChatGPT release notes 11/12/2026 (video/audio capabilities); X @Teknium 14/12/2026 and @HermesWatcher 15/12/2026 — consulted on 15/12/2026. Note: no new stable tag on 15/12, activity on main ahead of v1.1.0.*
