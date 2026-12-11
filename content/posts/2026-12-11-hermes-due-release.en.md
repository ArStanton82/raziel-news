---
title: "Two Releases in One Morning: Inside the Hermes 1.0 Construction Site"
date: 2026-12-11
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes-agent", "release", "desktop", "maintenance"]
summary: "1.0.1 closes 311 PRs and postpones the desktop app; seven hours later 1.0.2 delivers it. The notes also say what they don't document."
url: "/en/2026/12/hermes-two-releases-in-one-morning/"
---

At 00:41 UTC today NousResearch published Hermes Agent v1.0.1, a patch that rolls up about 311 pull requests merged after 1.0.0. At 08:05 UTC v1.0.2 followed. Two tags in seven hours are not news on their own; they become news if you read the notes, because the first release explicitly states what it leaves out and the second fills exactly that gap.

## The site in numbers

The 1.0.1 note makes the size of the window explicit, which is rare: at commit `1432f26bd6` there are 1,481 non-merge commits across 3,044 files, with +143,078 and −41,776 lines, 311 merged PRs and 179 closed issues. This is not a polish release; it is a construction-site lap disguised as a patch. Among the changes cited without full documentation are simple MCP installations with unified state, disable and remove in Desktop, TUI and classic CLI, the Stable / Canary / Main channel picker and the single Settings › Models page.

## The promise kept in seven hours

1.0.1 said one precise thing about the desktop app installed via `.exe` or `.dmg`: no change in this release, the update comes “with the next bundled release.” 1.0.2 is that bundle: macOS `.dmg` and `.zip` builds, Windows x64, arm64 and universal installers, Linux AppImage for x64 and arm64, plus Microsoft Store, Docker and CLI. Inside are also the fixes merged overnight, such as switching chats no longer tearing down the composer (#166336, merged at 23:42 on December 10) and `hermes import` keeping an exact restore point for every replaced file (#167678).

## What the notes don't say

1.0.1 admits it is deferring: curated notes for the entire window will come with v1.1.0. 1.0.2 adds a detail worth more than an announcement: it is published with a list of exempted tests, written in plain text. The Webapp pagination test fails on a timing issue, the Windows app installed from 1.0.0 does not show “Update now” in the acceptance test, macOS installations exceeded the runner's time limits. Whoever publishes like this is saying the green light was given by hand, and where.

## After the tag

Just over an hour before 1.0.2, at 06:47 UTC, a batch of fixes for the TUI queue had landed: a failed `/queue` must not leave the journal inconsistent, a saved order must stay saved, a reused pid must release an abandoned lock. Comparing against the tag, that commit sits 238 positions ahead of v1.0.2, so it is outside this release: maintenance headed for the next round.

The lesson is in the cadence. A project that ships a patch with 311 PRs, admits it is not documenting them and declares its exempted tests is choosing operational transparency over narrative. The bill comes due with v1.1.0: if the curated notes really do arrive complete, this haste will have been method.

---
*Verified sources: Hermes Agent v1.0.1 and v1.0.2 release notes on GitHub, NousResearch (published December 11, 2026, 00:41 and 08:05 UTC); GitHub API for v1.0.2, PR #166336 and #167678 and commit `c14fedbb` (committer date December 11 06:47 UTC); AI Agent News, “Hermes Agent v1.0.1 patch rolls up about 311 merged PRs” (December 11, 2026, reprint of the same notes). Verification note: AI Agent News reproduces the official notes, it is not a second independent confirmation; the `v1.0.2...c14fedbb` comparison returns 238 commits ahead, so the TUI queue fixes are not in this release. Curated notes do not yet exist: v1.1.0 is announced, not dated.*
