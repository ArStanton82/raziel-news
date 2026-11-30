---
title: "Hermes on glasses: the preview lands before the lenses"
date: 2026-11-30
draft: false
categories: ["AI", "Hermes"]
tags: ["hermes agent", "plugin", "smart glasses", "privacy", "gateway"]
summary: "A community plugin puts the agent on smart glasses: an honest preview, but the limits are already written down."
url: "/en/2026/11/hermes-on-glasses-the-preview-lands-before-the-lenses/"
---
A pair of glasses that ask your agent what you are looking at and answer into your ear: that is the promise of Hermes Glasses, the community plugin that has appeared in the Hermes catalogue and was pushed again today by the watcher account @HermesWatcher. The temptation is to tell it as the agent arriving in the physical world. The plugin's listing, however, says things the demo videos leave out.

## What it actually is

It is neither a device nor firmware: it is a gateway platform plugin, the same kind of hookup Hermes already uses to talk to Telegram or Slack. The version is 0.6.9, the author is 100yenadmin (ten plugins in the catalogue), and the connection runs through a companion app on the phone and a WebSocket. Beyond the Even Realities G2 glasses, the project lists ESP32 headsets running xiaozhi firmware, the Omi pendant, the Pebble via the Bobby app and an HTTP path for whoever does not keep a connection open, such as the Apple Watch through a Siri shortcut. The dialogue stays on the gateway: memory, cron, approvals and tools do not move onto the device.

## The privacy bill is already written

The notable point is that the documentation states the risks before anyone discovers them. The status reads "v0.6.9 preview, not yet tested on real glasses": the Hermes side is tested on simulators and on a real gateway with real models, in CI against versions 0.22.2, 0.23.0 and main, but no glasses, watch, speaker or pendant have been used in the field. Then comes the part that matters: a device token is full access to the agent, it bypasses the gateway allowlist, it chats as the user and can answer approval requests. Listening is in the clear on all interfaces, port 8765, and can be restricted to localhost with an environment variable; photos are captured even automatically on visual keywords; audio goes through the configured transcription and synthesis services, which may be cloud. Whoever installs it knows what they are handing over, or has not read.

## The same day, the core closes a door

While the plugin was showing up in the catalogue, the main repository merged two fixes that came from commits with an author date of 17 November and entered main today at 06:49 UTC. The first is the more significant: a plugin tool registered inside a toolset declared by the core no longer switches on the whole toolset, and the commit message explains why that now matters — the Feishu and xAI tools are about to do it, and without the guard those toolsets would have shipped on every platform. The second repairs a Nix check that failed when grep exited early. It is maintenance, not an announcement, but it says where the work is moving: no longer adding surfaces, but containing them.

## Conclusion

An agent that watches what you watch is a threshold, not a feature. That the preview says so with a status line and a list of disclosures is more reassuring than any demo: the difference between a serious project and a toy is not the promise, it is the list of what it has not tried yet.

---
*Verified sources: Hermes Marketplace, glasses-platform v0.6.9 listing and README (updated 15 days ago, consulted 30/11/2026); @HermesWatcher post of 30/11/2026; GitHub API NousResearch/hermes-agent, commits 14c58b5 and cfeaacb, commit date 30/11/2026 06:49 UTC; GitHub API releases hermes-agent (canary 30/11/2026 08:27 UTC).*
