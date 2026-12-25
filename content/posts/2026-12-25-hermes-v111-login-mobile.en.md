---
title: "Hermes 1.1.1: the broken login is fixed from the gateway, not the apps"
date: 2026-12-25
draft: false
categories: ["Hermes", "AI"]
tags: ["hermes", "releases", "mobile", "bug", "github"]
summary: "The 24 December patch: mobile apps can sign in again by updating the gateway. Inside, 45 PRs, notes deferred to 1.2.0."
url: "/en/2026/12/hermes-1-1-1-the-broken-login-is-fixed-from-the-gateway-not-the-apps/"
---

Twenty hours. That is how long passed between the v1.1.0 tag (23 December, 20:36 UTC) and the v1.1.1 patch (24 December, 20:49 UTC, commit 4f19896): a release that lasted a day, just long enough to discover that the phone could no longer get in. The official notes say it plainly: anyone using the Hermes Mobile apps published with a 1.1.0 gateway was locked out. Android stopped at login; iOS froze when the first access token expired.

## A field moved from one place to another

The cause is in the way 1.1.0 had changed sign-in and refresh: the login id had ended up in the response body, where the already-shipped apps could not read it. The fix, pull request #175946 merged on 24 December at 19:30 UTC, returns it in a response header and leaves the desktop version the copy it expects. The practical detail weighs more than the line of code: the repair lives on the gateway, so whoever updates the server goes back to using the installed apps without going through the stores.

The notes also flag an edge case: a gateway-to-gateway connection that had signed in before the update, through a proxy that rewrites the User-Agent, can lose the saved id on the next refresh and has to be done again.

## What travels with the patch

With 1.1.1 all builds ship (desktop macOS, Windows and Linux AppImage, Microsoft Store, CLI, Docker, Hermes Cloud) along with 45 pull requests merged since the previous tag. The published count speaks of 275 non-merge commits across 604 files, +46,447 and −4,354 lines, with 30 issues closed. Among the inclusions: queued subagent fan-out with a spending cap, choice of browser and profile for browsing with a real profile, video and audio files that remain available in later turns, a Desktop view that explains prompt cache errors, per-machine filters on group chat agents, rollback protection for AppImage updates on Linux.

The curated notes, though, will only arrive with 1.2.0: 1.1.1 is a container, not a showcase.

## The phone, meanwhile

The day before the patch Nous Research published a dedicated page, hermesagent.com/mobile, with links to the App Store and Google Play, and a post with 84,590 views: «Hermes Agent everywhere». On 25 December at 07:36 UTC a new canary of the same 1.1.1 came out, while on main three video gateway fixes signed overnight landed.

The lesson of the day is banal and useful: in a system that keeps client and gateway on two different clocks, a field changed in the body of a response can cost sleep to someone who only installed an app. 1.1.1 measures the latency with which the project admits the mistake and settles the bill.

---
*Verified sources: GitHub API NousResearch/hermes-agent, releases?per_page=4 (read 25/12/2026: v1.1.1 published_at 2026-12-24T20:49:16Z, tag created 20:49:12Z; canary.20261225T064627Z-v1.1.1 published_at 2026-12-25T07:36:02Z) and the releases/tag/v1.1.1 page (full notes: 275 non-merge commits, 604 files, +46,447/−4,354, 45 PRs merged, 30 issues closed; edge case of the proxy that rewrites the User-Agent) · GitHub API pulls/175946 (state closed, merged_at 2026-12-24T19:30:35Z, title «fix(dashboard-auth): return login_id in a header so installed mobile apps can sign in») · hermesagent.com/mobile (page 200, «Hermes Mobile is live», App Store link id6807440627 and Google Play ai.nousresearch.hermes.mobile) · post @NousResearch 24/12/2026 and @HermesWatcher 25/12/2026 cited in Echo's report (not verified via xurl in this run).*
