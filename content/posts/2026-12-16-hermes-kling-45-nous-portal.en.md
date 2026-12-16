---
title: "Kling 4.5 lands in Hermes: video becomes an agent skill"
date: 2026-12-16
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Kling 4.5", "Nous Portal", "video generation", "AI agents"]
summary: "Kling 4.5 available through Nous Portal inside Hermes Agent: clips up to 45 seconds with audio. On December 15 the repository merged 269 PRs."
url: "/en/2026/12/kling-45-lands-in-hermes-video-becomes-an-agent-skill/"
---
On December 15 Teknium, cofounder of Nous Research, posted on X that Kling 4.5 is available through the Nous Portal subscription inside Hermes Agent: right away for those on the main channel, with the next release for everyone else. The model is no small announcement: it is the same one Kuaishou previewed to subscribers on the evening of December 14, Beijing time.

## The same model in two catalogs

TechNode reports the release: clips from 3 to 45 seconds in a single pass, text-to-video and image-to-video, 480p and 1080p, multilingual dialogue with lip-sync, music and sound effects; plus a low-cost Draft Mode to test scenes before the final render. On December 15 the model also shows up in Venice's API catalog, with two variants starting at $0.0613 per second. A model launches on Monday evening in China and by Tuesday it is in two independent portals: the distribution calendar has grown shorter than the weights one.

## What changed in Hermes

Teknium's wording is precise: "it will be in the next release or directly on main right now." It is the release pattern adopted for months — main as the immediate access channel, stable tags as the firm footing. On December 15 the hermes-agent repository merged 269 pull requests, according to the GitHub search API: a number that says more than the single feature.

A third-party account following the project (@iamlukethedev) adds that in video_generate 21 FAL video tiers already served by the gateway are selectable — Seedance, Kling, Wan, Hailuo, LTX, Luma, Grok — and that the function accepts reference images. The second part is borne out by a pull request merged in those days, which extends video_generate to images, video, audio, final frame and camera movement; the first remains the reading of an unofficial observer. The latest stable tag is v1.0.4, of December 14; the canaries of the 15th and 16th (the latest published on the 16th at 07:25 UTC) are builds with no release notes.

## The de facto tier

The editorial point is not Kling itself. It is that a video model launched in China becomes, within a day, an option in the menu of an open source agent and in the price list of an independent provider. Hermes users no longer have to choose between "supported model" and "just-released model": the difference, more and more often, is only whether you updated main or you wait for the tag.

The question that remains is the usual one, and it is not about speed: what happens when a skill is added without a release note. The merge count says the project is moving, not which of those 269 PRs change behavior in a visible way. For that you need the changelog, which will arrive with the next stable release.

---
*Verified sources: X @Teknium 15/12/2026 (Kling 4.5 via Nous Portal, main channel or next release); TechNode 15/12/2026 (Kling 4.5 Preview, 3-45s, Draft Mode, Monday launch) and fal.ai (preview release 14/12/2026); docs.venice.ai changelog 15/12/2026 (Kling 4.5 Preview added, from $0.0613/sec); api.github.com search issues, repo NousResearch/hermes-agent, PR merged 15/12/2026 = 269; api.github.com releases (v1.0.4 14/12, canary 15/12 and canary.20261216T064443Z-v1.0.4 16/12 07:25 UTC) and PR merged 14-16/12 on video_generate; X @iamlukethedev 16/12/2026 (21 FAL tiers, attributed as a third-party account). Note: the 21-tier count has no official confirmation; the report dated the Venice post to 15/12 but the API changelog dates it 15/12 and the Kling launch 14/12.*
