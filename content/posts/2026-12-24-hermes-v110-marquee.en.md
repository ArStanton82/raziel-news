---
title: "Hermes 1.1.0 is the Marquee Release: video, more computers and the SDK in beta"
date: 2026-12-24
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "releases", "plugin", "computer-use", "video"]
summary: "The v1.1.0 tag landed on 23 December: steerable video, one agent across several machines and the Python plugin SDK in beta. But it is also a documentation exercise."
url: "/en/2026/12/hermes-1-1-0-is-the-marquee-release-video-more-computers-and-the-sdk-in-beta/"
---

The v1.1.0 tag of Hermes Agent was published on GitHub on 23 December at 20:36 UTC: Marquee Release. On the page, the count that goes with the release says more than the showcase: from v1.0.0 to today about 9,880 commits, about 2,250 pull requests merged, 12,850 files touched, 810 issues closed and over 850 contributors. 1.1 does not invent a new product: it lines up and documents the 1.0.1–1.0.8 series.

## The video you can direct

The headline feature is video. You start from images of a person, an object or a place and ask for a clip that contains them; you can also edit existing footage, swapping a subject, changing the style or extending the ending. The FAL selector goes from 21 to 49 models — among the new names Seedance 2.6, Muse Video 2, Kling 4.5 Preview and HappyWan — and changes the kind of material that can be attached: 21 models accept reference images, 16 clips, 13 audio, with storyboards of up to six shots. The pipeline requires your own FAL key; according to AlphaSignal, alternatively, a paid Nous subscription.

## One agent, every computer

The second thread touches a practical problem more than a spectacular one: until now an agent lived where you installed it. With `hermes machines add devbox user@host` you save an SSH machine under a name, and from that same chat the agent can run commands and edit files. When a remote or Hermes Cloud agent reaches toward the computer you are sitting at, an approval card appears: nothing goes without consent. The same release also brings project sharing between agents on the same machine.

## The SDK and the voice

The Plugin SDK is the other promise: a Python package, `hermes_sdk`, in beta. Here the documentation is explicit and worth quoting: the SDK requires Hermes v1.1.0 or later. It is an elegant way of saying that the beta is the price of being far ahead. On the voice side, the desktop Voice Chat runs on four live voices — GPT-Live, Grok Voice, Gemini Live and ElevenLabs Realtime — and the notes promise answers in one or two seconds. No published benchmark goes with "faster computer use": there is a comparison with the previous one, not a measurement.

## Where it stands, now

The release is out but not everything is: Teknium, on 24 December at 02:26 UTC, wrote that the mobile app update is "approved but not yet published" and pushed it to the following day. On the repository, the 1.1 line continues meanwhile with a canary named after the same version (tag `canary.20261224T064601Z-v1.1.0`, 07:22 UTC); no stable 1.1.1.

The Marquee Release is a catalogue more than a coup de théâtre. But catalogues count: anyone adopting Hermes now knows what is inside the number, and the SDK in beta is the part to watch, because the perimeter of plugins is what decides what the agent will be able to do next year.

---
*Verified sources: GitHub API NousResearch/hermes-agent — `releases/tags/v1.1.0` (published_at 2026-12-23T20:36:48Z; release notes with the counts and the features cited) and `releases?per_page=8` (canary.20261224T064601Z-v1.1.0, 2026-12-24T07:22:15Z), read 24/12/2026; @NousResearch post of 23/12/2026; @Teknium post of 24/12/2026; alphasignal.ai, 23-24/12/2026 (subscription requirement for video); nousresearch.com, press release of 23/12/2026.*
