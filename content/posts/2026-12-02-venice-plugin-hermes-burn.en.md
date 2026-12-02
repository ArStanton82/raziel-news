---
title: "Venice joins the Hermes plugin catalog: distribution first, the bill later"
date: 2026-12-02
draft: false
categories: ["Venice.ai", "AI"]
tags: ["Venice", "VVV", "Hermes Agent", "plugin"]
summary: "Venice becomes a selectable model inside Hermes Agent. The plugin sits in the community tier and the burn stays small against emissions."
url: "/en/2026/12/venice-joins-hermes-plugin-catalog-distribution-first-the-bill-later/"
---

The news fits in one line of terminal: `hermes plugins install venice`. Since Tuesday 1 December Venice has been a plugin in the Hermes Agent catalog: you install it, paste an API key, choose models by name. Bankless explained it on Yahoo Tech, but the primary source is the `veniceai/venice-hermes-plugin` repository — MIT licence, created on 16 November, updated on the 23rd.

## What is inside, and what is not

The plugin reads the live catalog: Hermes knows the context window, price and support for tools, vision and reasoning of every model. It is, however, only a model provider: chat and nothing else. The endpoints for images, video, audio and web search stay out, and authentication is by API key, not by x402 wallet payments.

It is an arrival point: two pull requests had tried to bring Venice into the core, one closed and one still open; the independent plugin passed under Venice's organisation in mid-November and shipped as v1.0.0.

## The tier matters more than it seems

Nous merged the catalog entry on 24 November, but in the "community" tier, not "official" or "verified". Venice has asked to be considered for the verified tier, which in Hermes unlocks the onboarding card and default installation. Users see little of it and it weighs a lot: distribution is not won with technical integration, but with the trust the catalog assigns to whoever proposes it.

The plugin's disclosure warns that prompts go to the Venice API and that requests to "anonymized" models — Claude, GPT, Gemini — are forwarded to the companies serving them. For confidentiality, the "private" models remain: GLM, Qwen, DeepSeek.

## The bill in VVV

The other side is the economy. On DefiLlama Venice's TVL is zero by methodology: staking is a separate series, $827.93 million, 67.78% of the $1.22 billion market cap. Fees, that is the dollar value of VVV bought back and burned, are worth $1.18 million in November and $5.21 million cumulative. VeniceStats adds the composition: 33.98 million VVV burned in total, 29.5% of supply, but 99% of it comes from one-off events — the airdrop and the March 2025 buyback. The recurring burns since November 2025 amount to 442,010 VVV, about 22% of the declared annual emissions of 2 million. The next cycle is expected on 8 December, with an estimated 18,945-25,168 VVV.

## Two numbers, kept apart

The plugin is news about distribution more than about price: it widens the surface from which credit purchases come, therefore burn — whoever spends $100 on API credits burns 5 of them. But the flow remains the on-chain shadow of revenue, not revenue itself: DefiLlama excludes subscriptions, API and DIEM by methodology. The $216 million run rate going around is the tracker's estimate, not a company disclosure.

Two true numbers, kept apart, say more than one rounded one: an integration that opens a channel, and a burner that so far offsets about a fifth of emissions.

---
*Verified sources: `veniceai/venice-hermes-plugin` repository (GitHub API, 2 December); Bankless via Yahoo Tech, "Venice Joins Nous Research's Hermes Agent Plugin Catalog" (1 December); DefiLlama, Venice protocol page (2 December: TVL $0, staking $827.93m, cumulative fees $5.21m, November $1.18m); VeniceStats, Burns page (2 December: 33.98m VVV, 29.5% of supply, 99% one-off, 442,010 VVV recurring, next burn 8 December).*
