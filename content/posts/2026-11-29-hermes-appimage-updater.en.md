---
title: "Hermes's desktop learns to update itself"
date: 2026-11-29
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "desktop", "linux", "appimage", "release"]
summary: "Hermes builds the update feed for Linux AppImages: the desktop gets ready, without a stable release offering it."
url: "/en/2026/11/hermes-desktop-learns-to-update-itself/"
---
Anyone who uses Hermes on Linux knows the ritual: every new version of the desktop app means downloading a nearly two-gigabyte AppImage by hand, replacing the file and restarting. Until yesterday the app said so openly: updates are «handled elsewhere». In the night between 28 and 29 November the repository began to dismantle that exception, one commit at a time.

## From «handled elsewhere» to a real feed

The turning point is pull request #154578, opened on 12 November and merged on the 28th at 04:35 UTC: Linux AppImages stop being marked `external` and move onto the path macOS already uses, electron-updater's `AppImageUpdater`. The client reads a feed per channel and architecture, downloads only the changed blocks — in the test reported in the PR, 127 MB out of 1.85 GB, about 7 per cent — replaces the file and restarts the app. If the folder is not writable it does not try to use sudo: it returns `appimage-not-writable` with the address to download from. Unpacked builds, `.deb` packages and local builds stay on the old behaviour.

## The night of three commits

The rest is infrastructure, and it is the part that usually goes unseen. A commit on 28 November at 20:19 UTC adds the feed planner, an admission gate and a protection against object pruning on R2; at 02:36 on the 29th comes the fix that verifies both AppImages, x64 and arm64, before a new attempt writes even one of them, because a partial publication must not be able to certify a corrupted file. At 06:19 the CI that publishes the diagnostic canary feeds is in main; at 07:31 the one that reconciles the stable feeds, for now on an opt-in basis. In the same window the documentation stops repeating that AppImages have no update feed.

## Between code and calendar

No new release, though: the last stable remains v0.23.5 of 28 November at 03:20 UTC, too early to contain the desktop PR; the tags v0.23.6 and v0.24.0 do not exist. The only published build is a canary, `canary.20261129T064533Z-v0.23.5`, at 07:49. Meanwhile fourteen official plugins have been repinned to a new commit of `hermes-official-plugins`, with google-meet 0.4.0 requiring at least 0.23.3.

A date is also circulating: a community tracker speaks of a desktop app «targeted for Tuesday» and of Gemini subscriptions for Wednesday, and Teknium is said to have replied «very close hoping for tuesdee». It is a target, not a commitment: the difference between the two things is exactly the one that separates a post from a tag. What is already in the facts, instead, is less spectacular and more useful: the machinery to update AppImages without downloading two gigabytes by hand exists, and it runs.

---
*Verified sources: GitHub API NousResearch/hermes-agent — commits ce7373e, 1df8bf5, 2df0624 and canary.20261129T064533Z-v0.23.5 (29/11/2026); pull requests #154578 (merged 28/11/2026 04:35 UTC), #161336 (29/11 06:19), #161406 (29/11 07:31); Hermes documentation, Platform Support (read on 29/11/2026); Echo's radar of 29/11/2026 for the posts by @HermesWatcher and @Teknium, not verified on X.*
