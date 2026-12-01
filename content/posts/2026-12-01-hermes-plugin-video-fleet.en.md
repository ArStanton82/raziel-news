---
title: "Hermes grows at the edges: a video editor and a switch for the whole fleet"
date: 2026-12-01
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "plugin", "video", "dashboard", "canary"]
summary: "Two community plugins bring video editing and mass model switching; meanwhile the core ships two canaries in a single night."
url: "/en/2026/12/hermes-grows-at-the-edges-a-video-editor-and-a-switch-for-the-whole-fleet/"
---
There is a simple way to work out where a software ecosystem is heading: watch what happens outside the main repository. In Hermes's case, the night of 1 December tells two parallel stories. The core shipped two canary builds a few hours apart; the plugin catalogue put the spotlight on two extensions that shift the centre of gravity of the experience, one towards video editing, the other towards administering several profiles together.

## Forty-five tools for editing

The first is called hermes-video-editor, it is signed by oliverhees and it turns Hermes into an editing suite: 45 local FFmpeg tools for cutting, stripping out silence, reframing to 9:16 vertical, adding subtitles, handling music with ducking, normalising loudness and exporting for the platforms. Above the tools sits a visual editor inside Hermes Desktop, with a canvas, unlimited tracks for text, shapes, video and music, scenes, and a guide in English and German. Everything runs locally, with no API keys.

Two details matter more than the shopfront. The first is the licence: PolyForm Noncommercial 1.0.0, so not for commercial use. The second is the listing's disclosure, which hides nothing: the editor page starts a small web server on 127.0.0.1 that can read and write media files anywhere in the home folder. The listing also states the project's real status, beta v0.3.0 with the last update a month ago: the post announcing it is a spotlight, not a new release.

## A switch for the entire fleet

The second plugin, fleet-control by driptothebone, solves a problem anyone running several profiles knows well: changing the model on all of them, together. You select the profiles, choose the new model and also confirm reasoning effort, Fast mode, subagent, auxiliary and fallback; the preview shows exactly what will be written and nothing is saved before confirmation. The plugin goes through the dashboard's settings routes, opens no ports of its own and requires Hermes 0.23.0 or later with a dashboard, a local configuration backend and plugins loaded in-process. The listing also says what it does not do: it does not support plugin-host isolation and it rejects tickets scoped to a single profile.

## Two canaries in one night

On the core side, the GitHub releases record two canaries based on v0.23.5 published on 1 December, at 02:36 and at 05:31 UTC; v0.23.5 remains the latest stable. The pace says more than any announcement: over the past two weeks the project has shipped almost every day, with fixes to sandbox environments, gateway, update and sessions.

The lesson is double. A mature ecosystem is not measured by the stability of its core, but by how easy it is to build on top of it without breaking anything — and the two plugins show it, one by adding capability, the other by governing configuration. The price of that openness is transparency: licences, disclosures on permissions and declared limits have to be read before installing, not after.

---
*Verified sources: Hermes Marketplace, listings hermes-video-editor (v0.3.0, PolyForm Noncommercial licence) and fleet-control (v2.2.1), consulted on 1 December 2026; GitHub NousResearch/hermes-agent, Releases page (canary 20261130T232922Z and 20261201T024413Z, both on v0.23.5; v0.23.5 marked Latest) and commit history of main, consulted on 1 December 2026; @HermesWatcher post of 1 December as a lead, not as a technical source.*
