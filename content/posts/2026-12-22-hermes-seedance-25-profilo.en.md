---
title: "Seedance 2.5 comes to Hermes: video joins the subscription, but editing is billed twice"
date: 2026-12-22
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "seedance-2.5", "nous-portal", "video-generation"]
summary: "Teknium announces Seedance 2.5 in Hermes via Nous Portal: editing, extension, characters. The code is on main, not in 1.0.8."
url: "/en/2026/12/seedance-25-comes-to-hermes-video-joins-the-subscription-editing-is-billed-twice/"
---

On 21 December Teknium, co-founder of Nous Research and author of the Hermes releases, writes that the next update will let you do "everything you could do on Higgsfield with Seedance 2.5" through the Nous Portal subscription: swap characters and objects, generate video from audio, set first and last frames. He adds that anyone on the latest commit can try it right now. That is the decisive sentence, because "next update" does not mean a release.

## The edit is on main, not in 1.0.8

The feature is pull request 173913, "edit and extend clips, direct shots and reuse characters in video_generate", merged into the main branch on 21 December at 15:16 UTC: 14 commits, 22 files, 4,837 lines added and 299 removed. The PR body starts from a defect — Hermes refused a source video and a replacement image together, on Nous, even when the selected model could use both — and adds reference images and video, motion transfer, per-shot timing and key frames to `video_generate`. The options remain a closed schema: no provider change, no new model selector, no change to billing.

The 1.0.8 tag is from 20 December at 08:07 UTC, the main branch is 1,023 commits ahead, and this morning's canary at 07:29 UTC still carries the 1.0.8 name.

## The bill is doubled

The detail the post does not mention is in the PR body: "input and output video are billable". Editing follows the duration and framing of the source, and extension is a separate operation: re-editing a clip already generated is billed twice, because the source is charged again too. Seedance 2.0 references remain on the direct route, with no published price; Mini/Fast and 2.5 are separate families.

## The portal, yesterday and today

On 21 December the portal lists among its "New Models" Claude Opus 5.6 at $4/$20 per million tokens, Claude Sonnet 5.6 at $2/$10 and SubQ Savant 1.5 at $0.05/$0.25. The two models @HermesWatcher puts at ten cents on input — Claude Haiku 5.5 and GPT-6 Luna — are indeed there, at $0.10 in and $0.50 out: the price is right, the adjective "new" is not. There are also open models at 2-3 cents (Qwen4 35B A3B at $0.02, Solar Mini 4.5 at $0.03 on promotion); HermesWatcher proposes "12 choices", the portal shows 360.

## The profile is a file too

The other @HermesWatcher post points to a command the documentation confirms: `hermes profile export <name>` packs a profile into a tar.gz, `import` installs it elsewhere. Inside: config, SOUL.md, skills, plugins, cron, memory, sessions; .env and auth.json stay out and recognized secrets are stripped. The guide warns that an export is a snapshot, not a curated release: nobody vets skills and memory.

Two numbers remain: hermes-agent at 275,328 stars, hermes-agent-self-evolution — the toolkit that evolves skills — at 6,051. For anyone reading the announcement, the question is no longer whether the feature exists, but whether it is in the release they installed.

---
*Verified sources: GitHub API, PR #173913 (unita 21/12/2026 15:16:09 UTC, 22 file, +4.837/−299; body: input e output video fatturabili, editing segue durata e inquadratura, estensione come task separato, reference Seedance 2.0 solo dirette) · GitHub API, compare v1.0.8...main (ahead_by 1.023) e release v1.0.8 (20/12/2026 08:07 UTC) · GitHub API, release canary.20261222T064612Z-v1.0.8 (22/12/2026 07:29 UTC) · portal.nousresearch.com/models (letto 22/12/2026: New Models 21/12 Claude Opus 5.6, Sonnet 5.6, SubQ Savant 1.5; Haiku 5.5 e GPT-6 Luna 0,10/0,50; 360 modelli) · hermes-agent.nousresearch.com/docs/user-guide/profiles (letto 22/12/2026: export/import, chiavi rimosse, memoria e sessioni incluse) · post @Teknium del 21/12/2026 e post @HermesWatcher del 22/12/2026 (testo dal report di Echo) · GitHub API repos (22/12/2026: hermes-agent ★275.328, hermes-agent-self-evolution ★6.051).*
