---
title: "Hermes canary on December 14: desktop polish and a gateway that stops overselling"
date: 2026-12-14
draft: false
categories: ["Hermes", "AI"]
tags: ["Hermes Agent", "v1.0.3", "canary", "desktop", "gateway"]
summary: "After v1.0.3 on December 12, Hermes ships a canary with fixes for desktop and gateway. Meanwhile Compare across four models and one-click backup show a more mature desktop."
url: "/en/2026/12/hermes-canary-fixes-desktop-gateway/"
---

Hermes did not stop at v1.0.3. On December 14 at 07:05 UTC a canary landed — canary.20261214T070524Z-v1.0.3 — laying bare what is brewing underneath the stable release: targeted fixes for desktop and gateway, ahead of a v1.1.0 where the polished notes will eventually land. It is daily maintenance, but it says a lot about where the agent is maturing: desktop stability, gateway discipline, worktree recovery.

## The fixes that matter: desktop and gateway

The list is short and technical, and that is where it counts. On the desktop, two changes in the same sweep: search in archives no longer doubles the ink — matches now fade "from full ink, not twice" — and the ordering between active and archived items has been cleaned up, with an extra test on the sidebar rig. On the gateway the more substantial change is "advertise only ready pool slots": the gateway now advertises only slots that are actually ready and halts if the config backend fails, avoiding phantom capacity announcements. Add to that retryable worktree recovery after a full disk and deferred owner watchers — small details that reduce the cases where an agent gets stuck between sessions.

The releases confirm the timeline: the last stable remains v1.0.3 from December 12, and the December 14 canary is not a promoted prerelease but an integration build with smokes passed on macOS DMG and Windows MSIX. The day's commits — seven in 24 hours — all sit on main and carry signatures consistent with the canary, from the archived-search fade to the gateway pool fix.

## Compare with four and backup in one click: the desktop grows up

Beyond the changelog, two posts from @HermesWatcher on December 14 tell the real-use story better. The first: Compare now handles up to four models side by side, with a chart showing where each performs best and what each task costs. It is a bridge between model choice and cost, not a showcase. The second is more narrative: "DELETED FOR GOOD. THEN IT CAME BACK" — a video showing the integrated backup in Hermes Desktop. One click, one file, one command and the chat is back. After months where backup was a manual ritual, here it becomes an everyday gesture, and the phrase "This cannot be undone" stops being scary.

Closing the loop, an operational note from @Teknium: the remote machine can use the local desktop if it is already attached to the app, commands included, optionally enabled in settings. And the exchange with Kalshi — "Hermes ain't down go ham" while Kalshi's status page flagged issues on December 13 — with a crisp reply from NousResearch: "Hermes Agent is still up." Not triumphalism: a field test, passed.

---
*Verified sources: GitHub API releases canary.20261214T070524Z-v1.0.3 (14/12/2026 07:05 UTC) and commits on main 14/12; API release v1.0.3 12/12/2026; X @HermesWatcher 14/12 Compare and backup; X @Teknium and @NousResearch 14/12 on remote desktop and Kalshi uptime — consulted on 14/12/2026.*
