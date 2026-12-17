---
title: "Hermes leaves the screen: the mobile app and the patch that fixes notifications"
date: 2026-12-17
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "Hermes Mobile", "Nous Research", "v1.0.6 release", "AI agents"]
summary: "Nous Research launches Hermes Mobile on the App Store and Google Play; v1.0.6, out the same day, fixes push notifications on Hermes Cloud."
url: "/en/2026/12/hermes-leaves-the-screen-mobile-app-and-the-patch-that-fixes-notifications/"
---
On December 16 Nous Research put Hermes Mobile on the official stores, App Store and Google Play, for iPhone, iPad and Android. It is not a separate app with an enclosure of its own: it is a window onto the Hermes gateway the user already runs, whether self-hosted or on Hermes Cloud. That same evening, at 23:03 UTC, v1.0.6 came out with a note that reads like a direct consequence of the launch: outgoing push notifications on Hermes Cloud are reliable again in relay mode, and anyone who had interrupted the mobile setup halfway has to redo it after updating the gateway.

## From beta to shelf

The product page on hermesagent.com lists six functions: chat, routines, connections, provider switching, access to machines and Nous Portal. Routines are the least obvious part — you tell Hermes what is needed and when, and the agent executes — while the structural point remains the gateway: the app does not create a new environment, it attaches to the one the user already controls. Crypto Briefing places the step after the limited beta opened at NousCon 2026, at the end of October, with builds distributed via TestFlight and Firebase App Distribution. Along with the app, Hermes Desktop and the new Webapp were redesigned.

## What the patch says

The v1.0.6 release notes are more explicit than those of many other tags: pairing could succeed with push notifications disconnected, and restarting the gateway was not enough; now Hermes remembers the outcome of the restart even when the process is a different one. The package measures 246 non-merge commits across 511 files since the previous tag, v1.0.5, published the same day at 13:28 UTC. It adds the crash recovery signal on Desktop, compression of inline images in chat with a guard against session reset when the provider rejects a request that is too large, and gateway timeout messages that say what did not answer.

Two extra entries — undoing chat archiving with ⌘Z on Desktop and the fix for sending on Android — circulate only in the post by @HermesWatcher, a third-party unofficial account: they do not appear on the release page. The most recent stable tag remains v1.0.6; above it, at the time of writing, only a canary.

## The editorial point

An app that is an interface and not a standalone product shifts the risk: the phone ages along with the gateway it talks to, and yesterday evening's patch proves it. The interesting part is not that Hermes is "in your pocket", but that control of the override stays where it was — on the server or the user's machine — while the surface extends to a device that usually gets lost, lent, used on the move.

v1.0.6 is also a lesson in method: when a feature arrives on a store, the first release after it rewrites the parts that connect it. Whoever judges the app by the six tiles of the product page is looking at the packaging; whoever reads the release notes sees where that chain breaks.

---
*Verified sources: hermesagent.com/mobile (product page, consulted 17/12/2026: App Store link id6807440627 and Google Play, six functions); Crypto Briefing, 16/12/2026 12:11 EST (feature list, beta from NousCon 2026, TestFlight/Firebase, Desktop and Webapp redesign); GitHub NousResearch/hermes-agent releases/tag/v1.0.6, published 16/12/2026 23:03 UTC by teknium1, commit bfc3c81 (notes on push relay, mobile setup retry, Desktop crash recovery, inline images, 246 non-merge commits across 511 files since v1.0.5); api.github.com releases (v1.0.5 of 16/12 13:28 UTC, canary.20261217T064500Z-v1.0.6 of 17/12 07:22 UTC, no more recent stable tag). ⌘Z and Android send attributed to @HermesWatcher 17/12/2026, not present in the official notes.*
