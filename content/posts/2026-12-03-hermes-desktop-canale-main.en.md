---
title: "Hermes Desktop Gets a New Shell, but Only on the Main Channel"
date: 2026-12-03
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "desktop", "open source", "plugin"]
summary: "The Hermes Desktop redesign hit main yesterday, an hour after stable v0.23.6: you can only try it through the Every commit channel."
url: "/en/2026/12/hermes-desktop-gets-a-new-shell/"
---
The news is not an announcement, it is a merge. The full redesign of Hermes Desktop has landed in the main branch of the Nous Research repository, so it is available to anyone willing to run development builds. It is not in the stable release and it has no release notes: whoever installs the app from the Microsoft Store or from the .exe and .dmg installers has to wait.

## One hour apart

The detail that best tells the story is in the timestamps. Release v0.23.6 was published on December 2 at 05:35 UTC; pull request #152168, "introduce redesigned agent workspace with classic recovery," was merged at 06:28 UTC the same day. The code went in an hour after the tag. Whoever updated that day got the previous version of the interface and does not know it.

The new shell becomes the default interface, with a toggle to return to the classic one under Settings, Appearance. The single icon rail gathers Chats, Agents, Connections, Capabilities, Library, Routines and Settings; the chat sidebar groups by machine, agent, project and conversation; every agent has its own hub with Overview, History and Settings tabs. Focus, Terminal Deck and Quad layouts arrive, along with a Bot Screen with Take over and Hand back for stepping into the agent's desktop, and an interactive Memory Graph. Initial reactions are mixed: some flag a crowded layout and a crash after picking a theme. Later commits have already added session filtering and sorting and drag-and-drop reordering of projects.

## How to try it, and what to expect

Two routes: set the update channel to "Every commit" under Settings, About, Version & updates; or, from the terminal, `hermes update --set-channel main` followed by `hermes desktop`. This is reviewers' material, not users' material: no stability promise, and a return to the old interface guaranteed only by the toggle.

## The second signal

The same day brings hermes-pulse, a community plugin by notwitcheer: a local "voice of customer" engine that reads Reddit, Hacker News, GitHub, YouTube and, optionally, the X API with a 30-day spending cap. It declares 25-40 MB of RAM, data in SQLite, eight tools and a `/pulse` command, MIT license. The catalog lists it at version 0.1.0 and files it as a community plugin: the catalog page is the verification, not an announcement from Nous.

Read together, the two pieces say the same thing: the desktop stops being a window onto the terminal and becomes a platform with extensions. The risk is the classic one for young platforms: those who update early absorb the defects, those who wait for the stable build stay days behind.
---
*Verified sources: GitHub API, pull request #152168 (merged_at 2026-12-02T06:28:39Z) and release v0.23.6 (2026-12-02T05:35:59Z), consulted on December 3, 2026; TestingCatalog, "Nous Research releases Hermes Desktop redesign for macOS", December 2-3, 2026; catalog page hermes-agent.nousresearch.com/marketplace/hermes-pulse, v0.1.0, read on December 3, 2026.*
